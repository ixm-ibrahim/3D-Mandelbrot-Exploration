(function () {
  // SLIDE_DATA: { order: [k], size: [w, h], still: [n], run_ms: ms,
  //               set: { k: { mime, fps, stages: [{n, first, last}], hold: [ms per part], slider: {first, count, rest}, frames: [base64] } } }
  // The parts are numbered from 0 (the opening picture, one frame). The last part is the slider's: its frames are the
  // slider's positions in their order (slider.first is the frame of position 0), and nothing of it plays by a button.
  // still: the parts whose button shows one frame. run_ms: how long a position stays when the slider moves by itself.
  var DATA = SLIDE_DATA;
  var doc = document;
  var canvas = doc.getElementById('pic');
  var ctx = canvas && canvas.getContext ? canvas.getContext('2d') : null;
  var lines = doc.getElementById('lines').getElementsByTagName('p');
  var fractalButtons = doc.getElementById('fractals').getElementsByTagName('button');
  var stageButtons = doc.getElementById('stages').getElementsByTagName('button');
  var slider = doc.getElementById('height');
  var order = DATA.order;
  var SLIDE = DATA.set[order[0]].stages.length - 1;      // the slider's part
  var LEAD = 350;          // a button that plays its part: how long the end of the part before is shown before the part begins
  var LONGEST = 250;       // the longest step of the screen's clock that counts in full; a longer one is a pause
  var GUARD = 1500;        // a loaded frame whose decoding does not answer is taken as ready after this long

  var chosen = order[0];                    // the fractal of the pressed fractal button
  var shown = { k: null, f: -1, n: -1 };    // what is on the picture now: fractal, frame, and the part whose line shows
  var own = false;                          // the reader's own height shows: the slider was moved, or its button pressed, last
  var command = 0;                          // counts what was asked for; an older asking gives way to a newer one
  var ready = {};                           // k -> promise that holds when every frame of k is decoded
  var pictures = {};                        // k -> the decoded frames of k
  var seq = null, pos = 0, acc = 0, lastT = -1, timer = 0, playing = null;

  function nextFrame(f) {
    if (window.requestAnimationFrame) { return window.requestAnimationFrame(f); }
    return window.setTimeout(function () { f(new Date().getTime()); }, 16);
  }
  function cancelFrame(id) {
    if (window.cancelAnimationFrame) { window.cancelAnimationFrame(id); } else { window.clearTimeout(id); }
  }

  // every frame of a fractal is loaded and decoded before any of them is played
  function decodeOne(set, i, list) {
    return new Promise(function (resolve) {
      var im = new Image(), done = false;
      function finish() { if (!done) { done = true; resolve(im); } }
      im.onload = function () {
        if (typeof im.decode === 'function') {
          window.setTimeout(finish, GUARD);
          try { im.decode().then(finish, finish); } catch (e) { finish(); }
        } else { finish(); }
      };
      im.onerror = finish;
      list[i] = im;
      im.src = 'data:' + set.mime + ';base64,' + set.frames[i];
    });
  }
  function ensure(k) {
    var set, list, jobs, i;
    if (ready[k]) { return ready[k]; }
    set = DATA.set[k]; list = []; jobs = [];
    for (i = 0; i < set.frames.length; i++) { jobs.push(decodeOne(set, i, list)); }
    ready[k] = Promise.all(jobs).then(function () { pictures[k] = list; return list; });
    return ready[k];
  }

  // a frame is drawn over the one before; a frame that cannot be drawn leaves the one before in place
  function show(k, f) {
    var list = pictures[k], im = list ? list[f] : null;
    if (!ctx || !im || !im.complete || !im.naturalWidth) { return false; }
    try { ctx.drawImage(im, 0, 0, canvas.width, canvas.height); } catch (e) { return false; }
    shown.k = k; shown.f = f;
    return true;
  }
  function mark(n) {
    var i;
    if (shown.n === n) { return; }
    shown.n = n;
    for (i = 0; i < lines.length; i++) { lines[i].className = (lines[i].getAttribute('data-n') === String(n)) ? 'on' : ''; }
    for (i = 0; i < stageButtons.length; i++) {
      if (stageButtons[i].getAttribute('data-n') !== null) {
        stageButtons[i].setAttribute('aria-pressed', stageButtons[i].getAttribute('data-n') === String(n) ? 'true' : 'false');
      }
    }
  }
  function markFractal(k) {
    var i;
    for (i = 0; i < fractalButtons.length; i++) {
      fractalButtons[i].setAttribute('aria-pressed', fractalButtons[i].getAttribute('data-k') === String(k) ? 'true' : 'false');
    }
  }

  // the slider's position as a whole number inside its range, whatever its field holds
  function position(k) {
    var top = DATA.set[k].slider.count - 1, j = Math.round(parseFloat(slider.value));
    if (!(j >= 0)) { j = 0; }
    if (j > top) { j = top; }
    return j;
  }
  // one entry of a list that plays: its frame, its part's line, and the slider's knob if the entry moves it
  function put(k, e) {
    show(k, e.f); mark(e.n);
    if (e.j !== undefined) { slider.value = String(e.j); }
  }

  // the frames of the parts n0 to n1 in order: each for one beat, the last frame of a part for its hold
  function steps(k, n0, n1) {
    var set = DATA.set[k], beat = 1000 / set.fps, out = [], n, i, st;
    for (n = n0; n <= n1; n++) {
      st = set.stages[n];
      for (i = st.first; i <= st.last; i++) { out.push({ f: i, n: n, ms: i === st.last ? set.hold[n] : beat }); }
    }
    return out;
  }
  // the slider moving by itself: from position 0 up to the highest and back down to the position it rests at
  function sliderRun(k) {
    var sl = DATA.set[k].slider, out = [], j;
    for (j = 0; j < sl.count; j++) { out.push({ f: sl.first + j, n: SLIDE, ms: DATA.run_ms, j: j }); }
    for (j = sl.count - 2; j >= sl.rest; j--) { out.push({ f: sl.first + j, n: SLIDE, ms: DATA.run_ms, j: j }); }
    return out;
  }
  function isStill(n) {
    var i;
    for (i = 0; i < DATA.still.length; i++) { if (DATA.still[i] === n) { return true; } }
    return false;
  }

  function halt() {
    if (timer) { cancelFrame(timer); timer = 0; }
    seq = null;
  }
  // when nothing plays, the frames of the fractals not yet seen are decoded, one fractal after the other
  function rest() {
    var i;
    for (i = 0; i < order.length; i++) {
      if (!ready[order[i]]) { ensure(order[i]).then(function () { if (!seq) { rest(); } }); return; }
    }
  }
  function tick(t) {
    var moved = false, d;
    timer = 0;
    if (!seq) { return; }
    if (lastT >= 0) {
      d = Math.max(t - lastT, 0);
      if (d > LONGEST) { d = Math.min(seq[pos].ms, LONGEST); }      // after a pause: on from where it was, one frame at most
      acc += d;
    }
    lastT = t;
    while (pos < seq.length - 1 && acc >= seq[pos].ms) { acc -= seq[pos].ms; pos++; moved = true; }
    if (moved) { put(playing, seq[pos]); }
    if (pos < seq.length - 1) { timer = nextFrame(tick); } else { seq = null; rest(); }
  }
  // plays the list on fractal k and stays on its last frame; the picture before stays until the frames of k are decoded
  function run(k, list) {
    var mine = ++command;
    halt();
    own = false; chosen = k; markFractal(k);
    ensure(k).then(function () {
      if (mine !== command) { return; }
      seq = list; pos = 0; acc = 0; lastT = -1; playing = k;
      put(k, seq[0]);
      if (seq.length > 1) { timer = nextFrame(tick); } else { seq = null; rest(); }
    });
  }

  // from part 0 through the parts that play, then the slider's own run; it stays where the slider rests
  function playAll(k) { run(k, steps(k, 0, SLIDE - 1).concat(sliderRun(k))); }
  // the reader's own height: whatever plays stops, and the frame of the slider's present position shows at once
  function showOwn(k) {
    var mine = ++command;
    halt();
    own = true; chosen = k; markFractal(k); mark(SLIDE);
    if (pictures[k]) { show(k, DATA.set[k].slider.first + position(k)); rest(); return; }
    ensure(k).then(function () {
      if (mine !== command) { return; }
      show(k, DATA.set[k].slider.first + position(k)); rest();
    });
  }
  function playStage(k, n) {
    var set = DATA.set[k], before;
    if (n === SLIDE) { showOwn(k); return; }
    if (isStill(n)) { run(k, [{ f: set.stages[n].last, n: n, ms: 0 }]); return; }
    before = set.stages[n - 1].last;
    run(k, [{ f: before, n: n, ms: (shown.k === k && shown.f === before) ? 1000 / set.fps : LEAD }].concat(steps(k, n, n)));
  }

  // a fractal button plays everything for its fractal; while the reader's own height shows it changes the fractal
  // under that height instead, and the slider keeps its position
  function onFractal(k) { return function () { if (own) { showOwn(k); } else { playAll(k); } }; }
  function onStage(n) { return function () { playStage(chosen, n); }; }
  function onSlider() { showOwn(chosen); }
  (function () {
    var i, b;
    for (i = 0; i < fractalButtons.length; i++) { b = fractalButtons[i]; b.onclick = onFractal(b.getAttribute('data-k')); }
    for (i = 0; i < stageButtons.length; i++) {
      b = stageButtons[i];
      if (b.getAttribute('data-n') !== null) { b.onclick = onStage(parseInt(b.getAttribute('data-n'), 10)); }
      else { b.onclick = function () { playAll(chosen); }; }
    }
    slider.oninput = onSlider;
    slider.onchange = onSlider;
    slider.onpointerdown = onSlider;      // a finger on the knob: the knob no longer moves by itself under it
  }());
  if (doc.addEventListener) {
    doc.addEventListener('visibilitychange', function () { if (!doc.hidden && shown.k !== null) { show(shown.k, shown.f); } }, false);
  }

  playAll(chosen);
}());
