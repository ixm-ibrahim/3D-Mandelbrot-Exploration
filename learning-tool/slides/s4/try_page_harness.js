// try_page_harness.js : the page's script run on a made-up page, without a browser (Windows' own script host, old JScript).
// try_page.py fills in the two marked places from the built page and runs this file.
// What is made up: the clock, the screen's frames (requestAnimationFrame), timers, promises, pictures that load and
// decode, the canvas, the buttons, the lines and the slider. What is real: the page's script, word for word, and the
// page's parts, holds, frames per second and its word on the slider. No picture is really decoded and nothing is
// laid out or drawn.
// The parts are numbered 0 (the opening picture, one frame), 1 and 2 (the two steps that play) and 3 (the slider's
// part: one frame for each of the slider's positions). A whole play is the parts 0 to 2 with their holds and then
// the slider moving by itself: from position 0 up to the highest and back down to the position it rests at.

var window = this;
var REAL = /*@DATA@*/;
var pageScript = function () {
/*@SCRIPT@*/
};

var fails = 0, holds = 0;
function say(s) { WScript.Echo(s); }
function check(ok, what) { if (ok) { holds++; say('  holds  ' + what); } else { fails++; say('  FAILS  ' + what); } }

var env = null;
var SLIDE_DATA = null;

// the clock a script reads with "new Date()" is the made-up clock too
function Date() { this.t = env ? env.now : 0; }
Date.prototype.getTime = function () { return this.t; };

// ---------------------------------------------------------------- promises (answers come later, in order, as in a browser)
function Promise(executor) {
  var self = this;
  self.state = 0; self.value = undefined; self.waiting = [];
  function settle(state, value) {
    var i, w;
    if (self.state !== 0) { return; }
    if (state === 1 && value && typeof value.then === 'function') {
      value.then(function (v) { settle(1, v); }, function (e) { settle(2, e); }); return;
    }
    self.state = state; self.value = value; w = self.waiting; self.waiting = [];
    for (i = 0; i < w.length; i++) { later(self, w[i]); }
  }
  executor(function (v) { settle(1, v); }, function (e) { settle(2, e); });
}
function later(p, h) {
  env.jobs.push(function () {
    var cb = p.state === 1 ? h.ok : h.bad, r;
    if (typeof cb !== 'function') { if (p.state === 1) { h.resolve(p.value); } else { h.reject(p.value); } return; }
    try { r = cb(p.value); } catch (e) { env.errors.push('the script threw: ' + (e && e.message ? e.message : e)); h.reject(e); return; }
    h.resolve(r);
  });
}
Promise.prototype.then = function (ok, bad) {
  var p = this;
  return new Promise(function (resolve, reject) {
    var h = { ok: ok, bad: bad, resolve: resolve, reject: reject };
    if (p.state === 0) { p.waiting.push(h); } else { later(p, h); }
  });
};
Promise.all = function (list) {
  return new Promise(function (resolve, reject) {
    var left = list.length, out = [], i;
    function one(i) { list[i].then(function (v) { out[i] = v; left--; if (left === 0) { resolve(out); } }, reject); }
    if (!left) { resolve(out); return; }
    for (i = 0; i < list.length; i++) { one(i); }
  });
};

// ---------------------------------------------------------------- pictures
function Image() {
  var im = this;
  im.complete = false; im.naturalWidth = 0; im.onload = null; im.onerror = null; im.src = ''; im.begun = false;
  if (!env.opt.noDecode) {
    im.decode = function () {
      if (env.opt.decode === 'throw') { throw new Error('decode is not to be had'); }
      return new Promise(function (resolve, reject) {
        if (env.opt.decode === 'never') { return; }
        window.setTimeout(function () { if (env.opt.decode === 'reject') { reject(new Error('no')); } else { im.decoded = true; resolve(); } }, env.opt.decodeMs || 3);
      });
    };
  }
  env.images.push(im);
}
function frameOf(src) { var m = /K(\d+)F(\d+)$/.exec(src); return m ? { k: m[1], f: parseInt(m[2], 10) } : null; }
function pump() {
  var i, im;
  for (i = env.begunCount; i < env.images.length; i++) {
    im = env.images[i];
    if (im.src === '') { env.errors.push('a picture without a source'); continue; }
    im.begun = true;
    (function (im) {
      window.setTimeout(function () {
        var fr = frameOf(im.src);
        im.complete = true;
        if (env.opt.broken && fr && env.opt.broken['K' + fr.k + 'F' + fr.f]) { im.naturalWidth = 0; if (im.onerror) { im.onerror(); } }
        else { im.naturalWidth = REAL.size[0]; if (im.onload) { im.onload(); } }
      }, env.opt.loadMs || 2);
    }(im));
  }
  env.begunCount = env.images.length;
}

// ---------------------------------------------------------------- the made-up page
function El(attrs) { this.attrs = attrs || {}; this.className = ''; this.onclick = null; }
El.prototype.getAttribute = function (a) { return this.attrs.hasOwnProperty(a) ? this.attrs[a] : null; };
El.prototype.setAttribute = function (a, v) { this.attrs[a] = String(v); };

var document = {
  hidden: false,
  getElementById: function (id) { return env.els[id]; },
  addEventListener: function (type, f) { env.docHandlers[type] = f; }
};

var NS = REAL.set[REAL.order[0]].stages.length;     // how many parts
var SLIDE = NS - 1;                                 // the slider's part
var RUN = REAL.run_ms;                              // how long a position stays when the slider moves by itself

