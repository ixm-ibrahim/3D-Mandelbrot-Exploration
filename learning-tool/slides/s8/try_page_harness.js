// try_page_harness.js : the page's script run on a made-up page, without a browser (Windows' own script host, old JScript).
// try_page.py fills in the two marked places from the built page and runs this file.
// What is made up: the clock, the screen's frames (requestAnimationFrame), timers, promises, pictures that load and
// decode, the canvas, the buttons, the lines and the list. What is real: the page's script, word for word, and the
// page's steps, stays, frames per second, slow frames and which lines it holds. No picture is really decoded and
// nothing is laid out or drawn.
// The steps are numbered 0 to 6. Step 0 is the same for every entry of the list; the steps 1 to 6 exist once for
// each of the list's entries (numbered from 0). A whole play is step 0, the steps 1 to 6 of the first entry and
// then the steps 1 to 6 of each next entry, the list's shown entry moving along by itself.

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

var K0 = REAL.order[0], K1 = REAL.order[1], K2 = REAL.order[2];
var FIXED = REAL.set[K0].stages.length;                 // the steps 0 .. FIXED - 1 are the same for every entry
var ENTRIES = REAL.set[K0].pairs.length;
var NS = FIXED + REAL.set[K0].pairs[0].length;          // how many steps
var LAST = NS - 1;

function freshPage(opt) {
  var i, j, k, a;
  env = { now: 0, visible: true, screenEvery: 1000 / 60, screenLeft: 0, screenQ: [], timers: [], jobs: [], images: [], begunCount: 0, draws: [], errors: [],
          nextId: 1, opt: opt || {}, docHandlers: {}, els: {}, lines: [], fb: [], sb: [] };
  for (i = 0; i < REAL.lines.length; i++) {
    a = { 'data-n': String(REAL.lines[i][0]) };
    if (REAL.lines[i][1] !== null) { a['data-p'] = String(REAL.lines[i][1]); a['data-k'] = String(REAL.lines[i][2]); }
    env.lines.push(new El(a));
  }
  env.lines[0].className = 'on';
  for (i = 0; i < NS; i++) { env.sb.push(new El({ 'data-n': String(i), 'aria-pressed': i === 0 ? 'true' : 'false' })); }
  env.play = new El({ id: 'play' }); env.sb.push(env.play);
  for (i = 0; i < REAL.order.length; i++) { env.fb.push(new El({ 'data-k': REAL.order[i], 'aria-pressed': i === 0 ? 'true' : 'false' })); }
  env.list = new El({ id: 'pair' }); env.list.value = '0'; env.list.onchange = null; env.list.oninput = null;
  env.els.pair = env.list;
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
          env.draws.push({ t: env.now, k: fr.k, f: fr.f, line: '', stage: -9, fractal: null, entry: null });
        }
      };
    }
  };
  document.hidden = false;
  window.requestAnimationFrame = env.opt.noScreenClock ? null : function (f) { var id = env.nextId++; env.screenQ.push({ id: id, f: f }); return id; };
  window.cancelAnimationFrame = env.opt.noScreenClock ? null : function (id) { var j; for (j = 0; j < env.screenQ.length; j++) { if (env.screenQ[j].id === id) { env.screenQ.splice(j, 1); return; } } };
  window.setTimeout = function (f, ms) { var id = env.nextId++; env.timers.push({ id: id, at: env.now + (ms || 0), f: f }); return id; };
  window.clearTimeout = function (id) { var j; for (j = 0; j < env.timers.length; j++) { if (env.timers[j].id === id) { env.timers.splice(j, 1); return; } } };
  SLIDE_DATA = { order: REAL.order.slice(0), size: REAL.size.slice(0), hold: REAL.hold.slice(0), slow_ms: REAL.slow_ms, set: {} };
  for (i = 0; i < REAL.order.length; i++) {
    k = REAL.order[i];
    SLIDE_DATA.set[k] = { mime: REAL.set[k].mime, fps: REAL.set[k].fps, stages: REAL.set[k].stages, pairs: REAL.set[k].pairs, slow: REAL.set[k].slow, frames: [] };
    for (j = 0; j < REAL.set[k].count; j++) { SLIDE_DATA.set[k].frames.push('K' + k + 'F' + j); }
  }
  try { pageScript(); } catch (e) { env.errors.push('the script threw at the start: ' + (e && e.message ? e.message : e)); }
}

