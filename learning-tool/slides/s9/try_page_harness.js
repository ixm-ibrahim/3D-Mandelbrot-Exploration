// try_page_harness.js : the page's script run on a made-up page, without a browser (Windows' own script host, old JScript).
// try_page.py fills in the two marked places from the built page and runs this file.
// What is made up: the clock, the screen's frames (requestAnimationFrame), timers, promises, pictures that load and
// decode, the picture's canvas and the two kept aside, the buttons, the two lists and the lines. What is real: the
// page's script, word for word, and the page's numbers (frames per fractal, the boxes of the twelve cells, how long
// an option stays, how long a change takes), which lines it holds and the lists' entries. No picture is really
// decoded and nothing is laid out or drawn: a made-up canvas only remembers what was put on it.
// A state of the page is (fractal k, option o, second option s or -1, view v); view 3 is the view of all twelve.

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
var W = REAL.size[0], H = REAL.size[1];
var K0 = REAL.order[0], K1 = REAL.order[1], K2 = REAL.order[2];
var N = REAL.boxes.length;          // the options
var NV = REAL.views;                // the views of one shape
var ALL = NV;                       // the view of all the shapes
var TW = N * NV;                    // the frame with all the shapes
var STAY = REAL.stay, FADE = REAL.fade;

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
  im.isFrame = true; im.complete = false; im.naturalWidth = 0; im.onload = null; im.onerror = null; im.src = ''; im.begun = false;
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
        else { im.naturalWidth = W; if (im.onload) { im.onload(); } }
      }, env.opt.loadMs || 2);
    }(im));
  }
  env.begunCount = env.images.length;
}

// ---------------------------------------------------------------- a made-up canvas: it remembers what was put on it
function blank() { return { ground: false, frames: [], rings: [], texts: [], mixed: false, a: 1, from: null, to: null }; }
function copyPic(p) {
  var q = blank(), i;
  q.ground = p.ground; q.mixed = p.mixed; q.a = p.a; q.from = p.from; q.to = p.to;
  for (i = 0; i < p.frames.length; i++) { q.frames.push(p.frames[i]); }
  for (i = 0; i < p.rings.length; i++) { q.rings.push(p.rings[i]); }
  for (i = 0; i < p.texts.length; i++) { q.texts.push(p.texts[i]); }
  return q;
}
function Ctx(c) { this.c = c; this.globalAlpha = 1; this.fillStyle = ''; this.strokeStyle = ''; this.lineWidth = 1; this.font = ''; this.textBaseline = ''; }
Ctx.prototype.fillRect = function (x, y, w, h) {
  if (x !== 0 || y !== 0 || w !== W || h !== H || this.globalAlpha !== 1) { env.errors.push('a ground that is not the whole picture at full strength'); return; }
  this.c.pic = blank(); this.c.pic.ground = true; this.c.touched++;
};
Ctx.prototype.drawImage = function (src, x, y, w, h) {
  var fr;
  if (src && src.isCanvas) {
    if (x !== 0 || y !== 0 || w !== W || h !== H) { env.errors.push('a whole picture drawn at another place or size'); }
    if (this.globalAlpha >= 1) { this.c.pic = copyPic(src.pic); }
    else { this.c.pic = { ground: true, frames: [], rings: [], texts: [], mixed: true, a: this.globalAlpha, from: desc(this.c.pic), to: desc(src.pic) }; }
    this.c.touched++;
    return;
  }
  if (!src || !src.isFrame) { env.errors.push('something that is no picture was drawn'); return; }
  if (!src.complete || !src.naturalWidth) { env.errors.push('a picture that is not ready was drawn'); return; }
  if (this.globalAlpha !== 1) { env.errors.push('a frame drawn at less than full strength'); }
  fr = frameOf(src.src);
  this.c.pic.frames.push({ k: fr.k, f: fr.f, x: x, y: y, w: w, h: h }); this.c.touched++;
};
Ctx.prototype.strokeRect = function (x, y, w, h) { this.c.pic.rings.push({ x: x, y: y, w: w, h: h, wide: this.lineWidth, ink: this.strokeStyle }); this.c.touched++; };
function sizeOf(font) { var m = /(\d+)px/.exec(font); return m ? parseInt(m[1], 10) : 0; }
Ctx.prototype.measureText = function (t) { return { width: String(t).length * sizeOf(this.font) * (/^bold /.test(this.font) ? 0.56 : 0.5) }; };
Ctx.prototype.fillText = function (t, x, y) {
  var px = sizeOf(this.font), bold = /^bold /.test(this.font);
  if (!px) { env.errors.push('lettering without a size'); }
  this.c.pic.texts.push({ t: String(t), x: x, y: y, px: px, bold: bold, wide: String(t).length * px * (bold ? 0.56 : 0.5), ink: this.fillStyle }); this.c.touched++;
};
function Canvas(main) {
  this.isCanvas = true; this.main = main; this.width = main ? W : 300; this.height = main ? H : 150; this.className = ''; this.onclick = null;
  this.pic = blank(); this.touched = 0; this.g = new Ctx(this);
}
Canvas.prototype.getContext = function () { return this.g; };
Canvas.prototype.getBoundingClientRect = function () { return { left: env.left, top: env.top, width: W * env.scale, height: H * env.scale }; };