function freshPage(opt) {
  var i, k;
  env = { now: 0, visible: true, screenEvery: 1000 / 60, screenLeft: 0, screenQ: [], timers: [], jobs: [], images: [], begunCount: 0, draws: [], errors: [],
          nextId: 1, opt: opt || {}, docHandlers: {}, els: {}, lines: [], fb: [], sb: [] };
  for (i = 0; i < NS; i++) { env.lines.push(new El({ 'data-n': String(i) })); env.sb.push(new El({ 'data-n': String(i), 'aria-pressed': i === 0 ? 'true' : 'false' })); }
  env.lines[0].className = 'on';
  env.play = new El({ id: 'play' }); env.sb.push(env.play);
  for (i = 0; i < REAL.order.length; i++) { env.fb.push(new El({ 'data-k': REAL.order[i], 'aria-pressed': i === 0 ? 'true' : 'false' })); }
  env.slider = new El({ id: 'height' }); env.slider.value = '0'; env.slider.oninput = null; env.slider.onchange = null; env.slider.onpointerdown = null;
  env.els.height = env.slider;
  env.els.lines = { getElementsByTagName: function () { return env.lines; } };
  env.els.fractals = { getElementsByTagName: function () { return env.fb; } };
  env.els.stages = { getElementsByTagName: function () { return env.sb; } };
  env.els.pic = {
    width: REAL.size[0], height: REAL.size[1],
    getContext: function () {
      return {
        drawImage: function (im, x, y, w, h) {
          var fr = frameOf(im.src);
          if (!im.complete || !im.naturalWidth) { env.errors.push('a picture that is not ready was drawn'); }
          if (x !== 0 || y !== 0 || w !== REAL.size[0] || h !== REAL.size[1]) { env.errors.push('drawn at another place or size than the whole picture'); }
          env.draws.push({ t: env.now, k: fr.k, f: fr.f, line: -9, stage: -9, fractal: null, knob: null });
        }
      };
    }
  };
  document.hidden = false;
  window.requestAnimationFrame = env.opt.noScreenClock ? null : function (f) { var id = env.nextId++; env.screenQ.push({ id: id, f: f }); return id; };
  window.cancelAnimationFrame = env.opt.noScreenClock ? null : function (id) { var j; for (j = 0; j < env.screenQ.length; j++) { if (env.screenQ[j].id === id) { env.screenQ.splice(j, 1); return; } } };
  window.setTimeout = function (f, ms) { var id = env.nextId++; env.timers.push({ id: id, at: env.now + (ms || 0), f: f }); return id; };
  window.clearTimeout = function (id) { var j; for (j = 0; j < env.timers.length; j++) { if (env.timers[j].id === id) { env.timers.splice(j, 1); return; } } };
  SLIDE_DATA = { order: REAL.order.slice(0), size: REAL.size.slice(0), still: REAL.still.slice(0), run_ms: REAL.run_ms, set: {} };
  for (i = 0; i < REAL.order.length; i++) {
    k = REAL.order[i];
    SLIDE_DATA.set[k] = { mime: REAL.set[k].mime, fps: REAL.set[k].fps, stages: REAL.set[k].stages, hold: REAL.set[k].hold,
                          slider: { first: REAL.set[k].slider.first, count: REAL.set[k].slider.count, rest: REAL.set[k].slider.rest }, frames: [] };
    for (var j = 0; j < REAL.set[k].count; j++) { SLIDE_DATA.set[k].frames.push('K' + k + 'F' + j); }
  }
  try { pageScript(); } catch (e) { env.errors.push('the script threw at the start: ' + (e && e.message ? e.message : e)); }
}

function lineNow() { var i, on = []; for (i = 0; i < NS; i++) { if (env.lines[i].className === 'on') { on.push(i); } } return on.length === 1 ? on[0] : -1; }
function stageNow() { var i, on = []; for (i = 0; i < NS; i++) { if (env.sb[i].getAttribute('aria-pressed') === 'true') { on.push(i); } } return on.length === 1 ? on[0] : -1; }
function fractalNow() { var i, on = []; for (i = 0; i < env.fb.length; i++) { if (env.fb[i].getAttribute('aria-pressed') === 'true') { on.push(env.fb[i].getAttribute('data-k')); } } return on.length === 1 ? on[0] : null; }
// with every frame drawn: the line, the pressed buttons and where the slider's knob stands when the script has done with it
function note(before) {
  var i;
  for (i = before; i < env.draws.length; i++) { env.draws[i].line = lineNow(); env.draws[i].stage = stageNow(); env.draws[i].fractal = fractalNow(); env.draws[i].knob = String(env.slider.value); }
}

function drain() { var n = 0; while (env.jobs.length) { env.jobs.shift()(); n++; if (n > 200000) { throw new Error('the answers never end'); } } }
function step() {
  var i, due, q, before = env.draws.length;
  drain(); pump();
  do {
    due = null;
    for (i = 0; i < env.timers.length; i++) { if (env.timers[i].at <= env.now) { due = env.timers.splice(i, 1)[0]; break; } }
    if (due) { due.f(); drain(); pump(); }
  } while (due);
  if (env.visible && !env.opt.noScreenClock) {
    env.screenLeft -= 1;
    if (env.screenLeft <= 0) {
      env.screenLeft += env.screenEvery; q = env.screenQ; env.screenQ = [];
      for (i = 0; i < q.length; i++) { q[i].f(env.now); drain(); pump(); }
    }
  }
  note(before);
  env.now += 1;
}
function run(ms) { var i; for (i = 0; i < ms; i++) { step(); } }
function click(el) {
  var before = env.draws.length;
  try { el.onclick(); } catch (e) { env.errors.push('the script threw at a press: ' + (e && e.message ? e.message : e)); }
  note(before);
}
// the reader moves the slider: its field gets the value, then the slider tells the script (how: oninput unless given)
function move(v, how) {
  var before = env.draws.length;
  env.slider.value = String(v);
  try { env.slider[how || 'oninput'](); } catch (e) { env.errors.push('the script threw at a move of the slider: ' + (e && e.message ? e.message : e)); }
  note(before);
}
// the reader puts a finger on the knob and does not move it
function touch() {
  var before = env.draws.length;
  try { env.slider.onpointerdown(); } catch (e) { env.errors.push('the script threw at a touch of the slider: ' + (e && e.message ? e.message : e)); }
  note(before);
}

