# -*- coding: utf-8 -*-
"""own.py : a bulb's OWN COORDINATES: the chart in which the bulb is a round disc.

The 2D formula counts the points of a bulb's edge by an angle t, a share of a full circle from the bulb's root
(wish._edge_pairs: steps back from the root; 0 the root, 1/4 the bulb over the middle, 1/2 the far end, 3/4 the bulb
under the middle). The chart sets the edge on the circle of radius 1 by that angle,

    w = 1 at the root,  -1 at the far end,  +i and -i at the roots of the two 90 bulbs,

and every place inside the bulb where the smoothest map with those edge values sets it: w = u + iv with u and v each
the mean of its four neighbours at every place of the grid (two sets of equations, solved once for a bulb). Such a
map of a region onto a round disc does not fold (the theorem of Rado, Kneser and Choquet: the edge goes round the
circle once, and a disc has no dents), however the bulb bends.

    the middle     w = 0
    the spine      v = 0     (from w = 1 through the middle to w = -1)
    the arm        u = 0     (from w = i through the middle to w = -i: to the two 90 bulbs)

WHAT IT IS, BY THE 2D FORMULA. Where the formula brings the middle bulb's own point back to itself (the Basilica,
the Rabbit), one round of the formula SQUARES w in the middle bulb (check_square: w of where a place goes is w of
the place, squared), and a step of the formula from any other bulb onto the middle bulb keeps w (check_step). So
the chart is nothing but the formula's own count, inside as on the edge; the tables it is kept in are a way to
look it up, not something added. For the Mandelbrot set's bulbs (every point its own c) w is the pull of the
bulb's cycle (mlines.py: 1 at the root, 0 at the middle, -1 opposite), also on the edge alone here and smoothest
inside, which is the same map. Its 90 bulbs are at a bulb's top and bottom: where the pull is a quarter of the way
round on a round bulb, and a third of the way round on the heart (its two largest side bulbs, which come back
after three iterations). For Twisted the formula does not square w inside the bulb (its own point does not
come back to itself); the edge's count is the formula's all the same.

A SMALLER BULB, whose 90 bulbs the grid does not show as bodies, has its chart from a bigger bulb's by the
formula's own steps (_pulled): w of a place is w of where the steps take it, rotated so that the bulb's root has
w = 1. That is check_step, used as the definition. Where the formula has no steps from bulb to bulb (the
Mandelbrot set), or too few of a bulb's places land on the bigger bulb's own, the 90 bulbs are the biggest side
bulbs the grid shows next to a quarter round the edge (skin.tops_near), and the chart is solved as for a big bulb.

across.py lays a bulb's body across itself by this chart and the test (lie.py) takes it back by it.

    import own as OW
    C = OW.chart(G, b)                # None: the bulb has no 90 bulbs; else the chart (kept; cache\\own_<k>_<b>.npz)
    w = OW.at(C, G, P)                # w of the plate places P (nan: not a place of the bulb itself)
    rho, t = OW.polar(C, G, P)        # how far out (0 the middle, 1 the edge) and the edge's angle t the place lies under
    P = OW.place(C, rho, t)           # the other way round
    OW.scale(C, G, P)                 # how long one step of the own coordinates is there (units)
    C['M'], OW.arm(C, side, rho)      # the middle; the arm's places (side 1: to the 90 bulb on the left of the spine)

python own.py [k ...] draws looks\\own_<k>.png (each bulb's chart: rings of equal rho, rays of equal t) and prints
the checks.
"""
import os, sys, math
import numpy as np
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import wish as W
import skin

VERSION = 'own 2'
PULL_MOST = 80                       # a bulb's own coordinates are taken from a bigger bulb's after at most this many steps of the formula
PULL_SHARE = 0.8                     # ... if at least this share of its places land on that bulb's own places
PULL_T = 0.03                        # a side bulb the grid shows within this of a quarter round the edge is the 90 bulb itself
NR, NA = 96, 384                     # the chart taken back is kept at this many steps out from the middle and this many round it
MOST = 400000                        # the equations are solved for at most this many places; a larger bulb: on every 2nd (3rd ...) place
BACK_PTS = 70000                     # the chart is taken back from about this many of the bulb's places


