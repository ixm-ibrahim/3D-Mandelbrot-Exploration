// try_page_harness.js : the page's script run on a made-up page, without a browser (Windows' own script host, old JScript).
// try_page.py fills in the two marked places from the built page and runs this file.
// What is made up: the clock, the screen's frames (requestAnimationFrame), timers, promises, pictures that load and
// decode, the canvas, the buttons and the lines. What is real: the page's script, word for word, and the page's
// parts, holds and frames per second. No picture is really decoded and nothing is laid out or drawn.
// The parts are numbered 0 (the opening picture, one frame) and 1 to 3 (the three steps); how many there are and
// which buttons show one frame only is read from the page. The button of part 0 is the only one that plays nothing.
// The see-through switch is a button with the state "pressed" (it says "on") or not (it says "off"); the two frames
// it shows are read from the page. Which of its two wordings the page's style shows is not tried here.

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

var NS = REAL.set[REAL.order[0]].stages.length;     // how many parts: the opening picture and the steps
var LAST = NS - 1;                                  // the last step: a play ends on its last frame

function freshPage(opt) {
  var i, k;
  env = { now: 0, visible: true, screenEvery: 1000 / 60, screenLeft: 0, screenQ: [], timers: [], jobs: [], images: [], begunCount: 0, draws: [], errors: [],
          nextId: 1, opt: opt || {}, docHandlers: {}, els: {}, lines: [], fb: [], sb: [] };
  for (i = 0; i < NS; i++) { env.lines.push(new El({ 'data-n': String(i) })); env.sb.push(new El({ 'data-n': String(i), 'aria-pressed': i === 0 ? 'true' : 'false' })); }
  env.lines[0].className = 'on';
  env.sw = new El({ id: 'switch', 'aria-pressed': 'false' }); env.sb.push(env.sw); env.els['switch'] = env.sw;
  env.play = new El({ id: 'play' }); env.sb.push(env.play);
  for (i = 0; i < REAL.order.length; i++) { env.fb.push(new El({ 'data-k': REAL.order[i], 'aria-pressed': i === 0 ? 'true' : 'false' })); }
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
          env.draws.push({ t: env.now, k: fr.k, f: fr.f, line: -9, stage: -9, fractal: null, sw: null });
        }
      };
    }
  };
  document.hidden = false;
  window.requestAnimationFrame = env.opt.noScreenClock ? null : function (f) { var id = env.nextId++; env.screenQ.push({ id: id, f: f }); return id; };
  window.cancelAnimationFrame = env.opt.noScreenClock ? null : function (id) { var j; for (j = 0; j < env.screenQ.length; j++) { if (env.screenQ[j].id === id) { env.screenQ.splice(j, 1); return; } } };
  window.setTimeout = function (f, ms) { var id = env.nextId++; env.timers.push({ id: id, at: env.now + (ms || 0), f: f }); return id; };
  window.clearTimeout = function (id) { var j; for (j = 0; j < env.timers.length; j++) { if (env.timers[j].id === id) { env.timers.splice(j, 1); return; } } };
  SLIDE_DATA = { order: REAL.order.slice(0), size: REAL.size.slice(0), still: REAL.still.slice(0), set: {} };
  for (i = 0; i < REAL.order.length; i++) {
    k = REAL.order[i];
    SLIDE_DATA.set[k] = { mime: REAL.set[k].mime, fps: REAL.set[k].fps, stages: REAL.set[k].stages, hold: REAL.set[k].hold, sw: { off: REAL.set[k].sw.off, on: REAL.set[k].sw.on }, frames: [] };
    for (var j = 0; j < REAL.set[k].count; j++) { SLIDE_DATA.set[k].frames.push('K' + k + 'F' + j); }
  }
  try { pageScript(); } catch (e) { env.errors.push('the script threw at the start: ' + (e && e.message ? e.message : e)); }
}

