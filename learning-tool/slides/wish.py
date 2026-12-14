# -*- coding: utf-8 -*-
"""wish.py : the solids part C's first slides wish for, MADE BY HAND from the flat fractal, and the pieces that draw them.

Nothing here runs a rule of squaring. It is a drawing of what is expected, built in three moves (the later slides
draw what a rule gives with the same pieces: Scene.swell_to(1) makes every body as high over a place as the place is
far from the flat fractal's edge, part B's shape of slide 6, in place of the rounded bodies; rules.py says which rule):

  1. ROUNDED BODIES. Every bulb of the flat fractal swells into a rounded body, the same above and below (rise): over
     a round bulb a ball, over any other bulb the body that curves as evenly as a ball does. At a pinch point the
     height is 0, so every bulb swells by itself.
  2. WHO CARRIES WHOM. The bodies of the flat fractal hang on one another at pinch points (_tree). Every body has a
     line of its own (lines.py), from the point where it hangs to the point opposite. A body's FAMILY is the body
     with everything that hangs on its sides: not what hangs at the two ends of its line, which lies on from there.
     The SPINE is the middle body with every body reached from it end to end (for the Basilica: the bodies along the
     x-axis). Every body with a line is in the family of exactly one body of the spine, or is one.
     THE SLIDES' WORDS. A body is a bulb. A body's own line is its "bulb spine" on the slides: the line through the
     bulb's middle out to where the bulb ends, on both sides; in the 0-to-1 angles of internal rays it goes out at
     0 (the root, where the bulb hangs) and at 1/2. That is not the SPINE of this file, which is a chain of bodies.
  3. A SECOND COPY, UPRIGHT. A family is rotated a quarter of the way round about its body's own line, so that it
     stands upright on the line: what lay on one side of the line is above it, what lay on the other is under it.
     Then it swells as the flat one did, sideways out of its upright surface. A line that bends carries a surface
     that bends with it: the body itself is laid on that surface place by place (along the line as far, off the line
     as far), and everything that hangs on its side is rotated as it is, without bending, about the line's direction
     at the place where it hangs. A line that bends more sharply than its body is wide cannot carry the body that
     way without tearing it, so such a line is made gentler first, its two ends kept (_ease).
     Slide 1 stands the families of the spine upright. Slide 4 goes on: every body of every copy has a line of its
     own again, and gets a copy of what it carries about that line too (a chain of bodies).

    import wish as W
    G = W.geo(k)                      # the flat fractal whole: grids, bodies, who carries whom (kept in cache\\wish_<k>.npz)
    v = W.View(k, el)                 # where a place of space goes in a frame: the whole fractal, the eye el degrees up
    S = W.Scene(k, v)                 # one picture
    S.flat(a)                         # the flat fractal: a thin plate (a = 0) swelling into rounded bodies (a = 1)
    S.copy(chain, turn, a)            # a family stood up about its body's line by `turn` (0 flat, 1 upright), swollen by a
    img = B.frame(); img.alpha_composite(S.image())
    S.wall(img, b, lo, hi), S.curve(img, places, heights)      # see-through upright surfaces and lines, laid on

python wish.py draws looks\\wish_<what>_<k>.png (the flat fractal with the lines, the upright surfaces, the copies
stood up, the solids) and prints the numbers.
"""
import os, sys, math, time
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import lines as L

SS = B.SS
SIZE = B.SIZE
EYE = B.EYE_LOW
PLATE = B.THICK / (math.cos(math.radians(B.EYE_LOW)) * 656.0)      # how thick the flat plate is, in units (base's plate on the Basilica)
END_STEPS = 6.0 * B.GRID             # a body hangs "at an end" of a line when its pinch point is within this many grid steps of that end,
END_NEAR = 0.02                      # or within this share of the line's length, whichever is more
LEAST = 0.02                         # a body with a line shorter than this carries nothing worth standing up
LEAST_OWN = 0.0186                   # the same for the shape where every point is its own c (mset.py): set between two lengths its
                                     # bulbs have, so that the two bulbs a third of the way round a bulb to either side are both kept
EASE = 4.0 * B.GRID                  # a line carries its body without a tear when neighbouring places lie at most this many grid steps apart along it
EASES = (0, 0.02, 0.04, 0.07, 0.11, 0.16, 0.24, 0.36, 1)      # the shares of a line's length its bends are evened out over, tried in turn


# ====================================================================================================== the flat fractal, whole
RISE_DIRECT = 2500000                # rise() solves its equations directly up to this many places
RISE_BLOCK, RISE_SMOOTH = 4, 0.8     # beyond that: see rise