// the line that shows, as "step" or "step/entry/fractal"; "?" when not exactly one line shows
function lineNow() {
  var i, on = [], a;
  for (i = 0; i < env.lines.length; i++) { if (env.lines[i].className === 'on') { on.push(i); } }
  if (on.length !== 1) { return '?' + on.length; }
  a = env.lines[on[0]].attrs;
  return a.hasOwnProperty('data-p') ? a['data-n'] + '/' + a['data-p'] + '/' + a['data-k'] : a['data-n'];
}
function lineKey(k, n, p) { return n >= FIXED ? n + '/' + p + '/' + k : String(n); }
function stageNow() { var i, on = []; for (i = 0; i < NS; i++) { if (env.sb[i].getAttribute('aria-pressed') === 'true') { on.push(i); } } return on.length === 1 ? on[0] : -1; }
function fractalNow() { var i, on = []; for (i = 0; i < env.fb.length; i++) { if (env.fb[i].getAttribute('aria-pressed') === 'true') { on.push(env.fb[i].getAttribute('data-k')); } } return on.length === 1 ? on[0] : null; }
// with every frame drawn: the line, the pressed buttons and the list's shown entry when the script has done with it
function note(before) {
  var i;
  for (i = before; i < env.draws.length; i++) { env.draws[i].line = lineNow(); env.draws[i].stage = stageNow(); env.draws[i].fractal = fractalNow(); env.draws[i].entry = String(env.list.value); }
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
// the reader chooses an entry of the list: its field gets the value, then the list tells the script
function choose(p) {
  var before = env.draws.length;
  env.list.value = String(p);
  try { env.list.onchange(); } catch (e) { env.errors.push('the script threw at a change of the list: ' + (e && e.message ? e.message : e)); }
  note(before);
}

// ---------------------------------------------------------------- what is expected
function setOf(k) { return REAL.set[k]; }
function beatOf(k) { return 1000 / setOf(k).fps; }
function stOf(k, n, p) { return n < FIXED ? setOf(k).stages[n] : setOf(k).pairs[p][n - FIXED]; }
function isSlow(k, f) { var s = setOf(k).slow, i; for (i = 0; i < s.length; i++) { if (s[i] === f) { return true; } } return false; }
// the frames of the steps n0 to n1 for entry p: frame, step, entry, how long it stays, and whether that is a step's last frame
function stepList(k, n0, n1, p) {
  var out = [], n, i, st;
  for (n = n0; n <= n1; n++) {
    st = stOf(k, n, p);
    for (i = st.first; i <= st.last; i++) { out.push({ f: i, n: n, p: p, ms: i === st.last ? REAL.hold[n] : (isSlow(k, i) ? REAL.slow_ms : beatOf(k)), hold: i === st.last }); }
  }
  return out;
}
function tailList(k, p) { return stepList(k, FIXED, LAST, p); }
function wholeList(k) { var out = stepList(k, 0, LAST, 0), p; for (p = 1; p < ENTRIES; p++) { out = out.concat(tailList(k, p)); } return out; }
// a step's button: the end of the step before for the entry shown, then the step
function buttonList(k, n, p) { var b = stOf(k, n - 1, p).last; return [{ f: b, n: n, p: p, ms: 350, hold: false, lead: true }].concat(stepList(k, n, n, p)); }
function listFrames(L) { var out = [], i; for (i = 0; i < L.length; i++) { out.push(L[i].f); } return out; }
function timeOf(L) { var t = 0, i; for (i = 0; i < L.length - 1; i++) { t += L[i].ms; } return t; }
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

// the draws d are the list L on fractal k: every frame once and in order; with every frame the line of its step,
// entry and fractal, the pressed step button, the pressed fractal button and the list's shown entry; every frame
// stays as long as the list says. noLead: the first frame may stay one beat instead of the lead (it showed already).
function checkList(d, L, k, what, slack) {
  var i, gap, want, okHold = true, worst = 0, worstSlow = 0, t, gaps = [], okMarks, first;
  slack = slack || 40;
  check(same(framesOf(d), listFrames(L)) && all(d, function (x) { return x.k === k; }), what + ': the frames, each once and in order, all of fractal ' + k + ' (' + brief(framesOf(d)) + '; expected ' + brief(listFrames(L)) + ')');
  if (d.length !== L.length) { return false; }
  okMarks = all(d, function (x, i) { return x.line === lineKey(k, L[i].n, L[i].p) && x.stage === L[i].n && x.fractal === k && x.entry === String(L[i].p); });
  first = -1;
  if (!okMarks) { for (i = 0; i < d.length; i++) { if (!(d[i].line === lineKey(k, L[i].n, L[i].p) && d[i].stage === L[i].n && d[i].fractal === k && d[i].entry === String(L[i].p))) { first = i; break; } } }
  check(okMarks, what + ': with every frame the line of its step, entry and fractal, the pressed step button, the pressed fractal button and the list\'s shown entry'
        + (first >= 0 ? ' -- first off at frame ' + d[first].f + ': line ' + d[first].line + ' (expected ' + lineKey(k, L[first].n, L[first].p) + '), button ' + d[first].stage + ', fractal ' + d[first].fractal + ', entry ' + d[first].entry + ' (expected ' + L[first].p + ')' : ''));
  for (i = 0; i < L.length - 1; i++) {
    gap = d[i + 1].t - d[i].t; want = L[i].ms;
    if (L[i].hold) { gaps.push(gap); if (gap < want - 18 || gap > want + slack) { okHold = false; } }
    else if (L[i].lead) { if (Math.abs(gap - want) > 20) { okHold = false; gaps.push('lead ' + gap); } }
    else if (want > beatOf(k) + 1) { if (Math.abs(gap - want) > worstSlow) { worstSlow = Math.abs(gap - want); } }
    else if (i === 0) { if (gap < want - 18 || gap > want + 36) { worst = 99; } }      // the clock of a play starts with the screen's first frame after the asking
    else { if (Math.abs(gap - want) > worst) { worst = Math.abs(gap - want); } }
  }
  check(okHold, what + ': the last frame of every step before the end stays for its hold (' + gaps.join(', ') + ' ms)');
  check(worst <= 18 && worstSlow <= 18, what + ': inside a step a frame stays one beat of ' + Math.round(beatOf(k)) + ' ms (furthest off: ' + Math.round(worst) + ' ms), a frame in which a hop comes in ' + REAL.slow_ms + ' ms (furthest off: ' + Math.round(worstSlow) + ' ms); one frame of the screen is 17');
  t = d[d.length - 1].t - d[0].t;
  check(Math.abs(t - timeOf(L)) <= slack + 40, what + ': from the first frame to the last frame ' + t + ' ms (the timeline says ' + Math.round(timeOf(L)) + ')');
  return true;
}
// after the end of what played nothing more is drawn, and the page stays on (k, n, p)
function staysAt(mark, k, n, p, what) {
  check(env.draws.length === mark && lineNow() === lineKey(k, n, p) && stageNow() === n && fractalNow() === k && String(env.list.value) === String(p),
        what + ': nothing more is drawn; the line of step ' + n + ' shows, its button is the pressed one, the list shows entry ' + env.list.value);
}

// ---------------------------------------------------------------- the trials
var S0 = setOf(K0).stages;
var d, mark, total, i, t0, seen, L, ok, n, p, q, got;
var HOLD = 0; for (i = 0; i < NS; i++) { if (REAL.hold[i] > HOLD) { HOLD = REAL.hold[i]; } }
var WHOLE = Math.ceil(timeOf(wholeList(K0)));
var LONG = WHOLE + HOLD + 3500;                      // long enough for a whole play and for longer than the longest hold after it
var TAIL = Math.ceil(timeOf(tailList(K0, 0))) + HOLD + 2500;     // ... for the steps of one entry
var PART = 0;                                        // ... for any one step with its lead
for (n = 1; n < NS; n++) { t0 = timeOf(stepList(K0, n, n, 0)); if (t0 > PART) { PART = t0; } }
PART = Math.ceil(PART) + 350 + HOLD + 2500;
function timeTo(k, n, p) {                           // from the first frame of a whole play to the first frame of step n of entry p
  var Lw = wholeList(k), t = 0, i;
  for (i = 0; i < Lw.length; i++) { if (Lw[i].n === n && Lw[i].p === p) { return t; } t += Lw[i].ms; }
  return -1;
}

say('the page: ' + NS + ' steps, ' + ENTRIES + ' entries in the list, ' + REAL.lines.length + ' lines; the picture is ' + REAL.size[0] + ' x ' + REAL.size[1] + '; a whole play takes ' + WHOLE + ' ms');
check(NS === 7 && FIXED === 1 && ENTRIES === 6, 'seven steps; step 0 is the same for every entry, the steps 1 to 6 exist once for each of the six entries');
check(same(REAL.hold, [1500, 2500, 3000, 3000, 2500, 3000, 3000]) && REAL.slow_ms === 450, 'the last frames of the steps stay ' + REAL.hold.join(', ') + ' ms; a frame in which a hop comes in stays ' + REAL.slow_ms + ' ms');
check(all(REAL.order, function (k) { var s = setOf(k).stages; return s[0].first === 0 && s[0].last === 0; }), 'step 0 is one frame for every fractal');
check(all(REAL.order, function (k) {
  var p, n, a, b, at = 0, s = setOf(k).stages;
  for (n = 0; n < FIXED; n++) { if (s[n].first !== at) { return false; } at = s[n].last + 1; }
  for (p = 0; p < ENTRIES; p++) { for (n = FIXED; n < NS; n++) { a = stOf(k, n, p); b = stOf(K0, n, p); if (a.first !== at || a.first !== b.first || a.last !== b.last) { return false; } at = a.last + 1; } }
  return at === setOf(k).count;
}), 'the frames of every fractal: the steps one after the other without a gap, the same numbers of frames for the three fractals (' + setOf(K0).count + ' frames each)');
check(all(REAL.order, function (k) {
  var p, i, st, c;
  for (p = 0; p < ENTRIES; p++) { st = stOf(k, 3, p); c = 0; for (i = st.first; i <= st.last; i++) { if (isSlow(k, i)) { c++; } } if (c !== 6) { return false; } }
  return setOf(k).slow.length === 6 * ENTRIES;
}), 'the slow frames are six frames of step 3 of every entry (the six hops), and no others');
got = 0; for (i = 0; i < REAL.lines.length; i++) { if (REAL.lines[i][1] !== null) { got++; } }
check(REAL.lines.length === 1 + 6 * ENTRIES * REAL.order.length && got === 6 * ENTRIES * REAL.order.length, 'the lines in the page: one for step 0, and one for each entry and fractal for each of the steps 1 to 6 (' + REAL.lines.length + ')');

say('1. Opening');
freshPage();
check(env.draws.length === 0 && env.list.value === '0', 'before the frames are decoded nothing is drawn over the picture that is in the page itself; the list shows its first entry');
run(LONG);
noErrors('opening');
checkList(env.draws, wholeList(K0), K0, 'opening');
mark = env.draws.length; run(HOLD + 3000);
staysAt(mark, K0, LAST, ENTRIES - 1, 'after the end (waited longer than the longest hold)');
total = 0; for (i = 0; i < REAL.order.length; i++) { total += setOf(REAL.order[i]).count; }
check(env.images.length === total, 'after the first play the frames of the other fractals are decoded too (' + env.images.length + ' of ' + total + ' pictures made)');
seen = []; for (i = 0; i < env.draws.length; i++) { if (i === 0 || env.draws[i].entry !== env.draws[i - 1].entry) { seen.push(env.draws[i].entry + ' at frame ' + env.draws[i].f); } }
check(seen.length === ENTRIES, 'the list\'s shown entry moves along by itself, once for each entry: ' + seen.join('; '));
ok = true; L = wholeList(K0);
for (i = 0; i < L.length; i++) { if (i > 0 && L[i].p !== L[i - 1].p && L[i].n !== 1) { ok = false; } }
check(ok && L[0].n === 0 && L[1].n === 1 && L[1].p === 0 && L[L.length - 1].n === LAST && L[L.length - 1].p === ENTRIES - 1, 'a whole play is step 0, then the steps 1 to 6 of the first entry, then the steps 1 to 6 of each next entry');

say('2. Play');
mark = env.draws.length; click(env.play); run(LONG);
checkList(env.draws.slice(mark), wholeList(K0), K0, 'Play');
mark = env.draws.length; run(HOLD + 3000);
staysAt(mark, K0, LAST, ENTRIES - 1, 'Play, after its end');

say('3. The step buttons: the step for the entry the list shows (it shows the last entry now); the entry stays');
p = ENTRIES - 1;
mark = env.draws.length; click(env.sb[3]); run(PART); d = env.draws.slice(mark);
checkList(d, buttonList(K0, 3, p), K0, 'button 3');
check(d.length > 1 && Math.abs((d[1].t - d[0].t) - 350) <= 20, 'button 3: the end of step 2 of that entry is shown for about a third of a second first (' + (d.length > 1 ? d[1].t - d[0].t : -1) + ' ms)');
mark = env.draws.length; run(HOLD + 1000); staysAt(mark, K0, 3, p, 'button 3: it does not go on into step 4');
mark = env.draws.length; click(env.sb[1]); run(PART); d = env.draws.slice(mark);
checkList(d, buttonList(K0, 1, p), K0, 'button 1 (step 0\'s frame first, then step 1 of entry ' + p + ')');
mark = env.draws.length; click(env.sb[2]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), listFrames(buttonList(K0, 2, p))) && d.length > 1 && (d[1].t - d[0].t) <= beatOf(K0) + 36 && all(d, function (x) { return x.entry === String(p) && x.line === lineKey(K0, 2, p); }),
      'button 2 pressed while the end of step 1 shows: step 2 of that entry once from there, without a wait (' + (d.length > 1 ? d[1].t - d[0].t : -1) + ' ms)');
