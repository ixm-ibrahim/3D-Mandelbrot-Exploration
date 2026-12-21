// formula_step.js: VERSION 1'S RULE ON ONE POINT, every part of the step kept.
//
// formula.py (formula.version(1)) follows whole arrays of points and formula_rt.js follows a ray's points on the graphics
// card; neither says what happened to one point on the way. This file makes the same step on one point in whole
// (double) numbers and hands back each part of it: how the point was measured on the middle bulb's lines, the page it
// stood beside, the quarter it would be given, each test that lets the quarter be made or not, the square, and
// whether the point has left. step_page.py shows these one at a time.
//
//   FS.lines(c)   -> plain numbers (they pass from a worker to the page): c's own lines, as formula_c.js finds them
//   FS.model(d)   -> { step(z, h), run(z, h, rounds), measure(z), place(x, y), ... } for those lines
//
// The three ways step 1 is made are formula.py's own (kept, _kept_piece, _kept_bent) and the shader's (kept):
//   "lone"      a cycle of 1, or no cycle (dust, a dendrite): no lines. The real line is the spine, a quarter is made
//               everywhere.
//   "straight"  a straight spine with two (or four ...) bulbs at each end: a quarter is made everywhere between the
//               ends' shares, and beyond an end in the bulb that stands in line (the point stands up again after step 2)
//   "piece"     every other c that has lines: a quarter ends at the middle bulb's parting lines
//   "bent"      a bent spine whose parting lines were not found: straight ends, measured on the bent spine
// Checked against formula.version(1): step_page.py --check.
const FS = (function () {
const LINES = (typeof module !== "undefined" && typeof require !== "undefined") ? require("./formula_c.js") : FC;      // formula_c.js (in a page: its script stands before this one)
const PIECE_LIM = 2.2, SAME = 0.01, OPEN_N = 64, OPEN_R = 1.6, BAIL = 4;
const flat = z => { const o = new Float64Array(2 * z.length); for (let i = 0; i < z.length; i++) { o[2 * i] = z[i][0]; o[2 * i + 1] = z[i][1]; } return o; };

function lines(c) {
  const F = LINES.make(c), p = F.period();
  if (p <= 1) return { c: c, p: p, kind: "lone", e: [1, 0], q: 1, L: Infinity, A: Infinity, open: [0, 0] };
  const e = F.spineDir(), M = F.measures(), piece = F.usesPiece(), Ch = piece ? F.lineChart() : F.chart(), w = F.armPlace();
  const d = { c: c, p: p, kind: piece ? "piece" : (Ch ? "bent" : "straight"), e: e, q: M[2], L: M[0], A: M[1], open: piece || !Ch ? F.opening() : [0, 0], root: F.root(), arm: w, bent: F.spine() !== null };
  if (piece || !Ch) { const T = F.openTable(); d.openA = Float64Array.from(T[0]); d.openB = Float64Array.from(T[1]); }
  if (Ch) { d.X = Ch.X; d.Y = Ch.Y; d.long = Ch.long; d.ds = Ch.ds; d.n = Ch.n; }
  if (piece) { const Pt = F.partings(); d.part = [flat(Pt[0][1]), flat(Pt[0][2]), flat(Pt[1][1]), flat(Pt[1][2])]; }
  return d;
}

function chartOf(d) {                          // formula.Chart from its places (formula_c.js's Chart, the same sums)
  const X = d.X, Y = d.Y, N = d.n, long = d.long, ds = d.ds;
  const f = v => { const g = Math.min(long, Math.max(0, v)) / ds, i = Math.min(N - 2, Math.floor(g)), u = g - i; return [X[i] + u * (X[i + 1] - X[i]), Y[i] + u * (Y[i + 1] - Y[i])]; };
  return {
    half: long / 2,
    of: function (z) {
      let bi = 0, bd = Infinity; for (let i = 0; i < N; i++) { const q = (X[i] - z[0]) ** 2 + (Y[i] - z[1]) ** 2; if (q < bd) { bd = q; bi = i; } }
      let best = Infinity, bs = 0, by = 0;
      for (const a of [Math.max(bi - 1, 0), Math.min(bi, N - 2)]) {
        const ex = X[a + 1] - X[a], ey = Y[a + 1] - Y[a], px = z[0] - X[a], py = z[1] - Y[a], u = Math.min(1, Math.max(0, (px * ex + py * ey) / (ex * ex + ey * ey))), ox = px - u * ex, oy = py - u * ey, q = Math.hypot(ox, oy);
        if (q < best) { best = q; bs = (a + u) * ds; by = ex * oy - ey * ox >= 0 ? q : -q; }
      }
      return [bs - long / 2, by, bs > 1e-9 && bs < long - 1e-9];
    },
    at: function (x) {
      const v = Math.min(long, Math.max(0, x + long / 2)), g = 3 * ds, a = f(Math.min(long, v + g)), b = f(Math.max(0, v - g)), dx = a[0] - b[0], dy = a[1] - b[1], l = Math.max(Math.hypot(dx, dy), 1e-30);
      return [f(v), [-dy / l, dx / l]];
    }
  };
}
function sector(a, b, R) {                     // formula.sector: out along the first line, round at |z| = R, back along the second
  const n = a.length, m = b.length, ta = Math.atan2(a[n - 1], a[n - 2]), out = Array.from(a); let tb = Math.atan2(b[m - 1], b[m - 2]); if (tb <= ta) tb += 2 * Math.PI;
  for (let i = 0; i < 64; i++) { const t = ta + (tb - ta) * i / 63; out.push(R * Math.cos(t), R * Math.sin(t)); }
  for (let i = m - 2; i >= 0; i -= 2) out.push(b[i], b[i + 1]); return out;
}
function inside(P, x, y) {                     // the place lies inside the closed line P (x, y, x, y, ...)
  let inn = false; const n = P.length;
  for (let i = 0, j = n - 2; i < n; j = i, i += 2) { const xi = P[i], yi = P[i + 1], xj = P[j], yj = P[j + 1]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) inn = !inn; }
  return inn;
}

function model(d) {
  const c = d.c, kind = d.kind, Ch = d.X ? chartOf(d) : null, e = d.e, hasL = isFinite(d.L), hasA = isFinite(d.A), L = d.L, A = d.A, q = d.q;
  const half = Math.PI / q, co = Math.cos(half), si = Math.sin(half), line = kind === "straight" && q % 2 === 0;
  const S = d.part ? [sector(d.part[0], d.part[1], 3.2), sector(d.part[2], d.part[3], 3.2)] : null;
  const a0 = Ch ? Ch.at(0) : [[0, 0], [-e[1], e[0]]], reach = kind === "piece" ? PIECE_LIM : L + (hasA ? A : L);
  const openOn = d.open[0] !== 0 || d.open[1] !== 0;
  // formula.Piece.beyond: beyond an end of the spine (which = 0), of the arm (1)
  const beyondOf = (z, which) => !(inside(S[which], z[0], z[1]) && inside(S[which], -z[0], -z[1]));
  const beyond = (z, arm) => beyondOf(z, 0) || (arm && beyondOf(z, 1));
  // how the point is measured: x along the spine from 0 (towards the root +), y to its left; ok: not beyond the spine's drawn end
  function measure(z) { if (Ch) return Ch.of(z); return [z[0] * e[0] + z[1] * e[1], z[1] * e[0] - z[0] * e[1], true]; }
  // the flat place x along the spine and y to its left
  function place(x, y) { if (Ch) { const t = Ch.at(x); return [t[0][0] + y * t[1][0], t[0][1] + y * t[1][1]]; } return [x * e[0] - y * e[1], x * e[1] + y * e[0]]; }
  function frame(x) { return Ch ? Ch.at(x) : [[x * e[0], x * e[1]], [-e[1], e[0]]]; }      // the spine's place x along it, and the direction to its left there
  function cell(x, y, h) { const a = Math.abs(x), b = Math.abs(y), g = Math.abs(h); if (g <= a && g <= b) return "flat"; if (b <= a) return "upright"; return b >= g ? "arm" : "up"; }
  function laid(x, y, h, k) { return k === "upright" ? [x, -h, y] : k === "arm" ? [h, y, -x] : k === "up" ? [y, -h, -x] : [x, y, h]; }      // version 1's quarters (formula._laid, SIDE = 1)
  function opened(X, Y, H) {                   // formula.opened -> [X, Y, the degrees it was opened by, D, phi before]
    if (!openOn) return [X, Y, 0, 0, 0];
    const rho = Math.hypot(X, Y), phi = Math.atan2(Math.abs(X), Math.abs(Y)) * 180 / Math.PI, t = phi / 45;
    let D = X * Y > 0 ? d.open[0] : d.open[1];
    if (d.openA) { let u = Math.min(OPEN_N, Math.max(0, rho * (OPEN_N / OPEN_R))); const i = Math.min(Math.floor(u), OPEN_N - 1); u -= i; D = X * Y > 0 ? d.openA[i] * (1 - u) + d.openA[i + 1] * u : d.openB[i] * (1 - u) + d.openB[i + 1] * u; }
    const f = Math.min(1, Math.max(0, 1 - Math.abs(H) / Math.max(Math.abs(X), 1e-300))), by = D * f * t * t * (3 - 2 * t), p2 = (phi - by) * Math.PI / 180;
    return [Math.sign(X) * rho * Math.sin(p2), Math.sign(Y) * rho * Math.cos(p2), by, D, phi];
  }
  function square(z, h) { const r = Math.hypot(z[0], z[1]); return { r: r, by: 2 * r + Math.abs(h), z: [z[0] * z[0] - z[1] * z[1], 2 * z[0] * z[1]], h: h * (2 * r + Math.abs(h)) }; }

  // ONE STEP of the rule on the point (z, h) -> every part of it
  function step(z, h) {
    const R = { kind: kind, z0: z, h0: h, tests: [], made: false, on: false };
    const m = measure(z); R.x = m[0]; R.y = m[1]; R.ok = m[2]; R.foot = frame(R.x)[0];
    R.cell = cell(R.x, R.y, h); R.page = R.cell === "flat" ? 0 : R.cell === "upright" ? 1 : 2;
    let z1 = z, h1 = h;
    const T = (name, pass, more) => { R.tests.push(Object.assign({ name: name, pass: pass }, more || {})); return pass; };
    if (R.cell !== "flat") {
      const x = R.x, y = R.y, a = Math.abs(x), b = Math.abs(y), g = Math.abs(h), k = R.cell;
      const w = laid(x, y, h, k), o = k === "upright" ? [w[0], w[1], 0, 0, 0] : opened(w[0], w[1], w[2]);
      R.lay = { x: w[0], y: w[1], h: w[2], xo: o[0], yo: o[1], by: o[2], D: o[3], phi: o[4] };
      if (kind === "lone") { R.made = true; }
      else if (kind === "piece") {
        const near = T("reach", Math.hypot(z[0], z[1]) < PIECE_LIM && h !== 0), okk = near && T("drawn", R.ok), bet = okk && T("between", Math.abs(o[0]) < Ch.half, { x: o[0], L: Ch.half });
        if (bet) {
          const arm = R.page === 2, t = Ch.at(o[0]), to = [t[0][0] + o[1] * t[1][0], t[0][1] + o[1] * t[1][1]], fr = arm ? [a0[0][0] + o[1] * a0[1][0], a0[0][1] + o[1] * a0[1][1]] : t[0];
          const w1 = [fr[0] + (to[0] - fr[0]) / 3, fr[1] + (to[1] - fr[1]) / 3], w2 = [fr[0] + (to[0] - fr[0]) * 2 / 3, fr[1] + (to[1] - fr[1]) * 2 / 3], bk = Ch.of(to);
          R.lay.to = to; R.lay.from = fr; R.lay.way = [w1, w2];
          let all = T("same", Math.hypot(to[0], to[1]) < PIECE_LIM && Math.abs(bk[0] - o[0]) < SAME && Math.abs(bk[1] - o[1]) < SAME, { back: [bk[0], bk[1]] });
          all = T("own", !beyond(z, arm), { spine: beyondOf(z, 0), arm: beyondOf(z, 1) }) && all;
          all = T("way", !(beyond(w1, arm) || beyond(w2, arm))) && all;
          all = T("onto", !beyond(to, arm), { spine: beyondOf(to, 0), arm: beyondOf(to, 1) }) && all;
          R.made = all;
        }
      } else {                                 // straight ends (formula.fold)
        const near = kind !== "bent" || T("reach", Math.hypot(z[0], z[1]) < reach);
        let made = near, on = false;
        if (near && k === "upright" && hasL) { const rr = Math.hypot(y, h), far = line && a >= L && rr * co <= (a - L) * si, inn = a < L && rr * co <= (L - a) * si; on = far; made = T("share", inn || far, { end: "spine", past: a >= L, far: far }); }
        if (near && k === "arm" && hasA) { const rr = Math.hypot(x, h), far = line && b >= A && rr * co <= (b - A) * si, inn = b < A && rr * co <= (A - b) * si; on = far; made = T("share", inn || far, { end: "arm", past: b >= A, far: far }); }
        if (near && k === "up" && hasA) { const rr = Math.hypot(x, y), far = line && g >= A && rr * co <= (g - A) * si, inn = g < A && rr * co <= (A - g) * si; made = T("share", inn || far, { end: "upright", past: g >= A, far: far }); }
        if (made && kind === "bent") made = T("drawn", R.ok) && T("between", Math.abs(o[0]) < L, { x: o[0], L: L });
        R.made = made; R.on = made && on;
        if (made) R.lay.to = place(o[0], o[1]);
      }
      if (R.made) { if (!R.lay.to) R.lay.to = place(o[0], o[1]); z1 = R.lay.to; h1 = w[2]; }
    }
    R.z1 = z1; R.h1 = h1;
    const s = square(z1, h1); R.r = s.r; R.by = s.by; R.zs = s.z; R.hs = s.h;
    let zs = s.z, hs = s.h;
    if (R.on) {                                // step 3: the point stands up again, a quarter about the line step 2 has laid the spine onto
      const e2 = [e[0] * e[0] - e[1] * e[1], 2 * e[0] * e[1]], ar = zs[0] * e2[0] + zs[1] * e2[1], br = zs[1] * e2[0] - zs[0] * e2[1];      // the squared place in the frame of that line
      R.stood = { along: ar, left: br, h: hs }; zs = [ar * e2[0] - hs * e2[1], ar * e2[1] + hs * e2[0]]; hs = -br;
    }
    R.z2 = [zs[0] + c[0], zs[1] + c[1]]; R.h2 = hs; R.dist = Math.sqrt(R.z2[0] * R.z2[0] + R.z2[1] * R.z2[1] + hs * hs); R.left = !(R.dist < BAIL);
    return R;
  }
  // the point followed -> { kept, at: the step it left at (0: never), steps: the first `keep` steps in full }
  function run(z, h, rounds, keep) {
    const steps = []; let at = 0;
    for (let i = 1; i <= rounds; i++) { const R = step(z, h); if (steps.length < (keep || 0)) steps.push(R); z = R.z2; h = R.h2; if (R.left) { at = i; break; } }
    return { kept: at === 0, at: at, steps: steps };
  }
  return { d: d, kind: kind, chart: Ch, step: step, run: run, measure: measure, place: place, frame: frame, cell: cell, sectors: S, beyondOf: S ? beyondOf : null, arm0: a0, reach: reach, line: line };
}
return { lines: lines, model: model, PIECE_LIM: PIECE_LIM, SAME: SAME, BAIL: BAIL };
})();
if (typeof module !== "undefined") module.exports = FS;