def rise(ins, step):
    """the rounded height over every place of the flat fractal (units; 0 outside). It is the square root of u, where
    u is 0 at the edge and outside, and inside every place of u lies above the mean of its four neighbours by the
    same amount (step * step): over a round bulb of radius R that is u = R*R - r*r, a ball."""
    from scipy import sparse
    from scipy.sparse.linalg import splu
    Hh, Ww = ins.shape; num = -np.ones(ins.shape, np.int64); n = int(ins.sum()); num[ins] = np.arange(n)
    rows = [np.arange(n)]; cols = [np.arange(n)]; vals = [np.full(n, 4.0)]
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        nb = np.full(ins.shape, -1, np.int64)
        nb[max(-dy, 0):Hh + min(-dy, 0), max(-dx, 0):Ww + min(-dx, 0)] = num[max(dy, 0):Hh + min(dy, 0), max(dx, 0):Ww + min(dx, 0)]
        ok = ins & (nb >= 0); rows.append(num[ok]); cols.append(nb[ok]); vals.append(np.full(int(ok.sum()), -1.0))
    A = sparse.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)); del rows, cols, vals, nb, num
    if n > RISE_DIRECT:
        # too many places for the direct way's memory (a grid finer than the pictures', base.GRID): the same equations
        # by conjugate gradients (they are symmetric and positive), to a remainder of 1e-10 of the right side. Before
        # each step the remainder is evened out over blocks of RISE_BLOCK by RISE_BLOCK places (the equations of the
        # blocks, one unknown each, are solved directly) and smoothed once before and once after that: a few dozen
        # steps are enough then, and the answer is the direct way's to twelve places.
        from scipy.sparse.linalg import cg, LinearOperator
        A = A.tocsr(); rr, cc = np.nonzero(ins)
        agg = np.unique((rr // RISE_BLOCK).astype(np.int64) * (Ww // RISE_BLOCK + 1) + cc // RISE_BLOCK, return_inverse=True)[1]; del rr, cc
        P = sparse.csr_matrix((np.ones(n), (np.arange(n), agg)), shape=(n, int(agg.max()) + 1)); PT = P.T.tocsr(); lu = splu((PT @ (A @ P)).tocsc()); del agg

        def before(r):
            z = (RISE_SMOOTH / 4.0) * r; z += P @ lu.solve(PT @ (r - A @ z)); z += (RISE_SMOOTH / 4.0) * (r - A @ z); return z

        u, bad = cg(A, np.full(n, 4.0 * step * step), rtol=1e-10, maxiter=2000, M=LinearOperator((n, n), matvec=before))
        if bad: raise SystemExit('rise: the equations of %d places were not solved (%s)' % (n, bad))
    else:
        u = splu(A).solve(np.full(n, 4.0 * step * step))
    out = np.zeros(ins.shape, np.float32); out[ins] = np.sqrt(np.maximum(u, 0)); return out


# ------------------------------------------------------------------------------------- a part of the flat fractal, finer
# The 3D view can ask for the part of a solid the reader looks at, from a grid finer than base's (zoom.py). The flat
# fractal's own numbers are then worked out anew on that finer grid, for a window of the plate only:
#   where the fractal is       asked of the formula at every place of the finer grid (base.inside_at)
#   the edge distance          measured on the finer grid where the edge is near (nearer than FINE_NEAR[0] steps of
#                              the coarser grid: there the window holds the nearest place of the edge for certain,
#                              because it reaches FINE_ROOM coarser steps past what is asked for); taken from the
#                              coarser grid where the edge is far (FINE_NEAR[1] steps and more); between the two a
#                              mix that goes evenly from the one to the other
#   the rounded height         rise()'s equations again, on the finer grid, for the places near the edge; the places
#                              far from it and the window's own rim keep the coarser grid's answer
#   which body, which colour   those of the nearest place of base's grid (wish.geo: 'full', 'num')
# A grid is at most FINE_RATIO times as fine as the one it is made from, so a much finer one is made in steps, each
# for a window that holds the next one's with room to spare. Every one of them holds whole places of base's grid.
FINE_RATIO = 8
FINE_NEAR = (2.0, 5.0)
FINE_ROOM = 6
FINE_DIRECT = 150000                 # the equations of a window are solved directly up to this many places


class Level:
    """the flat fractal's numbers on a grid: x0, y0 (the plate place of its first place, top left), step, 'ins',
    'far', and 'rise' if asked for. Level(G) is base's own grid."""
    def __init__(self, G=None):
        if G is not None: self.x0 = float(G['x0']); self.y0 = float(G['y0']); self.step = float(G['step']); self.ins = G['inside']; self.far = G['far']; self.rise = G['rise']

    def at(self, A, x, y):
        """the numbers A of this grid at the plate places (x, y): between four grid places, evenly"""
        fx = np.clip((np.asarray(x, np.float64) - self.x0) / self.step, 0.0, A.shape[1] - 1.0); fy = np.clip((self.y0 - np.asarray(y, np.float64)) / self.step, 0.0, A.shape[0] - 1.0)
        ix = np.minimum(fx.astype(np.int64), A.shape[1] - 2); iy = np.minimum(fy.astype(np.int64), A.shape[0] - 2); tx = fx - ix; ty = fy - iy
        return (A[iy, ix] * (1 - tx) + A[iy, ix + 1] * tx) * (1 - ty) + (A[iy + 1, ix] * (1 - tx) + A[iy + 1, ix + 1] * tx) * ty


def _rise_part(ins, known, u0, step):
    """rise()'s equations for a part of a grid: u at the places `ins & ~known`; at the places `known` it is u0 (and
    outside the fractal 0). u0 is also where the answer is looked for from. -> u (a grid)"""
    from scipy import sparse
    free = ins & ~known; n = int(free.sum()); u = np.where(ins, u0, 0.0).astype(np.float64)
    if not n: return u
    Hh, Ww = ins.shape; num = -np.ones(ins.shape, np.int64); num[free] = np.arange(n)
    rows = [np.arange(n)]; cols = [np.arange(n)]; vals = [np.full(n, 4.0)]; rhs = np.full(n, 4.0 * step * step); given = np.where(ins & known, u0, 0.0)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        nb = np.full(ins.shape, -1, np.int64); gv = np.zeros(ins.shape)
        a = (slice(max(-dy, 0), Hh + min(-dy, 0)), slice(max(-dx, 0), Ww + min(-dx, 0))); b = (slice(max(dy, 0), Hh + min(dy, 0)), slice(max(dx, 0), Ww + min(dx, 0)))
        nb[a] = num[b]; gv[a] = given[b]
        ok = free & (nb >= 0); rows.append(num[ok]); cols.append(nb[ok]); vals.append(np.full(int(ok.sum()), -1.0)); rhs += gv[free]
    A = sparse.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    if n <= FINE_DIRECT:
        from scipy.sparse.linalg import splu
        x = splu(A).solve(rhs)
    else:
        from scipy.sparse.linalg import cg, LinearOperator, splu
        A = A.tocsr(); rr, cc = np.nonzero(free)
        agg = np.unique((rr // RISE_BLOCK).astype(np.int64) * (Ww // RISE_BLOCK + 1) + cc // RISE_BLOCK, return_inverse=True)[1]
        P = sparse.csr_matrix((np.ones(n), (np.arange(n), agg)), shape=(n, int(agg.max()) + 1)); PT = P.T.tocsr(); lu = splu((PT @ (A @ P)).tocsc())

        def before(r):
            z = (RISE_SMOOTH / 4.0) * r; z += P @ lu.solve(PT @ (r - A @ z)); z += (RISE_SMOOTH / 4.0) * (r - A @ z); return z
        x, bad = cg(A, rhs, x0=u[free], rtol=1e-7, maxiter=400, M=LinearOperator((n, n), matvec=before))
    u[free] = np.maximum(x, 0.0); return u


def ratios(fine):
    """how a grid `fine` times as fine is come to, a finer grid at a time: the ratios of each to the one before, none
    more than FINE_RATIO -> a list, or None (`fine` is not a product of such numbers)"""
    out = []; f = int(fine)
    for r in range(FINE_RATIO, 1, -1):
        while f > 1 and f % r == 0: out.append(r); f //= r
    return out if f == 1 else None


def fine_at_most(x):
    """the finest grid that finer() can make and that is at most x times as fine as base's"""
    f = max(1, int(x))
    while ratios(f) is None: f -= 1
    return f


def finer(k, G, box, fine, rounded=True):
    """the flat fractal's numbers for the window box = (least x, most x, least y, most y) of the plate, on a grid
    `fine` times as fine as base's (see ratios) -> a Level that holds the window (and FINE_ROOM coarser steps
    more on every side, where its numbers are less sure), or None (row k is not a fractal of one c).
    G: wish.geo(k), or a Level of base's grid (bspace.level: part B's, which has no rounded height)"""
    lv = G if isinstance(G, Level) else Level(G); steps = ratios(fine); step0 = lv.step
    # the windows, from the last one back: each holds the next with its room, and one coarser step more
    boxes = [tuple(float(v) for v in box)]
    for j in range(len(steps) - 1, 0, -1):
        st = step0 / float(np.prod(steps[:j])); xa, xb, ya, yb = boxes[0]; m = (FINE_ROOM + 2) * st
        boxes.insert(0, (xa - m, xb + m, ya - m, yb + m))
    for r, (xa, xb, ya, yb) in zip(steps, boxes):
        P = lv.step; cs = P / r; m = FINE_ROOM * P
        j0 = int(np.floor((xa - m - lv.x0) / P)); i0 = int(np.floor((lv.y0 - (yb + m)) / P))
        j1 = int(np.ceil((xb + m - lv.x0) / P)); i1 = int(np.ceil((lv.y0 - (ya - m)) / P))
        ch = Level(); ch.step = cs; ch.x0 = lv.x0 + j0 * P; ch.y0 = lv.y0 - i0 * P; nc = (j1 - j0) * r + 1; nr = (i1 - i0) * r + 1
        X = ch.x0 + np.arange(nc) * cs; Y = ch.y0 - np.arange(nr) * cs
        ins = B.inside_at(k, X[None, :] + 1j * Y[:, None])
        if ins is None: return None
        ch.ins = ins
        d = ndi.distance_transform_edt(ins) * cs if not ins.all() else np.full(ins.shape, np.inf)
        fp = lv.at(lv.far, X[None, :], Y[:, None]); t = np.clip((fp / P - FINE_NEAR[0]) / (FINE_NEAR[1] - FINE_NEAR[0]), 0.0, 1.0)
        ch.far = np.where(ins, np.where(t >= 1.0, fp, (1.0 - t) * np.minimum(d, 1e9) + t * fp), 0.0).astype(np.float32)
        if rounded:
            up = lv.at(lv.rise.astype(np.float64) ** 2, X[None, :], Y[:, None]); known = t >= 1.0
            known[0, :] = True; known[-1, :] = True; known[:, 0] = True; known[:, -1] = True
            # (from where the answer is looked for: the coarser grid's, but 0 at the finer grid's own edge)
            ch.rise = np.sqrt(_rise_part(ins, known, np.where(known, up, np.minimum(up, 4.0 * ch.far.astype(np.float64) ** 2 + up * (ch.far > 0))), cs)).astype(np.float32)
        else: ch.rise = None
        lv = ch
    return lv


def own_num(G, b):
    """the colour number of body b's own places"""
    Bd = G['bodies'][b]
    if '_num' not in Bd: at = np.argwhere((G['full'] == b) & G['inside']); Bd['_num'] = int(G['num'][at[len(at) // 2][0], at[len(at) // 2][1]]) if len(at) else 0
    return Bd['_num']


ZOOM = None                          # while parts of the solids are worked out finer (zoom.py): {'asks': {a solid's key: its windows of base's grid, each (first row, last row, first column, last column), whole or not}, 'fine': how many times as fine}


def _even(z, share):
    """the line z with its bends evened out over a share of its length (0: as it is; 1: the straight line between its
    ends), its two ends kept. Place for place: every place of it belongs to the place of z with the same number."""
    from scipy.ndimage import gaussian_filter1d
    m = len(z); t = np.linspace(0.0, 1.0, m); chord = z[0] + (z[-1] - z[0]) * t; dev = z - chord
    if share == 0: return z
    if share >= 1: return chord
    ext = np.concatenate([-dev[::-1][:-1], dev, -dev[::-1][1:]])       # carried on past both ends as its own mirror image, so that the ends stay
    sm = gaussian_filter1d(ext.real, share * m, mode='nearest') + 1j * gaussian_filter1d(ext.imag, share * m, mode='nearest')
    cand = chord + sm[m - 1:2 * m - 1]; cand[0] = z[0]; cand[-1] = z[-1]; return cand


def _ease(z, P, mask, step):
    """the line z of a body, made gentler until the body can be laid along it without a tear, its two ends kept.
    P: the places of the grid round the body (complex, 2D), mask: which of them are the body's. Tried in turn: the
    line as it is, then its bends evened out over a growing share of its length, at last the straight line between
    its ends. A line carries the body without a tear when neighbouring places of the body lie at most EASE grid
    steps apart along it. -> (the line, the share its bends were evened out over; 1: straight)"""
    pair_r = mask[1:, :] & mask[:-1, :]; pair_c = mask[:, 1:] & mask[:, :-1]
    for share in EASES:
        cand = _even(z, share)
        ln = float(np.abs(np.diff(cand)).sum()); cand = L.resample(cand, max(4, int(round(ln / L.STEP)) + 1))
        if share >= 1 or not mask.any(): return cand, float(share)
        Bd = {'line': cand, 'long': float(np.abs(np.diff(cand)).sum())}
        sc = np.zeros(P.shape); sc[mask] = chart(Bd, P[mask], fine=False)[0]
        jump = max(float(np.abs(np.diff(sc, axis=0))[pair_r].max()) if pair_r.any() else 0.0, float(np.abs(np.diff(sc, axis=1))[pair_c].max()) if pair_c.any() else 0.0)
        if jump <= EASE * step: return cand, float(share)


NECK = 3.0 * B.GRID                  # two bodies touch where the gap between them is at most this many grid steps (a neck at a pinch point is thinner than the grid)
NECK_FAR = 8.0 * B.GRID              # a body that touches nothing that way hangs on the body nearest to it, if that is within this many grid steps


def _tree(S, out, lab=None):
    """the bodies of the flat fractal and who hangs on whom. out: how far every place outside is from the fractal
    (grid steps; 0 inside). -> full (the body's number at every place of the grid; outside the fractal: of the
    nearest body), parent (by body number; 0 for the middle body and for bodies that hang on nothing found), where
    (the pinch point with the parent, a place of the rotated plate), mid (the middle body), size (places of each)

    Two bodies meet at a pinch point, where the neck between them is thinner than a grid place: so two bodies touch
    when two neighbouring places of the grid, one nearest to each, both lie within NECK steps of the fractal. The
    pinch point is where that gap is smallest. From the middle body outward every body hangs on the body through
    which it was reached first (a big body before a small one).
    lab: the bodies, where the caller knows them (_own_bodies): the body's number at every place of the fractal."""
    ins = S['inside']; step = S['step']
    if lab is None:
        # (on a finer grid, base.GRID, the same necks come apart: the grid steps named here are the pictures' grid's)
        er = ndi.binary_erosion(ins, structure=ndi.generate_binary_structure(2, 1), iterations=B.GRID)
        lab, n = ndi.label(er)
    else: n = int(lab.max())
    idx = ndi.distance_transform_edt(lab == 0, return_distances=False, return_indices=True)
    full = lab[idx[0], idx[1]]; del idx
    best = {}                                                       # (p, q) -> [smallest gap, x, y of it]
    for dy, dx in ((0, 1), (1, 0)):
        a = full[:full.shape[0] - dy, :full.shape[1] - dx]; b = full[dy:, dx:]
        ga = out[:out.shape[0] - dy, :out.shape[1] - dx]; gb = out[dy:, dx:]
        both = (a != b) & (ga <= NECK_FAR) & (gb <= NECK_FAR)
        ys, xs = np.nonzero(both); la = a[both]; lb = b[both]; w = (ga[both] + gb[both]).astype(np.float64)
        lo = np.minimum(la, lb).astype(np.int64); hi = np.maximum(la, lb).astype(np.int64); key = lo * (n + 1) + hi
        order = np.lexsort((w, key)); key = key[order]; first = np.r_[True, key[1:] != key[:-1]]
        for i in order[first].tolist():
            kk = (int(lo[i]), int(hi[i])); e = best.get(kk)
            if e is None or w[i] < e[0]: best[kk] = [float(w[i]), xs[i] + dx / 2.0, ys[i] + dy / 2.0]
    near = {}; far = {}
    for (p, q), (w, x, y) in best.items():
        z = complex(S['x0'] + x * step, S['y0'] - y * step)
        d = near if w <= NECK else far
        d.setdefault(p, []).append((q, z, w)); d.setdefault(q, []).append((p, z, w))
    i0 = int(round(S['y0'] / step)); j0 = int(round(-S['x0'] / step)); mid = int(full[i0, j0])
    parent = np.zeros(n + 1, np.int64); where = np.zeros(n + 1, complex); seen = np.zeros(n + 1, bool); seen[mid] = True
    size = np.bincount(full[ins], minlength=n + 1)

    def spread(front):
        while front:
            nxt = []
            for p in sorted(front, key=lambda a: -size[a]):                  # a big body claims a shared pinch point first
                for q, z, w in sorted(near.get(p, ()), key=lambda e: e[2]):
                    if not seen[q]: seen[q] = True; parent[q] = p; where[q] = z; nxt.append(q)
            front = nxt
    spread([mid])
    # what was not reached through a neck: each hangs on the reached body nearest to it, the nearest first
    while True:
        cand = [(w, q, p, z) for p in np.nonzero(seen)[0].tolist() for q, z, w in far.get(p, ()) if not seen[q]]
        if not cand: break
        w, q, p, z = min(cand, key=lambda e: e[0]); seen[q] = True; parent[q] = p; where[q] = z; spread([q])
    return full, parent, where, mid, size


def _own_bodies(k):
    """the bodies of the shape where every point is its own c (mset.py). Where a bulb hangs on a bulb the cycles
    pull in so weakly that the grid keeps a neck many places wide, and thinning the shape does not part the two. The
    bulbs differ in something else: in how many iterations bring a point back. The joined places with one such number
    are one body."""
    import mset as MS
    per = MS.back(); lab = np.zeros(per.shape, np.int32); n = 0
    for p in np.unique(per[per > 0]):
        l, m = ndi.label(per == p); lab[l > 0] = l[l > 0] + n; n += m
    return lab


def least(k): return LEAST_OWN if L.own_c(k) else LEAST


def _sig(k): return B._sig(k) + '|' + L._sig(k) + '|wish 8|%g|%g|%g|%g|%g|%g|%r' % (END_STEPS, END_NEAR, least(k), NECK, NECK_FAR, EASE, EASES)


_geo = {}


def _raw_lines(k, G, parent, where, mid):
    """every body's own line as lines.py finds it, as places of the ROTATED plate from the end where the body hangs on
    to the end opposite -> {body: line}. A line belongs to the body most of its inner places lie in; a body keeps its
    longest line."""
    ins = G['inside']; full = G['full']; step = G['step']; rot = B._rot(k); T = L.lines(k); got = {}
    for ln in T['lines']:
        if ln['long'] < least(k): continue
        z = ln['z'] * rot; m = len(z); inner = z[m // 5: m - m // 5]
        ix = np.clip(np.round((inner.real - G['x0']) / step).astype(int), 0, ins.shape[1] - 1)
        iy = np.clip(np.round((G['y0'] - inner.imag) / step).astype(int), 0, ins.shape[0] - 1)
        labs = full[iy, ix][ins[iy, ix]]
        if not len(labs): continue
        b = int(np.bincount(labs).argmax())
        if b in got and got[b][1] >= ln['long']: continue
        got[b] = (z, ln['long'])
    out = {}
    for b, (z, ln) in got.items():
        if b != mid and parent[b] and abs(z[-1] - where[b]) < abs(z[0] - where[b]): z = z[::-1].copy()
        out[b] = z
    return out


def _own_lines(k, G, parent, where, mid):
    """every body's own line (_raw_lines), made gentle enough to carry its body (_ease) -> {body: (line, share evened out)}"""
    ins = G['inside']; full = G['full']; step = G['step']
    boxes = ndi.find_objects(np.where(ins, full, 0)); out = {}
    for b, z in _raw_lines(k, G, parent, where, mid).items():
        sl = boxes[b - 1]
        if sl is None: out[b] = (z, 0.0); continue
        ys = np.arange(sl[0].start, sl[0].stop); xs = np.arange(sl[1].start, sl[1].stop)
        P = (G['x0'] + xs[None, :] * step) + 1j * (G['y0'] - ys[:, None] * step)
        out[b] = _ease(z, P, (full[sl] == b) & ins[sl], step)
    return out


def geo(k):
    """the flat fractal of row k, whole, on base's grid of the rotated plate:
        'x0', 'y0', 'step', 'inside', 'num'   as B.shape(k)
        'far'      the edge distance (units; 0 outside)          'rise'   the rounded height (units; 0 outside)
        'out'      how far a place outside is from the fractal (units; 0 inside)
        'full'     the number of the body at every place (outside the fractal: of the nearest body)
        'bodies'   for every body that has a line of LEAST or longer, by its number:
                     'line'     its own line as places of the ROTATED plate, from the end where it hangs on to the end
                                opposite (the middle body: from its root), made gentle enough to carry the body
                     'eased'    the share of its length the line's bends were evened out over (0: as lines.py has it)
                     'shown'    only if eased: the line as lines.py has it. That is the line that is drawn and that
                                the body stands on when upright (drawn(Bd)); the gentler one only says how far along
                                the line and how far from it a place of the body lies
                     'long', 'parent', 'at' (the pinch point with the parent), 'spine' (is it of the spine)
                     'up'       1: what lies to the left of the line goes up when the body is stood upright; -1: the right
                     'kids'     [(number, pinch point, 'side', 'end0' (at the line's beginning) or 'end1')]
                     'family'   the numbers of the body and of all that hangs on its sides; 'member': the same by number
                     'rigid', 'fl', 'fn', 'fo'   by number: is the body part of something that hangs on a side, and then
                                the place of this line where that hangs, the direction to the line's left there, and
                                how far to the left of the line its pinch point lies
                     (half_wide(Bd, G, b) adds 'ws', 'wl', 'wr': the body's half-widths to the left and to the
                                right of its line, at lengths along it)
                     'reach'    how high its family stands above the line at most when upright
                     'thick'    the biggest rounded height in its family
        'mid'      the middle body's number
    Worked out once and kept in cache\\wish_<k>.npz."""
    if k in _geo: return _geo[k]
    S = B.shape(k); step = S['step']; ins = S['inside']
    path = os.path.join(B.CACHE, 'wish_%d.npz' % k); Z = None
    if os.path.isfile(path):
        try:
            Z = dict(np.load(path, allow_pickle=False))
            if str(Z['sig']) != _sig(k): Z = None
        except Exception: Z = None
    G = {'k': k, 'x0': S['x0'], 'y0': S['y0'], 'step': step, 'inside': ins, 'num': S['num']}
    if Z is None:
        far = (ndi.distance_transform_edt(np.pad(ins, 1))[1:-1, 1:-1] * step).astype(np.float32)
        out = (ndi.distance_transform_edt(~ins) * step).astype(np.float32)
        full, parent, where, mid, size = _tree(S, out / step, _own_bodies(k) if L.own_c(k) else None); G['full'] = full
        own = _own_lines(k, G, parent, where, mid); ids = sorted(own)
        Z = {'sig': _sig(k), 'far': far, 'out': out, 'rise': rise(ins, step), 'full': full.astype(np.int32), 'parent': parent, 'where': where, 'mid': mid,
             'line_of': np.array(ids, np.int64), 'line_n': np.array([len(own[b][0]) for b in ids], np.int64), 'line_eased': np.array([own[b][1] for b in ids]),
             'line_z': np.concatenate([own[b][0] for b in ids]) if ids else np.zeros(0, complex)}
        os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'wish_%d.%d.part.npz' % (k, os.getpid()))
        np.savez_compressed(tmp, **Z); os.replace(tmp, path)
    G.update({'far': Z['far'], 'out': Z['out'], 'rise': Z['rise'], 'full': Z['full'], 'mid': int(Z['mid'])})
    full = G['full']; parent = Z['parent']; where = Z['where']; mid = G['mid']; n = len(parent) - 1
    kids = {}
    for q in range(1, n + 1):
        if parent[q]: kids.setdefault(int(parent[q]), []).append(q)
    bodies = {}; at0 = 0
    for b, m, share in zip(Z['line_of'].tolist(), Z['line_n'].tolist(), Z['line_eased'].tolist()):
        z = Z['line_z'][at0:at0 + m]; at0 += m
        bodies[b] = {'line': z, 'long': float(np.abs(np.diff(z)).sum()), 'eased': float(share), 'parent': int(parent[b]),
                     # a body with a line hangs where its line begins (the formula knows that place better than the grid does)
                     'at': complex(z[0]) if b != mid and parent[b] else complex(where[b])}
    for b, Bd in bodies.items():
        z = Bd['line']; near = max(END_STEPS * step, END_NEAR * Bd['long']); Bd['kids'] = []
        for q in kids.get(b, ()):
            at = bodies[q]['at'] if q in bodies else complex(where[q])
            e0, e1 = abs(at - z[0]), abs(at - z[-1])
            Bd['kids'].append((q, at, ('end0' if e0 <= e1 else 'end1') if min(e0, e1) <= near else 'side'))
    # which side of its line goes up when a body is stood upright: the middle body's left; a body of the spine keeps
    # the sense of the body it hangs on, so that bodies in one line stand up as one piece
    bodies[mid]['up'] = 1
    # the spine: from the middle body on, end to end
    spine = set(); front = [mid]
    while front:
        b = front.pop(); spine.add(b)
        for q, z, how in bodies.get(b, {}).get('kids', ()):
            if how != 'side' and q in bodies:
                bodies[q]['up'] = bodies[b]['up'] * (1 if how == 'end1' else -1); front.append(q)
    G['bodies'] = bodies; G['kids'] = kids; G['parent'] = parent; G['n'] = n
    if any(Bd['eased'] > 0 for Bd in bodies.values()):
        raw = _raw_lines(k, G, parent, where, mid)
        for b, Bd in bodies.items():
            if Bd['eased'] > 0 and b in raw: Bd['raw'] = raw[b]; Bd['shown'] = L.resample(raw[b], max(4, int(round(L.length(raw[b]) / L.STEP)) + 1))
    for b, Bd in bodies.items():
        Bd.setdefault('up', 1); Bd['spine'] = b in spine
        # a family: the body and everything under its side kids. What hangs on a side is rotated as it is, about the
        # line's direction at the place of the line nearest to where it hangs
        fam = [b]; rigid = np.zeros(n + 1, bool); fl = np.zeros(n + 1, complex); fn = np.zeros(n + 1, complex); fo = np.zeros(n + 1)
        for q, at, how in Bd['kids']:
            if how != 'side': continue
            sq, oq, _ok = chart(Bd, np.array([at])); sq = np.clip(sq, 0.0, Bd['long']); Lq, nq = on_line(Bd, sq); stack = [q]
            while stack:
                a = stack.pop(); fam.append(a); rigid[a] = True; fl[a] = Lq[0]; fn[a] = nq[0]; fo[a] = oq[0]; stack.extend(kids.get(a, ()))
        Bd['family'] = np.array(sorted(fam)); Bd['rigid'] = rigid; Bd['fl'] = fl; Bd['fn'] = fn; Bd['fo'] = fo
        member = np.zeros(n + 1, bool); member[Bd['family']] = True; Bd['member'] = member
    # (the places of a family, in the grid's order: found from the places of each body, which are looked up once for
    #  all; asking the whole grid anew for every body takes minutes on a finer grid)
    flat_in = np.flatnonzero(ins); lab_in = full.ravel()[flat_in]; by_lab = np.argsort(lab_in, kind='stable'); first = np.searchsorted(lab_in[by_lab], np.arange(n + 2))
    for b, Bd in bodies.items():
        got = [flat_in[by_lab[first[a]:first[a + 1]]] for a in Bd['family']]
        ys, xs = np.divmod(np.sort(np.concatenate(got)) if got else np.zeros(0, np.int64), ins.shape[1])
        if len(ys):
            sub = slice(None, None, max(1, len(ys) // 20000)); ys, xs = ys[sub], xs[sub]
            Bd['reach'] = float(np.abs(lay(Bd, (G['x0'] + xs * step) + 1j * (G['y0'] - ys * step), full[ys, xs])[2]).max()) + 2 * step
            Bd['thick'] = float(G['rise'][ys, xs].max())
        else: Bd['reach'] = 0.0; Bd['thick'] = 0.0
    _geo[k] = G; return G


def lay(Bd, P, lab, along=None):
    """how the places P (complex) of a body's family are stood up about its line. lab: the number of the body each
    place belongs to. -> (the place of the line, carried on straight, that each stands over; the direction to the
    line's left there; how far to the left of the line it lies). The body's own places are laid along the line place
    by place; what hangs on a side keeps its shape (see the head of this file). along: an array like P that is given
    the length along the line of the body's own places."""
    P = np.asarray(P, complex); r = Bd['rigid'][lab]; Lz = np.zeros(P.shape, complex); n = np.zeros(P.shape, complex); off = np.zeros(P.shape)
    if (~r).any():
        s_, b_, _ok = chart(Bd, P[~r]); Lz[~r], n[~r] = on_line(Bd, s_); off[~r] = b_
        if along is not None: along[~r] = s_
    if r.any():
        fl = Bd['fl'][lab[r]]; fn = Bd['fn'][lab[r]]; rel = P[r] - fl; t = -1j * fn
        Lz[r] = fl + (rel * np.conj(t)).real * t; n[r] = fn; off[r] = (rel * np.conj(fn)).real
    return Lz, n, off


def half_wide(Bd, G, b):
    """the half-widths of body b along its line: adds Bd['ws'] (lengths along the line), Bd['wl'] and Bd['wr'] (how
    far the body reaches to the left and to the right of its line there)"""
    if 'ws' in Bd: return
    step = G['step']; ys, xs = np.nonzero((G['full'] == b) & G['inside']); m = max(2, int(Bd['long'] / (3 * step)) + 1)
    ws = np.linspace(0.0, Bd['long'], m); wl = np.zeros(m); wr = np.zeros(m)
    if len(ys):
        s_, o_, _ok = chart(Bd, (G['x0'] + xs * step) + 1j * (G['y0'] - ys * step)); i = np.clip(np.round(s_ / Bd['long'] * (m - 1)).astype(int), 0, m - 1)
        np.maximum.at(wl, i, o_); np.maximum.at(wr, i, -o_)
        wl = ndi.gaussian_filter1d(ndi.maximum_filter1d(wl, 3), 1.0); wr = ndi.gaussian_filter1d(ndi.maximum_filter1d(wr, 3), 1.0)
    Bd['ws'], Bd['wl'], Bd['wr'] = ws, wl, wr


# ============================================================================== the line that is drawn; three ways to stand a bulb upright
# WAY 1: every place of a bulb's family goes up over the place of the own line nearest to it (lay).
# WAY 2: as way 1, but a side bulb is first slid along the own line: to the middle between the place under its own
#        hanging point and the place under that point's partner on the other side of the bulb, and to the mean of the
#        two heights. The bulb's own places follow: at the edge as far as the side bulbs there, at the line not at all.
# WAY 3: as way 2, and STRAIGHTENED: every arm of the bulb (the bulb's own line between two partner points, arms.py)
#        stands up as one straight upright line, over the middle between the places under its two ends and as high
#        either way as the mean of their two heights. A place of the bulb has two numbers by the arms (arms.coords):
#        the arm it lies on, and its share of that arm's length from the spine; it stands at that share of the upright
#        line. Each side bulb stands where its hanging point stands, rotated in the surface until the straight stretch
#        from its hanging point to the partner stands upright. Where a bulb has no arms (every point its own c: the
#        Mandelbrot set; a bulb the formula does not lay onto the middle bulb) the bulb's own places follow as in way 2.
#        THE UPRIGHT COPY SWELLS IN ITS OWN PAGE. The arms lie very unevenly in a flat bulb (on Twisted most of all), so
#        the flat solid's thickness, carried along place by place, would come out as pleats along the upright arms.
#        The upright copy of the bulb's own places is therefore as thick as the flat solid would be over a bulb of the
#        COPY's shape: over each place by how far that place is from the copy's own edge in the upright page
#        (sheet_far), through the flat solid's own profile (how high it stands over a place that far from the edge:
#        Scene._profile; for part B's shape, as high as the place is far from the edge, that is the distance itself).
#        What hangs on the bulb's sides keeps the thickness it has in the flat solid: it is carried as it is.
# Where the two sides of a bulb lie straight across its line from each other (Basilica, Rabbit), ways 1 and 2 are the
# same, and way 3 has the same outline and side bulbs; only the places inside the bulb go to their arms' straight lines.
WAYS = (1, 2, 3)
WAY = 1                              # the way a Scene stands bulbs upright, taken when it is made
PAIRS = 6                            # partner points of the middle bulb's edge: found to this many halvings of the way round it
PAIRS_ENDS = 6                       # ... and nearer the root and the far end than the first and the last row of them: to this many halvings more (_edge_ends)
BACK_MOST = 60                       # the formula takes a body onto the middle body in at most this many steps, or the body has no partner points
PAIR_NEAR = 6.0 * B.GRID             # a partner point found for a body lies within this many grid steps of the fractal's edge
SHIFT_N = 512                        # what ways 2 and 3 shift by is kept at this many lengths along a line,
SHIFT_SOFT = 0.012                   # evened out over this share of the line's length
NET_SOFT = 0.02                      # ... and evens the heights out along the line over this share of its length (_net_tables)
NET_N = 1025                         # way 3 keeps where an arm stands and how high at this many arms from the root to the far end
STRAIGHT = 'straight 3'              # what way 3 does with the arms: part of the name of what is kept of a way 3 result (way_sig)
ENDS = 'ends'                        # the rows of partner points nearer a bulb's two ends (_edge_ends): part of the name of what is kept of a way 2 or way 3 result


def way_sig(way):
    """what the name of a kept result of standing bulbs upright in `way` carries beside the way's number: the rows of
    partner points ways 2 and 3 go by, and way 3's straightening (lie.py's grids, the slides' label places)"""
    return ('|%s %d' % (ENDS, PAIRS_ENDS) if int(way) >= 2 else '') + ('|' + STRAIGHT if int(way) >= 3 else '')


def drawn(Bd):
    """the body's own line as it is drawn, and as the body stands on it when upright: as lines.py finds it"""
    return Bd.get('shown', Bd['line'])


def _shown(Bd):
    """for a body whose line was made gentler: (the line as lines.py finds it, as a line for on_line; lengths along the
    gentler line; the lengths along the other that belong to them). Both lines run through the same places in the
    same order (_even), so a length along one has its length along the other, with no jump."""
    if '_shown' not in Bd:
        raw = Bd['raw']; ev = _even(raw, Bd['eased']); z = Bd['shown']; Bs = {'line': z, 'long': float(np.abs(np.diff(z)).sum())}
        s = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(ev)))]); t = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(raw)))])
        s = s * (Bd['long'] / s[-1]); t = t * (Bs['long'] / t[-1])
        Bd['_shown'] = (Bs, np.r_[-EXT, s, Bd['long'] + EXT], np.r_[-EXT, t, Bs['long'] + EXT])
    return Bd['_shown']


def _over(Bd, s):
    """the place of the drawn line that belongs to the length s along the body's line, and the direction to its left there"""
    if 'shown' not in Bd: return on_line(Bd, s)
    Bs, xs, ys = _shown(Bd); return on_line(Bs, np.interp(np.asarray(s, float), xs, ys))


_edge = {}


def _edge_pairs(k):
    """the partner points of the middle bulb's edge, as places of the fractal's own plane (not rotated): (the points
    of the left side, their partners on the right), from the root to the end opposite, the two ends not among them.
    The 2D formula takes the edge of the middle bulb round onto itself, twice round for once. Counted from the root
    (where the bulb hangs on) both ways round the edge, a point of one side and the point of the other side with the
    same count are partners. The points are found by steps back from the root."""
    if k in _edge: return _edge[k]
    c = B.F[k]['c']; cyc = L.cycle(c); p = cyc['p']; m = cyc['m']; r = L.root(c, cyc); raw = L.lines(k)['lines'][0]['z']

    def back_round(w):
        """the two points of the middle bulb's edge that one round of the cycle brings to w"""
        z = w
        for j in range(p - 1, 0, -1):                                       # into the bulb of the cycle before, each time
            q = np.sqrt(z - c); z = q if abs(q - m[j]) <= abs(q + m[j]) else -q
        q = np.sqrt(z - c); return q, -q

    def side(z):                                                            # left of the middle bulb's line: +
        i = int(np.argmin(np.abs(raw - z))); best = None
        for j in (max(i - 1, 0), min(i, len(raw) - 2)):
            e = raw[j + 1] - raw[j]; t = min(1.0, max(0.0, ((z - raw[j]) * np.conj(e)).real / abs(e) ** 2)); off = z - raw[j] - t * e
            if best is None or abs(off) < best[0]: best = (abs(off), (np.conj(e) * off).imag)
        return best[1]

    a, b = back_round(complex(r)); other = a if abs(a - r) > abs(b - r) else b
    pts = {0.0: complex(r), 0.5: other}; level = [(0.5, other)]
    for lev in range(2, PAIRS + 1):
        new = []
        for t, w in level:
            a, b = back_round(w); lo, hi = (a, b) if side(a) > side(b) else (b, a)
            pts[t / 2.0] = lo; pts[t / 2.0 + 0.5] = hi; new += [(t / 2.0, lo), (t / 2.0 + 0.5, hi)]
        level = new
    tt = [i / 2.0 ** PAIRS for i in range(1, 2 ** (PAIRS - 1))]
    _edge[k] = (np.array([pts[t] for t in tt]), np.array([pts[1.0 - t] for t in tt])); return _edge[k]


_ends = {}


def _edge_ends(k):
    """the partner points of the middle bulb's edge that lie nearer the root than the first row of _edge_pairs and
    nearer the end opposite than the last row -> (their row numbers, counted on between the rows: a half, a quarter
    ... of a row from the root, and as far from the last row number; the points of the left side; their partners on
    the right), the row numbers going up, as places of the fractal's own plane.
    The rows of _edge_pairs lie evenly round the edge by the formula's own count, and that count is not length: the
    edge between the root and the first row is a sizeable part of the bulb (a twentieth of the Basilica's length, a
    fifth of Twisted's, as much again at the far end), and nothing was known of it. Every halving of the count goes
    the same share nearer the root, so a few more points say where that stretch of the edge lies. They are found as
    the others are: by one more step back each, from the first row's two points, taking the point nearer the root;
    the other point of each step back is the partner point as near the far end."""
    if k in _ends: return _ends[k]
    c = B.F[k]['c']; cyc = L.cycle(c); p = cyc['p']; m = cyc['m']; r = complex(L.root(c, cyc)); zl, zr = _edge_pairs(k); last = len(zl) + 1

    def back_round(w):
        z = w
        for j in range(p - 1, 0, -1):
            q = np.sqrt(z - c); z = q if abs(q - m[j]) <= abs(q + m[j]) else -q
        q = np.sqrt(z - c); return q, -q
    A, R_ = complex(zl[0]), complex(zr[0]); xs, ls, rs = [], [], []
    for n in range(1, PAIRS_ENDS + 1):
        a1, a2 = back_round(A); b1, b2 = back_round(R_); A, D = (a1, a2) if abs(a1 - r) <= abs(a2 - r) else (a2, a1); R_, C = (b1, b2) if abs(b1 - r) <= abs(b2 - r) else (b2, b1)
        xs += [2.0 ** -n, last - 2.0 ** -n]; ls += [A, C]; rs += [R_, D]
    o = np.argsort(xs); _ends[k] = (np.array(xs)[o], np.array(ls)[o], np.array(rs)[o]); return _ends[k]


def _cinterp(x, xs, zs): return np.interp(x, xs, zs.real) + 1j * np.interp(x, xs, zs.imag)


def pairs(G, b):
    """the partner points of the edge of body b, seen from its line -> None (none found), or a dict of rows in the
    line's order, the line's two ends the first and the last of each:
        'zl', 'zr'   the points of the left side and their partners on the right (ROTATED plate)
        'sl', 'sr'   the lengths along the line straight under them           'ol', 'or'   how far from the line they lie
        'cc'         the middle between sl and sr          'wm'   the mean of ol and or          'x'   their numbers
        's'          lengths along the line, evenly, and at them what ways 2 and 3 shift the edge of the left and of
                     the right side by: 'dsl', 'dsr' along the line (to cc), 'dbl', 'dbr' away from it (to wm)
        'X', 'ZL', 'ZR', 'SL', 'SR', 'OL', 'OR', 'CC', 'WM'   the same rows with the rows nearer the two ends among
                     them (_edge_ends: 'X' their numbers, a half, a quarter ... of a row from either end): what the
                     shifts above, the arms' net (arms.py) and way 3's tables (_net_tables) are made from
    The formula takes every body onto the middle body in some steps, edge onto edge and line onto line: the partner
    points of the body are the points that go to partner points of the middle body (_edge_pairs). They are found by
    the same steps back, each time into the body the way goes through."""
    Bd = G['bodies'][b]
    if '_pairs' in Bd: return Bd['_pairs']
    k = G['k']; rot = B._rot(k); c = B.F[k]['c']; step = G['step']; mid = G['mid']; Bd['_pairs'] = None; own = L.own_c(k)
    ex = np.zeros(0); el = er = np.zeros(0, complex)
    if not own: zl, zr = _edge_pairs(k); ex, el, er = _edge_ends(k)

    def body_at(z):
        w = z * rot; ix = int(round((w.real - G['x0']) / step)); iy = int(round((G['y0'] - w.imag) / step))
        if not (0 <= iy < G['inside'].shape[0] and 0 <= ix < G['inside'].shape[1]) or not G['inside'][iy, ix]: return -1
        return int(G['full'][iy, ix])
    if own:
        # every point its own c (mlines.py): a bulb's partner points are the points of its edge at the same angle on
        # either side of its root, and its line knows them. The line of body b: the one whose bulb has its middle in b
        if '_own_pairs' not in G: G['_own_pairs'] = {}; [G['_own_pairs'].setdefault(body_at(ln['mid']), ln) for ln in sorted(L.lines(k)['lines'], key=lambda e: -e['long'])]
        ln = G['_own_pairs'].get(b)
        if ln is None: return None
        zl, zr = ln['pl'], ln['pr']
    elif b != mid:
        way = [complex(Bd['line'][len(Bd['line']) // 2] / rot)]              # a place inside the body, and where the formula takes it
        while body_at(way[-1]) != mid:
            if len(way) > BACK_MOST or abs(way[-1]) > 4: return None
            way.append(way[-1] ** 2 + c)
        for ref in way[-2::-1]:
            q = np.sqrt(zl - c); zl = np.where(np.abs(q - ref) <= np.abs(q + ref), q, -q)
            q = np.sqrt(zr - c); zr = np.where(np.abs(q - ref) <= np.abs(q + ref), q, -q)
            q = np.sqrt(el - c); el = np.where(np.abs(q - ref) <= np.abs(q + ref), q, -q)
            q = np.sqrt(er - c); er = np.where(np.abs(q - ref) <= np.abs(q + ref), q, -q)
    zl = zl * rot; zr = zr * rot; el = el * rot; er = er * rot; nrow = len(zl) + 1
    sl, ol, _ = chart(Bd, zl); sr, orr, _ = chart(Bd, zr)
    # are they points of this body's edge? Each lies near the fractal's edge, with a place of the body close by
    both = np.concatenate([zl, zr]); Hh, Ww = G['inside'].shape; r = int(math.ceil(PAIR_NEAR)); good = np.zeros(len(both), bool)
    ix = np.clip(np.round((both.real - G['x0']) / step).astype(int), 0, Ww - 1); iy = np.clip(np.round((G['y0'] - both.imag) / step).astype(int), 0, Hh - 1)
    for i in range(len(both)):
        sl_ = (slice(max(iy[i] - r, 0), iy[i] + r + 1), slice(max(ix[i] - r, 0), ix[i] + r + 1))
        good[i] = max(G['far'][iy[i], ix[i]], G['out'][iy[i], ix[i]]) <= PAIR_NEAR * step and bool(((G['full'][sl_] == b) & G['inside'][sl_]).any())
    if good.mean() < 0.9: return None
    if np.mean(ol) < np.mean(orr): zl, zr, sl, sr, ol, orr = zr, zl, sr, sl, orr, ol; el, er = er, el
    if sl[0] + sr[0] > sl[-1] + sr[-1]: zl, zr, sl, sr, ol, orr = zl[::-1], zr[::-1], sl[::-1], sr[::-1], ol[::-1], orr[::-1]; ex, el, er = nrow - ex[::-1], el[::-1], er[::-1]
    Lg = Bd['long']; z = Bd['line']; eps = min(0.004, 0.02 * Lg); n0 = on_line(Bd, np.array([0.0]))[1][0]; n1 = on_line(Bd, np.array([Lg]))[1][0]

    def on(a): return np.maximum.accumulate(np.clip(a, 0.0, Lg))
    K = {'zl': np.r_[z[0] + eps * n0, zl, z[-1] + eps * n1], 'zr': np.r_[z[0] - eps * n0, zr, z[-1] - eps * n1],
         'sl': np.r_[0.0, on(sl), Lg], 'sr': np.r_[0.0, on(sr), Lg], 'ol': np.r_[0.0, np.maximum(ol, 0.0), 0.0], 'or': np.r_[0.0, np.maximum(-orr, 0.0), 0.0]}
    K['cc'] = 0.5 * (K['sl'] + K['sr']); K['wm'] = 0.5 * (K['ol'] + K['or']); K['x'] = np.arange(len(K['sl']), dtype=float)
    # the rows nearer the two ends among them. One of those is left out where it is no use: a point that is not on this body's
    # edge, or the two of a row no farther from the end than two places of the grid (a small bulb)
    X = K['x']; ZL, ZR = K['zl'], K['zr']; SLr = np.r_[0.0, sl, Lg]; SRr = np.r_[0.0, sr, Lg]; OLr = np.r_[0.0, ol, 0.0]; ORr = np.r_[0.0, orr, 0.0]
    if len(ex):
        se, oe, _ = chart(Bd, el); sre, ore, _ = chart(Bd, er); both = np.concatenate([el, er]); goode = np.zeros(len(both), bool)
        ix = np.clip(np.round((both.real - G['x0']) / step).astype(int), 0, Ww - 1); iy = np.clip(np.round((G['y0'] - both.imag) / step).astype(int), 0, Hh - 1)
        for i in range(len(both)):
            sl_ = (slice(max(iy[i] - r, 0), iy[i] + r + 1), slice(max(ix[i] - r, 0), ix[i] + r + 1))
            goode[i] = max(G['far'][iy[i], ix[i]], G['out'][iy[i], ix[i]]) <= PAIR_NEAR * step and bool(((G['full'][sl_] == b) & G['inside'][sl_]).any())
        mid_ = 0.5 * (np.clip(se, 0.0, Lg) + np.clip(sre, 0.0, Lg)); use = goode[:len(el)] & goode[len(el):] & (mid_ > 2.0 * step) & (mid_ < Lg - 2.0 * step)
        if use.any():
            o = np.argsort(np.r_[X, ex[use]], kind='stable'); X = np.r_[X, ex[use]][o]; ZL = np.r_[ZL, el[use]][o]; ZR = np.r_[ZR, er[use]][o]
            SLr = np.r_[SLr, se[use]][o]; SRr = np.r_[SRr, sre[use]][o]; OLr = np.r_[OLr, oe[use]][o]; ORr = np.r_[ORr, ore[use]][o]
    K['X'] = X; K['ZL'] = ZL; K['ZR'] = ZR; K['SL'] = on(SLr); K['SR'] = on(SRr); K['OL'] = np.maximum(OLr, 0.0); K['OR'] = np.maximum(-ORr, 0.0)
    K['SL'][-1] = K['SR'][-1] = Lg; K['OL'][0] = K['OL'][-1] = K['OR'][0] = K['OR'][-1] = 0.0; K['CC'] = 0.5 * (K['SL'] + K['SR']); K['WM'] = 0.5 * (K['OL'] + K['OR'])
    # what ways 2 and 3 shift by, at lengths along the line: without the corners of a row of points, and nothing at the two ends
    s = np.linspace(0.0, Lg, SHIFT_N); t = s / Lg; K['s'] = s

    def soft(a): a = ndi.gaussian_filter1d(a, SHIFT_SOFT * SHIFT_N, mode='nearest'); return a - (a[0] + (a[-1] - a[0]) * t)
    K['dsl'] = soft(np.interp(s, K['SL'], K['CC']) - s); K['dsr'] = soft(np.interp(s, K['SR'], K['CC']) - s)
    K['dbl'] = soft(np.interp(s, K['SL'], K['WM'] - K['OL'])); K['dbr'] = soft(np.interp(s, K['SR'], K['WM'] - K['OR']))
    Bd['_pairs'] = K; return K


def plan(G, b, way):
    """how the family of body b is stood upright in the way `way` -> None: as lay() has it (way 1, on a line that is
    drawn as it is), or a dict. By body number, for everything that hangs on a side of b:
        'C', 'DL'    it is measured from the place C: along the line across DL, and how far to the side DL
        'F', 'AD'    and stands over the place F of the drawn line, what was measured along laid in the direction AD
        'TW'         the angle from across DL to AD                  'HANG'   how far to the side its hanging point is
    and 'K': the partner points the body's own places are shifted by (pairs), or None; 'NET': None, or (way 3, a
    bulb with arms) where the arm x stands and how high: {'x', 'S', 'H'} (_net_tables)."""
    Bd = G['bodies'][b]; key = '_plan%d' % way
    if key in Bd: return Bd[key]
    K = pairs(G, b) if way > 1 else None
    if K is None and 'shown' not in Bd: Bd[key] = None; return None
    NET = None
    if way >= 3 and K is not None and not L.own_c(G['k']):
        import arms as AR                                                  # (arms.py takes its partner points from here)
        if G.get('_net_busy'): raise RuntimeError('wish.plan: way 3 is asked for while the arms are being worked out')
        if AR.net(G) is not None and AR._steps(G, b) is not None: NET = _net_tables(Bd, K)
    kids = G['kids']; C = Bd['fl'].copy(); DL = Bd['fn'].copy(); F = Bd['fl'].copy(); AD = -1j * Bd['fn']; HANG = Bd['fo'].copy()
    for q, at, kind in Bd['kids']:
        if kind != 'side': continue
        s_, o_, _ok = chart(Bd, np.array([at])); s_ = float(np.clip(s_[0], 0.0, Bd['long'])); left = o_[0] >= 0; side = 1.0 if left else -1.0
        c = Bd['fl'][q]; dl = Bd['fn'][q]; hang = Bd['fo'][q]; sf = s_
        if K is not None:
            sf = s_ + float(np.interp(s_, K['s'], K['dsl'] if left else K['dsr'])); g = side * float(np.interp(s_, K['s'], K['dbl'] if left else K['dbr'])); d = 0j
            if way >= 3:
                x = float(np.interp(s_, K['sl'] if left else K['sr'], K['x']))
                if NET is not None:                                        # it stands where its hanging point stands: at the end of the arm that point lies on
                    x = float(AR.coords(G, b, np.array([at]))[0][0]); sf = float(np.interp(x, NET['x'], NET['S'])); g = side * float(np.interp(x, NET['x'], NET['H'])) - hang
                d = complex(_cinterp(x, K['X'], K['ZL']) - _cinterp(x, K['X'], K['ZR'])); d = d / max(abs(d), 1e-12)
            if way >= 3 and (d * np.conj(dl)).real > 0.2: hang = hang + g; dl = d; c = at - hang * d      # the stretch to the partner stands upright
            else: c = c - g * dl; hang = hang + g
        f, nn = _over(Bd, np.array([sf])); stack = [q]
        while stack:
            a = stack.pop(); C[a] = c; DL[a] = dl; F[a] = f[0]; AD[a] = -1j * nn[0]; HANG[a] = hang; stack.extend(kids.get(a, ()))
    A0 = -1j * DL; TW = np.where(np.abs(A0) > 0, np.angle(AD / np.where(np.abs(A0) > 0, A0, 1.0)), 0.0)
    Bd[key] = {'C': C, 'DL': DL, 'F': F, 'AD': AD, 'TW': TW, 'HANG': HANG, 'K': K, 'NET': NET}; return Bd[key]


def net_numbers(last, n):
    """the arms a table is kept at: n of them evenly from the root (0) to the far end (last), and more of them towards
    either end, where the rows of partner points lie closer and closer together (_edge_ends) -> their numbers, going up"""
    fine = 2.0 ** -(np.arange(4 * (PAIRS_ENDS + 2) + 1) / 4.0); return np.unique(np.r_[np.linspace(0.0, float(last), n), fine, float(last) - fine])


def _net_tables(Bd, K):
    """way 3, for a bulb with arms: where the arm x stands and how high (x: the row of pairs, counted on between the
    rows) -> {'x': the arms' numbers from the root to the far end (net_numbers), 'S': how far along the body's line the arm stands (the
    middle between the places under its two ends: 'cc', always on from row to row), 'H': how high it stands either
    way (the mean of its two ends' heights: 'wm')}; between the rows without a corner. The heights are evened out
    along the line over NET_SOFT of its length: where many rows stand close together (Twisted: most of them over the
    middle third of the line) the copy's edge would else go up and down from row to row like the teeth of a saw"""
    from scipy.interpolate import PchipInterpolator
    x = K['X']; last = float(x[-1]); Lg = float(Bd['long']); cc = np.maximum.accumulate(K['CC']) + 1e-4 * Lg * x / last; cc = cc * (Lg / cc[-1]); xs = net_numbers(last, NET_N)
    S = PchipInterpolator(x, cc)(xs); H = np.maximum(PchipInterpolator(x, K['WM'])(xs), 0.0)
    if NET_SOFT > 0 and Lg > 0:
        n = 4 * NET_N; u = np.linspace(0.0, Lg, n); hu = np.interp(u, S, H); sg = NET_SOFT * (n - 1); pad = int(4 * sg) + 1
        ext = np.r_[-hu[pad:0:-1], hu, -hu[-2:-pad - 2:-1]]                    # (past either end as on this side, upside down: the edge still comes down to the line there)
        H = np.maximum(np.interp(S, u, ndi.gaussian_filter1d(ext, sg, mode='nearest')[pad:pad + n]), 0.0); H[0] = H[-1] = 0.0
    return {'x': xs, 'S': S, 'H': H}


def sheet_far(N, s1, b1):
    """way 3: how far the place that stands s1 along a bulb's line and b1 high in the bulb's upright copy is from the
    copy's own edge, measured in the upright page (N: the plan's 'NET') -> the distances (0: on the edge or beyond)"""
    s1 = np.asarray(s1, float); hb = np.abs(np.asarray(b1, float)); S, H = N['S'], N['H']; out = np.zeros(s1.shape)
    if '_tree' not in N:
        from scipy.spatial import cKDTree
        N['_tree'] = cKDTree(np.stack([S, H], -1))
    ins = (s1 > S[0]) & (s1 < S[-1]) & (hb < np.interp(s1, S, H))
    if ins.any():
        px, py = s1[ins], hb[ins]; i = N['_tree'].query(np.stack([px, py], -1))[1]; best = np.full(len(i), np.inf)
        for j in (np.clip(i - 1, 0, len(S) - 2), np.clip(i, 0, len(S) - 2)):    # the two stretches of the edge that meet at its nearest place
            ax, ay = S[j], H[j]; dx, dy = S[j + 1] - ax, H[j + 1] - ay; t = np.clip(((px - ax) * dx + (py - ay) * dy) / np.maximum(dx * dx + dy * dy, 1e-30), 0.0, 1.0)
            best = np.minimum(best, np.hypot(px - ax - t * dx, py - ay - t * dy))
        out[ins] = best
    return out


def shifted(G, b, Pl, s0, b0, P=None):
    """a place of body b that lies s0 along its line and b0 to the left of it in the flat fractal (P: the place
    itself, where the caller has it) -> (how far along and to the left it lies when the plan Pl has stood the body
    upright, the body's half-width there)"""
    Bd = G['bodies'][b]; s0 = np.asarray(s0, float); b0 = np.asarray(b0, float); s1, b1 = s0, b0; K = Pl['K'] if Pl is not None else None; half_wide(Bd, G, b)
    wd = np.where(b0 >= 0, np.interp(s0, Bd['ws'], Bd['wl']), np.interp(s0, Bd['ws'], Bd['wr'])); N = Pl.get('NET') if Pl is not None else None
    if N is not None:                                                      # way 3: on the arm's straight upright line, at the place's share of the arm
        import arms as AR
        if P is None: Lz, n = on_line(Bd, s0); P = Lz + b0 * n
        x, lam = AR.coords(G, b, np.asarray(P, complex)); on = (s0 >= 0) & (s0 <= Bd['long'])
        s1 = np.where(on, np.interp(x, N['x'], N['S']), s0); b1 = np.where(on, lam * np.interp(x, N['x'], N['H']), b0)
    elif K is not None:
        left = b0 >= 0; f = np.where((s0 >= 0) & (s0 <= Bd['long']), np.clip(np.abs(b0) / np.maximum(wd, 1e-9), 0.0, 1.0), 0.0)
        b1 = b0 + f * np.where(left, np.interp(s0, K['s'], K['dbl']), -np.interp(s0, K['s'], K['dbr']))
        s1 = s0 + f * np.where(left, np.interp(s0, K['s'], K['dsl']), np.interp(s0, K['s'], K['dsr']))
    return s1, b1, wd


def arm_stands(G, b, way, x, lam):
    """where the places at the shares lam of the arm x of body b (arms.py) stand when approach `way` has stood the
    body upright -> None (the approach does not go by the arms, or the body has none), or (how far along the body's
    line, how high): one straight upright line"""
    Pl = plan(G, b, way); N = Pl.get('NET') if Pl is not None else None
    if N is None: return None
    lam = np.asarray(lam, float); x = np.broadcast_to(np.asarray(x, float), lam.shape); return np.interp(x, N['x'], N['S']), lam * np.interp(x, N['x'], N['H'])


def upright(G, b, way, P):
    """the plate places P of body b itself, as approach `way` stands the body upright (the xz copy) -> (how far
    along the body's line and how far to its left each lies in the flat fractal; the same in the upright copy:
    how far along the line it stands, and how high)"""
    Bd = G['bodies'][b]; s0, b0, _ok = chart(Bd, np.asarray(P, complex)); s1, b1, _wd = shifted(G, b, plan(G, b, way), s0, b0, P)
    return s0, b0, s1, b1


_TORN = {}                           # which patches of a piece are torn, asked once (Scene._mesh), by piece and way


def _rise(L0, n0, b0, L1, n1, b1, h, tau, cs, sn, fac=1.0, hu=None):
    """a place of a body while the body is stood up by the share tau (cs, sn: the cosine and the sine of the rotation,
    the sine with the side that goes up). Flat it lies b0 to the left (direction n0) of the place L0 of the body's
    line; upright it stands b1 high over the place L1 of the drawn line, whose left is n1; h: how far out of the
    body's surface it is. The place it stands over goes evenly from L0 to L1, and what it has to the side goes up a
    quarter circle. Where L0 is L1 and b0 is b1 this is the rotation about the line; in every case the places of all
    shares are sums of the places of four shares, which is what the 3D view plays a rotation from (cslide.blends).
    hu: how far out of the body's surface it is when the body is upright, where that is not h (way 3: the upright
    copy swells in its own page); on the way up it goes from the one to the other along a quarter of an oval.
    -> (plate places, heights)"""
    return L0 + tau * (L1 - L0) + cs * fac * b0 * n0 - sn * (h if hu is None else hu) * n1, sn * fac * b1 + cs * h


# ================================================================================================ a line and the places round it
EXT = 0.6                            # a line is carried on straight past each end by this (units), so that places beyond an end have a place along it


# A line is kept as places about lines.STEP apart with straight stretches between them: three steps of the pictures'
# grid, which no picture can tell from a curve. On a finer grid (base.GRID) every stretch would show on an upright
# wall as a flat face, with a small step where the direction to the left changes at its end. So there the places of
# space are found from the line rounded through the same places (a cubic through them), LINE_FINE short stretches to
# each stretch, with the direction to the left going evenly from one short stretch to the next. Whether a line has
# to be made gentler (_ease) is still asked of the straight stretches, so that the same lines are drawn at every grid.
LINE_FINE = 1 if B.GRID <= 1 else 4 * B.GRID


def _long_line(Bd, fine=True):
    """the body's line carried on straight past both ends: (places, the length along of each, the length at which the body's line begins)"""
    key = '_extf' if fine and LINE_FINE > 1 else '_ext'
    if key not in Bd:
        z = Bd['line']; g = Bd['long'] / (len(z) - 1); m = int(math.ceil(EXT / g))
        t0 = (z[1] - z[0]) / abs(z[1] - z[0]); t1 = (z[-1] - z[-2]) / abs(z[-1] - z[-2])
        zz = np.concatenate([z[0] - t0 * g * np.arange(m, 0, -1), z, z[-1] + t1 * g * np.arange(1, m + 1)])
        s = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(zz)))]) - m * g
        if key == '_extf':
            from scipy.interpolate import CubicSpline
            x = np.arange(len(zz), dtype=float); xf = np.arange((len(zz) - 1) * LINE_FINE + 1) / float(LINE_FINE)
            zz = CubicSpline(x, zz.real, bc_type='natural')(xf) + 1j * CubicSpline(x, zz.imag, bc_type='natural')(xf); s = np.interp(xf, x, s)
        Bd[key] = (zz, s)
    return Bd[key]