// ---------------------------------------------------------------- what is expected
function setOf(k) { return REAL.set[k]; }
function beatOf(k) { return 1000 / setOf(k).fps; }
function stageOf(k, f) { var s = setOf(k).stages, n; for (n = 0; n < s.length; n++) { if (f >= s[n].first && f <= s[n].last) { return n; } } return -1; }
function countOf(k) { return setOf(k).count; }
function firstOf(k) { return setOf(k).slider.first; }
function restOf(k) { return setOf(k).slider.rest; }
function topOf(k) { return setOf(k).slider.count - 1; }
// one whole play as a list: frame, part, how long it stays, and the slider's position (-1 before the slider moves)
function playList(k) {
  var s = setOf(k).stages, sl = setOf(k).slider, out = [], n, i, j;
  for (n = 0; n < SLIDE; n++) { for (i = s[n].first; i <= s[n].last; i++) { out.push({ f: i, n: n, ms: i === s[n].last ? setOf(k).hold[n] : beatOf(k), j: -1, hold: i === s[n].last }); } }
  for (j = 0; j < sl.count; j++) { out.push({ f: sl.first + j, n: SLIDE, ms: RUN, j: j, hold: false }); }
  for (j = sl.count - 2; j >= sl.rest; j--) { out.push({ f: sl.first + j, n: SLIDE, ms: RUN, j: j, hold: false }); }
  return out;
}
function listFrames(list) { var out = [], i; for (i = 0; i < list.length; i++) { out.push(list[i].f); } return out; }
function wholeTime(k) { var L = playList(k), t = 0, i; for (i = 0; i < L.length - 1; i++) { t += L[i].ms; } return t; }
function toRun(k) { var L = playList(k), t = 0, i; for (i = 0; i < L.length && L[i].j < 0; i++) { t += L[i].ms; } return t; }      // from the first frame to position 0 of the slider's run
function partTime(k, n) { var s = setOf(k).stages; return (s[n].last - s[n].first + 1) * beatOf(k); }
function range(a, b) { var out = [], i; for (i = a; i <= b; i++) { out.push(i); } return out; }
function framesOf(d) { var out = [], i; for (i = 0; i < d.length; i++) { out.push(d[i].f); } return out; }
function same(a, b) { var i; if (a.length !== b.length) { return false; } for (i = 0; i < a.length; i++) { if (a[i] !== b[i]) { return false; } } return true; }
function all(d, f) { var i; for (i = 0; i < d.length; i++) { if (!f(d[i], i)) { return false; } } return true; }
function brief(a) { return a.length > 14 ? a.slice(0, 6).join(',') + ',...,' + a.slice(a.length - 4).join(',') + ' (' + a.length + ')' : a.join(','); }
function noErrors(what) { check(env.errors.length === 0, what + ': nothing went wrong in the script' + (env.errors.length ? ' -- ' + env.errors.slice(0, 3).join('; ') : '')); }
// the frames drawn are frames of the list in the list's order (some may be left out)
function forwardIn(d, L) {
  var p = -1, i, a, q;
  for (i = 0; i < d.length; i++) {
    q = -1;
    for (a = p + 1; a < L.length; a++) { if (L[a].f === d[i].f) { q = a; break; } }
    if (q < 0) { return false; }
    p = q;
  }
  return true;
}
// only this one frame of fractal k was drawn, with the slider's line and button and the knob where it was put
function onlyOwn(d, k, j, knob) {
  return d.length >= 1 && all(d, function (x) { return x.k === k && x.f === firstOf(k) + j && x.line === SLIDE && x.stage === SLIDE && x.fractal === k && x.knob === knob; });
}

// one whole play of fractal k is in the draws d: every frame of the list once and in order, the right line with each,
// the holds kept, the slider's knob at the position of each frame of its run
function checkWholePlay(d, k, what, slack) {
  var L = playList(k), i, gap, okHold = true, worst = 0, worstRun = 0, t, gaps = [], knob0;
  slack = slack || 40;
  check(same(framesOf(d), listFrames(L)) && all(d, function (x) { return x.k === k; }),
        what + ': the frames of fractal ' + k + ': the parts 0 to ' + (SLIDE - 1) + ' each once and in order, then the slider\'s positions 0 up to ' + topOf(k) + ' and back down to ' + restOf(k) + ' (' + brief(framesOf(d)) + ')');
  if (d.length !== L.length) { return; }
  check(d[d.length - 1].f === firstOf(k) + restOf(k) && d[d.length - 1].line === SLIDE && d[d.length - 1].knob === String(restOf(k)),
        what + ': it ends on the frame of position ' + restOf(k) + ' with the slider\'s line, the knob at ' + d[d.length - 1].knob);
  check(all(d, function (x, i) { return x.line === L[i].n && x.stage === x.line && x.fractal === k; }), what + ': with every frame the line and the pressed button of its part, and the pressed fractal button');
  knob0 = d[0].knob;
  check(all(d, function (x, i) { return L[i].j < 0 ? x.knob === knob0 : x.knob === String(L[i].j); }),
        what + ': the knob stays where it was (' + knob0 + ') through the parts 0 to ' + (SLIDE - 1) + ' and then stands at the position of every frame of the slider\'s run');
  for (i = 0; i < L.length - 1; i++) {
    gap = d[i + 1].t - d[i].t;
    if (L[i].hold) { gaps.push(gap); if (gap < L[i].ms - 18 || gap > L[i].ms + slack) { okHold = false; } }
    else if (L[i].j < 0) { if (Math.abs(gap - L[i].ms) > worst) { worst = Math.abs(gap - L[i].ms); } }
    else { if (Math.abs(gap - RUN) > worstRun) { worstRun = Math.abs(gap - RUN); } }
  }
  check(okHold, what + ': the last frame of every part before the slider\'s stays for its hold (' + gaps.join(', ') + ' ms; the page says ' + setOf(k).hold.slice(0, SLIDE).join(', ') + ')');
  check(worst <= 18, what + ': inside a part a frame stays one beat of ' + Math.round(beatOf(k)) + ' ms (furthest off: ' + Math.round(worst) + ' ms, one frame of the screen is 17)');
  check(worstRun <= 18, what + ': in the slider\'s run a position stays ' + Math.round(RUN) + ' ms, six positions a second (furthest off: ' + Math.round(worstRun) + ' ms)');
  t = d[d.length - 1].t - d[0].t;
  check(Math.abs(t - wholeTime(k)) <= slack, what + ': from the first frame to the last frame ' + t + ' ms (the timeline says ' + Math.round(wholeTime(k)) + ')');
}