mark = env.draws.length; click(env.sb[4]); run(PART); d = env.draws.slice(mark);
checkList(d, buttonList(K0, 4, p), K0, 'button 4 after button 2 (the end of step 3 of that entry first)');
mark = env.draws.length; click(env.sb[5]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), listFrames(buttonList(K0, 5, p))) && d.length > 1 && (d[1].t - d[0].t) <= beatOf(K0) + 36, 'button 5 while the end of step 4 shows: step 5 once, without a wait (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.sb[6]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), listFrames(buttonList(K0, 6, p))) && d.length > 1 && (d[1].t - d[0].t) <= beatOf(K0) + 36, 'button 6 while the end of step 5 shows: step 6 once, without a wait (' + brief(framesOf(d)) + ')');
mark = env.draws.length; run(HOLD + 1000); staysAt(mark, K0, 6, p, 'button 6: it stays on the last frame of step 6');
mark = env.draws.length; t0 = env.now; click(env.sb[0]); run(HOLD + 3000); d = env.draws.slice(mark);
check(same(framesOf(d), [S0[0].last]) && d[0].k === K0 && d[0].t - t0 <= 20 && d[0].line === '0' && d[0].stage === 0 && d[0].entry === String(p),
      'button 0: the one frame of step 0 alone, at once, with line 0; nothing moves afterwards and the list keeps its entry (' + brief(framesOf(d)) + ')');
