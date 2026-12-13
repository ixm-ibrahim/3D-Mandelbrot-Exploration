# -*- coding: utf-8 -*-
"""mset.py : every point its own c. The flat shape that gives (the Mandelbrot set) as one more row of base's table,
and the 3D shape each of the twelve options gives on it: counted here, drawn by pickshape and pairshape.

    import mset as MS
    MS.K                          the row's number in base's table (9; the three fractals are 0, 1 and 3)
    MS.ready()                    makes what is not kept yet: the flat shape and the eleven counts. After it the row is
                                  drawn like a fractal's: PQ.picture(MS.K, option, view), PQ.facts(MS.K, option),
                                  PQ.twelve(MS.K, view), PS.view(MS.K) ...
    MS.step(option, z, g, c, h)   one iteration of the point (c, h), which stands at (z, g) -> where it stands then
    MS.kept(option, c, h)         for arrays of points (flat spot c, height h): True where the point never flies off
    MS.words()                    `with MS.words():` round the drawing of a picture: the blue line of the picture from
                                  the side gets this shape's own words (TEXT_NO_RESET), not "the shape of slide 6"

    python mset.py                makes everything that is not kept yet, then the checks (mset_check.txt in cache\\)
    python mset.py --fresh        counts anew           --procs n     how many processes work (4 unless given)
    python mset.py --count        no checks

THE FLAT SHAPE. The 2D formula with every point its own c: a flat point c starts at the fractal's middle (the place
0), is squared, and c is added; again and again. It is kept when it never flies off (picks.py's measure: in 300
iterations never farther than 4 from the middle). The kept points are one flat shape for every c at once.

Its bulbs are told apart by how many iterations bring a kept point back to where it was (1 in the big heart, 2 in the
round bulb at its left, 3, 4, 5 ... in the others). A bulb's colour number says how many bulbs lie between it and its
heart: 0 the heart (grey), 1 a bulb on the heart (green), 2 a bulb on such a bulb (pink), 3 (brown), then green,
pink, brown again. Every small copy of the whole shape has a heart of its own: 0 again.

THE POINT IN SPACE. A point is (c, h): its flat spot and its height. It stands for the circle round c with the radius
h (slide 3). What is followed is a second point (z, g) that starts at the fractal's middle with no height. One
iteration: the option's own step as picks.py and pairs.py say it, but nothing flat is added in it (in their formulas:
c = 0); then the point itself is added, its spot to the spot and its height to the height:

    far     z*z + c                g*(2*r + g) + h              r = |z|, u = z / r
    top     z*z + c                2*r*g + h
    peak    (z + s*u)^2 + c        2*(r + s)*sqrt(g*g - s*s) + h,   s = (-r + sqrt(r*r + 8*g*g)) / 4
    side    z*z + c                g*sqrt(4*r*r + g*g) + h
    near    z*z + c                g*|2*r - g| + h
    pairs   z*z + g*g*d*d + c      2*r*g + h                    d the direction of the two points' line

(Adding the point's circle to the fresh circle: the middles add, and the furthest point of the sum lies the two
radii from its middle.) After the first iteration (z, g) is the point itself, (c, h). The point is kept when (z, g)
never flies off (in 300 iterations z never farther than 4 from the middle, g never over 1000).

The line of a pair: for `sides` and `ends` the direction of z, found again at every reset, as for a fractal. For
`sides0` and `ends0` the line is kept from the start: the direction of the point's own first place, which is c. For
`cross` and `along` it is the direction of c. So on this shape sides0 and cross are one option, and ends0 and along
are one: each of the two is counted once and kept under both keys.

The whole circle, never reset (`circle`): every point of the circle is its own c, so the point is kept when its
whole circle lies in the flat shape. Over each spot the shape is as high as the spot is far from the flat shape's
edge: more.py's edge distance of this row.

THE ROW. base's table of fractals gets the row K. Its c is not a number: it is the mark OWN, which names this rule
and its version in everything that is kept (base's signature of a row holds its c). The grid's step is 1/512, so
every grid place is an exact number, the middle row lies on the x-axis and the rows above and below it are each
other's mirror image to the last digit: only the upper half is counted.

THE COUNTS are kept where pickshape and pairshape look for the counts of a row, in their own form and under their
own signatures (cache\\pick7_<pick>_9.npz, cache\\pair8_<pair>_9.npz; see pickshape.count and pairshape.count), so
both read them as they read a fractal's. They cannot count this row themselves (their count takes one c for the
whole plate): MS.ready() has to run before they are asked for it.
"""
import os, sys, math, time, contextlib
import numpy as np
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import more as M
import picks as P
import pairs as Q
import pickshape as PS
import pairshape as PQ

K = 9
NAME = 'Mandelbrot set'
VERSION = 'own c 1'
TEXT_NO_RESET = 'the shape without a reset'      # the blue line of the picture from the side


class _Own(str):
    """the row's c: no number, the name of this file's rule"""
    def __repr__(self): return 'every point its own c | ' + VERSION