// ---------------------------------------------------------------- the trials
var K0 = REAL.order[0], K1 = REAL.order[1], K2 = REAL.order[2];
var S0 = setOf(K0).stages, F0 = firstOf(K0), R0 = restOf(K0), TOP = topOf(K0);
var d, mark, total, i, t0, seen, L, ok, v, bad;
var LONG = 0;                                        // long enough for a whole play of any fractal, with room
for (i = 0; i < REAL.order.length; i++) { if (wholeTime(REAL.order[i]) > LONG) { LONG = wholeTime(REAL.order[i]); } }
LONG = Math.ceil(LONG) + 3500;
var PART = 0, HOLD = 0;                              // long enough for any one part with its lead, and then for longer than the
for (i = 1; i < SLIDE; i++) {                        // longest hold: a play that wrongly went on or began anew would show
  if (partTime(K0, i) > PART) { PART = partTime(K0, i); } if (partTime(K2, i) > PART) { PART = partTime(K2, i); }
}
for (i = 0; i < NS; i++) { if (setOf(K0).hold[i] > HOLD) { HOLD = setOf(K0).hold[i]; } if (setOf(K2).hold[i] > HOLD) { HOLD = setOf(K2).hold[i]; } }
PART = Math.ceil(PART) + HOLD + 2500;

say('the page: ' + NS + ' parts, the buttons of the parts ' + REAL.still.join(' and ') + ' show one frame; the picture is ' + REAL.size[0] + ' x ' + REAL.size[1] + '; a whole play of the first fractal takes ' + Math.round(wholeTime(K0)) + ' ms');
check(NS === 4 && same(REAL.still, [0, SLIDE]), 'four parts; the buttons that show one frame and play nothing are those of part 0 and of the slider\'s part');
check(all(REAL.order, function (k) { var s = setOf(k).stages; return s[0].first === 0 && s[0].last === 0; }), 'part 0 is one frame for every fractal');
check(all(REAL.order, function (k) { var s = setOf(k).stages, n; for (n = 1; n < NS; n++) { if (s[n].last - s[n].first + 1 !== S0[n].last - S0[n].first + 1) { return false; } } return true; }),
      'the three fractals have the same numbers of frames in every part (' + (S0[1].last - S0[1].first + 1) + ', ' + (S0[2].last - S0[2].first + 1) + ', ' + (S0[3].last - S0[3].first + 1) + ')');
check(all(REAL.order, function (k) { var s = setOf(k).stages[SLIDE], sl = setOf(k).slider; return sl.first === s.first && sl.count === s.last - s.first + 1 && sl.count === TOP + 1 && sl.rest >= 0 && sl.rest <= TOP; }),
      'the slider of every fractal: its positions 0 to ' + TOP + ' are the frames of part ' + SLIDE + ' in their order, and it rests inside them (at ' + restOf(K0) + ', ' + restOf(K1) + ', ' + restOf(K2) + ')');
check(Math.abs(RUN - 1000 / 6) < 0.01, 'the slider moving by itself: six positions a second (' + Math.round(RUN) + ' ms a position)');

say('1. Opening');
freshPage();
check(env.draws.length === 0 && env.slider.value === '0', 'before the frames are decoded nothing is drawn over the picture that is in the page itself; the knob is at 0');
run(LONG);
noErrors('opening');
checkWholePlay(env.draws, K0, 'opening');
mark = env.draws.length; run(HOLD + 3000);
check(env.draws.length === mark && lineNow() === SLIDE && stageNow() === SLIDE && fractalNow() === K0 && env.slider.value === String(R0),
      'after the end nothing more is drawn (waited longer than the longest hold): it stays on position ' + R0 + ', the slider\'s line shows, its button is the pressed one, the knob is at ' + env.slider.value);
total = 0; for (i = 0; i < REAL.order.length; i++) { total += countOf(REAL.order[i]); }
check(env.images.length === total, 'after the first play the frames of the other fractals are decoded too (' + env.images.length + ' of ' + total + ' pictures made)');

say('2. Play');
mark = env.draws.length; click(env.play); run(LONG);
checkWholePlay(env.draws.slice(mark), K0, 'Play');
mark = env.draws.length; run(HOLD + 3000);
check(env.draws.length === mark && stageNow() === SLIDE, 'Play: it stays where the slider rests and does not begin anew');

