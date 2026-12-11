# -*- coding: utf-8 -*-
"""optshape.py : the counted 3D shape of each of part B's twelve options as solids of space, for the 3D view.

    import optshape as OS
    OS.COLOURS                        base's bulb colours and, as the last, the grey of what is kept over a spot
                                      outside the flat fractal (pairshape.GREY_OUT): a slide's frames.py that puts
                                      these solids says COLOURS = OS.COLOURS (cslide.pack_shapes reads it)
    OS.solids(k, option, level=None, only=None, tag='opt')
                                      -> the solids of the option's shape (records of bspace.mesh), the one that
                                      stands on the plate first. level: cut off level at this height. only: a bool
                                      grid of base's grid, the places taken (the half behind a cut, a thin slice)
    OS.put(k, option, ...)            records them (while shapes are recorded)
    OS.shown(k, option)               -> how much of the counted shape the solids show (a share of its kept height)
    OS.top(k, option)                 -> the height the solids reach (the height it is cut off at, where it goes on)
    OS.field(k, option)               -> (the places the first solid stands on, how high it stands over each)

Where the shapes come from. 'circle': more.edge (over each place as high as the place is far from the flat fractal's
edge), as on slide 6. A pick: pickshape.count, the unbroken stretch of kept heights from the plate, as pickshape draws
it. A pair: pairshape.count, every kept place.

The whole fractal. pickshape and pairshape count the part of the grid their pictures show (pickshape.win): at the
right the plate goes out of the picture. A point over the spot -z goes the way of the point as high over z (the first
iteration squares the spot, and whatever is picked of the circle round -z is picked of the circle round z; pairs.py:
the new spot is z*z + h*h*d*d + c, the new height 2*r*h, the same for -z). So over a spot outside the counted window
the shape is taken from the spot opposite it through the fractal's middle. The grid has no place exactly opposite
another (they miss by up to half a step): the nearest is taken.

A pair's shape is no height field: a kept part may hang above a gap. Its solids are made like this, on the places
the 3D view takes (every wish.MESH_STRIDE-th row and column):
  1. the kept heights over a place are stretches. Stretches over neighbouring places (the eight round a place) that
     share a counted height belong to one body.
  2. the stretch that begins at the plate, of every place: the first solid. It stands on the plate like the solids of
     the picks.
  3. the other stretches of a body, numbered from below over each place: all with the same number are one layer (a
     body that folds over itself has more than one).
  4. the layers go into SHEETS solids, the biggest first: a layer goes into the first solid in which no place of it
     or next to it is taken. What finds no solid, and layers of fewer than SPECK places, are left out: OS.shown says
     how much of the shape is shown.
  A stretch's upper end is the counted one (found by halving); its lower end lies half a counted step under its lowest
  kept height, as pairshape draws it.
"""
import os, sys, math
import numpy as np
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import more as M
import wish as W
import picks as P
import pairs as Q
import pickshape as PS
import pairshape as PQ
import bspace as BS

OUT_NUM = len(B.COLOURS)             # the colour number of what is kept over a spot outside the flat fractal
COLOURS = list(B.COLOURS) + [PQ.GREY_OUT]
SHEETS = 5                           # a pair's shape has at most this many solids beside the one on the plate
SPECK = 4                            # a layer of fewer places than this is left out
MOST = 4000                          # at most this many layers are tried, the biggest first
OPTIONS = PQ.OPTIONS

_cache = {}


def opt(option): return PQ._opt(option)


def lattice(k):
    """the places the 3D view takes of base's grid, and where each is counted: 'WR', 'WC' the row and column of
    pickshape's window that stands for the place ([down, across]; the place itself, or the one opposite it through the
    fractal's middle), 'ok' there is one"""
    s = int(W.MESH_STRIDE); key = ('lattice', k, s)
    if key not in _cache:
        S = B.shape(k); w = PS.win(k); nr, nc = S['inside'].shape; st = S['step']; a, b, PH, PW = w['iy0'], w['ix0'], w['PH'], w['PW']
        R = np.arange(0, nr, s); C = np.arange(0, nc, s)
        Rm = np.round(2.0 * S['y0'] / st - R).astype(np.int64); Cm = np.round(-2.0 * S['x0'] / st - C).astype(np.int64)      # the place opposite: -x, -y
        dr = (R >= a) & (R < a + PH); dc = (C >= b) & (C < b + PW); mr = (Rm >= a) & (Rm < a + PH); mc = (Cm >= b) & (Cm < b + PW)
        direct = dr[:, None] & dc[None, :]; mirror = ~direct & (mr[:, None] & mc[None, :])
        WR = np.where(direct, (R - a)[:, None], (Rm - a)[:, None]); WC = np.where(direct, (C - b)[None, :], (Cm - b)[None, :]); ok = direct | mirror
        WR = np.where(ok, WR, 0); WC = np.where(ok, WC, 0)
        if len(_cache) > 40: _cache.clear()
        _cache[key] = {'s': s, 'shape': (nr, nc), 'n': (len(R), len(C)), 'WR': WR, 'WC': WC, 'ok': ok, 'ins': S['inside'][::s, ::s], 'num': S['num'][::s, ::s]}
    return _cache[key]


