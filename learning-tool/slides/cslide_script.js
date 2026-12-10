(function () {
  // SLIDE_DATA: { order: [k], size: [w, h], still: [n], set: { k: { mime, fps, stages: [{n, first, last}], hold: [ms per part], frames: [base64] } } }
  // The parts are numbered from 0 (the opening picture, one frame) to the last step. still: the parts whose button shows one frame.
  // A slide whose picture is its shapes in space has no frames in its data: window.SLIDE_SOURCE (cslide_view.js) draws
  // the frame that shows. ready(k) holds when the shapes of fractal k are there, follow(k, n, f) is told what shows.
  // A slide with ways of standing a bulb upright has a row of buttons for them (#ways) and a line for each
  // (#waylines): the way that is picked is told to SLIDE_SOURCE, which draws that way's shapes of the same frame.
  var DATA = SLIDE_DATA;
  var SOURCE = window.SLIDE_SOURCE || null;
  var doc = document;
  var canvas = doc.getElementById('pic');
  var ctx = canvas && canvas.getContext ? canvas.getContext('2d') : null;
  var lines = doc.getElementById('lines').getElementsByTagName('p');
  var fractalButtons = doc.getElementById('fractals').getElementsByTagName('button');
  var stageButtons = doc.getElementById('stages').getElementsByTagName('button');
  var playButton = doc.getElementById('play');
  var wayRow = doc.getElementById('ways'), wayButtons = wayRow ? wayRow.getElementsByTagName('button') : [];
  var wayLines = doc.getElementById('waylines') ? doc.getElementById('waylines').getElementsByTagName('p') : [];
  var order = DATA.order;
  var LEAD = 350;          // a button that plays its part: how long the end of the part before is shown before the part begins
  var LONGEST = 250;       // the longest step of the screen's clock that counts in full; a longer one is a pause
  var GUARD = 1500;        // a loaded frame whose decoding does not answer is taken as ready after this long
  var DONE = '#1f2328', LEFT = '#68717d';      // the button of the part that plays: the time gone, the time left

  var chosen = order[0];                    // the fractal of the pressed fractal button
  var shown = { k: null, f: -1, n: -1 };    // what is on the picture now: fractal, frame, and the part whose line shows
  var command = 0;                          // counts what was asked for; an older asking gives way to a newer one
  var ready = {};                           // k -> promise that holds when every frame of k is decoded
  var pictures = {};                        // k -> the decoded frames of k
  var seq = null, pos = 0, acc = 0, lastT = -1, timer = 0, playing = null;
  var filled = null;                        // the button that shows how far its part has played
  var playWord = playButton ? playButton.textContent : '';
  var watchers = [];                        // what else follows the part and the frame that show (the 3D view)
  // the way that is picked: the one named at the end of the page's address (w=2), else the first
  var way = (function () {
    var i, m;
    try { m = /[#&]w=([0-9])/.exec(window.location.hash || ''); } catch (e) { m = null; }
    for (i = 0; m && i < wayButtons.length; i++) { if (wayButtons[i].getAttribute('data-w') === m[1]) { return parseInt(m[1], 10); } }
    return 1;
  }());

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
    if (set.frames) { for (i = 0; i < set.frames.length; i++) { jobs.push(decodeOne(set, i, list)); } }
    if (SOURCE) { jobs.push(SOURCE.ready(k)); }
    ready[k] = Promise.all(jobs).then(function () { pictures[k] = list; return list; });
    return ready[k];
  }

  // a frame is drawn over the one before; a frame that cannot be drawn leaves the one before in place
  function show(k, f) {
    var list = pictures[k], im = list ? list[f] : null;
    if (DATA.set[k].frames) {
      if (!ctx || !im || !im.complete || !im.naturalWidth) { return false; }
      try { ctx.drawImage(im, 0, 0, canvas.width, canvas.height); } catch (e) { return false; }
    }
    shown.k = k; shown.f = f;
    if (shown.n >= 0) { told(); }
    return true;
  }
  function told() {
    var i, k = shown.k === null ? chosen : shown.k;
    if (SOURCE) { try { SOURCE.follow(k, shown.n, shown.f); } catch (e) {} }
    for (i = 0; i < watchers.length; i++) { try { watchers[i](k, shown.n, shown.f); } catch (e) {} }
  }
  function mark(n) {
    var i;
    if (shown.n === n) { return false; }
    shown.n = n;
    for (i = 0; i < lines.length; i++) { lines[i].className = (lines[i].getAttribute('data-n') === String(n)) ? 'on' : ''; }
    for (i = 0; i < stageButtons.length; i++) {
      if (stageButtons[i].getAttribute('data-n') !== null) {
        stageButtons[i].setAttribute('aria-pressed', stageButtons[i].getAttribute('data-n') === String(n) ? 'true' : 'false');
      }
    }
    told();
    return true;
  }
  function markFractal(k) {
    var i;
    for (i = 0; i < fractalButtons.length; i++) {
      fractalButtons[i].setAttribute('aria-pressed', fractalButtons[i].getAttribute('data-k') === String(k) ? 'true' : 'false');
    }
    markWay();
  }
  // do the ways give other shapes on fractal k? (the page holds shapes of their own for it then)
  function differs(k) {
    var i, w;
    for (i = 0; i < wayButtons.length; i++) {
      w = parseInt(wayButtons[i].getAttribute('data-w'), 10);
      if (w > 1 && SOURCE && SOURCE.has && SOURCE.has(k, w)) { return true; }
    }
    return false;
  }
  // the button of the way that is picked, and its line; on a fractal on which the ways give the same the buttons
  // rest and the line that says so shows (data-w 0)
  function markWay() {
    var i, d = differs(chosen), want = d ? String(way) : '0';
    for (i = 0; i < wayButtons.length; i++) {
      wayButtons[i].setAttribute('aria-pressed', wayButtons[i].getAttribute('data-w') === String(way) ? 'true' : 'false');
      wayButtons[i].disabled = !d;
    }
    for (i = 0; i < wayLines.length; i++) { wayLines[i].className = (wayLines[i].getAttribute('data-w') === want) ? 'on' : ''; }
  }
  // (the tool tells the way with everything it says to a slide: a way that is picked already changes nothing)
  function setWay(w, first) {
    var i, known = false;
    w = parseInt(w, 10);
    for (i = 0; i < wayButtons.length; i++) { if (wayButtons[i].getAttribute('data-w') === String(w)) { known = true; } }
    if (!known || (w === way && !first)) { return; }
    way = w;
    if (SOURCE && SOURCE.way) { SOURCE.way(w); }
    markWay();
  }

  // the button of the part that plays fills from the left as the part's time goes by; data-p says how far (0 to 1)
  function fill(n, p) {
    var i, b = null;
    for (i = 0; i < stageButtons.length; i++) { if (stageButtons[i].getAttribute('data-n') === String(n)) { b = stageButtons[i]; } }
    if (filled && filled !== b) { filled.style.backgroundImage = ''; filled.removeAttribute('data-p'); }
    filled = (b && p < 1) ? b : null;
    if (b && p < 1) {
      b.style.backgroundImage = 'linear-gradient(to right, ' + DONE + ' ' + (p * 100).toFixed(1) + '%, ' + LEFT + ' ' + (p * 100).toFixed(1) + '%)';
      b.setAttribute('data-p', p.toFixed(3));
    } else if (b) { b.style.backgroundImage = ''; b.removeAttribute('data-p'); }
  }
  function progress() {
    var e;
    if (!seq) { fill(-1, 1); return; }
    e = seq[pos];
    fill(e.n, e.all > 0 ? Math.min(1, (e.t0 + Math.min(acc, e.ms)) / e.all) : 1);
  }
  // the play button says what a press on it does now
  function word() {
    if (!playButton) { return; }
    playButton.textContent = (seq && timer) ? (playButton.getAttribute('data-pause') || 'Pause') : playWord;
    playButton.setAttribute('data-going', (seq && timer) ? '1' : '0');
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
  // for every entry of a list that plays: the time of its part's entries before it (t0) and of them all (all).
  // The time of the list's last entry does not count: nothing comes after it.
  function timed(list) {
    var tot = {}, i, e;
    for (i = 0; i < list.length; i++) { e = list[i]; e.t0 = tot[e.n] || 0; tot[e.n] = e.t0 + (i < list.length - 1 ? e.ms : 0); }
    for (i = 0; i < list.length; i++) { list[i].all = tot[list[i].n]; }
    return list;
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
      if (!ready[order[i]]) { ensure(order[i]).then(function () { if (!timer) { rest(); } }); return; }
    }
  }
  function ended() { seq = null; progress(); word(); rest(); }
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
    if (moved) { show(playing, seq[pos].f); mark(seq[pos].n); }
    if (pos < seq.length - 1) { progress(); timer = nextFrame(tick); } else { ended(); }
  }
  // plays the list on fractal k and stays on its last frame; the picture before stays until the frames of k are decoded
  function run(k, list) {
    var mine = ++command;
    halt();
    chosen = k; markFractal(k);
    ensure(k).then(function () {
      if (mine !== command) { return; }
      seq = timed(list); pos = 0; acc = 0; lastT = -1; playing = k;
      show(k, seq[0].f); if (!mark(seq[0].n)) { told(); }
      if (seq.length > 1) { timer = nextFrame(tick); progress(); word(); } else { ended(); }
    });
  }
  // a pause keeps the place in what plays; going on takes it up there
  function pause() { if (seq && timer) { cancelFrame(timer); timer = 0; word(); rest(); } }
  function goOn() { if (seq && !timer) { lastT = -1; timer = nextFrame(tick); word(); } }

  // from part 0 through every part to the end of the last, and it stays there
  function playAll(k) { run(k, steps(k, 0, DATA.set[k].stages.length - 1)); }
  // on from the frame that shows through every part after it; from the very end, or with nothing shown yet, from part 0
  function playOn(k) {
    var set = DATA.set[k], last = set.stages.length - 1, n = shown.n, f = shown.f;
    if (shown.k !== k || n < 0 || n > last || f < set.stages[n].first || f >= set.stages[last].last) { playAll(k); return; }
    if (f >= set.stages[n].last) { run(k, steps(k, n + 1, last)); return; }
    run(k, steps(k, n, last).slice(f - set.stages[n].first));
  }
  function playStage(k, n) {
    var set = DATA.set[k], before;
    if (isStill(n)) { run(k, [{ f: set.stages[n].last, n: n, ms: 0 }]); return; }
    before = set.stages[n - 1].last;
    run(k, [{ f: before, n: n, ms: (shown.k === k && shown.f === before) ? 1000 / set.fps : LEAD }].concat(steps(k, n, n)));
  }
  // another fractal: the same part, as far into it; it plays on if the picture was playing, and rests if it rested
  function toFractal(k) {
    var set = DATA.set[k], was = shown.k !== null ? DATA.set[shown.k] : null, n = shown.n, last = set.stages.length - 1, going = !!(seq && timer), off, list;
    if (!was || n < 0 || n > last || !was.stages[n]) { playAll(k); return; }
    off = Math.min(Math.max(shown.f - was.stages[n].first, 0), set.stages[n].last - set.stages[n].first);
    list = steps(k, n, last).slice(off);
    if (going && list.length > 1) { run(k, list); } else { run(k, [{ f: set.stages[n].first + off, n: n, ms: 0 }]); }
  }
  // A press that carries data-anew (the tool sets it when a slide that waited is shown) plays from the first picture.
  function onPlay() {
    if (playButton.getAttribute('data-anew')) { playButton.removeAttribute('data-anew'); playAll(chosen); return; }
    if (seq && timer) { pause(); } else if (seq) { goOn(); } else { playOn(chosen); }
  }

  function onFractal(k) { return function () { toFractal(k); }; }
  function onStage(n) { return function () { playStage(chosen, n); }; }
  function onWay(w) { return function () { setWay(w); }; }
  (function () {
    var i, b;
    for (i = 0; i < fractalButtons.length; i++) { b = fractalButtons[i]; b.onclick = onFractal(b.getAttribute('data-k')); }
    for (i = 0; i < wayButtons.length; i++) { b = wayButtons[i]; b.onclick = onWay(b.getAttribute('data-w')); }
    for (i = 0; i < stageButtons.length; i++) {
      b = stageButtons[i];
      if (b.getAttribute('data-n') !== null) { b.onclick = onStage(parseInt(b.getAttribute('data-n'), 10)); }
      else { b.onclick = onPlay; }
    }
  }());
  if (doc.addEventListener) {
    doc.addEventListener('visibilitychange', function () { if (!doc.hidden && shown.k !== null) { show(shown.k, shown.f); } }, false);
  }
  // what else follows the picture: f(k, n) is called with the fractal and the part that show, whenever they change
  window.SLIDE_FOLLOW = function (f) { watchers.push(f); if (shown.n >= 0) { f(shown.k === null ? chosen : shown.k, shown.n, shown.f); } };
  // a slide with ways: the tool tells the way the reader picked on another slide
  window.SLIDE_WAY = setWay;
  if (wayButtons.length) { setWay(way, true); }

  playAll(chosen);
}());