def knots(G, b, way=skin.WAY, R=None):
    """the points of body b's edge at the angles t = 0, 1/64, ..., 1 (the last is the first again) -> (t, plate
    places, {1: the root of the 90 bulb on the left, -1: on the right}, {0: the root end of the spine, 1: the far
    end}), or None (no 90 bulbs)"""
    Bd = G['bodies'][b]
    if R is None: R = skin.tops(G, b, way, direct=True)
    if R is None: return None
    z = Bd['line']; E = {0: complex(z[0]), 1: complex(z[-1])}; p = skin._poly(G, b, E, R, way)
    # skin.SECS: quarter 0 the far end on the left (t from 1/2 down to 1/4), 1 the root end on the left (0 up to 1/4),
    # 2 the root end on the right (1 down to 3/4), 3 the far end on the right (1/2 up to 3/4)
    zz = np.concatenate([p[1][:-1], p[0][::-1][:-1], p[3][:-1], p[2][::-1]]); n = len(zz) - 1
    return np.arange(n + 1) / float(n), zz, R, E


def _trace(m):
    """the cells of the edge of the region m (bool, one piece, no cell of it on the grid's rim), in their order
    round it -> (rows, columns); a neck one cell wide is gone along on both sides"""
    dirs = [(0, -1), (-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1)]      # round a cell, from the west over the north
    idx = {d: i for i, d in enumerate(dirs)}
    ys, xs = np.nonzero(m); i0 = int(np.argmin(ys * m.shape[1] + xs)); start = (int(ys[i0]), int(xs[i0])); p = start; bd = 0; out = [start]; first = None
    for _ in range(8 * int(m.sum()) + 16):
        for i in range(1, 9):
            d = (bd + i) % 8; q = (p[0] + dirs[d][0], p[1] + dirs[d][1])
            if m[q]:
                e = (d - 1) % 8; prev = (p[0] + dirs[e][0], p[1] + dirs[e][1]); move = (p, q)
                if first is None: first = move
                elif move == first: return np.array([c[0] for c in out[:-1]]), np.array([c[1] for c in out[:-1]])
                bd = idx[(prev[0] - q[0], prev[1] - q[1])]; p = q; out.append(q); break
        else: break                                                         # a single cell
    return np.array([c[0] for c in out]), np.array([c[1] for c in out])


def _edge_angles(G, m, box, kn):
    """for the region m (the bulb's own places inside the box): the cells of its edge in their order and the angle t
    of each -> (rows, columns, t, how far the knots lay from the cells they were found at, on average), by the knots
    kn (knots): each knot is found on the edge in turn, between two knots t grows evenly with the way gone along the edge"""
    step = G['step']; r0, r1, c0, c1 = box; cy, cx = _trace(m)
    z = (G['x0'] + step * (cx + c0)) + 1j * (G['y0'] - step * (cy + r0)); n = len(z); tk, zk = kn[0], kn[1]; best = None
    for rev in (False, True):
        base = np.arange(n)[::-1] if rev else np.arange(n); k0 = int(np.argmin(np.abs(z[base] - zk[0]))); order = np.roll(base, -k0); zz = z[order]
        at = [0]; miss = 0.0; win = max(8, n // 6)
        for j in range(1, len(zk) - 1):
            lo = at[-1]; hi = min(n - 1, lo + win)
            if hi <= lo: at.append(lo); continue
            d = np.abs(zz[lo:hi + 1] - zk[j]); i = int(np.argmin(d)); at.append(lo + i); miss += float(d[i])
        at.append(n)
        if best is None or miss < best[0]: best = (miss, order, at)
    miss, order, at = best; zz = z[order]; s = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(np.r_[zz, zz[0]])))]); t = np.zeros(n)
    for j in range(len(at) - 1):
        a, e = at[j], at[j + 1]
        if e > a: t[a:e] = tk[j] + (tk[j + 1] - tk[j]) * (s[a:e] - s[a]) / max(s[e] - s[a], 1e-12)
    return cy[order], cx[order], t, miss / max(1, len(zk) - 2)