def _full(L, a, fill=0):
    """a grid of the taken places -> a grid of base's grid that holds it at the taken places"""
    out = np.full(L['shape'], fill, np.asarray(a).dtype); out[::L['s'], ::L['s']] = a
    return out


def _num(L):
    return np.where(L['ins'], L['num'], OUT_NUM).astype(np.uint8)


def _pick(k, pick):
    L = lattice(k); d = PS.count(pick, k); g = (L['WR'], L['WC'])
    mem = L['ok'] & L['ins'] & d['flat'][g]; H = np.where(mem, np.minimum(d['high'][g], PS.CUT[k]), 0.0).astype(np.float32)
    return {'sheets': [{'mem': mem, 'up': H, 'lo': None}], 'shown': 1.0, 'top': float(H.max()) if mem.any() else 0.0}


def _circle(k):
    L = lattice(k); E = M.edge(k)[::L['s'], ::L['s']]; mem = L['ins']
    return {'sheets': [{'mem': mem, 'up': np.where(mem, E, 0.0).astype(np.float32), 'lo': None}], 'shown': 1.0, 'top': float(np.where(mem, E, 0.0).max())}


def _pair(k, pair):
    L = lattice(k); C = PQ.count(pair, k); hs = np.asarray(C['mesh'], np.float64); nh = len(hs); dh = float(hs[1]); cut = float(PQ.CUT[k]); PW = PS.win(k)['PW']
    g = (L['WR'], L['WC']); ok = L['ok']; n_r, n_c = L['n']
    V = np.unpackbits(C['kept'][g], axis=-1)[..., :nh].astype(bool); V &= ok[..., None]
    link = np.zeros((3, 3, 3), bool); link[:, :, 1] = True; link[1, 1, :] = True
    lab, n = ndi.label(V, structure=link)
    start = V.copy(); start[..., 1:] &= ~V[..., :-1]; end = V.copy(); end[..., :-1] &= ~V[..., 1:]
    si, sj, s0 = np.nonzero(start); ei, ej, e1 = np.nonzero(end)                     # the stretches, in the same order
    # each stretch's upper end: the counted one
    keys = (C['top_row'].astype(np.int64) * PW + C['top_col'].astype(np.int64)) * nh + C['top_j'].astype(np.int64); o = np.argsort(keys); keys = keys[o]; part = C['top_part'][o]
    want = (L['WR'][si, sj].astype(np.int64) * PW + L['WC'][si, sj].astype(np.int64)) * nh + e1; at = np.clip(np.searchsorted(keys, want), 0, max(0, len(keys) - 1))
    found = (keys[at] == want) if len(keys) else np.zeros(len(want), bool)
    up = np.where(e1 >= nh - 1, cut, hs[e1] + np.where(found, part[at] / 255.0, 0.5) * dh)
    lo = np.where(s0 == 0, 0.0, hs[s0] - 0.5 * dh); vol = up - lo; total = float(vol.sum())
    sheets, shown = _lay((n_r, n_c), L['ins'], si, sj, s0, lab, up, lo)
    tops = [float(sh['up'][sh['mem']].max()) for sh in sheets if sh['mem'].any()]
    return {'sheets': sheets, 'shown': shown, 'top': max(tops) if tops else 0.0}


def _lay(n2, ins, si, sj, s0, lab, up, lo, of=False):
    """the stretches of kept heights over the places of a grid (n2: its rows and columns; ins: where the flat fractal
    is) laid in solids, as the head says: stretch number i is over the place (si[i], sj[i]), begins at the mesh's
    height number s0[i], belongs to the body lab[si[i], sj[i], s0[i]] and goes from lo[i] up to up[i]
    -> (the sheets, how much of the kept height they show). of: every sheet but the first also says which stretch
    is over each of its places ('of')"""
    n_r, n_c = n2; vol = up - lo; total = float(vol.sum())
    # the solid on the plate: every stretch that begins at the plate, and the plate where nothing is kept above it
    first = s0 == 0; mem0 = np.zeros((n_r, n_c), bool); up0 = np.zeros((n_r, n_c), np.float32)
    mem0[si[first], sj[first]] = True; up0[si[first], sj[first]] = up[first]; mem0 |= ins
    sheets = [{'mem': mem0, 'up': up0, 'lo': None}]; shown = float(vol[first].sum())
    # the layers of the other stretches: a body's stretches, numbered from below over each place
    f = np.flatnonzero(~first)
    if len(f):
        spot = si[f].astype(np.int64) * n_c + sj[f]; comp = lab[si[f], sj[f], s0[f]].astype(np.int64)
        o = np.lexsort((s0[f], comp, spot)); f = f[o]; spot = spot[o]; comp = comp[o]
        new = np.ones(len(f), bool); new[1:] = (spot[1:] != spot[:-1]) | (comp[1:] != comp[:-1]); begin = np.maximum.accumulate(np.where(new, np.arange(len(f)), 0))
        rank = np.arange(len(f)) - begin; lay_key = comp * 64 + np.minimum(rank, 63)
        ids, lay = np.unique(lay_key, return_inverse=True); nl = len(ids)
        lvol = np.bincount(lay, weights=vol[f], minlength=nl); lcnt = np.bincount(lay, minlength=nl)
        o2 = np.argsort(lay, kind='stable'); ptr = np.concatenate([[0], np.cumsum(lcnt)])
        order = [j for j in np.argsort(-lvol) if lcnt[j] >= SPECK][:MOST]
        taken = [np.zeros((n_r + 2, n_c + 2), bool) for _ in range(SHEETS)]         # the places taken in each solid and those next to them (with a border of one)
        made = [None] * SHEETS
        for j in order:
            idx = f[o2[ptr[j]:ptr[j + 1]]]; ii = si[idx]; jj = sj[idx]
            r0, r1, c0, c1 = ii.min(), ii.max(), jj.min(), jj.max(); box = np.zeros((r1 - r0 + 3, c1 - c0 + 3), bool); box[ii - r0 + 1, jj - c0 + 1] = True
            wide = ndi.binary_dilation(box, structure=np.ones((3, 3), bool))
            for t in range(SHEETS):
                view = taken[t][r0:r1 + 3, c0:c1 + 3]
                if (view & wide).any(): continue
                view |= wide
                if made[t] is None:
                    made[t] = {'mem': np.zeros((n_r, n_c), bool), 'up': np.zeros((n_r, n_c), np.float32), 'lo': np.zeros((n_r, n_c), np.float32)}
                    if of: made[t]['of'] = np.zeros((n_r, n_c), np.int64)
                made[t]['mem'][ii, jj] = True; made[t]['up'][ii, jj] = up[idx]; made[t]['lo'][ii, jj] = lo[idx]; shown += float(vol[idx].sum())
                if of: made[t]['of'][ii, jj] = idx
                break
        sheets += [m for m in made if m is not None]
    return sheets, (shown / total if total > 0 else 1.0)


