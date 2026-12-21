// formula_c.js : all that formula.py's formula takes from c, worked out in the browser, for a c typed into the page.
// formula_page.py puts this file into its page. Every function here is the function of the same name in formula.py,
// step for step (period, root, meet, arm_place, drawn, _layout, spine, Chart, measures, hang, seam, _along, opening, _height, _off,
// _climb, _gaps, _home, sector, partings), and custom.angle for the angle the plate is rotated by. Nothing is looked
// up: the answer comes from the path of 0 under z*z + c.
//
//     FC.parse(text)   -> [re, im] of a c as it is typed ("-0.5044 + 0.5628i", "-0.75", "0.3i", "0.25, 0.5"), or null
//     FC.derive(c)     -> {ok, why, rt, facts}: rt as formula_page.rt() makes it, but for how far the solid reaches
//                         (box, far: formula_rt.js works them out itself); facts as formula_page.facts()
//                         A c with one bulb alone (a cycle of 1) or with none (0 leaves, or settles on no cycle) has no
//                         lines: rt.lone, and the formula makes no quarter for it (formula.LONE)
//     FC.all(c)        -> the numbers in between, for formula_page.py --check
//
// A complex number is [re, im].
const FC = (function () {
"use strict";
const add = (a, b) => [a[0] + b[0], a[1] + b[1]], sub = (a, b) => [a[0] - b[0], a[1] - b[1]], mul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]],
  div = (a, b) => { const d = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d]; },
  conj = a => [a[0], -a[1]], abs = a => Math.hypot(a[0], a[1]), sc = (a, k) => [a[0] * k, a[1] * k], neg = a => [-a[0], -a[1]], fin = a => isFinite(a[0]) && isFinite(a[1]) && isFinite(abs(a)),
  arg = a => Math.atan2(a[1], a[0]), cis = t => [Math.cos(t), Math.sin(t)], re = (a, b) => a[0] * b[0] + a[1] * b[1],          // re: the real part of a conj(b)
  im = (a, b) => a[1] * b[0] - a[0] * b[1], zero = a => a[0] === 0 && a[1] === 0, ONE = [1, 0];                               // im: its imaginary part
function csqrt(a) { const r = abs(a), x = Math.sqrt(Math.max(0, (r + a[0]) / 2)), y = Math.sqrt(Math.max(0, (r - a[0]) / 2)); return [x, a[1] < 0 ? -y : y]; }
function linspace(a, b, n) { const o = new Array(n); for (let i = 0; i < n; i++) o[i] = a + (b - a) * i / (n - 1); return o; }
function nearest0(found) { let best = null; for (const w of found) if (best === null || abs(w) < abs(best)) best = w; return best; }
const PIECE_LIM = 2.2, SAME = 0.01;
const OPEN_N = 64, OPEN_R = 1.6, OPEN_MOST = 20;      // formula.py's: the opening for every distance from 0 (the table's parts, how far it reaches, the most degrees)