mark = env.draws.length; click(env.sb[3]); run(1200); click(env.sb[0]); seen = env.draws.length; run(HOLD + 3000); d = env.draws.slice(seen);
check(seen - mark >= 3 && same(framesOf(d), [S0[0].last]) && lineNow() === '0' && stageNow() === 0, 'button 0 while a step plays: the step stops and only the frame of step 0 is drawn after the press');
noErrors('the step buttons');

say('4. The list changed by hand while step 0 shows: the steps 1 to 6 of the new entry play with their stays, and it stops there');
mark = env.draws.length; choose(2); run(TAIL); d = env.draws.slice(mark);
checkList(d, tailList(K0, 2), K0, 'entry 2 picked while step 0 shows');
mark = env.draws.length; run(HOLD + 2000); staysAt(mark, K0, LAST, 2, 'entry 2 picked while step 0 shows, after the end');
click(env.sb[0]); run(300); mark = env.draws.length; choose(3); run(TAIL); d = env.draws.slice(mark);
checkList(d, tailList(K0, 3), K0, 'button 0, then entry 3 picked');
mark = env.draws.length; run(HOLD + 2000); staysAt(mark, K0, LAST, 3, 'entry 3 picked while step 0 shows, after the end');
noErrors('the list at step 0');

say('5. The list changed by hand while one of the steps 1 to 6 shows: that same step of the new entry plays once and stays on its last frame');
for (n = FIXED; n < NS; n++) {
  click(env.sb[n]); run(PART);
  q = (parseInt(env.list.value, 10) + 2) % ENTRIES;
  mark = env.draws.length; t0 = env.now; choose(q); run(PART); d = env.draws.slice(mark);
  checkList(d, stepList(K0, n, n, q), K0, 'step ' + n + ' shows, entry ' + q + ' picked');
  check(d.length > 0 && d[0].t - t0 <= 1, 'step ' + n + ': the first frame of the new entry\'s step is drawn in the change itself, without a wait');
  mark = env.draws.length; run(HOLD + 1500); staysAt(mark, K0, n, q, 'step ' + n + ', entry ' + q + ', afterwards');
}
ok = true; seen = [];
for (q = 0; q < ENTRIES; q++) {
  mark = env.draws.length; choose(q); run(1200); d = env.draws.slice(mark);
  seen.push(brief(framesOf(d)));
  if (!same(framesOf(d), listFrames(stepList(K0, LAST, LAST, q))) || lineNow() !== lineKey(K0, LAST, q) || env.list.value !== String(q)) { ok = false; }
}
check(ok, 'at step 6 the reader flips from entry to entry: each change plays step 6 of that entry and ends on its last frame, with that entry\'s line (' + seen.join(' | ') + ')');
mark = env.draws.length; choose('9'); run(1200); d = env.draws.slice(mark);
check(same(framesOf(d), listFrames(stepList(K0, LAST, LAST, ENTRIES - 1))) && env.list.value === String(ENTRIES - 1), 'a field that holds no entry ("9"): the nearest entry is taken, and the list shows it');
noErrors('the list at steps 1 to 6');