function lineNow() { var i, on = []; for (i = 0; i < NS; i++) { if (env.lines[i].className === 'on') { on.push(i); } } return on.length === 1 ? on[0] : -1; }
function stageNow() { var i, on = []; for (i = 0; i < NS; i++) { if (env.sb[i].getAttribute('aria-pressed') === 'true') { on.push(i); } } return on.length === 1 ? on[0] : -1; }
function fractalNow() { var i, on = []; for (i = 0; i < env.fb.length; i++) { if (env.fb[i].getAttribute('aria-pressed') === 'true') { on.push(env.fb[i].getAttribute('data-k')); } } return on.length === 1 ? on[0] : null; }
function switchNow() { var a = env.sw.getAttribute('aria-pressed'); return a === 'true' ? 'on' : (a === 'false' ? 'off' : 'neither'); }
function stamp(from) { var i; for (i = from; i < env.draws.length; i++) { env.draws[i].line = lineNow(); env.draws[i].stage = stageNow(); env.draws[i].fractal = fractalNow(); env.draws[i].sw = switchNow(); } }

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
  stamp(before);
  env.now += 1;
}
function run(ms) { var i; for (i = 0; i < ms; i++) { step(); } }
function click(el) {
  var before = env.draws.length, i;
  try { el.onclick(); } catch (e) { env.errors.push('the script threw at a press: ' + (e && e.message ? e.message : e)); }
  stamp(before);
}

// ---------------------------------------------------------------- what is expected
function setOf(k) { return REAL.set[k]; }
function beatOf(k) { return 1000 / setOf(k).fps; }
function stageOf(k, f) { var s = setOf(k).stages, n; for (n = 0; n < s.length; n++) { if (f >= s[n].first && f <= s[n].last) { return n; } } return -1; }
function countOf(k) { return setOf(k).count; }
function swOf(k) { return setOf(k).sw; }
function wholeTime(k) { var s = setOf(k).stages, n, t = 0; for (n = 0; n < NS; n++) { t += (s[n].last - s[n].first) * beatOf(k) + (n < NS - 1 ? setOf(k).hold[n] : 0); } return t; }
function partTime(k, n) { var s = setOf(k).stages; return (s[n].last - s[n].first + 1) * beatOf(k); }
function range(a, b) { var out = [], i; for (i = a; i <= b; i++) { out.push(i); } return out; }
function framesOf(d) { var out = [], i; for (i = 0; i < d.length; i++) { out.push(d[i].f); } return out; }
function same(a, b) { var i; if (a.length !== b.length) { return false; } for (i = 0; i < a.length; i++) { if (a[i] !== b[i]) { return false; } } return true; }
function all(d, f) { var i; for (i = 0; i < d.length; i++) { if (!f(d[i], i)) { return false; } } return true; }
function brief(a) { return a.length > 14 ? a.slice(0, 6).join(',') + ',...,' + a.slice(a.length - 4).join(',') + ' (' + a.length + ')' : a.join(','); }
function noErrors(what) { check(env.errors.length === 0, what + ': nothing went wrong in the script' + (env.errors.length ? ' -- ' + env.errors.slice(0, 3).join('; ') : '')); }