def chart(Bd, p, fine=True):
    """flat places p (complex array, rotated plate) seen from the body's line: -> (s, b, ok): how far along the line
    the nearest place of it lies (0 at the end the body hangs on; less than 0 or more than its length: beyond an
    end, on the line carried on straight), how far the place is from the line (left of its direction: +), and
    whether it lies within reach of the line (not beyond the carried-on ends). fine=False: from the line's straight
    stretches at every grid (see LINE_FINE)."""
    from scipy.spatial import cKDTree
    zz, s = _long_line(Bd, fine); kd = '_kdf' if fine and LINE_FINE > 1 else '_kd'
    if kd not in Bd: Bd[kd] = cKDTree(np.c_[zz.real, zz.imag])
    p = np.asarray(p, complex); flat = p.ravel(); _, i = Bd[kd].query(np.c_[flat.real, flat.imag]); n = len(zz)
    best = np.full(len(flat), np.inf); bs = np.zeros(len(flat)); bd = np.zeros(len(flat))
    for a in (np.maximum(i - 1, 0), np.minimum(i, n - 2)):
        e = zz[a + 1] - zz[a]; t = np.clip(((flat - zz[a]) * np.conj(e)).real / np.abs(e) ** 2, 0, 1)
        off = flat - zz[a] - t * e; dist = np.abs(off); better = dist < best
        best = np.where(better, dist, best); bs = np.where(better, s[a] + t * (s[a + 1] - s[a]), bs)
        bd = np.where(better, np.where((np.conj(e) * off).imag >= 0, dist, -dist), bd)
    ok = (bs > s[0] + 1e-9) & (bs < s[-1] - 1e-9)
    return bs.reshape(p.shape), bd.reshape(p.shape), ok.reshape(p.shape)


