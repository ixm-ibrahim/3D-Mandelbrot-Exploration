"""VERSION 1, ONE POINT AT A TIME: a page that walks one point of space through the rule, a part of a step at a go.

    python slides/step_page.py            builds learning-tool/site_formula/step.html
    python slides/step_page.py --check    and checks it: the page's rule on one point against formula.version(1),
                                          and every control of the page once, in a headless browser

The page holds formula_c.js (the lines of any c) and formula_step.js (version 1's step on one point, every part of
it kept). A reader picks a fractal (the Basilica, the Rabbit, Twisted, San Marco, a dendrite, dust, or a c of their
own) and a point (a list of places named by where they stand, or three numbers), and steps forward and back through:
the point measured on the spine, the page it stands beside, whether a quarter may be made there, the quarter, the
square, and whether it has left. Two pictures follow: the fractal's own space with the lines the rule uses (spine,
arm, upright, the parting lines), and the same point in the middle bulb's own measure, where the three pages are
three flat squares.

Nothing is worked out here in Python: the page finds everything from c. The check is what ties it to formula.py."""
import os, sys, json, subprocess, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import formula as FM

SITE = os.path.join(os.path.dirname(HERE), 'site_formula')
OUT = os.path.join(SITE, 'step.html')

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Version 1 step by step</title>
<meta name="claude:search" content="A step-by-step walk through version 1 of a formula that extends Julia sets of z squared plus c into three dimensions, for one chosen point. Pick the Basilica, the Rabbit, Twisted, San Marco, a dendrite, dust or any c, pick a sample 3D point, then step forward and back through each part of the rule: the point measured on the spine, the nearest of three pages, the quarter turn, the square, and whether the point is kept. Shows the spine, arm, upright and parting lines the rule uses.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{
  /* layout: a sticky strip of controls; under it the space picture (left, wide) beside the step card and the measure box (right); the rounds table and the rule below */
  --paper:#f2f4f1; --panel:#ffffff; --ink:#1a222c; --muted:#5a6471; --rule:#d2d7dc; --spine:#c2410c; --arm:#1d64c4; --up:#0b7f62; --hot:#d99a00;
  --sans:"IBM Plex Sans","Segoe UI",system-ui,sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;
  color-scheme:light;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--paper:#11151b;--panel:#191f28;--ink:#e7eaef;--muted:#9aa5b3;--rule:#2c3541;--spine:#ff8f52;--arm:#6fb0ff;--up:#4fd3a6;--hot:#ffcf47;color-scheme:dark;}}