function draws(c, zr, zi, p) {                 // formula._draws: the cycle of p points through z draws what lies beside it (a dendrite's c, such as i, lands 0 on a cycle that does not: no bulb, no lines)
  let mr = 1, mi = 0, t;
  for (let k = 0; k < p; k++) { t = 2 * (mr * zr - mi * zi); mi = 2 * (mr * zi + mi * zr); mr = t; t = zr * zr - zi * zi + c[0]; zi = 2 * zr * zi + c[1]; zr = t; }
  return Math.hypot(mr, mi) <= 1.001;
}
function period(c) {
  let zr = 0, zi = 0, t;
  for (let i = 0; i < 4000; i++) { t = zr * zr - zi * zi + c[0]; zi = 2 * zr * zi + c[1]; zr = t; if (Math.hypot(zr, zi) > 4) return 0; }
  let wr = zr, wi = zi;
  for (let p = 1; p <= 64; p++) { t = wr * wr - wi * wi + c[0]; wi = 2 * wr * wi + c[1]; wr = t; if (Math.hypot(wr - zr, wi - zi) < 1e-6) return draws(c, zr, zi, p) ? p : 0; }
  for (let i = 0; i < 200000; i++) { t = zr * zr - zi * zi + c[0]; zi = 2 * zr * zi + c[1]; zr = t; }
  wr = zr; wi = zi; let least = Infinity;
  for (let p = 1; p <= 64; p++) { t = wr * wr - wi * wi + c[0]; wi = 2 * wr * wi + c[1]; wr = t; const d = Math.hypot(wr - zr, wi - zi); if (d < 1e-4 && d < 1e-2 * least) return draws(c, zr, zi, p) ? p : 0; least = Math.min(least, d); }
  return 0;
}
function round(c, p, w) {                      // one round of the cycle from w -> [f^p(w), its derivative]
  let vr = w[0], vi = w[1], dr = 1, di = 0, t;
  for (let k = 0; k < p; k++) { t = 2 * (dr * vr - di * vi); di = 2 * (dr * vi + di * vr); dr = t; t = vr * vr - vi * vi + c[0]; vi = 2 * vr * vi + c[1]; vr = t; }
  return [[vr, vi], [dr, di]];
}
function round2(c, p, w) {                     // ... and its second derivative
  let v = w, d = ONE, dd = [0, 0];
  for (let k = 0; k < p; k++) { dd = add(sc(mul(d, d), 2), sc(mul(v, dd), 2)); d = sc(mul(d, v), 2); v = add(mul(v, v), c); }
  return [v, d, dd];
}
function newton(c, p, w) {                     // f^p(w) = w from w
  for (let i = 0; i < 80; i++) {
    const [v, d] = round(c, p, w); if ((d[0] === 1 && d[1] === 0) || !fin(v)) break;
    const was = w; w = sub(w, div(sub(v, w), sub(d, ONE))); if (abs(sub(w, was)) < 1e-14) break;
  }
  const v = round(c, p, w)[0]; return fin(v) && abs(sub(v, w)) < 1e-6 ? w : null;
}
function solve(c, p, w, target, most, tol) {   // f^p(w) = target from w (Newton's method; the answer is not checked here)
  for (let i = 0; i < most; i++) {
    const [v, d] = round(c, p, w); if (zero(d) || !fin(v)) break;
    const was = w; w = sub(w, div(sub(v, target), d)); if (abs(sub(w, was)) < tol) break;
  }
  return w;
}
function roundC(c, z, p) {                     // formula._round_c: f^p(z) - z, the multiplier (f^p)'(z), and their slopes in c and in z
  let w = z, dz = ONE, dc = [0, 0], ddz = [0, 0], dcz = [0, 0];
  for (let k = 0; k < p; k++) {
    ddz = sc(add(mul(dz, dz), mul(w, ddz)), 2); dcz = sc(add(mul(dc, dz), mul(w, dcz)), 2);
    const a = sc(mul(w, dz), 2), b = add(sc(mul(w, dc), 2), ONE); dz = a; dc = b; w = add(mul(w, w), c);
  }
  return [sub(w, z), dz, dc, sub(dz, ONE), dcz, ddz];
}
function multiplier(c, p) {                    // formula.multiplier -> [the multiplier of the cycle 0 is drawn to, a point of the cycle], or null
  if (p < 1) return null; let z = [0, 0];
  for (let i = 0; i < 4000; i++) z = add(mul(z, z), c);
  for (let i = 0; i < 60; i++) { const R = roundC(c, z, p); if (abs(R[0]) < 1e-15 || zero(R[3]) || !fin(R[0])) break; z = sub(z, div(R[0], R[3])); }
  const m = roundC(c, z, p)[1]; return fin(m) && fin(z) ? [m, z] : null;
}
const FAMILY_N = 33;
function family(c) {                           // formula.family: c with its twist made w times as large, w from -1 to 1 -> the c's (FAMILY_N of them), or null: c has no twist
  const p = period(c), n = FAMILY_N, h = (n - 1) / 2, cs = new Array(n);
  if (p <= 1) { if (Math.abs(c[1]) <= 1e-6) return null; for (let i = 0; i < n; i++) cs[i] = [c[0], (i - h) / h * c[1]]; return cs; }
  const M = multiplier(c, p); if (!M || Math.abs(M[0][1]) <= 1e-9) return null;
  const m = M[0]; let z = M[1], c2 = c, w0 = 1; cs[n - 1] = c;
  for (let i = n - 2; i >= 0; i--) {
    const w = (i - h) / h;
    for (let k = 1; k <= 4; k++) {
      const t = [m[0], (w0 + (w - w0) * k / 4) * m[1]];
      for (let j = 0; j < 40; j++) {
        const [F, mm, Fc, Fz, mc, mz] = roundC(c2, z, p), G = sub(mm, t), det = sub(mul(Fc, mz), mul(Fz, mc)); if (zero(det) || !fin(det)) break;
        c2 = sub(c2, div(sub(mul(F, mz), mul(Fz, G)), det)); z = sub(z, div(sub(mul(Fc, G), mul(mc, F)), det)); if (abs(F) + abs(G) < 1e-14) break;
      }
    }
    w0 = w; cs[i] = c2;
  }
  const ok = (q, t) => { if (!fin(q) || period(q) !== p) return false; const Q = multiplier(q, p); return !!Q && abs(sub(Q[0], t)) < 1e-6; };
  if (!ok(cs[h], [m[0], 0]) || !ok(cs[0], conj(m)) || abs(sub(cs[h], c)) <= 1e-6) return null;      // (Newton's rule left the bulb, or c is a centre typed to six places: no twist)
  return cs;
}
function partner(c) { const F = family(c); return F ? F[(FAMILY_N - 1) / 2] : c; }        // formula.partner: the c whose lines step 1 is made about
function fold0(c, p) {                         // D = 2 z_1 * ... * 2 z_(p-1), and z_p
  let z = c, D = ONE; for (let k = 1; k < p; k++) { D = sc(mul(D, z), 2); z = add(mul(z, z), c); } return [D, z];
}
function make(c) {                             // everything of one c, each worked out once
  const K = {};
  const P = () => ("p" in K ? K.p : (K.p = period(c)));
  function root() {
    if ("root" in K) return K.root; const p = P();
    if (p <= 1) return (K.root = sub([0.5, 0], csqrt(sub([0.25, 0], c))));
    const D = fold0(c, p)[0], e = sc(conj(D), 1 / abs(D)), found = [];
    for (const t of [1 / abs(D)].concat(linspace(0.05, 1.5, 30))) {
      let w = newton(c, p, sc(e, t)); if (w === null) continue;
      for (let m = 1; m < p; m++) { if (p % m || abs(sub(round(c, m, w)[0], w)) > 1e-2) continue; w = newton(c, m, w) || w; break; }
      if (abs(round(c, p, w)[1]) < 1 - 1e-6) continue;
      if (re(w, e) < abs(w) * Math.cos(Math.PI / 4)) continue;
      found.push(w);
    }
    return (K.root = found.length ? nearest0(found) : sc(e, 1 / abs(D)));
  }
  function meet() {
    if ("meet" in K) return K.meet; const p = P(), w = root(); let v = w;
    for (let m = 1; m <= p; m++) { v = add(mul(v, v), c); if (abs(sub(v, w)) < 1e-9) return (K.meet = Math.floor(p / m)); }
    return (K.meet = 1);
  }
  function armPlace() {
    if ("arm" in K) return K.arm; const p = P(), r = root(), D = fold0(c, p)[0], e = sc(conj(D), 1 / abs(D)), ie = [-e[1], e[0]], found = [];
    for (const t of [Math.sqrt(abs(r) / abs(D))].concat(linspace(0.03, 1.5, 40))) {
      const w = solve(c, p, sc(ie, t), neg(r), 80, 1e-14), v = round(c, p, w)[0];
      if (!fin(v) || abs(add(v, r)) > 1e-9) continue;
      if (Math.abs(re(w, ie)) < abs(w) * Math.cos(Math.PI / 4)) continue;
      found.push(w);
    }
    return (K.arm = nearest0(found));
  }
  function drawn() {
    const p = P(); let z = [0, 0], best = null;
    for (let i = 0, n = 4000 * Math.max(p, 1); i < n; i++) z = add(mul(z, z), c);
    for (let i = 0; i < Math.max(p, 1); i++) {
      let w = p ? newton(c, p, z) : null; if (w === null || abs(sub(w, z)) > 1e-2) w = z;
      if (best === null || abs(w) < abs(best)) best = w; z = add(mul(z, z), c);
    }
    return [best, p ? round(c, p, best)[1] : [0, 0]];
  }
  function layout(p, D, r, z0, mu) {           // formula._layout: the spine from 0 to the root, and its direction at 0
    const drho = 0.1, eps = 0.02, mob = (M, u) => div(add(mul(M[0], u), M[1]), add(mul(M[2], u), M[3]));
    const to0 = (a, one) => { const M = [ONE, neg(a), neg(conj(a)), ONE], k = div(ONE, mob(M, one)); return [k, neg(mul(k, a)), neg(conj(a)), ONE]; };
    let M, w0;
    if (abs(mu) < 1e-12) { M = [ONE, [0, 0], [0, 0], ONE]; w0 = [0, 0]; }
    else {
      const uc = sc(mu, -1 / (1 + Math.sqrt(1 - abs(mu) ** 2))), ur = div(sub(ONE, mu), sub(ONE, conj(mu))), vb = div(mul(uc, add(uc, mu)), add(ONE, mul(conj(mu), uc)));
      const T0 = to0(uc, ur), T1 = to0(vb, ur), dt = sub(mul(T1[0], T1[3]), mul(T1[1], T1[2])), I = [div(T1[3], dt), div(neg(T1[1]), dt), div(neg(T1[2]), dt), div(T1[0], dt)];
      M = [add(mul(T0[0], I[0]), mul(T0[1], I[2])), add(mul(T0[0], I[1]), mul(T0[1], I[3])), add(mul(T0[2], I[0]), mul(T0[3], I[2])), add(mul(T0[2], I[1]), mul(T0[3], I[3]))]; w0 = mob(T0, [0, 0]);
    }
    const [al, be, ga, de] = M, det = sub(mul(al, de), mul(be, ga)), den = w => add(mul(ga, mul(w, w)), de);
    const b = w => div(add(mul(al, mul(w, w)), be), den(w)), db = w => mul(div(det, mul(den(w), den(w))), sc(w, 2));
    const ddb = w => add(div(sc(mul(mul(ga, det), mul(w, w)), -8), mul(den(w), mul(den(w), den(w)))), div(sc(det, 2), mul(den(w), den(w))));
    let G1, G2, F0;
    if (abs(w0) < 1e-3) { w0 = [0, 0]; z0 = [0, 0]; G1 = F0 = div(div(det, mul(de, de)), D); G2 = [0, 0]; }
    else {
      const V = [[0, 0]], A = [[0, 0]], off = a => abs(div(sub(a, w0), sub(ONE, mul(conj(w0), a))));
      while (off(A[A.length - 1]) > 1e-3 && A.length < 200000) { V.push(round(c, p, V[V.length - 1])[0]); A.push(b(A[A.length - 1])); }
      const Vl = V[V.length - 1], Al = A[A.length - 1], rho = div(sub(Vl, z0), sub(Al, w0)), v2 = round(c, p, Vl)[0], a2 = b(Al);
      const F1 = abs(sub(a2, w0)) > 1e-10 ? div(sub(div(sub(v2, z0), sub(a2, w0)), mul(mu, rho)), sub(ONE, mu)) : rho;
      const F2 = div(sub(mul(round2(c, p, z0)[2], mul(F1, F1)), mul(F1, ddb(w0))), sub(mul(mu, mu), mu));
      let Fa = add(F1, mul(F2, sub(Al, w0)));
      for (let j = A.length - 2; j > 0; j--) Fa = div(mul(Fa, db(A[j])), round(c, p, V[j])[1]);
      const g = 1 - abs(w0) ** 2; G1 = sc(F1, g); G2 = sc(sub(sc(F2, g), sc(mul(conj(w0), F1), 2)), g);
      F0 = csqrt(div(div(mul(Fa, det), mul(de, de)), D)); if (re(F0, r) < 0) F0 = neg(F0);
    }
    const near = w => div(sub(w, w0), sub(ONE, mul(conj(w0), w)));
    function where(sig0) {                     // the disc's place 1 - sig, n rounds on -> [n, the place of the plane F has for it there]
      let n = 0, sig = [sig0, 0], w = sub(ONE, sig);
      while (abs(near(w)) > eps && n < 100000) { const u = sub(ONE, sig); sig = div(mul(mul(sub(al, ga), sig), sub([2, 0], sig)), add(mul(ga, mul(u, u)), de)); w = sub(ONE, sig); n++; }
      const s = near(w); return [n, add(z0, add(mul(G1, s), sc(mul(G2, mul(s, s)), 0.5)))];
    }
    let pts = [[0, 0]], rho = 0;
    while (pts.length < 3000) {
      rho += drho; const sig = 2 / (Math.exp(rho) + 1), [n, tg] = where(sig); let z = pts.length === 1 ? sc(F0, 1 - sig) : sub(sc(pts[pts.length - 1], 2), pts[pts.length - 2]);
      for (let i = 0; i < 60; i++) {
        const [v, d] = round(c, n * p, z); if (zero(d) || !fin(v) || !fin(d)) break;
        const was = z; z = sub(z, div(sub(v, tg), d)); if (abs(sub(z, was)) < 1e-13) break;
      }
      pts.push(z); if (abs(sub(z, r)) < 2e-3 || abs(add(z, r)) < 2e-3) break;
    }
    const last = pts[pts.length - 1]; if (abs(add(last, r)) < abs(sub(last, r))) { pts = pts.map(neg); F0 = neg(F0); }
    return [pts, F0];
  }
  function spine() {                           // -> [places from 0 to the root, direction at 0], or null: the straight line
    if ("spine" in K) return K.spine; const p = P(); K.spine = null;
    if (p > 1 && Math.abs(c[1]) > 1e-12) {
      const [D, v] = fold0(c, p), r = root(), [z0, mu] = drawn(); let out;
      if (abs(mu) < 0.995) out = layout(p, D, r, z0, mu);
      else {
        const pts = [[0, 0], v];
        for (let i = 0; i < 600; i++) { const w = round(c, p, pts[pts.length - 1])[0], dw = abs(sub(w, r)); if (dw >= abs(sub(pts[pts.length - 1], r)) || dw < 2e-3) break; pts.push(w); }
        const st = Math.max(1, Math.floor(pts.length / 60)), thin = [pts[0]]; for (let i = 1; i < pts.length; i += st) thin.push(pts[i]); thin.push(r); out = [thin, v];
      }
      K.spine = [out[0], sc(out[1], 1 / abs(out[1]))];
    }
    return K.spine;
  }
  function spineDir() { const p = P(); if (p <= 1) return ONE; const S = spine(); if (S) return S[1]; const D = fold0(c, p)[0]; return sc(conj(D), 1 / abs(D)); }
  function Chart(pts) {                        // formula.Chart: the places beside a spine, how far along it and how far to its left
    const r = root(), step = 0.002, Pp = pts.filter(z => abs(sub(z, r)) > 2e-3); Pp.push(r);
    const Q = []; for (let i = Pp.length - 1; i > 0; i--) Q.push(neg(Pp[i])); for (const z of Pp) Q.push(z);
    const n = Q.length, t = new Float64Array(n); for (let i = 1; i < n; i++) t[i] = t[i - 1] + abs(sub(Q[i], Q[i - 1]));
    const sx = slopes(t, Q.map(z => z[0])), sy = slopes(t, Q.map(z => z[1])), m = Math.floor(t[n - 1] / (step / 4)) + 1, zx = new Float64Array(m), zy = new Float64Array(m), s = new Float64Array(m);
    for (let j = 0, i = 0; j < m; j++) {
      const u0 = t[n - 1] * j / (m - 1); while (i < n - 2 && u0 > t[i + 1]) i++;
      const h = t[i + 1] - t[i], u = (u0 - t[i]) / h, a = 2 * u * u * u - 3 * u * u + 1, b2 = u * u * u - 2 * u * u + u, c2 = -2 * u * u * u + 3 * u * u, d2 = u * u * u - u * u;
      zx[j] = a * Q[i][0] + b2 * h * sx[i] + c2 * Q[i + 1][0] + d2 * h * sx[i + 1]; zy[j] = a * Q[i][1] + b2 * h * sy[i] + c2 * Q[i + 1][1] + d2 * h * sy[i + 1];
      if (j) s[j] = s[j - 1] + Math.hypot(zx[j] - zx[j - 1], zy[j] - zy[j - 1]);
    }
    const long = s[m - 1], N = Math.floor(long / step) + 1, ds = long / (N - 1), X = new Float64Array(N), Y = new Float64Array(N);
    for (let k = 0, j = 0; k < N; k++) { const v = Math.min(long, k * ds); while (j < m - 2 && v > s[j + 1]) j++; const f = s[j + 1] > s[j] ? Math.min(1, Math.max(0, (v - s[j]) / (s[j + 1] - s[j]))) : 0; X[k] = zx[j] + f * (zx[j + 1] - zx[j]); Y[k] = zy[j] + f * (zy[j + 1] - zy[j]); }
    const f = v => { const g = Math.min(long, Math.max(0, v)) / ds, i = Math.min(N - 2, Math.floor(g)), u = g - i; return [X[i] + u * (X[i + 1] - X[i]), Y[i] + u * (Y[i + 1] - Y[i])]; };
    return {
      n: N, half: long / 2, long: long, ds: ds, X: X, Y: Y,
      of: function (z) {                       // -> [x: along the spine from 0, towards the root +; y: to its left; ok: not beyond an end]
        let bi = 0, bd = Infinity; for (let i = 0; i < N; i++) { const d = (X[i] - z[0]) ** 2 + (Y[i] - z[1]) ** 2; if (d < bd) { bd = d; bi = i; } }
        let best = Infinity, bs = 0, by = 0;
        for (const a of [Math.max(bi - 1, 0), Math.min(bi, N - 2)]) {
          const ex = X[a + 1] - X[a], ey = Y[a + 1] - Y[a], px = z[0] - X[a], py = z[1] - Y[a], u = Math.min(1, Math.max(0, (px * ex + py * ey) / (ex * ex + ey * ey))), ox = px - u * ex, oy = py - u * ey, d = Math.hypot(ox, oy);
          if (d < best) { best = d; bs = (a + u) * ds; by = ex * oy - ey * ox >= 0 ? d : -d; }
        }
        return [bs - long / 2, by, bs > 1e-9 && bs < long - 1e-9];
      },
      at: function (x) {                       // the spine's place x along it, and the direction to its left there
        const v = Math.min(long, Math.max(0, x + long / 2)), g = 3 * ds, d = sub(f(Math.min(long, v + g)), f(Math.max(0, v - g))), l = Math.max(abs(d), 1e-30); return [f(v), [-d[1] / l, d[0] / l]];
      }
    };
  }
  function chart() { if ("chart" in K) return K.chart; const S = spine(); return (K.chart = S ? Chart(S[0]) : null); }
  function lineChart() { if ("line" in K) return K.line; return (K.line = chart() || Chart([[0, 0], sc(root(), 0.5)])); }
  function measures() {
    if (P() <= 1) return [Infinity, Infinity, 1]; const Ch = chart(), w = armPlace();
    if (!Ch) return [abs(root()), w ? abs(w) : Infinity, meet()];
    return [Ch.half, w ? Math.abs(Ch.of(w)[1]) : Infinity, meet()];
  }
  function hang(target, about, most) {         // the place of the middle bulb's edge that one round takes to `target`
    const p = P(), found = [];
    for (const t of linspace(0.03, 1.5, 60)) {
      const w = solve(c, p, sc(about, t), target, 80, 1e-14), v = round(c, p, w)[0];
      if (!fin(v) || abs(sub(v, target)) > 1e-9) continue;
      if (re(w, about) < abs(w) * Math.cos((most || 40) * Math.PI / 180)) continue;
      found.push(w);
    }
    return nearest0(found);
  }
  // the 45 degree bulb's own spine, and on (formula.seam): the places the round takes onto the line from 0 through w
  // beyond w, from `start` (the place it takes to w) outwards, each found from the one before
  function seam(w, start) {
    const p = P(), out = [], far = OPEN_R * 1.05; let z = start, t0 = 1;
    const go = (z, target) => { const zz = solve(c, p, z, target, 60, 1e-13), v = round(c, p, zz)[0]; return fin(v) && fin(zz) && abs(sub(v, target)) < 1e-9 * Math.max(1, abs(target)) ? zz : null; };
    for (let i = 1; i <= 400; i++) {
      const todo = [Math.pow(1.04, i)];
      while (todo.length) {
        const t = todo[todo.length - 1], zz = go(z, sc(w, t));
        if (!zz || abs(sub(zz, z)) > 0.2 * Math.max(abs(z), 0.05)) { if (todo.length > 12) return out; todo.push((t0 + t) / 2); continue; }
        z = zz; t0 = todo.pop();
      }
      out.push(z); if (abs(z) > far) break;
    }
    return out;
  }
  function along(w, start, co, side, d0, k) {  // the opening for every distance from 0 (formula._along): d0 up to the bulb's place, beyond it by seam()
    const out = new Array(OPEN_N + 1).fill(d0), c0 = co(start), rr = [Math.hypot(c0[0], c0[1])], dd = [d0], deg = 180 / Math.PI, most = Math.max(OPEN_MOST, Math.abs(d0));
    for (const z of seam(w, start)) {
      const q = co(z), rho = Math.hypot(q[0], q[1]); if (!(rho > rr[rr.length - 1]) || !isFinite(rho)) continue;
      const ang = Math.atan2(side * q[0], q[1]) * deg;
      rr.push(rho); dd.push(Math.min(most, Math.max(-most, (45 - ang) * k)));
    }
    for (let i = 0, j = 0; i <= OPEN_N; i++) {
      const r = i * (OPEN_R / OPEN_N); if (!(r > rr[0])) continue;
      while (j + 1 < rr.length && rr[j + 1] < r) j++;
      out[i] = j + 1 < rr.length ? dd[j] + (dd[j + 1] - dd[j]) * (r - rr[j]) / (rr[j + 1] - rr[j]) : dd[rr.length - 1];
    }
    return out;
  }
  function openTable() { const o = openOf(); return [o.openA, o.openB]; }      // the opening for every distance from 0: OPEN_N + 1 values, OPEN_R / OPEN_N apart
  function opening() { return openOf().open; }                        // by how many degrees the page across is opened -> [on the root's side of the arm, on the far side] (none from 15 degrees off square)
  function openOf() {
    const key = "open", kA = key + "A", kB = key + "B", done = () => ({ open: K[key], openA: K[kA], openB: K[kB] });
    if (key in K) return done(); K[key] = [0, 0]; K[kA] = new Array(OPEN_N + 1).fill(0); K[kB] = new Array(OPEN_N + 1).fill(0); if (P() <= 1) return done();
    let w = armPlace(); const Ch = chart(), e = spineDir(), deg = 180 / Math.PI; if (!w) return done();
    const co = z => (Ch ? Ch.of(z) : [re(z, e), im(z, e)]);
    if (co(w)[1] < 0) w = neg(w);
    const cw = co(w), skew = Math.abs(Math.atan2(cw[0], cw[1]) * deg), a = hang(w, mul(e, cis(Math.PI / 4))), b = hang(neg(w), mul(e, cis(3 * Math.PI / 4)));
    if (!a || !b || skew >= 15) return done();
    const ca = co(a), cb = co(b), pa = Math.atan2(ca[0], ca[1]) * deg, pb = Math.atan2(-cb[0], cb[1]) * deg;
    if (pa > 20 && pa < 70 && pb > 20 && pb < 70) {
      const k = 1 - skew / 15, dA = (45 - pa) * k, dB = (45 - pb) * k, line = measures()[2] % 2 === 0; K[key] = [dA, dB];     // (a bulb stands in line: the opening follows it)
      K[kA] = line ? along(w, a, co, 1, dA, k) : new Array(OPEN_N + 1).fill(dA); K[kB] = line ? along(neg(w), b, co, -1, dB, k) : new Array(OPEN_N + 1).fill(dB);
    }
    return done();
  }
  // ---- the middle bulb's own piece of the plane
  function height(z) {                         // outside the fractal: the direction uphill (null: z does not leave)
    let wr = z[0], wi = z[1], dr = 1, di = 0, n = 0, t;
    for (; ;) {
      if (n >= 20000) return null; if (Math.hypot(wr, wi) > 1e12) break;
      t = 2 * (wr * dr - wi * di); di = 2 * (wr * di + wi * dr); dr = t; t = wr * wr - wi * wi + c[0]; wi = 2 * wr * wi + c[1]; wr = t; n++;
      if (Math.hypot(dr, di) > 1e150) { dr *= 1e-100; di *= 1e-100; }
    }
    const g = conj(div([dr, di], [wr, wi])); return sc(g, 1 / abs(g));
  }
  function off(z) {                            // about how far z is from the fractal (0: it does not leave)
    let wr = z[0], wi = z[1], dr = 1, di = 0, t, i = 0;
    for (; i < 20000; i++) { if (Math.hypot(wr, wi) > 1e6) break; t = 2 * (wr * dr - wi * di); di = 2 * (wr * di + wi * dr); dr = t; t = wr * wr - wi * wi + c[0]; wi = 2 * wr * wi + c[1]; wr = t; }
    if (i === 20000) return 0; const a = Math.hypot(wr, wi), d = Math.hypot(dr, di); return d > 0 && d < 1e300 ? a * Math.log(a) / d : 0;
  }
  function climb(z) {                          // the line of steepest climb from z out to |z| = 3
    const pts = [z];
    for (let i = 0; i < 6000; i++) {
      z = pts[pts.length - 1]; if (abs(z) >= 3) break; const d = height(z); if (!d) break;
      const s = Math.min(0.3 * off(z), 0.03) || 1e-6, d2 = height(add(z, sc(d, 0.5 * s))); pts.push(add(z, sc(d2 || d, s)));
    }
    return pts;
  }
  function gaps(E, k) {                        // the k widest ways out between the bulbs that meet at E -> one place in each, in order round E
    const LN2 = Math.log(2);
    for (const delta of [0.02, 0.05, 0.1, 0.2, 0.35]) {
      const rad = delta * Math.max(abs(E), 0.05);
      for (const n of [4096, 32768]) {
        const G = new Float64Array(n).fill(-Infinity); let some = false, all = true, first = -1;
        for (let j = 0; j < n; j++) {
          const th = j * 2 * Math.PI / n; let wr = E[0] + rad * Math.cos(th), wi = E[1] + rad * Math.sin(th), t;
          for (let i = 0; i < 4000; i++) { const a = Math.hypot(wr, wi); if (a > 1e6) { G[j] = Math.log(Math.log(a)) - i * LN2; break; } t = wr * wr - wi * wi + c[0]; wi = 2 * wr * wi + c[1]; wr = t; }
          if (isFinite(G[j])) some = true; else { all = false; if (first < 0) first = j; }
        }
        if (!some || all) continue;
        const runs = []; let start = -1;
        for (let j = 0; j < n; j++) {
          const f = isFinite(G[(j + first) % n]); if (f && start < 0) start = j;
          if (start >= 0 && (!f || j === n - 1)) { let bj = -1; for (let q = start, end = f ? j + 1 : j; q < end; q++) { const id = (q + first) % n; if (bj < 0 || G[id] > G[bj]) bj = id; } runs.push(bj); start = -1; }
        }
        if (runs.length >= k) { runs.sort((a, b) => G[b] - G[a]); return runs.slice(0, k).sort((a, b) => a - b).map(j => add(E, sc(cis(j * 2 * Math.PI / n), rad))); }
      }
    }
    return null;
  }
  function sector(a, b, R) { const ta = arg(a[a.length - 1]), out = a.slice(); let tb = arg(b[b.length - 1]); if (tb <= ta) tb += 2 * Math.PI; for (const t of linspace(ta, tb, 64)) out.push(sc(cis(t), R)); for (let i = b.length - 1; i >= 0; i--) out.push(b[i]); return out; }
  function turns(poly) { let s = 0; const m = 2 * Math.PI; for (let i = 0; i < poly.length; i++) { const d = arg(poly[(i + 1) % poly.length]) - arg(poly[i]) + Math.PI; s += ((d % m) + m) % m - Math.PI; } return s / m; }
  function home(rays) { const R = rays.slice().sort((x, y) => arg(x[x.length - 1]) - arg(y[y.length - 1])), k = R.length; for (let j = 0; j < k; j++) { const a = R[j], b = R[(j + 1) % k]; if (Math.abs(turns(sector(a, b, 3.2))) > 0.5) return [a, b]; } return null; }
  function partings() {                        // -> [[root, line, line], [arm's end, line, line]] or null
    if ("part" in K) return K.part; K.part = null; const p = P(); if (p <= 1) return null;
    const r = root(), g = gaps(r, Math.max(meet(), 2)); if (!g) return null;
    const lam = round(c, p, r)[1], rays = [];
    for (let z of g) {
      if (abs(lam) > 1.02) for (let i = 0; i < 200; i++) {
        if (abs(sub(z, r)) < 1e-4 * abs(r)) break;
        let u = add(r, div(sub(z, r), lam));
        for (let j = 0; j < 40; j++) { const [v, d] = round(c, p, u), was = u; u = sub(u, div(sub(v, z), d)); if (abs(sub(u, was)) < 1e-15) break; }
        if (!(abs(sub(u, r)) < abs(sub(z, r)))) break;
        z = u;
      }
      rays.push([r].concat(climb(z)));
    }
    const hm = home(rays); let w = armPlace(); if (!hm || !w) return null;
    if (re(w, [-r[1], r[0]]) < 0) w = neg(w);                  // (the arm's end to the left of the spine)
    const back = [];
    for (const ray of hm) {
      const pts = [w];
      for (let i = 1; i < ray.length; i++) {
        const t = neg(ray[i]), lastp = pts[pts.length - 1]; let u = lastp;
        for (let j = 0; j < 40; j++) { const [v, d] = round(c, p, u); if (zero(d)) break; const was = u; u = sub(u, div(sub(v, t), d)); if (abs(sub(u, was)) < 1e-15) break; }
        if (!fin(u) || abs(sub(u, lastp)) > 0.2) break;
        pts.push(u);
      }
      back.push(pts.length > 2 ? pts.slice(0, -1).concat(climb(pts[pts.length - 1])) : null);
    }
    if (!back[0] || !back[1]) return null;
    const hw = home(back); if (!hw) return null;
    const thin = z => { const st = Math.max(1, Math.floor((z.length - 2) / 400)), o = [z[0]]; for (let i = 1; i < z.length - 1; i += st) o.push(z[i]); o.push(z[z.length - 1]); return o; };
    return (K.part = [[r, thin(hm[0]), thin(hm[1])], [w, thin(hw[0]), thin(hw[1])]]);
  }
  function usesPiece() { return P() > 1 && !(spine() === null && meet() % 2 === 0) && partings() !== null; }
  function angle() {                           // custom.angle: degrees the plate is rotated (the fractal's long axis across the picture, c towards the eye)
    if (Math.abs(c[1]) < 1e-9) return 0;
    const step = 0.005, n = 801; let sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0, m = 0;
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      const x0 = -2 + i * step, y0 = -2 + j * step; let zr = x0, zi = y0, t, k = 0;
      for (; k < 240; k++) { t = zr * zr - zi * zi + c[0]; zi = 2 * zr * zi + c[1]; zr = t; if (zr * zr + zi * zi > 4) break; }
      if (k === 240) { m++; sx += x0; sy += y0; sxx += x0 * x0; syy += y0 * y0; sxy += x0 * y0; }
    }
    if (!m) return 0; const mx = sx / m, my = sy / m, xx = sxx / m - mx * mx, yy = syy / m - my * my, xy = sxy / m - mx * my;
    if (Math.abs(xx - yy) < 1e-4 * (xx + yy) && Math.abs(xy) < 1e-4 * (xx + yy)) return 0;
    const a = 0.5 * Math.atan2(2 * xy, xx - yy) * 180 / Math.PI, mod = v => ((v % 360) + 360) % 360;
    for (const turn of [mod(-a), mod(180 - a)]) { const t = turn * Math.PI / 180; if (c[0] * Math.sin(t) + c[1] * Math.cos(t) <= 0) return Math.round(turn); }
    return Math.round(mod(-a));
  }
  return { period: P, root: root, meet: meet, armPlace: armPlace, spine: spine, spineDir: spineDir, chart: chart, lineChart: lineChart, measures: measures, opening: opening, openTable: openTable, partings: partings, usesPiece: usesPiece, angle: angle };
}
// ---------------------------------------------------------------- the middle bulb's dome (the version 2 candidate)
// U: the bulb 0 lies in. w: the map that lays U onto the disc of radius 1, 0 onto 0. R(z) = (1 - |w|^2) / |w'| is how wide U is as seen from z
// (beside U's edge: twice the way to the edge), rho = R(0). A point over U is kept at once if h h < rho R(z): for c = 0 that is the ball of radius 1.
// U on a grid of n by n places: the places whose path under f^p comes into a disc about the cycle's point that f^p makes smaller, and that hang
// together with that disc. log|w| = log|z| + v with v smooth: v is the grid's answer to Laplace's equation with -log|z| on U's edge.
// -> {n, box: [the first place (x and y alike), places per unit], data: for every place rho R and 1 (over U; else 0 and 0), rho}, or null: c has no
//    bulb (dust), or its cycle barely draws (|multiplier| >= 0.99: San Marco)
function dome(c, n) {
  n = n || 256; const p = period(c); if (p < 1) return null;
  const ml = multiplier(c, p); if (!ml) return null; const mu = abs(ml[0]); if (!(mu < 0.99)) return null;
  let z0 = [0, 0]; for (let i = 0; i < 6000 * p; i++) z0 = add(mul(z0, z0), c); z0 = newton(c, p, z0) || z0;          // the cycle's point in U: where 0 settles under f^p
  const g = (x, y) => { let t; for (let k = 0; k < p; k++) { t = x * x - y * y + c[0]; y = 2 * x * y + c[1]; x = t; } return [x, y]; };
  let rD = 0;                                  // the disc about z0 that f^p makes smaller: on its edge, so inside. It lies in U
  for (let r = 1e-4; r < 2; r *= 1.25) {
    let ok = true; for (let k = 0; k < 64 && ok; k++) { const a = 2 * Math.PI * k / 64, w = g(z0[0] + r * Math.cos(a), z0[1] + r * Math.sin(a)); ok = Math.hypot(w[0] - z0[0], w[1] - z0[1]) < 0.999 * r; }
    if (!ok) break; rD = r;
  }
  if (!rD) return null;
  const most = Math.min(4000, Math.ceil(60 / (1 - mu)) + 200);
  const drawn = (x, y) => {                    // the path of the place under f^p comes into the disc
    for (let k = 0; k < most; k++) {
      const dx = x - z0[0], dy = y - z0[1]; if (dx * dx + dy * dy < rD * rD) return true;
      const w = g(x, y); if (!(w[0] * w[0] + w[1] * w[1] < 16) || (k > 8 && Math.abs(w[0] - x) + Math.abs(w[1] - y) < 1e-13)) return false; x = w[0]; y = w[1];
    }
    return false;
  };
  const bulb = (m, B) => {                     // U on m by m places of the square that reaches B from 0 -> [the places, how far U reaches, U lies off the square's edge]
    const s = 2 * B / m, o = (0.5 - m / 2) * s, A = new Uint8Array(m * m), U = new Uint8Array(m * m);
    for (let j = 0; j < m; j++) for (let i = 0; i < m; i++) if (drawn(o + i * s, o + j * s)) A[j * m + i] = 1;
    const i0 = Math.round((z0[0] - o) / s), j0 = Math.round((z0[1] - o) / s); if (!(i0 >= 0 && i0 < m && j0 >= 0 && j0 < m) || !A[j0 * m + i0]) return null;
    const st = [j0 * m + i0]; U[st[0]] = 1; let far = 0, inside = true;
    while (st.length) {
      const k = st.pop(), i = k % m, j = (k - i) / m; far = Math.max(far, Math.abs(o + i * s), Math.abs(o + j * s)); if (i < 2 || j < 2 || i > m - 3 || j > m - 3) { inside = false; continue; }
      for (const q of [k - 1, k + 1, k - m, k + m]) if (A[q] && !U[q]) { U[q] = 1; st.push(q); }
    }
    return [U, far, inside];
  };
  const first = bulb(128, 2); if (!first) return null;
  let B = Math.min(2, first[1] + 0.12), got = bulb(n, B); if (got && !got[2]) { B = 2; got = bulb(n, B); } if (!got || !got[2]) return null;
  const U = got[0], s = 2 * B / n, o = (0.5 - n / 2) * s, v = new Float64Array(n * n), idx = []; let mean = 0, edge = 0;
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    const k = j * n + i; if (U[k]) { idx.push(k); continue; } const x = o + i * s, y = o + j * s; v[k] = -0.5 * Math.log(x * x + y * y);
    if ((i > 0 && U[k - 1]) || (i < n - 1 && U[k + 1]) || (j > 0 && U[k - n]) || (j < n - 1 && U[k + n])) { mean += v[k]; edge++; }
  }
  if (idx.length < 50) return null; mean /= edge; for (const k of idx) v[k] = mean;
  const om = 2 / (1 + Math.sin(Math.PI / (1.3 * Math.sqrt(idx.length))));
  for (let it = 0; it < 8000; it++) { let ch = 0; for (let a = 0; a < idx.length; a++) { const k = idx[a], d = (v[k - 1] + v[k + 1] + v[k - n] + v[k + n]) / 4 - v[k]; v[k] += om * d; if (d > ch) ch = d; else if (-d > ch) ch = -d; } if (ch < 1e-9) break; }
  const k0 = (n / 2) * n + n / 2, rho = Math.exp(-(v[k0] + v[k0 - 1] + v[k0 - n] + v[k0 - n - 1]) / 4), data = new Float32Array(2 * n * n);
  for (const k of idx) {
    const i = k % n, j = (k - i) / n, x = o + i * s, y = o + j * s, vx = (v[k + 1] - v[k - 1]) / (2 * s), vy = (v[k + n] - v[k - n]) / (2 * s), a = Math.exp(v[k]);
    const R = (1 - (x * x + y * y) * a * a) / (a * Math.hypot(1 + x * vx + y * vy, y * vx - x * vy));
    data[2 * k] = rho * Math.max(R, 0.5 * s); data[2 * k + 1] = 1;
  }
  return { n: n, box: [o, 1 / s], data: data, rho: rho };
}
function slopes(x, y) {                        // the slopes of the smooth line through the places (a cubic between each two; the third derivative is one across the second and the last but one place)
  const n = x.length, h = new Float64Array(n - 1), dl = new Float64Array(n - 1), s = new Float64Array(n);
  for (let i = 0; i < n - 1; i++) { h[i] = x[i + 1] - x[i]; dl[i] = (y[i + 1] - y[i]) / h[i]; }
  if (n === 2) { s[0] = s[1] = dl[0]; return s; }
  if (n === 3) { const a = (dl[1] - dl[0]) / (x[2] - x[0]); s[0] = dl[0] - a * h[0]; s[1] = dl[0] + a * h[0]; s[2] = dl[1] + a * h[1]; return s; }      // (a parabola through the three)
  const lo = new Float64Array(n), di = new Float64Array(n), up = new Float64Array(n), b = new Float64Array(n);
  for (let i = 1; i < n - 1; i++) { lo[i] = h[i]; di[i] = 2 * (h[i - 1] + h[i]); up[i] = h[i - 1]; b[i] = 3 * (h[i] * dl[i - 1] + h[i - 1] * dl[i]); }
  let d = x[2] - x[0]; di[0] = h[1]; up[0] = d; b[0] = ((h[0] + 2 * d) * h[1] * dl[0] + h[0] * h[0] * dl[1]) / d;
  d = x[n - 1] - x[n - 3]; di[n - 1] = h[n - 3]; lo[n - 1] = d; b[n - 1] = (h[n - 2] * h[n - 2] * dl[n - 3] + (2 * d + h[n - 2]) * h[n - 3] * dl[n - 2]) / d;
  for (let i = 1; i < n; i++) { const m = lo[i] / di[i - 1]; di[i] -= m * up[i - 1]; b[i] -= m * b[i - 1]; }
  s[n - 1] = b[n - 1] / di[n - 1]; for (let i = n - 2; i >= 0; i--) s[i] = (b[i] - up[i] * s[i + 1]) / di[i];
  return s;
}
function flat(z) { const o = new Array(2 * z.length); for (let i = 0; i < z.length; i++) { o[2 * i] = z[i][0]; o[2 * i + 1] = z[i][1]; } return o; }
function parse(text) {
  let t = String(text).trim().toLowerCase().replace(/\u2212/g, "-").replace(/\s+/g, " ").replace(/^c\s*=\s*/, ""); if (!t) return null;
  const num = "[+-]?(?:\\d+\\.?\\d*|\\.\\d+)(?:e[+-]?\\d+)?"; let m;
  if ((m = t.match(new RegExp("^(" + num + ")\\s*[, ]\\s*(" + num + ")$")))) return [parseFloat(m[1]), parseFloat(m[2])];
  t = t.replace(/ /g, "").replace(/\*/g, "");
  if ((m = t.match(new RegExp("^(" + num + ")$")))) return [parseFloat(m[1]), 0];
  if ((m = t.match(new RegExp("^(" + num + ")?([+-]?)(" + "(?:\\d+\\.?\\d*|\\.\\d+)(?:e[+-]?\\d+)?" + ")?[ij]$")))) {
    if (m[1] !== undefined && m[2] === "" ) { if (m[3] !== undefined) return null; return [0, parseFloat(m[1])]; }      // "0.3i"
    const b = (m[3] === undefined ? 1 : parseFloat(m[3])) * (m[2] === "-" ? -1 : 1); return [m[1] === undefined ? 0 : parseFloat(m[1]), b];
  }
  return null;
}
// Version 7: where c has a twist the lines are those of its partner (d.c), d.cw are the c's of its family and d.ct is c itself. lines(c) are the lines of c itself (the rules before).
function derive(c) {
  const F = family(c); if (!F) return lines(c);
  const r = lines(F[(FAMILY_N - 1) / 2]), g = v => String(parseFloat(v.toPrecision(8)));
  r.rt.ct = c; r.rt.cw = flat(F); r.facts.partner = r.facts.c; r.facts.c = g(c[0]) + (c[1] >= 0 ? " + " : " - ") + g(Math.abs(c[1])) + "i"; r.facts.own = period(c); return r;
}
function lines(c) {
  const F = make(c), p = F.period(), g = v => String(parseFloat(v.toPrecision(8))), name = g(c[0]) + (c[1] >= 0 ? " + " : " - ") + g(Math.abs(c[1])) + "i";
  if (p <= 1)                                  // one bulb alone, or no cycle (the path of 0 leaves, or settles on none of at most 64 points): no lines, no quarter (formula.LONE)
    return { ok: true, rt: { c: c, e: [1, 0], q: 1, hasL: false, hasA: false, L: 0, A: 0, bent: false, piece: false, open: [0, 0], turn: 0, side: -1, lone: true },
      facts: { c: name, e: "0.00", L: "inf", A: "inf", q: 1, period: p, bent: "is straight" } };
  const e = F.spineDir(), [L, A, q] = F.measures(), piece = F.usesPiece(), Ch = piece ? F.lineChart() : F.chart(), op = piece || !Ch ? F.opening() : [0, 0], r = F.root(), S = F.spine();
  const d = { c: c, e: e, q: q, hasL: isFinite(L), hasA: isFinite(A), L: isFinite(L) ? L : 0, A: isFinite(A) ? A : 0, bent: !!Ch, piece: piece, open: op, turn: 0 };      // (the row's own picture has the real line across: so has the solid)
  if (piece || !Ch) { const T = F.openTable(); d.openA = T[0]; d.openB = T[1]; d.openK = OPEN_N / OPEN_R; }
  d.side = -1;
  if (Ch) { const sp = new Float32Array(2 * Ch.n); for (let i = 0; i < Ch.n; i++) { sp[2 * i] = Ch.X[i]; sp[2 * i + 1] = Ch.Y[i]; } d.n = Ch.n; d.half = Ch.half; d.long = Ch.long; d.reach = piece ? PIECE_LIM : L + (isFinite(A) ? A : L); d.spine = sp; }
  if (piece) { const Pt = F.partings(), a0 = Ch.at(0); d.lim = PIECE_LIM; d.same = SAME; d.part = [flat(Pt[0][1]), flat(Pt[0][2]), flat(Pt[1][1]), flat(Pt[1][2])]; d.arm0 = [a0[0][0], a0[0][1], a0[1][0], a0[1][1]]; }
  let bent = "is straight";
  if (S) { let far = 0; for (const z of S[0]) far = Math.max(far, Math.abs(im(z, e))); bent = "is bent: it lies up to " + far.toFixed(3) + " off that direction, and the root is " + abs(r).toFixed(4) + " from 0"; }
  return { ok: true, rt: d, facts: { c: name, e: (Math.atan2(e[1], e[0]) * 180 / Math.PI).toFixed(2), L: isFinite(L) ? L.toFixed(4) : "inf", A: isFinite(A) ? A.toFixed(4) : "inf", q: q, period: p, bent: bent } };
}
function all(c) {                              // the numbers in between (formula_page.py --check)
  const F = make(c), p = F.period(), o = { period: p }; if (p === 0) return o;
  o.root = F.root(); o.e = F.spineDir(); o.meet = p > 1 ? F.meet() : 1; o.measures = F.measures().map(v => (isFinite(v) ? v : null)); o.arm = p > 1 ? F.armPlace() : null;
  const S = F.spine(); o.spine = S ? flat(S[0]) : null; const Ch = p > 1 ? F.lineChart() : null; o.chart = Ch ? { n: Ch.n, half: Ch.half, z: Array.from(Ch.X).map((x, i) => [x, Ch.Y[i]]) } : null;
  o.open = F.opening(); o.openT = F.openTable(); o.piece = F.usesPiece(); const Pt = p > 1 ? F.partings() : null; o.part = Pt ? [flat(Pt[0][1]), flat(Pt[0][2]), flat(Pt[1][1]), flat(Pt[1][2])] : null; o.angle = F.angle();
  return o;
}
return { parse: parse, derive: derive, lines: lines, family: family, partner: partner, multiplier: multiplier, period: period, all: all, make: make, dome: dome };
})();
if (typeof module !== "undefined") module.exports = FC;