say('3. The buttons of the two steps that play (the fractal stays, the knob stays)');
mark = env.draws.length; click(env.sb[2]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), range(S0[1].last, S0[2].last)), 'button 2: the end of part 1, then part 2 once, then it stays (' + brief(framesOf(d)) + ')');
check(all(d, function (x) { return x.line === 2 && x.stage === 2 && x.k === K0 && x.knob === String(R0); }) && lineNow() === 2, 'button 2: line 2 from its first frame on and at the end; the knob does not move');
check(d.length > 1 && Math.abs((d[1].t - d[0].t) - 350) <= 20, 'button 2: the end of the part before is shown for about a third of a second first (' + (d.length > 1 ? d[1].t - d[0].t : -1) + ' ms)');
check(d.length > 0 && env.now - d[d.length - 1].t > setOf(K0).hold[2] + 1000, 'button 2: it does not go on into the slider\'s run (nothing more drawn for ' + (d.length ? env.now - d[d.length - 1].t : -1) + ' ms; the hold there is ' + setOf(K0).hold[2] + ')');
mark = env.draws.length; click(env.sb[1]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), range(S0[0].last, S0[1].last)) && all(d, function (x) { return x.line === 1; }) && stageNow() === 1, 'button 1: the frame of part 0, then part 1 once, line 1 (' + brief(framesOf(d)) + ')');
check(d.length > 1 && Math.abs((d[1].t - d[0].t) - 350) <= 20, 'button 1: the frame of part 0 is shown for about a third of a second first (' + (d.length > 1 ? d[1].t - d[0].t : -1) + ' ms)');
mark = env.draws.length; click(env.sb[2]); run(PART); d = env.draws.slice(mark);
// the clock of a play starts with the screen's first frame after the press, so the first frame stays one beat and up to two frames of the screen
check(same(framesOf(d), range(S0[1].last, S0[2].last)) && d.length > 1 && (d[1].t - d[0].t) <= beatOf(K0) + 36,
      'button 2 pressed while the end of part 1 shows: part 2 once from there, without a wait (' + (d.length > 1 ? d[1].t - d[0].t : -1) + ' ms: one beat of ' + Math.round(beatOf(K0)) + ' and at most two frames of the screen)');
noErrors('the buttons of the steps');

say('3b. The button of part 0: one frame, nothing plays');
mark = env.draws.length; t0 = env.now; click(env.sb[0]); run(HOLD + 3000); d = env.draws.slice(mark);
check(same(framesOf(d), [S0[0].last]) && d[0].k === K0, 'button 0: the one frame of part 0 alone, nothing moves afterwards (' + brief(framesOf(d)) + ')');
check(d.length === 1 && d[0].t - t0 <= 20 && d[0].line === 0 && d[0].stage === 0 && lineNow() === 0 && stageNow() === 0 && fractalNow() === K0,
      'button 0: it shows at once, with line 0, and it is the pressed button');
mark = env.draws.length; click(env.sb[1]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), range(S0[0].last, S0[1].last)) && d.length > 1 && (d[1].t - d[0].t) <= beatOf(K0) + 36, 'button 1 while the frame of part 0 shows: part 1 once, without a wait (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.sb[2]); run(600); click(env.sb[0]); seen = env.draws.length; run(HOLD + 3000); d = env.draws.slice(seen);
check(seen - mark >= 3 && same(framesOf(d), [S0[0].last]) && lineNow() === 0 && stageNow() === 0,
      'button 0 while a step plays: the step stops and only the frame of part 0 is drawn after the press (' + brief(framesOf(env.draws.slice(mark))) + ')');
mark = env.draws.length; click(env.play); run(Math.round(toRun(K0) * 0.5)); click(env.sb[0]); seen = env.draws.length; run(LONG); d = env.draws.slice(seen);
check(seen - mark > 5 && same(framesOf(d), [S0[0].last]) && lineNow() === 0, 'button 0 in the middle of a play: the play stops, the frame of part 0 shows and stays (' + (seen - mark) + ' frames played before the press)');
mark = env.draws.length; click(env.play); run(Math.round(toRun(K0) * 0.5)); click(env.sb[1]); seen = env.draws.length; run(PART + 500); d = env.draws.slice(seen);
check(seen - mark > 5 && same(framesOf(d), range(S0[0].last, S0[1].last)) && lineNow() === 1 && stageNow() === 1,
      'button 1 in the middle of a play: the play stops, part 1 plays once and stays at its end (' + brief(framesOf(d)) + ')');
noErrors('the button of part 0');

say('3c. The button of the slider\'s part: the frame of the slider\'s present position, nothing plays');
mark = env.draws.length; click(env.sb[SLIDE]); d = env.draws.slice(mark);
check(d.length === 1 && onlyOwn(d, K0, R0, String(R0)), 'button ' + SLIDE + ': the frame of position ' + R0 + ' (where the knob stands) is drawn in the press itself, with the slider\'s line; it is the pressed button (' + brief(framesOf(d)) + ')');
run(HOLD + 3000);
check(env.draws.length === mark + 1 && env.slider.value === String(R0), 'button ' + SLIDE + ': nothing moves afterwards, the knob stays');
mark = env.draws.length; click(env.sb[1]); run(600); seen = env.draws.length; click(env.sb[SLIDE]); run(PART); d = env.draws.slice(seen);
check(seen - mark >= 3 && d.length === 1 && onlyOwn(d, K0, R0, String(R0)), 'button ' + SLIDE + ' while a step plays: the step stops and only the frame of the knob\'s position is drawn (' + brief(framesOf(env.draws.slice(mark))) + ')');
mark = env.draws.length; click(env.sb[2]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), range(S0[1].last, S0[2].last)) && d.length > 1 && Math.abs((d[1].t - d[0].t) - 350) <= 20 && all(d, function (x) { return x.line === 2; }),
      'button 2 after button ' + SLIDE + ': the end of part 1 for a third of a second, then part 2 once, line 2 (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.play); run(Math.round(toRun(K0) * 0.5)); seen = env.draws.length; click(env.sb[SLIDE]); run(LONG); d = env.draws.slice(seen);
check(seen - mark > 5 && d.length === 1 && onlyOwn(d, K0, R0, String(R0)), 'button ' + SLIDE + ' in the middle of a play: the play stops, the frame of the knob\'s position shows and stays (' + (seen - mark) + ' frames played before the press)');
noErrors('the button of the slider\'s part');

