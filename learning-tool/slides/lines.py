# -*- coding: utf-8 -*-
"""lines.py : every body's own line, for the three fractals of base.py. Part C's slides stand on it.

A flat fractal of z*z + c whose c has a cycle of bodies is made of bodies that hang on one another at pinch points.
Each body has a line of its own: through its middle, from the point where it hangs on its parent (its root) to the
point opposite. The 2D formula lays each line onto another one, and the lines of the bodies of the cycle onto each
other in turn. For the Basilica the lines of the big bodies make up the x-axis; for the Rabbit and Twisted they bend.

The slides call a body a bulb and its own line its BULB SPINE. In the words of the literature: where the cycle pulls
straight in (the Basilica, the Rabbit) a line is the body's two internal rays of angle 0 (to the root) and 1/2 (to
the point opposite), joined at the middle: a regulated arc; an arm (step 3) is the internal ray of angle 0.

The lines are found from the 2D formula alone, the way the page of the formulas finds them (its file 09-lines.js;
this is that file's lnCycle, lnRoot, lnBack and lnCurves, line for line where it matters):

  1. The cycle the path of 0 settles on, and of its points the one in the body that holds 0 (cycle).
  2. That body's root: the one point of its edge that the cycle's own number of iterations brings back to itself
     (root, by Newton's method from starts round the body).
  3. An arm in each body of the cycle, from its root to its middle: a straight stretch, taken back through the
     formula until it stops changing. A step back pushes every point away from the middle, so the far end is put
     back on the middle each time.
  4. The middle body's line is its arm and the arm's mirror image through 0. Every step back from a line gives the
     lines of the two bodies that land on its body. The body that holds c is the one body the formula lays two
     bodies onto at once, so its line is not taken back: that would lay a second line across the middle body.

Step 3 needs a cycle that pulls straight in (the Basilica's and the Rabbit's pull is 0: their middles are 0 itself).
Twisted's cycle pulls in while it rotates (by 83 degrees at every round), so no line through its middle body is laid
onto itself, and the body is too bent for a straight stretch to stay inside it. Its middle body's line is found from
the body's shape instead (warm_arm): hold the body's edge cold and warm the body at 0; the arm is the way from the
root to 0 that always goes straight up the warmth. For the Basilica and the Rabbit that way is the arm of step 3
(python lines.py --check measures how far the two are apart on the Rabbit), so this is one rule for the three.
Close to the root, where the body is thinner than the grid can tell, the arm is carried on by the formula itself:
its last stretch, taken back again and again by the cycle's number of iterations, runs into the root as the body does.

THE ARM ACROSS (slide 5 of part C). One round of the formula (as many iterations as the cycle has bodies) lays the
middle body onto itself twice over and takes the middle, 0, to one point v: 0 itself for the Basilica and the
Rabbit, another point of the body for Twisted. So a line from a point q of the body's edge to v, taken back once
round the cycle (round_back: a step back for each body of the cycle, the last one into the middle body), gives two
lines that meet at 0; their other ends are the two points of the edge that one round takes to q. The line from the
far end to v gives the arm, whose ends are the roots of the two bulbs over and under the middle (the 90 bulbs);
the lines from those two roots to v give the lines to the 45 bulbs; the line from the root to v gives the spine.
Where v is 0 the line from the far end to v is the far half of the spine. For Twisted it is read from the body's
shape as its spine was (warm_way: straight up the warmth, the body warmed at v).

    import lines as L
    T = L.lines(k)                 # the lines of fractal k (0 Basilica, 1 Rabbit, 3 Twisted), kept in cache\\lines_<k>.npz
    T['period']                    # how many bodies the cycle has
    T['middles'], T['roots']       # the cycle's points (the first in the body that holds 0) and the roots of their bodies
    for ln in T['lines']:          # each line: a dict
        ln['z']                    #   its places, a row of complex numbers from one end to the other, evenly apart
        ln['level']                #   how many steps back from the middle body's line (0: that line itself)
        ln['body']                 #   which body of the cycle it belongs to (0 the one that holds 0), or -1
        ln['wide']                 #   the body's half-width along the line: how far one can go square to the line,
                                   #   on the nearer side, before leaving the flat fractal (0 at both ends)
        ln['long']                 #   its length
    L.along(ln, s)                 # the place at the length s along a line, and the line's direction there
    L.nearest(T, z, levels=None)   # for flat places z: the number of the nearest line, the length along it, the
                                   # distance from it with its sign (left of the line's direction: +)
    L.round_back(c, cyc, lam)      # a line that ends at v, taken back once round the cycle: [[line], ..., [line, its mirror image]]
    L.warm_way(c, q, at)           # from the edge's point q straight up the warmth to `at` (the body warmed there)

python lines.py draws looks\\lines_<k>.png (the plate from straight above with the lines on it) and prints the
numbers of each fractal's lines. python lines.py --check compares the two ways of finding the middle body's arm.
"""
import os, sys, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B