OWN = _Own(VERSION)
PXU = 256.0                          # finished points to a unit: one grid step is 1/512, an exact number
COL0, ROW0 = 1096 * B.GRID, 614 * B.GRID   # the grid place of the middle (the place 0): across, down (on a finer grid, base.GRID, the same place of the plate)
PW, PH = 1424 * B.GRID, 2 * ROW0 + 1       # the grid: across from -2.140625 to 0.640625, down from 1.19921875 to its mirror
STEP = 1.0 / (PXU * B.SS)
PMAX = 48                            # a bulb is told from its neighbours by the iterations that bring a point back: up to this many
TOL = 1e-9                           # ... back: nearer than this to where it was
APART = 1e-5                         # ... and on the way never nearer than this
LONGEST = 20000                      # ... looked for over this many iterations at most
CONTACT = 2                          # two bulbs touch when at least this many pairs of neighbouring grid places hold one place of each
ROWS = 8                             # the rows of the grid counted in one go by one process
CHUNK = 20000                        # the points followed in one go
LOOP = 12                            # every LOOP iterations a point's place is compared with its place LOOP iterations before

B.F[K] = {'name': NAME, 'c': OWN, 'colours': 4, 'pxu': PXU, 'angle': 0.0,
          'window': (-COL0 * STEP, (PW - COL0) * STEP, (ROW0 - PH) * STEP, ROW0 * STEP), 'fades': {},
          'spot': complex(-0.25, 0.0), 'height': 0.20, 'higher': 0.46, 'cut': 0.60,
          'strokes': None, 'mid2': (480, 300), 'mid3': (480, 300),
          'grid': (-COL0 * STEP, (PW - COL0) * STEP, (ROW0 - PH) * STEP, ROW0 * STEP)}
SAME = {'cross': 'sides0', 'along': 'ends0'}     # on this shape the key is the same option as the one it names


def inside_at(p):
    """is the place p in the flat shape, asked of the rule itself (array in, array out)? As _work_out asks the grid's
    own places: the upper half, and the lower half as its mirror image. For base.inside_at (a view worked out finer)"""
    p = np.asarray(p, np.complex128); up = np.where(p.imag < 0, np.conj(p), p)
    return np.asarray(kept('far', up, np.zeros(up.shape))).reshape(up.shape)


B.F[K]['inside_at'] = inside_at


# ============================================================================================================ the rule
def step(option, z, g, c, h):
    """one iteration of the point (c, h) that stands at (z, g): the option's own step with nothing flat added, then
    the point itself added -> (the new spot, the new height). Single numbers or arrays. By picks.py's and pairs.py's
    own step: with c as their c the spot is right at once, and the height lacks only h."""
    zn, gn = P.step(option, z, g, c) if option in P.PICKS else Q.step(option, z, g, c, c)
    return zn, gn + h


def kept_slow(option, c, h):
    """True where the point (c, h) never flies off, by step itself, point by point in one go (for the checks)"""
    shape = np.shape(c); c = np.asarray(c, np.complex128).ravel(); h = np.asarray(h, np.float64).ravel()
    z = np.zeros(len(c), np.complex128); g = np.zeros(len(c)); ok = np.ones(len(c), bool)
    with np.errstate(all='ignore'):
        for _ in range(P.NIT):
            z, g = step(option, z, g, c, h); ok &= (np.abs(z) < P.FAR_OFF) & (g < P.HIGH_OFF); z[~ok] = 0; g[~ok] = 0
    return ok.reshape(shape)


def kept(option, c, h):
    """True where the point (c, h) never flies off (-> a flat array), worked in chunks. The numbers are those of
    step, got in the same order; only what does not change is not worked out again, and each spot's distance is
    found once an iteration. One way out early, as in pairshape: every LOOP iterations a point's spot and height are
    compared with those LOOP iterations before; if both are the same to the last digit, the point walks an exact loop
    and can never fly off."""
    c0 = np.asarray(c, np.complex128).ravel(); h0 = np.asarray(h, np.float64).ravel(); n = len(c0); out = np.zeros(n, bool)
    if len(h0) != n: h0 = np.broadcast_to(h0, c0.shape)
    pick = option in P.PICKS; moving = option in ('sides', 'ends'); across = option in ('sides', 'sides0', 'cross')
    with np.errstate(all='ignore'):
        for a in range(0, n, CHUNK):
            cc = c0[a:a + CHUNK].copy(); hh = h0[a:a + CHUNK].copy(); m = len(cc); idx = np.arange(a, a + m); snap = None
            z = np.zeros(m, np.complex128); g = np.zeros(m); r = np.zeros(m)
            if not pick and not moving: d = Q.line(option, cc, cc, cc)
            for it in range(1, P.NIT + 1):
                if option == 'peak':
                    s = (-r + np.sqrt(r * r + 8 * g * g)) / 4
                    z = (P._dir(z) * (r + s)) ** 2 + cc; g = 2 * (r + s) * np.sqrt(np.maximum(g * g - s * s, 0)) + hh
                elif pick:
                    if option == 'top': gn = 2 * r * g
                    elif option == 'far': gn = g * (2 * r + g)
                    elif option == 'side': gn = g * np.sqrt(4 * r * r + g * g)
                    else: gn = g * np.abs(2 * r - g)
                    z = z * z + cc; g = gn + hh
                else:
                    if moving:
                        d = z / r; still = r == 0
                        if still.any(): d[still] = 1.0
                        if across: d = 1j * d
                    z = z * z + g * g * d * d + cc; g = 2 * r * g + hh
                r = np.abs(z); ok = (r < P.FAR_OFF) & (g < P.HIGH_OFF)
                loop = it % LOOP == 0
                if loop and snap is not None:
                    same = ok & (z == snap[0]) & (g == snap[1])
                    if same.any(): out[idx[same]] = True; ok &= ~same
                if not ok.all():
                    z, g, r, cc, hh, idx = z[ok], g[ok], r[ok], cc[ok], hh[ok], idx[ok]
                    if not pick and not moving: d = d[ok]
                    if len(idx) == 0: break
                    if snap is not None and not loop: snap = (snap[0][ok], snap[1][ok])
                if loop: snap = (z.copy(), g.copy())
            out[idx] = True
    return out


