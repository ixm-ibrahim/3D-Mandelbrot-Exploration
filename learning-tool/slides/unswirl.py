# -*- coding: utf-8 -*-
"""unswirl.py : THE WARP THAT TAKES A FRACTAL'S SWIRL OUT (tried beside formula.py's version 7).

A c whose cycle has a multiplier m that is not real has a swirl: every bulb leans the same way round. Its PARTNER
(formula.partner) is the c of the same bulb of the Mandelbrot set whose multiplier is Re m: no swirl. The two flat
fractals are one fractal warped: there is one map W of the whole plane, one place to one place, that carries the
partner's flat formula onto c's,

        W(z*z + c0) = W(z)*W(z) + c        for every z,

so it carries the partner's fractal onto c's, bulb onto bulb. This file finds its inverse (from c's plane back to the
partner's) and stands the partner's solid, warped, over c's flat fractal:

        a point (z, h) is kept by c   where   (W^-1(z), h) is kept by the partner (formula.py, version 6).

HOW THE WARP IS FOUND. c is walked to its partner through the c's whose multiplier is Re m + i t Im m (path), in
small steps, and each step is the warp between two neighbouring c's, a and b (step):
    outside the fractal   a point is followed forward under a until it is far from 0. Far out the two formulas are
                          the same but for a shift, (ca - cb) / 2z. From there it is taken back under b, as many
                          steps as it was followed, each time to the one of the two places that lies beside the place
                          the point had under a.
    inside it             a point is followed forward under a until it lies beside the cycle. There one round is a
                          plain scaling and turning by the multiplier, of the number u that says where the point lies
                          beside the cycle (0 itself has u = 1). The warp there is u -> u |u|^beta, with beta such
                          that scaling by a's multiplier becomes scaling by b's:  beta = log(mb / ma) / log |ma|.
                          From there it is taken back under b in the same way.
This is the one warp that is angle-true outside the fractal and stretches every small circle inside it by one and
the same ratio (dilatation), the least any such warp can.

WHAT IT COSTS. That ratio is K = (1 + k) / (1 - k), k = |beta| / |2 + beta| for the whole walk: Twisted 16.0,
-0.08+0.70i 4.1, -0.9+0.1i 3.1. And the warp winds without end round the cycle and round every place that comes to
the cycle: no number of pictures of it is exact there.

MEASURED (Twisted, c = 0.255 + 0.555i; the partner 0.27912 + 0.52731i).
    the warp        6000 places: W^-1(z*z + c) and W^-1(z)^2 + c0 differ by 3e-9 at most; a place inside c's fractal
                    lands inside the partner's and one outside lands outside, all 6000; a place is moved 0.27 at
                    most. The warped flat page against c's own flat fractal: 0 of 90,000 places differ.
    the solid       the cells fit as the partner's do under version 6 (formula.seams): 0.012, the worst wall 0.050
                    (version 7, on the partner's walls: 0.030 and 0.093; version 6, on c's own: 0.100 and 0.486). Nothing is torn.
    its look        beside the cycle the warp takes the number u to u |u|^beta, beta = 10.5 - 7.1i: a place 0.8 of
                    the way out of a bulb lands 0.08 of the way out of the partner's, and one 0.95 of the way out
                    0.55. So nearly all of a bulb's floor is given the height of the partner's bulb at its top, and
                    the partner's flank falls in the last twentieth: a flat top and a cliff, fluted by the places
                    that come to the cycle. The heights are the partner's, whose bulbs are fat (multiplier 0.095)
                    where Twisted's are thin (0.816): terraces as high as they are wide.

THE PARTNER IS A CHOICE (path, to). Any c of the same bulb with a real multiplier has no swirl. To the multiplier of
c's own size (to = |m|: 0.2558 + 0.5057i for Twisted) the warp only turns, u -> u |u|^(-7.1i), and keeps how far out
of its bulb a place lies; it stretches a small circle 52.8 to 1, the bulbs come out as blades wound round the
cycle's points, and their sides as shredded walls. The least stretch over all real multipliers is 14.3 to 1.

NOT DONE. The height could be scaled by how much the warp scales the plane at the place; that scale goes to 0 and to
infinity at the cycle and at every place that comes to it (spikes), so the height is left as it is.

THE PAGE (formula_page.warp, formula_rt.js) holds W^-1 for Twisted as a table of 400 places a side and reads it as
Warp does when called: followed forward up to 48 steps, read, taken back."""
import math, cmath, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import formula as FM