def _solve(m, ey, ex, et):
    """u + iv on the region m (bool): exp(2 pi i t) on the cells of its edge, inside every cell the mean of its four
    neighbours -> complex grid (nan outside m)"""
    from scipy import sparse
    from scipy.sparse.linalg import splu
    Hh, Ww = m.shape; val = np.zeros(m.shape, complex); cnt = np.zeros(m.shape); np.add.at(val, (ey, ex), np.exp(2j * math.pi * et)); np.add.at(cnt, (ey, ex), 1.0)
    fixed = cnt > 0; val[fixed] /= np.maximum(np.abs(val[fixed]), 1e-12)
    # a cell of m that touches the outside and was not gone along: as the nearest cell that was
    rim = m & ~fixed & ~ndi.binary_erosion(m)
    if rim.any():
        idx = ndi.distance_transform_edt(~fixed, return_distances=False, return_indices=True); val[rim] = val[idx[0][rim], idx[1][rim]]; fixed |= rim
    free = m & ~fixed; n = int(free.sum()); out = np.full(m.shape, np.nan + 0j); out[fixed] = val[fixed]
    if not n: return out
    num = -np.ones(m.shape, np.int64); num[free] = np.arange(n); rows = [np.arange(n)]; cols = [np.arange(n)]; vals = [np.full(n, 4.0)]; rhs = np.zeros(n, complex)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        nb = np.full(m.shape, -1, np.int64); fx = np.zeros(m.shape, bool); vv = np.zeros(m.shape, complex)
        dst = (slice(max(-dy, 0), Hh + min(-dy, 0)), slice(max(-dx, 0), Ww + min(-dx, 0))); src = (slice(max(dy, 0), Hh + min(dy, 0)), slice(max(dx, 0), Ww + min(dx, 0)))
        nb[dst] = num[src]; fx[dst] = fixed[src]; vv[dst] = val[src]
        ok = free & (nb >= 0); rows.append(num[ok]); cols.append(nb[ok]); vals.append(np.full(int(ok.sum()), -1.0))
        ok = free & fx; np.add.at(rhs, num[ok], vv[ok])
    A = sparse.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)); lu = splu(A)
    out[free] = lu.solve(rhs.real) + 1j * lu.solve(rhs.imag); return out