// what a canvas shows, as text. A frame: K<fractal>F<frame>@<left>,<wide>x<high> (how far down is checked apart).
function ringName(r) {
  var i, b;
  for (i = 0; i < N; i++) { b = REAL.boxes[i]; if (r.x === b[0] && r.y === b[1] && r.w === b[2] - b[0] && r.h === b[3] - b[1]) { return 'ring' + i; } }
  return 'ring?';
}
function words(pic, left) {
  var out = [], i, t;
  for (i = 0; i < pic.texts.length; i++) { t = pic.texts[i]; if ((t.x < W / 2) === left) { out.push(t.t); } }
  return out.join(' ');
}
function desc(pic) {
  var out = [], i, f;
  if (pic.mixed) { return 'going over'; }
  if (!pic.ground && !pic.frames.length) { return 'nothing'; }
  if (!pic.ground) { out.push('NO GROUND'); }
  for (i = 0; i < pic.frames.length; i++) { f = pic.frames[i]; out.push('K' + f.k + 'F' + f.f + '@' + f.x + ',' + f.w + 'x' + f.h); }
  for (i = 0; i < pic.rings.length; i++) { out.push(ringName(pic.rings[i])); }
  if (pic.texts.length) { out.push('[' + words(pic, true) + '][' + words(pic, false) + ']'); }
  return out.join(' ');
}
// what the picture of a state is
function want(k, o, s, v) {
  if (v === ALL) { return 'K' + k + 'F' + TW + '@0,' + W + 'x' + H + ((s >= 0 && s !== o) ? ' ring' + s : '') + ' ring' + o; }
  if (s < 0) { return 'K' + k + 'F' + (NV * o + v) + '@0,' + W + 'x' + H; }
  return 'K' + k + 'F' + (NV * o + v) + '@0,' + (W / 2) + 'x' + (H / 2) + ' K' + k + 'F' + (NV * s + v) + '@' + (W / 2) + ',' + (W / 2) + 'x' + (H / 2)
         + ' [' + (o + 1) + '. ' + REAL.entries[o] + '][' + (s + 1) + '. ' + REAL.entries[s] + ']';
}
// two shapes side by side: both pictures equally far down and inside the picture, the lettering of each above its
// picture, inside its half, its number bold and nothing else, its rows apart
function sideBySideOk(pic) {
  var a = pic.frames[0], b = pic.frames[1], i, j, t, u, lo, hi;
  if (pic.frames.length !== 2 || a.y !== b.y || a.y < 0 || a.y + a.h > H) { return 'the two pictures do not stand side by side inside the picture'; }
  for (i = 0; i < pic.texts.length; i++) {
    t = pic.texts[i]; lo = t.x < W / 2 ? 0 : W / 2; hi = lo + W / 2;
    if (t.x < lo || t.x + t.wide > hi) { return 'lettering reaches out of its half: ' + t.t; }
    if (t.y > a.y || t.y - t.px < 0) { return 'lettering not above its picture or out of the picture: ' + t.t; }
    for (j = 0; j < i; j++) {
      u = pic.texts[j];
      if ((u.x < W / 2) === (t.x < W / 2) && Math.abs(u.y - t.y) < t.px && u.x < t.x + t.wide && t.x < u.x + u.wide) { return 'lettering on lettering: ' + u.t + ' / ' + t.t; }
    }
  }
  j = 0; for (i = 0; i < pic.texts.length; i++) { if (pic.texts[i].bold) { j++; if (!/^\d+\.$/.test(pic.texts[i].t)) { return 'a bold word that is no number'; } } }
  if (j !== 2) { return 'not exactly the two numbers are bold'; }
  return '';
}

// ---------------------------------------------------------------- the made-up page
function El(attrs) { this.attrs = attrs || {}; this.className = ''; this.onclick = null; }
El.prototype.getAttribute = function (a) { return this.attrs.hasOwnProperty(a) ? this.attrs[a] : null; };
El.prototype.setAttribute = function (a, v) { this.attrs[a] = String(v); };

var document = {
  hidden: false,
  getElementById: function (id) { return env.els[id]; },
  createElement: function (tag) {
    var c;
    if (tag !== 'canvas') { env.errors.push('the script made a ' + tag); return {}; }
    if (env.opt.noSpare) { throw new Error('no more canvases'); }
    c = new Canvas(false); env.spares.push(c); return c;
  },
  addEventListener: function (type, f) { env.docHandlers[type] = f; }
};

function linePs(list) {
  var out = [], i, a;
  for (i = 0; i < list.length; i++) {
    a = list[i] === 'all' ? { 'data-all': '1' } : { 'data-k': String(list[i][0]), 'data-o': String(list[i][1]) };
    out.push(new El(a));
  }
  return out;
}
function freshPage(opt) {
  var i, j, k;
  env = { now: 0, visible: true, screenEvery: 1000 / 60, screenLeft: 0, screenQ: [], timers: [], jobs: [], images: [], begunCount: 0, errors: [], log: [], last: '',
          nextId: 1, opt: opt || {}, docHandlers: {}, els: {}, pA: linePs(REAL.linesA), pB: linePs(REAL.linesB), fb: [], vb: [], spares: [], scale: 1, left: 70, top: 147 };
  env.pA[0].className = 'on';
  for (i = 0; i <= NV; i++) { env.vb.push(new El({ 'data-v': String(i), 'aria-pressed': i === 0 ? 'true' : 'false' })); }
  env.play = new El({ id: 'play' }); env.vb.push(env.play);
  for (i = 0; i < REAL.order.length; i++) { env.fb.push(new El({ 'data-k': REAL.order[i], 'aria-pressed': i === 0 ? 'true' : 'false' })); }
  env.list = { value: '0', options: [], onchange: null }; env.list2 = { value: '', options: [{ text: REAL.nothing }], onchange: null };
  for (i = 0; i < N; i++) { env.list.options.push({ text: REAL.entries[i] }); env.list2.options.push({ text: REAL.entries[i] }); }
  env.linesA = new El({ id: 'lines', 'data-view': '0' }); env.linesA.className = 'lines'; env.linesA.getElementsByTagName = function () { return env.pA; };
  env.linesB = new El({ id: 'lines2', 'data-view': '0' }); env.linesB.className = 'lines off'; env.linesB.getElementsByTagName = function () { return env.pB; };
  env.main = new Canvas(true);
  env.els.option = env.list; env.els.second = env.list2; env.els.lines = env.linesA; env.els.lines2 = env.linesB; env.els.pic = env.main;
  env.els.fractals = { getElementsByTagName: function () { return env.fb; } };
  env.els.views = { getElementsByTagName: function () { return env.vb; } };
  document.hidden = false;
  window.requestAnimationFrame = env.opt.noScreenClock ? null : function (f) { var id = env.nextId++; env.screenQ.push({ id: id, f: f }); return id; };
  window.cancelAnimationFrame = env.opt.noScreenClock ? null : function (id) { var j; for (j = 0; j < env.screenQ.length; j++) { if (env.screenQ[j].id === id) { env.screenQ.splice(j, 1); return; } } };
  window.setTimeout = function (f, ms) { var id = env.nextId++; env.timers.push({ id: id, at: env.now + (ms || 0), f: f }); return id; };
  window.clearTimeout = function (id) { var j; for (j = 0; j < env.timers.length; j++) { if (env.timers[j].id === id) { env.timers.splice(j, 1); return; } } };
  SLIDE_DATA = { order: REAL.order.slice(0), size: REAL.size.slice(0), views: REAL.views, stay: REAL.stay, fade: opt && opt.noFade ? 0 : REAL.fade, boxes: REAL.boxes, set: {} };
  for (i = 0; i < REAL.order.length; i++) {
    k = REAL.order[i];
    SLIDE_DATA.set[k] = { mime: REAL.mime, frames: [] };
    for (j = 0; j < REAL.count; j++) { SLIDE_DATA.set[k].frames.push('K' + k + 'F' + j); }
  }
  try { pageScript(); } catch (e) { env.errors.push('the script threw at the start: ' + (e && e.message ? e.message : e)); }
  env.ran = true;
}