# ====================================================================================================== the flat shape
def _places(rows):
    """the flat places of whole rows of the grid, [rows, across]"""
    return ((np.arange(PW) - COL0) * STEP)[None, :] + 1j * ((ROW0 - np.asarray(rows)) * STEP)[:, None]


def _back(c):
    """for kept flat points c: how many iterations bring the point back to where it was (0: not found in LONGEST
    iterations, or more than PMAX). A number counts only when the point has settled: before it comes back it is
    never nearer than APART to where it was (a point that still creeps towards its resting places passes close by
    them earlier, and would be given a number that is not its own)."""
    n = len(c); per = np.zeros(n, np.int16); z = np.zeros(n, np.complex128); cc = c.copy(); idx = np.arange(n); skip = 64; done = 0
    with np.errstate(all='ignore'):
        while len(idx) and done < LONGEST:
            for _ in range(skip): z = z * z + cc
            ref = z.copy(); found = np.zeros(len(idx), np.int16); creeps = np.zeros(len(idx), bool)
            for p in range(1, PMAX + 1):
                z = z * z + cc; d = np.abs(z - ref); hit = (found == 0) & (d < TOL); found[hit] = p
                creeps |= (found == 0) & (d < APART)
            found[creeps] = 0
            done += skip + PMAX; got = found > 0; per[idx[got]] = found[got]
            go = ~got & (np.abs(z) < P.FAR_OFF); z, cc, idx = z[go], cc[go], idx[go]; skip = min(2 * skip, 2048)
    return per


def _work_out():
    """the flat shape on the grid: where it is, and each place's colour number"""
    up = _places(np.arange(ROW0 + 1)); ins = kept('far', up, np.zeros(up.shape)).reshape(up.shape)       # at no height every option moves the spot alike
    per = np.zeros(up.shape, np.int16); per[ins] = _back(up[ins])
    inside = np.concatenate([ins, ins[-2::-1]], axis=0); per = np.concatenate([per, per[-2::-1]], axis=0)
    sure = per > 0                                                             # the others take the number of the nearest place that has one
    idx = ndi.distance_transform_edt(~sure, return_distances=False, return_indices=True)
    per = np.where(inside, per[idx[0], idx[1]], 0); del idx
    # the bulbs: the joined places with one number; which bulb a bulb stands on: the one it touches most whose number divides its own
    lab = np.zeros(per.shape, np.int32); pers = [0]
    for p in np.unique(per[per > 0]):
        l, n = ndi.label(per == p, structure=np.ones((3, 3), bool)); lab[l > 0] = l[l > 0] + len(pers) - 1; pers += [int(p)] * n
    pers = np.array(pers); touch = {}
    for a, b in ((lab[:, :-1], lab[:, 1:]), (lab[:-1], lab[1:]), (lab[:-1, :-1], lab[1:, 1:]), (lab[:-1, 1:], lab[1:, :-1])):
        sel = (a != b) & (a > 0) & (b > 0); pair, cnt = np.unique(np.stack([a[sel], b[sel]], axis=1), axis=0, return_counts=True)
        for (i, j), n in zip(pair.tolist(), cnt.tolist()):
            touch[(i, j)] = touch.get((i, j), 0) + n; touch[(j, i)] = touch.get((j, i), 0) + n
    on = {}
    for (i, j), n in touch.items():
        if n >= CONTACT and pers[j] < pers[i] and pers[i] % pers[j] == 0 and n > on.get(i, (0, 0))[1]: on[i] = (j, n)
    deep = np.zeros(len(pers), np.int32)
    for i in np.argsort(pers, kind='stable'):
        if i and i in on: deep[i] = deep[on[i][0]] + 1
    num = np.where(inside, np.where(deep > 0, 1 + (deep - 1) % 3, 0).astype(np.uint8)[lab], 0).astype(np.uint8)
    num[ROW0 + 1:] = num[ROW0 - 1::-1]                                         # single places at a bulb's rim can fall to either side: the lower half is the upper one's mirror image
    return inside, num, per


def shape(fresh=False):
    """the flat shape as base keeps a fractal's (B.shape(K)), worked out when it is not kept (cache\\flat_9.npz)"""
    if K in B._shapes and not fresh: return B._shapes[K]
    path = os.path.join(B.CACHE, 'flat_%d.npz' % K); S = None
    if os.path.isfile(path) and not fresh:
        try:
            with np.load(path, allow_pickle=False) as Z:
                if str(Z['sig']) == B._sig(K): S = {'x0': float(Z['x0']), 'y0': float(Z['y0']), 'step': float(Z['step']), 'inside': Z['inside'], 'num': Z['num']}
        except Exception: S = None
    if S is None:
        inside, num, per = _work_out(); x0, y0 = -COL0 * STEP, ROW0 * STEP
        os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'flat_%d.%d.part.npz' % (K, os.getpid()))
        np.savez_compressed(tmp, sig=B._sig(K), x0=x0, y0=y0, step=STEP, inside=inside, num=num, back=per); os.replace(tmp, path)
        S = {'x0': x0, 'y0': y0, 'step': STEP, 'inside': inside, 'num': num}
        for d in (B._crops, M._edges, PS._wins, PS._views): d.pop(K, None)
    B._shapes[K] = S; return S


