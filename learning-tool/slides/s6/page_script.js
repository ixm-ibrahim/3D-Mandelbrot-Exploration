(function () {
  // SLIDE_DATA: { order: [k], size: [w, h], still: [n], set: { k: { mime, fps, stages: [{n, first, last}], hold: [ms per part], sw: {off, on}, frames: [base64] } } }
  // The parts are numbered from 0 (the opening picture, one frame) to the last step. still: the parts whose button shows one frame.
  // sw: the two frames of the see-through switch: off the whole shape without the haze, on the same with the haze and its labels.
  var DATA = SLIDE_DATA;
  var doc = document;
  var canvas = doc.getElementById('pic');
  var ctx = canvas && canvas.getContext ? canvas.getContext('2d') : null;
  var lines = doc.getElementById('lines').getElementsByTagName('p');
  var fractalButtons = doc.getElementById('fractals').getElementsByTagName('button');
  var stageButtons = doc.getElementById('stages').getElementsByTagName('button');
  var switchButton = doc.getElementById('switch');
  var order = DATA.order;
  var LEAD = 350;          // a button that plays its part: how long the end of the part before is shown before the part begins
  var LONGEST = 250;       // the longest step of the screen's clock that counts in full; a longer one is a pause
  var GUARD = 1500;        // a loaded frame whose decoding does not answer is taken as ready after this long

  var chosen = order[0];                    // the fractal of the pressed fractal button
  var shown = { k: null, f: -1, n: -1 };    // what is on the picture now: fractal, frame, and the part whose line shows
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
  // the switch says "on" with the frame that has the haze, and "off" with every other frame
  function switchIsOn() { return !!switchButton && switchButton.getAttribute('aria-pressed') === 'true'; }
  function markSwitch(on) { if (switchButton) { switchButton.setAttribute('aria-pressed', on ? 'true' : 'false'); } }
  // a frame of the list is put on the picture: the frame, its part's line and button, and what the switch says
  function put(k, step) {
    show(k, step.f); mark(step.n); markSwitch(step.f === DATA.set[k].sw.on);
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
  function isStill(n) {
    var i;
    for (i = 0; i < DATA.still.length; i++) { if (DATA.still[i] === n) { return true; } }
    return false;
  }
  function partOf(k, f) {
    var st = DATA.set[k].stages, n;
    for (n = 0; n < st.length; n++) { if (f >= st[n].first && f <= st[n].last) { return n; } }
    return st.length - 1;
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
    chosen = k; markFractal(k);
    ensure(k).then(function () {
      if (mine !== command) { return; }
      seq = list; pos = 0; acc = 0; lastT = -1; playing = k;
      put(k, seq[0]);
      if (seq.length > 1) { timer = nextFrame(tick); } else { seq = null; rest(); }
    });
  }

  // from part 0 through every part to the end of the last, and it stays there
  function playAll(k) { run(k, steps(k, 0, DATA.set[k].stages.length - 1)); }
  function playStage(k, n) {
    var set = DATA.set[k], before;
    if (isStill(n)) { run(k, [{ f: set.stages[n].last, n: n, ms: 0 }]); return; }
    before = set.stages[n - 1].last;
    run(k, [{ f: before, n: n, ms: (shown.k === k && shown.f === before) ? 1000 / set.fps : LEAD }].concat(steps(k, n, n)));
  }
  // the switch: whatever plays stops; the whole shape shows, with the haze when the switch goes on, without it when
  // it goes off. The switch itself changes at once, the picture as soon as the fractal's frames are decoded.
  function flip() {
    var on = !switchIsOn(), f = on ? DATA.set[chosen].sw.on : DATA.set[chosen].sw.off;
    markSwitch(on);
    run(chosen, [{ f: f, n: partOf(chosen, f), ms: 0 }]);
  }

  function onFractal(k) { return function () { playAll(k); }; }
  function onStage(n) { return function () { playStage(chosen, n); }; }
  (function () {
    var i, b;
    for (i = 0; i < fractalButtons.length; i++) { b = fractalButtons[i]; b.onclick = onFractal(b.getAttribute('data-k')); }
    for (i = 0; i < stageButtons.length; i++) {
      b = stageButtons[i];
      if (b.getAttribute('data-n') !== null) { b.onclick = onStage(parseInt(b.getAttribute('data-n'), 10)); }
      else if (b.getAttribute('id') === 'switch') { b.onclick = flip; }
      else { b.onclick = function () { playAll(chosen); }; }
    }
  }());
  if (doc.addEventListener) {
    doc.addEventListener('visibilitychange', function () { if (!doc.hidden && shown.k !== null) { show(shown.k, shown.f); } }, false);
  }

  playAll(chosen);
}());