class Bulb:
    """what the warp needs of one c: p, the cycle's point in the middle bulb (alpha), its multiplier (m), where 0 lies
    beside the cycle (k: Koenigs' number of 0) and the second term of that number (a2)"""
    def __init__(self, c, p):
        c = complex(c); self.c = c; self.p = p; z = 0j
        for _ in range(p * 3000): z = z * z + c                        # (times that are multiples of p: the point of the cycle in the bulb that holds 0)
        for _ in range(60):
            F, m, Fc, Fz, mc, ddz = FM._round_c(c, z, p)
            if abs(F) < 1e-15 or Fz == 0: break
            z -= F / Fz
        F, m, Fc, Fz, mc, ddz = FM._round_c(c, z, p); self.alpha = z; self.m = m; self.a2 = (ddz / 2) / (m - m * m)
        w = 0j; J = 0
        while abs(w - z) > 1e-5 and J < 200000:
            for _ in range(p): w = w * w + c
            J += 1
        d = w - z; self.k = (d + self.a2 * d * d) / m ** J


def path(c, steps=32, to=None):
    """the c's from c to its partner -> [Bulb]. to None: formula.partner (the multiplier Re m), the multiplier's
    angle changed by equal parts along the straight line to it. to a real number: the c of the same bulb whose
    multiplier is that number; the multiplier's angle and the logarithm of its size are changed by equal parts
    (to = |m|: the size stays and the multiplier is only turned)."""
    c = complex(c); p = FM.period(c); m, z = FM.multiplier(c); th = cmath.phase(complex(abs(m.real), m.imag)); out = [Bulb(c, p)]; c2 = c
    if to is not None: l0 = cmath.log(m); l1 = complex(math.log(abs(to)), 0.0 if to > 0 else math.copysign(math.pi, l0.imag))
    for j in range(1, steps + 1):
        t = math.tan(th * (1 - j / steps)) * abs(m.real) / m.imag if j < steps else 0.0; target = complex(m.real, t * m.imag)
        if to is not None: target = cmath.exp(l0 + (l1 - l0) * j / steps) if j < steps else complex(to)
        for _ in range(60):
            F, mm, Fc, Fz, mc, mz = FM._round_c(c2, z, p); G = mm - target; det = Fc * mz - Fz * mc
            if det == 0: break
            c2 -= (F * mz - Fz * G) / det; z -= (Fc * G - mc * F) / det
            if abs(F) + abs(G) < 1e-14: break
        out.append(Bulb(c2, p))
    return out


def dilatation(c, to=None):
    """by how much the whole warp stretches a small circle inside the fractal (the long over the short axis)"""
    m, _z = FM.multiplier(c); to = m.real if to is None else to; b = cmath.log(to / m) / math.log(abs(m)); k = abs(b) / abs(2 + b); return (1 + k) / (1 - k)