def _pulled(G, b, m, box, way):
    """THE OWN COORDINATES OF A SMALLER BULB, BY THE FORMULA. The formula's steps take a bulb onto bigger and bigger
    bulbs, each time the whole of the one onto the whole of the next, angles kept (only the bulb that holds the
    point 0 is folded double, and that one has its coordinates made directly). So a bulb's own coordinates are the
    coordinates, in the first bulb on its way that has them made directly (chart: from its edge), of where the steps
    take each of its places: rotated so that the bulb's own root is at 1. Nothing of it is read off the bulb's own
    small edge. -> (w over the box (nan: not a place of the bulb), {1: the root of the 90 bulb on the left, -1: on
    the right}: the points of the edge at i and -i, or the root of a side bulb the grid shows there, 0.0), or None
    (every point its own c; no such bulb within PULL_MOST steps; fewer than PULL_SHARE of the places land on it)"""
    import lines as L
    import rules as R
    k = G['k']
    if L.own_c(k): return None
    c = B.F[k]['c']; rot = B._rot(k); step = G['step']; r0, r1, c0, c1 = box; Bd = G['bodies'][b]; bodies = G['bodies']
    ys, xs = np.nonzero(m); z = (G['x0'] + step * (xs + c0)) + 1j * (G['y0'] - step * (ys + r0)); q = z / rot
    deep = int(np.argmax(G['far'][ys + r0, xs + c0])); root = complex(Bd['line'][0]) / rot; C0 = None
    for _ in range(PULL_MOST):
        q = q * q + c; root = root * root + c
        if not np.isfinite(q[deep]) or abs(q[deep]) > 4.0: return None
        d = int(R.look(G, G['full'], np.array([q[deep] * rot]), 0)[0])
        if d and d != b and d in bodies and skin.tops(G, d, way, direct=True) is not None:
            C0 = chart(G, d, way)
            if C0 is not None and np.isfinite(at(C0, G, np.array([q[deep] * rot]))[0].real): break
            C0 = None
    if C0 is None: return None
    wv = at(C0, G, q * rot); ok = np.isfinite(wv.real)
    if ok.mean() < PULL_SHARE: return None
    w0 = at(C0, G, np.array([root * rot]), near=True)[0]
    if not np.isfinite(w0.real) or abs(w0) < 0.5: return None
    wv = wv * np.conj(w0 / abs(w0)); w = np.full(m.shape, np.nan + 0j); w[ys[ok], xs[ok]] = wv[ok]
    if not ok.all():                                                        # a place of the bulb's rim that lands just off the bigger bulb's own places: as its nearest place, on the edge
        idx = ndi.distance_transform_edt(~np.isfinite(w.real), return_distances=False, return_indices=True); fill = w[idx[0], idx[1]]; bad = m & ~np.isfinite(w.real)
        w[bad] = fill[bad] / np.maximum(np.abs(fill[bad]), 1e-9)
    # which side is the left: the bigger bulb may count its edge the other way round (a bulb that hangs the other way up)
    j = int(np.argmin(np.abs(w[ys, xs] - 0.7j))); _s, off, _ok = W.chart(Bd, np.array([z[j]]))
    if off[0] < 0: w = np.conj(w)
    edge = m & ~ndi.binary_erosion(m); ey, ex = np.nonzero(edge); ez = (G['x0'] + step * (ex + c0)) + 1j * (G['y0'] - step * (ey + r0)); ew = w[ey, ex]; Rp = {}
    for side, t0 in ((1, 0.25), (-1, 0.75)):
        e0 = ez[int(np.argmin(np.abs(ew - (1j if side > 0 else -1j))))]; best = None
        for q_, at_, kind in Bd['kids']:
            if kind != 'side': continue
            i = int(np.argmin(np.abs(ez - at_))); t = (np.angle(ew[i]) / (2.0 * math.pi)) % 1.0
            if abs(ez[i] - at_) <= 3.0 * step and abs(t - t0) <= PULL_T:
                n_ = skin._cells(G, q_)
                if best is None or n_ > best[0]: best = (n_, complex(at_))
        Rp[side] = complex(e0) if best is None else best[1]
    return w, Rp, 0.0


def _sig(G): return '%s|%s|%d|%d|%d' % (VERSION, W._sig(G['k']), NR, NA, MOST)