say('5b. The entry is kept when the step changes');
choose(2); run(1200);
mark = env.draws.length; click(env.sb[1]); run(PART); d = env.draws.slice(mark);
check(same(framesOf(d), listFrames(buttonList(K0, 1, 2))) && all(d, function (x) { return x.entry === '2'; }), 'entry 2, then button 1: step 1 of entry 2 plays, the list still shows entry 2');
mark = env.draws.length; click(env.sb[3]); run(PART); d = env.draws.slice(mark);
checkList(d, buttonList(K0, 3, 2), K0, 'then button 3: step 3 of entry 2, after the end of step 2 of entry 2');
mark = env.draws.length; click(env.sb[0]); run(500); click(env.sb[4]); run(PART); d = env.draws.slice(mark + 1);
checkList(d, buttonList(K0, 4, 2), K0, 'then button 0 and button 4: step 4 of entry 2');
noErrors('the entry kept');

say('6. The list changed by hand while something plays: the play stops');
mark = env.draws.length; click(env.play); run(700); seen = env.draws.length; choose(3); run(TAIL); d = env.draws.slice(seen);
check(seen - mark === 1, 'a whole play is in the stay of step 0 (' + (seen - mark) + ' frame drawn)');
checkList(d, tailList(K0, 3), K0, 'entry 3 picked in the stay of step 0 of a whole play: the steps 1 to 6 of entry 3');
mark = env.draws.length; run(HOLD + 2000); staysAt(mark, K0, LAST, 3, 'it does not go on to the next entry');
mark = env.draws.length; click(env.play); run(Math.round(timeTo(K0, 1, 0) + 5.5 * beatOf(K0))); seen = env.draws.length; ok = env.draws[seen - 1].line === lineKey(K0, 1, 0);
choose(1); run(PART); d = env.draws.slice(seen);
check(ok, 'a whole play is in the middle of step 1 of the first entry');
checkList(d, stepList(K0, 1, 1, 1), K0, 'entry 1 picked in the middle of step 1 of a whole play: step 1 of entry 1 once');
mark = env.draws.length; run(HOLD + 2000); staysAt(mark, K0, 1, 1, 'it stays on the last frame of that step');
mark = env.draws.length; click(env.play); run(Math.round(timeTo(K0, 3, 0) + beatOf(K0) + 2.5 * REAL.slow_ms)); seen = env.draws.length; ok = env.draws[seen - 1].line === lineKey(K0, 3, 0);
choose(4); run(PART); d = env.draws.slice(seen);
check(ok, 'a whole play is in the middle of the hops of step 3 of the first entry');
checkList(d, stepList(K0, 3, 3, 4), K0, 'entry 4 picked in the middle of step 3 of a whole play: step 3 of entry 4 once');
mark = env.draws.length; run(HOLD + 2000); staysAt(mark, K0, 3, 4, 'it stays on the last frame of that step');
mark = env.draws.length; click(env.play); run(Math.round(timeTo(K0, 6, 0) + 2 * beatOf(K0) + 1000)); seen = env.draws.length; ok = env.draws[seen - 1].f === stOf(K0, 6, 0).last;
choose(2); run(PART); d = env.draws.slice(seen);
check(ok, 'a whole play is in the stay of step 6 of the first entry');
checkList(d, stepList(K0, 6, 6, 2), K0, 'entry 2 picked in the stay of step 6 of a whole play: step 6 of entry 2 once');
mark = env.draws.length; run(HOLD + 2000); staysAt(mark, K0, 6, 2, 'the whole play does not go on');
mark = env.draws.length; click(env.play); run(Math.round(timeTo(K0, 4, 2) + 100)); seen = env.draws.length; ok = env.draws[seen - 1].line === lineKey(K0, 4, 2) && env.list.value === '2';
choose(0); run(PART); d = env.draws.slice(seen);
check(ok, 'a whole play has come to step 4 of entry 2 by itself (the list shows entry ' + env.draws[seen - 1].entry + ')');
checkList(d, stepList(K0, 4, 4, 0), K0, 'entry 0 picked then: step 4 of entry 0 once');
mark = env.draws.length; run(HOLD + 2000); staysAt(mark, K0, 4, 0, 'and it stays there');
mark = env.draws.length; click(env.sb[3]); run(1500); seen = env.draws.length; choose(2); run(PART); d = env.draws.slice(seen);
check(seen - mark >= 3, 'button 3 plays step 3 of entry 0 (' + (seen - mark) + ' frames drawn)');
checkList(d, stepList(K0, 3, 3, 2), K0, 'entry 2 picked while a step button\'s step plays: step 3 of entry 2 once');
click(env.sb[0]); run(300); choose(1); run(Math.round(timeOf(stepList(K0, 1, 3, 1)) + REAL.hold[3] + 100)); seen = env.draws.length; ok = env.draws[seen - 1].line === lineKey(K0, 4, 1);
choose(3); run(PART); d = env.draws.slice(seen);
check(ok, 'the steps of entry 1 play after a change at step 0, and have come to step 4');
checkList(d, stepList(K0, 4, 4, 3), K0, 'entry 3 picked then: step 4 of entry 3 once');
mark = env.draws.length; run(HOLD + 2000); staysAt(mark, K0, 4, 3, 'and it stays there');
noErrors('the list while something plays');