def step(A, B, Z, K=700, R=1e3, d0=1e-4):
    """the warp from the plane of A.c to the plane of B.c (two c's close to each other) -> the places of Z in B's plane
    (nan: the point neither leaves nor comes beside the cycle in K steps: it lies too near the fractal's edge)"""
    ca, cb = A.c, B.c; Z = np.asarray(Z, complex).ravel(); n = Z.size; traj = np.empty((K + 1, n), complex); traj[0] = Z
    kind = np.zeros(n, np.int8); at = np.zeros(n, np.int32); z = Z.copy(); live = np.nonzero(np.isfinite(Z.real) & np.isfinite(Z.imag))[0]
    for k in range(1, K + 1):
        zz = z[live]; zz = zz * zz + ca; z[live] = zz; traj[k, live] = zz
        out = np.abs(zz) > R; inn = np.abs(zz - A.alpha) < d0
        if out.any(): i = live[out]; kind[i] = 1; at[i] = k
        if inn.any(): i = live[inn]; kind[i] = 2; at[i] = k
        live = live[~(out | inn)]
        if live.size == 0: break
    W = np.full(n, np.nan + 0j)
    e = np.nonzero(kind == 1)[0]
    if e.size: ze = traj[at[e], e]; W[e] = ze + (ca - cb) / (2 * ze)
    i = np.nonzero(kind == 2)[0]
    if i.size:
        d = traj[at[i], i] - A.alpha; u = (d + A.a2 * d * d) / A.k; beta = cmath.log(B.m / A.m) / math.log(abs(A.m))
        r = np.maximum(np.abs(u), 1e-300); s = B.k * u * np.exp(beta * np.log(r)); W[i] = B.alpha + s - B.a2 * s * s
    for k in range(int(at.max()) - 1, -1, -1):
        mk = np.nonzero(at > k)[0]; r = np.sqrt(W[mk] - cb); ref = traj[k, mk]; W[mk] = np.where(r.real * ref.real + r.imag * ref.imag >= 0, r, -r)
    return W


def back(c, Z, steps=32, K=700, batch=20000, P=None, show=False, to=None):
    """W^-1: the places of c's plane taken to the partner's plane (nan: too near the fractal's edge to be followed)"""
    P = path(c, steps, to) if P is None else P; Z = np.asarray(Z, complex); out = np.empty(Z.size, complex); flat = Z.ravel()
    for a in range(0, flat.size, batch):
        w = flat[a:a + batch]
        for j in range(len(P) - 1): w = step(P[j], P[j + 1], w, K=K)
        out[a:a + batch] = w
        if show: print('  %d of %d' % (min(a + batch, flat.size), flat.size), flush=True)
    return out.reshape(Z.shape)


def _work(args):
    c, Z, steps, K, to = args; return back(c, Z, steps=steps, K=K, to=to)


def table(c, box, n, steps=32, K=700, procs=4, to=None):
    """W^-1 on a grid of c's plane -> (xs, ys, T): T[j, i] the partner's place of xs[i] + i ys[j]. box: x0, x1, y0,
    y1; n: places along x. Places too near the fractal's edge to be followed are given their nearest followed
    neighbour's shift."""
    import multiprocessing as mp
    from scipy import ndimage
    x0, x1, y0, y1 = box; ny = max(2, int(round(n * (y1 - y0) / (x1 - x0)))); xs = np.linspace(x0, x1, n); ys = np.linspace(y0, y1, ny); X, Y = np.meshgrid(xs, ys); Z = (X + 1j * Y)
    rows = np.array_split(np.arange(ny), max(1, procs * 6))
    with mp.Pool(procs) as pool: parts = pool.map(_work, [(c, Z[r], steps, K, to) for r in rows])
    T = np.concatenate(parts, 0); bad = ~np.isfinite(T.real) | ~np.isfinite(T.imag)
    if bad.any():
        idx = ndimage.distance_transform_edt(bad, return_distances=False, return_indices=True); D = (T - Z); D = D[idx[0], idx[1]]; T = np.where(bad, Z + D, T)
    return xs, ys, T, bad