def chart(G, b, way=skin.WAY):
    """body b's own coordinates -> None (the bulb has no 90 bulbs, or no edge to go round), or {'box' (the part of
    the grid the bulb's own places lie in), 'w' (complex64 over the box; nan: not a place of the bulb), 'M' (the
    middle), 'Z' (the chart taken back: the plate places at rho = i / NR, t = j / NA), 'R', 'E' (knots), 'miss'
    (how far the knots lay from the edge they were found on, in grid steps: a check)}"""
    b = int(b); kept = G.setdefault('_own', {})
    if b in kept: return kept[b]
    kept[b] = None
    if b not in G['bodies']: return None
    path = os.path.join(B.CACHE, 'own_%s_%d.npz' % (G['k'], b))
    if os.path.isfile(path):
        try:
            Zf = np.load(path, allow_pickle=False)
            if str(Zf['sig']) == _sig(G):
                kept[b] = {'box': tuple(int(a) for a in Zf['box']), 'w': Zf['w'], 'M': complex(Zf['M']), 'Z': Zf['Z'], 'R': {1: complex(Zf['R'][0]), -1: complex(Zf['R'][1])},
                           'E': {0: complex(Zf['E'][0]), 1: complex(Zf['E'][1])}, 'miss': float(Zf['miss']), 'pulled': bool(Zf['pulled'])}
                return kept[b]
        except Exception: pass
    way_ = way if int(way) >= 2 else skin.WAY; kn = knots(G, b, way_)
    own = (G['full'] == b) & G['inside']; lab, n = ndi.label(own, structure=np.ones((3, 3)))
    if not n: return None
    if n > 1: own = lab == (1 + int(np.argmax(ndi.sum(own, lab, np.arange(1, n + 1)))))
    own = ndi.binary_fill_holes(own); rows = np.nonzero(own.any(axis=1))[0]; cols = np.nonzero(own.any(axis=0))[0]
    r0, r1, c0, c1 = max(rows[0] - 2, 0), min(rows[-1] + 3, own.shape[0]), max(cols[0] - 2, 0), min(cols[-1] + 3, own.shape[1]); m = own[r0:r1, c0:c1]
    if m[0].any() or m[-1].any() or m[:, 0].any() or m[:, -1].any(): return None          # the bulb reaches the grid's rim
    step = G['step']; s = max(1, int(math.ceil(math.sqrt(m.sum() / float(MOST))))); got = None
    if kn is None:
        # the grid does not show the bulb's 90 bulbs: its coordinates from a bigger bulb's, by the formula's own steps (_pulled);
        # failing that (every point its own c: no step leads from bulb to bulb), from the side bulbs the grid does show
        got = _pulled(G, b, m, (r0, r1, c0, c1), way_)
        if got is None:
            Rn = skin.tops_near(G, b, way_); kn = None if Rn is None else knots(G, b, way_, R=Rn)
            if kn is None: return None
    if got is not None: w, Rp, miss = got; kn = (None, None, Rp, {0: complex(G['bodies'][b]['line'][0]), 1: complex(G['bodies'][b]['line'][-1])})
    elif s == 1:
        ey, ex, et, miss = _edge_angles(G, m, (r0, r1, c0, c1), kn); w = _solve(m, ey, ex, et)
    else:
        # a large bulb: the equations on every s-th place (with a rim of one cell round them), the places between from their neighbours
        mc = m[::s, ::s]; lab, n = ndi.label(mc, structure=np.ones((3, 3)))
        if n > 1: mc = lab == (1 + int(np.argmax(ndi.sum(mc, lab, np.arange(1, n + 1)))))
        mc = np.pad(ndi.binary_fill_holes(mc), 1); Gc = {'step': step * s, 'x0': G['x0'] + step * c0 - step * s, 'y0': G['y0'] - step * r0 + step * s}
        ey, ex, et, miss = _edge_angles(Gc, mc, (0, 0, 0, 0), kn)
        wc = _solve(mc, ey, ex, et); bad = ~np.isfinite(wc.real); idx = ndi.distance_transform_edt(bad, return_distances=False, return_indices=True); wc = wc[idx[0], idx[1]]
        yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]; co = np.stack([yy / float(s) + 1.0, xx / float(s) + 1.0])
        w = ndi.map_coordinates(wc.real, co, order=1, mode='nearest') + 1j * ndi.map_coordinates(wc.imag, co, order=1, mode='nearest'); w[~m] = np.nan
    # taken back: the plate places of rho and t, from the bulb's places (a share of them: the map is smooth)
    ys, xs = np.nonzero(m); keep = max(1, int(math.sqrt(len(ys) / float(BACK_PTS)))); pick = ((ys % keep) == 0) & ((xs % keep) == 0); edge = m & ~ndi.binary_erosion(m); pick |= edge[ys, xs]
    ys, xs = ys[pick], xs[pick]; ww = w[ys, xs]; zz = (G['x0'] + step * (xs + c0)) + 1j * (G['y0'] - step * (ys + r0)); ok = np.isfinite(ww.real); ww, zz = ww[ok], zz[ok]
    from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
    pts = np.stack([ww.real, ww.imag], -1); lin = LinearNDInterpolator(pts, np.stack([zz.real, zz.imag], -1)); near = NearestNDInterpolator(pts, np.stack([zz.real, zz.imag], -1))
    rr = np.arange(NR + 1) / float(NR); aa = 2.0 * math.pi * np.arange(NA) / float(NA); q = rr[:, None] * np.exp(1j * aa[None, :]); qq = np.stack([q.real.ravel(), q.imag.ravel()], -1)
    val = lin(qq); miss_ = ~np.isfinite(val[:, 0])
    if miss_.any(): val[miss_] = near(qq[miss_])
    Z = (val[:, 0] + 1j * val[:, 1]).reshape(q.shape); Z[0, :] = Z[0, :].mean()
    C = {'box': (int(r0), int(r1), int(c0), int(c1)), 'w': w.astype(np.complex64), 'M': complex(Z[0, 0]), 'Z': Z, 'R': kn[2], 'E': kn[3], 'miss': float(miss), 'pulled': got is not None}
    try:
        os.makedirs(B.CACHE, exist_ok=True); tmp = path[:-4] + '.%d.part.npz' % os.getpid()
        np.savez_compressed(tmp, sig=_sig(G), box=np.array(C['box']), w=C['w'], M=np.array(C['M']), Z=Z, R=np.array([kn[2][1], kn[2][-1]]), E=np.array([kn[3][0], kn[3][1]]), miss=np.array(miss), pulled=np.array(got is not None)); os.replace(tmp, path)
    except Exception: pass
    kept[b] = C; return C