PTS = 96                 # places on an arm while it is taken back
DEPTH = 9                # steps back from the middle body's line
STEP = 0.004             # places on a finished line are about this far apart
SHORT = 0.012            # a line shorter than this is left out
BAIL = 16.0


def _f(z, c): return z * z + c


def cycle(c):
    """the cycle the path of 0 settles on: its length p and its points m (m[0] in the body that holds 0); None when
    the path leaves or has not settled on a cycle of at most 64 points"""
    z = 0j
    N = 6000
    for _ in range(N):
        z = _f(z, c)
        if abs(z) > 4: return None
    z0 = z; p = 0
    for k in range(1, 65):
        z = _f(z, c)
        if abs(z - z0) < 1e-10: p = k; break
    if not p: return None
    for _ in range((p - (N + p) % p) % p): z = _f(z, c)
    m = []
    for _ in range(p): m.append(z); z = _f(z, c)
    # m[0] must be the point in the body that holds 0: the one the path of 0 comes to at the cycle's own beat
    w = 0j
    for _ in range(p * 400): w = _f(w, c)
    j = int(np.argmin([abs(w - q) for q in m]))
    m = m[j:] + m[:j]
    d = 1 + 0j
    for q in m: d *= 2 * q
    return {'p': p, 'm': m, 'pull': abs(d), 'mult': d}


def _still(z, c, n=150):
    for _ in range(n):
        z = _f(z, c)
        if abs(z) > 4: return False
    return True


ON_PART = None           # while the lines of a fractal are found: told how far the finding has come (0 to 1)
GRID = 1.0 / 1000        # the middle body's own grid: one place is this wide
NECK = 10                # a root lies within this many grid places of its body
_bodies = {}


def body(c):
    """the middle body (the body that holds 0) on a grid of its own: {'x0', 'y0', 'h', 'ins' [down, across] (True in
    the body), 'far' (how far every place is from the body's edge, in units)}. y grows upward; row 0 is the lowest."""
    key = complex(c)
    if key in _bodies: return _bodies[key]
    from scipy import ndimage as ndi
    R = 1.3; h = GRID; n = int(round(2 * R / h)) + 1; g = -R + h * np.arange(n)
    # only the places that are still in are carried on (the same places stay as when all of them are)
    z = (g[None, :] + 1j * g[:, None]).ravel(); at = np.arange(z.size)
    for i in range(300):
        z = z * z + c; keep = np.abs(z) <= 2.0
        if not keep.all(): z = z[keep]; at = at[keep]
        if ON_PART and i % 15 == 14: ON_PART(0.5 * (i + 1) / 300.0)
    ins = np.zeros(n * n, bool); ins[at] = True; ins = ins.reshape(n, n)
    del z, at
    er = ndi.binary_erosion(ins, structure=np.ones((3, 3), bool))            # the bodies come apart at their pinch points
    lab, _n = ndi.label(er); i0 = int(round(R / h)); me = lab[i0, i0]
    if not me: raise SystemExit('0 is not inside a body of the flat fractal of c = %r' % (c,))
    idx = ndi.distance_transform_edt(lab == 0, return_distances=False, return_indices=True)
    mine = ins & (lab[idx[0], idx[1]] == me); del idx, lab
    ys, xs = np.nonzero(mine); pad = 6
    r0, r1, c0, c1 = max(ys.min() - pad, 0), min(ys.max() + pad + 1, n), max(xs.min() - pad, 0), min(xs.max() + pad + 1, n)
    mine = mine[r0:r1, c0:c1]
    Bd = {'x0': g[c0], 'y0': g[r0], 'h': h, 'ins': mine, 'far': ndi.distance_transform_edt(mine) * h}
    _bodies[key] = Bd; return Bd