def on_line(Bd, s):
    """the place at the length s along the body's line (carried on straight past its ends) and the direction to its left there"""
    zz, ss = _long_line(Bd); s = np.asarray(s, float); g = ss[1] - ss[0]
    x = np.clip((s - ss[0]) / g, 0, len(zz) - 1.000001); i = x.astype(int); f = x - i
    z = zz[i] + f * (zz[i + 1] - zz[i])
    # the direction is taken from places a little apart, so that it does not jump from one stretch to the next
    w = max(2, int(round(0.012 / g)))

    def over(j):
        t = zz[np.clip(j + 1 + w, 0, len(zz) - 1)] - zz[np.clip(j - w, 0, len(zz) - 1)]; return t / np.maximum(np.abs(t), 1e-300)

    if LINE_FINE > 1:                 # and goes evenly from the middle of one short stretch to the middle of the next
        j = np.floor(x - 0.5).astype(int); f = x - 0.5 - j; t = (1.0 - f) * over(j) + f * over(j + 1); t = t / np.maximum(np.abs(t), 1e-300)
    else: t = over(i)
    return z, 1j * t


# ============================================================================================================ the view
MID = (480, 300)                     # where the middle of the flat fractal stands in the finished frame
WIDE, HIGH = 880.0, 520.0            # the room the picture may take in the finished frame
_fits = {}