say('7. The list changed twice quickly');
mark = env.draws.length; choose(1); run(30); seen = env.draws.length; choose(3); run(PART); d = env.draws.slice(seen);
check(seen - mark >= 1 && all(env.draws.slice(mark, seen), function (x) { return x.line === lineKey(K0, 4, 1); }), 'step 4 shows; entry 1, and 30 ms later entry 3: in between only frames of step 4 of entry 1 (' + (seen - mark) + ')');
checkList(d, stepList(K0, 4, 4, 3), K0, 'after the second change: step 4 of entry 3 once, nothing of entry 1');
click(env.sb[0]); run(300); mark = env.draws.length; choose(1); choose(2); run(TAIL); d = env.draws.slice(mark);
checkList(d, tailList(K0, 2), K0, 'step 0 shows; entry 1 and entry 2 in the same instant: the steps 1 to 6 of entry 2 alone');
click(env.sb[0]); run(300); mark = env.draws.length; choose(1); run(20); seen = env.draws.length; choose(4); run(PART); d = env.draws.slice(seen);
check(seen - mark >= 1 && env.draws[seen - 1].line === lineKey(K0, 1, 1), 'step 0 shows; entry 1, and 20 ms later (step 1 of entry 1 shows by then) entry 4');
checkList(d, stepList(K0, 1, 1, 4), K0, 'the second change follows the rule for the step that shows then: step 1 of entry 4 once');
mark = env.draws.length; run(HOLD + 2000); staysAt(mark, K0, 1, 4, 'and it stays there');
noErrors('twice quickly');