:root[data-theme="dark"]{--paper:#11151b;--panel:#191f28;--ink:#e7eaef;--muted:#9aa5b3;--rule:#2c3541;--spine:#ff8f52;--arm:#6fb0ff;--up:#4fd3a6;--hot:#ffcf47;color-scheme:dark;}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--paper);color:var(--ink);font:15px/1.5 var(--sans)}
.wrap{max-width:1260px;margin:0 auto;padding:0 18px 48px}
header.top{padding:22px 0 10px}
h1{font-size:25px;line-height:1.2;margin:0 0 4px;font-weight:600;text-wrap:balance}
h2{font-size:14px;font-weight:600;margin:0;letter-spacing:.02em;text-transform:uppercase;color:var(--muted)}
.lede{margin:0;color:var(--muted);max-width:74ch}
.bar{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--paper) 94%,transparent);backdrop-filter:blur(6px);border-bottom:1px solid var(--rule);margin:0 -18px 16px;padding:8px 18px 10px;display:flex;flex-direction:column;gap:7px}
.row{display:flex;flex-wrap:wrap;gap:6px 8px;align-items:center}
.lab{font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);min-width:58px}
.b{font:inherit;font-size:14px;color:var(--ink);background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:4px 10px;cursor:pointer;line-height:1.35}
.b:hover{border-color:var(--muted)}
.b.on,.b.primary{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.b:disabled{opacity:.4;cursor:default}
.b:focus-visible,input:focus-visible,select:focus-visible,canvas:focus-visible{outline:2px solid var(--arm);outline-offset:1px}
input[type=number],select{font:14px/1.3 var(--mono);color:var(--ink);background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:4px 6px}
input[type=number]{width:104px}
select{max-width:min(100%,340px);font-family:var(--sans)}
input[type=range]{flex:1 1 180px;min-width:140px;accent-color:var(--ink)}
.chip{font:500 12.5px/1.3 var(--mono);border:1px solid var(--rule);border-radius:999px;padding:3px 9px;background:var(--panel);white-space:nowrap}
.chip.kept{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.where{font:13px/1.3 var(--mono);color:var(--muted)}
.grid{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:16px;align-items:start}
@media (max-width:880px){.grid{grid-template-columns:minmax(0,1fr)}.bar{position:static}}
.panel{background:var(--panel);border:1px solid var(--rule);border-radius:10px;padding:12px 14px}
.side{display:flex;flex-direction:column;gap:16px;min-width:0}
.phead{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;justify-content:space-between;margin-bottom:8px}
.views{display:flex;flex-wrap:wrap;gap:5px}
.views .b{font-size:13px;padding:2px 8px}
canvas{display:block;width:100%;touch-action:none;border-radius:6px;background:var(--paper);cursor:grab}
#sp{aspect-ratio:4/3}
#bx{aspect-ratio:5/4}
.legend{display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 0;font-size:13px;color:var(--muted)}
.legend i{display:inline-block;width:18px;height:0;border-top:3px solid;vertical-align:middle;margin-right:5px}
.legend i.dash{border-top:2px dashed var(--muted)}
.legend i.pt{width:10px;height:10px;border:1.5px solid var(--ink);border-radius:50%;background:var(--hot)}
.hint{font-size:12.5px;color:var(--muted);margin:6px 0 0}
#card h3{font-size:19px;line-height:1.25;margin:2px 0 8px;font-weight:600;text-wrap:balance}
#card .eyebrow{font:500 12px/1.3 var(--mono);color:var(--muted);letter-spacing:.03em}
#card p{margin:0 0 8px;max-width:62ch}
#card .n,.n{font-family:var(--mono);font-size:.94em;font-variant-numeric:tabular-nums}
#card ul{margin:0 0 8px;padding:0;list-style:none;display:flex;flex-direction:column;gap:4px}
#card li{display:grid;grid-template-columns:20px 1fr;gap:4px}
#card li b{font-family:var(--mono)}
#card li.no b{color:var(--spine)}
#card .eq{font:14px/1.55 var(--mono);background:var(--paper);border:1px solid var(--rule);border-radius:6px;padding:7px 9px;margin:0 0 8px;overflow-x:auto;white-space:pre}
#card .out{border-left:3px solid var(--hot);padding-left:9px;font-weight:500}
.sx{color:var(--spine);font-weight:600}.sy{color:var(--arm);font-weight:600}.sh{color:var(--up);font-weight:600}
#bars{display:flex;flex-direction:column;gap:5px;margin-top:10px}
.bar3{display:grid;grid-template-columns:minmax(0,16.5em) 1fr 4.6em;gap:8px;align-items:center;font-size:13px}
.bar3 .t{height:9px;background:var(--paper);border-radius:5px;overflow:hidden}
.bar3 .t span{display:block;height:100%;border-radius:5px}
.bar3 .v{font-family:var(--mono);text-align:right;font-variant-numeric:tabular-nums}
.bar3 .l{white-space:nowrap}
.bar3.near{font-weight:600}
.bar3.near .l::after{content:" nearest";font:500 11px/1 var(--mono);background:var(--hot);color:#1a222c;border-radius:4px;padding:1px 5px;margin-left:6px}
section.panel{margin-top:16px}
.tw{overflow:auto;max-height:300px;margin-top:8px;border:1px solid var(--rule);border-radius:6px}
table{border-collapse:collapse;width:100%;font:13px/1.35 var(--mono);font-variant-numeric:tabular-nums}
th,td{padding:4px 9px;text-align:right;white-space:nowrap;border-bottom:1px solid var(--rule)}
th{position:sticky;top:0;background:var(--panel);font:600 12px/1.3 var(--sans);color:var(--muted);text-align:right}
td.w,th.w{text-align:left;font-family:var(--sans)}
tbody tr{cursor:pointer}
tbody tr:hover{background:var(--paper)}
tbody tr.cur{background:color-mix(in srgb,var(--hot) 22%,transparent)}
#rule{display:flex;flex-direction:column;gap:2px;margin-top:8px}
#rule div{padding:6px 10px;border-left:3px solid transparent;border-radius:0 6px 6px 0;max-width:86ch}
#rule div.cur{border-left-color:var(--hot);background:color-mix(in srgb,var(--hot) 14%,transparent)}
#rule b{font-weight:600}
#facts{margin:8px 0 0;max-width:86ch}
#say{font-size:13px;color:var(--spine);min-height:0}
@media (prefers-reduced-motion: reduce){*{scroll-behavior:auto}}
</style></head>
<body><div class="wrap">
<header class="top">
  <h1>Version 1, one point at a time</h1>
  <p class="lede">The rule repeats one step on a point of space: measure it on the middle bulb's lines, lay it down beside the nearest page, square it. Pick a fractal and a point, then walk through the step part by part.</p>
</header>
<div class="bar" id="bar">
  <div class="row"><span class="lab">Fractal</span><span id="fr" class="row"></span>
    <label class="where" for="cr">c =</label><input type="number" id="cr" step="0.01" value="-1" aria-label="real part of c"><span class="where">+</span><input type="number" id="ci" step="0.01" value="0" aria-label="imaginary part of c"><span class="where">i</span>
    <button class="b" id="cgo">Use this c</button><span id="say" role="status"></span></div>
  <div class="row"><span class="lab">Point</span><select id="pt" aria-label="sample point"></select>
    <label class="where" for="pr">z =</label><input type="number" id="pr" step="0.01" aria-label="real part of the point's flat place"><span class="where">+</span><input type="number" id="pi" step="0.01" aria-label="imaginary part of the point's flat place"><span class="where">i,</span>
    <label class="where" for="ph">h =</label><input type="number" id="ph" step="0.01" aria-label="height of the point">
    <label class="where" for="rn">rounds</label><input type="number" id="rn" min="5" max="300" step="5" value="80" style="width:70px">
    <span class="chip" id="verdict"></span></div>
  <div class="row"><span class="lab">Step</span>
    <button class="b" id="first" title="Back to the first part of round 1">Start</button>
    <button class="b" id="prevr" title="To the start of this round, or of the round before">&#9664;&#9664; Round</button>
    <button class="b" id="back" title="One part back (left arrow key)">&#9664; Back</button>
    <button class="b primary" id="fwd" title="One part forward (right arrow key)">Forward &#9654;</button>
    <button class="b" id="nextr" title="To the start of the next round">Round &#9654;&#9654;</button>
    <button class="b" id="play">Play</button>
    <input type="range" id="scrub" min="0" max="1" value="0" aria-label="part of the walk">
    <span class="where" id="where"></span></div>
</div>
<main class="grid">
  <div class="panel">
    <div class="phead"><h2>In the fractal's space</h2>
      <div class="views"><button class="b" data-v="3d">3D</button><button class="b" data-v="top">From above</button><button class="b" data-v="along">Along the spine</button><button class="b" data-v="side">From the side</button><button class="b" data-v="whole">Whole fractal</button><button class="b" data-v="near">To the point</button><button class="b" data-v="in" aria-label="zoom in">+</button><button class="b" data-v="out" aria-label="zoom out">&minus;</button></div></div>
    <canvas id="sp" tabindex="0" aria-label="The fractal's flat page with the spine, the arm, the upright, the parting lines and the point"></canvas>
    <p class="legend"><span><i style="border-color:var(--spine)"></i>spine</span><span><i style="border-color:var(--arm)"></i>arm</span><span><i style="border-color:var(--up)"></i>upright</span><span id="lgpart"><i class="dash"></i>parting lines</span><span><i class="pt"></i>the point, over its shadow on the flat page</span></p>
    <p class="hint">Drag to turn, wheel or + and &minus; to zoom. Shift-click the flat page to put the point over that place.</p>
  </div>
  <div class="side">
    <div class="panel" id="card" aria-live="polite"></div>
    <div class="panel">
      <div class="phead"><h2>In the bulb's own measure</h2></div>
      <canvas id="bx" tabindex="0" aria-label="The point as three numbers: x along the spine, y to its left, h up; the three pages are three flat squares"></canvas>
      <div id="bars"></div>
      <p class="hint">Here the spine is a straight axis whatever its shape in the fractal. The three pages are the squares x = 0, y = 0 and h = 0.</p>
    </div>
  </div>
</main>
<section class="panel"><h2>Every round of this point</h2>
  <div class="tw"><table><thead><tr><th>round</th><th>x</th><th>y</th><th>h</th><th class="w">nearest page</th><th class="w">step 1</th><th>z after step 2</th><th>h after</th><th>from 0</th></tr></thead><tbody id="tb"></tbody></table></div>
  <p class="hint">x, y, h: the point as it is measured at the start of the round. Click a row to go to that round.</p></section>
<section class="panel"><h2>The rule, and the part shown now</h2><div id="rule"></div></section>
<section class="panel"><h2>The lines of this c</h2><p id="facts"></p></section>
</div>
<script>
/*FC*/
</script>
<script>
/*FS*/
</script>
<script>
"use strict";
const $ = id => document.getElementById(id);
const fx = (v, n) => { if (!isFinite(v)) return "\u221e"; const s = Math.abs(v).toFixed(n === undefined ? 3 : n); return (v < 0 && Number(s) !== 0 ? "\u2212" : "") + s; };
const fz = z => fx(z[0]) + (z[1] < 0 ? " \u2212 " : " + ") + fx(Math.abs(z[1])) + "i";
const N = v => '<span class="n">' + v + "</span>";
const PRESETS = [
  { k: "basilica", name: "Basilica", c: [-1, 0] },
  { k: "rabbit", name: "Rabbit", c: [-0.122561, 0.744862] },
  { k: "twisted", name: "Twisted", c: [0.255, 0.555] },
  { k: "sanmarco", name: "San Marco", c: [-0.75, 0] },
  { k: "dendrite", name: "Dendrite", c: [0, 1] },
  { k: "dust", name: "Dust", c: [0.285, 0.01] }
];
const PARTS = { measure: "measure", page: "which page", ends: "may a quarter be made", quarter: "step 1: the quarter", square: "step 2: the square", stand: "step 3: stand up", verdict: "verdict" };
const S = { c: null, key: "", d: null, M: null, G: null, img: null, z: [0, 0], h: 0, rounds: 80, run: null, frames: [], i: 0, t: 1, raf: 0, timer: 0, samples: [] };
const still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

// ------------------------------------------------------------------------------------------------ colours
let TOK = null;
function tokens() { if (TOK) return TOK; const cs = getComputedStyle(document.documentElement); TOK = {}; for (const k of ["paper", "panel", "ink", "muted", "rule", "spine", "arm", "up", "hot"]) TOK[k] = cs.getPropertyValue("--" + k).trim(); return TOK; }
function rgb(hex) { const h = hex.replace("#", ""), f = h.length === 3 ? h.split("").map(q => q + q).join("") : h; return [parseInt(f.slice(0, 2), 16), parseInt(f.slice(2, 4), 16), parseInt(f.slice(4, 6), 16)]; }
function al(hex, a) { const q = rgb(hex); return "rgba(" + q[0] + "," + q[1] + "," + q[2] + "," + a + ")"; }
function retheme() { TOK = null; S.img = null; draw(); }
if (window.matchMedia) window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", retheme);
new MutationObserver(retheme).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

// ------------------------------------------------------------------------------------------------ a picture seen from far off (no perspective)
function View(cv, o) {
  const V = this; V.cv = cv; V.g = cv.getContext("2d"); V.az = o.az; V.el = o.el; V.zoom = o.zoom; V.t = [0, 0, 0]; let drag = null;
  cv.addEventListener("pointerdown", e => { if (e.shiftKey && o.pick) { o.pick(e); return; } drag = { x: e.clientX, y: e.clientY, az: V.az, el: V.el }; cv.setPointerCapture(e.pointerId); cv.style.cursor = "grabbing"; });
  cv.addEventListener("pointermove", e => { if (!drag) return; V.az = drag.az + (e.clientX - drag.x) * 0.008; V.el = Math.max(-1.5708, Math.min(1.5708, drag.el + (e.clientY - drag.y) * 0.008)); draw(); });
  const up = () => { drag = null; cv.style.cursor = "grab"; }; cv.addEventListener("pointerup", up); cv.addEventListener("pointercancel", up);
  if (o.wheel) cv.addEventListener("wheel", e => { e.preventDefault(); V.zoom = Math.max(0.02, Math.min(6, V.zoom * Math.exp(e.deltaY * 0.0012))); draw(); }, { passive: false });
}
View.prototype.size = function () {
  const r = this.cv.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1), w = Math.max(60, Math.round(r.width)), h = Math.max(60, Math.round(r.height));
  if (this.cv.width !== Math.round(w * dpr) || this.cv.height !== Math.round(h * dpr)) { this.cv.width = Math.round(w * dpr); this.cv.height = Math.round(h * dpr); }
  this.W = w; this.H = h; this.k = Math.min(w, h) / (2 * this.zoom); this.g.setTransform(dpr, 0, 0, dpr, 0, 0); this.g.clearRect(0, 0, w, h);
};
View.prototype.p = function (q) {
  const x = q[0] - this.t[0], y = q[1] - this.t[1], z = q[2] - this.t[2], ca = Math.cos(this.az), sa = Math.sin(this.az), ce = Math.cos(this.el), se = Math.sin(this.el), xr = x * ca + y * sa, yr = -x * sa + y * ca;
  return [this.W / 2 + this.k * xr, this.H / 2 - this.k * (yr * se + z * ce)];
};
View.prototype.line = function (pts, col, w, dash) { const g = this.g; g.beginPath(); pts.forEach((q, i) => { const s = this.p(q); if (i) g.lineTo(s[0], s[1]); else g.moveTo(s[0], s[1]); }); g.strokeStyle = col; g.lineWidth = w || 1; g.setLineDash(dash || []); g.lineJoin = "round"; g.lineCap = "round"; g.stroke(); g.setLineDash([]); };
View.prototype.fill = function (pts, col, edge) { const g = this.g; g.beginPath(); pts.forEach((q, i) => { const s = this.p(q); if (i) g.lineTo(s[0], s[1]); else g.moveTo(s[0], s[1]); }); g.closePath(); g.fillStyle = col; g.fill(); if (edge) { g.strokeStyle = edge; g.lineWidth = 1; g.stroke(); } };
View.prototype.dot = function (q, r, fill, edge) { const g = this.g, s = this.p(q); g.beginPath(); g.arc(s[0], s[1], r, 0, 6.2832); if (fill) { g.fillStyle = fill; g.fill(); } if (edge) { g.strokeStyle = edge; g.lineWidth = 1.5; g.stroke(); } };
View.prototype.text = function (q, s, col, dx, dy, bold) { const g = this.g, a = this.p(q); g.font = (bold ? "600 " : "") + "12px 'IBM Plex Sans',system-ui,sans-serif"; g.fillStyle = col; g.textBaseline = "middle"; g.lineWidth = 3; g.strokeStyle = al(tokens().paper, 0.85); const x = Math.max(4, Math.min(this.W - 4 - g.measureText(s).width, a[0] + (dx || 0))), y = Math.max(8, Math.min(this.H - 8, a[1] + (dy || 0))); g.strokeText(s, x, y); g.fillText(s, x, y); };
View.prototype.arrow = function (a, b, col, w, dash) { this.line([a, b], col, w, dash); const g = this.g, p = this.p(a), q = this.p(b), l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l < 6) return; const ux = (q[0] - p[0]) / l, uy = (q[1] - p[1]) / l; g.beginPath(); g.moveTo(q[0], q[1]); g.lineTo(q[0] - 9 * ux + 4 * uy, q[1] - 9 * uy - 4 * ux); g.lineTo(q[0] - 9 * ux - 4 * uy, q[1] - 9 * uy + 4 * ux); g.closePath(); g.fillStyle = col; g.fill(); };
const VS = new View($("sp"), { az: -0.5, el: 0.62, zoom: 1.05, wheel: true, pick: pick });
const VB = new View($("bx"), { az: -0.62, el: 0.42, zoom: 1, wheel: false });

// ------------------------------------------------------------------------------------------------ a fractal
function julia(c) {                            // the flat fractal over -2 .. 2: dark where a place does not leave; outside it, darker the longer a place stays
  const n = 420, R0 = 2, cv = document.createElement("canvas"); cv.width = cv.height = n; const g = cv.getContext("2d"), im = g.createImageData(n, n), q = rgb(tokens().ink), most = 220, K = new Uint8Array(n * n), hist = new Uint32Array(most + 1);
  let ins = 0;
  for (let j = 0, o = 0; j < n; j++) for (let i = 0; i < n; i++, o++) {
    let x = -R0 + (i + 0.5) * 2 * R0 / n, y = R0 - (j + 0.5) * 2 * R0 / n, k = 0, t;
    for (; k < most; k++) { t = x * x - y * y + c[0]; y = 2 * x * y + c[1]; x = t; if (x * x + y * y > 16) break; }
    K[o] = k; hist[k]++; if (k === most) ins++;
  }
  // a fractal with no inside (dust, a dendrite) is drawn by the places that stay longest: the count 1 place in 60 reaches is as dark as an inside
  const thin = ins < 0.004 * n * n; let ref = 70;
  if (thin) { let left = n * n / 60; ref = most; while (ref > 6 && left > hist[ref]) { left -= hist[ref]; ref--; } }
  for (let o = 0; o < n * n; o++) {
    const k = K[o], a = k === most || (thin && k >= ref) ? 0.4 : (thin ? 0.4 * (k / ref) ** 2.2 : 0.3 * Math.min(1, k / ref) ** 1.6);
    im.data[4 * o] = q[0]; im.data[4 * o + 1] = q[1]; im.data[4 * o + 2] = q[2]; im.data[4 * o + 3] = Math.round(255 * a);
  }
  g.putImageData(im, 0, 0); return cv;
}
function geometry() {
  const d = S.d, M = S.M, G = { part: [], ends: [] };
  if (d.kind === "lone") { G.spine = [[-2, 0], [2, 0]]; G.arm = [[0, -2], [0, 2]]; G.upr = 1.2; G.Hc = 1.2; G.more = []; return G; }
  const hasA = isFinite(d.A), A = hasA ? d.A : d.L, a0 = M.arm0[0], l0 = M.arm0[1], r = d.root;
  if (M.chart) { G.spine = []; for (let i = 0; i < d.n; i += 3) G.spine.push([d.X[i], d.Y[i]]); G.spine.push([d.X[d.n - 1], d.Y[d.n - 1]]); } else G.spine = [[-r[0], -r[1]], [r[0], r[1]]];
  G.arm = [[a0[0] - A * l0[0], a0[1] - A * l0[1]], [a0[0] + A * l0[0], a0[1] + A * l0[1]]]; G.upr = A; G.Hc = Math.max(A, d.L) * 1.5; G.more = [];
  if (M.line) { const e = d.e, u = [r[0] / Math.hypot(r[0], r[1]), r[1] / Math.hypot(r[0], r[1])]; for (const s of [1, -1]) { G.more.push([[s * r[0], s * r[1]], [s * u[0] * 2, s * u[1] * 2]]); G.more.push([[s * G.arm[1][0], s * G.arm[1][1]], [s * l0[0] * 2, s * l0[1] * 2]]); } }
  G.ends = [[r, "root"], [[-r[0], -r[1]], "far end"]];
  if (d.part) for (const P of d.part) for (const s of [1, -1]) { const L = []; for (let i = 0; i < P.length; i += 2) { if (Math.hypot(P[i], P[i + 1]) > 2.1) break; L.push([s * P[i], s * P[i + 1], 0]); } G.part.push(L); }
  return G;
}
function setC(c, key) {
  let d, M; try { d = FS.lines(c); M = FS.model(d); } catch (e) { $("say").textContent = "The lines of this c were not found (" + String(e.message || e).slice(0, 80) + "). The fractal shown has not changed."; return false; }
  $("say").textContent = ""; S.c = c; S.key = key || ""; S.d = d; S.M = M; S.img = null; S.G = geometry();
  $("cr").value = c[0]; $("ci").value = c[1];
  for (const b of $("fr").children) b.classList.toggle("on", b.dataset.k === S.key);
  $("lgpart").style.display = d.part ? "" : "none";
  S.samples = samples(); const sel = $("pt"); sel.innerHTML = "";
  S.samples.forEach((s, i) => { const o = document.createElement("option"); o.value = i; o.textContent = s.name + (s.run.kept ? "  \u00b7 kept" : "  \u00b7 leaves in round " + s.run.at); sel.appendChild(o); });
  const o = document.createElement("option"); o.value = "own"; o.textContent = "A point of your own (the three numbers)"; sel.appendChild(o);
  facts(); rule(); VS.t = [0, 0, 0]; VS.zoom = 1.05; const k = Math.max(0, S.samples.findIndex(s => s.start)); sel.value = k; setPoint(S.samples[k].z, S.samples[k].h);
  return true;
}
// the places a reader can pick, named by where they stand. Each is the first of a few tries that the rule treats as the name says.
function samples() {
  const M = S.M, d = S.d, lone = d.kind === "lone", L = lone ? 0.5 : d.L, A = lone || !isFinite(d.A) ? (lone ? 0.5 : d.L) : d.A, out = [];
  const at = (x, y, h) => ({ z: M.place(x, y), h: h });
  const pickOf = (name, tries, want, cell, start) => {
    let best = null;
    for (const q of tries) { const m = M.measure(q.z), k = M.cell(m[0], m[1], q.h); if (cell && k !== cell && !(cell === "any" && k !== "flat")) continue; const r = M.run(q.z, q.h, S.rounds); if (!best) best = Object.assign({ run: r }, q); if (r.kept === want) { best = Object.assign({ run: r }, q); break; } }
    if (!best && tries.length) { const q = tries[0]; best = Object.assign({ run: M.run(q.z, q.h, S.rounds) }, q); }
    if (best) out.push(Object.assign(best, { name: name, start: !!start }));
  };
  const grid = (xs, ys, hs) => { const o = []; for (const h of hs) for (const y of ys) for (const x of xs) o.push(at(x, y, h)); return o; };
  const nb = d.p < 1;                          // no bulb at all (dust, a dendrite): the places are named by the pages alone
  pickOf(nb ? "Close to the flat page" : "Middle bulb, close to the flat page", grid([0.35 * L, 0.25 * L, 0.15 * L], [0.35 * A, 0.25 * A], [0.05, 0.03, 0.015]), true, "flat");
  pickOf(nb ? "Over the real axis: beside the upright page" : "Over the spine: beside the upright page", grid([0.45 * L, 0.3 * L, 0.6 * L], [0.03, -0.03], [0.5 * A, 0.35 * A, 0.2 * A, 0.1 * A]), true, "upright", true);
  pickOf(nb ? "High over 0: beside the upright page" : "Vertical bulb: on top of the upright page", grid([0.02, 0.05], [0.008], [1.3 * A, 1.25 * A, 1.2 * A, 1.15 * A, 1.1 * A, 1.05 * A, 0.95 * A]), true, "upright");
  pickOf("Beside the page across, nearer the arm", grid([0.03, 0.02, 0.01], [0.6 * A, 0.45 * A, 0.3 * A], [0.35 * A, 0.25 * A, 0.15 * A]), true, "arm");
  pickOf("Beside the page across, nearer the upright", grid([0.03, 0.02, 0.01], [0.3 * A, 0.2 * A, 0.1 * A], [0.6 * A, 0.45 * A, 0.3 * A]), true, "up");
  pickOf(nb ? "Between the three pages" : "Surface bulb, between the pages", grid([0.5 * L, 0.4 * L, 0.6 * L, 0.3 * L], [0.55 * A, 0.45 * A, 0.65 * A, 0.35 * A], [0.7 * A, 0.6 * A, 0.5 * A, 0.4 * A]), true, "any");
  if (!lone) {
    const r = d.root, f = M.frame(d.L), g = M.frame(d.L - 0.01), tl = Math.hypot(f[0][0] - g[0][0], f[0][1] - g[0][1]) || 1, T = [(f[0][0] - g[0][0]) / tl, (f[0][1] - g[0][1]) / tl], tries = [];
    for (const h of [0.12, 0.08, 0.2, 0.05]) for (const s of [0.5, 0.4, 0.6, 0.3, 0.8, 0.2]) tries.push({ z: [r[0] + T[0] * s * L + 0.03 * -T[1], r[1] + T[1] * s * L + 0.03 * T[0]], h: h });
    pickOf("Next bulb along the spine, past the root", tries, true, null);
    if (isFinite(d.A)) pickOf("Past the arm's end", grid([0.02], [1.25 * A, 1.15 * A, 1.35 * A, 1.5 * A], [0.06, 0.1, 0.03]), true, null);
  }
  const s = FS_sqrt([1 - 4 * S.c[0], -4 * S.c[1]]), fp = [(1 - s[0]) / 2, -s[1] / 2];
  pickOf("A point of the flat fractal that stays put (z\u00b7z + c = z), h = 0", [{ z: fp, h: 0 }], true, null);
  pickOf("The same place, lifted to h = 0.05", [{ z: fp, h: 0.05 }], true, null);
  pickOf("Far outside", [{ z: [0.9, 0.9], h: 0.9 }], false, null);
  return out;
}
function FS_sqrt(a) { const r = Math.hypot(a[0], a[1]), x = Math.sqrt(Math.max(0, (r + a[0]) / 2)), y = Math.sqrt(Math.max(0, (r - a[0]) / 2)); return [x, a[1] < 0 ? -y : y]; }

// ------------------------------------------------------------------------------------------------ a point, and its walk
function setPoint(z, h, keep) {
  S.z = [z[0], z[1]]; S.h = h; $("pr").value = +z[0].toFixed(4); $("pi").value = +z[1].toFixed(4); $("ph").value = +h.toFixed(4);
  const r = S.M.run(S.z, S.h, S.rounds, S.rounds); S.run = r; S.frames = [];
  r.steps.forEach((R, k) => {
    const f = part => S.frames.push({ r: k + 1, part: part, R: R });
    f("measure"); f("page"); if (R.cell !== "flat" && S.d.kind !== "lone") f("ends"); if (R.made) f("quarter"); f("square"); if (R.on) f("stand");
  });
  S.frames.push({ r: r.steps.length, part: "verdict", R: r.steps[r.steps.length - 1] });
  const v = $("verdict"); v.textContent = r.kept ? "kept: inside after " + S.rounds + " rounds" : "leaves in round " + r.at; v.classList.toggle("kept", r.kept);
  $("scrub").max = S.frames.length - 1; table(); go(keep ? Math.min(S.i, S.frames.length - 1) : 0, false);
}
function arcM(R, t) {                          // the point on its way through the quarter, in the bulb's measure
  const x = R.x, y = R.y, h = R.h0, q = Math.min(1, t / 0.85), s = Math.sin, c = Math.cos; let p;
  if (R.cell === "upright") { const a = q * Math.PI / 2; p = [x, y * c(a) - h * s(a), y * s(a) + h * c(a)]; }
  else if (R.cell === "arm") { const a = q * Math.PI / 2; p = [x * c(a) + h * s(a), y, -x * s(a) + h * c(a)]; }
  else if (q < 0.5) { const a = q * Math.PI; p = [x * c(a) + y * s(a), -x * s(a) + y * c(a), h]; }
  else { const a = (q - 0.5) * Math.PI; p = [y, -x * c(a) - h * s(a), -x * s(a) + h * c(a)]; }
  if (t > 0.85) { const u = (t - 0.85) / 0.15; p[0] += (R.lay.xo - R.lay.x) * u; p[1] += (R.lay.yo - R.lay.y) * u; }
  return p;
}
const sp = p => { const z = S.M.place(p[0], p[1]); return [z[0], z[1], p[2]]; };      // a point of the bulb's measure, in space
function standAt(R, t) { const e = S.d.e, e2 = [e[0] * e[0] - e[1] * e[1], 2 * e[0] * e[1]], a = t * Math.PI / 2, l = R.stood.left * Math.cos(a) + R.stood.h * Math.sin(a), h = -R.stood.left * Math.sin(a) + R.stood.h * Math.cos(a); return [S.c[0] + R.stood.along * e2[0] - l * e2[1], S.c[1] + R.stood.along * e2[1] + l * e2[0], h]; }
function posOf(f, t) {                         // where the point is drawn in space
  const R = f.R, e = t * t * (3 - 2 * t);
  if (f.part === "quarter") return sp(arcM(R, t));
  if (f.part === "square") { const b = [R.zs[0] + S.c[0], R.zs[1] + S.c[1], R.hs]; return [R.z1[0] + (b[0] - R.z1[0]) * e, R.z1[1] + (b[1] - R.z1[1]) * e, R.h1 + (b[2] - R.h1) * e]; }
  if (f.part === "stand") return standAt(R, t);
  if (f.part === "verdict") return [R.z2[0], R.z2[1], R.h2];
  return [R.z0[0], R.z0[1], R.h0];
}
function go(i, anim) {
  i = Math.max(0, Math.min(S.frames.length - 1, i)); S.i = i; cancelAnimationFrame(S.raf); const f = S.frames[i], moves = f.part === "quarter" || f.part === "square" || f.part === "stand";
  $("scrub").value = i; $("back").disabled = $("first").disabled = $("prevr").disabled = i === 0; $("fwd").disabled = i === S.frames.length - 1; $("nextr").disabled = !S.frames.some((q, k) => k > i && q.part === "measure");
  $("where").textContent = (f.part === "verdict" ? "the end" : "round " + f.r + " of " + S.run.steps.length + ": " + PARTS[f.part]) + "  \u00b7  part " + (i + 1) + " of " + S.frames.length;
  card(f); bars(f); for (const tr of $("tb").children) { const on = +tr.dataset.r === f.r; tr.classList.toggle("cur", on); if (on && tr.parentNode.parentNode.parentNode.scrollHeight > tr.parentNode.parentNode.parentNode.clientHeight) { const w = tr.parentNode.parentNode.parentNode; w.scrollTop = Math.max(0, tr.offsetTop - w.clientHeight / 2); } }
  for (const q of $("rule").children) q.classList.toggle("cur", q.dataset.p === f.part);
  if (anim && moves && !still) { const t0 = performance.now(), T = f.part === "quarter" && f.R.cell === "up" ? 1500 : 900; const tick = now => { S.t = Math.min(1, (now - t0) / T); draw(); if (S.t < 1) S.raf = requestAnimationFrame(tick); }; S.t = 0; S.raf = requestAnimationFrame(tick); }
  else { S.t = 1; draw(); }
}

// ------------------------------------------------------------------------------------------------ the two pictures
function draw() { if (!S.M || !S.frames.length) return; drawSpace(); drawBox(); }
function drawSpace() {
  const V = VS, T = tokens(), G = S.G, d = S.d, M = S.M, f = S.frames[S.i], R = f.R, lone = d.kind === "lone"; V.size(); const g = V.g;
  if (!S.img) S.img = julia(S.c);
  const n = S.img.width, dl = 4 / n, o = V.p([-2, 2, 0]), u = V.p([-2 + dl, 2, 0]), v = V.p([-2, 2 - dl, 0]);
  g.save(); g.transform(u[0] - o[0], u[1] - o[1], v[0] - o[0], v[1] - o[1], o[0], o[1]); g.imageSmoothingEnabled = true; g.drawImage(S.img, 0, 0); g.restore();
  const flatSq = [[-2, -2, 0], [2, -2, 0], [2, 2, 0], [-2, 2, 0]], Hc = G.Hc, a0 = lone ? [0, 0] : M.arm0[0], l0 = lone ? [0, 1] : M.arm0[1];
  const near = f.part === "page" || f.part === "ends" || f.part === "quarter" ? R.page : -1;
  V.fill(flatSq, near === 0 ? al(T.hot, 0.16) : "rgba(0,0,0,0)", T.rule);
  const top = G.spine.map(q => [q[0], q[1], Hc]), bot = G.spine.map(q => [q[0], q[1], -Hc]).reverse();
  V.fill(top.concat(bot), near === 1 ? al(T.hot, 0.16) : al(T.muted, 0.05), near === 1 ? al(T.hot, 0.8) : al(T.muted, 0.25));
  const w = lone ? 1.2 : Hc; V.fill([[a0[0] - w * l0[0], a0[1] - w * l0[1], -Hc], [a0[0] + w * l0[0], a0[1] + w * l0[1], -Hc], [a0[0] + w * l0[0], a0[1] + w * l0[1], Hc], [a0[0] - w * l0[0], a0[1] - w * l0[1], Hc]], near === 2 ? al(T.hot, 0.2) : al(T.muted, 0.05), near === 2 ? al(T.hot, 0.8) : al(T.muted, 0.25));
  for (const L of G.part) V.line(L, al(T.muted, 0.75), 1.1, [5, 4]);
  for (const L of G.more) V.line(L.map(q => [q[0], q[1], 0]), al(L === G.more[0] || L === G.more[2] ? T.spine : T.arm, 0.55), 1.5, [2, 5]);
  const turn = f.part === "quarter" ? R.cell : "";
  V.line(G.spine.map(q => [q[0], q[1], 0]), T.spine, turn === "upright" || turn === "up" ? 4.5 : 2.5, lone ? [8, 5] : null);
  V.line(G.arm.map(q => [q[0], q[1], 0]), T.arm, turn === "arm" ? 4.5 : 2.5, lone ? [8, 5] : null);
  V.line([[a0[0], a0[1], -G.upr], [a0[0], a0[1], G.upr]], T.up, turn === "up" ? 4.5 : 2.5, lone ? [8, 5] : null);
  V.dot([a0[0], a0[1], 0], 3, T.ink); V.text([a0[0], a0[1], 0], "0", T.ink, 6, 10);
  for (const e of G.ends) { V.dot([e[0][0], e[0][1], 0], 3.5, T.spine); V.text([e[0][0], e[0][1], 0], e[1], T.spine, 7, -9, true); }
  if (!lone) { V.dot([G.arm[1][0], G.arm[1][1], 0], 3.5, T.arm); V.dot([G.arm[0][0], G.arm[0][1], 0], 3.5, T.arm); V.text([G.arm[1][0], G.arm[1][1], 0], "arm's end", T.arm, 7, -9, true); V.dot([a0[0], a0[1], G.upr], 3.5, T.up); V.dot([a0[0], a0[1], -G.upr], 3.5, T.up); V.text([a0[0], a0[1], G.upr], "upright's end", T.up, 7, -9, true); }
  else { V.text([1.7, 0, 0], "spine: the real axis", T.spine, 0, -10, true); V.text([0, 1.7, 0], "arm", T.arm, 6, 0, true); V.text([0, 0, 1.1], "upright", T.up, 6, 0, true); }
  // where the point has been: its place after each round before this one
  const tr = [[S.z[0], S.z[1], S.h]]; for (let k = 0; k < f.r - 1 && k < S.run.steps.length; k++) { const q = S.run.steps[k]; tr.push([q.z2[0], q.z2[1], q.h2]); }
  if (tr.length > 1) { V.line(tr, al(T.muted, 0.55), 1); for (const q of tr.slice(0, -1)) V.dot(q, 2, al(T.muted, 0.7)); }
  const P = posOf(f, S.t);
  if (f.part === "measure" || f.part === "page" || f.part === "ends") {
    const ft = R.foot, s0 = [R.z0[0], R.z0[1], 0];
    if (!lone && M.chart) { const seg = []; for (let k = 0; k <= 24; k++) { const q = M.frame(R.x * k / 24)[0]; seg.push([q[0], q[1], 0]); } V.line(seg, T.spine, 5.5); } else V.line([[a0[0], a0[1], 0], [ft[0], ft[1], 0]], T.spine, 5.5);
    V.line([[ft[0], ft[1], 0], s0], T.arm, 3); V.line([s0, [R.z0[0], R.z0[1], R.h0]], T.up, 3);
    V.dot([ft[0], ft[1], 0], 3.5, T.spine); const mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2];
    V.text(mid([a0[0], a0[1], 0], [ft[0], ft[1], 0]), "x", T.spine, 0, 12, true); V.text(mid([ft[0], ft[1], 0], s0), "y", T.arm, 6, -8, true); V.text(mid(s0, [R.z0[0], R.z0[1], R.h0]), "h", T.up, 8, 0, true);
  }
  if (f.part === "ends" && R.lay && R.lay.to) { const to = R.lay.to, fr = R.lay.from || R.foot; V.line([[fr[0], fr[1], 0], [to[0], to[1], 0]], T.hot, 1.5, [3, 3]); if (R.lay.way) for (const q of R.lay.way) V.dot([q[0], q[1], 0], 2.5, T.hot); V.dot([to[0], to[1], 0], 5, al(T.hot, 0.25), T.hot); V.text([to[0], to[1], 0], "where it would be laid", T.ink, 9, 10); }
  if (f.part === "quarter") { const arc = []; for (let k = 0; k <= 40; k++) arc.push(sp(arcM(R, S.t * k / 40))); V.line(arc, T.hot, 2); V.dot([R.z0[0], R.z0[1], R.h0], 4, al(T.hot, 0.25), al(T.ink, 0.5)); }
  if (f.part === "square") { const b = [R.zs[0] + S.c[0], R.zs[1] + S.c[1], R.hs]; V.arrow([R.z1[0], R.z1[1], 0], [b[0], b[1], 0], al(T.muted, 0.9), 1.2, [4, 3]); V.arrow([R.z1[0], R.z1[1], R.h1], P, T.hot, 2); V.dot([R.z1[0], R.z1[1], R.h1], 4, al(T.hot, 0.25), al(T.ink, 0.5)); }
  if (f.part === "stand") { const arc = []; for (let k = 0; k <= 30; k++) arc.push(standAt(R, S.t * k / 30)); V.line(arc, T.hot, 2); const e = d.e, e2 = [e[0] * e[0] - e[1] * e[1], 2 * e[0] * e[1]]; V.line([[S.c[0] - 2 * e2[0], S.c[1] - 2 * e2[1], 0], [S.c[0] + 2 * e2[0], S.c[1] + 2 * e2[1], 0]], T.spine, 1.5, [6, 4]); }
  // the point, over its shadow
  const s = V.p(P), sh = [P[0], P[1], 0], out = s[0] < 8 || s[0] > V.W - 8 || s[1] < 8 || s[1] > V.H - 8;
  if (out) { const cx = Math.max(14, Math.min(V.W - 14, s[0])), cy = Math.max(14, Math.min(V.H - 14, s[1])), a = Math.atan2(s[1] - V.H / 2, s[0] - V.W / 2); g.save(); g.translate(cx, cy); g.rotate(a); g.beginPath(); g.moveTo(8, 0); g.lineTo(-6, -6); g.lineTo(-6, 6); g.closePath(); g.fillStyle = T.hot; g.fill(); g.strokeStyle = T.ink; g.lineWidth = 1.2; g.stroke(); g.restore(); g.font = "12px 'IBM Plex Sans',system-ui,sans-serif"; g.fillStyle = T.ink; g.textAlign = cx > V.W / 2 ? "right" : "left"; g.fillText("the point is out here", cx + (cx > V.W / 2 ? -14 : 14), cy + (cy > V.H / 2 ? -12 : 14)); g.textAlign = "left"; }
  else { V.line([sh, P], al(T.ink, 0.6), 1, [3, 3]); V.dot(sh, 3.5, T.panel, T.ink); V.dot(P, 6, T.hot, T.ink); }
}
function drawBox() {
  const V = VB, T = tokens(), f = S.frames[S.i], R = f.R; V.size();
  const after = f.part === "square" || f.part === "stand" || f.part === "verdict", lay = R.lay && R.made ? [R.lay.xo, R.lay.yo, R.lay.h] : [R.x, R.y, R.h0];
  const P = f.part === "quarter" ? arcM(R, S.t) : after ? lay : [R.x, R.y, R.h0];
  const m = Math.max(Math.abs(R.x), Math.abs(R.y), Math.abs(R.h0), 0.04) * 1.25; V.zoom = m * 1.75;
  const near = f.part === "page" || f.part === "ends" || f.part === "quarter" ? R.page : -1, sq = (a, b) => [a(-m, -m), a(m, -m), a(m, m), a(-m, m)];
  const pages = [[sq((u, v) => [u, v, 0]), 0, "flat page  (h = 0)"], [sq((u, v) => [u, 0, v]), 1, "upright page  (y = 0)"], [sq((u, v) => [0, u, v]), 2, "page across  (x = 0)"]];
  for (const q of pages) V.fill(q[0], near === q[1] ? al(T.hot, 0.22) : al(T.muted, 0.06), near === q[1] ? al(T.hot, 0.9) : al(T.muted, 0.3));
  const turn = f.part === "quarter" ? R.cell : "";
  V.arrow([-m, 0, 0], [m * 1.12, 0, 0], T.spine, turn === "upright" || turn === "up" ? 4 : 2); V.arrow([0, -m, 0], [0, m * 1.12, 0], T.arm, turn === "arm" ? 4 : 2); V.arrow([0, 0, -m], [0, 0, m * 1.12], T.up, turn === "up" ? 4 : 2);
  V.text([m * 1.12, 0, 0], "x: along the spine", T.spine, 6, 10, true); V.text([0, m * 1.12, 0], "y: to its left", T.arm, 6, -8, true); V.text([0, 0, m * 1.12], "h: up", T.up, 8, -4, true);
  const lw = k => near === k && f.part !== "quarter" ? 4 : 1.6;
  V.line([P, [0, P[1], P[2]]], T.spine, lw(2), near === 2 ? null : [4, 3]); V.line([P, [P[0], 0, P[2]]], T.arm, lw(1), near === 1 ? null : [4, 3]); V.line([P, [P[0], P[1], 0]], T.up, lw(0), near === 0 ? null : [4, 3]);
  V.dot([0, P[1], P[2]], 2.5, T.spine); V.dot([P[0], 0, P[2]], 2.5, T.arm); V.dot([P[0], P[1], 0], 2.5, T.up);
  if (f.part === "quarter") { const arc = []; for (let k = 0; k <= 40; k++) arc.push(arcM(R, S.t * k / 40)); V.line(arc, T.hot, 2); V.dot([R.x, R.y, R.h0], 4, al(T.hot, 0.25), al(T.ink, 0.5)); }
  if (after && R.made) { V.dot([R.x, R.y, R.h0], 4, al(T.hot, 0.25), al(T.ink, 0.5)); V.text([R.x, R.y, R.h0], "before the quarter", T.muted, 8, 0); }
  V.dot(P, 6, T.hot, T.ink);
  const g = V.g; g.font = "12px 'IBM Plex Sans',system-ui,sans-serif"; g.fillStyle = T.muted; g.textBaseline = "alphabetic"; g.fillText("each square reaches " + fx(m, m < 0.1 ? 3 : 2) + " from 0", 8, V.H - 8);
  if (after) g.fillText("Step 2 works on the fractal's own plane: see the other picture.", 8, 16);
}
function bars(f) {
  const R = f.R, after = f.part === "square" || f.part === "stand" || f.part === "verdict", p = after && R.made ? [R.lay.xo, R.lay.yo, R.lay.h] : [R.x, R.y, R.h0], T = tokens();
  const v = [Math.abs(p[0]), Math.abs(p[1]), Math.abs(p[2])], m = Math.max(v[0], v[1], v[2], 1e-9), k = after ? -1 : (R.cell === "flat" ? 2 : R.cell === "upright" ? 1 : 0);
  const row = (i, name, col) => '<div class="bar3' + (i === k ? " near" : "") + '"><span class="l">' + name + '</span><span class="t"><span style="width:' + (100 * v[i] / m).toFixed(1) + "%;background:" + col + '"></span></span><span class="v">' + fx(v[i]) + "</span></div>";
  $("bars").innerHTML = row(0, "|x|  to the page across", T.spine) + row(1, "|y|  to the upright page", T.arm) + row(2, "|h|  to the flat page", T.up);
}
function pick(e) {
  const V = VS, r = V.cv.getBoundingClientRect(), se = Math.sin(V.el); if (Math.abs(se) < 0.15) { $("say").textContent = "Turn the picture so the flat page is seen from above, then shift-click."; return; }
  const xr = (e.clientX - r.left - V.W / 2) / V.k, yr = -(e.clientY - r.top - V.H / 2) / V.k / se + V.t[2] * Math.cos(V.el) / se, ca = Math.cos(V.az), sa = Math.sin(V.az);
  $("say").textContent = ""; $("pt").value = "own"; setPoint([V.t[0] + xr * ca - yr * sa, V.t[1] + xr * sa + yr * ca], S.h);
}
function view(k, quiet) {
  const V = VS, f = S.frames[S.i];
  if (k === "3d") { V.az = -0.5; V.el = 0.62; }
  else if (k === "top") { V.az = 0; V.el = 1.5708; }
  else if (k === "side") { V.az = S.M && S.d.kind !== "lone" ? Math.atan2(S.d.e[1], S.d.e[0]) : 0; V.el = 0; }
  else if (k === "along") { let t = [1, 0]; if (S.d.kind !== "lone") { const x = f ? f.R.x : 0, a = S.M.frame(x + 0.01)[0], b = S.M.frame(x - 0.01)[0], l = Math.hypot(a[0] - b[0], a[1] - b[1]) || 1; t = [(a[0] - b[0]) / l, (a[1] - b[1]) / l]; } V.az = Math.atan2(-t[0], t[1]); V.el = 0.12; }
  else if (k === "whole") { V.t = [0, 0, 0]; V.zoom = 1.45; }
  else if (k === "near" && f) { const P = posOf(f, 1), R = f.R; V.t = [P[0], P[1], 0]; V.zoom = Math.max(0.3, 2.4 * Math.max(Math.abs(R.h0), Math.abs(R.y), Math.abs(P[2]), 0.12)); }
  else if (k === "in") V.zoom = Math.max(0.02, V.zoom / 1.35);
  else if (k === "out") V.zoom = Math.min(6, V.zoom * 1.35);
  if (!quiet) draw();
}