def fit(k):
    """how the whole of fractal k is shown: (picture points to a unit, the plate place that stands at MID). The same
    for every height of the eye, so that nothing jumps while the eye comes down: the flat fractal has room from
    straight above, and from the lowered eye the upright copies of the spine have room above and below it."""
    if k in _fits: return _fits[k]
    G = geo(k); ys, xs = np.nonzero(G['inside']); step = G['step']
    x0, x1 = G['x0'] + xs.min() * step, G['x0'] + xs.max() * step; y0, y1 = G['y0'] - ys.max() * step, G['y0'] - ys.min() * step
    e = math.radians(EYE); up = 0.0; lo = 0.0; yc = (y0 + y1) / 2.0
    for b, Bd in G['bodies'].items():
        if not Bd['spine']: continue
        base = -(Bd['line'].imag - yc) * math.sin(e)                       # where the line lies in the picture, in units down from MID
        up = max(up, float((-base).max()) + Bd['reach'] * math.cos(e)); lo = max(lo, float(base.max()) + Bd['reach'] * math.cos(e))
    flat = (y1 - y0) / 2.0
    pxu = min(WIDE / (x1 - x0), HIGH / (2 * flat), HIGH / (2 * max(up, lo, flat * math.sin(e))))
    _fits[k] = (float(int(pxu)), ((x0 + x1) / 2.0, yc)); return _fits[k]


class View:
    """Where a place of space goes in a frame, for the whole fractal: base's View with a measure of its own. k: the
    fractal; el: degrees the eye stands above the plate (90: straight above). Places are in DRAWN points.
    pane: (from, to) across the finished picture, when the picture is split into two views side by side: this view
    has that stretch (its `mid` is then the middle of the stretch); the 3D view of the page draws each in its stretch.
    az: degrees the eye stands round to the side, about the upright line through the view's centre (0: it looks
    straight along the plate's own way up the picture)."""
    def __init__(self, k, el=EYE, pxu=None, mid=MID, centre=None, pane=None, az=0.0):
        f = fit(k); self.k = k; self.row = B.F[k]; self.el = float(el); self.e = math.radians(self.el)
        self.pxu = float(pxu or f[0]); self.u = self.pxu * SS; self.mid = tuple(mid)
        self.pane = None if pane is None else (float(pane[0]), float(pane[1]))      # the picture is split: this view has the stretch from pane[0] to pane[1] across it (finished points)
        self.xc, self.yc = centre or f[1]; self.rot = B._rot(k); self.sin, self.cos = math.sin(self.e), math.cos(self.e)
        self.az = float(az); self.ca, self.sa = math.cos(math.radians(self.az)), math.sin(math.radians(self.az))

    def across(self, x, y):
        """a place of the rotated plate (x, y) as the eye has it: (across the picture, away from the eye), in units from the view's centre"""
        dx = np.asarray(x) - self.xc; dy = np.asarray(y) - self.yc
        if self.az == 0.0: return dx, dy
        return dx * self.ca - dy * self.sa, dx * self.sa + dy * self.ca

    def pxy(self, p, up=0.0):
        """a place p of the ROTATED plate (complex, or an array), up units above it -> (x, y) drawn points"""
        p = np.asarray(p); ax, ay = self.across(p.real, p.imag)
        return self.mid[0] * SS + ax * self.u, self.mid[1] * SS - ay * self.u * self.sin - np.asarray(up) * self.u * self.cos

    def far(self, p, up=0.0):
        """how far the place is from the eye (units; only differences count)"""
        p = np.asarray(p); return self.across(p.real, p.imag)[1] * self.cos - np.asarray(up) * self.sin

    def xy(self, z, up=0.0): return self.pxy(np.asarray(z) * self.rot, up)

    def pts(self, z, up=0.0):
        sx, sy = self.xy(z, up); return list(zip(np.atleast_1d(sx).tolist(), np.atleast_1d(sy).tolist()))

    def at(self, z, up=0.0):
        sx, sy = self.xy(z, up); return float(sx), float(sy)

    def ppts(self, p, up=0.0):
        sx, sy = self.pxy(p, up); return list(zip(np.atleast_1d(sx).tolist(), np.atleast_1d(sy).tolist()))

    def on_plate(self, a):
        """the direction at angle a (radians) across the picture's plate, as a step of the fractal's own plane of length 1 (as base's View gives it)"""
        return complex(math.cos(a), math.sin(a)) * complex(self.ca, -self.sa) / self.rot


# ========================================================================================================== the drawing
LIGHT = np.array([-0.40, -0.45, 0.80]) / math.sqrt(0.40 ** 2 + 0.45 ** 2 + 0.80 ** 2)     # where the light comes from: the front left, above
APART = 0.62                         # the places a surface is drawn from are at most this many drawn points apart
MOST = 40                            # a patch of the surface is divided into at most this many places each way
TORN = 90.0                          # a patch longer than this many drawn points is a tear in a bent copy: left out
STRAY = 4.0 * B.GRID                 # a patch at a rim with a corner laid more than this many grid steps from the family's own corners: left out
WALL = (96, 132, 190)                # the colour of an upright surface
LINE = (38, 74, 150)                 # the colour of a body's own line

# ---- the shapes of a picture, for the 3D view of a slide (cslide.shapes). While REC is a list, a Scene draws
# nothing: what it is asked to draw is put on the list as a shape of space (a dict with its 'kind').
REC = None
MESH_STRIDE = 3                      # a solid's surface for the 3D view takes every so many-th row and column of the grid
LAID_LEAST = 8                       # a piece laid small (graft) keeps at least this many of its rows and of its columns
MESH_TORN = 10.0 * B.GRID            # a patch of it longer than this many of its own grid steps is a tear: left out
MESH_STRETCH = 3.0                   # ... on a surface of every place of the grid only if it is also this many times as long as it lies on the flat solid


THROUGH = False                      # while True, every line and dot recorded is one that is seen through the solids (see rec)


def rec(kind, **what):
    """while shapes are recorded: one more shape, and True (the caller draws nothing); else False.
    A line or a dot is marked 'through' if it is to be seen through the solids, as the drawn picture shows a mark
    that is laid over it or drawn with a slack of a unit and more (an own line under a swollen bulb, a point inside
    a shape): the 3D view draws it faintly where a solid hides it."""
    if REC is None: return False
    if kind in ('line', 'dot'):
        if THROUGH or what.get('through'): what['through'] = True
        else: what.pop('through', None)
    REC.append(dict(what, kind=kind)); return True


def rec_view(v):
    """while shapes are recorded: the view of the picture (the first one recorded is the picture's; one more with
    another pane is the second view of a split picture, which shows the same shapes)"""
    return rec('view', k=v.k, pxu=v.pxu, xc=float(v.xc), yc=float(v.yc), mid=(float(v.mid[0]), float(v.mid[1])), el=v.el, pane=getattr(v, 'pane', None), az=float(getattr(v, 'az', 0.0)))