def _cell(Bd, z):
    """(across, down) of the flat place z on the body's grid, not rounded"""
    return (np.real(z) - Bd['x0']) / Bd['h'], (np.imag(z) - Bd['y0']) / Bd['h']


def root(c, cyc):
    """the root of the body that holds 0: the point of its edge that p iterations bring back to itself and that
    pushes away. Found by Newton's method from starts round the body; of what is found, the points on the body's
    edge are kept, and of those the one nearest the body's middle."""
    p = cyc['p']; a = cyc['m'][0]; Bd = body(c)
    size = max(float(Bd['far'].max()), 0.01)
    found = []
    for rad in (0.5, 0.8, 1.1, 1.5, 2.2, 3.0):
        for j in range(16):
            z = a + rad * size * complex(math.cos(j * math.pi / 8 + rad), math.sin(j * math.pi / 8 + rad)); ok = False; d = 1 + 0j
            for _ in range(60):
                u = z; d = 1 + 0j
                for _k in range(p):
                    d = 2 * u * d; u = _f(u, c)
                    if abs(u) > 1e6: break
                g = u - z; hh = d - 1
                if not (abs(hh) > 1e-15) or not np.isfinite(abs(g)): break
                st = g / hh; z = z - st
                if abs(st) < 1e-13: ok = True; break
            if not ok or abs(d) <= 1.0001 or abs(z - a) < 1e-7: continue
            if not any(abs(f - z) < 1e-7 for f in found): found.append(z)

    def on_edge(r):
        # beside the body and not deep inside it. A body's neck at its root can be thinner than the grid for a few
        # places (Twisted's is, for 5 of them), so "beside" is within NECK grid places.
        x, y = _cell(Bd, r); ix, iy = int(round(x)), int(round(y)); H, W = Bd['ins'].shape; e = NECK
        if not (0 <= ix < W and 0 <= iy < H): return False
        return bool(Bd['ins'][max(iy - e, 0):iy + e + 1, max(ix - e, 0):ix + e + 1].any()) and Bd['far'][iy, ix] <= 2.5 * Bd['h']
    good = sorted((f for f in found if on_edge(f)), key=lambda f: abs(f - a))
    return good[0] if good else None


def length(z):
    return float(np.abs(np.diff(z)).sum())


def resample(z, m):
    """m places evenly apart along the curve z"""
    s = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(z)))])
    t = np.linspace(0.0, s[-1], m)
    return np.interp(t, s, z.real) + 1j * np.interp(t, s, z.imag)


def back(z, c, anchor=None, at=0):
    """one step back along a curve, with no jump: the square root of (curve - c), its sign carried on from place to
    place. With an anchor, the whole is given the sign that puts its place number `at` nearer the anchor."""
    w = np.sqrt(np.asarray(z, complex) - c)
    for i in range(1, len(w)):
        if abs(w[i] - w[i - 1]) > abs(w[i] + w[i - 1]): w[i] = -w[i]
    if anchor is not None and abs(w[at] - anchor) > abs(w[at] + anchor): w = -w
    return w