def shape(k, option):
    """the option's shape on the taken places: {'sheets': [{'mem', 'up', 'lo' (None: it stands on the plate)}, ...],
    'shown', 'top'}"""
    option = opt(option); key = ('shape', k, option, int(W.MESH_STRIDE))
    if W.ZOOM is not None: return _fresh_whole(k, option)                  # (a view worked out finer: no count is read, see below)
    if key not in _cache:
        got = _circle(k) if option == 'circle' else (_pick(k, option) if option in P.PICKS else _pair(k, option))
        if len(_cache) > 40: _cache.clear()
        _cache[key] = got
    return _cache[key]


def shown(k, option): return shape(k, option)['shown']


def top(k, option): return shape(k, option)['top']


def field(k, option):
    sh = shape(k, option)['sheets'][0]; L = lattice(k)
    return _full(L, sh['mem'], False), _full(L, sh['up'], 0.0)


def _rim_mid(mem, mid):
    """how high a solid's two sides meet at the places next to it: the mean of the middle heights of its places round"""
    box = np.ones((3, 3)); n = ndi.convolve(mem.astype(np.float32), box, mode='constant'); s = ndi.convolve(np.where(mem, mid, 0.0).astype(np.float32), box, mode='constant')
    return np.where(mem, mid, np.where(n > 0, s / np.maximum(n, 1), 0.0)).astype(np.float32)


def solids(k, option, level=None, only=None, tag='opt'):
    option = opt(option)
    if W.ZOOM is not None and W.ZOOM.get('asks') is not None: return _fine_solids(k, option, level, only, tag)
    L = lattice(k); S = shape(k, option); out = []; num = _full(L, _num(L)); a = 9.0 if level is None else float(level)
    sel = None if only is None else np.asarray(only, bool)[::L['s'], ::L['s']]
    own = None if W.ZOOM is None else _fine_solids     # (zoom.py's first look: a solid that can be worked out finer says where its places lie, bspace.mesh)
    for n, sh in enumerate(S['sheets']):
        mem = sh['mem'] if sel is None else sh['mem'] & sel; up = sh['up']
        if sh['lo'] is None:
            if level is not None: up = np.minimum(up, float(level))
            m = BS.mesh(k, (tag, option, n), a, _full(L, mem, False), _full(L, up), -W.PLATE, -W.PLATE / 2.0, num=num, fine=own)
        else:
            lo = sh['lo']
            if level is not None:
                mem = mem & (lo < float(level)); up = np.minimum(up, float(level))
            mid = _rim_mid(mem, 0.5 * (up + lo))
            m = BS.mesh(k, (tag, option, n), a, _full(L, mem, False), _full(L, up), _full(L, lo), _full(L, mid), num=num, fine=own)
        if m is not None: out.append(m)
    return out


def put(k, option, level=None, only=None, tag='opt'):
    for m in solids(k, option, level, only, tag): BS.put(m)