class Warp:
    """W^-1 read from a table (table), for a place between the table's places.

    read(X, Y): between the places by straight lines. The warp winds ever finer toward the fractal's edge, so this
    smooths it there: of Twisted's flat fractal a table of 400 places a side gets 7.6 places in 100 wrong, one of
    1600 still 3.5.

    Called (with c given): the place is followed forward under c, up to FWD steps, to where a table reads true,
    read there, and taken back under the partner as many steps, each time to the one of the two places that lies
    beside what the table says of the place the point had (W^-1(z*z + c) = W^-1(z)^2 + c0). Where to read:
        a path that leaves (|z| > 4)    at its last place, by the shift far out, (c - c0) / 2z;
        a path that stays               at the place before which it was stretched most (the product of |2z| so
                                        far: taking a place back shrinks a fault by that much), by straight lines.
    Of Twisted's flat fractal this gets 2 places in 97,301 wrong with a table of 400 places a side (step 0.0034)."""
    FWD = 48
    def __init__(self, xs, ys, T, c=None, c0=None):
        self.xs, self.ys, self.D, self.c = xs, ys, T - (xs[None, :] + 1j * ys[:, None]), c; self.c0 = c0 if c0 is not None else None if c is None else FM.partner(c)
    def inside(self, x, y): xs, ys = self.xs, self.ys; return (x >= xs[0]) & (x <= xs[-1]) & (y >= ys[0]) & (y <= ys[-1])
    def read(self, X, Y):
        xs, ys, D = self.xs, self.ys, self.D; X = np.asarray(X, float); Y = np.asarray(Y, float)
        fx = np.clip((X - xs[0]) / (xs[1] - xs[0]), 0, len(xs) - 1.000001); fy = np.clip((Y - ys[0]) / (ys[1] - ys[0]), 0, len(ys) - 1.000001)
        i = fx.astype(int); j = fy.astype(int); a = fx - i; b = fy - j
        d = (D[j, i] * (1 - a) + D[j, i + 1] * a) * (1 - b) + (D[j + 1, i] * (1 - a) + D[j + 1, i + 1] * a) * b
        d = np.where(self.inside(X, Y), d, 0); return X + d.real, Y + d.imag
    def beside(self, z):
        """what the table says of a place, roughly: its nearest place's shift (outside the table: the shift far out)"""
        xs, ys = self.xs, self.ys; i = np.clip(np.rint((z.real - xs[0]) / (xs[1] - xs[0])).astype(int), 0, len(xs) - 1); j = np.clip(np.rint((z.imag - ys[0]) / (ys[1] - ys[0])).astype(int), 0, len(ys) - 1)
        return z + np.where(self.inside(z.real, z.imag), self.D[j, i], (self.c - self.c0) / (2 * np.where(z == 0, 1, z)))
    def __call__(self, X, Y):
        if self.c is None: return self.read(X, Y)
        c, c0, N = self.c, self.c0, self.FWD; X = np.asarray(X, float); Y = np.asarray(Y, float); z = (X + 1j * Y).ravel(); m = z.size
        traj = np.empty((N + 1, m), complex); traj[0] = z; live = np.ones(m, bool); left = np.zeros(m, bool); last = np.zeros(m, int)
        lg = np.zeros(m); best = np.where(self.inside(z.real, z.imag), 0.0, -np.inf); at = np.zeros(m, int)
        for k in range(N):
            zk = traj[k]; lg = lg + np.log(np.maximum(2 * np.abs(zk), 1e-30)); zn = np.where(live, zk * zk + c, zk); traj[k + 1] = zn
            gone = live & (zn.real ** 2 + zn.imag ** 2 > 16.0); left |= gone; last = np.where(live, k + 1, last); live &= ~gone
            better = live & self.inside(zn.real, zn.imag) & (lg > best); best = np.where(better, lg, best); at = np.where(better, k + 1, at)
        at = np.where(left, last, at); za = traj[at, np.arange(m)]; rx, ry = self.read(za.real, za.imag)
        w = np.where(left, za + (c - c0) / (2 * np.where(za == 0, 1, za)), rx + 1j * ry)
        for k in range(N - 1, -1, -1):
            r = np.sqrt(w - c0); ref = self.beside(traj[k]); r = np.where(r.real * ref.real + r.imag * ref.imag >= 0, r, -r); w = np.where(at > k, r, w)
        w = w.reshape(X.shape); return w.real, w.imag


def kept(c, wp, X, Y, H, rounds=FM.ROUNDS):
    """the partner's solid (version 6), warped: the same warp of the flat place at every height. wp: a Warp of c"""
    c0 = wp.c0 if getattr(wp, 'c0', None) is not None else FM.partner(c); x, y = wp(X, Y); was = (FM.STEP, FM.TOP, FM.FAMILY); FM.version(6)
    try: return FM.kept(c0, x, y, H, rounds=rounds)
    finally: FM.version(7) if was[2] else None