def back():
    """for every place of the grid: how many iterations bring its point back to where it was (0 outside the flat
    shape). The joined places with one number are one bulb (wish.py tells the bulbs apart by it: at this grid the
    bulbs run into each other where one hangs on another)."""
    shape()
    with np.load(os.path.join(B.CACHE, 'flat_%d.npz' % K), allow_pickle=False) as Z: return Z['back']


# ========================================================================================================== the counts
def _pair_band(job):
    """one process: a pair's shape over the rows ra..rb of the grid's upper half, as pairshape._band counts a
    fractal's: every spot, every height of pairshape's mesh; then the upper ends, and what each spot's column comes to"""
    pair, ra, rb = job; t0 = time.time(); shape(); hs = PQ.mesh(K); nh = len(hs); dh = float(hs[1]); cut = PS.CUT[K]
    c = _places(np.arange(ra, rb)).ravel(); ns = len(c)
    Kp = kept(pair, np.repeat(c, nh), np.tile(hs, ns)).reshape(ns, nh); t1 = time.time()
    si, ji = np.nonzero(Kp[:, :-1] & ~Kp[:, 1:]); lo = hs[ji].copy(); hi = hs[ji + 1].copy()
    for _ in range(PQ.REFINE):
        mid = (lo + hi) / 2.0; kp = kept(pair, c[si], mid); lo = np.where(kp, mid, lo); hi = np.where(kp, hi, mid)
    part = ((lo - hs[ji]) / dh).astype(np.float32)
    F = np.full((ns, nh), 0.5, np.float32); F[si, ji] = part
    nk = Kp.sum(axis=1); whole = Kp.all(axis=1); first = np.where(whole, nh, np.argmin(Kp, axis=1)); on = Kp[:, -1].copy()
    last = nh - 1 - np.argmax(Kp[:, ::-1], axis=1); rows = np.arange(ns)
    topmost = np.where(on, cut, np.where(nk > 0, hs[last] + F[rows, last] * dh, 0.0))
    f1 = np.maximum(first - 1, 0); high = np.where(whole, cut, np.where(first > 0, hs[f1] + F[rows, f1] * dh, 0.0))
    add = np.zeros(ns); np.add.at(add, si, part - 0.5)
    vol = dh * (nk - 0.5 * Kp[:, 0] - 0.5 * on + add); shp = (rb - ra, PW)
    return {'option': pair, 'ra': ra, 'rb': rb, 'K': np.packbits(Kp.reshape(rb - ra, PW, nh), axis=2),
            'top_row': (si // PW + ra).astype(np.int32), 'top_col': (si % PW).astype(np.int32), 'top_j': ji.astype(np.int16), 'top_part': np.clip(np.rint(part * 255.0), 0, 255).astype(np.uint8),
            'some': Kp[:, 1:].any(axis=1).reshape(shp), 'flat': Kp[:, 0].reshape(shp), 'whole': whole.reshape(shp), 'on': on.reshape(shp), 'broken': (nk != first).reshape(shp),
            'topmost': topmost.astype(np.float32).reshape(shp), 'high': high.astype(np.float32).reshape(shp), 'vol': vol.astype(np.float32).reshape(shp),
            'sec': time.time() - t0, 'sec_mesh': t1 - t0}


def _pick_band(job):
    """one process: a pick's shape over the rows ra..rb of the grid's upper half, in the form of pickshape._band.
    The furthest point, a point at the side: a higher point is higher after every iteration, so the kept heights are
    one unbroken stretch from the plate, its upper end found by halving. The old top: every height over a spot does
    the same and only its size differs, so one run with the height 1 gives the greatest height the point ever has,
    and it is kept below 1000 / that. The highest place, the nearest point: every height of pickshape's mesh."""
    pick, ra, rb = job; t0 = time.time(); S = shape(); cut = PS.CUT[K]; c_all = _places(np.arange(ra, rb)); sub = S['inside'][ra:rb]
    iy, ix = np.nonzero(sub); c = c_all[iy, ix]; iy = iy + ra; n = len(c); oy, ox = np.nonzero(~sub); co = c_all[oy, ox]; oy = oy + ra
    flat = np.zeros(n, bool); high = np.zeros(n); whole = np.zeros(n, bool); broken = np.zeros(n, bool); topmost = np.zeros(n)
    cols = np.zeros((0, 0), np.uint8); out_kept = 0; out_spots = np.zeros((0, 2), np.int32)
    with np.errstate(all='ignore'):
        if pick == 'top':
            z = np.zeros(n, np.complex128); g = np.zeros(n); most = np.zeros(n); ok = np.ones(n, bool)
            for _ in range(P.NIT):
                z, g = step('top', z, g, c, 1.0); ok &= np.abs(z) < P.FAR_OFF; z[~ok] = 0; g[~ok] = 0; most = np.maximum(most, g)
            flat = ok; upper = np.where(ok, P.HIGH_OFF / np.maximum(most, 1e-300), 0.0)
            whole = ok & (cut * most < P.HIGH_OFF); high = np.where(whole, cut, np.minimum(upper, cut)); topmost = high.copy()
        elif pick in ('far', 'side'):
            flat = kept(pick, c, np.zeros(n)); whole = flat & kept(pick, c, np.full(n, cut))
            lo = np.zeros(n); hi = np.full(n, cut); sel = np.flatnonzero(flat & ~whole)
            for _ in range(PS.HALVINGS):
                mid = (lo[sel] + hi[sel]) / 2.0; kp = kept(pick, c[sel], mid)
                lo[sel] = np.where(kp, mid, lo[sel]); hi[sel] = np.where(kp, hi[sel], mid)
            high = np.where(whole, cut, lo); topmost = high.copy()
        else:
            hs = PS.mesh(K); nh = len(hs); Kp = kept(pick, np.repeat(c, nh), np.tile(hs, n)).reshape(n, nh)
            flat = Kp[:, 0].copy(); whole = Kp.all(axis=1); first = np.where(whole, nh, np.argmin(Kp, axis=1)); nk = Kp.sum(axis=1)
            broken = nk != first
            last = nh - 1 - np.argmax(Kp[:, ::-1], axis=1); topmost = np.where(nk > 0, hs[last], 0.0)
            lo = hs[np.maximum(first - 1, 0)].copy(); hi = hs[np.minimum(first, nh - 1)].copy(); sel = np.flatnonzero(flat & ~whole)
            for _ in range(PS.REFINE):
                mid = (lo[sel] + hi[sel]) / 2.0; kp = kept(pick, c[sel], mid)
                lo[sel] = np.where(kp, mid, lo[sel]); hi[sel] = np.where(kp, hi[sel], mid)
            high = np.where(whole, cut, np.where(flat, lo, 0.0)); cols = np.packbits(Kp[broken], axis=1)
        if len(co) and pick == 'peak':                                     # the one pick whose spot's way depends on the height
            ho = PS.mesh(K)[PS.OUTSIDE_EVERY // 2::PS.OUTSIDE_EVERY]
            Ko = kept(pick, np.repeat(co, len(ho)), np.tile(ho, len(co))).reshape(len(co), len(ho))
            out_kept = int(Ko.sum()); j = np.flatnonzero(Ko.any(axis=1)); out_spots = np.stack([oy[j], ox[j]], axis=1).astype(np.int32)
    return {'option': pick, 'ra': ra, 'rb': rb, 'iy': iy.astype(np.int32), 'ix': ix.astype(np.int32), 'flat': flat, 'high': high.astype(np.float32), 'whole': whole,
            'broken': broken, 'topmost': topmost.astype(np.float32), 'cols': cols, 'out_kept': out_kept, 'out_spots': out_spots, 'sec': time.time() - t0}


def _cutrow(option):
    """one process: an option's shape on the cut through the middle (the x-axis), every drawn point of the picture
    from the side judged, as pickshape._cutrow and pairshape._cutrow do for a fractal"""
    t0 = time.time(); shape(); hc = PS.cut_heights(K); c = _places(np.array([ROW0])).ravel()
    Kp = kept(option, np.repeat(c, len(hc)), np.tile(hc, len(c))).reshape(len(c), len(hc))
    nk = Kp.sum(axis=1); last = len(hc) - 1 - np.argmax(Kp[:, ::-1], axis=1); on = Kp[:, -1].copy(); best = None
    if nk.max() > 0 and not on.any():
        j = np.flatnonzero((nk > 0) & (last >= last[nk > 0].max() - 2)); lo = hc[last[j]].copy(); hi = lo + STEP
        for _ in range(8):
            mid = (lo + hi) / 2.0; kp = kept(option, c[j], mid); lo = np.where(kp, mid, lo); hi = np.where(kp, hi, mid)
        a = int(np.argmax(lo)); best = (float(lo[a]), complex(c[j[a]]), int(j[a]))
    return {'option': option, 'K': np.packbits(Kp, axis=1), 'n': len(hc), 'best': best, 'sec': time.time() - t0}


def _job(job): return _cutrow(job[1]) if job[0] == 'cut' else (_pick_band(job[1:]) if job[1] in P.PICKS else _pair_band(job[1:]))


def _mirror(r):
    """a band of the upper half as the band of its mirror rows"""
    out = dict(r); out['ra'] = 2 * ROW0 - r['rb'] + 1; out['rb'] = 2 * ROW0 - r['ra'] + 1; out['sec'] = 0.0; out['sec_mesh'] = 0.0
    if 'iy' in r:
        out['iy'] = (2 * ROW0 - r['iy']).astype(np.int32)
        if len(r['out_spots']): out['out_spots'] = np.stack([2 * ROW0 - r['out_spots'][:, 0], r['out_spots'][:, 1]], axis=1).astype(np.int32)
        return out
    for key in ('K', 'some', 'flat', 'whole', 'on', 'broken', 'topmost', 'high', 'vol'): out[key] = r[key][::-1]
    row = 2 * ROW0 - r['top_row']; order = np.argsort(row, kind='stable'); out['top_row'] = row[order].astype(np.int32)
    for key in ('top_col', 'top_j', 'top_part'): out[key] = r[key][order]
    return out


def _keep_pair(pair, bands, cut):
    """puts the bands of one pair together and keeps them in pairshape's form (see pairshape._keep)"""
    hs = PQ.mesh(K); dh = float(hs[1])
    bands = sorted(bands + [_mirror(r) for r in bands if r['ra'] < ROW0], key=lambda r: r['ra']); d = {'kept': np.concatenate([r['K'] for r in bands], axis=0)}
    for key in ('some', 'flat', 'whole', 'on', 'broken', 'topmost', 'high', 'vol'): d[key] = np.concatenate([r[key] for r in bands], axis=0)
    for key in ('top_row', 'top_col', 'top_j', 'top_part'): d[key] = np.concatenate([r[key] for r in bands])
    d['top_ptr'] = np.searchsorted(d['top_row'], np.arange(PH + 1)).astype(np.int64)
    best = np.zeros(4)
    if d['some'].any() and not d['on'].any():
        th = hs[d['top_j']] + d['top_part'] / 255.0 * dh; j = np.flatnonzero(th >= th.max() - 1.5 * dh)
        z = PS.spots(K, d['top_row'][j], d['top_col'][j]); lo = hs[d['top_j'][j]].copy(); hi = lo + dh
        for _ in range(PQ.REFINE + 8):
            mid = (lo + hi) / 2.0; kp = kept(pair, z, mid); lo = np.where(kp, mid, lo); hi = np.where(kp, hi, mid)
        a = int(np.argmax(lo)); best = np.array([1.0, float(lo[a]), z[a].real, z[a].imag])
    cb = np.zeros(4)
    if cut['best'] is not None: cb = np.array([1.0, cut['best'][0], cut['best'][1].real, cut['best'][1].imag])
    sec = sum(r['sec'] for r in bands) + cut['sec']; ends = sum(r['sec'] - r['sec_mesh'] for r in bands)
    for key in [pair] + [a for a, b in SAME.items() if b == pair]:
        tmp = os.path.join(B.CACHE, 'pair8_%s_%d.%d.part.npz' % (key, K, os.getpid()))
        np.savez_compressed(tmp, sig=PQ._sig(key, K), mesh=hs, best=best, cut=cut['K'], cut_n=cut['n'], cut_best=cb, cut_col=(cut['best'][2] if cut['best'] is not None else -1),
                            seconds=sec, seconds_ends=ends, **d)
        os.replace(tmp, PQ.count_path(key, K)); PQ._counts.pop((key, K), None)


def _keep_pick(pick, bands, cut):
    """puts the bands of one pick together and keeps them in pickshape's form (see pickshape._keep)"""
    hs = PS.mesh(K); bands = sorted(bands + [_mirror(r) for r in bands if r['ra'] < ROW0], key=lambda r: r['ra'])
    flat = np.zeros((PH, PW), bool); whole = np.zeros((PH, PW), bool); broken = np.zeros((PH, PW), bool)
    high = np.zeros((PH, PW), np.float32); topmost = np.zeros((PH, PW), np.float32); bs = []; bc = []; outs = []; out_kept = 0
    for r in bands:
        iy, ix = r['iy'], r['ix']; flat[iy, ix] = r['flat']; whole[iy, ix] = r['whole']; broken[iy, ix] = r['broken']
        high[iy, ix] = r['high']; topmost[iy, ix] = r['topmost']; out_kept += r['out_kept']
        if r['broken'].any(): bs.append(np.stack([iy[r['broken']], ix[r['broken']]], axis=1)); bc.append(r['cols'])
        if len(r['out_spots']): outs.append(r['out_spots'])
    best = np.zeros(4)
    if flat.any() and not (topmost >= PS.CUT[K] * (1 - 1e-6)).any():
        j = np.flatnonzero(topmost.ravel() >= float(topmost.max()) - 1.5 * float(hs[1])); jy, jx = np.unravel_index(j, (PH, PW)); z = PS.spots(K, jy, jx)
        lo = topmost.ravel()[j].astype(np.float64); hi = lo + (float(hs[1]) if pick in ('peak', 'near') else PS.CUT[K] / 2.0 ** PS.HALVINGS)
        for _ in range(8):
            mid = (lo + hi) / 2.0; kp = kept(pick, z, mid); lo = np.where(kp, mid, lo); hi = np.where(kp, hi, mid)
        a = int(np.argmax(lo)); best = np.array([1.0, float(lo[a]), z[a].real, z[a].imag])
    cb = np.zeros(4)
    if cut['best'] is not None: cb = np.array([1.0, cut['best'][0], cut['best'][1].real, cut['best'][1].imag])
    tmp = os.path.join(B.CACHE, 'pick7_%s_%d.%d.part.npz' % (pick, K, os.getpid()))
    np.savez_compressed(tmp, sig=PS._sig(pick, K), flat=flat, whole=whole, broken=broken, high=high, topmost=topmost,
                        broken_spots=(np.concatenate(bs) if bs else np.zeros((0, 2), np.int32)).astype(np.int32),
                        broken_cols=np.concatenate(bc) if bc else np.zeros((0, (len(hs) + 7) // 8), np.uint8), mesh=hs,
                        outside_kept=out_kept, outside_spots=(np.concatenate(outs) if outs else np.zeros((0, 2), np.int32)).astype(np.int32),
                        best=best, cut=cut['K'], cut_n=cut['n'], cut_best=cb, cut_col=(cut['best'][2] if cut['best'] is not None else -1),
                        seconds=sum(r['sec'] for r in bands) + cut['sec'])
    os.replace(tmp, PS.count_path(pick, K)); PS._counts.pop((pick, K), None)


def counted(option):
    """is the option's count kept, and counted by the rule as it is now?"""
    if option == 'circle': return True
    return (PS._read(option, K) if option in P.PICKS else PQ._read(option, K, light=True)) is not None


def ready(procs=4, fresh=False, say=print):
    """makes what is not kept yet (everything anew with fresh): the flat shape, then the counts of the eleven options
    with a reset, on `procs` processes -> seconds the counts took"""
    import multiprocessing as mp
    shape(fresh); todo = [o for o in PQ.OPTIONS[1:] if o not in SAME and (fresh or not counted(o) or any(not counted(a) for a, b in SAME.items() if b == o))]
    if not todo: return 0.0
    t0 = time.time(); order = {'peak': 0, 'near': 1}; todo.sort(key=lambda o: order.get(o, 2 if o in Q.PAIRS else 3))      # the longest first
    edges = list(range(0, ROW0, ROWS)) + [ROW0, ROW0 + 1]                      # the upper half in bands; the x-axis is a band of its own
    jobs = [('cut', o) for o in todo] + [('band', o, a, b) for o in todo for a, b in zip(edges[:-1], edges[1:])]
    got = {o: [] for o in todo}; cuts = {}; left = {o: len(edges) - 1 for o in todo}
    say('the count: %d options, %d bands of %d rows and %d cuts, on %d processes' % (len(todo), len(jobs) - len(todo), ROWS, len(todo), procs))
    pool = mp.Pool(procs) if procs > 1 and not mp.current_process().daemon else None
    try:
        for r in (pool.imap(_job, jobs, chunksize=1) if pool else map(_job, jobs)):
            o = r['option']
            if 'ra' not in r: cuts[o] = r; continue
            got[o].append(r); left[o] -= 1
            if left[o] == 0:
                work = sum(x['sec'] for x in got[o]) + cuts[o]['sec']; (_keep_pick if o in P.PICKS else _keep_pair)(o, got.pop(o), cuts[o])
                say('   %-6s counted and kept: %.0f s of work, %.0f s after the start' % (o, work, time.time() - t0))
    finally:
        if pool is not None: pool.close(); pool.join()
    sec = time.time() - t0; say('the count: done in %.0f s' % sec); return sec


@contextlib.contextmanager
def words():
    """round the drawing of this row's pictures: the blue line of the picture from the side is the shape without a
    reset, and is named so (the fractals' pictures name it by the slide that shows it)"""
    old = PS.TEXT_SIX, PQ.TEXT_SIX; PS.TEXT_SIX = PQ.TEXT_SIX = TEXT_NO_RESET
    try: yield
    finally: PS.TEXT_SIX, PQ.TEXT_SIX = old


# ========================================================================================================== the checks
def checks(say=print):
    """prints the checks and writes them to cache\\mset_check.txt -> True when nothing is marked NOT AS EXPECTED"""
    lines = []; bad = []

    def out(t=''): lines.append(t); say(t)

    def mark(ok, t):
        out(('   ok    ' if ok else '   NOT AS EXPECTED    ') + t)
        if not ok: bad.append(t)
    S = shape(); w = PS.win(K); ins = S['inside']; rng = np.random.default_rng(9); cut = PS.CUT[K]
    out('The checks of mset.py'); out()
    out('1. The flat shape: %d x %d grid places, %d of them kept; the cut-off height %.4f' % (PW, PH, int(ins.sum()), cut))
    mark(abs(PS.spots(K, np.array([ROW0]), np.array([COL0]))[0]) == 0 and w['row_mid'] == ROW0, 'the grid place (%d, %d) is the middle, and the cut runs through it' % (COL0, ROW0))
    mark(bool((ins == ins[::-1]).all() and (S['num'] == S['num'][::-1]).all()), 'the rows above and below the x-axis are each other\'s mirror image')
    area = float(ins.sum()) * STEP * STEP; mark(abs(area - 1.5066) < 0.02, 'its area is %.4f (known: about 1.5066)' % area)
    axis = np.flatnonzero(ins[ROW0]); far_left = (int(axis[0]) - COL0) * STEP; far_right = (int(axis[-1]) - COL0) * STEP
    mark(abs(far_left + 2.0) <= STEP and abs(far_right - 0.25) <= STEP and len(axis) == axis[-1] - axis[0] + 1,
         'along the x-axis it reaches from %.4f to %.4f without a gap (known: -2 to 0.25)' % (far_left, far_right))
    known = {'the heart, at 0': (0j, 0), 'the round bulb at its left, at -1': (-1 + 0j, 1), 'the bulb above the heart, at -0.12 + 0.75i': (complex(-0.1226, 0.7449), 1),
             'the bulb on the round bulb, at -1.31': (-1.31 + 0j, 2), 'the next one, at -1.381': (-1.381 + 0j, 3), 'the small copy\'s heart, at -1.7549': (-1.7549 + 0j, 0)}
    for name, (z, want) in known.items():
        ix, iy = M.grid_place(K, z); got = int(S['num'][int(round(float(iy))), int(round(float(ix)))]); mark(got == want, '%s: colour number %d, expected %d' % (name, got, want))
    mark(abs(M.N[K]['peak'] - 0.5) <= 2 * STEP and abs(M.N[K]['peak_at'] + 0.25) <= 0.03, 'the whole circle, never reset: highest %.4f over (%.4f, %.4f) (known: 0.5 over -0.25; '
         'the heights round that place differ by less than a grid place, so the highest one of the grid can lie a few rows off)' % (M.N[K]['peak'], M.N[K]['peak_at'].real, M.N[K]['peak_at'].imag))
    out(); out('2. The rule: after the first iteration the followed point is the point itself; the quick way judges as the plain one')
    c = (rng.uniform(-2.1, 0.6, 4000) + 1j * rng.uniform(-1.2, 1.2, 4000)); h = rng.uniform(0, cut, 4000)
    for o in PQ.OPTIONS[1:]:
        z1, g1 = step(o, np.zeros(4000, complex), np.zeros(4000), c, h)
        with np.errstate(all='ignore'): a = kept(o, c, h); b = kept_slow(o, c, h)
        mark(bool((z1 == c).all() and (g1 == h).all()) and int((a != b).sum()) == 0, '%-6s the first iteration gives the point itself; %d of 4000 points judged differently by the two ways (%d kept)' % (o, int((a != b).sum()), int(b.sum())))
    for a, b in SAME.items():
        z1, g1 = step(a, c * c, h, c, h); z2, g2 = step(b, c * c, h, c, h); mark(bool((z1 == z2).all() and (g1 == g2).all()), '%s and %s move a point alike' % (a, b))
    out(); out('3. Known heights. Over the middle (c = 0) the spot stays and the height goes to g*g + h with the furthest point and with a point at the side: kept up to 1/4')
    for o in ('far', 'side'):
        t = float(PS.count(o, K)['high'][ROW0, COL0]); mark(abs(t - 0.25) < 0.002, '%-6s over the middle the kept heights end at %.4f' % (o, t))
    t = float(PS.count('peak', K)['high'][ROW0, COL0])
    out('   (peak   over the middle the kept heights end at %.4f: the highest place of a warped circle round the middle lies beside the middle, so there the spot does not stay)' % t)
    out(); out('4. A sample judged once more: 600 places per option (any spot of the grid, any counted height), by the plain way against the count')
    for o in PQ.OPTIONS[1:]:
        if o in P.PICKS:
            d = PS.count(o, K); y, x = np.nonzero(ins); sel = rng.choice(len(y), 600, replace=False); y, x = y[sel], x[sel]; hh = rng.uniform(0, cut, 600)
            got = hh <= d['high'][y, x]
            if len(d['broken_spots']):                                         # over a broken spot the whole column of the mesh is kept
                hs = d['mesh']; col = {(int(a), int(b)): i for i, (a, b) in enumerate(d['broken_spots'])}; Kb = np.unpackbits(d['broken_cols'], axis=1)[:, :len(hs)].astype(bool)
                j = np.rint(hh / float(hs[1])).astype(int).clip(0, len(hs) - 1); hh = hs[j]; got = hh <= d['high'][y, x] + 1e-12
                for i in range(600):
                    if (int(y[i]), int(x[i])) in col: got[i] = Kb[col[(int(y[i]), int(x[i]))], j[i]]
            with np.errstate(all='ignore'): want = kept_slow(o, PS.spots(K, y, x), hh)
            near_end = np.abs(hh - d['high'][y, x]) < cut / 2.0 ** 10
            mark(int(((got != want) & ~near_end).sum()) == 0, '%-6s %d of 600 differ (%d of them kept; %d lie at an upper end and are not compared)' % (o, int(((got != want) & ~near_end).sum()), int(want.sum()), int(near_end.sum())))
        else:
            C = PQ.count(o, K); hs = C['mesh']; some = np.flatnonzero((C['some'] | ins).ravel()); sel = rng.choice(some, 600, replace=False); y, x = np.divmod(sel, PW); j = rng.integers(0, len(hs), 600)
            got = np.unpackbits(C['kept'][y, x], axis=1)[np.arange(600), j].astype(bool)
            with np.errstate(all='ignore'): want = kept_slow(o, PS.spots(K, y, x), hs[j])
            mark(int((got != want).sum()) == 0, '%-6s %d of 600 differ (%d of them kept)' % (o, int((got != want).sum()), int(want.sum())))
    out(); out('5. The grid is wide enough: nothing is kept over its outermost %d rows and columns' % PQ.BORDER)
    for o in PQ.OPTIONS:
        s = PQ._layers(K, o)['some'] | (ins if o in P.PICKS or o == 'circle' else False); b = PQ.BORDER
        n = int(s[:b].sum() + s[-b:].sum() + s[:, :b].sum() + s[:, -b:].sum()); rows = np.flatnonzero(s.any(axis=1)); cols = np.flatnonzero(s.any(axis=0))
        mark(n == 0, '%-6s %d spots there with something kept; kept rows %d to %d of 0 to %d, columns %d to %d of 0 to %d' % (o, n, rows[0], rows[-1], PH - 1, cols[0], cols[-1], PW - 1))
    out(); out('6. The facts (pairshape.facts), option by its number and its key. top: None where the shape is kept at the cut-off; a + after a body\'s height: it goes on')
    out('   %2s %-7s %-5s %8s %7s %7s %7s %7s %7s  %s' % ('no', 'key', 'top', 'outside', 'gaps', 'bare', 'volume', 'at cut', 'low', 'bodies of the cut'))
    for i, o in enumerate(PQ.OPTIONS):
        f = PQ.facts(K, o); bs = []
        for b in f['bodies']: bs.append(('%.2f' % b['top']) + ('+' if b['goes_on'] else '') + ('' if b['waist'] is None else ' waist %.2f > %.2f (%.0f points)' % (b['waist'], b['bulb_top'], b['bulb_points'])))
        out('   %2d %-7s %-5s %8.4f %7.4f %7.4f %7.3f %7.4f %7.4f  %s' % (i, o, 'None' if f['top'] is None else '%.3f' % f['top'], f['outside'], f['gaps'], f['bare'], f['volume'], f['at_cut'], f['low'], ' | '.join(bs)))
    out(); out('NOT AS EXPECTED: %d' % len(bad))
    for t in bad: out('   ' + t[:220])
    with open(os.path.join(B.CACHE, 'mset_check.txt'), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
    return not bad


def main(argv):
    procs = int(argv[argv.index('--procs') + 1]) if '--procs' in argv else 4
    t0 = time.time(); S = shape('--fresh' in argv); print('the flat shape: %d x %d grid places, %d kept (%.0f s)' % (PW, PH, int(S['inside'].sum()), time.time() - t0), flush=True)
    sec = ready(procs=procs, fresh='--fresh' in argv)
    ok = True if '--count' in argv else checks()
    print('all of it: %.0f s (the count %.0f s)' % (time.time() - t0, sec), flush=True)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