# ================================================================== the shapes worked out afresh (a view worked out finer)
# zoom.py makes a slide's solids again for the part of them a reader looks at, on a finer grid, and it runs in the
# reader's browser, where no count is: while wish.ZOOM is set nothing here reads one. An option's shape is then worked
# out from the option's own rule (judge), over the places asked:
#   the solid on the plate   over each place the upper end of the unbroken stretch of kept heights from the plate
#                            (tops). On a coarse grid of the places every height of the mesh is judged from the
#                            plate up. The places between are filled in, a finer grid at a time: each end is looked
#                            for near where the place's neighbours of the coarser grid have theirs, never passing
#                            more than a step of the mesh without a judgment, and found by halving to a sixteenth of
#                            the grid's step (EXACT).
#   a pair's other solids    on a grid of seeds (every q-th place) every height of the mesh is judged, and the
#                            stretches are laid in solids as the counted ones are (_lay). Each solid is then filled
#                            in the same way: a place next to places of the solid is judged at the middle of their
#                            stretches, and where it is kept there, the two ends of its own stretch are found.
#                            (A gap thinner than a step of the mesh parts two stretches only where the mesh finds
#                            it, here as in the counted shapes.)
# The first look of zoom.py takes the whole shape this way, coarsely (every wish.MESH_STRIDE-th place); the finer
# looks take the windows it names. A pair's solids are numbered anew in every window, so their windows are taken
# together: whatever solid of the pair a window was found for, every solid of the pair is made in it.
ZOOM_BUDGET = 300000                 # a view of these shapes is worked out from about this many places at most (zoom.BUDGET is for shapes that need no judging)
APART = 4.0                          # the coarsest grid of tops(): its places are at most this many steps of the mesh apart
EXACT = 16.0                         # an end is found to within this share of the grid's step: neighbouring places then differ by too little for the light to show it
SEEDS = 32                           # the grid of seeds has at least this many places along the longer side of what is asked,
SEED_APART = 8.0                     # and its places are at most this many of base's steps apart
TRIES = 8                            # a place whose neighbours' middles are not kept over it is judged at this many heights between their ends


def judge(k, option):
    """the option's rule for fractal k -> kept(p, h): is the point over the place p of the rotated plate, at the
    height h, kept? (arrays of one length -> a bool array)"""
    option = opt(option)
    if not isinstance(B.F[k]['c'], (int, float, complex)):
        import mset as MS                                                    # every point its own c
        return lambda p, h: np.asarray(MS.kept(option, p, h), bool).ravel()
    c = B.F[k]['c']; rot = B._rot(k)
    if option in P.PICKS: return lambda p, h: np.asarray(P.kept(option, np.asarray(p) / rot, h, c), bool).ravel()
    return lambda p, h: np.asarray(PQ._kept(option, np.asarray(p) / rot, h, c), bool).ravel()


def _end(kf, p, a, b, dh, tol, lim, sgn=1.0, flip=False):
    """over each place p: from the height a, where the point is kept (flip: is not kept), toward the height b and on
    (sgn 1: upward, -1: downward), how far that goes on -> (the last height it holds at, to within tol; it holds
    all the way to lim). Never more than dh is passed without a judgment."""
    n = len(p); out = np.zeros(n); hit = np.zeros(n, bool)
    if not n: return out, hit
    a = sgn * np.asarray(a, np.float64) + np.zeros(n); b = sgn * np.asarray(b, np.float64) + np.zeros(n); lim = sgn * np.asarray(lim, np.float64) + np.zeros(n)
    a = np.minimum(a, lim); w = np.minimum(np.maximum(b - a, tol), dh); b = np.minimum(a + w, lim)
    hit = a >= lim; live = np.flatnonzero(~hit)
    while len(live):
        st = kf(p[live], sgn * b[live]) != flip; go = live[st]
        end = b[go] >= lim[go]; hit[go[end]] = True; a[go[end]] = lim[go[end]]; go = go[~end]
        a[go] = b[go]; w[go] = np.minimum(2.0 * w[go], dh); b[go] = np.minimum(a[go] + w[go], lim[go]); live = go
    live = np.flatnonzero(~hit & (b - a > tol))
    while len(live):
        mid = 0.5 * (a[live] + b[live]); st = kf(p[live], sgn * mid) != flip
        a[live[st]] = mid[st]; b[live[~st]] = mid[~st]; live = live[b[live] - a[live] > tol]
    return sgn * a, hit


def _near(kf, p, seed, guess, m, dh, tol, lim, sgn=1.0):
    """over each place p: the end (sgn 1: the upper, -1: the lower) of the stretch of kept heights that holds the
    height `seed`, looked for near the height `guess` (m: how far off the guess may well be)
    -> (the end, the stretch goes all the way to lim)"""
    n = len(p); out = np.zeros(n); hit = np.zeros(n, bool)
    if not n: return out, hit
    u0 = sgn * np.asarray(seed, np.float64) + np.zeros(n); m = np.asarray(m, np.float64) + np.zeros(n); lim = np.asarray(lim, np.float64) + np.zeros(n)
    a0 = np.maximum(sgn * np.asarray(guess, np.float64) - m, u0); kp = np.ones(n, bool); t = np.flatnonzero(a0 > u0)
    if len(t): kp[t] = kf(p[t], sgn * a0[t])
    A = np.flatnonzero(kp); N = np.flatnonzero(~kp)
    if len(A): out[A], hit[A] = _end(kf, p[A], sgn * a0[A], sgn * (a0[A] + 2.0 * m[A]), dh, tol, lim[A], sgn)
    if len(N):
        # not kept so near the guess: back toward the seed, to where the heights are kept again
        h, _ = _end(kf, p[N], sgn * a0[N], sgn * (a0[N] - m[N]), dh, tol, sgn * u0[N], -sgn, flip=True)
        out[N] = sgn * np.maximum(sgn * h - tol, u0[N])
    return out, hit


def _apart(X, Y, other):
    return abs(float(X[1] - X[0])) if len(X) > 1 else (abs(float(Y[1] - Y[0])) if len(Y) > 1 else float(other))