// ------------------------------------------------------------------------------------------------ the words
const CELL = { flat: "the flat page", upright: "the upright page", arm: "the page across", up: "the page across" };
const ABOUT = { upright: "the spine", arm: "the arm", up: "the upright, then the spine" };
function why(R) {                              // in a few words: why no quarter was made
  const t = R.tests.find(q => !q.pass); if (!t) return "";
  return { reach: "out of the lines' reach", drawn: "past the spine's end", between: "it would land past the spine's ends", same: "the new place does not measure back", own: "its own place is beyond an end", way: "the way crosses a parting line", onto: "the new place is beyond an end", share: "outside the middle bulb's share" }[t.name];
}
function card(f) {
  const R = f.R, d = S.d, lone = d.kind === "lone", q3 = (a, b, c) => "(" + fx(a) + ", " + fx(b) + ", " + fx(c) + ")"; let h = "", title = "";
  const xyz = '(<span class="sx">x</span>, <span class="sy">y</span>, <span class="sh">h</span>)';
  if (f.part === "measure") {
    title = lone ? "Measure the point" : "Measure the point on the bulb's lines";
    h += "<p>The point stands over the flat place " + N("z = " + fz(R.z0)) + " at height " + N("h = " + fx(R.h0)) + ".</p>";
    if (lone) h += "<p>This c has no chain of bulbs, so it has no lines of its own. The rule takes the real axis as the spine: " + N("x = " + fx(R.x)) + " is the real part of z and " + N("y = " + fx(R.y)) + " the imaginary part.</p>";
    else h += "<p>The spine's place nearest to z lies " + N('<span class="sx">x = ' + fx(R.x) + "</span>") + " along the spine from 0, towards the " + (R.x >= 0 ? "root" : "far end") + ". z lies " + N('<span class="sy">y = ' + fx(R.y) + "</span>") + " from that place: " + fx(Math.abs(R.y)) + " to the spine's " + (R.y >= 0 ? "left" : "right") + ".</p>" + (R.ok ? "" : "<p>z lies past the end of the spine as drawn, so it is measured from the spine's end.</p>");
    h += '<p class="eq">' + xyz + " = " + q3(R.x, R.y, R.h0) + "</p><p>These three numbers are all that step 1 looks at.</p>";
  } else if (f.part === "page") {
    title = "Which page is nearest?";
    const a = Math.abs(R.x), b = Math.abs(R.y), g = Math.abs(R.h0), nm = R.cell === "flat" ? "|h|" : R.cell === "upright" ? "|y|" : "|x|";
    h += "<p>Each number is the distance to one page: " + N('<span class="sx">|x| = ' + fx(a) + "</span>") + " to the page across, " + N('<span class="sy">|y| = ' + fx(b) + "</span>") + " to the upright page, " + N('<span class="sh">|h| = ' + fx(g) + "</span>") + " to the flat page.</p>";
    h += '<p class="out">The smallest is ' + nm + ": the point stands beside " + CELL[R.cell] + ".</p>";
    if (R.cell === "flat") h += "<p>Beside the flat page the point stays as it is. Step 1 changes nothing this round.</p>";
    else if (R.cell === "upright") h += "<p>It is to be laid down onto the flat page by a quarter turn about the spine.</p>";
    else if (R.cell === "arm") h += "<p>Beside the page across the next question is arm or upright: " + N("|y| = " + fx(b) + " \u2265 |h| = " + fx(g)) + ", so it is nearer the arm. It is to be laid down by a quarter turn about the arm.</p>";
    else h += "<p>Beside the page across the next question is arm or upright: " + N("|h| = " + fx(g) + " > |y| = " + fx(b)) + ", so it is nearer the upright. It is to be turned a quarter about the upright, then a quarter about the spine.</p>";
    if (lone && R.cell !== "flat") h += "<p>This c has no ends, so the quarter is made wherever a page other than the flat page is nearest.</p>";
  } else if (f.part === "ends") {
    title = "May the quarter be made here?";
    const L = { reach: "the point is off the flat page and less than " + (d.kind === "piece" ? "2.2" : fx(S.M.reach, 2)) + " from 0, where the lines are drawn", drawn: "its place is not past the end of the spine", own: "its own flat place lies beyond no end of the spine" + (R.page === 2 ? " or the arm" : ""), way: "the way to the new place crosses no parting line", onto: "the new place lies beyond no end of the spine" + (R.page === 2 ? " or the arm" : ""), same: "the new place measures back as the same x and y, within 0.01" };
    if (d.kind === "piece") h += "<p>The quarter belongs to the middle bulb. It ends at the bulb's parting lines (dashed): the lines that run out from each end of the spine and the arm between the bulbs that meet there.</p>";
    else if (S.M.line) h += "<p>The spine is straight and " + d.q + " bulbs meet at each end, so a bulb stands in line beyond every end. Between the ends the quarter is made within " + fx(180 / d.q, 0) + "\u00b0 of the line as seen from the end; beyond an end, within the same angle inside the bulb in line.</p>";
    else h += "<p>The quarter is made between the line's ends, within " + fx(180 / d.q, 0) + "\u00b0 of the line as seen from each end: the middle bulb's share of the turn there (" + d.q + " bulbs meet at an end).</p>";
    h += "<ul>";
    for (const t of R.tests) {
      let s = L[t.name];
      if (t.name === "between") s = "the new place lies between the spine's ends: |x| = " + fx(Math.abs(t.x)) + (t.pass ? " < " : " \u2265 ") + "L = " + fx(t.L);
      if (t.name === "share") s = (t.past ? "it lies beyond the end of the " + t.end + (t.far ? ", inside the bulb that stands in line" : ", outside the bulb in line") : "it lies between the ends of the " + t.end + (t.pass ? ", inside the middle bulb's share" : ", outside the middle bulb's share"));
      h += '<li class="' + (t.pass ? "" : "no") + '"><b>' + (t.pass ? "\u2713" : "\u2717") + "</b><span>" + s + "</span></li>";
    }
    if (!R.tests.length) h += "<li><b>\u2713</b><span>nothing ends this line for this c</span></li>";
    h += "</ul>";
    if (R.made) h += '<p class="out">Every test holds: the quarter is made' + (R.on ? ". The point lies beyond the line's end, so it is laid down for step 2 alone and stands up again after it (step 3)." : ".") + "</p>";
    else h += '<p class="out">A test fails: no quarter this round.</p><p>Another bulb is under the point. Step 2 carries it on as it is, and the quarter is made in a later round, once the point comes over the middle bulb.</p>';
  } else if (f.part === "quarter") {
    title = "Step 1: a quarter turn about " + ABOUT[R.cell];
    const eq = R.cell === "upright" ? "(x, \u2212h, y)" : R.cell === "arm" ? "(h, y, \u2212x)" : "(y, \u2212h, \u2212x)";
    h += '<p class="eq">' + xyz + " \u2190 " + eq + "\n" + q3(R.x, R.y, R.h0) + " \u2192 " + q3(R.lay.x, R.lay.y, R.lay.h) + "</p>";
    if (R.cell === "upright") h += "<p>The point swings down about the spine onto the flat page's side: its height becomes its distance from the spine, and its old distance from the spine becomes its height.</p>";
    else if (R.cell === "arm") h += "<p>The point swings down about the arm: its height becomes its place along the spine, and its old place along the spine becomes its height.</p>";
    else h += "<p>Two quarters, one after the other: about the upright (x, y, h) \u2192 (y, \u2212x, h), then about the spine \u2192 (y, \u2212h, \u2212x).</p>";
    if (Math.abs(R.lay.by) > 1e-9) h += "<p>Beside the page across the quarter is opened. The new place lies " + N(fx(R.lay.phi, 2) + "\u00b0") + " from the arm; that angle becomes " + N(fx(R.lay.phi - R.lay.by, 2) + "\u00b0") + " (D = " + fx(R.lay.D, 2) + "\u00b0 at this distance from 0, less the nearer the place is to the arm and the further the point is off the page). After the opening: " + N("x = " + fx(R.lay.xo) + ", y = " + fx(R.lay.yo)) + ".</p>";
    h += '<p class="out">Back on the fractal: ' + N("z = " + fz(R.z1)) + ", " + N("h = " + fx(R.h1)) + ".</p><p>That is the spine's place x along it, and y to its left.</p>";
  } else if (f.part === "square") {
    title = "Step 2: square";
    h += '<p class="eq">z \u2190 z\u00b7z + c\n  = (' + fz(R.z1) + ")\u00b2 + (" + fz(S.c) + ")\n  = " + fz([R.zs[0] + S.c[0], R.zs[1] + S.c[1]]) + "\nh \u2190 h \u00b7 (2|z| + |h|)\n  = " + fx(R.h1) + " \u00d7 (2 \u00d7 " + fx(R.r) + " + " + fx(Math.abs(R.h1)) + ")\n  = " + fx(R.hs) + "</p>";
    h += "<p>The flat place moves as the flat formula moves it. The height is multiplied by " + N(fx(R.by)) + ": it " + (R.by > 1 ? "grows, because 2|z| + |h| is more than 1" : "shrinks, because 2|z| + |h| is less than 1") + ". |z| is taken before the step.</p>";
    if (!R.on) h += dist(R); else h += "<p>The point was laid down beyond a line's end: it stands up again next.</p>";
  } else if (f.part === "stand") {
    title = "Step 3: stand up again";
    h += "<p>The point was laid down beyond the end of a straight line, in the bulb that stands in line. Step 2 has carried the spine onto the line through c (dashed). The point turns a quarter about that line.</p>";
    h += '<p class="eq">(along, left, h) \u2190 (along, h, \u2212left)\n' + q3(R.stood.along, R.stood.left, R.stood.h) + " \u2192 " + q3(R.stood.along, R.stood.h, -R.stood.left) + "</p>";
    h += '<p class="out">' + N("z = " + fz(R.z2)) + ", " + N("h = " + fx(R.h2)) + ".</p>" + dist(R);
  } else {
    if (S.run.kept) { title = "The point is kept"; h += '<p class="out">In ' + S.rounds + " rounds it never left the ball of radius 4 round 0. It is part of the solid.</p><p>It ends at " + N("z = " + fz(R.z2)) + ", " + N("h = " + fx(R.h2)) + ", " + N(fx(R.dist)) + " from 0.</p>"; }
    else { title = "The point has left"; h += '<p class="out">After round ' + S.run.at + " it is " + N(fx(R.dist, 2)) + " from 0, outside the ball of radius 4. It is not part of the solid.</p><p>From there it only moves further off: the square of a far point is further still.</p>"; }
  }
  $("card").innerHTML = '<div class="eyebrow">' + (f.part === "verdict" ? "THE END OF THE WALK" : "ROUND " + f.r + " \u00b7 " + PARTS[f.part].toUpperCase()) + "</div><h3>" + title + "</h3>" + h;
}
function dist(R) { return "<p>Now " + N(fx(R.dist, R.dist > 10 ? 1 : 3)) + " from 0: " + (R.left ? "outside the ball of radius 4. The point has left." : "inside the ball of radius 4. The point goes on to the next round.") + "</p>"; }
function table() {
  const tb = $("tb"); let h = "";
  S.run.steps.forEach((R, k) => {
    const s1 = R.cell === "flat" ? "stays" : R.made ? "quarter about " + ABOUT[R.cell] + (R.on ? ", stands up after" : "") : "no quarter: " + why(R);
    h += '<tr data-r="' + (k + 1) + '"><td>' + (k + 1) + "</td><td>" + fx(R.x) + "</td><td>" + fx(R.y) + "</td><td>" + fx(R.h0) + '</td><td class="w">' + (R.cell === "flat" ? "flat" : R.cell === "upright" ? "upright" : "across") + '</td><td class="w">' + s1 + "</td><td>" + fz(R.z2) + "</td><td>" + fx(R.h2) + "</td><td>" + fx(R.dist, R.dist > 100 ? 0 : 3) + "</td></tr>";
  });
  tb.innerHTML = h; for (const tr of tb.children) tr.addEventListener("click", () => go(S.frames.findIndex(f => f.r === +tr.dataset.r), false));
}
function rule() {
  const d = S.d, ends = d.kind === "lone" ? "<b>This c has no lines.</b> Its middle bulb is alone (a cycle of 1) or it has no bulb (dust, a dendrite): nothing ends a line, the real axis is the spine, and the quarter is made everywhere."
    : d.kind === "piece" ? "<b>Where a quarter ends, for this c.</b> At the middle bulb's parting lines. The quarter is made if the point's own flat place, the place it is laid onto and the way there lie beyond no end (the spine's two ends for the upright page; all four ends for the page across), and the new place measures back as the same x and y."
    : S.M.line ? "<b>Where a quarter ends, for this c.</b> The spine is straight with " + d.q + " bulbs at each end, so nothing hangs off the line there: the quarter is made everywhere, and beyond an end it goes on into the bulb that stands in line."
    : "<b>Where a quarter ends, for this c.</b> Between the line's ends, within " + fx(180 / d.q, 0) + "\u00b0 of the line as seen from each end: the middle bulb's share of the turn there.";
  const rows = [["measure", "<b>Measure.</b> x: how far along the spine from 0 the spine's place nearest to z is (towards the root +). y: how far z is from the spine, to its left +. h: the height."],
    ["page", "<b>1. The point lies down.</b> The smallest of |x|, |y|, |h| says beside which page it stands. |h|: the flat page, it stays. |y|: the upright page. |x|: the page across."],
    ["ends", ends],
    ["quarter", "<b>The quarter.</b> Upright page: (x, y, h) \u2190 (x, \u2212h, y), about the spine. Page across with |y| \u2265 |h|: (h, y, \u2212x), about the arm. Page across with |h| > |y|: (y, \u2212h, \u2212x), about the upright, then the spine. Beside the page across the quarter is opened by the angle D, so the bulb half way round from the arm's end to the spine's end lies on the diagonal."],
    ["square", "<b>2. One step of the flat formula, and the height with it.</b> z \u2190 z\u00b7z + c, h \u2190 h \u00b7 (2|z| + |h|), |z| taken before the step."],
    ["stand", "<b>3. Stand up again.</b> Only a point laid down about a straight spine or its arm beyond that line's end: a quarter about the line step 2 has laid the spine onto."],
    ["verdict", "<b>Kept.</b> A point is kept if it never leaves the ball of radius 4."]];
  $("rule").innerHTML = rows.map(r => '<div data-p="' + r[0] + '">' + r[1] + "</div>").join("");
}
function facts() {
  const d = S.d, c = "c = " + fz(S.c) + ". "; let s;
  if (d.kind === "lone") s = c + (d.p === 1 ? "0 is drawn to one point: the middle bulb is alone, with no chain of bulbs on it." : "0 is drawn to no cycle: it leaves, or it lands on a cycle that pushes everything beside it away (a dendrite). The fractal has no bulb.") + " The rule has no lines to find, so it takes the real axis as the spine, the imaginary axis as the arm, and makes the quarter everywhere.";
  else s = c + "0 is drawn to a cycle of " + d.p + ", and " + d.q + " bulbs meet at each end of the middle bulb. The spine leaves 0 at " + fx(Math.atan2(d.e[1], d.e[0]) * 180 / Math.PI, 1) + "\u00b0 and is " + (d.bent ? "bent" : "straight") + "; from 0 to the root it is L = " + fx(d.L, 4) + " long. The arm reaches A = " + fx(d.A, 4) + " either side of the spine, and the upright reaches the same A up and down. " + (d.part ? "The dashed parting lines run out from the root, the far end and the arm's two ends." : "") + " All of it is worked out by this page from c alone: from the path of 0 under z\u00b7z + c.";
  $("facts").textContent = s;
}

