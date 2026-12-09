# -*- coding: utf-8 -*-
"""pickshape.py : after a reset, the 3D shape each of the five picks gives: counted, and drawn twice.

    import pickshape as PS
    PS.CUT[k]                 the height where a shape that goes on above the picture is cut off: 1.65 x the highest
                              place of the shape without a reset (M.N[k]['peak']); see CUT_FACTOR
    C = PS.count(pick, k)     the counted shape of a pick (a key of picks.PICKS) for fractal k (0, 1, 3), see count
    PS.top(pick, k)           (height, flat place) of the shape's highest kept point; None when the shape is cut off
    PS.solid(k, pick)         the finished picture, 960 x 600: the shape above the plate seen from 38 degrees
    PS.side(k, pick)          the finished picture, 960 x 600: the shape cut through the fractal's middle from left
                              to right and seen from the side, with the shape without a reset as a blue line

    PS.view(k)                the view of the solid (a base View), the same for the five picks
    PS.side_scale(k)          the cut's scale, finished points to a unit; the flat plane lies at the frame's middle height
    PS.top_on_cut(pick, k)    (height, flat place) of the highest kept point on the cut; None when the cut is cut off
    PS.note(kind, pick, k)    what is kept beside a picture ('solid' or 'side'): its labels and where they stand

    python pickshape.py            makes everything from nothing that is not kept yet: the count of the 15 pairs
                                   (kept in cache\\pick7_<pick>_<k>.npz), the 30 pictures (cache\\pick7_solid_<pick>_<k>.png,
                                   cache\\pick7_side_<pick>_<k>.png, beside each a .json with its labels), and into
                                   shapes7\\ the two sheets (picks-solid-sheet.png, picks-side-sheet.png) and the
                                   checks (check.txt)
    python pickshape.py --fresh    counts and draws anew        --redraw     draws anew, keeps the count
    python pickshape.py --count    only the count               --procs n    how many processes work (5 unless given)
    python pickshape.py --only 0,3 only these fractals' pictures; no sheets, no checks

A point in space is kept when it never flies off under its pick's rule (picks.py: after 300 iterations neither its
spot farther than 4 from the fractal's middle nor its height over 1000).

How it is counted (the grid is base's grid, the part that is shown: one spot per drawn point of the plate):
    the furthest point,        a higher point over the same spot is higher after every iteration, so the kept heights
    a point at the side        are one unbroken stretch from the plate: its upper end is found by halving, each
                               trial judged by picks.kept
    the old top                the new height is 2 x (the spot's distance) x the height, so every height over a spot
                               does the same and only its size differs: one run of the spot gives the greatest number
                               its height is ever multiplied by, and the point is kept below 1000 / that number
    the highest place,         nothing is taken for granted: every height of a mesh from the plate to CUT is judged
    the nearest point          (the mesh is one finished point of the solid's picture fine); the upper end of the
                               unbroken stretch from the plate is then found by halving; spots whose kept heights
                               are not one unbroken stretch keep their whole column of the mesh
The cut through the middle is counted once more by itself, every drawn point of the side picture judged by picks.kept.
"""
import os, sys, math, time
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import more as M
import picks as P

SS = B.SS
FW, FH = B.SIZE[0] * SS, B.SIZE[1] * SS      # the frame as it is drawn
EYE = B.EYE_LOW                      # the solid is seen from this many degrees above the plate
OUT = os.path.join(HERE, 'shapes7')
VERSION = 'count 1'

# ---- the count
CUT_FACTOR = 1.65                    # CUT[k] is this many times the highest place of the shape without a reset. With 1.5 one
                                     # shape that has a top would not fit: Twisted's with the highest place as the new point
                                     # reaches 1.61 times; 1.65 is the smallest factor in steps of 0.05 that fits all
HALVINGS = 13                        # the furthest point, a point at the side: the upper end is found by this many halvings of 0..CUT
REFINE = 5                           # the highest place, the nearest point: halvings of one step of the mesh
ROWS = 12                            # the rows of the grid counted in one go by one process
SPOTS = 256                          # the spots whose mesh is judged in one go
OUTSIDE_EVERY = 4                    # the highest place over spots outside the flat fractal: every fourth height of the mesh is judged


class _Cut(dict):
    def __missing__(self, k):
        self[k] = CUT_FACTOR * M.N[k]['peak']; return self[k]


CUT = _Cut()


def mesh(k):
    """the heights that are judged one by one (the highest place, the nearest point): from the plate to CUT[k], not
    farther apart than one finished point of the solid's picture"""
    one = 1.0 / (B.F[k]['pxu'] * math.cos(math.radians(EYE)))
    return np.linspace(0.0, CUT[k], int(math.ceil(CUT[k] / one)) + 1)


_wins = {}


def win(k):
    """the shown part of base's grid for fractal k (the grid of the solid): 'ins' where the flat fractal is, 'num'
    the bulbs' colour numbers, 'edge' the edge distance (the shape without a reset), [down, across] = [PH, PW];
    'row_mid' the row through the fractal's middle (the cut), 'ramp' how much of each column is there (the fading end)"""
    if k not in _wins:
        S = B.shape(k); C = B._crop(k); a, b, PH, PW = C['iy0'], C['ix0'], C['PH'], C['PW']
        _wins[k] = {'ins': S['inside'][a:a + PH, b:b + PW], 'num': S['num'][a:a + PH, b:b + PW], 'edge': M.edge(k)[a:a + PH, b:b + PW],
                    'step': S['step'], 'iy0': a, 'ix0': b, 'PH': PH, 'PW': PW, 'row_mid': int(round(S['y0'] / S['step'])) - a,
                    'ramp': np.asarray(C['ramp'], np.float32)}
    return _wins[k]


def spots(k, iy, ix):
    """the flat places of the window's grid places (down iy, across ix)"""
    w = win(k); return np.asarray(M.plane_place(k, np.asarray(ix) + w['ix0'], np.asarray(iy) + w['iy0']), complex)


def _kept_mesh(pick, z, hs, c):
    """for the spots z and the heights hs: [spots, heights] True where the point is kept (picks.kept)"""
    out = np.zeros((len(z), len(hs)), bool)
    for a in range(0, len(z), SPOTS):
        zz = z[a:a + SPOTS]
        out[a:a + SPOTS] = P.kept(pick, zz[:, None] + 0 * hs[None, :], 0 * zz.real[:, None] + hs[None, :], c)
    return out


def _kept_near(z, hs, c):
    """the same for the nearest point, worked out faster: the spot's way does not depend on the height, so its
    distances are found once; the new height is picks.py's own h * |2 r - h|. A height that has passed 1000 never
    comes back under it (the next is at least h * (h - 8)), so the last height tells whether the point has flown off."""
    out = np.zeros((len(z), len(hs)), bool)
    with np.errstate(all='ignore'):
        for a in range(0, len(z), 2 * SPOTS):
            zz = z[a:a + 2 * SPOTS].copy(); m = len(zz); R = np.empty((P.NIT, m)); ok = np.ones(m, bool)
            for i in range(P.NIT):
                R[i] = np.abs(zz); zz = zz * zz + c; ok &= np.abs(zz) < P.FAR_OFF; zz[~ok] = 0
            R *= 2.0
            h = np.repeat(hs[None, :], m, axis=0); t = np.empty_like(h)
            for i in range(P.NIT):
                np.subtract(R[i][:, None], h, out=t); np.abs(t, out=t); np.multiply(h, t, out=h)
            out[a:a + 2 * SPOTS] = (h < P.HIGH_OFF) & ok[:, None]
    return out