def _corners(i, j, s2, nr, nc):
    """the places of the coarser grid (every s2-th place) round the place (i, j): four, or fewer taken more than once"""
    i0 = i - i % s2; j0 = j - j % s2
    i1 = np.where((i % s2 > 0) & (i0 + s2 < nr), i0 + s2, i0); j1 = np.where((j % s2 > 0) & (j0 + s2 < nc), j0 + s2, j0)
    return ((i0, j0), (i0, j1), (i1, j0), (i1, j1)), (i - i0) / float(s2), (j - j0) / float(s2)


def tops(kf, X, Y, ask, cut, dh, tol):
    """how high the unbroken stretch of kept heights from the plate goes over the places `ask` of a grid (X: the
    plate places across, Y: down; of the rotated plate) -> a grid, cut where it goes on above the cut; 0 where not asked"""
    X = np.asarray(X, np.float64); Y = np.asarray(Y, np.float64); ask = np.asarray(ask, bool); nr, nc = ask.shape; T = np.zeros((nr, nc))
    ds = _apart(X, Y, dh); L = 0
    while 2 ** (L + 1) * ds <= APART * dh * (1 + 1e-9) and min(nr, nc) > 2 ** (L + 1): L += 1
    for lev in range(L, -1, -1):
        s = 2 ** lev; s2 = 2 * s; I = np.arange(0, nr, s); J = np.arange(0, nc, s); new = ask[np.ix_(I, J)]
        if lev < L: new = new & ~((I % s2 == 0)[:, None] & (J % s2 == 0)[None, :])
        ii, jj = np.nonzero(new)
        if not len(ii): continue
        i = I[ii]; j = J[jj]; p = X[j] + 1j * Y[i]
        if lev == L: top, _ = _end(kf, p, 0.0, cut, dh, tol, cut)
        else:
            cor, ti, tj = _corners(i, j, s2, nr, nc); c = np.stack([T[q] for q in cor])
            mean = (c[0] * (1 - tj) + c[1] * tj) * (1 - ti) + (c[2] * (1 - tj) + c[3] * tj) * ti
            top, _ = _near(kf, p, 0.0, np.minimum(mean, cut), max(0.5 * s * ds, tol) + 0.25 * (c.max(axis=0) - c.min(axis=0)), dh, tol, cut)
        T[i, j] = top
    return T