say('S1. The reader moves the slider (the frames are decoded)');
mark = env.draws.length; move(7); d = env.draws.slice(mark);
check(d.length === 1 && onlyOwn(d, K0, 7, '7'), 'moved to 7: the frame of position 7 is drawn in the move itself, with the slider\'s line and its button pressed (' + brief(framesOf(d)) + ')');
run(HOLD + 3000);
check(env.draws.length === mark + 1 && env.slider.value === '7', 'moved to 7: nothing moves afterwards and the script leaves the knob where the reader put it');
mark = env.draws.length; ok = true;
for (v = 8; v <= TOP; v++) { t0 = env.now; move(v); if (env.draws.length !== mark + (v - 7) || env.draws[env.draws.length - 1].t !== t0) { ok = false; } run(4); }
d = env.draws.slice(mark);
check(ok && same(framesOf(d), range(F0 + 8, F0 + TOP)) && all(d, function (x, i) { return x.knob === String(8 + i) && x.line === SLIDE && x.k === K0; }),
      'dragged from 8 up to ' + TOP + ', a new position every 4 ms: each position\'s frame is drawn in its own move, in order, none left out, none other (' + brief(framesOf(d)) + ')');
mark = env.draws.length;
for (v = TOP; v >= 0; v--) { move(v); }
d = env.draws.slice(mark);
check(same(framesOf(d), range(F0, F0 + TOP).reverse()) && all(d, function (x) { return x.t === env.now; }), 'dragged from ' + TOP + ' down to 0 in one instant: ' + (TOP + 1) + ' frames, in order, all at once (' + brief(framesOf(d)) + ')');
mark = env.draws.length; move(TOP); move(0); d = env.draws.slice(mark);
check(same(framesOf(d), [F0 + TOP, F0]) && d[0].knob === String(TOP) && d[1].knob === '0', 'both ends: position ' + TOP + ' is the last frame of the slider\'s part, position 0 its first (' + brief(framesOf(d)) + ')');
bad = [['', 0], ['abc', 0], ['-3', 0], ['99', TOP], ['12.4', 12], ['12.6', 13]]; ok = true; seen = [];
for (i = 0; i < bad.length; i++) { mark = env.draws.length; move(bad[i][0]); d = env.draws.slice(mark); seen.push(d.length === 1 ? d[0].f - F0 : -1); if (d.length !== 1 || d[0].f !== F0 + bad[i][1] || d[0].k !== K0) { ok = false; } }
check(ok, 'a field that holds no position ("", "abc", "-3", "99", "12.4", "12.6"): the nearest position inside the range is shown (' + seen.join(', ') + ')');
mark = env.draws.length; move(21); move(21, 'onchange'); d = env.draws.slice(mark);
check(d.length === 2 && onlyOwn(d, K0, 21, '21'), 'the knob let go (the slider tells the script once more): the same frame again, nothing else (' + brief(framesOf(d)) + ')');
mark = env.draws.length; touch(); d = env.draws.slice(mark); run(HOLD + 3000);
check(d.length === 1 && onlyOwn(d, K0, 21, '21') && env.draws.length === mark + 1, 'a finger on the knob without moving it: the frame of its position, nothing else');
noErrors('the slider moved');

say('S2. The slider moved while something plays');
mark = env.draws.length; click(env.sb[1]); run(900); seen = env.draws.length; t0 = env.now; move(20); run(PART); d = env.draws.slice(seen);
check(seen - mark >= 5 && d.length === 1 && onlyOwn(d, K0, 20, '20') && d[0].t === t0, 'while step 1 plays: the step stops, the frame of position 20 is drawn in the move, nothing after it (' + (seen - mark) + ' frames played before)');
mark = env.draws.length; click(env.play); run(Math.round(setOf(K0).hold[0] + partTime(K0, 1) + setOf(K0).hold[1] * 0.4)); seen = env.draws.length;
ok = seen > mark && env.draws[seen - 1].f === S0[1].last;
move(5); run(LONG); d = env.draws.slice(seen);
check(ok && d.length === 1 && onlyOwn(d, K0, 5, '5'), 'while the end of step 1 is held in a play: the play does not go on, only the frame of position 5 is drawn');
mark = env.draws.length; click(env.play); run(Math.round(toRun(K0) + 10.5 * RUN)); seen = env.draws.length;
ok = seen > mark && stageOf(K0, env.draws[seen - 1].f) === SLIDE && env.draws[seen - 1].knob !== '5';
t0 = env.draws[seen - 1].knob;
move(3); run(LONG); d = env.draws.slice(seen);
check(ok && d.length === 1 && onlyOwn(d, K0, 3, '3') && env.slider.value === '3', 'while the slider moves by itself (it had come to ' + t0 + '): its run stops, the frame of position 3 is drawn, and the knob stays at 3');
mark = env.draws.length; click(env.play); run(Math.round(toRun(K0) + 6.5 * RUN)); seen = env.draws.length; t0 = env.slider.value;
ok = seen > mark && stageOf(K0, env.draws[seen - 1].f) === SLIDE;
touch(); run(LONG); d = env.draws.slice(seen);
check(ok && d.length === 1 && onlyOwn(d, K0, parseInt(t0, 10), t0) && env.slider.value === t0, 'a finger on the knob while the slider moves by itself: the run stops where it is (position ' + t0 + ') and the knob no longer moves');
noErrors('the slider moved while something plays');

say('S3. After the reader\'s own move: the fractal buttons, the button of the slider\'s part, Play');
move(12); mark = env.draws.length; click(env.fb[1]); d = env.draws.slice(mark);
check(d.length === 1 && onlyOwn(d, K1, 12, '12'), 'a fractal button while the reader\'s own height shows: the other fractal at the same position 12, drawn in the press, nothing plays (' + brief(framesOf(d)) + ')');
run(HOLD + 3000);
check(env.draws.length === mark + 1 && env.slider.value === '12' && fractalNow() === K1, 'the slider keeps its position, the pressed fractal button is the new one, nothing moves afterwards');
mark = env.draws.length; move(25); click(env.fb[2]); d = env.draws.slice(mark);
check(d.length === 2 && d[0].k === K1 && d[0].f === firstOf(K1) + 25 && d[1].k === K2 && d[1].f === firstOf(K2) + 25 && d[1].fractal === K2 && d[1].knob === '25',
      'moved to 25, then the third fractal: position 25 of the second fractal, then position 25 of the third');