// one whole play of fractal k is in the draws d: every frame once and in order, the right line with each, the holds kept
function checkWholePlay(d, k, what, slack) {
  var s = setOf(k).stages, n, i, gap, ok = true, worst = 0, t, gaps = [];
  slack = slack || 40;
  check(same(framesOf(d), range(0, countOf(k) - 1)) && all(d, function (x) { return x.k === k; }), what + ': the frames of fractal ' + k + ' from part 0 to the end of part ' + LAST + ', each once and in order (' + brief(framesOf(d)) + ')');
  if (d.length !== countOf(k)) { return; }
  check(d[d.length - 1].f === s[LAST].last && d[d.length - 1].line === LAST, what + ': it ends on the last frame of part ' + LAST + ' with that part\'s line');
  check(all(d, function (x) { return x.line === stageOf(k, x.f) && x.stage === x.line && x.fractal === k; }), what + ': with every frame the line and the pressed button of its part, and the pressed fractal button');
  check(all(d, function (x) { return x.sw === (x.f === swOf(k).on ? 'on' : 'off'); }) && switchNow() === 'on', what + ': the switch says "off" with every frame but the last and "on" with the last (frame ' + swOf(k).on + ')');
  for (n = 0; n < NS - 1; n++) { gap = d[s[n].last + 1].t - d[s[n].last].t; gaps.push(gap); if (gap < setOf(k).hold[n] - 18 || gap > setOf(k).hold[n] + slack) { ok = false; } }
  check(ok, what + ': the last frame of every part before the last stays for its hold (' + gaps.join(', ') + ' ms; the page says ' + setOf(k).hold.slice(0, NS - 1).join(', ') + ')');
  for (i = 1; i < d.length; i++) { if (stageOf(k, d[i - 1].f) === stageOf(k, d[i].f)) { gap = d[i].t - d[i - 1].t; if (Math.abs(gap - beatOf(k)) > worst) { worst = Math.abs(gap - beatOf(k)); } } }
  check(worst <= 18, what + ': inside a part a frame stays one beat of ' + Math.round(beatOf(k)) + ' ms (furthest off: ' + Math.round(worst) + ' ms, one frame of the screen is 17)');
  t = d[d.length - 1].t - d[0].t;
  check(Math.abs(t - wholeTime(k)) <= slack, what + ': from the first frame to the last frame ' + t + ' ms (the timeline says ' + Math.round(wholeTime(k)) + ')');
}

// ---------------------------------------------------------------- the trials
var K0 = REAL.order[0], K1 = REAL.order[1], K2 = REAL.order[2];
var S0 = setOf(K0).stages, d, mark, total, i, t0, seen;
var LONG = 0;                                        // long enough for a whole play of any fractal, with room
for (i = 0; i < REAL.order.length; i++) { if (wholeTime(REAL.order[i]) > LONG) { LONG = wholeTime(REAL.order[i]); } }
LONG = Math.ceil(LONG) + 3500;
var PART = 0, HOLD = 0;                              // long enough for any one part with its lead, and then for longer than the
for (i = 1; i < NS; i++) {                           // longest hold: a play that wrongly went on or began anew would show
  if (partTime(K0, i) > PART) { PART = partTime(K0, i); } if (partTime(K2, i) > PART) { PART = partTime(K2, i); }
  if (setOf(K0).hold[i] > HOLD) { HOLD = setOf(K0).hold[i]; } if (setOf(K2).hold[i] > HOLD) { HOLD = setOf(K2).hold[i]; }
}
PART = Math.ceil(PART) + HOLD + 2500;

say('the page: ' + NS + ' parts, the button of part ' + REAL.still.join(' and ') + ' shows one frame; the picture is ' + REAL.size[0] + ' x ' + REAL.size[1] + '; a whole play of the first fractal takes ' + Math.round(wholeTime(K0)) + ' ms');
check(NS === 4 && same(REAL.still, [0]), 'four parts, and the only button that shows one frame and plays nothing is that of part 0');
check(all(REAL.order, function (k) { var s = setOf(k).stages; return s[0].first === 0 && s[0].last === 0; }), 'part 0 is one frame for every fractal');
check(all(REAL.order, function (k) { var s = setOf(k).stages, n; for (n = 1; n < NS; n++) { if (s[n].last - s[n].first + 1 !== S0[n].last - S0[n].first + 1) { return false; } } return true; }),
      'the three fractals have the same numbers of frames in every part (' + (S0[1].last - S0[1].first + 1) + ', ' + (S0[2].last - S0[2].first + 1) + ', ' + (S0[3].last - S0[3].first + 1) + ')');

say('1. Opening');
freshPage();
check(env.draws.length === 0, 'before the frames are decoded nothing is drawn over the picture that is in the page itself');
run(LONG);
noErrors('opening');
checkWholePlay(env.draws, K0, 'opening');
mark = env.draws.length; run(HOLD + 3000);
check(env.draws.length === mark && lineNow() === LAST && stageNow() === LAST && fractalNow() === K0, 'after the end nothing more is drawn (waited longer than the last hold): it stays on the end of part ' + LAST + ', its line shows, its button is the pressed one');
total = 0; for (i = 0; i < REAL.order.length; i++) { total += countOf(REAL.order[i]); }
check(env.images.length === total, 'after the first play the frames of the other fractals are decoded too (' + env.images.length + ' of ' + total + ' pictures made)');