def gap(z, q):
    """how near the curve z comes to the place q"""
    a = z[:-1]; b = z[1:] - a; l2 = np.abs(b) ** 2
    t = np.where(l2 > 0, np.clip(((q - a) * np.conj(b)).real / np.maximum(l2, 1e-300), 0, 1), 0)
    return float(np.abs(q - a - t * b).min())


def _warmth(Bd, at=0j):
    """the warmth of the body when its edge is held cold and it is warmed at the place `at` (0 unless given): a grid
    like Bd['ins'], 0 outside"""
    from scipy import sparse
    from scipy.sparse.linalg import spsolve
    ins = Bd['ins']; H, W = ins.shape; num = -np.ones(ins.shape, np.int64); n = int(ins.sum()); num[ins] = np.arange(n)
    rows = [np.arange(n)]; cols = [np.arange(n)]; vals = [np.full(n, 4.0)]
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        nb = np.roll(num, (-dy, -dx), axis=(0, 1)); ok = ins & (nb >= 0)       # the grid has a free margin, so nothing wraps round
        rows.append(num[ok]); cols.append(nb[ok]); vals.append(np.full(int(ok.sum()), -1.0))
    A = sparse.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    x, y = _cell(Bd, at); b = np.zeros(n); b[num[int(round(y)), int(round(x))]] = 1.0
    G = np.zeros(ins.shape); G[ins] = spsolve(A.tocsc(), b)
    return G


def warm_arm(c, cyc, r):
    """the middle body's arm from its root r to 0, found from the body's shape: the way that goes straight up the
    warmth (see the head of this file). A row of places, the first the root, the last 0."""
    from scipy import ndimage as ndi
    Bd = body(c); h = Bd['h']; G = _warmth(Bd); gy, gx = np.gradient(G); p = cyc['p']
    # where the walk begins: in the middle of the body's neck, as near the root as the grid tells the neck's two sides apart
    ys, xs = np.nonzero(Bd['ins']); zz = Bd['x0'] + xs * h + 1j * (Bd['y0'] + ys * h); dist = np.abs(zz - r); far = Bd['far'][ys, xs]
    start = None
    for rad in np.arange(0.006, 0.4, 0.002):
        ring = (dist > 0.9 * rad) & (dist < 1.1 * rad)
        if ring.any() and far[ring].max() >= 5 * h: start = zz[ring][int(np.argmax(far[ring]))]; break
    if start is None: raise SystemExit('the neck of the middle body at its root is not found on the grid')

    def slope(z):
        x, y = _cell(Bd, z)
        return complex(ndi.map_coordinates(gx, [[y], [x]], order=1)[0], ndi.map_coordinates(gy, [[y], [x]], order=1)[0])
    walk = [start]; z = start; ds = 0.5 * h
    for _ in range(int(8.0 / ds)):
        g1 = slope(z)
        if abs(g1) == 0: break
        g2 = slope(z + 0.5 * ds * g1 / abs(g1))
        if abs(g2) == 0: g2 = g1
        z = z + ds * g2 / abs(g2); walk.append(z)
        if abs(z) < 6 * h: break
    else: raise SystemExit('the way up the warmth does not reach the middle of the body')
    walk.append(0j); walk = np.array(walk)

    # from the walk's beginning on to the root: the formula carries the last stretch on
    def step_in(z):                        # p steps back that stay beside the root
        for _k in range(p):
            w = np.sqrt(z - c); z = np.where(np.abs(w - r) <= np.abs(w + r), w, -w)
        return z
    out = _f_times(start, c, p)            # where p iterations put the walk's beginning: farther out along the body
    i = int(np.argmin(np.abs(walk - out))); tail = []
    if 3 <= i < len(walk) - 3 and abs(walk[i] - out) < 0.35 * abs(out - start):
        piece = walk[:i + 1].copy()
        bend = np.linspace(0, 1, len(piece)) ** 2; piece = piece + bend * (out - piece[-1])       # its far end is put on that place
        seg = piece
        for _ in range(400):
            seg = step_in(seg); tail.append(seg[:-1])
            if abs(seg[0] - r) < 2e-5: break
    head = np.concatenate([[r]] + tail[::-1]) if tail else np.array([r])
    arm = np.concatenate([head, walk])
    return resample(arm, max(PTS, int(round(length(arm) / (0.5 * STEP)))))