mark = env.draws.length; click(env.sb[SLIDE]); d = env.draws.slice(mark);
check(d.length === 1 && onlyOwn(d, K2, 25, '25'), 'button ' + SLIDE + ' after a change of fractal: the frame of position 25 of the fractal that shows');
mark = env.draws.length; click(env.play); run(LONG);
checkWholePlay(env.draws.slice(mark), K2, '"Play" after the reader\'s own move');
mark = env.draws.length; click(env.fb[0]); run(LONG);
checkWholePlay(env.draws.slice(mark), K0, 'a fractal button after "Play"');
move(9); mark = env.draws.length; click(env.sb[1]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), range(S0[0].last, S0[1].last)) && all(d, function (x) { return x.line === 1 && x.knob === '9'; }), 'moved to 9, then button 1: step 1 plays once, the knob stays at 9 (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.fb[1]); run(LONG);
checkWholePlay(env.draws.slice(mark), K1, 'a fractal button after a button of a step');
noErrors('after the reader\'s own move');

say('S4. The slider moved before the frames are decoded');
freshPage({ loadMs: 400 });
run(100); move(10);
check(env.draws.length === 0 && lineNow() === SLIDE && stageNow() === SLIDE, 'moved to 10 while the first frames are decoded: nothing is drawn yet, the slider\'s line and button are marked at once');
run(LONG);
check(env.draws.length === 1 && onlyOwn(env.draws, K0, 10, '10'), 'when they are decoded only the frame of position 10 is drawn: the opening play does not begin (' + brief(framesOf(env.draws)) + ')');
noErrors('the slider before decoding');
freshPage({ loadMs: 400 });
run(100); move(10); run(20); move(22); run(LONG);
check(env.draws.length === 1 && onlyOwn(env.draws, K0, 22, '22'), 'moved twice before the frames are decoded: only the frame of the last position, once (' + brief(framesOf(env.draws)) + ')');
noErrors('the slider twice before decoding');
freshPage({ loadMs: 300 });
run(100); click(env.fb[2]); run(10); move(4);
check(env.draws.length === 0 && fractalNow() === K2, 'a fractal button, then the slider, before anything is decoded: nothing drawn yet, the pressed fractal button is the new one');
run(LONG);
check(env.draws.length === 1 && onlyOwn(env.draws, K2, 4, '4'), 'then only the frame of position 4 of the new fractal (' + brief(framesOf(env.draws)) + ')');
noErrors('fractal button then slider before decoding');
freshPage({ loadMs: 300 });
run(1000); move(6); mark = env.draws.length; click(env.fb[2]);
check(env.draws.length === mark && fractalNow() === K2 && env.draws[mark - 1].k === K0 && env.draws[mark - 1].f === F0 + 6, 'the slider at 6, then a fractal whose frames are not decoded yet: the frame before stays on the picture, the pressed fractal button changes at once');
run(LONG); d = env.draws.slice(mark);
check(d.length === 1 && onlyOwn(d, K2, 6, '6'), 'when they are decoded: the frame of position 6 of the new fractal, once, nothing plays (' + brief(framesOf(d)) + ')');
noErrors('slider then fractal button before decoding');

say('4. A fractal button while another fractal plays; its frames are not decoded yet');
freshPage({ loadMs: 400 });
run(Math.round(400 + setOf(K0).hold[0] + 10 * beatOf(K0))); mark = env.draws.length; t0 = env.now;
check(mark > 3 && env.draws[mark - 1].k === K0, 'the first fractal is in the middle of its play (' + mark + ' frames drawn)');
click(env.fb[1]);
check(fractalNow() === K1, 'the pressed fractal button changes at once');
run(390);
check(env.draws.length === mark, 'while the new frames are decoded nothing is drawn: the frame before stays on the picture, and the old play has stopped');
run(LONG + 500); d = env.draws.slice(mark);
checkWholePlay(d, K1, 'the second fractal');
noErrors('fractal button');

say('5. Two fractal buttons one after the other, faster than the decoding');
freshPage({ loadMs: 300 });
run(1000); mark = env.draws.length; click(env.fb[2]); run(50); click(env.fb[1]); run(LONG + 500); d = env.draws.slice(mark);
checkWholePlay(d, K1, 'the fractal pressed last');
noErrors('two fractal buttons');

say('6. A fractal button, then a button of a part before its frames are decoded');
freshPage({ loadMs: 300 });
run(100); mark = env.draws.length; click(env.fb[2]); run(10); click(env.sb[2]); run(PART + 500); d = env.draws.slice(mark);
check(same(framesOf(d), range(setOf(K2).stages[1].last, setOf(K2).stages[2].last)) && all(d, function (x) { return x.k === K2 && x.line === 2; }) && fractalNow() === K2,
      'only part 2 of the new fractal plays, nothing of the first fractal after the press (' + brief(framesOf(d)) + ')');
noErrors('fractal then step');
freshPage({ loadMs: 300 });
run(100); mark = env.draws.length; click(env.fb[1]); run(10); click(env.sb[0]); run(HOLD + 3000); d = env.draws.slice(mark);
check(same(framesOf(d), [setOf(K1).stages[0].last]) && d[0].k === K1 && d[0].line === 0 && fractalNow() === K1 && stageNow() === 0,
      'a fractal button, then button 0 before its frames are decoded: only the frame of part 0 of the new fractal is drawn (' + brief(framesOf(d)) + ')');
click(env.fb[2]); run(LONG + 500); d = env.draws.slice(mark + 1);
checkWholePlay(d, K2, 'a fractal button while the frame of part 0 shows');
noErrors('fractal then button 0');
freshPage({ loadMs: 300 });
run(100); click(env.fb[1]); run(10); click(env.sb[SLIDE]); run(LONG);
check(env.draws.length === 1 && onlyOwn(env.draws, K1, 0, '0'), 'a fractal button, then button ' + SLIDE + ' before its frames are decoded: only the frame of the knob\'s position (0) of the new fractal (' + brief(framesOf(env.draws)) + ')');
noErrors('fractal then the slider\'s button');