def _band(job):
    """one process: the pick's shape over the rows ra..rb of the window of fractal k"""
    pick, k, ra, rb = job; t0 = time.time(); w = win(k); c = B.F[k]['c']; cut = CUT[k]
    sub = w['ins'][ra:rb]; iy, ix = np.nonzero(sub); iy = iy + ra; z = spots(k, iy, ix); n = len(z)
    oy, ox = np.nonzero(~sub); oy = oy + ra; zo = spots(k, oy, ox)
    flat = np.zeros(n, bool); high = np.zeros(n); whole = np.zeros(n, bool); broken = np.zeros(n, bool); topmost = np.zeros(n)
    cols = np.zeros((0, 0), np.uint8); out_kept = 0; out_spots = np.zeros((0, 2), np.int32)
    with np.errstate(all='ignore'):
        if pick == 'top':
            zz = z.copy(); prod = np.ones(n); most = np.zeros(n); ok = np.ones(n, bool)
            for _ in range(P.NIT):
                zz, prod = P.step('top', zz, prod, c); ok &= np.abs(zz) < P.FAR_OFF; zz[~ok] = 0; prod[~ok] = 0
                most = np.maximum(most, prod)
            flat = ok; upper = np.where(ok, P.HIGH_OFF / np.maximum(most, 1e-300), 0.0)      # kept below this height
            whole = ok & (cut * most < P.HIGH_OFF); high = np.where(whole, cut, np.minimum(upper, cut)); topmost = high.copy()
        elif pick in ('far', 'side'):
            flat = P.kept(pick, z, np.zeros(n), c); whole = flat & P.kept(pick, z, np.full(n, cut), c)
            lo = np.zeros(n); hi = np.full(n, cut); sel = np.flatnonzero(flat & ~whole)
            for _ in range(HALVINGS):
                mid = (lo[sel] + hi[sel]) / 2.0; kp = P.kept(pick, z[sel], mid, c)
                lo[sel] = np.where(kp, mid, lo[sel]); hi[sel] = np.where(kp, hi[sel], mid)
            high = np.where(whole, cut, lo); topmost = high.copy()
        else:
            hs = mesh(k); nh = len(hs)
            K = _kept_near(z, hs, c) if pick == 'near' else _kept_mesh(pick, z, hs, c)
            flat = K[:, 0].copy(); whole = K.all(axis=1); first = np.where(whole, nh, np.argmin(K, axis=1)); nk = K.sum(axis=1)
            broken = nk != first
            last = nh - 1 - np.argmax(K[:, ::-1], axis=1); topmost = np.where(nk > 0, hs[last], 0.0)
            lo = hs[np.maximum(first - 1, 0)].copy(); hi = hs[np.minimum(first, nh - 1)].copy(); sel = np.flatnonzero(flat & ~whole)
            for _ in range(REFINE):
                mid = (lo[sel] + hi[sel]) / 2.0; kp = P.kept(pick, z[sel], mid, c)
                lo[sel] = np.where(kp, mid, lo[sel]); hi[sel] = np.where(kp, hi[sel], mid)
            high = np.where(whole, cut, np.where(flat, lo, 0.0))
            cols = np.packbits(K[broken], axis=1)
        # over the spots outside the flat fractal
        if len(zo):
            if pick == 'peak':
                ho = mesh(k)[OUTSIDE_EVERY // 2::OUTSIDE_EVERY]
                for a in range(0, len(zo), 8 * SPOTS):
                    Ko = P.kept(pick, zo[a:a + 8 * SPOTS, None] + 0 * ho[None, :], 0 * zo[a:a + 8 * SPOTS, None].real + ho[None, :], c)
                    if Ko.any():
                        out_kept += int(Ko.sum()); j = np.flatnonzero(Ko.any(axis=1)) + a
                        out_spots = np.concatenate([out_spots, np.stack([oy[j], ox[j]], axis=1).astype(np.int32)])
            else:
                Ko = P.kept(pick, zo, np.zeros(len(zo)), c)        # the spot's own way does not depend on the height
                out_kept = int(Ko.sum()); j = np.flatnonzero(Ko); out_spots = np.stack([oy[j], ox[j]], axis=1).astype(np.int32)
    return {'pick': pick, 'k': k, 'iy': iy.astype(np.int32), 'ix': ix.astype(np.int32), 'flat': flat, 'high': high.astype(np.float32), 'whole': whole,
            'broken': broken, 'topmost': topmost.astype(np.float32), 'cols': cols, 'out_kept': out_kept, 'out_spots': out_spots, 'sec': time.time() - t0}


def cut_heights(k):
    """the heights judged on the cut through the middle: the middles of the drawn points of the side picture, from
    the flat plane up to CUT[k]"""
    step = win(k)['step']; return (np.arange(int(round(CUT[k] / step))) + 0.5) * step


def _cutrow(job):
    """one process: the pick's shape on the cut through the middle of fractal k, every drawn point judged"""
    pick, k = job; t0 = time.time(); w = win(k); c = B.F[k]['c']; hc = cut_heights(k); step = w['step']
    z = spots(k, np.full(w['PW'], w['row_mid']), np.arange(w['PW']))
    with np.errstate(all='ignore'):
        K = _kept_mesh(pick, z, hc, c)
        nk = K.sum(axis=1); last = len(hc) - 1 - np.argmax(K[:, ::-1], axis=1); on = K[:, -1].copy()        # on: kept at the last height, the shape goes on
        best = None
        if nk.max() > 0 and not on.any():
            j = np.flatnonzero((nk > 0) & (last >= last[nk > 0].max() - 2)); lo = hc[last[j]].copy(); hi = lo + step
            for _ in range(8):
                mid = (lo + hi) / 2.0; kp = P.kept(pick, z[j], mid, c); lo = np.where(kp, mid, lo); hi = np.where(kp, hi, mid)
            a = int(np.argmax(lo)); best = (float(lo[a]), complex(z[j[a]]), int(j[a]))
    return {'pick': pick, 'k': k, 'K': np.packbits(K, axis=1), 'n': len(hc), 'best': best, 'sec': time.time() - t0}


def _sig(pick, k):
    hs = mesh(k)
    return '|'.join([VERSION, pick, B._sig(k), repr(CUT[k]), repr((P.NIT, P.FAR_OFF, P.HIGH_OFF)), repr((HALVINGS, REFINE, OUTSIDE_EVERY)), repr((len(hs), float(hs[1]))),
                     repr(len(cut_heights(k)))])


def count_path(pick, k): return os.path.join(B.CACHE, 'pick7_%s_%d.npz' % (pick, k))


def _read(pick, k):
    path = count_path(pick, k)
    if not os.path.isfile(path): return None
    try:
        with np.load(path, allow_pickle=False) as Z:
            if str(Z['sig']) != _sig(pick, k): return None
            return {key: Z[key] for key in Z.files}
    except Exception: return None


_counts = {}


def count_all(pairs=None, procs=5, fresh=False, say=print):
    """counts the pairs (pick, k) that are not kept yet (all 15 unless given; all anew with fresh) on `procs`
    processes and keeps each in cache\\pick7_<pick>_<k>.npz. -> seconds it took"""
    import multiprocessing as mp
    pairs = list(pairs) if pairs is not None else [(p, k) for k in B.K_ALL for p in P.PICKS]
    todo = [pk for pk in pairs if fresh or _read(*pk) is None]
    if not todo: return 0.0
    t0 = time.time(); jobs = []
    order = {'peak': 0, 'near': 1, 'top': 2, 'side': 3, 'far': 4}
    for pick, k in sorted(todo, key=lambda pk: order[pk[0]]):
        PH = win(k)['PH']; jobs += [(pick, k, a, min(PH, a + ROWS)) for a in range(0, PH, ROWS)]
    got = {pk: [] for pk in todo}; cuts = {}; left = {pk: 0 for pk in todo}
    for j in jobs: left[(j[0], j[1])] += 1
    say('the count: %d pairs, %d bands of %d rows and %d cuts, on %d processes' % (len(todo), len(jobs), ROWS, len(todo), procs))
    if procs > 1 and not mp.current_process().daemon:
        pool = mp.Pool(procs); it_cut = pool.imap_unordered(_cutrow, todo, chunksize=1); it = pool.imap_unordered(_band, jobs, chunksize=1)
    else:
        pool = None; it_cut = map(_cutrow, todo); it = map(_band, jobs)
    try:
        for r in it:
            pk = (r['pick'], r['k']); got[pk].append(r); left[pk] -= 1
            if left[pk] == 0: say('   %-5s %-8s counted: %.0f s of work, %.0f s after the start' % (pk[0], B.F[pk[1]]['name'], sum(x['sec'] for x in got[pk]), time.time() - t0))
        for r in it_cut: cuts[(r['pick'], r['k'])] = r
    finally:
        if pool is not None: pool.close(); pool.join()
    for pick, k in todo: _keep(pick, k, got[(pick, k)], cuts[(pick, k)])
    sec = time.time() - t0; say('the count: done in %.0f s' % sec); return sec


def _keep(pick, k, bands, cut):
    """puts the bands of one pair together and keeps them"""
    w = win(k); PH, PW = w['PH'], w['PW']; hs = mesh(k)
    flat = np.zeros((PH, PW), bool); whole = np.zeros((PH, PW), bool); broken = np.zeros((PH, PW), bool)
    high = np.zeros((PH, PW), np.float32); topmost = np.zeros((PH, PW), np.float32); bs = []; bc = []; outs = []; out_kept = 0
    for r in sorted(bands, key=lambda r: int(r['iy'][0]) if len(r['iy']) else 0):
        iy, ix = r['iy'], r['ix']; flat[iy, ix] = r['flat']; whole[iy, ix] = r['whole']; broken[iy, ix] = r['broken']
        high[iy, ix] = r['high']; topmost[iy, ix] = r['topmost']; out_kept += r['out_kept']
        if r['broken'].any(): bs.append(np.stack([iy[r['broken']], ix[r['broken']]], axis=1)); bc.append(r['cols'])
        if len(r['out_spots']): outs.append(r['out_spots'])
    # the shape's highest kept point (None when it goes on above CUT somewhere)
    c = B.F[k]['c']; best = np.zeros(4)
    if flat.any() and not (topmost >= CUT[k] * (1 - 1e-6)).any():
        j = np.flatnonzero(topmost.ravel() >= float(topmost.max()) - 1.5 * float(hs[1])); jy, jx = np.unravel_index(j, (PH, PW)); z = spots(k, jy, jx)
        lo = topmost.ravel()[j].astype(np.float64); hi = lo + (float(hs[1]) if pick in ('peak', 'near') else CUT[k] / 2.0 ** HALVINGS)
        with np.errstate(all='ignore'):
            for _ in range(8):
                mid = (lo + hi) / 2.0; kp = P.kept(pick, z, mid, c); lo = np.where(kp, mid, lo); hi = np.where(kp, hi, mid)
        a = int(np.argmax(lo)); best = np.array([1.0, float(lo[a]), z[a].real, z[a].imag])
    cb = np.zeros(4)
    if cut['best'] is not None: cb = np.array([1.0, cut['best'][0], cut['best'][1].real, cut['best'][1].imag])
    os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'pick7_%s_%d.%d.part.npz' % (pick, k, os.getpid()))
    np.savez_compressed(tmp, sig=_sig(pick, k), flat=flat, whole=whole, broken=broken, high=high, topmost=topmost,
                        broken_spots=(np.concatenate(bs) if bs else np.zeros((0, 2), np.int32)).astype(np.int32),
                        broken_cols=np.concatenate(bc) if bc else np.zeros((0, (len(hs) + 7) // 8), np.uint8), mesh=hs,
                        outside_kept=out_kept, outside_spots=(np.concatenate(outs) if outs else np.zeros((0, 2), np.int32)).astype(np.int32),
                        best=best, cut=cut['K'], cut_n=cut['n'], cut_best=cb, cut_col=(cut['best'][2] if cut['best'] is not None else -1),
                        seconds=sum(r['sec'] for r in bands) + cut['sec'])
    os.replace(tmp, count_path(pick, k)); _counts.pop((pick, k), None)


def count(pick, k, procs=5):
    """the counted shape of the pick for fractal k on the grid of the solid ([down, across] = the window's 1128 x 1732
    spots, see win), kept in cache\\pick7_<pick>_<k>.npz and counted when it is not there. A dict:
      'flat'     the spot itself (height 0) is kept            'whole'  kept at every counted height up to CUT[k]
      'high'     the upper end of the unbroken stretch of kept heights from the plate (CUT[k] where 'whole')
      'broken'   the kept heights are NOT one unbroken stretch: something is kept above a height that is not
      'topmost'  the highest kept height of the mesh over the spot
      'mesh', 'broken_spots' [n, 2] (down, across), 'broken_cols' [n, bits]: the whole column of the mesh of each
                 broken spot (np.unpackbits(..., axis=1)[:, :len(mesh)]), what is needed to draw them truly
      'cut', 'cut_n'   the cut through the middle: np.unpackbits(cut, axis=1)[:, :cut_n] is [across, up], True where
                 the drawn point of the side picture is kept (its heights: cut_heights(k))
      'best', 'cut_best'   (there is one, height, place.real, place.imag) of the highest kept point of the shape / on the cut
      'outside_kept', 'outside_spots'   what is kept over spots outside the flat fractal
      'seconds'  the work the count took"""
    if (pick, k) not in _counts:
        d = _read(pick, k)
        if d is None:
            count_all([(pick, k)], procs=procs); d = _read(pick, k)
        _counts[(pick, k)] = d
    return _counts[(pick, k)]


def top(pick, k):
    """(height, flat place) of the shape's highest kept point; None when the shape is cut off (kept up to CUT[k]
    over some spot)"""
    b = count(pick, k)['best']
    return (float(b[1]), complex(b[2], b[3])) if b[0] else None


def top_on_cut(pick, k):
    """the same on the cut through the middle"""
    b = count(pick, k)['cut_best']
    return (float(b[1]), complex(b[2], b[3])) if b[0] else None


# ======================================================================================================= the drawing
DRAWN = 'drawn 3'
LIGHT = (-0.50, -0.87, 0.90)         # where the light comes from: the left, the front, above
SHADE = (0.50, 0.48)                 # a face is drawn at SHADE[0] + SHADE[1] * (how much it faces the light) of its colour
LINE_DARK = 0.38                     # how much darker the thin line round the outline is
GAP = 6                              # a nearer part stands in front of a farther one when this many rows between them are hidden
WALL = 4.0                           # from one row to the next the shape rises by more than this many grid steps: an upright wall
WALL_IN = 46                         # a wall takes the colour of the bulb this many grid steps inside it
SMOOTH, SMOOTH_WALL = 1.0, 5.0       # the way a face / a wall faces is read from the heights smoothed over this many grid steps
SOFT = 0.17                          # a shape that goes on above CUT goes pale over this share of CUT below it ...
PALE = 0.30                          # ... down to this much of its colour; its level upper side at CUT is drawn that pale
FLOAT_SHADE = 0.80                   # what is kept above a gap is drawn at this much of its bulb's colour
SIX_COLOUR = (37, 99, 235)           # the line of the shape without a reset
LINE_SIX = 2.2                       # ... its width, finished points
CASE_SIX = 1.3                       # ... and the white beside it where it runs over a shape
CUT_LINE = 1.6                       # the ink line round the cut, finished points
CUT_SPECK = 3.2                      # a part of the cut lower or narrower than this (finished points) gets no line round it
PLANE_LINE = 1.4                     # the flat plane's line
PLANE_MARGIN = 22                    # it ends this far from the frame's left and right edge
PLANE_FROM, PLANE_TO = 40, (18, 74)  # the label of the flat plane: from its line this far from the left edge, to this far right and below
SIDE_ROOM = 60                       # the cut: a shape CUT high leaves at least this many points above and below it
LINE_GROUND = 4.4                    # the white line under a label's line
FACE_IN = 14                         # the line of "no top" ends at least this far inside the level upper side
ANCHORS = 240                        # at most this many places are tried as a label line's start
TEXT_NO_TOP = 'no top'
TEXT_CUT_OFF = 'cut off here'
TEXT_HIGH = '%.2f high'
TEXT_PLANE = 'the flat plane'
TEXT_SIX = 'the shape of slide 6'
KINDS = ('solid', 'side')


_views = {}


def view(k):
    """the view of the solid for fractal k, the same for the five picks: the lowered eye, the window's middle at
    the frame's middle across and so high that a block CUT[k] high over the whole flat fractal, with the plate's rim
    under it, has as much room above as below"""
    if k not in _views:
        w = win(k); PH = w['PH']; e = math.radians(EYE); TP = max(1, int(round(PH * math.sin(e)))); kk = TP / float(PH)
        rows = np.flatnonzero(w['ins'].any(axis=1)); up = CUT[k] * B.F[k]['pxu'] * SS * math.cos(e)
        yp = (FH - (rows[0] + 0.5) * kk + up - (rows[-1] + 1) * kk - B.THICK * SS) / 2.0
        _views[k] = B.View(k, EYE, (B.SIZE[0] // 2, int(round((yp + TP / 2.0) / SS))))
    return _views[k]


def view_room(k):
    """(above, below): the finished points left above a block CUT[k] high and below the plate's rim in view(k)"""
    w = win(k); v = view(k); PH = w['PH']; TP = max(1, int(round(PH * v.sin))); kk = TP / float(PH); yp = float(int(round(v.mid[1] * SS - TP / 2.0)))
    rows = np.flatnonzero(w['ins'].any(axis=1))
    return ((yp + (rows[0] + 0.5) * kk - CUT[k] * v.u * v.cos) / SS, (FH - (yp + (rows[-1] + 1) * kk + B.THICK * SS)) / SS)


def side_scale(k):
    """the cut's scale for fractal k, finished points to a unit, across and up alike: base's scale, or smaller where
    a shape CUT[k] high would leave less than SIDE_ROOM points above and below"""
    return min(B.F[k]['pxu'], (B.SIZE[1] / 2.0 - SIDE_ROOM) / CUT[k])


def _some(pts, most=ANCHORS):
    pts = np.asarray(pts, float).reshape(-1, 2)
    return pts[::max(1, int(math.ceil(len(pts) / float(most))))]


def _surface(k, H, on, d=None):
    """the shape whose upper side stands H units over each spot of the window (0 outside the flat fractal), as
    view(k) sees it, found as slide 6 finds its solid: for every place of the frame the first row of the grid,
    counted from the front, whose upper side stands at or above the line of sight. on: the spots whose kept heights
    go on above CUT[k]. d: a count with broken spots; what is kept there above a gap is drawn too.
    -> dict: 'rgb' [FH, PW, 3], 'seen' [FH, PW], 'face' [FH, PW] the level upper side at CUT, 'floating' the drawn
    points that show something kept above a gap"""
    w = win(k); v = view(k); PH, PW = w['PH'], w['PW']; step = w['step']; cut = CUT[k]
    TP = max(1, int(round(PH * v.sin))); yp = float(int(round(v.mid[1] * SS - TP / 2.0))); kk = TP / float(PH); ucos = v.u * v.cos
    n = PH + 1                                                                 # the front row first; before it one empty row
    h = np.concatenate([np.zeros((1, PW), np.float32), H[::-1].astype(np.float32)]); ins = np.concatenate([np.zeros((1, PW), bool), w['ins'][::-1]])
    on_plate = (yp + (PH - np.arange(n) + 0.5) * kk).astype(np.float32)        # the frame height of each row on the plate
    V = h * np.float32(ucos) - on_plate[:, None]
    Mx = np.maximum.accumulate(V, axis=0); rows = np.arange(n, dtype=np.int32)[:, None]
    hold = np.maximum.accumulate(np.where(V >= Mx, rows, 0), axis=0)
    tau = -(np.arange(FH, dtype=np.float32) + 0.5); J = np.empty((FH, PW), np.int32)
    for c in range(PW): J[:, c] = np.searchsorted(Mx[:, c], tau, side='left')
    hit = J < n; j1 = np.minimum(J, n - 1); j0 = np.maximum(j1 - 1, 0); cc = np.arange(PW)[None, :]
    V0, V1 = V[j0, cc], V[j1, cc]
    f = np.where(J > 0, (tau[:, None] - V0) / np.maximum(V1 - V0, 1e-6), 1.0).clip(0, 1).astype(np.float32)
    h0, h1 = h[j0, cc], h[j1, cc]; i0, i1 = ins[j0, cc], ins[j1, cc]
    wall = hit & i1 & (J > 0) & ((h1 - h0) > WALL * step)
    seen = hit & (J > 0) & (((i0 * (1 - f) + i1 * f) >= 0.5) | wall)
    hv = h0 * (1 - f) + h1 * f
    jn = np.where((f >= 0.5) | wall, j1, j0); rn = np.clip(PH - jn, 0, PH - 1)   # the window's row of the seen place
    # the way faces and walls face, the colour of a wall
    Hs = ndi.gaussian_filter(H.astype(np.float32), SMOOTH); gy, gx = np.gradient(Hs); gx = gx / step; gy = -gy / step
    L = np.array(LIGHT, float); L = L / np.linalg.norm(L)
    lam_face = np.clip((-gx * L[0] - gy * L[1] + L[2]) / np.sqrt(gx * gx + gy * gy + 1.0), 0, 1).astype(np.float32); del gx, gy, Hs
    Hw = ndi.gaussian_filter(H.astype(np.float32), SMOOTH_WALL); wy, wx = np.gradient(Hw); wy = -wy; nn = np.hypot(wx, wy) + 1e-12; wx, wy = wx / nn, wy / nn
    lam_wall = np.clip(-wx * L[0] - wy * L[1], 0, 1).astype(np.float32)
    rr, c2 = np.indices((PH, PW)); r_in = np.clip(np.rint(rr - wy * WALL_IN).astype(int), 0, PH - 1); c_in = np.clip(np.rint(c2 + wx * WALL_IN).astype(int), 0, PW - 1)
    num_wall = np.where(w['ins'][r_in, c_in], w['num'][r_in, c_in], w['num']); del rr, c2, r_in, c_in, wx, wy, Hw
    lam = np.where(wall, lam_wall[rn, cc], lam_face[rn, cc]); num = np.where(wall, num_wall[rn, cc], w['num'][rn, cc])
    onv = on[rn, cc] & seen
    shade = (SHADE[0] + SHADE[1] * lam).astype(np.float32)
    face = onv & (hv >= cut - 0.25 * step); shade[face] = 1.0
    rgb = np.array(B.COLOURS, np.float32)[num] * shade[..., None]
    behind = seen & ((j0 - hold[j0, cc]) >= GAP) & ((tau[:, None] - Mx[j0, cc]) <= 1.0)
    # what is kept above a gap: each kept height of the mesh over a broken spot, the nearest one in front
    floating = np.zeros((FH, PW), bool)
    if d is not None and len(d['broken_spots']):
        bs = d['broken_spots']; hs = d['mesh']; dh = float(hs[1]); K = np.unpackbits(d['broken_cols'], axis=1)[:, :len(hs)].astype(bool)
        K &= hs[None, :] > d['high'][bs[:, 0], bs[:, 1]][:, None] + dh / 2.0
        si, mi = np.nonzero(K); r = bs[si, 0].astype(np.int64); c = bs[si, 1].astype(np.int64); order = np.argsort(r, kind='stable'); r, c, mi = r[order], c[order], mi[order]
        y0 = np.floor(yp + (r + 0.5) * kk - (hs[mi] + dh / 2.0) * ucos - 0.5 * kk).astype(np.int64); fr = np.full((FH, PW), -1, np.int32)
        for dy in range(3):
            Y = y0 + dy; ok = (Y >= 0) & (Y < FH); fr[Y[ok], c[ok]] = r[ok]                    # sorted from the back: the nearest stays
        floating = (fr >= 0) & (~seen | (fr >= PH - J))
        colf = np.array(B.COLOURS, np.float32)[w['num'][np.clip(fr, 0, PH - 1), cc]] * FLOAT_SHADE
        rgb[floating] = colf[floating]; onv = onv & ~floating; face = face & ~floating; seen = seen | floating
    line = seen & ~ndi.binary_erosion(seen, iterations=SS)
    for s in range(1, SS + 1): line[s:] |= behind[:-s] & seen[s:]
    t = np.where(onv, np.clip((cut - hv) / (SOFT * cut), 0, 1), 1.0).astype(np.float32)
    rgb *= (1 - LINE_DARK * line * t)[..., None]
    rgb = 255 - (255 - rgb) * ((PALE + (1 - PALE) * t) * w['ramp'][None, :])[..., None]
    return {'rgb': rgb, 'seen': seen, 'face': face, 'floating': int(floating.sum()), 'xp': int(round(v.mid[0] * SS - PW / 2.0))}


def _put_label(img, L):
    """a label of base's, with a white line under its line"""
    ov = B._layer(img); ImageDraw.Draw(ov).line([tuple(L['frm']), tuple(L['to'])], fill=B.WHITE + (255,), width=int(round(LINE_GROUND * SS)))
    img.alpha_composite(ov); B.label(img, L['frm'], L['to'], L['text'], L['side'])


def _box(L): return M._box(M._fin(L['to']), L['side'], M._text_wide(L['text']))


def _note(L, how):
    b = _box(L); return {'text': L['text'], 'frm': [float(L['frm'][0]) / SS, float(L['frm'][1]) / SS], 'to': [float(L['to'][0]) / SS, float(L['to'][1]) / SS],
                         'side': L['side'], 'box': [float(x) for x in b], 'how': how}


def _place(img, labels, missing, anchors, text, how):
    """finds white ground for one more label (the shortest line from one of the anchors, more.py's rule)"""
    anchors = _some(anchors)
    L = M.white_place(img, anchors, text, taken=labels, gauge=False) if len(anchors) else None
    if L is None: missing.append(text); return None
    L['how'] = how; labels.append(L); return L


def _draw_solid(k, pick):
    """-> (the frame as it is drawn, the labels, the texts that found no place, what else is worth saying)"""
    d = count(pick, k); w = win(k); v = view(k); cut = CUT[k]
    H = np.where(w['ins'] & d['flat'], d['high'], 0.0).astype(np.float32); on = d['whole'] & w['ins']
    img = B.frame(); B.plate(img, v)
    S = _surface(k, H, on, d if pick == 'peak' else None)
    tile = np.dstack([np.clip(S['rgb'], 0, 255), S['seen'] * 255.0]).astype(np.uint8); B._put_tile(img, Image.fromarray(tile, 'RGBA'), S['xp'], 0)
    labels = []; missing = []; t = top(pick, k)
    if on.any():
        face = S['face']; yy, xx = np.nonzero(face & (ndi.distance_transform_edt(face) >= FACE_IN * SS))
        if pick == 'top': _place(img, labels, missing, np.stack([xx + S['xp'] + 0.5, yy + 0.5], axis=1), TEXT_NO_TOP, 'from the level upper side, the shortest line')
        above = np.zeros_like(face); above[SS + 1:] = S['seen'][:-(SS + 1)]; yy, xx = np.nonzero(face & ~above)
        _place(img, labels, missing, np.stack([xx + S['xp'] + 0.5, yy + 0.5], axis=1), TEXT_CUT_OFF, 'from the upper outline, the shortest line')
    if t is not None:
        _place(img, labels, missing, [v.at(t[1], t[0])], TEXT_HIGH % t[0], 'from the highest place')
    for L in labels: _put_label(img, L)
    return img, labels, missing, {'floating': S['floating']}


def _draw_side(k, pick):
    d = count(pick, k); w = win(k); PW = w['PW']; step = w['step']; cut = CUT[k]; n = int(d['cut_n'])
    K = np.unpackbits(d['cut'], axis=1)[:, :n].astype(bool)                    # [across, up]
    sc = side_scale(k); f = sc / B.F[k]['pxu']; u = sc * SS                    # drawn points to a unit
    up = np.ascontiguousarray(K.T[::-1]); mask = np.concatenate([up, up[::-1]], axis=0)        # the highest row first; the mirror under it
    hts = cut_heights(k); hrow = np.concatenate([hts[::-1], hts]); goes_on = K[:, -1]
    soft = np.where(goes_on[None, :], np.clip((cut - hrow)[:, None] / (SOFT * cut), 0, 1), 1.0).astype(np.float32)
    wide = max(1, int(CUT_LINE * SS)); g = int(CUT_SPECK * SS) + 1                 # a gap narrower than CUT_SPECK gets no line round it either
    closed = ndi.binary_closing(np.pad(mask, g, mode='edge'), structure=np.ones((g, g), bool))[g:-g, g:-g] | mask
    line = mask & ~ndi.binary_erosion(closed, iterations=wide, border_value=1)
    parts, nl = ndi.label(up); keep = np.zeros(nl + 1, bool)
    for i, sl in enumerate(ndi.find_objects(parts)): keep[i + 1] = min(sl[0].stop - sl[0].start, sl[1].stop - sl[1].start) >= CUT_SPECK * SS
    big = keep[parts]; line &= np.concatenate([big, big[::-1]], axis=0)
    col = np.array(B.COLOURS, np.float32)[w['num'][w['row_mid']]]; rgb = np.repeat(col[None, :, :], 2 * n, axis=0); rgb[line] = B.INK
    alpha = mask * soft * w['ramp'][None, :]
    tile = Image.fromarray(np.dstack([rgb, alpha * 255.0]).astype(np.uint8), 'RGBA')
    tw, th = int(round(PW * f)), int(round(2 * n * f))
    if (tw, th) != tile.size: tile = tile.resize((tw, th), Image.LANCZOS)
    x0 = int(round(B.SIZE[0] * SS / 2.0 - tw / 2.0)); yp = FH // 2; y0 = yp - th // 2
    img = B.frame(); B._put_tile(img, tile, x0, y0)
    filled = np.zeros((FH, FW), bool); a = np.asarray(tile.getchannel('A')) > 24
    ya, yb, xa, xb = max(0, y0), min(FH, y0 + th), max(0, x0), min(FW, x0 + tw); filled[ya:yb, xa:xb] = a[ya - y0:yb - y0, xa - x0:xb - x0]
    # the shape without a reset on the same cut: a blue line above and below, white beside it where it runs over the shape
    xs = x0 + (np.arange(PW) + 0.5) * f; e6 = w['edge'][w['row_mid']].astype(np.float64) * u; inside = w['ins'][w['row_mid']]
    ends = np.flatnonzero(np.diff(np.concatenate([[0], inside.astype(np.int8), [0]]))); lines = []
    for s, e in zip(ends[::2], ends[1::2]):
        if e - s < 2: continue
        for sign in (-1, 1):
            lines.append([(float(xs[max(s - 1, 0)]), float(yp))] + list(zip(xs[s:e].tolist(), (yp + sign * e6[s:e]).tolist())) + [(float(xs[min(e, PW - 1)]), float(yp))])
    rampx = np.interp(np.arange(FW) + 0.5, xs, w['ramp'], left=float(w['ramp'][0]), right=0.0).astype(np.float32)
    for colour, wd, only in ((B.WHITE, LINE_SIX + 2 * CASE_SIX, filled), (SIX_COLOUR, LINE_SIX, None)):
        big2 = Image.new('L', (FW * 2, FH * 2), 0); dr = ImageDraw.Draw(big2)
        for pts in lines: dr.line([(x * 2, y * 2) for x, y in pts], fill=255, width=int(round(wd * SS * 2)), joint='curve')
        al = np.asarray(big2.resize((FW, FH), Image.LANCZOS), np.float32) * rampx[None, :]
        if only is not None: al = al * only
        ov = Image.new('RGBA', (FW, FH), colour + (0,)); ov.putalpha(Image.fromarray(np.clip(al, 0, 255).astype(np.uint8))); img.alpha_composite(ov)
    ov = B._layer(img); ImageDraw.Draw(ov).line([(PLANE_MARGIN * SS, yp), (FW - PLANE_MARGIN * SS, yp)], fill=B.INK + (255,), width=int(PLANE_LINE * SS)); img.alpha_composite(ov)
    # the labels
    labels = []; missing = []; tc = top_on_cut(pick, k); cols = np.arange(PW)
    if goes_on.any():
        y_soft = yp - (cut - SOFT * cut / 2.0) * u
        if pick == 'top':
            c6 = int(np.argmax(np.where(goes_on, e6, -1.0)))
            _place(img, labels, missing, [(xs[c6], y_soft)], TEXT_NO_TOP, 'from the soft upper edge over the highest place of the shape without a reset')
        sel = cols[goes_on & (w['ramp'] > 0.9)]
        _place(img, labels, missing, np.stack([xs[sel], np.full(len(sel), y_soft)], axis=1), TEXT_CUT_OFF, 'from the soft upper edge, the shortest line')
    if tc is not None:
        _place(img, labels, missing, [(xs[int(d['cut_col'])], yp - tc[0] * u)], TEXT_HIGH % tc[0], 'from the highest place on the cut')
    L = {'text': TEXT_PLANE, 'frm': (PLANE_FROM * SS, yp + 2 * SS), 'to': ((PLANE_FROM + PLANE_TO[0]) * SS, yp + PLANE_TO[1] * SS), 'side': 'l', 'how': "slide 6's place"}
    b = _box(L); r = M.LABEL_ROOM; fin = np.asarray(B.finish(img)); part = fin[int(b[1]) - r:int(b[3]) + r + 1, int(b[0]) - r:int(b[2]) + r + 1]
    clear = (part >= 250).all() and all(b[2] + r < o[0] or o[2] + r < b[0] or b[3] + r < o[1] or o[3] + r < b[1] for o in map(_box, labels))
    if clear: labels.append(L)
    else:
        white = (fin >= 250).all(axis=2); row = white[yp // SS - 8] & white[yp // SS + 8]; xa = np.arange(PLANE_MARGIN + 2, B.SIZE[0] - PLANE_MARGIN - 2, 4)
        xa = xa[row[xa]]; _place(img, labels, missing, np.stack([xa * SS, np.full(len(xa), yp)], axis=1), TEXT_PLANE, 'from a free stretch of its line, the shortest line')
    sel = cols[inside & (w['ramp'] > 0.9) & (e6 >= 8 * SS)]
    _place(img, labels, missing, np.stack([xs[sel], yp + e6[sel]], axis=1), TEXT_SIX, 'from the blue line under the plane, the shortest line')
    for L in labels: _put_label(img, L)
    return img, labels, missing, {'scale': sc, 'plane': yp / SS}


def _draw_sig(kind, pick, k):
    return '|'.join([DRAWN, kind, _sig(pick, k), repr(view(k).mid), repr(side_scale(k)), repr((SOFT, PALE, WALL, WALL_IN, SMOOTH, SMOOTH_WALL, FLOAT_SHADE, SIDE_ROOM, FACE_IN)),
                     TEXT_NO_TOP, TEXT_CUT_OFF, TEXT_HIGH, TEXT_PLANE, TEXT_SIX])


def picture_path(kind, pick, k): return os.path.join(B.CACHE, 'pick7_%s_%s_%d.png' % (kind, pick, k))


def note_path(kind, pick, k): return os.path.join(B.CACHE, 'pick7_%s_%s_%d.json' % (kind, pick, k))


def note(kind, pick, k):
    """what was kept beside a finished picture: its labels (text, line, words' box, in finished points), the texts
    that found no white ground, and the time it took; None when the picture is not kept"""
    import json
    try:
        with open(note_path(kind, pick, k), 'r', encoding='utf-8') as fh: nt = json.load(fh)
        return nt if nt.get('sig') == _draw_sig(kind, pick, k) and os.path.isfile(picture_path(kind, pick, k)) else None
    except Exception: return None


_pictures = {}


def _picture(kind, k, pick, fresh=False):
    import json
    key = (kind, k, pick)
    if key in _pictures and not fresh: return _pictures[key]
    path = picture_path(kind, pick, k)
    if not fresh and note(kind, pick, k) is not None:
        with Image.open(path) as im: out = im.convert('RGB')
    else:
        t0 = time.time(); img, labels, missing, more = (_draw_solid if kind == 'solid' else _draw_side)(k, pick)
        out = B.finish(img, path)
        nt = {'sig': _draw_sig(kind, pick, k), 'labels': [_note(L, L.get('how', '')) for L in labels], 'missing': missing, 'seconds': time.time() - t0}; nt.update(more)
        tmp = note_path(kind, pick, k) + '.%d.part' % os.getpid()
        with open(tmp, 'w', encoding='utf-8') as fh: json.dump(nt, fh, indent=1)
        os.replace(tmp, note_path(kind, pick, k))
    if len(_pictures) > 40: _pictures.pop(next(iter(_pictures)))
    _pictures[key] = out; return out


def solid(k, pick):
    """the finished picture, 960 x 600, RGB: the pick's shape above the plate seen from 38 degrees (view(k)), drawn as
    slide 6 draws its solid, with its labels. Kept in cache\\pick7_solid_<pick>_<k>.png; drawn when it is not there."""
    return _picture('solid', k, pick)


def side(k, pick):
    """the finished picture, 960 x 600, RGB: the pick's shape cut through the fractal's middle from left to right and
    seen from the side, the same under the flat plane as in a mirror, the shape without a reset as a blue line, with
    its labels. Kept in cache\\pick7_side_<pick>_<k>.png; drawn when it is not there."""
    return _picture('side', k, pick)


def _picture_job(job):
    kind, k, pick, fresh = job; t0 = time.time(); _picture(kind, k, pick, fresh); return kind, k, pick, time.time() - t0


def draw_all(procs=5, fresh=False, ks=None, say=print):
    """draws the pictures that are not kept yet (all anew with fresh) on `procs` processes -> seconds"""
    import multiprocessing as mp
    jobs = [(kind, k, pick, fresh) for kind in KINDS for k in (ks or B.K_ALL) for pick in P.PICKS if fresh or note(kind, pick, k) is None]
    if not jobs: return 0.0
    t0 = time.time(); say('the pictures: %d to draw, on %d processes' % (len(jobs), procs))
    if procs > 1:
        with mp.Pool(procs) as pool:
            for kind, k, pick, sec in pool.imap_unordered(_picture_job, jobs, chunksize=1): say('   %-5s %-8s %-5s drawn in %.1f s' % (kind, B.F[k]['name'], pick, sec))
    else:
        for job in jobs: _picture_job(job)
    sec = time.time() - t0; say('the pictures: done in %.0f s' % sec); return sec


# ======================================================================================================== the sheets
SHEET_WIDE = 2200
HEADINGS = {'solid': 'After a reset: the 3D shape each pick gives',
            'side': "After a reset: each pick's shape cut through the middle and seen from the side. Blue line: the shape of slide 6."}
SHEET_NAMES = {'solid': 'picks-solid-sheet.png', 'side': 'picks-side-sheet.png'}
RULE = (214, 214, 210)


def row_name(pick):
    """a row's name on a sheet: the pick's number in the list's order (from 1) and its words, both from picks.py"""
    return '%d. %s' % (P.PICKS.index(pick) + 1, P.WORD[pick])


def sheet(kind):
    """the sheet of one kind of picture: five rows (the picks, in the list's order) by three columns (the fractals),
    each cell the finished picture; the heading on top, the fractals' names over the columns, each row's name over its
    three pictures. The lettering is that of slide 6's sheet. -> (the sheet, its path in shapes7\\)"""
    import re
    m, gap = 40, 26; cw = (SHEET_WIDE - 2 * m - 2 * gap) // 3; u = cw / 480.0; ch = int(round(cw * B.SIZE[1] / float(B.SIZE[0])))
    Wt = 2 * m + 3 * cw + 2 * gap; wide = Wt - 2 * m; name_px = int(round(36 * u)); f_name = B.font(name_px, True)

    def fit(texts, top):
        px = int(round(top))
        while px > 8 and max(B.font(px, True).getlength(t) for t in texts) > wide: px -= 1
        return px
    heads = [HEADINGS[kind]]; head_px = fit(heads, 72 * u)
    if head_px < name_px * 1.15:                                           # too long for one row: each sentence begins a row of its own
        heads = re.split(r'(?<=[.!?]) +', HEADINGS[kind]); head_px = fit(heads, 72 * u)
    f_head = B.font(head_px, True); lh_head = int(round(head_px * 1.27)); lh_name = int(round(name_px * 1.36)); row_gap = int(round(30 * u))
    y_head = m - int(round(head_px * 0.18)); y_cols = y_head + len(heads) * lh_head + int(round(34 * u)); y = y_cols + lh_name + int(round(10 * u))
    Ht = y + len(P.PICKS) * (lh_name + int(round(8 * u)) + ch) + (len(P.PICKS) - 1) * row_gap + m
    sh = Image.new('RGB', (Wt, Ht), B.WHITE); dr = ImageDraw.Draw(sh); xs = [m + j * (cw + gap) for j in range(3)]
    for i, t in enumerate(heads): dr.text((m, y_head + i * lh_head), t, fill=B.INK, font=f_head)
    for x, k in zip(xs, B.K_ALL): dr.text((x, y_cols), B.F[k]['name'], fill=B.INK, font=f_name)
    for pick in P.PICKS:
        dr.line([(m, y - int(round(4 * u))), (Wt - m, y - int(round(4 * u)))], fill=RULE, width=max(1, int(round(1.5 * u))))
        dr.text((m, y + int(round(4 * u))), row_name(pick), fill=B.INK, font=f_name); y += lh_name + int(round(8 * u))
        for x, k in zip(xs, B.K_ALL): sh.paste(_picture(kind, k, pick).resize((cw, ch), Image.LANCZOS), (x, y))
        y += ch + row_gap
    os.makedirs(OUT, exist_ok=True); path = os.path.join(OUT, SHEET_NAMES[kind]); tmp = path + '.part'; sh.save(tmp, 'PNG', optimize=True); os.replace(tmp, path)
    return sh, path


# ======================================================================================================== the checks
KNOWN = {('peak', 0): (0.4304, ''), ('far', 0): (0.4534, ''), ('side', 0): (0.4963, ''), ('peak', 1): (0.36, 'about'), ('far', 1): (0.3245, ''),
         ('side', 1): (0.3766, ''), ('peak', 3): (0.26, 'about'), ('far', 3): (0.1080, ''), ('side', 3): (0.2221, '')}     # the numbers known before this count
KNOWN_SHARE = {'far': (0.86, 0.77, 0.40), 'side': (1.5, 1.5, 1.5)}       # the volume against the shape without a reset, known before
TOPPED = tuple(p for p in P.PICKS if p in ('peak', 'far', 'side'))       # the picks whose shape has a top, in the list's order
SAMPLE_SEQ = ('top', 'peak', 'far', 'side', 'near')                      # check 7 draws its samples pick after pick in this fixed sequence, whatever
assert sorted(SAMPLE_SEQ) == sorted(P.PICKS)                             # the list's order is: so a pick keeps its sample when the order of the list changes
TIME_FILE = os.path.join(B.CACHE, 'pick7_count_seconds.txt')


def checks(say=print):
    """makes the checks, prints them and writes them to shapes7\\check.txt -> True when nothing is marked NOT AS EXPECTED"""
    lines = []; bad = []

    def out(t=''): lines.append(t); say(t)

    def mark(ok, t):
        out(('   ok    ' if ok else '   NOT AS EXPECTED    ') + t)
        if not ok: bad.append(t)
    name = lambda k: B.F[k]['name']
    out('The checks of pickshape.py'); out()
    out('1. The height where a shape is cut off: %.2f times the highest place of the shape without a reset' % CUT_FACTOR)
    most = 0.0
    for k in B.K_ALL:
        for pick in TOPPED:
            t = top(pick, k); r = (t[0] / M.N[k]['peak']) if t else float('inf'); most = max(most, r)
            mark(t is not None and t[0] < CUT[k], '%s, %s: highest kept point %s, that is %.4f times; cut off at %.5f' % (name(k), P.WORD[pick], '%.4f' % t[0] if t else 'none below the cut', r, CUT[k]))
    out('   the greatest of these is %.4f times: 1.5 times would cut it off; %.2f is the smallest factor in steps of 0.05 that fits all' % (most, math.ceil(most * 20 - 1e-9) / 20.0))
    out(); out('2. The highest kept point against the numbers known before')
    for k in B.K_ALL:
        for pick in TOPPED:
            t = top(pick, k); kn, about = KNOWN[(pick, k)]; diff = t[0] - kn
            out('   %-8s %-38s counted %.4f over (%.4f, %.4f); known %s%.4f; differs by %+.4f' % (name(k), P.WORD[pick], t[0], t[1].real, t[1].imag, about + ' ' if about else '', kn, diff))
            if not about: mark(abs(diff) <= 0.001, 'within 0.001 (the grid spot nearest the middle is not the middle itself)')
    out(); out('3. %s: kept at every counted height over every spot of the flat fractal, nowhere over the outside' % P.WORD['top'])
    for k in B.K_ALL:
        d = count('top', k); w = win(k); ins = w['ins']; low = ins & d['flat'] & ~d['whole']; c = B.F[k]['c']
        mark(bool((d['flat'] | ~ins).all()), '%s: every spot of the flat fractal is kept at height 0 (%d spots)' % (name(k), int(ins.sum())))
        mark(int(d['outside_kept']) == 0, '%s: kept over the outside: %d' % (name(k), int(d['outside_kept'])))
        n_low = int(low.sum())
        if n_low:
            iy, ix = np.nonzero(low); zz = spots(k, iy, ix); prod = np.ones(len(zz))
            with np.errstate(all='ignore'):
                for _ in range(P.NIT): zz, prod = P.step('top', zz, prod, c)
            after = int(((CUT[k] * prod >= P.HIGH_OFF) | (np.abs(zz) >= P.FAR_OFF)).sum()); _, npatch = ndi.label(low)
            mark(False, '%s: %d of %d spots (%.2f %%) are NOT kept at every counted height: their kept heights end under the cut (the lowest at %.4f). All lie at the '
                 'very edge: at most %.2f grid steps from it, in %d patches. There the height passes 1000 on the way and comes back; judged only after the '
                 'last iteration, %d of them would not be kept at the cut' % (name(k), n_low, int(ins.sum()), 100.0 * n_low / ins.sum(), float(d['high'][low].min()),
                                                                           float(w['edge'][low].max() / w['step']), npatch, after))
        else: mark(True, '%s: kept at every counted height over every spot' % name(k))
    out(); out('4. %s against the shape without a reset (never above it), %s (never under it); one grid step is about 0.0015' % (P.WORD['far'], P.WORD['side']))
    for k in B.K_ALL:
        w = win(k); ins = w['ins']; E = w['edge'].astype(np.float64); step = w['step']
        for pick, sign in (('far', 1.0), ('side', -1.0)):
            d = count(pick, k); gap = sign * (d['high'].astype(np.float64) - E)[ins]; share = float(d['high'][ins].sum() / E[ins].sum())
            mark(int((gap > step).sum()) == 0, '%s, %s: %s the shape without a reset by more than a grid step over %d spots, by more than half a step over %d, at all over %d '
                 'of %d; the most %.5f. Its volume is %.3f times that shape\'s (known: about %.2f)' % (name(k), P.WORD[pick], 'above' if sign > 0 else 'under', int((gap > step).sum()),
                                                                                                   int((gap > step / 2).sum()), int((gap > 0).sum()), int(ins.sum()), float(gap.max()), share,
                                                                                                   KNOWN_SHARE[pick][B.K_ALL.index(k)]))
    out(); out('5. Spots whose kept heights are not one unbroken stretch from the plate')
    for k in B.K_ALL:
        for pick in ('peak', 'near'):
            d = count(pick, k); nb = int(d['broken'].sum()); n = int(win(k)['ins'].sum()); extra = ''
            if nb:
                hs = d['mesh']; K = np.unpackbits(d['broken_cols'], axis=1)[:, :len(hs)].astype(bool); hb = d['high'][d['broken']]
                extra = '; what is kept above a gap adds %.2f %% to the volume; over these spots the unbroken part ends at %.4f on average and the highest kept height lies %.4f above that on average' % (
                    100.0 * float((K.sum(axis=1) * hs[1] - hb).clip(0).sum()) / float(d['high'][win(k)['ins']].sum()), float(hb.mean()), float((d['topmost'][d['broken']] - hb).mean()))
            out('   %-8s %-38s %d of %d spots (%.2f %%)%s' % (name(k), P.WORD[pick], nb, n, 100.0 * nb / n, extra))
            if pick == 'peak':
                out('            kept over spots outside the flat fractal (every %dth height of the mesh judged): %d places' % (OUTSIDE_EVERY, int(d['outside_kept'])))
                nt = note('solid', pick, k)
                if nt: out('            the solid shows what is kept above a gap in %d drawn points' % int(nt.get('floating', 0)))
    out(); out('6. The highest place on the cut against the shape\'s highest place')
    for k in B.K_ALL:
        for pick in TOPPED:
            t = top(pick, k); tc = top_on_cut(pick, k); low = t[0] - tc[0]
            out('   %-8s %-38s the shape %.4f, on the cut %.4f: %.4f lower%s' % (name(k), P.WORD[pick], t[0], tc[0], low, '   MORE THAN 0.005 LOWER' if low > 0.005 else ''))
    out(); out('7. A sample judged once more: 400 spots of the flat fractal per shape, each at a height between the plate and the cut, by picks.kept against the count')
    rng = np.random.default_rng(7)
    for k in B.K_ALL:
        w = win(k); iy, ix = np.nonzero(w['ins']); c = B.F[k]['c']
        sample = {pick: (rng.choice(len(iy), 400, replace=False), rng.uniform(0, CUT[k], 400)) for pick in SAMPLE_SEQ}      # each pick's sample, by its key
        for pick in P.PICKS:
            d = count(pick, k); sel, hh = sample[pick]; y, x = iy[sel], ix[sel]
            use = ~d['broken'][y, x] & (np.abs(hh - d['high'][y, x]) > 0.002)
            with np.errstate(all='ignore'): kp = P.kept(pick, spots(k, y, x), hh, c)
            want = (hh <= d['high'][y, x]) & d['flat'][y, x]; differ = int((kp != want)[use].sum())
            mark(differ == 0, '%s, %s: %d of %d differ (%d left out: broken spots, or nearer than 0.002 to the upper end)' % (name(k), P.WORD[pick], differ, int(use.sum()), int((~use).sum())))
    out(); out('8. The labels of the 30 pictures: every one there, inside the frame, on white ground, none on another')
    for kind in KINDS:
        for k in B.K_ALL:
            for pick in P.PICKS:
                nt = note(kind, pick, k)
                if nt is None: mark(False, '%s, %s, %s: the picture is not kept' % (kind, name(k), P.WORD[pick])); continue
                cut_off = top(pick, k) is None; want = ([TEXT_NO_TOP] if cut_off and pick == 'top' else []) + ([TEXT_CUT_OFF] if cut_off else [])
                t = top(pick, k) if kind == 'solid' else top_on_cut(pick, k)
                if t is not None: want.append(TEXT_HIGH % t[0])
                if kind == 'side': want += [TEXT_PLANE, TEXT_SIX]
                got = [L['text'] for L in nt['labels']]; bx = [L['box'] for L in nt['labels']]
                inside = all(b[0] >= 0 and b[1] >= 0 and b[2] <= B.SIZE[0] and b[3] <= B.SIZE[1] and 0 <= L['frm'][0] <= B.SIZE[0] and 0 <= L['frm'][1] <= B.SIZE[1] for L, b in zip(nt['labels'], bx))
                apart = all(a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1] for i, a in enumerate(bx) for b in bx[i + 1:])
                mark(sorted(got) == sorted(want) and inside and apart and not nt['missing'], '%-5s %-8s %-38s %s%s%s%s' % (kind, name(k), P.WORD[pick], ', '.join('"%s"' % g for g in got),
                     '' if sorted(got) == sorted(want) else '   WANTED: ' + ', '.join(want), '' if inside else '   OUTSIDE THE FRAME', '' if apart else '   ONE ON ANOTHER'))
    out(); out('9. The view and the times')
    for k in B.K_ALL:
        v = view(k); a, b = view_room(k)
        out('   %-8s the solid: the window\'s middle at (%d, %d), a unit of height is %.1f points; a block as high as the cut leaves %.0f points above and %.0f below. '
            'The cut: %.2f points to a unit (base\'s: %.2f), the flat plane at %d points down; a shape as high as the cut leaves %.0f points above and below'
            % (name(k), v.mid[0], v.mid[1], v.pxu * v.cos, a, b, side_scale(k), B.F[k]['pxu'], B.SIZE[1] // 2, B.SIZE[1] / 2.0 - CUT[k] * side_scale(k)))
    work = sum(float(count(p, k)['seconds']) for k in B.K_ALL for p in P.PICKS)
    out('   the count of the 15 pairs: %.0f s of work in all' % work)
    if os.path.isfile(TIME_FILE):
        with open(TIME_FILE, 'r', encoding='utf-8') as fh: out('   ' + fh.read().strip())
    secs = [note(kind, p, k)['seconds'] for kind in KINDS for k in B.K_ALL for p in P.PICKS if note(kind, p, k)]
    out('   the 30 pictures: %.0f s of work in all (%.1f s the longest)' % (sum(secs), max(secs) if secs else 0))
    out(); out('NOT AS EXPECTED: %d' % len(bad))
    for t in bad: out('   ' + t[:200])
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'check.txt'), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
    return not bad


def main(argv):
    procs = int(argv[argv.index('--procs') + 1]) if '--procs' in argv else 5
    fresh = '--fresh' in argv; t0 = time.time()
    todo = sum(1 for k in B.K_ALL for p in P.PICKS if fresh or _read(p, k) is None)
    sec = count_all(procs=procs, fresh=fresh)
    if todo == len(B.K_ALL) * len(P.PICKS):
        with open(TIME_FILE, 'w', encoding='utf-8') as fh: fh.write('the last count of all 15 pairs took %.0f s on %d processes' % (sec, procs))
    if '--count' not in argv:
        ks = [int(a) for a in argv[argv.index('--only') + 1].split(',')] if '--only' in argv else None
        sec_draw = draw_all(procs=procs, fresh=fresh or '--redraw' in argv, ks=ks)
        if ks is None:
            for kind in KINDS:
                sh, path = sheet(kind); print('%s  %d x %d  %.2f MB' % (os.path.basename(path), sh.size[0], sh.size[1], os.path.getsize(path) / 1e6), flush=True)
            checks()
        print('all of it: %.0f s (the count %.0f s, the pictures %.0f s)' % (time.time() - t0, sec, sec_draw), flush=True)
        return 0
    for k in B.K_ALL:
        print('%s: CUT %.5f, mesh %d heights %.5f apart, cut %d heights' % (B.F[k]['name'], CUT[k], len(mesh(k)), mesh(k)[1], len(cut_heights(k))))
        for pick in P.PICKS:
            d = count(pick, k); t = top(pick, k); tc = top_on_cut(pick, k); ins = win(k)['ins']
            print('   %-5s flat %d of %d | whole %d | broken %d | kept over the outside %d | top %s | on the cut %s | %.0f s of work'
                  % (pick, int(d['flat'].sum()), int(ins.sum()), int(d['whole'].sum()), int(d['broken'].sum()), int(d['outside_kept']),
                     'none' if t is None else '%.4f over (%.4f, %.4f)' % (t[0], t[1].real, t[1].imag),
                     'none' if tc is None else '%.4f over (%.4f, %.4f)' % (tc[0], tc[1].real, tc[1].imag), float(d['seconds'])), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