def at(C, G, P, near=False):
    """w of the plate places P (the nearest place of the grid; nan: not a place of the bulb itself). near: w between
    the places of the grid too (from the four places round P), and a place that is not the bulb's own gets the w of
    the bulb's nearest place (for a surface that is drawn from the bulb: its rim, and places finer than the grid)"""
    P = np.asarray(P, complex); r0, r1, c0, c1 = C['box']; w = C['w']; fx = (P.real - G['x0']) / G['step'] - c0; fy = (G['y0'] - P.imag) / G['step'] - r0
    if near:
        if not ('_wn' in C):
            bad = ~np.isfinite(w.real); idx = ndi.distance_transform_edt(bad, return_distances=False, return_indices=True); C['_wn'] = w[idx[0], idx[1]].astype(complex)
        w = C['_wn']; fx = np.clip(fx, 0.0, w.shape[1] - 1.000001); fy = np.clip(fy, 0.0, w.shape[0] - 1.000001); ix = fx.astype(np.int64); iy = fy.astype(np.int64); ax = fx - ix; ay = fy - iy
        return (1 - ay) * ((1 - ax) * w[iy, ix] + ax * w[iy, ix + 1]) + ay * ((1 - ax) * w[iy + 1, ix] + ax * w[iy + 1, ix + 1])
    ix = np.round(fx).astype(np.int64); iy = np.round(fy).astype(np.int64)
    ok = (ix >= 0) & (ix < w.shape[1]) & (iy >= 0) & (iy < w.shape[0]); out = np.full(P.shape, np.nan + 0j); out[ok] = w[iy[ok], ix[ok]]; return out


def scale(C, G, P):
    """how long one whole step of the own coordinates is at the plate places P, in units (the chart's own measure
    there: a height h over the place is h / scale high in the bulb's own coordinates)"""
    P = np.asarray(P, complex); r0, r1, c0, c1 = C['box']
    if not ('_sc' in C):
        w = C['w'].astype(complex); gy, gx = np.gradient(w, G['step']); det = np.abs((np.conj(gx) * gy).imag); ok = np.isfinite(det) & (det > 1e-9)
        sc = np.where(ok, 1.0 / np.sqrt(np.where(ok, det, 1.0)), np.nan); idx = ndi.distance_transform_edt(~ok, return_distances=False, return_indices=True); C['_sc'] = sc[idx[0], idx[1]]
    sc = C['_sc']; fx = np.clip((P.real - G['x0']) / G['step'] - c0, 0.0, sc.shape[1] - 1.000001); fy = np.clip((G['y0'] - P.imag) / G['step'] - r0, 0.0, sc.shape[0] - 1.000001)
    ix = fx.astype(np.int64); iy = fy.astype(np.int64); ax = fx - ix; ay = fy - iy
    return (1 - ay) * ((1 - ax) * sc[iy, ix] + ax * sc[iy, ix + 1]) + ay * ((1 - ax) * sc[iy + 1, ix] + ax * sc[iy + 1, ix + 1])


