(function () {
  // SLIDE_DATA: { order: [k], size: [w, h], hold: [ms per step], slow_ms: ms,
  //               set: { k: { mime, fps, stages: [{n, first, last}], picks: [ [{n, first, last}] ], slow: [frame], frames: [base64] } } }
  // stages: the steps that are the same for every entry of the list (0 and 1). picks: for each entry of the list, in
  // the list's order, the steps that exist once for each entry (2 to 5). An entry is known by its number from 0.
  // hold: how long the last frame of each step stays. slow: the frames that stay slow_ms (one hop comes in).
  var DATA = SLIDE_DATA;
  var doc = document;
  var canvas = doc.getElementById('pic');
  var ctx = canvas && canvas.getContext ? canvas.getContext('2d') : null;
  var lines = doc.getElementById('lines').getElementsByTagName('p');
  var fractalButtons = doc.getElementById('fractals').getElementsByTagName('button');
  var stageButtons = doc.getElementById('stages').getElementsByTagName('button');
  var list = doc.getElementById('pick');
  var order = DATA.order;
  var FIXED = DATA.set[order[0]].stages.length;                      // the steps 0 .. FIXED - 1 are the same for every entry
  var ENTRIES = DATA.set[order[0]].picks.length;
  var LAST = FIXED + DATA.set[order[0]].picks[0].length - 1;         // the last step
  var LEAD = 350;          // a button that plays its step: how long the end of the step before is shown before the step begins
  var LONGEST = 250;       // the longest step of the screen's clock that counts in full; a longer one is a pause
  var GUARD = 1500;        // a loaded frame whose decoding does not answer is taken as ready after this long

  var chosen = order[0];                    // the fractal of the pressed fractal button
  var pick = 0;                             // the entry the list shows
  var at = 0;                               // the step that shows, or the one whose button was pressed last
  var shown = { k: null, f: -1, mark: '' }; // what is on the picture now: fractal, frame, and which line shows
  var own = false;                          // the reader chose a step or an entry by hand since the last whole play began
  var command = 0;                          // counts what was asked for; an older asking gives way to a newer one
  var ready = {};                           // k -> promise that holds when every frame of k is decoded
  var pictures = {};                        // k -> the decoded frames of k
  var slowOf = {};                          // k -> { frame: true } for the frames that stay slow_ms
  var seq = null, pos = 0, acc = 0, lastT = -1, timer = 0, playing = null;

  function nextFrame(f) {
    if (window.requestAnimationFrame) { return window.requestAnimationFrame(f); }
    return window.setTimeout(function () { f(new Date().getTime()); }, 16);
  }
  function cancelFrame(id) {
    if (window.cancelAnimationFrame) { window.cancelAnimationFrame(id); } else { window.clearTimeout(id); }
  }

  // every frame of a fractal is loaded and decoded before any of them is played
  function decodeOne(set, i, into) {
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
      into[i] = im;
      im.src = 'data:' + set.mime + ';base64,' + set.frames[i];
    });
  }
  function ensure(k) {
    var set, into, jobs, i;
    if (ready[k]) { return ready[k]; }
    set = DATA.set[k]; into = []; jobs = [];
    for (i = 0; i < set.frames.length; i++) { jobs.push(decodeOne(set, i, into)); }
    ready[k] = Promise.all(jobs).then(function () { pictures[k] = into; return into; });
    return ready[k];
  }

  // a frame is drawn over the one before; a frame that cannot be drawn leaves the one before in place
  function show(k, f) {
    var into = pictures[k], im = into ? into[f] : null;
    if (!ctx || !im || !im.complete || !im.naturalWidth) { return false; }
    try { ctx.drawImage(im, 0, 0, canvas.width, canvas.height); } catch (e) { return false; }
    shown.k = k; shown.f = f;
    return true;
  }
  // the line of step n; the steps between the first two and the last have one line for each entry and each fractal
  function fits(el, n, p, k) {
    var a;
    if (el.getAttribute('data-n') !== String(n)) { return false; }
    a = el.getAttribute('data-p');
    if (a !== null && a !== String(p)) { return false; }
    a = el.getAttribute('data-k');
    if (a !== null && a !== String(k)) { return false; }
    return true;
  }
  function mark(k, n, p) {
    var i, key = n + ' ' + p + ' ' + k;
    at = n;
    if (shown.mark === key) { return; }
    shown.mark = key;
    for (i = 0; i < lines.length; i++) { lines[i].className = fits(lines[i], n, p, k) ? 'on' : ''; }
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

  // the list's entry as a whole number inside its range, whatever its field holds
  function listed() {
    var p = parseInt(list.value, 10);
    if (!(p >= 0)) { p = 0; }
    if (p > ENTRIES - 1) { p = ENTRIES - 1; }
    return p;
  }
  // one entry of what plays: its frame, its step's line, and the list's shown entry
  function put(k, e) {
    show(k, e.f); mark(k, e.n, e.p);
    pick = e.p;
    if (list.value !== String(e.p)) { list.value = String(e.p); }
  }

  function stageOf(k, n, p) {
    var set = DATA.set[k];
    return n < FIXED ? set.stages[n] : set.picks[p][n - FIXED];
  }
  function slow(k) {
    var s, i;
    if (!slowOf[k]) {
      slowOf[k] = {}; s = DATA.set[k].slow;
      for (i = 0; i < s.length; i++) { slowOf[k][s[i]] = true; }
    }
    return slowOf[k];
  }
  // the frames of the steps n0 to n1 for entry p in order: each for one beat, a frame in which a hop comes in for
  // slow_ms, the last frame of a step for its hold
  function steps(k, n0, n1, p) {
    var beat = 1000 / DATA.set[k].fps, sl = slow(k), out = [], n, i, st;
    for (n = n0; n <= n1; n++) {
      st = stageOf(k, n, p);
      for (i = st.first; i <= st.last; i++) { out.push({ f: i, n: n, p: p, ms: i === st.last ? DATA.hold[n] : (sl[i] ? DATA.slow_ms : beat) }); }
    }
    return out;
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
  // plays what is given on fractal k and stays on its last frame; the picture before stays until the frames of k are decoded
  function run(k, what) {
    var mine = ++command;
    halt();
    chosen = k; markFractal(k);
    ensure(k).then(function () {
      if (mine !== command) { return; }
      seq = what; pos = 0; acc = 0; lastT = -1; playing = k;
      put(k, seq[0]);
      if (seq.length > 1) { timer = nextFrame(tick); } else { seq = null; rest(); }
    });
  }

  // one whole play: every step with the first entry, then the steps of each next entry; the list's shown entry
  // moves along by itself, and it stays on the last entry's last frame
  function playAll(k) {
    var out = steps(k, 0, LAST, 0), p;
    for (p = 1; p < ENTRIES; p++) { out = out.concat(steps(k, FIXED, LAST, p)); }
    own = false;
    run(k, out);
  }
  // a step's button: that step for the entry the list shows; the first button shows its one frame
  function playStage(k, n) {
    var beat = 1000 / DATA.set[k].fps, before;
    own = true; at = n;
    if (n === 0) { run(k, [{ f: stageOf(k, 0, pick).last, n: 0, p: pick, ms: 0 }]); return; }
    before = stageOf(k, n - 1, pick).last;
    run(k, [{ f: before, n: n, p: pick, ms: (shown.k === k && shown.f === before) ? beat : LEAD }].concat(steps(k, n, n, pick)));
  }
  // the step that shows, once, for the entry the list shows, on fractal k
  function sameStep(k) {
    if (at === 0) { run(k, [{ f: stageOf(k, 0, pick).last, n: 0, p: pick, ms: 0 }]); return; }
    run(k, steps(k, at, at, pick));
  }
  // the list changed by hand: whatever plays stops. While one of the first steps shows, the steps of the new entry
  // play and it stays at their end; while one of an entry's own steps shows, that step of the new entry plays once
  function onList() {
    own = true; pick = listed();
    if (at < FIXED) { run(chosen, steps(chosen, FIXED, LAST, pick)); } else { run(chosen, steps(chosen, at, at, pick)); }
  }
  // a fractal button plays everything for its fractal; after the reader's own choice of a step or of an entry it
  // changes the fractal under that step and that entry instead
  function onFractal(k) { return function () { if (own) { sameStep(k); } else { playAll(k); } }; }
  function onStage(n) { return function () { playStage(chosen, n); }; }
  (function () {
    var i, b;
    for (i = 0; i < fractalButtons.length; i++) { b = fractalButtons[i]; b.onclick = onFractal(b.getAttribute('data-k')); }
    for (i = 0; i < stageButtons.length; i++) {
      b = stageButtons[i];
      if (b.getAttribute('data-n') !== null) { b.onclick = onStage(parseInt(b.getAttribute('data-n'), 10)); }
      else { b.onclick = function () { playAll(chosen); }; }
    }
    list.onchange = onList;
  }());
  if (doc.addEventListener) {
    doc.addEventListener('visibilitychange', function () { if (!doc.hidden && shown.k !== null) { show(shown.k, shown.f); } }, false);
  }

  playAll(chosen);
}());