def _seeds(kf, X, Y, ins, hs, cut, apart):
    """a pair's shape on a grid of seeds: every q-th place of the grid, every height hs of the mesh judged
    -> (q, the sheets there as _lay gives them with 'of', a kept height of every stretch)"""
    nr, nc = ins.shape; ds = _apart(X, Y, apart); q = 1
    while 2 * q * ds <= apart * (1 + 1e-9) and max(nr, nc) // (2 * q) >= SEEDS: q *= 2
    I = np.arange(0, nr, q); J = np.arange(0, nc, q); nh = len(hs); dh = float(hs[1])
    p = (X[J][None, :] + 1j * Y[I][:, None]).ravel(); V = np.zeros((len(p), nh), bool)
    for a in range(0, len(p), 2000):
        pp = p[a:a + 2000]; V[a:a + 2000] = kf(np.repeat(pp, nh), np.tile(hs, len(pp))).reshape(-1, nh)
    V = V.reshape(len(I), len(J), nh)
    link = np.zeros((3, 3, 3), bool); link[:, :, 1] = True; link[1, 1, :] = True
    lab, n = ndi.label(V, structure=link)
    start = V.copy(); start[..., 1:] &= ~V[..., :-1]; end = V.copy(); end[..., :-1] &= ~V[..., 1:]
    si, sj, s0 = np.nonzero(start); ei, ej, e1 = np.nonzero(end)                     # the stretches, in the same order
    up = np.where(e1 >= nh - 1, cut, hs[e1] + 0.5 * dh); lo = np.where(s0 == 0, 0.0, hs[s0] - 0.5 * dh)
    sheets, shown = _lay((len(I), len(J)), ins[np.ix_(I, J)], si, sj, s0, lab, up, lo, of=True)
    return q, sheets, hs[(s0 + e1) // 2]


def _fill(kf, X, Y, q, sh, at, cut, dh, tol):
    """a solid of a pair that does not stand on the plate, known on every q-th place of a grid (sh: its sheet there;
    at: a kept height of every stretch) -> (its places, their upper ends, their lower ends) on every place.
    A stretch is drawn tol thick at least (the counted ones: half a step of the mesh). Where a stretch is found to
    go down to the plate (the gap under it is thinner than a step of the mesh, or closes beside the seeds), its lower
    end stays where its neighbours have theirs: the solid on the plate ends at the first gap the mesh finds."""
    nr, nc = len(Y), len(X); mem = np.zeros((nr, nc), bool); up = np.zeros((nr, nc)); lo = np.zeros((nr, nc)); ds = _apart(X, Y, dh)

    def put(i, j, p, seed, ug, mu, lg, ml):
        u, _ = _near(kf, p, seed, ug, mu, dh, tol, cut); l, down = _near(kf, p, seed, lg, ml, dh, tol, 0.0, sgn=-1.0)
        l = np.where(down, np.maximum(np.minimum(lg, seed), 0.0), l); thin = u - l < tol
        u = np.where(thin, seed + 0.5 * tol, u); l = np.where(thin, np.maximum(seed - 0.5 * tol, 0.0), l)
        mem[i, j] = True; up[i, j] = u; lo[i, j] = l

    ii, jj = np.nonzero(sh['mem']); i = ii * q; j = jj * q; m = 0.5 * dh + tol
    put(i, j, X[j] + 1j * Y[i], at[sh['of'][ii, jj]], sh['up'][ii, jj].astype(np.float64), m, sh['lo'][ii, jj].astype(np.float64), m)
    s = q
    while s > 1:
        s2 = s; s //= 2; gi, gj = np.meshgrid(np.arange(0, nr, s), np.arange(0, nc, s), indexing='ij')
        new = ~((gi % s2 == 0) & (gj % s2 == 0)); i = gi[new]; j = gj[new]; del gi, gj, new
        cor, ti, tj = _corners(i, j, s2, nr, nc); some = mem[cor[0]] | mem[cor[1]] | mem[cor[2]] | mem[cor[3]]
        if not some.any(): continue
        i = i[some]; j = j[some]; cor = [(a[some], b[some]) for a, b in cor]
        Mc = np.stack([mem[c] for c in cor]); Uc = np.stack([up[c] for c in cor]); Lc = np.stack([lo[c] for c in cor])
        p = X[j] + 1j * Y[i]; seed = np.full(len(p), np.nan)
        for c in range(4):                                                   # kept at the middle of a neighbour's stretch?
            t = np.flatnonzero(np.isnan(seed) & Mc[c])
            if len(t): h = 0.5 * (Uc[c, t] + Lc[c, t]); kp = kf(p[t], h); seed[t[kp]] = h[kp]
        t = np.flatnonzero(np.isnan(seed))
        if len(t):                                                           # or anywhere between the neighbours' ends?
            a = np.where(Mc[:, t], Lc[:, t], np.inf).min(axis=0); b = np.where(Mc[:, t], Uc[:, t], -np.inf).max(axis=0)
            for e in range(TRIES):
                if not len(t): break
                h = a + (e + 0.5) / TRIES * (b - a); kp = kf(p[t], h); seed[t[kp]] = h[kp]; t = t[~kp]; a = a[~kp]; b = b[~kp]
        g = np.flatnonzero(~np.isnan(seed))
        if not len(g): continue
        Mg = Mc[:, g]; n = Mg.sum(axis=0); room = max(0.5 * s * ds, tol)

        def guess(A):
            A = A[:, g]; mean = np.where(Mg, A, 0.0).sum(axis=0) / n
            return mean, room + 0.25 * (np.where(Mg, A, -np.inf).max(axis=0) - np.where(Mg, A, np.inf).min(axis=0))
        ug, mu = guess(Uc); lg, ml = guess(Lc)
        put(i[g], j[g], p[g], seed[g], np.maximum(ug, seed[g]), mu, np.minimum(lg, seed[g]), ml)
    return mem, up, lo


def fresh(k, option, X, Y, ins):
    """the option's shape over the places `ins` of a grid of the rotated plate (X: across, Y: down), from its rule
    -> the sheets, as shape() gives them, on this grid ('circle' is no shape of a rule: more.edge)"""
    option = opt(option); kf0 = judge(k, option); X = np.asarray(X, np.float64); Y = np.asarray(Y, np.float64); ins = np.asarray(ins, bool)

    def kf(p, h):
        with np.errstate(all='ignore'): return kf0(p, h)
    cut = float(PS.CUT[k]); st = float(B.shape(k)['step']); tol = max(_apart(X, Y, st) / EXACT, 1e-12)
    if option in P.PICKS: return [{'mem': ins, 'up': tops(kf, X, Y, ins, cut, float(PS.mesh(k)[1]), tol), 'lo': None}]
    hs = PQ.mesh(k); dh = float(hs[1]); sheets = [{'mem': ins, 'up': tops(kf, X, Y, ins, cut, dh, tol), 'lo': None}]
    q, seeds, at = _seeds(kf, X, Y, ins, hs, cut, SEED_APART * st)
    for sh in seeds[1:]:
        mem, up, lo = _fill(kf, X, Y, q, sh, at, cut, dh, tol)
        for e in sheets:                                                     # (a stretch that a solid before has over a place is not made again: between the seeds two solids can come to the same one)
            mem &= ~(e['mem'] & (lo < e['up']) & (up > (0.0 if e['lo'] is None else e['lo'])))
        if mem.any(): sheets.append({'mem': mem, 'up': up, 'lo': lo})
    return sheets


def fine_tops(k, option, X, Y, ask):
    """how high the option's solid on the plate stands over the places `ask` of a grid of the rotated plate (X:
    across, Y: down) -> a grid, 0 where not asked. For a wish.Scene that is as thick as an option's shape (Scene.fine)"""
    option = opt(option); kf0 = judge(k, option); X = np.asarray(X, np.float64); Y = np.asarray(Y, np.float64); ask = np.asarray(ask, bool)

    def kf(p, h):
        with np.errstate(all='ignore'): return kf0(p, h)
    dh = float((PS.mesh(k) if option in P.PICKS else PQ.mesh(k))[1])
    return tops(kf, X, Y, ask, float(PS.CUT[k]), dh, max(_apart(X, Y, B.shape(k)['step']) / EXACT, 1e-12))


def _fresh_whole(k, option):
    """shape() while a view is worked out finer: the whole shape on the places the 3D view takes, from the rule"""
    s = int(W.MESH_STRIDE); key = ('fresh', k, option, s)
    if key not in _cache:
        if option == 'circle': got = _circle(k)
        else:
            S = B.shape(k); L = lattice(k); nr, nc = S['inside'].shape
            sheets = fresh(k, option, S['x0'] + np.arange(0, nc, s) * S['step'], S['y0'] - np.arange(0, nr, s) * S['step'], L['ins'])
            for sh in sheets:
                sh['up'] = np.where(sh['mem'], sh['up'], 0.0).astype(np.float32)
                if sh['lo'] is not None: sh['lo'] = np.where(sh['mem'], sh['lo'], 0.0).astype(np.float32)
            tp = [float(sh['up'][sh['mem']].max()) for sh in sheets if sh['mem'].any()]
            got = {'sheets': sheets[:1 + SHEETS], 'shown': 1.0, 'top': max(tp) if tp else 0.0}
        if len(_cache) > 40: _cache.clear()
        _cache[key] = got
    return _cache[key]


def fresh_field(k, option):
    """field() while a view is worked out finer, for every place of base's grid: each place takes the taken place before it"""
    L = lattice(k); sh = _fresh_whole(k, opt(option))['sheets'][0]; s = L['s']; nr, nc = L['shape']

    def wide(a): return np.repeat(np.repeat(a, s, axis=0), s, axis=1)[:nr, :nc]
    return wide(sh['mem']), wide(sh['up'])


def _merge(boxes):
    """windows (first row, last row, first column, last column) that overlap are one"""
    boxes = [list(b) for b in boxes]; merged = True
    while merged:
        merged = False
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if a[0] <= b[1] and b[0] <= a[1] and a[2] <= b[3] and b[2] <= a[3]:
                    boxes[i] = [min(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3])]; del boxes[j]; merged = True; break
            if merged: break
    return boxes