// the lines that show: "k/o" or "all" for the first list's place; for the second's "off" when the place is not on
// the page (no second option), "empty" when the place is kept and no line shows in it (a second option in the view
// of all the shapes)
function onOf(ps) {
  var i, on = [], a;
  for (i = 0; i < ps.length; i++) { if (ps[i].className === 'on') { on.push(i); } else if (ps[i].className !== '') { on.push(-1); } }
  if (on.length !== 1 || on[0] < 0) { return '?' + on.length; }
  a = ps[on[0]].attrs;
  return a.hasOwnProperty('data-all') ? 'all' : a['data-k'] + '/' + a['data-o'];
}
function pressed(bs, attr) { var i, on = []; for (i = 0; i < bs.length; i++) { if (bs[i].getAttribute('aria-pressed') === 'true') { on.push(bs[i].getAttribute(attr)); } } return on.length === 1 ? on[0] : '?' + on.length; }
function marksNow() {
  var b = env.linesB.className === 'lines off' ? (onOf(env.pB) === '?0' ? 'off' : 'off BUT ' + onOf(env.pB))
          : (env.linesB.className === 'lines' ? (onOf(env.pB) === '?0' ? 'empty' : onOf(env.pB)) : 'CLASS ' + env.linesB.className);
  return 'A=' + onOf(env.pA) + ' B=' + b + ' view=' + pressed(env.vb, 'data-v') + ' fractal=' + pressed(env.fb, 'data-k') + ' list=' + env.list.value + ' second=' + env.list2.value
         + ' place=' + env.linesA.attrs['data-view'] + env.linesB.attrs['data-view'] + ' canvas=' + env.main.className;
}
function marksOf(k, o, s, v) {
  return 'A=' + (v === ALL ? 'all' : k + '/' + o) + ' B=' + (s < 0 ? 'off' : (v === ALL ? 'empty' : k + '/' + s)) + ' view=' + v + ' fractal=' + k + ' list=' + o + ' second=' + (s < 0 ? '' : s)
         + ' place=' + v + v + ' canvas=' + (v === ALL ? 'cells' : '');
}
function picNow() { return desc(env.main.pic); }
// at the end of every step of the clock: what the picture shows and what is marked, when either changed
function note() {
  var p = env.main.pic, d = desc(p), m = marksNow(), s = d + (p.mixed ? ' ' + p.a + ' ' + p.from + ' > ' + p.to : '') + ' # ' + m;
  if (s !== env.last) { env.last = s; env.log.push({ t: env.now, pic: d, mixed: p.mixed, a: p.a, from: p.from, to: p.to, marks: m, list: env.list.value }); }
}

function drain() { var n = 0; while (env.jobs.length) { env.jobs.shift()(); n++; env.ran = true; if (n > 200000) { throw new Error('the answers never end'); } } }
function step() {
  var i, due, q;
  drain(); pump();
  do {
    due = null;
    for (i = 0; i < env.timers.length; i++) { if (env.timers[i].at <= env.now) { due = env.timers.splice(i, 1)[0]; break; } }
    if (due) { due.f(); env.ran = true; drain(); pump(); }
  } while (due);
  if (env.visible && !env.opt.noScreenClock) {
    env.screenLeft -= 1;
    if (env.screenLeft <= 0) {
      env.screenLeft += env.screenEvery; q = env.screenQ; env.screenQ = [];
      for (i = 0; i < q.length; i++) { q[i].f(env.now); env.ran = true; drain(); pump(); }
    }
  }
  if (env.ran) { note(); env.ran = false; }      // nothing of the script ran in this step: nothing can have changed
  env.now += 1;
}
function run(ms) { var i; for (i = 0; i < ms; i++) { step(); } }
function act(f, what) { env.ran = true; try { f(); } catch (e) { env.errors.push('the script threw at ' + what + ': ' + (e && e.message ? e.message : e)); } }
function click(el) { act(function () { el.onclick(); }, 'a press'); }
function choose(p) { env.list.value = String(p); act(function () { env.list.onchange(); }, 'a change of the first list'); }
function choose2(p) { env.list2.value = p < 0 ? '' : String(p); act(function () { env.list2.onchange(); }, 'a change of the second list'); }
// a click on the picture at the place (x, y) of the picture's own points, wherever and however large it stands on the screen
function clickAt(x, y) { act(function () { env.main.onclick({ clientX: env.left + x * env.scale, clientY: env.top + y * env.scale }); }, 'a click on the picture'); }
function clickCell(i, fx, fy) { var b = REAL.boxes[i]; clickAt(b[0] + (b[2] - b[0]) * (fx === undefined ? 0.5 : fx), b[1] + (b[3] - b[1]) * (fy === undefined ? 0.5 : fy)); }