_warm = {}


def warmth(c, at=0j):
    """the warmth of the middle body of c, warmed at the place `at`, and its slopes (down, across): kept for the
    last two places asked for"""
    key = (complex(c), complex(at))
    if key not in _warm:
        while len(_warm) >= 2: del _warm[next(iter(_warm))]
        G = _warmth(body(c), at); _warm[key] = (G,) + tuple(np.gradient(G))
    return _warm[key]


def warm_way(c, q, at=0j):
    """the way from the point q of the middle body's edge straight up the warmth to the place `at` the body is warmed
    at (warm_arm is this way from the root to 0, with its last stretch carried on by the formula). It begins in the
    middle of the body's neck, as near q as the grid tells the neck's two sides apart, and q is joined to that place
    by a straight stretch. -> a row of places, the first q, the last `at`"""
    from scipy import ndimage as ndi
    Bd = body(c); h = Bd['h']; G, gy, gx = warmth(c, at)
    ys, xs = np.nonzero(Bd['ins']); zz = Bd['x0'] + xs * h + 1j * (Bd['y0'] + ys * h); dist = np.abs(zz - q); far = Bd['far'][ys, xs]; start = None
    for rad in np.arange(0.006, 0.4, 0.002):
        ring = (dist > 0.9 * rad) & (dist < 1.1 * rad)
        if ring.any() and far[ring].max() >= 5 * h: start = zz[ring][int(np.argmax(far[ring]))]; break
    if start is None: raise ValueError('the neck of the middle body at %r is not found on the grid' % (q,))

    def slope(z):
        x, y = _cell(Bd, z)
        return complex(ndi.map_coordinates(gx, [[y], [x]], order=1)[0], ndi.map_coordinates(gy, [[y], [x]], order=1)[0])
    walk = [complex(q), start]; z = start; ds = 0.5 * h
    for _ in range(int(8.0 / ds)):
        g1 = slope(z)
        if abs(g1) == 0: break
        g2 = slope(z + 0.5 * ds * g1 / abs(g1))
        if abs(g2) == 0: g2 = g1
        z = z + ds * g2 / abs(g2); walk.append(z)
        if abs(z - at) < 6 * h: break
    else: raise ValueError('the way up the warmth from %r does not reach %r' % (q, at))
    walk.append(complex(at)); return np.array(walk)


def round_back(c, cyc, lam):
    """a line of the middle body that ends where one round of the formula (the cycle's number of iterations) takes
    0, taken back once round the cycle: one step back for each body of the cycle, always into the body of the cycle
    that the formula lays onto the one before. The last step is into the middle body, which the formula lays onto
    the next body twice over: it gives two lines, and they meet at 0.
    -> [[the line], [one step back], ..., [the two lines in the middle body]]: every line has as many places as lam,
    and the formula takes each place of a line to the same place of the line before it"""
    p = cyc['p']; pts = [0j]
    for _ in range(p): pts.append(_f(pts[-1], c))
    cur = np.array(lam, complex); cur[-1] = pts[p]; out = [[cur]]
    for j in range(1, p):
        cur = back(cur, c, pts[p - j], -1); cur[-1] = pts[p - j]; out.append([cur])
    w = back(cur, c); w[-1] = 0j; out.append([w, -w])
    return out


def _f_times(z, c, n):
    for _ in range(n): z = _f(z, c)
    return z