say('2. Play');
mark = env.draws.length; click(env.play); run(LONG);
checkWholePlay(env.draws.slice(mark), K0, 'Play');
mark = env.draws.length; run(HOLD + 3000);
check(env.draws.length === mark && stageNow() === LAST, 'Play: it stays at the end of part ' + LAST + ' and does not begin anew');

say('3. The buttons of the three steps (the fractal stays)');
mark = env.draws.length; click(env.sb[2]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), range(S0[1].last, S0[2].last)), 'button 2: the end of part 1, then part 2 once, then it stays (' + brief(framesOf(d)) + ')');
check(all(d, function (x) { return x.line === 2 && x.stage === 2 && x.k === K0; }) && lineNow() === 2, 'button 2: line 2 from its first frame on and at the end');
check(d.length > 1 && Math.abs((d[1].t - d[0].t) - 350) <= 20, 'button 2: the end of the part before is shown for about a third of a second first (' + (d.length > 1 ? d[1].t - d[0].t : -1) + ' ms)');
check(d.length > 0 && env.now - d[d.length - 1].t > setOf(K0).hold[2] + 1000, 'button 2: it does not go on into part 3 (nothing more drawn for ' + (d.length ? env.now - d[d.length - 1].t : -1) + ' ms; the hold there is ' + setOf(K0).hold[2] + ')');
mark = env.draws.length; click(env.sb[3]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), range(S0[2].last, S0[3].last)) && all(d, function (x) { return x.line === 3; }), 'button 3 pressed while the end of part 2 shows: part 3 once from there, line 3 (' + brief(framesOf(d)) + ')');
// the clock of a play starts with the screen's first frame after the press, so the first frame stays one beat and up to two frames of the screen
check(d.length > 1 && (d[1].t - d[0].t) <= beatOf(K0) + 36, 'button 3: no wait when the picture already shows the end of the part before (' + (d.length > 1 ? d[1].t - d[0].t : -1) + ' ms: one beat of ' + Math.round(beatOf(K0)) + ' and at most two frames of the screen)');
check(d.length > 0 && d[d.length - 1].f === S0[3].last && stageNow() === 3 && env.now - d[d.length - 1].t > setOf(K0).hold[3] + 1000,
      'button 3: it stays on the last frame (nothing more drawn for ' + (d.length ? env.now - d[d.length - 1].t : -1) + ' ms; the hold there is ' + setOf(K0).hold[3] + ')');
mark = env.draws.length; click(env.sb[1]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), range(S0[0].last, S0[1].last)) && all(d, function (x) { return x.line === 1; }) && stageNow() === 1, 'button 1: the frame of part 0, then part 1 once, line 1 (' + brief(framesOf(d)) + ')');
check(d.length > 1 && Math.abs((d[1].t - d[0].t) - 350) <= 20, 'button 1: the frame of part 0 is shown for about a third of a second first (' + (d.length > 1 ? d[1].t - d[0].t : -1) + ' ms)');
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
mark = env.draws.length; click(env.sb[3]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), range(S0[2].last, S0[3].last)) && all(d, function (x) { return x.line === 3; }) && d.length > 1 && Math.abs((d[1].t - d[0].t) - 350) <= 20,
      'button 3 after button 0: the end of part 2 for a third of a second, then part 3 once, line 3 (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.sb[0]); run(500); click(env.play); seen = env.draws.length; run(LONG);