var SETTLE = FADE + 80;             // after a change by hand the new picture stands at the latest after this long
function noErrors(what) { check(env.errors.length === 0, what + ': nothing went wrong in the script' + (env.errors.length ? ' -- ' + env.errors.slice(0, 3).join('; ') : '')); }
function is(k, o, s, v) { return picNow() === want(k, o, s, v) && marksNow() === marksOf(k, o, s, v); }
function whyNot(k, o, s, v) { return is(k, o, s, v) ? '' : ' -- picture: ' + picNow() + ' (expected ' + want(k, o, s, v) + '); marks: ' + marksNow() + ' (expected ' + marksOf(k, o, s, v) + ')'; }
function stays(ms, k, o, s, v, what) {
  var n = env.log.length; run(ms);
  check(env.log.length === n && is(k, o, s, v), what + whyNot(k, o, s, v) + (env.log.length !== n ? ' -- something changed' : ''));
}
// the log from entry n on: the pictures that stood (not on the way from one to the next), one after the other;
// the time before the first picture, when nothing is drawn yet, is left out
function stood(n) {
  var out = [], i, e;
  for (i = n; i < env.log.length; i++) { e = env.log[i]; if (!e.mixed && e.pic !== 'nothing' && (!out.length || out[out.length - 1].pic !== e.pic)) { out.push(e); } }
  return out;
}
// from entry n of the log on the picture was never on its way from one picture to the next
function noMix(n) { var i; for (i = n; i < env.log.length; i++) { if (env.log[i].mixed) { return false; } } return true; }
// a play as the log from entry n on shows it, for fractal k, second option s, view v: the twelve options in order,
// each beginning one stay after the one before, each going over evenly and then standing; the first list moving along
function checkPlay(n, k, s, v, what, slack) {
  var at = [], i, e, o, ok = true, gaps = [], seen = [], last = -1, first = true, why = '';
  slack = slack || 22;
  for (i = n; i < env.log.length; i++) {
    e = env.log[i]; o = parseInt(e.list, 10);
    if (o !== last) { if (o !== last + 1 && !(first && o === 0)) { ok = false; why = 'the first list goes from ' + last + ' to ' + o; } at.push(e.t); last = o; first = false; }
    if (e.marks !== marksOf(k, o, s, v)) { ok = false; why = 'at ' + e.t + ' ms the marks are ' + e.marks; }
    if (!e.mixed) {
      if (e.pic === want(k, o, s, v)) { seen[o] = true; }
      else if (!(o > 0 && e.pic === want(k, o - 1, s, v) && e.t - at[at.length - 1] <= 40) && i > n) { ok = false; why = 'at ' + e.t + ' ms the picture is ' + e.pic + ' while the list shows ' + o; }
    }
  }
  for (o = 0; o < N; o++) { if (!seen[o]) { ok = false; why = 'the picture of option ' + o + ' never stood'; } }
  for (i = 1; i < at.length; i++) { gaps.push(at[i] - at[i - 1]); if (Math.abs(at[i] - at[i - 1] - STAY) > slack) { ok = false; why = 'a stay of ' + (at[i] - at[i - 1]) + ' ms'; } }
  check(ok && at.length === N && last === N - 1, what + ': the ' + N + ' options one after the other, each with its picture, its line and the first list\'s entry; each stays ' + STAY + ' ms (stays: ' + gaps.join(', ') + ')' + (why ? ' -- ' + why : ''));
  return at;
}
// from entry n of the log on the picture goes over evenly from one picture to the next within the time of a change
function checkFade(n, fromPic, toPic, what) {
  var i, e, t0 = -1, t1 = -1, even = true, lastA = -1, got = 0;
  for (i = n; i < env.log.length; i++) {
    e = env.log[i];
    if (e.mixed) {
      got++; if (t0 < 0) { t0 = e.t; }
      if (e.a < lastA || e.from !== fromPic || e.to !== toPic || Math.abs(e.a - (e.t - t0) / FADE) > 0.08) { even = false; }
      lastA = e.a;
    } else if (t0 >= 0 && t1 < 0) { t1 = e.t; if (e.pic !== toPic) { even = false; } }
  }
  check(got >= 8 && even && t1 >= 0 && Math.abs((t1 - t0) - FADE) <= 20, what + ': the picture goes over evenly from the one to the other (' + got + ' steps between, each stronger than the one before, in ' + (t1 - t0) + ' ms)');
}
// brings the page to a state by hand, as a reader would, and waits until it stands
function go(k, o, s, v) {
  var i;
  for (i = 0; i < REAL.order.length; i++) { if (REAL.order[i] === k) { click(env.fb[i]); } }
  click(env.vb[v]); choose(o); choose2(s); run(SETTLE);
}

// ---------------------------------------------------------------- the trials
var i, j, k, o, s, v, n, t0, ok, why, bad, d, st, at, total, e;
var WHOLE = STAY * (N - 1);         // from the first option of a play to the last

say('the page: ' + N + ' options, ' + NV + ' views and the view of all of them, ' + REAL.count + ' frames a fractal, ' + REAL.linesA.length + ' + ' + REAL.linesB.length + ' lines; the picture is ' + W + ' x ' + H
    + '; an option stays ' + STAY + ' ms, a change takes ' + FADE + ' ms; a whole play takes ' + WHOLE + ' ms');