def formula_arm(c, cyc, r):
    """the middle body's arm from its root r to its middle, found by the formula alone: step 3 of the head of this file"""
    p = cyc['p']; m = cyc['m']; roots = [r]
    for k in range(1, p): roots.append(_f(roots[-1], c))
    arms = [np.linspace(roots[k], m[k], PTS) for k in range(p)]
    for _round in range(12 * p):
        new = []
        for k in range(p):
            w = back(arms[(k + 1) % p], c, roots[k], 0)
            cut = np.concatenate([w[:-3], [m[k]]])
            new.append(resample(cut, PTS))
        arms = new
    return arms[0]


def straight_in(cyc):
    """does the cycle pull straight in, so that the formula lays the middle body's line onto itself?"""
    d = cyc['mult']                      # a pull of next to nothing counts as 0 (the Rabbit's c is its middle to six places)
    return abs(d) < 1e-3 or (d.real > 0 and abs(d.imag) < 1e-3 * abs(d))


def curves(c, depth=DEPTH):
    """the lines for c: (period, middles, roots, [(curve, level, body)]), or a word for why there are none"""
    cyc = cycle(c)
    if cyc is None: return 'no cycle'
    r = root(c, cyc)
    if r is None: return 'no root'
    p = cyc['p']; m = cyc['m']; roots = [r]
    for k in range(1, p): roots.append(_f(roots[-1], c))
    if ON_PART: ON_PART(0.55)
    a0 = formula_arm(c, cyc, r) if straight_in(cyc) else warm_arm(c, cyc, r)
    if ON_PART: ON_PART(0.95)
    first = np.concatenate([a0, -a0[::-1][1:]])
    out = [(first, 0, 0)]; front = [(first, 0)]
    for lev in range(1, depth + 1):
        nxt = []
        for z, bd in front:
            if bd == 1 % p: continue
            w = back(z, c); before = -1 if bd < 0 else (bd + p - 1) % p
            pair = [(sign * w) for sign in (1, -1)]
            # of the two bodies that land on a body of the cycle, the one that holds the cycle's point is of the cycle
            own = int(np.argmin([gap(zz, m[before]) for zz in pair])) if before >= 0 else -1
            for j, zz in enumerate(pair):
                if length(zz) < SHORT: continue
                nxt.append((zz, before if j == own else -1))
        for zz, bd in nxt: out.append((zz, lev, bd))
        front = nxt
        if not front: break
    return p, m, roots, out


def _half_width(z, c):
    """the body's half-width at every place of the line z: how far one can go square to the line, on the nearer
    side, before leaving the flat fractal. 0 at both ends; it grows no faster than the line runs."""
    n = len(z); wide = np.zeros(n); g = length(z) / max(n - 1, 1)
    t = np.gradient(z); t = t / np.maximum(np.abs(t), 1e-300); nrm = 1j * t
    for i in range(1, n - 1):
        best = np.inf
        for side in (1, -1):
            far = 0.004
            while far < 2 and _still(z[i] + side * far * nrm[i], c): far *= 1.6
            lo, hi = (far / 1.6 if far > 0.004 else 0.0), far
            for _ in range(10):
                mid = 0.5 * (lo + hi)
                if _still(z[i] + side * mid * nrm[i], c): lo = mid
                else: hi = mid
            best = min(best, lo)
        wide[i] = best
    for i in range(1, n): wide[i] = min(wide[i], wide[i - 1] + g)
    for i in range(n - 2, -1, -1): wide[i] = min(wide[i], wide[i + 1] + g)
    return wide


_lines = {}


def own_c(k):
    """is the row k of base's table the shape where every point is its own c (mset.py)? Its lines: mlines.py"""
    return not isinstance(B.F[k]['c'], (int, float, complex))


def _sig(k):
    if own_c(k): import mlines; return mlines.sig(k)
    return '%r|%d|%d|%g|%g|%g|5' % (B.F[k]['c'], PTS, DEPTH, STEP, SHORT, GRID)