checkWholePlay(env.draws.slice(seen), K0, '"Play" while the frame of part 0 shows');
mark = env.draws.length; click(env.play); run(Math.round(wholeTime(K0) * 0.5)); click(env.sb[0]); seen = env.draws.length; run(LONG); d = env.draws.slice(seen);
check(seen - mark > 5 && same(framesOf(d), [S0[0].last]) && lineNow() === 0, 'button 0 in the middle of a play: the play stops, the frame of part 0 shows and stays (' + (seen - mark) + ' frames played before the press)');
mark = env.draws.length; click(env.play); run(Math.round(wholeTime(K0) * 0.5)); click(env.sb[1]); seen = env.draws.length; run(PART + 500); d = env.draws.slice(seen);
check(seen - mark > 5 && same(framesOf(d), range(S0[0].last, S0[1].last)) && lineNow() === 1 && stageNow() === 1,
      'button 1 in the middle of a play: the play stops, part 1 plays once and stays at its end (' + brief(framesOf(d)) + ')');
noErrors('the button of part 0');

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
check(same(framesOf(env.draws), range(0, countOf(K0) - 1)), 'seen again: it takes up where it was, no frame left out (' + brief(framesOf(env.draws)) + ')');
noErrors('hidden');

say('9. A slow screen (4 frames a second)');
freshPage(); env.screenEvery = 250; run(LONG + 5000); d = env.draws;
check(all(d, function (x, i) { return i === 0 || x.f > d[i - 1].f; }) && d[d.length - 1].f === countOf(K0) - 1, 'frames only forward, ending on the last (' + d.length + ' of ' + countOf(K0) + ' drawn)');
seen = {}; all(d, function (x) { seen[x.f] = true; return true; });
t0 = true; for (i = 0; i < NS; i++) { if (!seen[S0[i].last]) { t0 = false; } }
check(t0, 'the last frame of every part is shown');
check(Math.abs((d[d.length - 1].t - d[0].t) - wholeTime(K0)) <= 520, 'the play takes its time, not longer (' + (d[d.length - 1].t - d[0].t) + ' ms against ' + Math.round(wholeTime(K0)) + ')');
check(all(d, function (x) { return x.line === stageOf(K0, x.f); }), 'the line belongs to the frame every time');
noErrors('slow screen');

say('10. A browser without the screen\'s clock (timers instead)');
freshPage({ noScreenClock: true }); run(LONG + 1000);
check(same(framesOf(env.draws), range(0, countOf(K0) - 1)), 'every frame once and in order (' + brief(framesOf(env.draws)) + ')');
noErrors('timers');

say('11. Decoding that misbehaves');
freshPage({ decode: 'never' }); run(1400);
check(env.draws.length === 0, 'decoding never answers: nothing is drawn for the first 1.4 s (the picture in the page itself shows)');
run(LONG + 1000);
check(same(framesOf(env.draws), range(0, countOf(K0) - 1)), 'decoding never answers: after 1.5 s the play runs all the same (' + brief(framesOf(env.draws)) + ')');
noErrors('decoding never answers');
freshPage({ decode: 'reject' }); run(LONG);
check(same(framesOf(env.draws), range(0, countOf(K0) - 1)), 'decoding says no: the play runs all the same'); noErrors('decoding says no');
freshPage({ decode: 'throw' }); run(LONG);
check(same(framesOf(env.draws), range(0, countOf(K0) - 1)), 'decoding throws: the play runs all the same'); noErrors('decoding throws');
freshPage({ noDecode: true }); run(LONG);
check(same(framesOf(env.draws), range(0, countOf(K0) - 1)), 'a browser that cannot decode ahead: the play runs all the same'); noErrors('no decoding ahead');

say('12. One frame is broken');
i = {}; i['K' + K0 + 'F5'] = true; freshPage({ broken: i }); run(LONG);
d = range(0, countOf(K0) - 1); d.splice(5, 1);
check(same(framesOf(env.draws), d), 'the broken frame is left out, the frame before it stays in its place, the rest plays (' + brief(framesOf(env.draws)) + ')');
noErrors('broken frame');
i = {}; i['K' + K0 + 'F' + S0[LAST].last] = true; freshPage({ broken: i }); run(LONG);
check(same(framesOf(env.draws), range(0, countOf(K0) - 2)) && lineNow() === LAST, 'the very last frame is broken: the play ends on the frame before it, with the line of part ' + LAST + ' (' + brief(framesOf(env.draws)) + ')');
noErrors('broken last frame');