say('8. After a change of fractal: the entry and the step are kept');
click(env.sb[6]); run(PART); choose(2); run(1200);
mark = env.draws.length; click(env.fb[1]); run(PART); d = env.draws.slice(mark);
checkList(d, stepList(K1, 6, 6, 2), K1, 'step 6 of entry 2 shows, then the second fractal: step 6 of entry 2 of that fractal once');
mark = env.draws.length; run(HOLD + 1000); staysAt(mark, K1, 6, 2, 'and it stays there');
mark = env.draws.length; choose(3); run(PART); d = env.draws.slice(mark);
checkList(d, stepList(K1, 6, 6, 3), K1, 'the list changed after the change of fractal: step 6 of entry 3 of the fractal that shows');
click(env.sb[0]); run(300); mark = env.draws.length; click(env.fb[2]); run(HOLD + 2000); d = env.draws.slice(mark);
check(same(framesOf(d), [stOf(K2, 0, 3).last]) && d[0].k === K2 && d[0].line === '0' && d[0].entry === '3' && fractalNow() === K2, 'step 0 shows, then the third fractal: its one frame of step 0, the list keeps entry 3 (' + brief(framesOf(d)) + ')');
mark = env.draws.length; choose(1); run(TAIL); d = env.draws.slice(mark);
checkList(d, tailList(K2, 1), K2, 'the list changed then: the steps 1 to 6 of entry 1 of the third fractal');
click(env.sb[3]); run(PART); mark = env.draws.length; click(env.fb[0]); run(PART); d = env.draws.slice(mark);
checkList(d, stepList(K0, 3, 3, 1), K0, 'step 3 of entry 1 shows, then the first fractal: step 3 of entry 1 of that fractal once (its own line with its own numbers)');
mark = env.draws.length; click(env.fb[1]); run(100); click(env.fb[2]); run(PART); d = env.draws.slice(mark);
check(d.length > 0 && d[d.length - 1].k === K2 && d[d.length - 1].f === stOf(K2, 3, 1).last && lineNow() === lineKey(K2, 3, 1) && env.list.value === '1', 'two fractal buttons one after the other: it ends on the last frame of step 3 of entry 1 of the fractal pressed last');
noErrors('after a change of fractal');
freshPage({ loadMs: 300 });
run(2500); choose(2); run(100); mark = env.draws.length; ok = mark > 0 && env.draws[mark - 1].line === lineKey(K0, 1, 2);
click(env.fb[2]);
check(ok && env.draws.length === mark && fractalNow() === K2, 'a fractal whose frames are not decoded yet (step 1 of entry 2 plays): the pressed fractal button changes at once, nothing is drawn');
run(290);
check(env.draws.length === mark, 'while the new frames are decoded nothing is drawn: the frame before stays on the picture, and the old play has stopped');
run(PART); d = env.draws.slice(mark);
checkList(d, stepList(K2, 1, 1, 2), K2, 'when they are decoded: step 1 of entry 2 of the new fractal once');
noErrors('a fractal not decoded yet');

say('9. Play after a change, and a fractal button after Play');
choose(4); run(PART);
mark = env.draws.length; click(env.play); run(LONG); d = env.draws.slice(mark);
checkList(d, wholeList(K2), K2, 'Play after a change of the list: a whole play of the fractal that shows, from the first entry');
check(d.length > 0 && d[0].entry === '0', 'with its first frame the list shows the first entry again');
mark = env.draws.length; staysAt(mark, K2, LAST, ENTRIES - 1, 'Play after a change, at its end');
mark = env.draws.length; click(env.fb[0]); run(LONG); d = env.draws.slice(mark);
checkList(d, wholeList(K0), K0, 'a fractal button after Play (nothing chosen by hand since): everything for its fractal, as on the slides before');
noErrors('Play after a change');
freshPage({ loadMs: 400 });
run(Math.round(400 + REAL.hold[0] + 10 * beatOf(K0))); mark = env.draws.length;
check(mark > 3 && env.draws[mark - 1].k === K0 && env.draws[mark - 1].line === lineKey(K0, 1, 0), 'the opening play is in step 1 of the first entry (' + mark + ' frames drawn)');
click(env.fb[1]);
check(fractalNow() === K1, 'a fractal button then: the pressed fractal button changes at once');
run(390);
check(env.draws.length === mark, 'while the new frames are decoded nothing is drawn, and the old play has stopped');
run(LONG + 500); d = env.draws.slice(mark);
checkList(d, wholeList(K1), K1, 'the second fractal');
noErrors('a fractal button in the opening play');

say('10. Before the frames are decoded');
freshPage({ loadMs: 400 });
run(100); choose(2);
check(env.draws.length === 0 && env.list.value === '2', 'entry 2 picked while the first frames are decoded: nothing is drawn yet');
run(TAIL + 400);
checkList(env.draws, tailList(K0, 2), K0, 'when they are decoded: the steps 1 to 6 of entry 2; the opening play does not begin');
noErrors('the list before decoding');
freshPage({ loadMs: 400 });
run(100); choose(2); run(20); choose(4); run(TAIL + 400);
checkList(env.draws, tailList(K0, 4), K0, 'picked twice before the frames are decoded: the steps 1 to 6 of the last entry picked alone');
noErrors('the list twice before decoding');
freshPage({ loadMs: 300 });
run(100); click(env.fb[2]); run(10); click(env.sb[3]); run(PART + 500);
checkList(env.draws, buttonList(K2, 3, 0), K2, 'a fractal button, then button 3 before anything is decoded: only step 3 of the first entry of the new fractal');
noErrors('fractal then step before decoding');