check(N === 12 && NV === 3 && REAL.count === 37 && REAL.order.length === 3, 'twelve options, three views of a shape, 37 frames for each of the three fractals');
check(STAY === 2500 && FADE === 250, 'in a play an option stays 2500 ms; a change of picture takes 250 ms');
ok = REAL.entries.length === N; for (i = 0; i < N; i++) { if (!REAL.entries[i] || REAL.entries[i].length < 5) { ok = false; } }
check(ok, 'the lists have twelve entries with words');
ok = true;
for (i = 0; i < N; i++) {
  d = REAL.boxes[i];
  if (!(d[0] >= 0 && d[1] >= 0 && d[2] <= W && d[3] <= H && d[0] < d[2] && d[1] < d[3])) { ok = false; }
  if (Math.floor((d[0] + d[2]) / 2 / (W / 4)) !== i % 4 || Math.floor((d[1] + d[3]) / 2 / (H / 3)) !== Math.floor(i / 4)) { ok = false; }
  for (j = 0; j < i; j++) { e = REAL.boxes[j]; if (d[0] < e[2] && e[0] < d[2] && d[1] < e[3] && e[1] < d[3]) { ok = false; } }
}
check(ok, 'the boxes of the twelve cells: inside the picture, none on another, four across and three down in the lists\' order');
n = 0; for (i = 0; i < REAL.linesA.length; i++) { if (REAL.linesA[i] === 'all') { n++; } }
check(REAL.linesA.length === 3 * N + 1 && n === 1 && REAL.linesB.length === 3 * N, 'the lines in the page: for the first list one for each option and fractal and the one of all twelve (' + REAL.linesA.length + '); for the second list one for each option and fractal (' + REAL.linesB.length + ')');

say('1. Opening');
freshPage();
check(picNow() === 'nothing' && env.list.value === '0' && env.list2.value === '', 'before the frames are decoded nothing is drawn over the picture that is in the page itself; the lists show their first entries');
run(400);
noErrors('opening');
check(is(K0, 0, -1, 0), 'it opens with the first option of the first fractal, the shape itself, no second option; its line shows' + whyNot(K0, 0, -1, 0));
check(stood(0).length === 1 && noMix(0), 'the first picture is put up at once (nothing goes over)');
n = env.log.length; run(4 * STAY);
check(env.log.length === n && is(K0, 0, -1, 0), 'the page does not play by itself: after ' + (4 * STAY) + ' ms everything is as it opened');
total = REAL.order.length * REAL.count;
check(env.images.length === total, 'meanwhile the frames of the other fractals are decoded too (' + env.images.length + ' of ' + total + ' pictures made)');
check(env.spares.length === 2, 'two pictures are kept aside for going over evenly (' + env.spares.length + ')');

say('2. Every option in every view for every fractal: its own frame, its own line');
for (i = 0; i < REAL.order.length; i++) {
  k = REAL.order[i]; click(env.fb[i]); run(SETTLE);
  for (v = 0; v <= NV; v++) {
    click(env.vb[v]); run(SETTLE); bad = [];
    for (o = 0; o < N; o++) { choose(o); run(SETTLE); if (!is(k, o, -1, v)) { bad.push(o + whyNot(k, o, -1, v)); } }
    check(bad.length === 0, 'fractal ' + k + ', view ' + v + ': each of the twelve entries of the first list shows ' + (v === ALL ? 'all twelve with its cell framed, and the line of all twelve' : 'its own frame and its own line')
          + (bad.length ? ' -- not: ' + bad.slice(0, 2).join(' | ') : ''));
  }
}
noErrors('every option in every view');
go(K0, 3, -1, 0); n = env.log.length; choose(7); run(SETTLE + 40);
checkFade(n, want(K0, 3, -1, 0), want(K0, 7, -1, 0), 'a change of the first list');
go(K0, 7, -1, 0); n = env.log.length; click(env.vb[2]); run(SETTLE + 40);
checkFade(n, want(K0, 7, -1, 0), want(K0, 7, -1, 2), 'a change of view');
check(env.log[n].marks === marksOf(K0, 7, -1, 2) || env.log[n + 1].marks === marksOf(K0, 7, -1, 2), 'the line, the button and the lists change when the picture begins to go over, not at its end');
choose('99'); run(SETTLE); check(is(K0, N - 1, -1, 2), 'a first list whose field holds no entry ("99"): the nearest entry is taken, and the list shows it' + whyNot(K0, N - 1, -1, 2));
choose('x'); run(SETTLE); check(is(K0, 0, -1, 2), 'a first list whose field holds no number: the first entry' + whyNot(K0, 0, -1, 2));
noErrors('changes of the first list and of the view');

say('3. The second list: two shapes side by side at half size, the first list\'s on the left, each with its number and its entry\'s words; two lines');
go(K1, 0, -1, 0); bad = []; why = '';
for (o = 0; o < N; o++) {
  choose(o);
  for (s = 0; s < N; s++) {
    choose2(s); run(SETTLE);
    if (!is(K1, o, s, 0)) { bad.push(o + '+' + s + whyNot(K1, o, s, 0)); }
    else { d = sideBySideOk(env.main.pic); if (d) { why = d; bad.push(o + '+' + s + ' ' + d); } }
  }
}
check(bad.length === 0, 'second fractal, the shape itself: all 144 pairs of a first and a second option (also twice the same): both frames at half size side by side, the first list\'s on the left; '
      + 'above each its number, bold, and its entry\'s words, inside its half; the first list\'s line and under it the second\'s' + (bad.length ? ' -- not: ' + bad.slice(0, 2).join(' | ') : ''));