def lines(k):
    """the lines of fractal k (a dict, see the head of this file); worked out once and kept in cache\\lines_<k>.npz"""
    if k in _lines: return _lines[k]
    if own_c(k): import mlines; _lines[k] = mlines.lines(k); return _lines[k]
    path = os.path.join(B.CACHE, 'lines_%d.npz' % k); T = None
    if os.path.isfile(path):
        try:
            with np.load(path, allow_pickle=False) as Z:
                if str(Z['sig']) == _sig(k):
                    n = int(Z['n']); T = {'period': int(Z['period']), 'middles': Z['middles'], 'roots': Z['roots'], 'lines': []}
                    for i in range(n):
                        z = Z['z_%d' % i]
                        T['lines'].append({'z': z, 'level': int(Z['level'][i]), 'body': int(Z['body'][i]), 'wide': Z['w_%d' % i], 'long': length(z)})
        except Exception: T = None
    if T is None:
        got = curves(B.F[k]['c'])
        if isinstance(got, str): raise SystemExit('fractal %d has no lines: %s' % (k, got))
        p, m, roots, out = got
        T = {'period': p, 'middles': np.array(m), 'roots': np.array(roots), 'lines': []}; save = {}
        for z, lev, body in out:
            z = resample(z, max(4, int(round(length(z) / STEP)) + 1))
            # the length is that of the line as it is kept, so that a run that finds the lines and a run that reads
            # them from the cache go on from the same numbers
            T['lines'].append({'z': z, 'level': lev, 'body': body, 'wide': _half_width(z, B.F[k]['c']), 'long': length(z)})
        for i, ln in enumerate(T['lines']): save['z_%d' % i] = ln['z']; save['w_%d' % i] = ln['wide']
        os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'lines_%d.%d.part.npz' % (k, os.getpid()))
        np.savez_compressed(tmp, sig=_sig(k), n=len(T['lines']), period=p, middles=T['middles'], roots=T['roots'],
                            level=np.array([ln['level'] for ln in T['lines']]), body=np.array([ln['body'] for ln in T['lines']]), **save)
        os.replace(tmp, path)
    _lines[k] = T; return T


def along(ln, s):
    """the place at the length s along the line (0 its first end), and the line's direction there (length 1)"""
    z = ln['z']; n = len(z); g = ln['long'] / (n - 1); x = np.clip(np.asarray(s, float) / g, 0, n - 1)
    i = np.minimum(x.astype(int), n - 2); f = x - i
    return z[i] + f * (z[i + 1] - z[i]), (z[i + 1] - z[i]) / np.maximum(np.abs(z[i + 1] - z[i]), 1e-300)


def nearest(T, z, levels=None):
    """for flat places z (an array): the number of the nearest line (of the levels asked for; None: every line), the
    length along it to the nearest place, and the distance from the line with its sign (left of its direction: +)"""
    from scipy.spatial import cKDTree
    z = np.asarray(z, complex); P = []; owner = []; idx = []
    for j, ln in enumerate(T['lines']):
        if levels is not None and ln['level'] not in levels: continue
        P.append(ln['z']); owner.append(np.full(len(ln['z']), j)); idx.append(np.arange(len(ln['z'])))
    P = np.concatenate(P); owner = np.concatenate(owner); idx = np.concatenate(idx)
    tree = cKDTree(np.c_[P.real, P.imag]); _, q = tree.query(np.c_[z.real.ravel(), z.imag.ravel()])
    j = owner[q]; i = idx[q]; zz = z.ravel(); s = np.zeros(len(zz)); d = np.zeros(len(zz))
    for jj in np.unique(j):
        ln = T['lines'][jj]; L = ln['z']; n = len(L); g = ln['long'] / (n - 1); sel = np.nonzero(j == jj)[0]; ii = i[sel]
        best = np.full(len(sel), np.inf); bs = np.zeros(len(sel)); bd = np.zeros(len(sel))
        for a in (np.maximum(ii - 1, 0), np.minimum(ii, n - 2)):          # the stretch before the nearest place, and the one after
            e = L[a + 1] - L[a]; t = np.clip(((zz[sel] - L[a]) * np.conj(e)).real / np.maximum(np.abs(e) ** 2, 1e-300), 0, 1)
            off = zz[sel] - L[a] - t * e; dist = np.abs(off); better = dist < best
            best = np.where(better, dist, best); bs = np.where(better, (a + t) * g, bs)
            bd = np.where(better, np.sign((np.conj(e) * off).imag) * dist, bd)
        s[sel] = bs; d[sel] = bd
    return j.reshape(z.shape), s.reshape(z.shape), d.reshape(z.shape)