// ------------------------------------------------------------------------------------------------ the controls
for (const P of PRESETS) { const b = document.createElement("button"); b.className = "b"; b.textContent = P.name; b.dataset.k = P.k; b.addEventListener("click", () => setC(P.c.slice(), P.k)); $("fr").appendChild(b); }
function ownC() { const c = [parseFloat($("cr").value), parseFloat($("ci").value)]; if (!isFinite(c[0]) || !isFinite(c[1])) { $("say").textContent = "c needs two numbers."; return; } $("say").textContent = "Finding the lines of this c\u2026"; setTimeout(() => { const P = PRESETS.find(q => q.c[0] === c[0] && q.c[1] === c[1]); setC(c, P ? P.k : ""); }, 30); }
$("cgo").addEventListener("click", ownC); for (const id of ["cr", "ci"]) $(id).addEventListener("keydown", e => { if (e.key === "Enter") ownC(); });
$("pt").addEventListener("change", e => { const s = S.samples[+e.target.value]; if (s) setPoint(s.z, s.h); });
function ownP() { const z = [parseFloat($("pr").value), parseFloat($("pi").value)], h = parseFloat($("ph").value); if (![z[0], z[1], h].every(isFinite)) return; $("pt").value = "own"; setPoint(z, h); }
for (const id of ["pr", "pi", "ph"]) $(id).addEventListener("change", ownP);
$("rn").addEventListener("change", e => { S.rounds = Math.max(5, Math.min(300, Math.round(+e.target.value || 80))); e.target.value = S.rounds; const k = $("pt").value; setC(S.c, S.key); if (k === "own") ownP(); else { $("pt").value = k; const s = S.samples[+k]; if (s) setPoint(s.z, s.h); } });
function stop() { clearInterval(S.timer); S.timer = 0; $("play").textContent = "Play"; }
$("first").addEventListener("click", () => { stop(); go(0, false); });
$("back").addEventListener("click", () => { stop(); go(S.i - 1, false); });
$("fwd").addEventListener("click", () => { stop(); go(S.i + 1, true); });
$("nextr").addEventListener("click", () => { stop(); const k = S.frames.findIndex((f, j) => j > S.i && f.part === "measure"); if (k > 0) go(k, false); });
$("prevr").addEventListener("click", () => { stop(); let k = S.i; while (k > 0 && S.frames[k].part !== "measure") k--; if (k === S.i) { k--; while (k > 0 && S.frames[k].part !== "measure") k--; } go(Math.max(0, k), false); });
$("play").addEventListener("click", () => { if (S.timer) { stop(); return; } $("play").textContent = "Pause"; S.timer = setInterval(() => { if (S.i >= S.frames.length - 1) stop(); else go(S.i + 1, true); }, 1900); });
$("scrub").addEventListener("input", e => { stop(); go(+e.target.value, false); });
document.addEventListener("keydown", e => { const t = e.target.tagName; if (t === "INPUT" || t === "SELECT" || t === "TEXTAREA") return; if (e.key === "ArrowRight") { e.preventDefault(); stop(); go(S.i + 1, true); } if (e.key === "ArrowLeft") { e.preventDefault(); stop(); go(S.i - 1, false); } });
for (const b of document.querySelectorAll(".views .b")) b.addEventListener("click", () => view(b.dataset.v));
new ResizeObserver(() => draw()).observe($("sp")); if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
(function () {                                 // ?c=re,im&p=which sample&f=which part: a page opened on one place of a walk
  const q = new URLSearchParams(location.search), c = (q.get("c") || "").split(",").map(Number), P = PRESETS.find(p => p.k === q.get("k"));
  if (c.length === 2 && c.every(isFinite) && q.get("c")) setC(c, ""); else setC((P || PRESETS[0]).c.slice(), (P || PRESETS[0]).k);
  if (q.get("p") !== null && S.samples[+q.get("p")]) { $("pt").value = +q.get("p"); setPoint(S.samples[+q.get("p")].z, S.samples[+q.get("p")].h); }
  if (q.get("v")) view(q.get("v"));
  if (q.get("f") !== null) go(+q.get("f"), false);
})();
window.STEP = { S: S, go: go, setC: setC, setPoint: setPoint, view: view };
</script>
</body></html>
"""


def page():
    os.makedirs(SITE, exist_ok=True)
    fc = open(os.path.join(HERE, 'formula_c.js'), encoding='utf-8').read(); fs = open(os.path.join(HERE, 'formula_step.js'), encoding='utf-8').read()
    html = PAGE.replace('/*FC*/', fc).replace('/*FS*/', fs)
    open(OUT, 'w', encoding='utf-8').write(html)
    print('%s  %.2f MB' % (OUT, os.path.getsize(OUT) / 1e6))
    return OUT


# the c's the page's rule on one point is checked on: the six buttons, and one c for each way step 1 is made
CHECK = [('Basilica', -1 + 0j), ('Rabbit', FM.FRACTALS[1][1]), ('Twisted', FM.FRACTALS[3][1]), ('San Marco', -0.75 + 0j), ('Dendrite', 1j), ('Dust', 0.285 + 0.01j),
         ('Dust beside the Basilica', -0.8 + 0.156j), ('Five bulbs', -0.5044 + 0.5628j), ('Airplane', -1.754878 + 0j), ('Cycle of 4, real c', -1.3107 + 0j),
         ('One bulb alone', 0.1 + 0.2j), ('The ball', 0j), ('Rabbit off centre', -0.1 + 0.75j), ("Twisted's centre", 0.2819 + 0.5301j)]


def check(path, n=20000, rounds=60):
    """formula_step.js against formula.version(1): n points of space, each followed by both -> how many the two treat
    differently. Then the page in a headless browser: every button and box once, and a walk stepped through."""
    import tempfile
    FM.version(1); rng = np.random.default_rng(7)
    pts = np.c_[rng.uniform(-1.7, 1.7, n), rng.uniform(-1.3, 1.3, n), rng.uniform(-1.1, 1.1, n)]; pts[: n // 4, 2] *= 0.15        # (a quarter of them low)
    tmp = tempfile.mkdtemp(); fin, fout = os.path.join(tmp, 'in.json'), os.path.join(tmp, 'out.json')
    json.dump({'pts': pts.tolist(), 'cs': [[c.real, c.imag] for _, c in CHECK], 'R': rounds}, open(fin, 'w'))
    js = ("const FS=require('./formula_step.js'),fs=require('fs');const I=JSON.parse(fs.readFileSync(%s));const out=[];"
          "for(const c of I.cs){const d=FS.lines(c),M=FS.model(d);out.push({kind:d.kind,at:I.pts.map(p=>M.run([p[0],p[1]],p[2],I.R).at)});}"
          "fs.writeFileSync(%s,JSON.stringify(out));") % (json.dumps(fin), json.dumps(fout))
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True, cwd=HERE, timeout=900)
    if r.returncode: print(r.stderr[-2000:]); return False
    out = json.load(open(fout)); worst = 0
    print("the page's rule on one point against formula.version(1): %d points of space, %d rounds" % (n, rounds))
    for (name, c), o in zip(CHECK, out):
        k = FM.kept(c, pts[:, 0], pts[:, 1], pts[:, 2], rounds=rounds); j = np.array(o['at']) == 0; diff = int((k != j).sum()); worst = max(worst, diff)
        print('  %-26s %-9s formula.py keeps %5d, the page %5d, treated differently %d' % (name, o['kind'], k.sum(), j.sum(), diff))
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});const errs=[];"
          "p.on('console',m=>{if(m.type()==='error'&&!/fonts\\.g|ERR_/.test(m.text()))errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));"
          "await p.goto('file://'+%s);await p.waitForFunction(()=>window.STEP&&STEP.S.frames.length>0);const log=[];"
          "for(const k of ['basilica','rabbit','twisted','sanmarco','dendrite','dust']){await p.click('#fr button[data-k=\"'+k+'\"]');"
          "const n=await p.evaluate(()=>STEP.S.samples.length);for(let i=0;i<n;i++){await p.selectOption('#pt',String(i));"
          "const m=await p.evaluate(()=>{const S=STEP.S;let bad=0;for(let j=0;j<Math.min(S.frames.length,60);j++){STEP.go(j,false);if(!document.getElementById('card').textContent||/NaN|undefined/.test(document.getElementById('card').textContent))bad++;}STEP.go(S.frames.length-1,false);return [S.frames.length,bad];});"
          "if(m[1])errs.push(k+' point '+i+': '+m[1]+' parts with a fault');}log.push(k+' '+n+' points');}"
          "await p.fill('#cr','-0.5');await p.fill('#ci','0.56');await p.click('#cgo');await p.waitForFunction(()=>Math.abs(STEP.S.c[0]+0.5)<1e-9);log.push('c of its own: '+await p.evaluate(()=>STEP.S.d.kind));"
          "await p.fill('#ph','0.2');await p.dispatchEvent('#ph','change');log.push('a point of its own: '+await p.evaluate(()=>document.getElementById('pt').value));"
          "for(const id of ['fwd','fwd','fwd','back','nextr','fwd','prevr','fwd','first','play']){await p.click('#'+id);await p.waitForTimeout(120);}await p.waitForTimeout(2200);await p.click('#play');"
          "for(const v of ['top','along','side','near','in','out','whole','3d'])await p.click('.views .b[data-v=\"'+v+'\"]');"
          "await p.fill('#rn','40');await p.dispatchEvent('#rn','change');log.push('rounds '+await p.evaluate(()=>STEP.S.rounds));"
          "await p.click('#sp',{modifiers:['Shift'],position:{x:300,y:260}});log.push('a point put by a click: '+await p.evaluate(()=>document.getElementById('pt').value));"
          "console.log(JSON.stringify({log:log,errs:errs}));await b.close();})();") % json.dumps(path)
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True, cwd=HERE, timeout=900)
    try: got = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: print(r.stdout[-1500:], r.stderr[-1500:]); return False
    print('the page, each control once: %s. problems: %s' % ('; '.join(got['log']), got['errs']))
    print('most points treated differently for one c: %d' % worst)
    return worst == 0 and not got['errs']


if __name__ == '__main__':
    p = page()
    if '--check' in sys.argv: sys.exit(0 if check(p) else 1)