for (v = 1; v < NV; v++) {
  click(env.vb[v]); bad = [];
  for (o = 0; o < N; o += 5) { choose(o); for (s = 1; s < N; s += 3) { choose2(s); run(SETTLE); if (!is(K1, o, s, v) || sideBySideOk(env.main.pic)) { bad.push(o + '+' + s + whyNot(K1, o, s, v)); } } }
  check(bad.length === 0, 'view ' + v + ': twelve pairs tried, the same holds' + (bad.length ? ' -- not: ' + bad.slice(0, 2).join(' | ') : ''));
}
go(K1, 6, 4, 0); n = env.log.length; choose2(-1); run(SETTLE + 40);
check(is(K1, 6, -1, 0), 'the second list back at its first entry: one shape again at full size, one line' + whyNot(K1, 6, -1, 0));
checkFade(n, want(K1, 6, 4, 0), want(K1, 6, -1, 0), 'from two shapes to one');
choose2(9); run(SETTLE); click(env.vb[ALL]); run(SETTLE);
check(is(K1, 6, 9, ALL), 'all twelve with a second option: the frame with all twelve, a frame round the second option\'s cell and one round the first\'s; one line, the line of all twelve, and the second line\'s place kept empty' + whyNot(K1, 6, 9, ALL));
d = env.main.pic.rings;
check(d.length === 2 && ringName(d[1]) === 'ring6' && d[1].wide > d[0].wide && d[0].wide > 0, 'the frame round the chosen option\'s cell is drawn last and is the wider one (' + (d.length === 2 ? d[1].wide + ' against ' + d[0].wide : d.length + ' frames') + ')');
choose2(6); run(SETTLE);
check(is(K1, 6, 6, ALL) && env.main.pic.rings.length === 1, 'all twelve, the second option the same as the first: one frame, the wide one');
click(env.vb[1]); run(SETTLE);
check(is(K1, 6, 6, 1), 'back in a view of one shape the second option is still there: the two side by side' + whyNot(K1, 6, 6, 1));
click(env.fb[2]); run(SETTLE);
check(is(K2, 6, 6, 1), 'a fractal button keeps the option, the second option and the view' + whyNot(K2, 6, 6, 1));
choose2('x'); run(SETTLE); check(is(K2, 6, -1, 1), 'a second list whose field holds no number: no second option' + whyNot(K2, 6, -1, 1));
choose2('77'); run(SETTLE); check(is(K2, 6, N - 1, 1), 'a second list whose field holds no entry ("77"): the nearest entry' + whyNot(K2, 6, N - 1, 1));
noErrors('the second list');

say('4. A click on each of the twelve cells of all twelve: that option is chosen and shown in the first view');
bad = [];
for (j = 0; j < 2; j++) {
  for (i = 0; i < N; i++) {
    go(K0, (i + 5) % N, -1, ALL); env.scale = j === 0 ? 1 : 0.3688; env.left = j === 0 ? 70 : 13; env.top = j === 0 ? 147 : 237;
    clickCell(i); run(SETTLE);
    if (!is(K0, i, -1, 0)) { bad.push('cell ' + i + whyNot(K0, i, -1, 0)); }
  }
  check(bad.length === 0, 'the picture ' + Math.round(W * env.scale) + ' wide on the screen: a click in the middle of each cell' + (bad.length ? ' -- not: ' + bad.slice(0, 2).join(' | ') : ''));
}
bad = [];
for (i = 0; i < N; i++) {
  for (j = 0; j < 4; j++) {
    go(K0, (i + 1) % N, -1, ALL); clickCell(i, j % 2 ? 0.97 : 0.03, j > 1 ? 0.97 : 0.03); run(SETTLE);
    if (!is(K0, i, -1, 0)) { bad.push('cell ' + i + ' corner ' + j); }
  }
}
check(bad.length === 0, 'a click near each of the four corners of each cell chooses that cell too' + (bad.length ? ' -- not: ' + bad.slice(0, 4).join(', ') : ''));
env.scale = 1; env.left = 70; env.top = 147;
go(K0, 2, 8, ALL); clickCell(10); run(SETTLE);
check(is(K0, 10, 8, 0), 'with a second option chosen: the clicked option in the first view, the second beside it' + whyNot(K0, 10, 8, 0));
n = env.log.length; clickCell(3); run(SETTLE);
check(env.log.length === n && is(K0, 10, 8, 0), 'a click on the picture when not all twelve show does nothing');
go(K0, 2, -1, ALL); env.scale = 0; n = env.log.length; clickCell(5); run(SETTLE); env.scale = 1;
check(env.log.length === n && is(K0, 2, -1, ALL), 'a picture without a size on the screen: a click does nothing, nothing goes wrong');
noErrors('clicks on the cells');

say('5. Play: the twelve options one after the other in the view that shows; it ends on the last and stays');
for (v = 0; v <= NV; v++) {
  go(K0, 7, -1, v); n = env.log.length; click(env.play); run(WHOLE + STAY);
  at = checkPlay(n, K0, -1, v, 'Play in view ' + v + ' (the list showed entry 7 before)');
  check(env.log[n].list === '0' && env.log[n].t - (env.now - WHOLE - STAY) <= 20, 'it begins with the first option at once');
  stays(2 * STAY, K0, N - 1, -1, v, 'after the last option nothing more happens: it stays on the last');
}
go(K1, 4, 9, 1); n = env.log.length; click(env.play); run(WHOLE + STAY);
checkPlay(n, K1, 9, 1, 'Play with a second option chosen (second fractal, view 1): the first list\'s shape changes, the second stays beside it');
stays(STAY, K1, N - 1, 9, 1, 'and it stays on the last');
go(K2, 4, 9, ALL); n = env.log.length; click(env.play); run(WHOLE + STAY);
checkPlay(n, K2, 9, ALL, 'Play in the view of all twelve with a second option (third fractal): the wide frame moves from cell to cell, the other stays');
go(K0, 0, -1, 0); n = env.log.length; click(env.play); run(STAY + SETTLE + 60);
d = -1; for (i = n; i < env.log.length; i++) { if (env.log[i].list === '1') { d = i; break; } }
checkFade(d, want(K0, 0, -1, 0), want(K0, 1, -1, 0), 'in a play, from the first option to the second');
noErrors('Play');