def _fine_solids(k, option, level, only, tag):
    """solids() for the windows wish.ZOOM names, from a grid wish.ZOOM['fine'] times as fine -> a list that holds the list of the records"""
    a = 9.0 if level is None else float(level); S = B.shape(k); f = int(W.ZOOM['fine']); sel = None if only is None else np.asarray(only, bool)
    if option == 'circle' or option in P.PICKS:
        def fine(Pt):
            T = Pt.far if option == 'circle' else fresh(k, option, Pt.X[0], Pt.Y[:, 0], Pt.ins)[0]['up']
            return (Pt.ins if sel is None else Pt.ins & sel[Pt.at]), (T if level is None else np.minimum(T, float(level))), -W.PLATE, -W.PLATE / 2.0
        return [BS.mesh(k, (tag, option, 0), a, None, None, None, None, fine=fine) or []]
    keys = [BS.key_of(k, (tag, option, n), a) for n in range(1 + SHEETS)]; out = []
    for w in _merge([w for key in keys for w in W.ZOOM['asks'].get(key) or ()]):
        Pt = BS.part(k, w, f)
        if Pt is None: continue
        num = np.where(Pt.ins, S['num'][Pt.at], OUT_NUM)
        for n, sh in enumerate(fresh(k, option, Pt.X[0], Pt.Y[:, 0], Pt.ins)[:1 + SHEETS]):
            mem = sh['mem'] if sel is None else sh['mem'] & sel[Pt.at]; up = sh['up']
            if sh['lo'] is None:
                r = BS.record(keys[n], Pt, mem, up if level is None else np.minimum(up, float(level)), -W.PLATE, -W.PLATE / 2.0, num)
            else:
                lo = sh['lo']
                if level is not None: mem = mem & (lo < float(level)); up = np.minimum(up, float(level))
                r = BS.record(keys[n], Pt, mem, up, lo, _rim_mid(mem, 0.5 * (up + lo)), num)
            if r is not None: out.append(r)
    return [out]


# ================================================================================================ the eye, the labels
FIT = 0.90                           # the whole fractal takes this share of the frame's width, or less
FIT_UP = 0.86                        # the plate and a shape CUT high over it take this share of the frame's height, or less
LABEL_UP = (34.0, 40.0)              # a label's line goes this far right (or left) and up from its place, finished points
SIX_APART = 2.5                      # the places of the blue line are this many picture points apart, or more


class Whole(B.View):
    """a view of base that shows the whole flat fractal: its middle in the frame's middle across, as large as leaves
    room for a shape CUT[k] high seen from pickshape's lowered eye, and never larger than base shows it"""
    def __init__(self, k, el):
        B.View.__init__(self, k, el, (0, 0)); S = B.shape(k); st = S['step']; cut = float(PS.CUT[k]); e0 = math.radians(PS.EYE)
        cols = np.flatnonzero(S['inside'].any(axis=0)); rows = np.flatnonzero(S['inside'].any(axis=1))
        xa, xb = S['x0'] + cols[0] * st, S['x0'] + cols[-1] * st; ya, yb = S['y0'] - rows[-1] * st, S['y0'] - rows[0] * st
        self.xc, self.yc = (xa + xb) / 2.0, (ya + yb) / 2.0
        self.pxu = min(float(self.pxu), FIT * B.SIZE[0] / (xb - xa), FIT_UP * B.SIZE[1] / ((yb - ya) * math.sin(e0) + cut * math.cos(e0))); self.u = self.pxu * B.SS
        self.mid = (B.SIZE[0] / 2.0, B.SIZE[1] / 2.0 + cut * self.pxu * self.cos / 2.0)