say('7. Play pressed three times, the first in the middle of a play');
freshPage();
run(Math.round(wholeTime(K0) * 0.6)); click(env.play); run(300); click(env.play); run(100); click(env.play);
mark = env.draws.length; run(LONG);
checkWholePlay(env.draws.slice(mark), K0, 'the last press');
noErrors('Play three times');

say('8. The page is hidden in the middle of a play (the screen asks for no frames), then seen again');
freshPage();
run(Math.round(setOf(K0).hold[0] + 12 * beatOf(K0))); mark = env.draws.length; env.visible = false; run(10000);
check(mark > 3 && env.draws.length === mark, 'hidden: nothing is drawn (' + mark + ' frames were drawn before)');
env.visible = true; run(LONG);
check(same(framesOf(env.draws), listFrames(playList(K0))), 'seen again: it takes up where it was, no frame left out (' + brief(framesOf(env.draws)) + ')');
freshPage();
run(Math.round(toRun(K0) + 8.5 * RUN)); mark = env.draws.length; env.visible = false; run(10000);
check(env.draws.length === mark && stageOf(K0, env.draws[mark - 1].f) === SLIDE, 'hidden while the slider moves by itself: nothing is drawn, the knob waits at ' + env.slider.value);
env.visible = true; run(LONG);
check(same(framesOf(env.draws), listFrames(playList(K0))) && env.slider.value === String(R0), 'seen again: the slider\'s run takes up where it was, no position left out, and comes to rest at ' + R0);
noErrors('hidden');

say('9. A slow screen (4 frames a second)');
freshPage(); env.screenEvery = 250; run(LONG + 5000); d = env.draws; L = playList(K0);
check(forwardIn(d, L) && d[d.length - 1].f === F0 + R0 && env.slider.value === String(R0), 'frames only forward along the play, ending where the slider rests (' + d.length + ' of ' + L.length + ' drawn)');
seen = {}; all(d, function (x) { seen[x.f] = true; return true; });
t0 = true; for (i = 0; i < SLIDE; i++) { if (!seen[S0[i].last]) { t0 = false; } }
check(t0, 'the last frame of every part before the slider\'s is shown');
check(Math.abs((d[d.length - 1].t - d[0].t) - wholeTime(K0)) <= 520, 'the play takes its time, not longer (' + (d[d.length - 1].t - d[0].t) + ' ms against ' + Math.round(wholeTime(K0)) + ')');
check(all(d, function (x) { return x.line === stageOf(K0, x.f) && (x.line !== SLIDE || x.knob === String(x.f - F0)); }), 'the line belongs to the frame every time, and in the slider\'s run the knob stands at the frame\'s position');
noErrors('slow screen');

say('10. A browser without the screen\'s clock (timers instead)');
freshPage({ noScreenClock: true }); run(LONG + 1000);
check(same(framesOf(env.draws), listFrames(playList(K0))), 'every frame of the play once and in order (' + brief(framesOf(env.draws)) + ')');
noErrors('timers');

say('11. Decoding that misbehaves');
freshPage({ decode: 'never' }); run(1400);
check(env.draws.length === 0, 'decoding never answers: nothing is drawn for the first 1.4 s (the picture in the page itself shows)');
run(LONG + 1000);
check(same(framesOf(env.draws), listFrames(playList(K0))), 'decoding never answers: after 1.5 s the play runs all the same (' + brief(framesOf(env.draws)) + ')');
noErrors('decoding never answers');
freshPage({ decode: 'reject' }); run(LONG);
check(same(framesOf(env.draws), listFrames(playList(K0))), 'decoding says no: the play runs all the same'); noErrors('decoding says no');
freshPage({ decode: 'throw' }); run(LONG);
check(same(framesOf(env.draws), listFrames(playList(K0))), 'decoding throws: the play runs all the same'); noErrors('decoding throws');
freshPage({ noDecode: true }); run(LONG);
check(same(framesOf(env.draws), listFrames(playList(K0))), 'a browser that cannot decode ahead: the play runs all the same'); noErrors('no decoding ahead');

say('12. One frame is broken');
i = {}; i['K' + K0 + 'F5'] = true; freshPage({ broken: i }); run(LONG);
d = listFrames(playList(K0)); d.splice(5, 1);
check(same(framesOf(env.draws), d), 'the broken frame is left out, the frame before it stays in its place, the rest plays (' + brief(framesOf(env.draws)) + ')');
noErrors('broken frame');
i = {}; i['K' + K0 + 'F' + (F0 + R0)] = true; freshPage({ broken: i }); run(LONG);
L = listFrames(playList(K0)); d = [];
for (v = 0; v < L.length; v++) { if (L[v] !== F0 + R0) { d.push(L[v]); } }
check(same(framesOf(env.draws), d) && lineNow() === SLIDE && env.slider.value === String(R0),
      'the frame of the position the slider rests at is broken: the play ends on the frame of the position before it, with the slider\'s line, the knob at its rest (' + brief(framesOf(env.draws)) + ')');
mark = env.draws.length; move(R0); d = env.draws.slice(mark);
check(d.length === 0 && lineNow() === SLIDE, 'the slider moved to the broken position: nothing is drawn, the frame before stays');
noErrors('broken rest frame');

say('13. The page comes back to the front');
freshPage(); run(LONG); mark = env.draws.length;
check(typeof env.docHandlers.visibilitychange === 'function', 'the script listens for the page being seen again');
if (env.docHandlers.visibilitychange) { env.docHandlers.visibilitychange(); }
check(env.draws.length === mark + 1 && env.draws[mark].f === F0 + R0 && env.draws[mark].k === K0, 'the frame that shows (the position the slider rests at) is drawn once more');
noErrors('back to the front');

say('');
say(holds + ' hold, ' + fails + ' fail');
WScript.Quit(fails ? 1 : 0);