def polar(C, G, P, near=False):
    """the plate places P by the chart -> (rho: 0 the middle, 1 the edge; t: the edge's angle, 0 to 1; nan: not a place of the bulb)"""
    w = at(C, G, P, near); return np.abs(w), (np.angle(w) / (2.0 * math.pi)) % 1.0


def place(C, rho, t):
    """the chart taken back: the plate places that lie rho out and under the edge's angle t (rho beyond 1: straight
    on past the edge, as far as the last step went)"""
    Z = C['Z']; rho = np.asarray(rho, float); t = np.asarray(t, float) % 1.0; r = np.clip(rho, 0.0, 1.0) * NR; a = t * NA
    i = np.minimum(r.astype(int), NR - 1); j = a.astype(int) % NA; j1 = (j + 1) % NA; fr = r - i; fa = a - np.floor(a)
    out = (1 - fr) * (1 - fa) * Z[i, j] + fr * (1 - fa) * Z[i + 1, j] + (1 - fr) * fa * Z[i, j1] + fr * fa * Z[i + 1, j1]
    far = rho > 1.0
    if np.any(far):
        back = NR // 5; e = (1 - fa) * Z[NR, j] + fa * Z[NR, j1]; e0 = (1 - fa) * Z[NR - back, j] + fa * Z[NR - back, j1]; out = np.where(far, e + (rho - 1.0) * (e - e0) * (NR / float(back)), out)
    return out


def arm(C, side, rho):
    """the arm's places: from the middle (rho 0) to the root of the 90 bulb on the left of the spine (side 1) or on
    the right (-1), and straight on past it"""
    return place(C, rho, np.full(np.shape(rho), 0.25 if side > 0 else 0.75))


def check_square(G, b, n=4000):
    """the middle bulb of a fractal whose own point comes back to itself after p steps: is w of where p steps of the
    formula take a place the square of the place's w? -> (the mean and the largest of |w(after) - w(before)^2| over
    places no nearer the edge than rho 0.9)"""
    import lines as L
    k = G['k']; c = B.F[k]['c']; rot = B._rot(k); p = L.cycle(c)['p']; C = chart(G, b); r0, r1, c0, c1 = C['box']
    ys, xs = np.nonzero(np.isfinite(C['w'].real) & (np.abs(C['w']) < 0.9)); rng = np.random.default_rng(1); pick = rng.choice(len(ys), size=min(n, len(ys)), replace=False)
    z = (G['x0'] + G['step'] * (xs[pick] + c0)) + 1j * (G['y0'] - G['step'] * (ys[pick] + r0)); w0 = C['w'][ys[pick], xs[pick]]; q = z / rot
    for _ in range(p): q = q * q + c
    w1 = at(C, G, q * rot); ok = np.isfinite(w1.real); d = np.abs(w1[ok] - w0[ok].astype(complex) ** 2)
    return float(d.mean()), float(d.max()), int(ok.sum())


def check_step(G, b, n=3000, most=60):
    """a bulb that is not the middle bulb: is w of a place the w of where the formula's steps take it in the middle
    bulb? -> (the mean and the largest of the difference over places no nearer the edge than rho 0.9, how many
    steps), or None (the steps do not reach the middle bulb, or it has no chart)"""
    k = G['k']; c = B.F[k]['c']; rot = B._rot(k); mid = G['mid']; C = chart(G, b); C0 = chart(G, mid)
    if C is None or C0 is None or b == mid: return None
    r0, r1, c0, c1 = C['box']; ys, xs = np.nonzero(np.isfinite(C['w'].real) & (np.abs(C['w']) < 0.9))
    if not len(ys): return None
    rng = np.random.default_rng(2); pick = rng.choice(len(ys), size=min(n, len(ys)), replace=False)
    z = (G['x0'] + G['step'] * (xs[pick] + c0)) + 1j * (G['y0'] - G['step'] * (ys[pick] + r0)); w0 = C['w'][ys[pick], xs[pick]].astype(complex); q = z / rot
    mz = C['M'] / rot
    for steps in range(1, most + 1):
        q = q * q + c; mz = mz * mz + c
        if np.isfinite(at(C0, G, np.array([mz * rot]))[0].real) and abs(at(C0, G, np.array([mz * rot]))[0]) < 0.2:
            w1 = at(C0, G, q * rot); ok = np.isfinite(w1.real)
            if not ok.any(): return None
            d = np.minimum(np.abs(w1[ok] - w0[ok]), np.abs(w1[ok] - np.conj(w0[ok])))      # (a bulb that hangs the other way up counts its angle the other way round)
            return float(d.mean()), float(d.max()), steps, bool(np.abs(w1[ok] - w0[ok]).mean() <= np.abs(w1[ok] - np.conj(w0[ok])).mean())
    return None