def view(k, el=None):
    """the view of an option's shape: the eye `el` degrees above the plate (pickshape's lowered eye unless given; 0 from
    the side, 90 from straight above), the shape so high in the frame that it has as much room above as below"""
    return Whole(k, PS.EYE if el is None else float(el))


def _label(v, p, h, text, strong=1.0, left=False, higher=0.0):
    """a label for the place of space (place of the rotated plate, height): its line goes LABEL_UP from it"""
    x, y = v.pxy(p, h); x, y = float(x) / B.SS, float(y) / B.SS; dx = -LABEL_UP[0] if left else LABEL_UP[0]
    W.rec('label', text=text, frm=[x, y], to=[x + dx, max(20.0, y - LABEL_UP[1] - higher)], side='r' if left else 'l', strong=float(strong))


def _place(k, row, col):
    """the place of the rotated plate of a taken place (its row and column among the taken ones)"""
    S = B.shape(k); s = int(W.MESH_STRIDE)
    return complex(S['x0'] + col * s * S['step'], S['y0'] - row * s * S['step'])


def labels(k, option, v, high, only=None, strong=1.0):
    """the labels of the option's shape: 'cut off here' where it goes on above the height it is cut off at (and 'no
    top' for the old top), else its highest place with the height `high` (a counted fact; None: it goes on). only: of
    the part of the shape on these places (the slice along the cut)."""
    if not BS.on() or W.ZOOM is not None: return
    option = opt(option); L = lattice(k); cut = float(PS.CUT[k]); sel = None if only is None else np.asarray(only, bool)[::L['s'], ::L['s']]
    best = None; on = []
    for sh in shape(k, option)['sheets']:
        mem = sh['mem'] if sel is None else sh['mem'] & sel
        if not mem.any(): continue
        up = np.where(mem, sh['up'], -1.0); a = int(np.argmax(up)); r, c = divmod(a, up.shape[1])
        if best is None or up[r, c] > best[0]: best = (float(up[r, c]), r, c)
        rr, cc = np.nonzero(mem & (sh['up'] >= cut - 1e-6)); on += list(zip(cc.tolist(), rr.tolist()))
    if best is None: return
    if on and (high is None or best[0] >= cut - 1e-6):
        on.sort(); c, r = on[int(0.7 * (len(on) - 1))]; _label(v, _place(k, r, c), cut, PS.TEXT_CUT_OFF, strong)
        if option == 'top':
            c, r = on[int(0.3 * (len(on) - 1))]; _label(v, _place(k, r, c), cut, PS.TEXT_NO_TOP, strong, left=True)
        return
    _label(v, _place(k, best[1], best[2]), best[0], PS.TEXT_HIGH % (best[0] if high is None else float(high)), strong)


def six_line(k, option, v, strong):
    """the shape of slide 6 on the cut through the middle, as a blue line just before the cut: over each place of the
    cut that the option's first solid stands on as high as the place is far from the flat fractal's edge, and down to
    the plate at the ends"""
    if strong <= 0.02 or not BS.on() or W.ZOOM is not None: return
    Sh = B.shape(k); r = BS.cut_rows(k)[0]; s = int(W.MESH_STRIDE); nc = Sh['inside'].shape[1]
    mem = np.repeat(shape(k, option)['sheets'][0]['mem'][r // s], s)[:nc] & Sh['inside'][r]; E = M.edge(k)[r]; y = Sh['y0'] - (r + 1) * Sh['step']
    ends = np.flatnonzero(np.diff(np.concatenate([[0], mem.astype(np.int8), [0]]))); every = max(1, int(round(SIX_APART / (Sh['step'] * v.pxu))))
    for a, b in zip(ends[::2], ends[1::2]):
        if b - a < 2: continue
        cols = np.unique(np.concatenate([np.arange(a, b, every), [b - 1]])); x = Sh['x0'] + cols * Sh['step']; h = E[cols].astype(float)
        x = np.concatenate([[x[0]], x, [x[-1]]]); h = np.concatenate([[0.0], h, [0.0]])
        for i in range(0, max(1, len(x) - 1), BS.RIM_MOST - 1):
            BS._line(v, x[i:i + BS.RIM_MOST] + 1j * y, h[i:i + BS.RIM_MOST], PS.SIX_COLOUR, PS.LINE_SIX, strong, through=True)


def six_label(k, option, v, strong=1.0, text=None):
    """the blue line's label, at its highest place (text: other words than "the shape of slide 6")"""
    if not BS.on(): return
    Sh = B.shape(k); r = BS.cut_rows(k)[0]; E = np.where(Sh['inside'][r], M.edge(k)[r], 0.0); col = int(np.argmax(E))
    if E[col] > 8.0 / v.pxu: _label(v, complex(Sh['x0'] + col * Sh['step'], Sh['y0'] - r * Sh['step']), float(E[col]), text or PS.TEXT_SIX, strong, left=True, higher=26.0)