say('11. Play pressed three times, the first in the middle of a play');
freshPage();
run(Math.round(WHOLE * 0.3)); click(env.play); run(300); click(env.play); run(100); click(env.play);
mark = env.draws.length; run(LONG);
checkList(env.draws.slice(mark), wholeList(K0), K0, 'the last press');
noErrors('Play three times');

say('12. The page is hidden in the middle of a play (the screen asks for no frames), then seen again');
freshPage();
run(Math.round(timeTo(K0, 3, 0) + beatOf(K0) + 1.5 * REAL.slow_ms)); mark = env.draws.length; env.visible = false; run(10000);
check(mark > 3 && env.draws.length === mark, 'hidden in the middle of the hops: nothing is drawn (' + mark + ' frames were drawn before)');
env.visible = true; run(LONG);
check(same(framesOf(env.draws), listFrames(wholeList(K0))) && env.list.value === String(ENTRIES - 1), 'seen again: it takes up where it was, no frame left out (' + brief(framesOf(env.draws)) + ')');
noErrors('hidden');

say('13. A slow screen (4 frames a second)');
freshPage(); env.screenEvery = 250; run(LONG + 5000); d = env.draws; L = wholeList(K0);
check(forwardIn(d, L) && d[d.length - 1].f === L[L.length - 1].f && env.list.value === String(ENTRIES - 1), 'frames only forward along the play, ending on the last entry\'s last frame (' + d.length + ' of ' + L.length + ' drawn)');
seen = {}; all(d, function (x) { seen[x.f] = true; return true; });
ok = true; for (i = 0; i < L.length; i++) { if (L[i].hold && !seen[L[i].f]) { ok = false; } }
check(ok, 'the last frame of every step is shown');
check(Math.abs((d[d.length - 1].t - d[0].t) - WHOLE) <= 520, 'the play takes its time, not longer (' + (d[d.length - 1].t - d[0].t) + ' ms against ' + WHOLE + ')');
ok = true; for (i = 0; i < d.length; i++) { for (q = 0; q < L.length; q++) { if (L[q].f === d[i].f) { if (d[i].line !== lineKey(K0, L[q].n, L[q].p) || d[i].entry !== String(L[q].p)) { ok = false; } break; } } }
check(ok, 'the line and the list\'s shown entry belong to the frame every time');
noErrors('slow screen');

say('14. A browser without the screen\'s clock (timers instead)');
freshPage({ noScreenClock: true }); run(LONG + 1500);
check(same(framesOf(env.draws), listFrames(wholeList(K0))), 'every frame of the play once and in order (' + brief(framesOf(env.draws)) + ')');
noErrors('timers');

say('15. Decoding that misbehaves (the first 14 seconds of the play are looked at)');
function beginsPlay(dd, least) { var Lw = listFrames(wholeList(K0)); return dd.length >= least && same(framesOf(dd), Lw.slice(0, dd.length)); }
freshPage({ decode: 'never' }); run(1400);
check(env.draws.length === 0, 'decoding never answers: nothing is drawn for the first 1.4 s (the picture in the page itself shows)');
run(14000);
check(beginsPlay(env.draws, 20), 'decoding never answers: after 1.5 s the play runs all the same (' + brief(framesOf(env.draws)) + ')');
noErrors('decoding never answers');
freshPage({ decode: 'reject' }); run(14000);
check(beginsPlay(env.draws, 20), 'decoding says no: the play runs all the same'); noErrors('decoding says no');
freshPage({ decode: 'throw' }); run(14000);
check(beginsPlay(env.draws, 20), 'decoding throws: the play runs all the same'); noErrors('decoding throws');
freshPage({ noDecode: true }); run(14000);
check(beginsPlay(env.draws, 20), 'a browser that cannot decode ahead: the play runs all the same'); noErrors('no decoding ahead');

say('16. One frame is broken');
i = {}; i['K' + K0 + 'F5'] = true; freshPage({ broken: i }); run(14000);
d = listFrames(wholeList(K0)); d.splice(5, 1);
check(env.draws.length >= 20 && same(framesOf(env.draws), d.slice(0, env.draws.length)), 'the broken frame is left out, the frame before it stays in its place, the rest plays (' + brief(framesOf(env.draws)) + ')');
noErrors('broken frame');

say('17. The page comes back to the front');
freshPage(); run(3000); click(env.sb[0]); run(200); mark = env.draws.length;
check(typeof env.docHandlers.visibilitychange === 'function', 'the script listens for the page being seen again');
if (env.docHandlers.visibilitychange) { env.docHandlers.visibilitychange(); }
check(env.draws.length === mark + 1 && env.draws[mark].f === S0[0].last && env.draws[mark].k === K0, 'the frame that shows is drawn once more');
noErrors('back to the front');

say('');
say(holds + ' hold, ' + fails + ' fail');
WScript.Quit(fails ? 1 : 0);