say('6. Changes while it plays: the play stops at the option that shows, the change is made, everything else is kept');
go(K0, 0, -1, 0); click(env.play); run(STAY + 700); check(env.list.value === '1', 'a play has come to the second option');
choose(8); run(SETTLE); stays(2 * STAY, K0, 8, -1, 0, 'the first list changed by hand: that option shows and the play has stopped');
click(env.play); run(2 * STAY + 700); choose2(4); run(SETTLE); stays(2 * STAY, K0, 2, 4, 0, 'the second list changed while the third option shows: the play stops there, the second option stands beside it');
click(env.play); run(3 * STAY + 700); click(env.vb[2]); run(SETTLE); stays(2 * STAY, K0, 3, 4, 2, 'a view button while the fourth option shows: the play stops there, the view changes');
click(env.play); run(STAY + 700); click(env.fb[1]); run(SETTLE); stays(2 * STAY, K1, 1, 4, 2, 'a fractal button while the second option shows: the play stops there, the fractal changes');
choose2(-1); click(env.vb[ALL]); run(SETTLE); click(env.play); run(4 * STAY + 700); clickCell(9); run(SETTLE);
stays(2 * STAY, K1, 9, -1, 0, 'a click on a cell while a play moves the frame: the play stops, the clicked option shows in the first view');
click(env.vb[1]); run(SETTLE); click(env.play); run(5 * STAY + 300); n = env.log.length; click(env.play); run(WHOLE + STAY);
checkPlay(n, K1, -1, 1, 'Play pressed again in the middle of a play: it begins anew with the first option');
click(env.play); run(STAY - 100); choose(6); run(60); n = env.log.length; choose(2); run(SETTLE + 60);
check(is(K1, 2, -1, 1), 'the list changed twice 60 ms apart while a play is about to go on: the option chosen last stands' + whyNot(K1, 2, -1, 1));
ok = true; for (i = n; i < env.log.length; i++) { if (!env.log[i].mixed && env.log[i].pic !== want(K1, 2, -1, 1)) { ok = false; } }
check(ok, 'the picture goes over to it from where it was; no other picture stands in between');
stays(2 * STAY, K1, 2, -1, 1, 'and the play does not go on');
click(env.play); run(STAY + 30); n = env.log.length; click(env.vb[0]); run(SETTLE + 60);
check(is(K1, 1, -1, 0), 'a view button 30 ms after a play went on to the second option (the picture is on its way): the second option in the new view' + whyNot(K1, 1, -1, 0));
stays(2 * STAY, K1, 1, -1, 0, 'and it stays');
noErrors('changes while it plays');

say('7. Quick changes by hand');
go(K0, 0, -1, 0); n = env.log.length; choose(3); choose(5); run(SETTLE);
d = stood(n);
check(is(K0, 5, -1, 0) && d.length === 2 && d[0].pic === want(K0, 0, -1, 0), 'the first list changed twice in the same instant: from the picture before to the last entry\'s picture, nothing of the other' + whyNot(K0, 5, -1, 0));
n = env.log.length; for (i = 0; i < 10; i++) { choose((i * 5 + 1) % N); click(env.vb[i % 4]); run(25); } run(SETTLE);
check(is(K0, (9 * 5 + 1) % N, -1, 9 % 4), 'ten changes of list and view 25 ms apart: it ends on the last' + whyNot(K0, (9 * 5 + 1) % N, -1, 9 % 4));
click(env.fb[1]); click(env.fb[2]); click(env.vb[1]); choose2(3); run(SETTLE);
check(is(K2, (9 * 5 + 1) % N, 3, 1), 'two fractal buttons, a view button and the second list in the same instant: all four changes hold' + whyNot(K2, (9 * 5 + 1) % N, 3, 1));
click(env.play); click(env.play); click(env.play); n = env.log.length; run(WHOLE + STAY);
checkPlay(n, K2, 3, 1, 'Play pressed three times in the same instant: one play');
noErrors('quick changes');

say('8. Before the frames are decoded');
freshPage({ loadMs: 400 });
run(100); choose(7); click(env.vb[1]);
check(picNow() === 'nothing' && pressed(env.vb, 'data-v') === '1', 'a list and a view button while the first frames are decoded: nothing is drawn yet, the pressed button changes at once');
run(500);
check(is(K0, 7, -1, 1) && stood(0).length === 1 && noMix(0), 'when they are decoded: the chosen option in the chosen view, put up at once' + whyNot(K0, 7, -1, 1));
noErrors('a change before decoding');
freshPage({ loadMs: 600 });      // the third fractal's frames are begun when the first change has gone over, and take 600 ms from then
run(620); check(is(K0, 0, -1, 0), 'a page whose frames take 600 ms: the first picture stands');
choose(4); run(SETTLE); n = env.log.length; click(env.fb[2]);
check(pressed(env.fb, 'data-k') === K2 && picNow() === want(K0, 4, -1, 0) && onOf(env.pA) === K0 + '/4', 'a fractal whose frames are not decoded yet: its button is the pressed one at once; the picture and the line before stay');
run(250); check(picNow() === want(K0, 4, -1, 0) && onOf(env.pA) === K0 + '/4', 'while the new frames are decoded the picture and its line stay');
run(600 + SETTLE); check(is(K2, 4, -1, 0), 'when they are decoded: the same option of the new fractal with its own line' + whyNot(K2, 4, -1, 0));
noErrors('a fractal not decoded yet');
freshPage({ loadMs: 400 });
run(100); click(env.play); n = env.log.length; run(420 + WHOLE + STAY);
checkPlay(n, K0, -1, 0, 'Play pressed before anything is decoded: the play runs when the frames are there');
noErrors('Play before decoding');
freshPage({ loadMs: 300 });
run(320); click(env.fb[1]); run(20); click(env.play); n = env.log.length; run(400 + WHOLE + STAY);
check(is(K1, N - 1, -1, 0), 'a fractal button and then Play before that fractal is decoded: the play of that fractal runs to its end' + whyNot(K1, N - 1, -1, 0));
ok = true; for (i = n; i < env.log.length; i++) { if (!env.log[i].mixed && env.log[i].pic.indexOf('K' + K1 + 'F') !== 0 && env.log[i].pic !== want(K0, 0, -1, 0)) { ok = false; } }
check(ok, 'no picture of the fractal before stands in it after the play began');
noErrors('fractal and Play before decoding');