# ---------------------------------------------------------------------------------------------- the look, the numbers
def look(k, path=None):
    """the plate from straight above with every line on it: the middle body's thick, the others thinner by level"""
    from PIL import ImageDraw
    T = lines(k); v = B.view3(k, 90); img = B.frame(); B.plate(img, v, 0.55); dr = ImageDraw.Draw(img)
    for ln in sorted(T['lines'], key=lambda l: -l['level']):
        col = (200, 40, 40) if ln['level'] <= 2 else (40, 80, 200)
        dr.line(v.pts(ln['z']), fill=col, width=int(max(2, (7 - ln['level']) * B.SS * 0.6)))
    for q in T['roots']:
        x, y = v.at(q); dr.ellipse([x - 8, y - 8, x + 8, y + 8], fill=B.INK)
    for q in T['middles']:
        x, y = v.at(q); dr.ellipse([x - 6, y - 6, x + 6, y + 6], outline=B.INK, width=3)
    return B.finish(img, path)


def check():
    """the arm from the body's shape against the arm from the formula, where both can be found"""
    ok = True
    for k in B.K_ALL:
        c = B.F[k]['c']; cyc = cycle(c); r = root(c, cyc)
        if not straight_in(cyc):
            print('%s: its cycle rotates as it pulls in (by %.1f degrees a round), so only the arm from the shape is found' % (
                B.F[k]['name'], math.degrees(math.atan2(cyc['mult'].imag, cyc['mult'].real)))); continue
        a = resample(formula_arm(c, cyc, r), 2000); b = resample(warm_arm(c, cyc, r), 2000); d = [gap(a, q) for q in b[::10]]
        good = max(d) < 1.5 * GRID; ok &= good
        print('%s: the arm from the formula and the arm from the shape are %.3f and %.3f long and at most %.5f apart (%.2f grid places), on average %.5f: %s' % (
            B.F[k]['name'], length(a), length(b), max(d), max(d) / GRID, float(np.mean(d)), 'the same' if good else 'NOT the same'))
    return ok


if __name__ == '__main__':
    os.makedirs(B.LOOKS, exist_ok=True)
    if '--check' in sys.argv: sys.exit(0 if check() else 1)
    for k in [int(a) for a in sys.argv[1:] if a.isdigit()] or B.K_ALL:
        T = lines(k); by = {}
        for ln in T['lines']: by.setdefault(ln['level'], []).append(ln)
        print('%s: a cycle of %d bodies, %d lines' % (B.F[k]['name'], T['period'], len(T['lines'])))
        print('   middles: ' + '  '.join('(%.4f, %.4f)' % (q.real, q.imag) for q in T['middles']))
        print('   roots:   ' + '  '.join('(%.4f, %.4f)' % (q.real, q.imag) for q in T['roots']))
        for lev in sorted(by):
            print('   %d steps back: %3d lines, %.3f to %.3f long, widest half-width %.3f' % (
                lev, len(by[lev]), min(l['long'] for l in by[lev]), max(l['long'] for l in by[lev]), max(l['wide'].max() for l in by[lev])))
        look(k, os.path.join(B.LOOKS, 'lines_%d.png' % k))