def look(G, bs, path, size=1400):
    """a picture of the charts of the bodies bs: rings of equal rho, rays of equal t (the spine dark, the arm red)"""
    from PIL import Image, ImageDraw
    ins = G['inside']; ys, xs = np.nonzero(ins); x0, x1 = G['x0'] + G['step'] * xs.min(), G['x0'] + G['step'] * xs.max(); y1, y0 = G['y0'] - G['step'] * ys.min(), G['y0'] - G['step'] * ys.max()
    sc = size / max(x1 - x0, y1 - y0); img = Image.new('RGB', (int((x1 - x0) * sc) + 20, int((y1 - y0) * sc) + 20), (255, 255, 255)); d = ImageDraw.Draw(img)
    sub = ins[::2, ::2]; sy, sx = np.nonzero(sub)
    for y, x in zip(sy[::3], sx[::3]):
        px = 10 + (G['x0'] + G['step'] * 2 * x - x0) * sc; py = 10 + (y1 - (G['y0'] - G['step'] * 2 * y)) * sc; d.point((px, py), (225, 225, 225))

    def xy(z): return [(10 + (p.real - x0) * sc, 10 + (y1 - p.imag) * sc) for p in np.atleast_1d(z)]
    for b in bs:
        C = chart(G, b)
        if C is None: continue
        for r in (0.2, 0.4, 0.6, 0.8, 0.95): d.line(xy(place(C, np.full(193, r), np.arange(193) / 192.0)), (90, 120, 190), 1)
        for j in range(32):
            col = (40, 40, 40) if j % 16 == 0 else ((198, 40, 40) if j % 8 == 0 else (150, 170, 150)); d.line(xy(place(C, np.linspace(0, 1, 49), np.full(49, j / 32.0))), col, 2 if j % 8 == 0 else 1)
    img.save(path); return path


if __name__ == '__main__':
    import time
    import lie as LI
    os.makedirs(B.LOOKS, exist_ok=True)
    for k in [int(a) for a in sys.argv[1:] if a.isdigit()] or B.K_ALL:
        if k == 9:
            import mset as MS; MS.shape()
        G = W.geo(k); t0 = time.time(); bs = [b for b, _m, _r in LI._across_bulbs(k, skin.WAY)]
        for b in bs:
            C = chart(G, b); print('%s bulb %d: the knots lie %.2f grid steps from the edge they were found on; the middle %s' % (B.F[k]['name'], b, C['miss'] / G['step'], np.round(C['M'], 4)))
        print('   %d charts, %.0f s' % (len(bs), time.time() - t0))
        import lines as L
        if not L.own_c(k):
            try: print('   the middle bulb, one round of the formula squares w: off by mean %.4f, at most %.4f (%d places)' % check_square(G, G['mid']))
            except Exception as e: print('   (no check of the square: %s)' % e)
            for b in bs:
                r = check_step(G, b)
                if r: print('   bulb %d, %d steps of the formula onto the middle bulb keep w%s: off by mean %.4f, at most %.4f' % (b, r[2], '' if r[3] else ' (counted the other way round)', r[0], r[1]))
        print('   ' + look(G, bs, os.path.join(B.LOOKS, 'own_%d.png' % k)))