say('13. The page comes back to the front');
freshPage(); run(LONG); mark = env.draws.length;
check(typeof env.docHandlers.visibilitychange === 'function', 'the script listens for the page being seen again');
if (env.docHandlers.visibilitychange) { env.docHandlers.visibilitychange(); }
check(env.draws.length === mark + 1 && env.draws[mark].f === countOf(K0) - 1 && env.draws[mark].k === K0, 'the frame that shows (the end of part ' + LAST + ') is drawn once more');
noErrors('back to the front');

say('14. The see-through switch at the end of a play');
var ON0 = swOf(K0).on, OFF0 = swOf(K0).off;
check(all(REAL.order, function (k) { return swOf(k).off === setOf(k).stages[1].last && swOf(k).on === setOf(k).stages[LAST].last; }),
      'for every fractal the switch\'s two frames are the last frame of part 1 (off: frame ' + OFF0 + ') and the last frame of part ' + LAST + ' (on: frame ' + ON0 + ')');
freshPage();
check(switchNow() === 'off', 'when the page opens the switch says "off"');
run(LONG);
check(switchNow() === 'on' && env.draws[env.draws.length - 1].f === ON0, 'after the opening play has run to its end the switch says "on"');
mark = env.draws.length; t0 = env.now; click(env.sw);
check(switchNow() === 'off', 'a press at the end of the play: the switch says "off" at once');
run(HOLD + 3000); d = env.draws.slice(mark);
check(same(framesOf(d), [OFF0]) && d[0].k === K0 && d[0].t - t0 <= 20, 'the whole shape without the haze (frame ' + OFF0 + ') shows at once and nothing moves afterwards (' + brief(framesOf(d)) + ')');
check(d.length === 1 && d[0].sw === 'off' && lineNow() === 1 && stageNow() === 1 && fractalNow() === K0, 'with it the line and the pressed button of part 1');
mark = env.draws.length; t0 = env.now; click(env.sw); run(HOLD + 3000); d = env.draws.slice(mark);
check(same(framesOf(d), [ON0]) && d[0].t - t0 <= 20 && switchNow() === 'on' && lineNow() === LAST && stageNow() === LAST,
      'a press again: the frame with the haze (frame ' + ON0 + ') at once, the switch says "on", line and button of part ' + LAST + ', nothing moves afterwards (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.sw); click(env.sw);
check(switchNow() === 'on', 'two presses with nothing between them: the switch says what it said before ("on")');
run(HOLD + 3000); d = env.draws.slice(mark);
check(same(framesOf(d), [ON0]) && lineNow() === LAST && stageNow() === LAST && switchNow() === 'on', 'two presses with nothing between them: only the frame with the haze is drawn, and it stays (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.sw); run(2); click(env.sw); run(HOLD + 3000); d = env.draws.slice(mark);
check(same(framesOf(d), [OFF0, ON0]) && switchNow() === 'on' && lineNow() === LAST, 'two presses 2 ms apart: without the haze, then with it, and it stays (' + brief(framesOf(d)) + ')');
mark = env.draws.length; for (i = 0; i < 7; i++) { click(env.sw); run(30); } run(HOLD + 3000); d = env.draws.slice(mark);
check(d.length === 7 && all(d, function (x, j) { return x.f === (j % 2 === 0 ? OFF0 : ON0) && x.sw === (j % 2 === 0 ? 'off' : 'on') && x.line === (j % 2 === 0 ? 1 : LAST) && x.stage === x.line; }) && switchNow() === 'off',
      'seven presses 30 ms apart: the two frames in turn, each with its own line, button and wording; it ends "off" (' + brief(framesOf(d)) + ')');
noErrors('the switch at the end of a play');

say('15. The switch in the middle of a play');
freshPage(); run(Math.round(setOf(K0).hold[0] + 15 * beatOf(K0))); mark = env.draws.length;
check(mark > 5 && switchNow() === 'off', 'a play is on its way (' + mark + ' frames drawn), the switch says "off"');
click(env.sw); run(LONG); d = env.draws.slice(mark);
check(same(framesOf(d), [ON0]) && switchNow() === 'on' && lineNow() === LAST && stageNow() === LAST,
      'a press: the play stops, the frame with the haze shows and stays (drawn after the press: ' + brief(framesOf(d)) + '; waited longer than a whole play)');
mark = env.draws.length; click(env.sw); run(500); click(env.play); seen = env.draws.length; run(LONG);
check(seen - mark === 1 && env.draws[mark].f === OFF0 && env.draws[mark].sw === 'off', 'a press again: the frame without the haze');
checkWholePlay(env.draws.slice(seen), K0, '"Play" after the switch');
mark = env.draws.length; click(env.sb[3]); run(Math.round(350 + (S0[3].last - S0[3].first - 3) * beatOf(K0))); seen = env.draws.length;
check(seen - mark > 5 && env.draws[seen - 1].f > S0[3].first && env.draws[seen - 1].f < ON0 && switchNow() === 'off',
      'button 3: part 3 is nearly at its end (frame ' + env.draws[seen - 1].f + ' of ' + S0[3].first + ' to ' + S0[3].last + '), the switch still says "off"');
click(env.sw); run(HOLD + 3000); d = env.draws.slice(seen);
check(same(framesOf(d), [ON0]) && switchNow() === 'on' && lineNow() === LAST, 'a press there: the last frame at once, the switch says "on", nothing more is drawn (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.sb[2]); run(120); seen = env.draws.length; click(env.sw); run(HOLD + 3000); d = env.draws.slice(seen);
check(seen - mark === 1 && env.draws[mark].f === OFF0 && env.draws[mark].sw === 'off' && same(framesOf(d), [ON0]) && switchNow() === 'on' && lineNow() === LAST,
      'button 2, and the switch while the end of part 1 is still shown before part 2 begins (the switch says "off" there): part 2 does not begin, the frame with the haze shows and stays (' + brief(framesOf(d)) + ')');
noErrors('the switch in the middle of a play');

say('16. The buttons of the steps after the switch');
mark = env.draws.length; click(env.sw); run(300); click(env.sb[2]); run(PART); d = env.draws.slice(mark + 1);
check(env.draws[mark].f === OFF0 && same(framesOf(d), range(S0[1].last, S0[2].last)) && d.length > 1 && (d[1].t - d[0].t) <= beatOf(K0) + 36 && all(d, function (x) { return x.sw === 'off' && x.line === 2; }),
      'the switch "off" (its frame is the end of part 1), then button 2: part 2 once from there without a wait; the switch says "off" all the way (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.sw); run(300); click(env.sb[3]); run(PART); d = env.draws.slice(mark + 1);
check(env.draws[mark].f === ON0 && env.draws[mark].sw === 'on' && same(framesOf(d), range(S0[2].last, S0[3].last)) && all(d, function (x) { return x.sw === (x.f === ON0 ? 'on' : 'off') && x.line === LAST; }) && switchNow() === 'on',
      'the switch "on", then button 3: the end of part 2, then part 3 once; the switch says "off" until the last frame and "on" with it (' + brief(framesOf(d)) + ')');
check(d.length > 1 && Math.abs((d[1].t - d[0].t) - 350) <= 20, 'button 3 after the switch: the end of part 2 is shown for about a third of a second first (' + (d.length > 1 ? d[1].t - d[0].t : -1) + ' ms)');
mark = env.draws.length; click(env.sb[0]); run(500); d = env.draws.slice(mark);
check(same(framesOf(d), [S0[0].last]) && switchNow() === 'off' && lineNow() === 0, 'button 0 after that: the frame of part 0, the switch says "off"');
mark = env.draws.length; click(env.sb[1]); run(PART); d = env.draws.slice(mark);
check(d.length > 1 && d[d.length - 1].f === OFF0 && switchNow() === 'off' && lineNow() === 1, 'button 1: it ends on the last frame of part 1, the switch says "off"');
mark = env.draws.length; click(env.sw); run(500); d = env.draws.slice(mark);
check(same(framesOf(d), [ON0]) && switchNow() === 'on' && lineNow() === LAST, 'a press on the switch there: the frame with the haze');
noErrors('the buttons of the steps after the switch');

say('17. The switch after a change of fractal');
mark = env.draws.length; click(env.fb[1]); run(LONG); d = env.draws.slice(mark);
checkWholePlay(d, K1, 'the second fractal, pressed while the switch says "on"');
mark = env.draws.length; click(env.sw); run(HOLD + 3000); d = env.draws.slice(mark);
check(same(framesOf(d), [swOf(K1).off]) && d[0].k === K1 && fractalNow() === K1 && switchNow() === 'off' && lineNow() === 1,
      'a press at its end: the whole shape of the second fractal without the haze, and it stays (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.fb[2]); run(Math.round(setOf(K2).hold[0] + 10 * beatOf(K2))); seen = env.draws.length; click(env.sw); run(LONG); d = env.draws.slice(seen);
check(seen - mark > 3 && same(framesOf(d), [swOf(K2).on]) && d[0].k === K2 && fractalNow() === K2 && switchNow() === 'on' && lineNow() === LAST,
      'a fractal button, then the switch in the middle of its play: the play stops, the third fractal with the haze shows and stays (' + (seen - mark) + ' frames played before the press)');
mark = env.draws.length; click(env.fb[0]); click(env.sw); run(LONG); d = env.draws.slice(mark);
check(same(framesOf(d), [swOf(K0).off]) && d[0].k === K0 && fractalNow() === K0 && switchNow() === 'off' && lineNow() === 1,
      'a fractal button and the switch with nothing between them: only the first fractal without the haze is drawn, no play begins (' + brief(framesOf(d)) + ')');
noErrors('the switch after a change of fractal');
freshPage({ loadMs: 300 });
run(100); click(env.fb[2]); run(10); mark = env.draws.length; click(env.sw);
check(switchNow() === 'on' && fractalNow() === K2, 'a fractal button, then the switch before its frames are decoded: the switch says "on" at once');
run(250);
check(env.draws.length === mark, 'while the frames are decoded nothing is drawn');
run(LONG); d = env.draws.slice(mark);
check(same(framesOf(d), [swOf(K2).on]) && d[0].k === K2 && lineNow() === LAST && switchNow() === 'on', 'then only the frame with the haze of the new fractal is drawn; no play begins by itself (' + brief(framesOf(d)) + ')');
noErrors('the switch before the frames are decoded');
freshPage({ loadMs: 300 });
click(env.sw); run(20); click(env.sw); run(LONG); d = env.draws;
check(same(framesOf(d), [OFF0]) && d[0].k === K0 && switchNow() === 'off' && lineNow() === 1,
      'two presses as the page opens, before any frame is decoded: only the frame without the haze is drawn, the switch says "off", the opening play does not run (' + brief(framesOf(d)) + ')');
click(env.play); run(LONG);
checkWholePlay(env.draws.slice(1), K0, '"Play" after that');
noErrors('the switch as the page opens');

say('18. The switch when its frame is broken');
i = {}; i['K' + K0 + 'F' + ON0] = true; freshPage({ broken: i }); run(LONG);
check(switchNow() === 'on' && lineNow() === LAST && env.draws[env.draws.length - 1].f === ON0 - 1, 'the frame with the haze is broken: after the play the switch says "on" all the same; the frame before it stays on the picture');
mark = env.draws.length; click(env.sw); run(500); d = env.draws.slice(mark);
check(same(framesOf(d), [OFF0]) && switchNow() === 'off' && lineNow() === 1, 'a press: the frame without the haze');
mark = env.draws.length; click(env.sw); run(500);
check(env.draws.length === mark && switchNow() === 'on' && lineNow() === LAST, 'a press again: nothing can be drawn and the frame before stays; the switch says "on" and the line of part ' + LAST + ' shows');
noErrors('the switch with a broken frame');

say('');
say(holds + ' hold, ' + fails + ' fail');
WScript.Quit(fails ? 1 : 0);