def laid_stride(size, rows, cols):
    """every so many-th row and column of the grid for the 3D view's surface of a piece that is laid `size` times as
    large as it lies in the flat fractal (Scene.graft), its part of the grid rows by cols places: MESH_STRIDE for a
    piece laid as large; for one laid smaller more (but so that LAID_LEAST of its rows and columns are left), for
    one laid larger fewer"""
    want = max(1, int(round(MESH_STRIDE / max(float(size), 1e-6))))
    if want <= MESH_STRIDE: return want
    return max(MESH_STRIDE, min(want, min(int(rows), int(cols)) // LAID_LEAST))


class Scene:
    """One picture of fractal k from the view v. What is drawn first does not matter: of all that is drawn, every
    place of the picture shows what is nearest to the eye.

        S = Scene(k, v)
        S.flat(a)                    the flat fractal: a thin plate (a = 0) swelling into rounded bodies (a = 1)
        S.swell_to(pointed)          what the bodies swell into: 0 the rounded bodies made by hand, 1 the bodies of
                                     part B's rule (as high as the place is far from the edge)
        S.stand(chain, turns, a, P, labs, h)    where places of a family are when it is stood up (for lines laid on)
        S.copy(chain, turn, a)       the family of the chain's last body, stood up about that body's line by `turn`
                                     (0: lying in the flat fractal, 1: upright), swollen by a. A chain of more than
                                     one body: the family is stood up about its own line first, and then the whole
                                     is carried along as each body before it in the chain is stood upright.
        S.image()                    the solids drawn so far (RGBA, drawn size)
        S.wall(img, b, ...), S.curve(img, ...)     see-through upright surfaces and lines, laid on a picture of the
                                     solids: hidden where a solid is nearer to the eye"""
    def __init__(self, k, v):
        self.k = k; self.v = v; self.G = geo(k); self.W, self.H = SIZE[0] * SS, SIZE[1] * SS
        self.z = np.full(self.W * self.H, np.inf, np.float32); self.shade = np.zeros(self.W * self.H, np.float32)
        self.num = np.zeros(self.W * self.H, np.uint8); self.count = 0
        self.heights = self.G['rise']                                     # how high a body stands over each of its places when swollen (see swell_to)
        self.squeeze = 1.0                                                # how far a swollen copy is pressed down onto the ridge of its body (see _piece)
        self.pointed = 0.0
        self.fine = None                                                  # a slide that sets `heights` itself: fine(X, Y, ask) -> those heights on a finer grid (X: the plate places across, Y: down; ask: the places asked), see _mesh
        self.way = WAY                                                    # the way bulbs are stood upright in this picture (WAYS)
        self._put = None                                                  # while graft() draws: (where its places go, its tag, its part of the grid)
        rec_view(v)

    def swell_to(self, pointed=0.0):
        """what the bodies swell into from here on: 0 the rounded bodies made by hand (rise), 1 the bodies of part B's
        rule (over each place as high as the place is far from the edge), between them a mix"""
        G = self.G; p = float(pointed)
        self.heights = G['rise'] if p <= 0 else (G['far'] if p >= 1 else (1.0 - p) * G['rise'] + p * G['far'])
        self.pointed = min(1.0, max(0.0, p))
        self.squeeze = 1.0 - min(1.0, max(0.0, p))                         # the bodies of the rule are left as the rule gives them

    # ------------------------------------------------------------------------------------------------ one solid piece
    def _box(self, b):
        """the part of the grid a body's family lies in, with room round it: (first row, last row + 1, first column, last column + 1)"""
        G = self.G
        if b is None: return 0, G['inside'].shape[0], 0, G['inside'].shape[1]
        if self._put is not None: return self._put[2]
        Bd = G['bodies'][b]
        if '_box' not in Bd:
            m = Bd['member'][G['full']] & G['inside']; rows = np.nonzero(m.any(axis=1))[0]; cols = np.nonzero(m.any(axis=0))[0]
            Bd['_box'] = (max(rows[0] - 3, 0), min(rows[-1] + 4, m.shape[0]), max(cols[0] - 3, 0), min(cols[-1] + 4, m.shape[1])) if len(rows) else (0, 0, 0, 0)
        return Bd['_box']

    def _ridge(self, q):
        """how high the swollen flat fractal stands over the plate places q"""
        G = self.G; ix = np.clip(np.round((q.real - G['x0']) / G['step']).astype(np.int64), 0, self.heights.shape[1] - 1)
        iy = np.clip(np.round((G['y0'] - q.imag) / G['step']).astype(np.int64), 0, self.heights.shape[0] - 1); return self.heights[iy, ix].astype(np.float64)

    def stand(self, chain, turns, a, P, labs, h=0.0, cache=False, skin=False):
        """where the places of space (plate places P, complex, with the heights h) of the family of the chain's last
        body are when that family is stood up about its body's line by turns[-1] and carried along as each body before
        it in the chain is stood up by its own share of turns. labs: the number of the body each place belongs to;
        a: how swollen the solids are (one number, or one for each body of the chain: how swollen the copy is that
        this body's standing up belongs to). cache: P and labs are the places _piece draws this body's family from,
        kept. skin: the heights h are the solid's own surface over P (as thick as the flat solid is there, or 0
        where it is not): way 3 then gives a bulb's own places the upright copy's thickness itself (_upright_thick);
        without it a height is taken as its share of the flat solid's thickness. -> (plate places, heights)"""
        G = self.G; q = np.asarray(P, complex); h = np.broadcast_to(np.asarray(h, float), q.shape)
        swell = tuple(a) if isinstance(a, (tuple, list)) else (float(a),) * len(chain)
        even = getattr(self, '_even', False)                              # (across.py) past upright a swollen copy is pressed down as far as at the same angle before upright: mirror images
        for j in range(len(chain) - 1, -1, -1):
            Bj = G['bodies'][chain[j]]; th = turns[j] * math.pi / 2.0; a = swell[j]
            if th == 0.0: continue
            Pl = plan(G, chain[j], self.way)
            if Pl is not None:                                            # another way than lay(), or a line that is drawn as lines.py finds it
                tau = float(turns[j]); cs, sn = math.cos(th), math.sin(th) * Bj['up']; g = self.squeeze * a * (min(tau, 2.0 - tau) if even else tau) if (self.squeeze > 0 and a > 0) else 0.0
                # past upright (more than a quarter round the line) the family is on its way to lying flat on the other
                # side: it is slid and laid as far as at the same angle before upright, so that the two are mirror images
                if tau > 1.0: tau = max(0.0, 2.0 - tau)
                if j == len(chain) - 1:
                    key = '_laid%d' % self.way
                    if not cache: M = self._measure(chain[j], Pl, q, labs)
                    else:
                        if key not in Bj: Bj[key] = self._measure(chain[j], Pl, q, labs)
                        M = Bj[key]
                    rg = M['rg']; q1 = np.zeros(q.shape, complex); h1 = np.zeros(q.shape)
                    if M['own'] is not None:
                        Lz0, n0, Lz1, n1, b0, b1, wd = M['own']; ho = h[~rg]
                        fac = 1.0 - g * (1.0 - np.minimum(1.0, self._ridge(Lz1) / np.maximum(wd, 1e-9))) if g else 1.0
                        hu = self._upright_thick(chain[j], M['th'], ho, a, None if skin else q[~rg]) if (M.get('th') is not None and a > 0) else None
                        q1[~rg], h1[~rg] = _rise(Lz0, n0, b0, Lz1, n1, b1, ho, tau, cs, sn, fac, hu)
                    if rg.any(): q1[rg], h1[rg] = self._carried(Pl, labs[rg], M['v'], M['off'], h[rg], tau, cs, sn, g)
                    q, h = q1, h1
                else:
                    c = chain[j + 1]; rel = q - Pl['C'][c]; DL = Pl['DL'][c]
                    q, h = self._carried(Pl, c, (rel * np.conj(-1j * DL)).real, (rel * np.conj(DL)).real, h, tau, cs, sn, g)
                continue
            if j == len(chain) - 1:
                if not cache: s_ = np.zeros(q.shape); Lz, n, b_ = lay(Bj, q, labs, s_)
                else:
                    if '_own' not in Bj: s_ = np.zeros(q.shape); Bj['_own'] = lay(Bj, q, labs, s_) + (s_,)
                    Lz, n, b_, s_ = Bj['_own']
                if self.squeeze > 0 and a > 0:
                    # a rounded body is lower than it is wide, so a copy stood up on its line would stand a little above
                    # its ridge: the body's own places are pressed down to the ridge, and what hangs on a side comes down with it
                    half_wide(Bj, G, chain[j]); g = self.squeeze * a * (min(turns[j], 2.0 - turns[j]) if even else turns[j]); rg = Bj['rigid'][labs]; R = self._ridge(Lz)
                    wd = np.where(b_ >= 0, np.interp(s_, Bj['ws'], Bj['wl']), np.interp(s_, Bj['ws'], Bj['wr']))
                    own = b_ * (1.0 - g * (1.0 - np.minimum(1.0, R / np.maximum(wd, 1e-9))))
                    fo = Bj['fo'][labs]; b_ = np.where(rg, b_ - g * np.sign(fo) * np.maximum(0.0, np.abs(fo) - R), own)
            else:                                                         # carried along, as it is, with the side it hangs on
                fl = Bj['fl'][chain[j + 1]]; n = Bj['fn'][chain[j + 1]]; rel = q - fl; t = -1j * n
                Lz = fl + (rel * np.conj(t)).real * t; b_ = (rel * np.conj(n)).real
                if self.squeeze > 0 and a > 0:
                    fo = float(Bj['fo'][chain[j + 1]]); R = float(self._ridge(np.array([fl]))[0])
                    b_ = b_ - self.squeeze * a * (min(turns[j], 2.0 - turns[j]) if even else turns[j]) * (1.0 if fo >= 0 else -1.0) * max(0.0, abs(fo) - R)
            cs, sn = math.cos(th), math.sin(th) * Bj['up']
            q, h = Lz + (b_ * cs - h * sn) * n, b_ * sn + h * cs
        if self._put is not None: q, h = self._put[0](q, h, labs)
        return q, h

    def graft(self, b, q, where, tag, a=1.0, part=None, phase=0.0, size=1.0, anywhere=False, on=None, mesh=1.0):
        """the side bulb q of body b with all that hangs on it, as it lies in the flat fractal and swollen by a, put
        somewhere else as a solid of its own: where(P, h, labs) -> (plate places, heights) says where its places of
        space go (plate places P with the heights h; labs: the number of the body each belongs to, and round the
        bulb's rim also numbers of other bodies). tag: what tells this placing from every other one of the bulb (a
        part of the solid's key). part: in place of the bulb q, any places of body b's family: (a grid of the flat
        fractal (bool), the part of the grid they lie in, as _box gives it). phase: a number that tells the pictures
        of one placing on its way apart (the 3D view plays the way from a few of them, as it plays a bulb standing
        up). size: how large the piece is laid against how large it lies in the flat fractal (1: as large; the same
        for every picture of one placing). The 3D view's surface of a piece laid smaller is made from fewer places
        of the grid, that of one laid larger from more (laid_stride): its patches are then about as large in space
        as any other solid's, and a page holds no more places of a small copy than it shows. skin.py lays a bulb's
        rim and the bulbs on it across the bulb with it (part D). anywhere: the places of `part` are taken as they
        are, also places outside the fractal and places of other families: a surface that is drawn FROM a stretch
        of the grid without being that stretch's own shape (`where` alone says where each place goes and how high
        it stands; a place outside the fractal comes to it with the height 0). All its patches have body b's colour.
        on: a grid of the flat fractal (bool): the places of it next to the piece come to `where` with the heights
        they have, not with the height 0. The piece's surface then goes ON past its edge there, as high as it is,
        for one patch: an open edge in place of a wall down to the middle. For a piece that is cut where another
        solid goes on with the same surface (across.py: the two halves of a quarter of a line).
        mesh: how fine the 3D view's surface of the piece is, against any other solid's (1): a smooth piece is
        shown as well from fewer places (1/3: from every third of the places it would take; across.py: the body
        of a line). Not the same as laying it smaller: its patches are then that much larger in space, and a patch
        is called torn (_mesh) by its own length, not by a smaller piece's."""
        G = self.G; kept = G.setdefault('_under', {})
        if part is None:
            if q not in kept:
                sub = []; stack = [int(q)]
                while stack: x = stack.pop(); sub.append(x); stack.extend(G['kids'].get(x, ()))
                m = np.isin(G['full'], sub) & G['inside']; rows = np.nonzero(m.any(axis=1))[0]; cols = np.nonzero(m.any(axis=0))[0]
                box = (max(rows[0] - 3, 0), min(rows[-1] + 4, m.shape[0]), max(cols[0] - 3, 0), min(cols[-1] + 4, m.shape[1])) if len(rows) else (0, 0, 0, 0)
                kept[q] = (m[box[0]:box[1], box[2]:box[3]].copy(), box)           # (the part of the grid it lies in: a whole grid for every side bulb of every line across was too much)
            cut, box = kept[q]; m = np.zeros(G['full'].shape, bool); m[box[0]:box[1], box[2]:box[3]] = cut; part = (m, box)
        m, box = part; self._put = (where, tag, box, float(phase), max(float(size), 1e-6), bool(anywhere), on, max(float(mesh), 1e-6))
        try: self._piece((int(b),), (0.0,), float(a), m)
        finally: self._put = None

    def _measure(self, b, Pl, P, labs):
        """the places P of body b's family as its plan Pl stands them up (see plan): 'rg' which of them hang on a side;
        'own', for the body's own places: (the place of its line each lies over and the direction to the left there,
        flat; the same on the drawn line when upright; how far to the left it lies, flat and upright; the body's
        half-width there); 'v', 'off', for what hangs on a side: along and to the side, as the plan measures it"""
        G = self.G; Bd = G['bodies'][b]; rg = Bd['rigid'][labs]; M = {'rg': rg, 'own': None}
        if (~rg).any():
            s0, b0, s1, b1, wd = self._own(b, Pl, P[~rg]); Lz0, n0 = on_line(Bd, s0); Lz1, n1 = _over(Bd, s1); M['own'] = (Lz0, n0, Lz1, n1, b0, b1, wd)
            if Pl.get('NET') is not None: M['th'] = sheet_far(Pl['NET'], s1, b1)       # way 3: how far each stands from the upright copy's own edge
        if rg.any():
            lab = labs[rg]; rel = P[rg] - Pl['C'][lab]; DL = Pl['DL'][lab]; M['v'] = (rel * np.conj(-1j * DL)).real; M['off'] = (rel * np.conj(DL)).real
        return M

    def _profile(self, b):
        """how high the flat solid stands over a place of body b that is so far from the edge: None (part B's shape:
        as high as it is far, the distance itself), or (distances, heights: the middle height of the body's own
        places at each distance, never lower farther in)"""
        G = self.G
        if self.heights is G['far']: return None
        kept = self.__dict__.setdefault('_prof', {}); key = (id(self.heights), int(b))
        if key not in kept:
            m = (G['full'] == b) & G['inside']; d = G['far'][m].astype(float); hh = self.heights[m].astype(float); top = float(d.max()) if len(d) else 0.0
            if top <= 0: kept[key] = (np.array([0.0, 1.0]), np.array([0.0, 1.0]))
            else:
                n = int(min(48, max(4, round(top / G['step'])))); edges = np.linspace(0.0, top, n + 1); i = np.clip((d / top * n).astype(int), 0, n - 1); xs = [0.0]; ys = [0.0]
                for j in range(n):
                    sel = i == j
                    if sel.any(): xs.append(0.5 * (edges[j] + edges[j + 1])); ys.append(float(np.median(hh[sel])))
                ys = np.maximum.accumulate(np.array(ys)); xs = np.array(xs); slope = (ys[-1] - ys[-2]) / max(xs[-1] - xs[-2], 1e-12) if len(xs) > 2 else 0.0
                kept[key] = (np.r_[xs, xs[-1] + top], np.r_[ys, ys[-1] + slope * top])      # (farther from the edge than any place of the flat bulb: on as the last stretch goes)
        return kept[key]

    def _upright_thick(self, b, th, h, a, P=None):
        """way 3, the own places of body b as its upright copy: how far out of the copy's surface each is. th: how far
        it stands from the copy's own edge (sheet_far); h: how far out of the flat solid's surface it is; a: how
        swollen. P None: h is the flat solid's surface itself (or 0: not a place of the solid) -> the upright copy's
        surface on the same side. P, the plate places: h is taken as its share of the flat solid's thickness there"""
        pr = self._profile(b); up = th if pr is None else np.interp(th, pr[0], pr[1]); lo = (1.0 - a) * PLATE / 2.0; sw = a * (1.0 - self.squeeze)
        thick = np.where(th > 0, np.maximum(lo, sw * up), 0.0)
        if P is None: return np.where(h != 0, np.sign(h) * np.maximum(thick, lo), 0.0)
        flat = np.maximum(lo, sw * self._ridge(np.asarray(P, complex))); return np.where(flat > 1e-9, h * np.clip(np.maximum(thick, lo) / np.maximum(flat, 1e-9), 0.0, 8.0), h)

    def flat_h(self, b, P, s1, b1, hu, a=1.0):
        """_upright_thick the other way round (for the test, lie.py and across.back): a point that stands hu out of the
        surface of body b's upright copy, s1 along the body's line and b1 high, over the place P of the flat body ->
        how far out of the flat solid's surface that is, as a share of the solid's thickness the same. A way that
        gives the upright copy the flat solid's own thickness (ways 1 and 2): hu itself"""
        Pl = plan(self.G, b, self.way); N = Pl.get('NET') if Pl is not None else None; hu = np.asarray(hu, float)
        if N is None or a <= 0: return hu
        th = sheet_far(N, s1, b1); pr = self._profile(b); up = th if pr is None else np.interp(th, pr[0], pr[1]); lo = (1.0 - a) * PLATE / 2.0; sw = a * (1.0 - self.squeeze)
        thick = np.where(th > 0, np.maximum(lo, sw * up), 0.0); flat = np.maximum(lo, sw * self._ridge(np.asarray(P, complex)))
        return np.where(flat > 1e-9, hu / np.maximum(np.clip(np.maximum(thick, lo) / np.maximum(flat, 1e-9), 0.0, 8.0), 1e-9), hu)

    def _own(self, b, Pl, P):
        """places P of body b itself, seen from its line: (how far along it and how far to its left each lies, flat;
        the same as the plan Pl stands it upright: ways 2 and 3 shift a place by its share of what they shift the
        edge by; the body's half-width there)"""
        Bd = self.G['bodies'][b]; s0, b0, _ok = chart(Bd, P); s1, b1, wd = self._shift(b, Pl, s0, b0, P)
        pg = getattr(self, '_page', None)                                 # (across.py: places that were found FROM where they stand upright stand there, to the place)
        if pg is not None and pg[0] == int(b) and np.shape(pg[1]) == np.shape(s1): s1, b1 = pg[1], pg[2]
        return s0, b0, s1, b1, wd

    def _shift(self, b, Pl, s0, b0, P=None): return shifted(self.G, b, Pl, s0, b0, P)

    def flat_of(self, b, s1, b1, rounds=40):
        """the other way round: the place of body b that stands s1 along its line and b1 to the left of it when the
        body is upright in this scene's way -> (how far along and to the left it lies in the flat fractal)"""
        Pl = plan(self.G, b, self.way); s1 = np.asarray(s1, float); b1 = np.asarray(b1, float); s0, b0 = s1.copy(), b1.copy(); N = Pl.get('NET') if Pl is not None else None
        if N is not None:                                                 # way 3: the arm that stands there, and the share of it that is so high
            import arms as AR
            Bd = self.G['bodies'][b]; x = np.interp(s1, N['S'], N['x']); lam = np.clip(b1 / np.maximum(np.interp(x, N['x'], N['H']), 1e-9), -2.0, 2.0)
            sa, ba, _ok = chart(Bd, AR.places(self.G, b, x, lam)); on = (s1 >= 0) & (s1 <= Bd['long']); return np.where(on, sa, s1), np.where(on, ba, b1)
        for _ in range(rounds):
            sa, ba, wd = self._shift(b, Pl, s0, b0); s0 = s0 + 0.7 * (s1 - sa); b0 = b0 + 0.7 * (b1 - ba)
        return s0, b0

    def own_at(self, b, P):
        """places P of body b itself (not of what hangs on it), seen from its line: (how far along the line and how far
        to its left each lies in the flat fractal; the same when the body stands upright in this scene's way)"""
        return self._own(b, plan(self.G, b, self.way), np.asarray(P, complex))[:4]

    def on_surface(self, b, s, off, turn=1.0, h=0.0, stands=None):
        """the place of space of a place of body b itself while the body is stood up by `turn`: the place that lies s
        along the body's line and off to the left of it in the flat fractal, h out of the body's surface (arrays).
        stands: where it stands when the body is upright (how far along the line, how high), where the caller knows
        it (arm_stands) -> (plate places, heights)"""
        Bd = self.G['bodies'][b]; s = np.asarray(s, float); off = np.asarray(off, float); tau = float(turn)
        s1, b1 = stands if stands is not None else self._shift(b, plan(self.G, b, self.way), s, off)[:2]; La, na = on_line(Bd, s); Lb, nb = _over(Bd, s1)
        return _rise(La, na, off, Lb, nb, b1, h, tau, math.cos(tau * math.pi / 2.0), math.sin(tau * math.pi / 2.0) * Bd['up'])

    def _carried(self, Pl, lab, v, off, h, tau, cs, sn, g):
        """what hangs on a side (body numbers lab; measured v along and off to the side, at the height h), stood up
        by the share tau of the plan Pl: slid to its foot and laid along the drawn line by that share, and rotated up
        (cs, sn: the cosine and the sine of that rotation, the sine with the side that goes up); g: how far a swollen
        copy is pressed down onto the ridge of its body -> (plate places, heights)"""
        C = Pl['C'][lab]; F = Pl['F'][lab]; A0 = -1j * Pl['DL'][lab]; A1 = Pl['AD'][lab]
        if g: hang = Pl['HANG'][lab]; off = off - g * np.sign(hang) * np.maximum(0.0, np.abs(hang) - self._ridge(np.atleast_1d(F)))
        # as _rise: the place it stands over and the direction it is laid along go evenly from the flat ones to the upright ones
        return C + tau * (F - C) + v * (A0 + tau * (A1 - A0)) + cs * off * (1j * A0) - sn * h * (1j * A1), off * sn + h * cs

    def _mesh(self, chain, turns, a, only=None, win=None):
        """the solid _piece draws, as a surface of space for the 3D view, from every MESH_STRIDE-th row and column of
        the grid -> None, or {'kind': 'solid', 'key' (what it depends on), 'need' (bool grid: the grid places it has
        a place of space for), 'sides': [(X, Y, T, ok)] for the upper and the lower side (X, Y, T: grids of the
        places of space; ok: bool grid of the patches, each between a grid place and its neighbours down and across),
        'numq' (the colour number of each patch), 'grid' (the place of base's grid its first place is, and the stride)}
        'place' (where its first grid place lies on the plate, x and y, and how far apart its places are).
        While ZOOM names solids: only those, each only in its windows of the grid, from a grid ZOOM['fine'] times as
        fine as base's (see finer): the same solid, the parts of it that are asked for -> a list, one for each window."""
        G = self.G; s = MESH_STRIDE; step = G['step']; r0, r1, c0, c1 = self._box(chain[-1] if chain else None)
        if r1 <= r0: return None
        size = 1.0 if self._put is None else self._put[4]                     # a piece put elsewhere: how large it is laid,
        if self._put is not None: s = laid_stride(size * self._put[7], r1 - r0, c1 - c0)     # and its surface from the places that suit that (and how fine it is to be: graft's mesh)
        sl = (slice(r0, r1, s), slice(c0, c1, s)); ins = G['inside'][sl]; full = G['full'][sl]
        mem = ins & G['bodies'][chain[-1]]['member'][full] if chain else ins.copy()
        if only is not None: mem = mem & only[sl]
        free = self._put is not None and self._put[5] and only is not None      # graft(anywhere): the places as they are given
        if free: mem = only[sl].copy()
        if not mem.any(): return None
        a_all = tuple(float(x) for x in a) if isinstance(a, (tuple, list)) else float(a); a = a_all[-1] if isinstance(a_all, tuple) else a_all
        mark = None if only is None else hash(np.packbits(only[sl]).tobytes())
        if self._put is not None: mark = (mark, self._put[1])                 # a bulb put elsewhere (graft): each placing is a solid of its own
        # (a piece on its way to another place, graft: its phase stands where the turns stand, which are none)
        key = (self.k, tuple(chain), tuple(float(t) for t in turns) if self._put is None else (self._put[3],), a_all, self.pointed, mark, self.way)
        zoom = ZOOM is not None and ZOOM.get('asks') is not None
        if zoom:
            if win is None:
                got = [self._mesh(chain, turns, a_all, only, w) for w in ZOOM['asks'].get(key) or ()]
                return [m for m in got if m is not None]
            f = int(ZOOM['fine']); R0, R1, C0, C1 = [float(v) for v in win]; ds = step / f
            lv = finer(self.k, G, (G['x0'] + C0 * step, G['x0'] + C1 * step, G['y0'] - R1 * step, G['y0'] - R0 * step), f, rounded=self.pointed < 1)
            if lv is None: return None
            # the window's places on the finer grid, and one more all round; of base's grid: which body, which colour
            j0 = int(math.floor((G['x0'] + C0 * step - lv.x0) / ds + 1e-9)) - 1; i0 = int(math.floor((lv.y0 - (G['y0'] - R0 * step)) / ds + 1e-9)) - 1
            wsl = (slice(max(i0, 0), i0 + int(math.ceil((R1 - R0) * f - 1e-9)) + 3), slice(max(j0, 0), j0 + int(math.ceil((C1 - C0) * f - 1e-9)) + 3)); ins = lv.ins[wsl]
            gx0 = lv.x0 + wsl[1].start * ds; gy0 = lv.y0 - wsl[0].start * ds
            bi = np.clip(np.round((G['y0'] - (gy0 - np.arange(ins.shape[0]) * ds)) / step).astype(np.int64), 0, G['inside'].shape[0] - 1)
            bj = np.clip(np.round((gx0 + np.arange(ins.shape[1]) * ds - G['x0']) / step).astype(np.int64), 0, G['inside'].shape[1] - 1); at = np.ix_(bi, bj)
            full = G['full'][at]; num = G['num'][at]
            mem = ins & G['bodies'][chain[-1]]['member'][full] if chain else ins.copy()
            if self.fine is not None:
                # the slide's own heights, worked out on this grid; where they are none, the place is left out (as `only` leaves it out of the coarser solid)
                if not mem.any(): return None
                hts = self.fine(gx0 + np.arange(ins.shape[1]) * ds, gy0 - np.arange(ins.shape[0]) * ds, mem); mem = mem & (hts > 0)
            else:
                if only is not None: mem = mem & only[at]
                p = self.pointed; hts = lv.far[wsl] if p >= 1 else (lv.rise[wsl] if p <= 0 else (1.0 - p) * lv.rise[wsl] + p * lv.far[wsl])
            if free: mem = only[at].copy()
            if not mem.any(): return None
        else:
            ds = s * step; gx0 = G['x0'] + c0 * step; gy0 = G['y0'] - r0 * step; hts = self.heights[sl]; num = G['num'][sl]
        thick = np.where(mem, np.maximum((1.0 - a) * PLATE / 2.0, a * hts), 0.0)
        if free: thick = np.where(mem, np.maximum(thick, 1e-9), thick)        # (graft(anywhere): `where` reads only which side the heights are of; never none at all)
        if self._put is not None and self._put[6] is not None:               # graft(on): the surface goes on past the piece's edge there
            thick = np.where(self._put[6][at if zoom else sl] & ~mem, np.maximum((1.0 - a) * PLATE / 2.0, a * hts), thick)
        if chain and self.squeeze > 0 and a > 0:
            own = mem & ~G['bodies'][chain[-1]]['rigid'][full]
            if a >= 1 and self.squeeze >= 1: mem = mem & ~own; thick = np.where(mem, thick, 0.0)
            else: thick = np.where(own, np.maximum((1.0 - a) * PLATE / 2.0, a * (1.0 - self.squeeze) * hts), thick)
            if not mem.any(): return None
        need = ndi.binary_dilation(mem, structure=np.ones((3, 3), bool))
        ys, xs = np.nonzero(need); P = (gx0 + xs * ds) + 1j * (gy0 - ys * ds); w = thick[ys, xs].astype(np.float64)
        quad = mem[:-1, :-1] | mem[:-1, 1:] | mem[1:, :-1] | mem[1:, 1:]
        numq = np.where(mem[:-1, :-1], num[:-1, :-1], np.where(mem[:-1, 1:], num[:-1, 1:], np.where(mem[1:, :-1], num[1:, :-1], num[1:, 1:])))
        if free: numq = np.full(numq.shape, own_num(G, chain[-1]), numq.dtype)
        labs = full[ys, xs] if chain else None; sides = []; qi, qj = np.nonzero(quad); cor = [(qi, qj), (qi, qj + 1), (qi + 1, qj), (qi + 1, qj + 1)]
        IN = [mem[c] for c in cor]

        def laid(turns_, a_, w_):
            q, h = self.stand(chain, turns_, a_, P, labs, w_, skin=True)
            X = np.zeros(need.shape, np.float64); Y = np.zeros(need.shape, np.float64); T = np.zeros(need.shape, np.float64)
            X[ys, xs] = q.real; Y[ys, xs] = q.imag; T[ys, xs] = h
            return (X, Y, T) if zoom else (X.astype(np.float32), Y.astype(np.float32), T.astype(np.float32))

        dl = ds * size                                                        # how far apart a laid piece's places lie where they are laid
        # way 3 lays a bulb's own places by its arms (shifted): one sheet without a tear, however long it makes a patch
        # where the arms lie close together in the flat bulb. A patch with all four corners the bulb's own is never torn
        # A patch of that sheet that lies the wrong way round is left out: where the arms run close together a row of the
        # grid's places can come to lie folded over itself in the upright page. What a patch folded back covers is always
        # covered by patches that lie the right way round as well (the sheet goes on on both sides of a fold), so leaving
        # it out opens no hole; kept, it would shade the places round it dark.
        sheet = None; back = None; Pl_ = plan(G, chain[-1], self.way) if chain else None
        if Pl_ is not None and Pl_.get('NET') is not None and self._put is None:      # (a piece put elsewhere, graft: it is not laid in the upright page, or not from these places)
            mine = mem & (full == chain[-1]); sheet = mine[cor[0]] & mine[cor[1]] & mine[cor[2]] & mine[cor[3]]; back = np.zeros(len(qi), bool)
            if sheet.any():
                ov = mine[ys, xs]; s1_, b1_ = upright(G, chain[-1], self.way, P[ov])[2:]; SG = np.zeros(need.shape); BG = np.zeros(need.shape); SG[ys[ov], xs[ov]] = s1_; BG[ys[ov], xs[ov]] = b1_
                ar = (SG[cor[3]] - SG[cor[0]]) * (BG[cor[2]] - BG[cor[1]]) - (SG[cor[2]] - SG[cor[1]]) * (BG[cor[3]] - BG[cor[0]])      # (twice the patch's area in the page, with its sense)
                sense = np.sign(np.sum(ar[sheet])); back = sheet & (ar * sense <= 0)

        def torn(X, Y, T, thick_):
            AT = [(X[c], Y[c], T[c], thick_[c]) for c in cor]

            def apart(i, j): return np.sqrt((AT[i][0] - AT[j][0]) ** 2 + (AT[i][1] - AT[j][1]) ** 2 + (AT[i][2] - AT[j][2]) ** 2)
            if s > 1 and not zoom: bad = np.maximum(np.maximum(apart(0, 1), apart(2, 3)), np.maximum(apart(0, 2), apart(1, 3))) > MESH_TORN * dl
            else:
                # From every place of the grid a patch at a rim is many grid steps long though nothing is torn: it goes
                # up the steep side of the swollen shape (the finer the grid, the steeper the first patch). So there a
                # patch is a tear only if it is also MESH_STRETCH times as long as on the solid as it lies flat: one
                # grid step across and its two places' heights apart. (The coarser surfaces keep the rule they were made with.)
                bad = np.zeros(len(qi), bool)
                for i, j in ((0, 1), (2, 3), (0, 2), (1, 3)):
                    d = apart(i, j); bad |= (d > MESH_TORN * dl) & (d > MESH_STRETCH * size * np.sqrt(ds ** 2 + (AT[i][3] - AT[j][3]) ** 2))
            if sheet is not None: bad &= ~sheet; bad |= back
            for i in range(4):                                                # a corner outside the family, laid far from the family's own corners (see _piece)
                near = np.full(len(qi), np.inf)
                for j in range(4):
                    if j != i: near = np.where(IN[j], np.minimum(near, apart(i, j) - size * AT[j][3]), near)
                bad |= ~IN[i] & (near > STRAY * dl)
            return bad

        # Ways 2 and 3 stretch patches little by little while a bulb rises and swells, so asked of each frame other
        # patches would be torn in each. There the question is asked once, of the piece upright and thin: every frame
        # of a rise then has the same patches, and the 3D view can play the rise from a few key solids (cslide.blends).
        once = None
        if chain and self.way > 1 and self.squeeze == 0 and self._put is None:
            ck = (self.k, tuple(chain), tuple(t > 0 for t in turns), s, None if only is None else hash(np.packbits(only[sl]).tobytes()), self.way)
            if zoom or ck not in _TORN:
                thin = np.where(mem, PLATE / 2.0, 0.0); w0 = thin[ys, xs].astype(np.float64); up_ = tuple(1.0 if t > 0 else 0.0 for t in turns)
                once = [torn(*laid(up_, 0.0, sign * w0), thin) for sign in (1.0, -1.0)]
                if not zoom: _TORN[ck] = once
            else: once = _TORN[ck]
        for n_, sign in enumerate((1.0, -1.0)):
            X, Y, T = laid(turns, a_all, sign * w); bad = once[n_] if once is not None else torn(X, Y, T, thick)
            ok = np.zeros(quad.shape, bool); ok[qi, qj] = ~bad; sides.append((X, Y, T, ok))
        return {'kind': 'solid', 'key': key, 'need': need, 'sides': sides, 'numq': numq.astype(np.uint8), 'grid': (int(r0), int(c0), int(s)), 'place': (float(gx0), float(gy0), float(ds))}

    def _piece(self, chain, turns, a, only=None):
        if REC is not None:
            m = self._mesh(chain, turns, a, only)
            if isinstance(m, list): REC.extend(m)
            elif m is not None: REC.append(m)
            return
        G = self.G; v = self.v; step = G['step']; r0, r1, c0, c1 = self._box(chain[-1] if chain else None)
        if r1 <= r0: return
        ins = G['inside'][r0:r1, c0:c1]
        mem = ins & G['bodies'][chain[-1]]['member'][G['full'][r0:r1, c0:c1]] if chain else ins
        if only is not None: mem = mem & only[r0:r1, c0:c1]
        free = self._put is not None and self._put[5] and only is not None
        if free: mem = only[r0:r1, c0:c1].copy()
        if not mem.any(): return
        need = ndi.binary_dilation(mem, structure=np.ones((3, 3), bool), iterations=2) if chain else np.ones(mem.shape, bool)      # the same places whatever is left out below
        a_all = a; a = float(a[-1]) if isinstance(a, (tuple, list)) else float(a)
        thick = np.where(mem, np.maximum((1.0 - a) * PLATE / 2.0, a * self.heights[r0:r1, c0:c1]), 0.0)
        if free: thick = np.where(mem, np.maximum(thick, 1e-9), thick)
        if self._put is not None and self._put[6] is not None: thick = np.where(self._put[6][r0:r1, c0:c1] & ~mem, np.maximum((1.0 - a) * PLATE / 2.0, a * self.heights[r0:r1, c0:c1]), thick)
        if chain and self.squeeze > 0 and a > 0:
            # the body's own places, stood up and swollen, would be the body that is there already: they stay a thin
            # sheet that sinks into the swelling body, and only what hangs on the body's sides swells into bulbs
            own = mem & ~G['bodies'][chain[-1]]['rigid'][G['full'][r0:r1, c0:c1]]
            if a >= 1 and self.squeeze >= 1: mem = mem & ~own; thick = np.where(mem, thick, 0.0)
            else: thick = np.where(own, np.maximum((1.0 - a) * PLATE / 2.0, a * (1.0 - self.squeeze) * self.heights[r0:r1, c0:c1]), thick)
            if not mem.any(): return
        ys, xs = np.nonzero(need); P = (G['x0'] + (c0 + xs) * step) + 1j * (G['y0'] - (r0 + ys) * step); w = thick[ys, xs].astype(np.float64)
        quad = mem[:-1, :-1] | mem[:-1, 1:] | mem[1:, :-1] | mem[1:, 1:]
        num = G['num'][r0:r1, c0:c1]
        numq = np.where(mem[:-1, :-1], num[:-1, :-1], np.where(mem[:-1, 1:], num[:-1, 1:], np.where(mem[1:, :-1], num[1:, :-1], num[1:, 1:])))
        if free: numq = np.full(numq.shape, own_num(G, chain[-1]), numq.dtype)
        labs = G['full'][r0:r1, c0:c1][ys, xs] if chain else None
        backq = None; Pl_ = plan(G, chain[-1], self.way) if chain else None        # way 3: the patches of a bulb's own sheet that lie folded back (see _mesh)
        if Pl_ is not None and Pl_.get('NET') is not None and self._put is None:
            mine = mem & (G['full'][r0:r1, c0:c1] == chain[-1]); sheet = mine[:-1, :-1] & mine[:-1, 1:] & mine[1:, :-1] & mine[1:, 1:]
            if sheet.any():
                ov = mine[ys, xs]; s1_, b1_ = upright(G, chain[-1], self.way, P[ov])[2:]; SG = np.zeros(need.shape); BG = np.zeros(need.shape); SG[ys[ov], xs[ov]] = s1_; BG[ys[ov], xs[ov]] = b1_
                ar = (SG[1:, 1:] - SG[:-1, :-1]) * (BG[1:, :-1] - BG[:-1, 1:]) - (SG[1:, :-1] - SG[:-1, 1:]) * (BG[1:, 1:] - BG[:-1, :-1]); backq = sheet & (ar * np.sign(np.sum(ar[sheet])) <= 0)
        for sign in (1.0, -1.0):
            q, h = self.stand(chain, turns, a_all, P, labs, sign * w, cache=only is None, skin=True)
            X = np.zeros(need.shape, np.float32); Y = np.zeros(need.shape, np.float32); T = np.zeros(need.shape, np.float32)
            X[ys, xs] = q.real; Y[ys, xs] = q.imag; T[ys, xs] = h
            # which way every place of the surface faces: across the two ways of the grid
            ar, ac = np.gradient(X); br, bc = np.gradient(Y); cr, cc = np.gradient(T)
            nx = (br * cc - cr * bc) * sign; ny = (cr * ac - ar * cc) * sign; nz = (ar * bc - br * ac) * sign
            nn = np.sqrt(nx * nx + ny * ny + nz * nz) + 1e-20; nx /= nn; ny /= nn; nz /= nn
            shade = np.clip(0.50 + 0.50 * (nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]) / LIGHT[2], 0.38, 1.06).astype(np.float32)
            AX, AY = v.across(X, Y)                                          # across the picture and away from the eye
            face = -(nx * v.sa + ny * v.ca) * v.cos + nz * v.sin              # more than 0: it faces the eye
            sx = (v.mid[0] * SS + AX * v.u).astype(np.float32); sy = (v.mid[1] * SS - AY * v.u * v.sin - T * v.u * v.cos).astype(np.float32)
            dep = (AY * v.cos - T * v.sin).astype(np.float32)
            seen = quad & (np.maximum(np.maximum(face[:-1, :-1], face[:-1, 1:]), np.maximum(face[1:, :-1], face[1:, 1:])) > 0)
            qi, qj = np.nonzero(seen)
            if not len(qi): continue
            cor = [(qi, qj), (qi, qj + 1), (qi + 1, qj), (qi + 1, qj + 1)]
            SX = [sx[c] for c in cor]; SY = [sy[c] for c in cor]; DP = [dep[c] for c in cor]; SH = [shade[c] for c in cor]; NQ = numq[qi, qj]
            eu = np.maximum(np.maximum(np.abs(SX[1] - SX[0]), np.abs(SY[1] - SY[0])), np.maximum(np.abs(SX[3] - SX[2]), np.abs(SY[3] - SY[2])))
            ev = np.maximum(np.maximum(np.abs(SX[2] - SX[0]), np.abs(SY[2] - SY[0])), np.maximum(np.abs(SX[3] - SX[1]), np.abs(SY[3] - SY[1])))
            ok = (eu <= TORN) & (ev <= TORN)
            if backq is not None: ok &= ~backq[qi, qj]
            # a patch at the family's rim has corners outside the family. Beside a sharp bend of the line such a corner is
            # laid to another place of the line, far from the family's own corners of the patch: it would be drawn as a needle
            IN = [mem[c] for c in cor]; rim = np.nonzero(~(IN[0] & IN[1] & IN[2] & IN[3]))[0]
            if len(rim):
                IN = [m[rim] for m in IN]; AT = [(X[c][rim], Y[c][rim], T[c][rim], thick[c][rim]) for c in cor]; stray = np.zeros(len(rim), bool)
                for i in range(4):
                    near = np.full(len(rim), np.inf, np.float32)
                    for j in range(4):
                        if j == i: continue
                        d = np.sqrt((AT[i][0] - AT[j][0]) ** 2 + (AT[i][1] - AT[j][1]) ** 2 + (AT[i][2] - AT[j][2]) ** 2) - AT[j][3]      # not counting how thick the solid is at the family's corner
                        near = np.where(IN[j], np.minimum(near, d), near)
                    stray |= ~IN[i] & (near > STRAY * step)
                ok[rim[stray]] = False
            mu = np.clip(np.ceil(eu / APART), 1, MOST).astype(np.int64); mv = np.clip(np.ceil(ev / APART), 1, MOST).astype(np.int64)
            key = np.where(ok, mu * 64 + mv, 0); order = np.argsort(key, kind='stable'); ks = key[order]
            cuts = np.nonzero(np.r_[True, ks[1:] != ks[:-1]])[0].tolist() + [len(ks)]
            for g0, g1 in zip(cuts[:-1], cuts[1:]):
                kk = int(ks[g0])
                if kk == 0: continue
                m_u, m_v = kk // 64, kk % 64; sel = order[g0:g1]
                fu = ((np.arange(m_u) + 0.5) / m_u).astype(np.float32); fv = ((np.arange(m_v) + 0.5) / m_v).astype(np.float32)
                w00 = np.outer(1 - fv, 1 - fu).ravel(); w01 = np.outer(1 - fv, fu).ravel(); w10 = np.outer(fv, 1 - fu).ravel(); w11 = np.outer(fv, fu).ravel()
                for i0 in range(0, len(sel), max(1, 2000000 // (m_u * m_v))):
                    part = sel[i0:i0 + max(1, 2000000 // (m_u * m_v))]

                    def mix(A): return (A[0][part, None] * w00 + A[1][part, None] * w01 + A[2][part, None] * w10 + A[3][part, None] * w11).ravel()
                    px = np.floor(mix(SX)).astype(np.int64); py = np.floor(mix(SY)).astype(np.int64); d = mix(DP)
                    inb = (px >= 0) & (px < self.W) & (py >= 0) & (py < self.H)
                    idx = (py * self.W + px)[inb]; d = d[inb]
                    np.minimum.at(self.z, idx, d); win = d <= self.z[idx]; idx = idx[win]
                    self.shade[idx] = mix(SH)[inb][win]; self.num[idx] = np.repeat(NQ[part], m_u * m_v)[inb][win]; self.count += len(d)

    def flat(self, a=0.0):
        self._piece((), (), float(a))

    def piece(self, chain, turns, a, only=None):
        """as copy, with a share of the standing up for each body of the chain (turns) and how swollen the copy of
        each is (a: one number for all, or one for each)"""
        self._piece(tuple(int(b) for b in chain), tuple(float(t) for t in turns), a, only)

    def copy(self, chain, turn=1.0, a=0.0, only=None):
        """only: a grid of the flat fractal (bool); the places of the family where it is False are left out"""
        chain = tuple(int(b) for b in (chain if isinstance(chain, (tuple, list)) else (chain,)))
        self._piece(chain, (1.0,) * (len(chain) - 1) + (float(turn),), float(a), only)

    def image(self):
        """the solids drawn so far: RGBA at drawn size, clear where nothing is"""
        if REC is not None: return Image.new('RGBA', (self.W, self.H), (0, 0, 0, 0))
        hit = np.isfinite(self.z); col = np.array(B.COLOURS, np.float32)[self.num] * self.shade[:, None]
        out = np.zeros((self.W * self.H, 4), np.uint8); out[:, :3] = np.clip(col, 0, 255); out[:, 3] = hit * 255
        return Image.fromarray(out.reshape(self.H, self.W, 4), 'RGBA')

    # ----------------------------------------------------------------------------- what is laid on a picture of the solids
    def _free(self, q, h, grow=0, slack=0.004):
        """for places of space (plate place q, height h): the picture places they fall on where no solid is nearer to
        the eye by more than slack (units) -> a mask of the picture (bool, [down, across])"""
        v = self.v; sx, sy = v.pxy(q, h); d = v.far(q, h).astype(np.float32)
        px = np.floor(sx).astype(np.int64).ravel(); py = np.floor(sy).astype(np.int64).ravel(); d = d.ravel()
        inb = (px >= 0) & (px < self.W) & (py >= 0) & (py < self.H); idx = (py * self.W + px)[inb]
        ok = d[inb] <= self.z[idx] + slack
        m = np.zeros(self.W * self.H, bool); m[idx[ok]] = True; m = m.reshape(self.H, self.W)
        return ndi.binary_dilation(m, iterations=grow) if grow else m

    def wall(self, img, b, lo, hi, strong=1.0, grown=1.0, rim=True):
        """the upright surface over the line of body b, from the height lo to the height hi (grown: how much of that
        height is there yet, from the plate outward), see-through, laid on img"""
        self.wall_on(img, drawn(self.G['bodies'][b]), lo, hi, strong, grown, rim)

    def wall_on(self, img, zz, lo, hi, strong=1.0, grown=1.0, rim=True):
        """the same over any line of the plate: zz its places (complex)"""
        if strong <= 0 or grown <= 0: return
        if rec('wall', q=np.asarray(zz, complex), lo=float(lo * grown), hi=float(hi * grown), strong=float(strong)): return
        v = self.v; zz = np.asarray(zz, complex); lo, hi = lo * grown, hi * grown
        s = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(zz)))]); n_s = max(2, int(s[-1] * v.u / 0.5)); at = np.linspace(0.0, s[-1], n_s)
        zz = np.interp(at, s, zz.real) + 1j * np.interp(at, s, zz.imag)
        n_t = max(2, int((hi - lo) * v.u / 0.5)); t = np.linspace(lo, hi, n_t)
        m = self._free(np.repeat(zz[None, :], n_t, axis=0), np.repeat(t[:, None], n_s, axis=1))
        ov = np.zeros((self.H, self.W, 4), np.uint8); ov[m] = WALL + (int(72 * strong),)
        img.alpha_composite(Image.fromarray(ov, 'RGBA'))
        if rim:
            for q, h in ((zz, np.full(n_s, hi)), (zz, np.full(n_s, lo)), (np.full(n_t, zz[0]), t), (np.full(n_t, zz[-1]), t)):
                self.curve(img, q, h, WALL, 1.3, 0.75 * strong)

    def curve(self, img, q, h, colour=LINE, width=2.2, strong=1.0, slack=0.004):
        """a line through the places of space (q, h) (arrays), laid on img: hidden where a solid is nearer to the eye
        by more than slack"""
        if strong <= 0: return
        v = self.v; q = np.asarray(q, complex); h = np.broadcast_to(np.asarray(h, float), q.shape)
        if rec('line', q=q, h=h, colour=tuple(colour), width=float(width), strong=float(strong), through=slack >= 1.0): return
        sx, sy = v.pxy(q, h); ov = B._layer(img); d = ImageDraw.Draw(ov); wpx = max(1, int(round(width * SS)))
        d.line(list(zip(sx.tolist(), sy.tolist())), fill=tuple(colour) + (int(255 * min(1.0, strong)),), width=wpx, joint='curve')
        s = np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(sx), np.diff(sy)))]); n = max(2, int(s[-1] / 0.5)); t = np.linspace(0, s[-1], n)
        qq = np.interp(t, s, q.real) + 1j * np.interp(t, s, q.imag); hh = np.interp(t, s, h)
        m = self._free(qq, hh, grow=wpx // 2 + 1, slack=slack)
        A = np.asarray(ov).copy(); A[..., 3] = np.where(m, A[..., 3], 0); img.alpha_composite(Image.fromarray(A, 'RGBA'))

    def dot(self, img, q, h=0.0, colour=LINE, radius=4.0, strong=1.0, slack=0.004):
        """a round dot at the place of space (q, h), laid on img: left out where a solid is nearer to the eye by more than slack"""
        if strong <= 0: return
        if rec('dot', q=complex(q), h=float(h), colour=tuple(colour), radius=float(radius), strong=float(strong), through=slack >= 1.0): return
        v = self.v; sx, sy = v.pxy(complex(q), h); px, py = int(sx), int(sy)
        if not (0 <= px < self.W and 0 <= py < self.H) or float(v.far(complex(q), h)) > self.z[py * self.W + px] + slack: return
        ov = B._layer(img); r = radius * SS
        ImageDraw.Draw(ov).ellipse((sx - r, sy - r, sx + r, sy + r), fill=tuple(colour) + (int(255 * min(1.0, strong)),)); img.alpha_composite(ov)


def along_line(Bd, s):
    """the place at the length s along the body's own line (not carried on past its ends) and the direction to its left there"""
    return on_line(Bd, np.clip(np.asarray(s, float), 0.0, Bd['long']))


def spine(G):
    """the numbers of the bodies of the spine, the longest line first"""
    return sorted((b for b, Bd in G['bodies'].items() if Bd['spine']), key=lambda b: -G['bodies'][b]['long'])


def surfaces(G, least=0.1):
    """the upright surfaces of the spine, for drawing: [(the places of the line a surface stands on, how high it
    reaches above and below, the bodies it belongs to)], one for each body of the spine with a line of `least` or
    longer. Bodies whose lines all lie on one straight line share one surface, as high as the highest of them."""
    bodies = G['bodies']; ids = [b for b in spine(G) if bodies[b]['long'] >= least]
    if not ids: return []
    pts = np.concatenate([drawn(bodies[b]) for b in ids]); a = pts[np.argmin(pts.real)]; e = pts[np.argmax(pts.real)]
    off = np.abs(((pts - a) * np.conj(e - a)).imag) / max(abs(e - a), 1e-12)
    if len(ids) > 1 and float(off.max()) < 2 * G['step']:
        return [(a + (e - a) * np.linspace(0.0, 1.0, max(2, int(abs(e - a) / L.STEP) + 1)), max(bodies[b]['reach'] for b in ids), tuple(ids))]
    return [(drawn(bodies[b]), bodies[b]['reach'], (b,)) for b in ids]


_stood_high = {}


def stood_high(k):
    """for every place of the flat fractal: how high it stands above or below its line when its family of the spine
    is stood upright (units, >= 0), and the highest of all. For a copy that grows from the lines outward."""
    if k not in _stood_high:
        G = geo(k); Hh = np.zeros(G['inside'].shape, np.float32)
        for b in spine(G):
            Bd = G['bodies'][b]; ys, xs = np.nonzero(Bd['member'][G['full']] & G['inside'])
            if len(ys): Hh[ys, xs] = np.abs(lay(Bd, (G['x0'] + xs * G['step']) + 1j * (G['y0'] - ys * G['step']), G['full'][ys, xs])[2])
        _stood_high[k] = (Hh, float(Hh.max()))
    return _stood_high[k]


def top_of(G, b, Sc=None, a=1.0):
    """where the upright copy of body b's family stands highest: (the place of the line under it, its height: above
    the plate +, underneath -). Sc: a scene; then as that scene stands the copy up when it is swollen by a."""
    Bd = G['bodies'][b]; ys, xs = np.nonzero(Bd['member'][G['full']] & G['inside']); sub = slice(None, None, max(1, len(ys) // 40000)); ys, xs = ys[sub], xs[sub]
    P = (G['x0'] + xs * G['step']) + 1j * (G['y0'] - ys * G['step'])
    if Sc is not None:
        q, h = Sc.stand((b,), (1.0,), a, P, G['full'][ys, xs]); i = int(np.argmax(h)); return complex(q[i]), float(h[i])
    Lz, n, off = lay(Bd, P, G['full'][ys, xs]); i = int(np.argmax(off * Bd['up']))
    return complex(Lz[i]), float(off[i] * Bd['up'])


def top_bulb(G):
    """the bulb that stands highest on the middle body when that body's family is stood upright (not swollen): of the
    bodies with a line that hang on a side of the middle body, the one whose own line ends highest above the plate.
    -> {'body', 'q' (the place of the middle body's line under the middle of the bulb's line), 'n' (the direction to
    the left of the middle body's line there), 'h' (how high that middle stands), 'flat' (where it lies in the flat fractal)}"""
    mid = G['mid']; Bm = G['bodies'][mid]; best = None
    for t, at, how in Bm['kids']:
        if how != 'side' or t not in G['bodies']: continue
        z = G['bodies'][t]['line']; Lz, n, off = lay(Bm, z, np.full(len(z), t)); h = off * Bm['up']; i = len(z) // 2
        if best is None or h[-1] > best[0]: best = (float(h[-1]), {'body': int(t), 'q': complex(Lz[i]), 'n': complex(n[i]) * Bm['up'], 'h': float(h[i]), 'flat': complex(z[i])})
    return best[1]


def chains(G, depth, least=None):
    """every chain of up to `depth` bodies: the first any body with a line, each next one a body of the family of the
    one before it (not that one itself), every one with a line of `least` or longer -> a list of tuples, the short
    chains first. Stood up one after the other they give every body of every copy a copy of its own about its line."""
    if least is None: least = globals()['least'](G['k'])
    bodies = G['bodies']; ok = [b for b in bodies if bodies[b]['long'] >= least]
    level = [(b,) for b in sorted(ok, key=lambda b: -bodies[b]['long'])]; out = list(level)
    for _ in range(depth - 1):
        nxt = []
        for ch in level:
            fam = bodies[ch[-1]]['family']
            nxt += [ch + (int(q),) for q in fam.tolist() if q != ch[-1] and q in bodies and bodies[q]['long'] >= least]
        out += nxt; level = nxt
    return out


def picture(k, el=EYE, a=0.0, turn=None, walls=0.0, lines=0.0, chains=None, pxu=None, centre=None, mid=MID):
    """one picture, for looking: the flat fractal swollen by a; with turn given, the families of the spine stood up
    by it (and swollen alike); chains: more copies, each a chain of bodies; walls, lines: how strong the upright
    surfaces of the spine and the bodies' own lines are drawn. -> (frame at drawn size, the Scene)"""
    v = View(k, el, pxu=pxu, centre=centre, mid=mid); S = Scene(k, v); G = S.G; S.flat(a)
    if turn is not None:
        for b in spine(G): S.copy((b,), turn, a)
    for ch in chains or (): S.copy(ch, 1.0, a)
    img = B.frame(); img.alpha_composite(S.image())
    for b in spine(G) if (walls or lines) else ():
        Bd = G['bodies'][b]
        if walls: S.wall(img, b, -Bd['reach'], Bd['reach'], walls)
        if lines: S.curve(img, drawn(Bd), PLATE / 2.0 + 0.002, LINE, 2.2, lines)
    return img, S


if __name__ == '__main__':
    os.makedirs(B.LOOKS, exist_ok=True)
    for k in [int(a) for a in sys.argv[1:] if a.isdigit()] or B.K_ALL:
        t0 = time.time(); G = geo(k); bodies = G['bodies']
        print('%s: grid %d x %d at %.5f, %d bodies found, %d with a line of %.3f or more, %d of them of the spine; rounded height up to %.3f (edge distance up to %.3f)  [%.0f s]' % (
            B.F[k]['name'], G['inside'].shape[1], G['inside'].shape[0], G['step'], G['n'], len(bodies), LEAST, sum(1 for b in bodies.values() if b['spine']),
            float(G['rise'].max()), float(G['far'].max()), time.time() - t0))
        for b, Bd in sorted(bodies.items(), key=lambda it: -it[1]['long'])[:12]:
            print('   body %5d: line %.3f long, %s, hangs on %5d; kids at the ends %d, on the sides %d; family of %d bodies, reach %.3f, thick %.3f' % (
                b, Bd['long'], 'spine' if Bd['spine'] else 'carried', Bd['parent'], sum(1 for q in Bd['kids'] if q[2] != 'side'), sum(1 for q in Bd['kids'] if q[2] == 'side'),
                len(Bd['family']), Bd['reach'], Bd['thick']))
        print('   shown at %g picture points to a unit, the plate place (%.3f, %.3f) in the middle' % ((fit(k)[0],) + fit(k)[1]))
        for name, kw in (('flat', dict(el=90.0, lines=1.0)), ('walls', dict(walls=1.0, lines=1.0)), ('up', dict(turn=1.0, walls=1.0)), ('solid', dict(turn=1.0, a=1.0))):
            t1 = time.time(); img, S = picture(k, **kw); B.finish(img, os.path.join(B.LOOKS, 'wish_%s_%d.png' % (name, k)))
            print('   wish_%s_%d.png: %.1f million places drawn from, %.1f s' % (name, k, S.count / 1e6, time.time() - t1))