say('9. The page is hidden in the middle of a play (the screen asks for no frames), then seen again');
freshPage(); run(300); click(env.play); run(3 * STAY + 900); n = env.log.length; env.visible = false; run(4 * STAY);
check(env.log.length === n && env.list.value === '3', 'hidden while the fourth option shows: nothing changes');
env.visible = true; run(WHOLE);
check(is(K0, N - 1, -1, 0), 'seen again: the play goes on from where it was and ends on the last option' + whyNot(K0, N - 1, -1, 0));
d = stood(0); ok = d.length === N + 0; for (i = 0; i < d.length && i < N; i++) { if (d[i].pic !== want(K0, i, -1, 0)) { ok = false; } }
check(ok, 'no option is left out (' + d.length + ' pictures stood, in order)');
noErrors('hidden');

say('10. A slow screen (4 frames a second)');
freshPage(); env.screenEvery = 250; run(600); click(env.play); n = env.log.length; t0 = env.now; run(WHOLE + STAY + 1500);
d = stood(n); ok = true; j = 0;
for (i = 0; i < d.length; i++) { if (d[i].pic === want(K0, j, -1, 0)) { j++; } else if (!(i === 0)) { ok = false; } }
check(ok && j === N && is(K0, N - 1, -1, 0), 'every option\'s picture stands, in order, and it ends on the last (' + j + ' of ' + N + ')' + whyNot(K0, N - 1, -1, 0));
e = -1; for (i = n; i < env.log.length; i++) { if (env.log[i].list === String(N - 1)) { e = env.log[i].t; break; } }
check(Math.abs((e - t0) - WHOLE) <= 520, 'the play takes its time, not longer (' + (e - t0) + ' ms to the last option against ' + WHOLE + ')');
noErrors('slow screen');

say('11. A browser without the screen\'s clock (timers instead)');
freshPage({ noScreenClock: true }); run(300); click(env.play); n = env.log.length; run(WHOLE + STAY + 600);
checkPlay(n, K0, -1, 0, 'Play', 60);
go(K0, 5, 2, 1); check(is(K0, 5, 2, 1), 'a change by hand' + whyNot(K0, 5, 2, 1));
noErrors('timers');

say('12. Decoding that misbehaves');
freshPage({ decode: 'never' }); run(1400);
check(picNow() === 'nothing', 'decoding never answers: nothing is drawn for the first 1.4 s (the picture in the page itself shows)');
run(400); check(is(K0, 0, -1, 0), 'after 1.5 s the first picture stands all the same' + whyNot(K0, 0, -1, 0));
choose(5); run(SETTLE); check(is(K0, 5, -1, 0), 'and a change by hand works'); noErrors('decoding never answers');
freshPage({ decode: 'reject' }); run(300); choose(5); run(SETTLE); check(is(K0, 5, -1, 0), 'decoding says no: the page works all the same'); noErrors('decoding says no');
freshPage({ decode: 'throw' }); run(300); choose(5); run(SETTLE); check(is(K0, 5, -1, 0), 'decoding throws: the page works all the same'); noErrors('decoding throws');
freshPage({ noDecode: true }); run(300); choose(5); run(SETTLE); check(is(K0, 5, -1, 0), 'a browser that cannot decode ahead: the page works all the same'); noErrors('no decoding ahead');

say('13. One frame is broken');
i = {}; i['K' + K0 + 'F' + (NV * 4)] = true; freshPage({ broken: i }); run(300);
choose(4); run(SETTLE);
check(picNow() === '' && marksNow() === marksOf(K0, 4, -1, 0), 'the broken frame\'s place stays white; its line shows (picture: "' + picNow() + '")');
choose(5); run(SETTLE); check(is(K0, 5, -1, 0), 'the next option shows as ever');
choose2(4); run(SETTLE);
check(env.main.pic.frames.length === 1 && env.main.pic.frames[0].f === NV * 5 && words(env.main.pic, false) === '5. ' + REAL.entries[4], 'beside another option: the broken one\'s half stays white under its lettering');
noErrors('broken frame');

say('14. A browser that gives no pictures to keep aside');
freshPage({ noSpare: true }); run(300);
check(is(K0, 0, -1, 0), 'the first picture stands' + whyNot(K0, 0, -1, 0));
n = env.log.length; choose(6); run(40);
check(is(K0, 6, -1, 0) && stood(n).length === 1, 'a change is put up at once, without going over' + whyNot(K0, 6, -1, 0));
click(env.play); n = env.log.length; run(WHOLE + STAY);
checkPlay(n, K0, -1, 0, 'Play');
check(noMix(0), 'nothing was ever on its way from one picture to the next');
noErrors('no pictures aside');

say('15. The page comes back to the front');
freshPage(); run(300); choose(3); choose2(8); run(SETTLE); n = env.main.touched;
check(typeof env.docHandlers.visibilitychange === 'function', 'the script listens for the page being seen again');
if (env.docHandlers.visibilitychange) { env.docHandlers.visibilitychange(); }
check(env.main.touched > n && is(K0, 3, 8, 0), 'what shows is drawn once more, the same picture' + whyNot(K0, 3, 8, 0));
noErrors('back to the front');

say('');
say(holds + ' hold, ' + fails + ' fail');
WScript.Quit(fails ? 1 : 0);
