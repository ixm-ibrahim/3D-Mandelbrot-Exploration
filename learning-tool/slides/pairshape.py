# -*- coding: utf-8 -*-
"""pairshape.py : two points and a reset, the 3D shape each of the six pairs gives: counted, and drawn three times.
And the same three pictures for the six shapes that were there before, so that twelve options can be shown alike.

    import pairshape as PQ
    PQ.OPTIONS                    the twelve options in the order of the lists: 'circle' (the whole circle, never
                                  reset), the five picks of picks.py, the six pairs of pairs.py. An option's number
                                  0..11 is its place in this order and nothing else: it moves when the order of
                                  picks.PICKS or pairs.PAIRS changes. Whatever belongs to an option is kept and
                                  compared under its key (the kept pictures and counts are)
    C = PQ.count(pair, k)         the counted shape of a pair (a key of pairs.PAIRS) for fractal k (0, 1, 3), see count
    PQ.picture(k, option, view)   the finished picture, 960 x 600, RGB; view 'solid' (the shape above the plate seen
                                  from 38 degrees), 'side' (cut through the fractal's middle, seen from the side) or
                                  'above' (seen from straight above: the darker, the higher)
    PQ.facts(k, option)           what the slides' sentences are chosen by: 'top', 'outside', 'gaps', 'bare', 'volume',
                                  'bodies' (see facts); option a key or its number 0..11
    PQ.twelve(k, view)            (the finished picture of the twelve options as small pictures, the twelve boxes)
    PQ.note(k, option, view)      what is kept beside a picture: its labels and where they stand

    PQ.side_xy(k, col, high)      where a place of the cut stands in the picture from the side, finished points

    python pairshape.py            makes everything from nothing that is not kept yet: the count of the 18 pairs of
                                   pair and fractal (cache\\pair8_<pair>_<k>.npz), the 108 pictures (cache\\pair8_
                                   <view>_<option>_<k>.png and ..._plain.png, beside each a .json), and into shapes8\\
                                   the facts (facts8.json), the three sheets, the nine pictures of the twelve
                                   options and the checks (check.txt, check-circle.png, check-picks-above.png)
    python pairshape.py --fresh    counts and draws anew        --redraw     draws anew, keeps the count
    python pairshape.py --count    only the count               --procs n    how many processes work (5 unless given)
    python pairshape.py --only 0,3 draws only these fractals' pictures (no facts, no sheets, no checks)

A point in space is kept when it never flies off under its pair's rule (pairs.py: in 300 iterations its spot never
farther than 4 from the fractal's middle, its height never over 1000).

How it is counted. The grid of spots is the grid of pickshape's solid (pickshape.win: the shown part of base's grid,
one spot per drawn point of the plate), every spot of it, in the flat fractal or not. Over each spot 161 heights are
judged one by one, from the plate to pickshape's CUT[k], evenly apart, with the numbers of pairs.py's own step: nothing
is taken for granted. Where a kept height lies under one that is not kept, the upper end between the two is found by
five halvings. The cut through the middle is counted once more by itself, every drawn point of the side picture
judged. The grid is not widened: nothing is kept over its outermost 8 rows and columns at the back, the front and the
left (checks, part 6); at the right the plate fades out of the picture, as in every picture of these slides.
"""
import os, sys, math, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import more as M
import picks as P
import pairs as Q
import pickshape as PS

SS = B.SS
FW, FH = B.SIZE[0] * SS, B.SIZE[1] * SS
OUT = os.path.join(HERE, 'shapes8')
OPTIONS = ('circle',) + tuple(P.PICKS) + tuple(Q.PAIRS)
VIEWS = ('solid', 'side', 'above')
CUT = PS.CUT
VERSION = 'count 3'

# ---- the count
HEIGHTS = 161                        # the mesh: the plate and 160 heights above it, up to CUT[k], the same number for the three fractals
REFINE = 5                           # an upper end is found by this many halvings of one step of the mesh
ROWS = 8                             # the rows of the grid counted in one go by one process
CHUNK = 20000                        # the places judged in one go
LOOP = 12                            # every LOOP iterations a point's place is compared with its place LOOP iterations before
TINY = 1e-12                         # a height under this that does not grow while the spot walks an exact loop never comes back
BORDER = 8                           # the grid is wide enough when nothing is kept in its outermost BORDER spots (back, front, left)


def mesh(k):
    """the heights that are judged one by one: HEIGHTS heights from the plate (0) to CUT[k], evenly apart"""
    return np.linspace(0.0, CUT[k], HEIGHTS)


def _kept(pair, z0, h0, c):
    """pairs.kept for arrays of starting spots and heights (-> a flat array of True and False), worked in chunks.
    The numbers are those of pairs.step, got in the same order (so the verdicts are pairs.kept's to the last digit);
    only what does not change is not worked out again: the line of the pairs that keep it, and each spot's distance,
    which the step and the judging both need.
    One way out early: every LOOP iterations a point's spot and height are compared with those LOOP iterations
    before. If both are the same to the last digit, the point walks an exact loop and can never fly off; the same
    is taken when the spot is the same to the last digit and the height, already under TINY, has not grown."""
    z0 = np.asarray(z0, np.complex128).ravel(); h0 = np.asarray(h0, np.float64).ravel(); n = len(z0); out = np.zeros(n, bool)
    moving = pair in ('sides', 'ends'); across = pair == 'sides'
    with np.errstate(all='ignore'):
        for a in range(0, n, CHUNK):
            z = z0[a:a + CHUNK].copy(); h = h0[a:a + CHUNK].copy(); idx = np.arange(a, a + len(z)); snap = None
            r = np.abs(z)
            if not moving: d = Q.line(pair, z, c, z)
            for it in range(1, Q.NIT + 1):
                if moving:
                    d = z / r; still = r == 0
                    if still.any(): d[still] = 1.0
                    if across: d = 1j * d
                z = z * z + h * h * d * d + c; h = 2 * r * h
                r = np.abs(z); ok = (r < Q.FAR_OFF) & (h < Q.HIGH_OFF)
                loop = it % LOOP == 0
                if loop and snap is not None:
                    same = ok & (z == snap[0]) & ((h == snap[1]) | ((h <= snap[1]) & (snap[1] < TINY)))
                    if same.any(): out[idx[same]] = True; ok &= ~same
                if not ok.all():
                    z, h, idx, r = z[ok], h[ok], idx[ok], r[ok]
                    if not moving: d = d[ok]
                    if len(idx) == 0: break
                    if snap is not None and not loop: snap = (snap[0][ok], snap[1][ok])
                if loop: snap = (z.copy(), h.copy())
            out[idx] = True
    return out


def _band(job):
    """one process: the pair's shape over the rows ra..rb of the window of fractal k: every spot, every height of
    the mesh; then the upper ends, and what each spot's column comes to"""
    pair, k, ra, rb = job; t0 = time.time(); w = PS.win(k); c = B.F[k]['c']; hs = mesh(k); nh = len(hs); PW = w['PW']; dh = float(hs[1]); cut = CUT[k]
    iy, ix = np.mgrid[ra:rb, 0:PW]; z = PS.spots(k, iy.ravel(), ix.ravel()); ns = len(z)
    K = _kept(pair, np.repeat(z, nh), np.tile(hs, ns), c).reshape(ns, nh); t1 = time.time()
    si, ji = np.nonzero(K[:, :-1] & ~K[:, 1:]); lo = hs[ji].copy(); hi = hs[ji + 1].copy()
    for _ in range(REFINE):
        mid = (lo + hi) / 2.0; kp = _kept(pair, z[si], mid, c); lo = np.where(kp, mid, lo); hi = np.where(kp, hi, mid)
    part = ((lo - hs[ji]) / dh).astype(np.float32)                        # how far above its height of the mesh each upper end lies, in steps of the mesh
    F = np.full((ns, nh), 0.5, np.float32); F[si, ji] = part
    nk = K.sum(axis=1); whole = K.all(axis=1); first = np.where(whole, nh, np.argmin(K, axis=1)); on = K[:, -1].copy()
    last = nh - 1 - np.argmax(K[:, ::-1], axis=1); rows = np.arange(ns)
    topmost = np.where(on, cut, np.where(nk > 0, hs[last] + F[rows, last] * dh, 0.0))
    f1 = np.maximum(first - 1, 0); high = np.where(whole, cut, np.where(first > 0, hs[f1] + F[rows, f1] * dh, 0.0))
    add = np.zeros(ns); np.add.at(add, si, part - 0.5)
    vol = dh * (nk - 0.5 * K[:, 0] - 0.5 * on + add)
    shp = (rb - ra, PW)
    return {'pair': pair, 'k': k, 'ra': ra, 'rb': rb, 'K': np.packbits(K.reshape(rb - ra, PW, nh), axis=2),
            'top_row': (si // PW + ra).astype(np.int32), 'top_col': (si % PW).astype(np.int32), 'top_j': ji.astype(np.int16), 'top_part': np.clip(np.rint(part * 255.0), 0, 255).astype(np.uint8),
            'some': K[:, 1:].any(axis=1).reshape(shp), 'flat': K[:, 0].reshape(shp), 'whole': whole.reshape(shp), 'on': on.reshape(shp), 'broken': (nk != first).reshape(shp),
            'topmost': topmost.astype(np.float32).reshape(shp), 'high': high.astype(np.float32).reshape(shp), 'vol': vol.astype(np.float32).reshape(shp),
            'sec': time.time() - t0, 'sec_mesh': t1 - t0}


def _cutrow(job):
    """one process: the pair's shape on the cut through the middle of fractal k, every drawn point of the side
    picture judged (its heights: pickshape's cut_heights)"""
    pair, k = job; t0 = time.time(); w = PS.win(k); c = B.F[k]['c']; hc = PS.cut_heights(k); step = w['step']
    z = PS.spots(k, np.full(w['PW'], w['row_mid']), np.arange(w['PW']))
    K = _kept(pair, np.repeat(z, len(hc)), np.tile(hc, len(z)), c).reshape(len(z), len(hc))
    nk = K.sum(axis=1); last = len(hc) - 1 - np.argmax(K[:, ::-1], axis=1); on = K[:, -1].copy(); best = None
    if nk.max() > 0 and not on.any():
        j = np.flatnonzero((nk > 0) & (last >= last[nk > 0].max() - 2)); lo = hc[last[j]].copy(); hi = lo + step
        for _ in range(8):
            mid = (lo + hi) / 2.0; kp = _kept(pair, z[j], mid, c); lo = np.where(kp, mid, lo); hi = np.where(kp, hi, mid)
        a = int(np.argmax(lo)); best = (float(lo[a]), complex(z[j[a]]), int(j[a]))
    return {'pair': pair, 'k': k, 'K': np.packbits(K, axis=1), 'n': len(hc), 'best': best, 'sec': time.time() - t0}


def _sig(pair, k):
    hs = mesh(k)
    return '|'.join([VERSION, pair, B._sig(k), repr(CUT[k]), repr((Q.NIT, Q.FAR_OFF, Q.HIGH_OFF)), repr((REFINE, LOOP, TINY)), repr((len(hs), float(hs[1]))), repr(len(PS.cut_heights(k)))])


def count_path(pair, k): return os.path.join(B.CACHE, 'pair8_%s_%d.npz' % (pair, k))


def _read(pair, k, light=False):
    path = count_path(pair, k)
    if not os.path.isfile(path): return None
    try:
        with np.load(path, allow_pickle=False) as Z:
            if str(Z['sig']) != _sig(pair, k): return None
            return True if light else {key: Z[key] for key in Z.files}
    except Exception: return None


_counts = {}
ORDER = ('cross', 'sides', 'ends', 'sides0', 'ends0', 'along')      # the order in which a fractal's pairs are counted
TIME_FILE = os.path.join(B.CACHE, 'pair8_count_seconds.txt')


def count_all(todo=None, procs=5, fresh=False, say=print):
    """counts the pairs (pair, k) that are not kept yet (all 18 unless given; all anew with fresh) on `procs`
    processes and keeps each in cache\\pair8_<pair>_<k>.npz. -> seconds it took"""
    import multiprocessing as mp
    todo = list(todo) if todo is not None else [(p, k) for k in B.K_ALL for p in ORDER]
    todo = [pk for pk in todo if fresh or _read(pk[0], pk[1], light=True) is None]
    if not todo: return 0.0
    t0 = time.time(); jobs = []
    for pair, k in todo:
        PH = PS.win(k)['PH']; jobs += [(pair, k, a, min(PH, a + ROWS)) for a in range(0, PH, ROWS)]
    got = {pk: [] for pk in todo}; left = {pk: 0 for pk in todo}; cuts = {}
    for j in jobs: left[(j[0], j[1])] += 1
    say('the count: %d pairs of pair and fractal, %d bands of %d rows and %d cuts, on %d processes' % (len(todo), len(jobs), ROWS, len(todo), procs))
    if procs > 1 and not mp.current_process().daemon:
        pool = mp.Pool(procs); it_cut = pool.imap_unordered(_cutrow, todo, chunksize=1); it = pool.imap(_band, jobs, chunksize=1)
    else:
        pool = None; it_cut = map(_cutrow, todo); it = map(_band, jobs)
    try:
        for r in it_cut: cuts[(r['pair'], r['k'])] = r
        for r in it:
            pk = (r['pair'], r['k']); got[pk].append(r); left[pk] -= 1
            if left[pk] == 0:
                work = sum(x['sec'] for x in got[pk]) + cuts[pk]['sec']; _keep(pk[0], pk[1], got.pop(pk), cuts[pk])
                say('   %-6s %-8s counted and kept: %.0f s of work, %.0f s after the start' % (pk[0], B.F[pk[1]]['name'], work, time.time() - t0))
    finally:
        if pool is not None: pool.close(); pool.join()
    sec = time.time() - t0; say('the count: done in %.0f s' % sec); return sec


def _keep(pair, k, bands, cut):
    """puts the bands of one pair together and keeps them"""
    w = PS.win(k); PH, PW = w['PH'], w['PW']; hs = mesh(k); nh = len(hs); dh = float(hs[1]); c = B.F[k]['c']
    bands = sorted(bands, key=lambda r: r['ra']); d = {'kept': np.concatenate([r['K'] for r in bands], axis=0)}
    for key in ('some', 'flat', 'whole', 'on', 'broken', 'topmost', 'high', 'vol'): d[key] = np.concatenate([r[key] for r in bands], axis=0)
    for key in ('top_row', 'top_col', 'top_j', 'top_part'): d[key] = np.concatenate([r[key] for r in bands])
    d['top_ptr'] = np.searchsorted(d['top_row'], np.arange(PH + 1)).astype(np.int64)
    # the shape's highest kept point (None when it is kept at CUT somewhere)
    best = np.zeros(4)
    if d['some'].any() and not d['on'].any():
        th = hs[d['top_j']] + d['top_part'] / 255.0 * dh; j = np.flatnonzero(th >= th.max() - 1.5 * dh)
        z = PS.spots(k, d['top_row'][j], d['top_col'][j]); lo = hs[d['top_j'][j]].copy(); hi = lo + dh
        for _ in range(REFINE + 8):
            mid = (lo + hi) / 2.0; kp = _kept(pair, z, mid, c); lo = np.where(kp, mid, lo); hi = np.where(kp, hi, mid)
        a = int(np.argmax(lo)); best = np.array([1.0, float(lo[a]), z[a].real, z[a].imag])
    cb = np.zeros(4)
    if cut['best'] is not None: cb = np.array([1.0, cut['best'][0], cut['best'][1].real, cut['best'][1].imag])
    os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'pair8_%s_%d.%d.part.npz' % (pair, k, os.getpid()))
    np.savez_compressed(tmp, sig=_sig(pair, k), mesh=hs, best=best, cut=cut['K'], cut_n=cut['n'], cut_best=cb, cut_col=(cut['best'][2] if cut['best'] is not None else -1),
                        seconds=sum(r['sec'] for r in bands) + cut['sec'], seconds_ends=sum(r['sec'] - r['sec_mesh'] for r in bands), **d)
    os.replace(tmp, count_path(pair, k)); _counts.pop((pair, k), None)


def count(pair, k, procs=5):
    """the counted shape of the pair for fractal k on the grid of the solid ([down, across] = the window's 1128 x 1732
    spots, see pickshape.win; every spot, in the flat fractal or not), kept in cache\\pair8_<pair>_<k>.npz and counted
    when it is not there. A dict:
      'mesh'     the heights that were judged, from the plate (0) to CUT[k]
      'kept'     every place, kept or not: np.unpackbits(C['kept'][rows], axis=-1)[..., :len(mesh)] is [.., across, up]
      'some'     something is kept over the spot at a height of the mesh above the plate
      'flat'     the spot itself (height 0) is kept            'on'     kept at CUT[k]: the shape goes on there
      'whole'    kept at every counted height                  'broken' the kept heights are NOT one unbroken stretch
                                                                        from the plate
      'topmost'  the highest kept height over the spot (its upper end found by halving; CUT[k] where 'on')
      'high'     the upper end of the unbroken stretch of kept heights from the plate (0 where the spot is not kept)
      'vol'      how much height is kept over the spot in all
      'top_row', 'top_col', 'top_j', 'top_part'   every upper end: over the spot (row, col) the height mesh[top_j] is
                 kept and the next is not; the kept stretch ends top_part / 255 of a step above mesh[top_j].
                 Sorted by row: those of row r are top_ptr[r] .. top_ptr[r + 1]
      'cut', 'cut_n'   the cut through the middle: np.unpackbits(cut, axis=1)[:, :cut_n] is [across, up], True where
                 the drawn point of the side picture is kept (its heights: pickshape.cut_heights(k))
      'best', 'cut_best'   (there is one, height, place.real, place.imag) of the highest kept point of the shape / on the cut
      'seconds'  the work the count took"""
    if (pair, k) not in _counts:
        d = _read(pair, k)
        if d is None:
            count_all([(pair, k)], procs=procs); d = _read(pair, k)
        if len(_counts) > 3: _counts.pop(next(iter(_counts)))
        _counts[(pair, k)] = d
    return _counts[(pair, k)]


# ======================================================================================================= the drawing
DRAWN = 'drawn 2'
GREY_OUT = (128, 138, 152)           # what is kept over a spot outside the flat fractal: one grey, no bulb colour
LINK = 4.0                           # two neighbouring places of the picture show one face when what they show lies nearer together than this many grid steps
EVEN = 3                             # the shown places are evened out this many times with their neighbours on the same face before the facing is read
GAPR = 8.0                           # a nearer part stands in front of a farther one when what two neighbouring places show lies this many rows apart
ABOVE_PALE = 0.40                    # seen from above: at height 0 the colour at this strength on white ...
ABOVE_DARK = 0.38                    # ... at CUT the colour times this; half way the colour itself
KEY_WIDE, KEY_ROW, KEY_ROOM, KEY_EDGE = 120, 6, 10, 24      # the key of the picture from above: its strip, each colour's row, white round it, from the frame's edges
TEXT_CUT_OFF = PS.TEXT_CUT_OFF; TEXT_HIGH = PS.TEXT_HIGH; TEXT_PLANE = PS.TEXT_PLANE; TEXT_SIX = PS.TEXT_SIX
TEXT_LOW, TEXT_UP = 'low', 'high'


def _opt(option):
    """an option's key from its key or its number 0..11"""
    return OPTIONS[option] if isinstance(option, (int, np.integer)) else option


def _cast(k, C):
    """the counted shape C as PS.view(k) sees it: for every place of the frame (FH x the window's columns) the first
    kept place the line of sight meets, coming from the front. A kept stretch over a spot is a box as wide and deep as
    the spot, from its lower end (half a step under its lowest kept height of the mesh) to its upper end (found by
    halving). -> 'row' the grid row of what is seen (-1: nothing), 'depth' (rows, with parts) and 'high' (units) of the
    seen place, 'kind' (1 an upper side, 2 a front side, 3 the level side at CUT), 'goes' its stretch goes on above CUT"""
    w = PS.win(k); v = PS.view(k); PH, PW = w['PH'], w['PW']; hs = C['mesh']; nh = len(hs); dh = float(hs[1]); cut = CUT[k]
    TP = max(1, int(round(PH * v.sin))); yp = float(int(round(v.mid[1] * SS - TP / 2.0))); kk = TP / float(PH); ucos = v.u * v.cos; fall = kk / ucos
    row = np.full((FH, PW), -1, np.int32); depth = np.zeros((FH, PW), np.float32); high = np.zeros((FH, PW), np.float32)
    kind = np.zeros((FH, PW), np.uint8); goes = np.zeros((FH, PW), bool)
    ptr = C['top_ptr']; tc, tj = C['top_col'], C['top_j'].astype(np.int64); tv = (hs[tj] + C['top_part'] / 255.0 * dh).astype(np.float32); kept = C['kept']
    step = w['step']; cur = None
    for r in range(PH - 1, -1, -1):
        prev, cur = cur, None                                                   # prev: the row in front, for every height the highest upper end at or under it
        if not kept[r].any(): continue
        K = np.unpackbits(kept[r], axis=1)[:, :nh].astype(bool)
        topv = np.full((PW, nh), np.inf, np.float32); a, b = ptr[r], ptr[r + 1]; topv[tc[a:b], tj[a:b]] = tv[a:b]; topv[K[:, -1], nh - 1] = cut
        runtop = np.minimum.accumulate(topv[:, ::-1], axis=1)[:, ::-1]          # the upper end of the stretch each kept height belongs to
        cur = np.maximum.accumulate(np.where(np.isfinite(topv), topv, -np.inf).astype(np.float32), axis=1)
        yc = yp + (r + 0.5) * kk; y0 = max(0, int(math.ceil(yc - cut * ucos - 0.5))); y1 = min(FH - 1, int(math.floor(yc - 0.5)))
        if y1 < y0: continue
        free = row[y0:y1 + 1] < 0
        h = (yc - (np.arange(y0, y1 + 1) + 0.5)) / ucos                            # how high the line of sight passes over the row's middle
        g = h / dh; j0 = np.clip(np.floor(g).astype(np.int64), 0, nh - 1); j1 = np.minimum(j0 + 1, nh - 1); f = g - j0
        A = K[:, j0]; Bv = K[:, j1]
        hit_a = A & (h[None, :] <= runtop[:, j0]); hit_b = ~A & Bv & (f[None, :] >= 0.5)
        hit = (hit_a | hit_b).T & free
        if not hit.any(): continue
        yy, cc = np.nonzero(hit); t = np.where(hit_a[cc, yy], runtop[cc, j0[yy]], runtop[cc, j1[yy]]).astype(np.float64); hh = h[yy]; hp = hh + fall
        if prev is None: tp = np.full(len(yy), -np.inf)
        else: tp = np.minimum(prev[cc, np.clip(np.floor(hp / dh).astype(np.int64), 0, nh - 1)].astype(np.float64), hp)      # the upper end in the row in front, under the line of sight
        even = (t - tp) <= PS.WALL * step                                       # the two rows' upper ends are one face; else the stretch's front side is seen
        tq = np.where(even, tp, 0.0); s = np.clip((hp - tq) / (t - tq + fall), 0.0, 1.0); on = t >= cut - 1e-7; Y = yy + y0
        hv = np.where(even, tq + (t - tq) * s, np.minimum(hh + 0.5 * fall, t))
        row[Y, cc] = r; goes[Y, cc] = on; depth[Y, cc] = np.where(even, r + 1.5 - s, r + 1.0); high[Y, cc] = hv
        kind[Y, cc] = np.where(even, np.where(on & (hv >= cut - 0.25 * step), 3, 1), 2)
    return {'row': row, 'depth': depth, 'high': high, 'kind': kind, 'goes': goes, 'xp': int(round(v.mid[0] * SS - PW / 2.0))}


def _volume(k, C):
    """the counted shape C drawn as pickshape draws its solids (bulb colours, faces shaded by the way they face, a thin
    darker line round the outline and where a nearer part stands in front of a farther one, the soft upper edge where
    it goes on), but from every kept place, so that a part that hangs above a gap is seen hanging. What is kept over a
    spot outside the flat fractal is GREY_OUT. -> dict: 'rgb' [FH, PW, 3], 'seen', 'face' (the level side at CUT), 'xp'"""
    w = PS.win(k); v = PS.view(k); PW = w['PW']; step = w['step']; cut = CUT[k]; S = _cast(k, C)
    row, kind = S['row'], S['kind']; seen = row >= 0; cc = np.broadcast_to(np.arange(PW)[None, :], row.shape); rn = np.clip(row, 0, w['PH'] - 1)
    Y = -S['depth']; Z = S['high'] / np.float32(step)                         # in grid steps: to the back, up
    side = kind == 2
    def near(a, b): return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 <= LINK * LINK
    lr = seen[:, :-1] & seen[:, 1:] & (side[:, :-1] == side[:, 1:]) & near((Y[:, :-1], Z[:, :-1]), (Y[:, 1:], Z[:, 1:]))
    ld = seen[:-1] & seen[1:] & (side[:-1] == side[1:]) & near((Y[:-1], Z[:-1]), (Y[1:], Z[1:]))
    cnt = np.ones(row.shape, np.float32); cnt[:, :-1] += lr; cnt[:, 1:] += lr; cnt[:-1] += ld; cnt[1:] += ld
    for _ in range(EVEN):
        for A in (Y, Z):
            acc = A.copy(); acc[:, :-1] += np.where(lr, A[:, 1:], 0); acc[:, 1:] += np.where(lr, A[:, :-1], 0)
            acc[:-1] += np.where(ld, A[1:], 0); acc[1:] += np.where(ld, A[:-1], 0); A[...] = acc / cnt
    # the way each shown place faces: across the picture (tx) and down the picture (ty), then the two crossed
    def steps(A, link, axis, lone):
        d = np.zeros(A.shape, np.float32); n = np.zeros(A.shape, np.float32)
        if axis == 1:
            dd = (A[:, 1:] - A[:, :-1]) * link; d[:, :-1] += dd; n[:, :-1] += link; d[:, 1:] += dd; n[:, 1:] += link
        else:
            dd = (A[1:] - A[:-1]) * link; d[:-1] += dd; n[:-1] += link; d[1:] += dd; n[1:] += link
        return np.where(n > 0, d / np.maximum(n, 1), lone)
    ax, bx = steps(Y, lr, 1, 0.0), steps(Z, lr, 1, 0.0)                         # tx = (1, ax, bx)
    kk = max(1, int(round(w['PH'] * v.sin))) / float(w['PH'])
    py = steps(Y, ld, 0, np.where(side, 0.0, -1.0 / kk)); qy = steps(Z, ld, 0, np.where(side, -1.0 / v.cos, 0.0))      # ty = (0, py, qy)
    nx, ny, nz = ax * qy - bx * py, -qy, py
    flip = np.where(-ny * v.cos + nz * v.sin < 0, -1.0, 1.0); nn = np.sqrt(nx * nx + ny * ny + nz * nz) + 1e-9
    L = np.array(PS.LIGHT, float); L = L / np.linalg.norm(L)
    lam = np.clip(flip * (nx * L[0] + ny * L[1] + nz * L[2]) / nn, 0, 1)
    shade = (PS.SHADE[0] + PS.SHADE[1] * lam).astype(np.float32); face = seen & (kind == 3); shade[face] = 1.0
    base = np.where(w['ins'][rn, cc][..., None], np.array(B.COLOURS, np.float32)[w['num'][rn, cc]], np.array(GREY_OUT, np.float32))
    rgb = base * shade[..., None]
    # the thin darker line: round the outline, and on the nearer of two neighbouring places whose shown places lie far apart
    line = seen & ~ndi.binary_erosion(seen, iterations=SS); D = S['depth']
    jv = seen[:-1] & seen[1:] & (np.abs(D[1:] - D[:-1]) >= GAPR); low_near = jv & (D[1:] > D[:-1]); up_near = jv & ~low_near
    jh = seen[:, :-1] & seen[:, 1:] & (np.abs(D[:, 1:] - D[:, :-1]) >= GAPR); right_near = jh & (D[:, 1:] > D[:, :-1]); left_near = jh & ~right_near
    for s in range(SS):
        line[1 + s:] |= low_near[:low_near.shape[0] - s] & seen[1 + s:]
        line[:line.shape[0] - 1 - s] |= up_near[s:] & seen[:line.shape[0] - 1 - s]
        line[:, 1 + s:] |= right_near[:, :right_near.shape[1] - s] & seen[:, 1 + s:]
        line[:, :line.shape[1] - 1 - s] |= left_near[:, s:] & seen[:, :line.shape[1] - 1 - s]
    t = np.where(S['goes'] & seen, np.clip((cut - S['high']) / (PS.SOFT * cut), 0, 1), 1.0).astype(np.float32)
    rgb *= (1 - PS.LINE_DARK * line * t)[..., None]
    rgb = 255 - (255 - rgb) * ((PS.PALE + (1 - PS.PALE) * t) * w['ramp'][None, :])[..., None]
    return {'rgb': rgb, 'seen': seen, 'face': face, 'xp': S['xp']}


def _put_labels(labels):
    def put(img):
        for L in labels: PS._put_label(img, L)
    return put


def _draw_solid(k, option):
    """the solid of 'circle' or of a pair -> (the frame as it is drawn, without its labels; the labels; the texts that
    found no place; more to keep; what puts the labels on)"""
    w = PS.win(k); v = PS.view(k); img = B.frame(); B.plate(img, v); labels = []; missing = []; more = {}
    if option == 'circle':
        H = np.where(w['ins'], w['edge'], 0.0).astype(np.float32); S = PS._surface(k, H, np.zeros(H.shape, bool)); on = False
        best = (float(M.N[k]['peak']), complex(M.N[k]['peak_at']))
    else:
        C = count(option, k); S = _volume(k, C); on = bool(C['on'].any()); best = (float(C['best'][1]), complex(C['best'][2], C['best'][3])) if C['best'][0] else None
    tile = np.dstack([np.clip(S['rgb'], 0, 255), S['seen'] * 255.0]).astype(np.uint8); B._put_tile(img, Image.fromarray(tile, 'RGBA'), S['xp'], 0)
    if on:
        face = S['face']; above = np.zeros_like(face); above[SS + 1:] = S['seen'][:-(SS + 1)]; yy, xx = np.nonzero(face & ~above)
        if not len(yy): yy, xx = np.nonzero(S['seen'] & ~above & (np.cumsum(S['seen'].any(axis=1)) <= 6 * SS)[:, None])      # no level side is seen: from the highest seen places
        PS._place(img, labels, missing, np.stack([xx + S['xp'] + 0.5, yy + 0.5], axis=1), TEXT_CUT_OFF, 'from the upper outline, the shortest line')
    elif best is not None:
        PS._place(img, labels, missing, [v.at(best[1], best[0])], TEXT_HIGH % best[0], 'from the highest place')
    return img, labels, missing, more, _put_labels(labels)


def _cut_of(k, option):
    """the cut through the middle of an option: (K [across, up] True where kept at pickshape.cut_heights(k), the highest
    kept place on it as (height, column) or None when it goes on or nothing is kept)"""
    w = PS.win(k); hc = PS.cut_heights(k)
    if option == 'circle':
        E = np.where(w['ins'][w['row_mid']], w['edge'][w['row_mid']], -1.0); K = hc[None, :] <= E[:, None]; c = int(np.argmax(E)); return K, (float(E[c]), c)
    d = PS.count(option, k) if option in P.PICKS else count(option, k)
    K = np.unpackbits(d['cut'], axis=1)[:, :int(d['cut_n'])].astype(bool)
    return K, ((float(d['cut_best'][1]), int(d['cut_col'])) if d['cut_best'][0] else None)


def _draw_side(k, option):
    """the cut of 'circle' or of a pair, drawn as pickshape draws its cuts: filled where kept, place by place, the same
    under the flat plane as in a mirror; the flat plane a thin ink line; for a pair the shape of slide 6 as the blue line"""
    w = PS.win(k); PW = w['PW']; cut = CUT[k]; K, best = _cut_of(k, option); n = K.shape[1]; blue = option != 'circle'
    sc = PS.side_scale(k); f = sc / B.F[k]['pxu']; u = sc * SS
    up = np.ascontiguousarray(K.T[::-1]); mask = np.concatenate([up, up[::-1]], axis=0)
    hts = PS.cut_heights(k); hrow = np.concatenate([hts[::-1], hts]); goes_on = K[:, -1]
    soft = np.where(goes_on[None, :], np.clip((cut - hrow)[:, None] / (PS.SOFT * cut), 0, 1), 1.0).astype(np.float32)
    wide = max(1, int(PS.CUT_LINE * SS)); g = int(PS.CUT_SPECK * SS) + 1
    closed = ndi.binary_closing(np.pad(mask, g, mode='edge'), structure=np.ones((g, g), bool))[g:-g, g:-g] | mask
    line = mask & ~ndi.binary_erosion(closed, iterations=wide, border_value=1)
    parts, nl = ndi.label(up); keep = np.zeros(nl + 1, bool)
    for i, sl in enumerate(ndi.find_objects(parts)): keep[i + 1] = min(sl[0].stop - sl[0].start, sl[1].stop - sl[1].start) >= PS.CUT_SPECK * SS
    big = keep[parts]; line &= np.concatenate([big, big[::-1]], axis=0)
    inside = w['ins'][w['row_mid']]
    col = np.where(inside[:, None], np.array(B.COLOURS, np.float32)[w['num'][w['row_mid']]], np.array(GREY_OUT, np.float32))
    rgb = np.repeat(col[None, :, :], 2 * n, axis=0); rgb[line] = B.INK
    alpha = mask * soft * w['ramp'][None, :]
    tile = Image.fromarray(np.dstack([rgb, alpha * 255.0]).astype(np.uint8), 'RGBA')
    tw, th = int(round(PW * f)), int(round(2 * n * f))
    if (tw, th) != tile.size: tile = tile.resize((tw, th), Image.LANCZOS)
    x0 = int(round(B.SIZE[0] * SS / 2.0 - tw / 2.0)); yp = FH // 2; y0 = yp - th // 2
    img = B.frame(); B._put_tile(img, tile, x0, y0)
    filled = np.zeros((FH, FW), bool); a = np.asarray(tile.getchannel('A')) > 24
    ya, yb, xa, xb = max(0, y0), min(FH, y0 + th), max(0, x0), min(FW, x0 + tw); filled[ya:yb, xa:xb] = a[ya - y0:yb - y0, xa - x0:xb - x0]
    xs = x0 + (np.arange(PW) + 0.5) * f; e6 = w['edge'][w['row_mid']].astype(np.float64) * u
    if blue:
        ends = np.flatnonzero(np.diff(np.concatenate([[0], inside.astype(np.int8), [0]]))); lines = []
        for s, e in zip(ends[::2], ends[1::2]):
            if e - s < 2: continue
            for sign in (-1, 1):
                lines.append([(float(xs[max(s - 1, 0)]), float(yp))] + list(zip(xs[s:e].tolist(), (yp + sign * e6[s:e]).tolist())) + [(float(xs[min(e, PW - 1)]), float(yp))])
        rampx = np.interp(np.arange(FW) + 0.5, xs, w['ramp'], left=float(w['ramp'][0]), right=0.0).astype(np.float32)
        for colour, wd, only in ((B.WHITE, PS.LINE_SIX + 2 * PS.CASE_SIX, filled), (PS.SIX_COLOUR, PS.LINE_SIX, None)):
            big2 = Image.new('L', (FW * 2, FH * 2), 0); dr = ImageDraw.Draw(big2)
            for pts in lines: dr.line([(x * 2, y * 2) for x, y in pts], fill=255, width=int(round(wd * SS * 2)), joint='curve')
            al = np.asarray(big2.resize((FW, FH), Image.LANCZOS), np.float32) * rampx[None, :]
            if only is not None: al = al * only
            ov = Image.new('RGBA', (FW, FH), colour + (0,)); ov.putalpha(Image.fromarray(np.clip(al, 0, 255).astype(np.uint8))); img.alpha_composite(ov)
    ov = B._layer(img); ImageDraw.Draw(ov).line([(PS.PLANE_MARGIN * SS, yp), (FW - PS.PLANE_MARGIN * SS, yp)], fill=B.INK + (255,), width=int(PS.PLANE_LINE * SS)); img.alpha_composite(ov)
    labels = []; missing = []; cols = np.arange(PW)
    if goes_on.any():
        y_soft = yp - (cut - PS.SOFT * cut / 2.0) * u; sel = cols[goes_on & (w['ramp'] > 0.9)]
        if not len(sel): sel = cols[goes_on]
        PS._place(img, labels, missing, np.stack([xs[sel], np.full(len(sel), y_soft)], axis=1), TEXT_CUT_OFF, 'from the soft upper edge, the shortest line')
    elif best is not None:
        PS._place(img, labels, missing, [(xs[best[1]], yp - best[0] * u)], TEXT_HIGH % best[0], 'from the highest place on the cut')
    L = {'text': TEXT_PLANE, 'frm': (PS.PLANE_FROM * SS, yp + 2 * SS), 'to': ((PS.PLANE_FROM + PS.PLANE_TO[0]) * SS, yp + PS.PLANE_TO[1] * SS), 'side': 'l', 'how': "slide 6's place"}
    b = PS._box(L); r = M.LABEL_ROOM; fin = np.asarray(B.finish(img)); part = fin[int(b[1]) - r:int(b[3]) + r + 1, int(b[0]) - r:int(b[2]) + r + 1]
    clear = (part >= 250).all() and all(b[2] + r < o[0] or o[2] + r < b[0] or b[3] + r < o[1] or o[3] + r < b[1] for o in map(PS._box, labels))
    if clear: labels.append(L)
    else:
        white = (fin >= 250).all(axis=2); rw = white[yp // SS - 8] & white[yp // SS + 8]; xa = np.arange(PS.PLANE_MARGIN + 2, B.SIZE[0] - PS.PLANE_MARGIN - 2, 4)
        xa = xa[rw[xa]]; PS._place(img, labels, missing, np.stack([xa * SS, np.full(len(xa), yp)], axis=1), TEXT_PLANE, 'from a free stretch of its line, the shortest line')
    if blue:
        sel = cols[inside & (w['ramp'] > 0.9) & (e6 >= 8 * SS)]
        PS._place(img, labels, missing, np.stack([xs[sel], yp + e6[sel]], axis=1), TEXT_SIX, 'from the blue line under the plane, the shortest line')
    return img, labels, missing, {'scale': sc, 'plane': yp / SS}, _put_labels(labels)


_layer_kept = {}


def _layers(k, option):
    """what an option keeps over each spot of the window's grid ([down, across]): 'some' something is kept at a
    counted height above the plate, 'topmost' the highest kept height (CUT[k] where it goes on), 'broken' the kept
    heights are not one unbroken stretch from the plate, 'vol' how much height is kept in all, 'on' it is kept at
    CUT[k] somewhere, 'best' (height, flat place) of the highest kept point or None"""
    option = _opt(option); key = (k, option)
    if key in _layer_kept: return _layer_kept[key]
    w = PS.win(k); ins = w['ins']; cut = CUT[k]
    if option == 'circle':
        E = np.where(ins, w['edge'], 0.0).astype(np.float32)
        L = {'some': E > 0, 'topmost': E, 'broken': np.zeros(ins.shape, bool), 'vol': np.minimum(E, cut), 'on': bool((E >= cut).any()), 'at_cut': E >= cut,
             'best': (float(M.N[k]['peak']), complex(M.N[k]['peak_at']))}
    elif option in P.PICKS:
        d = PS.count(option, k); vol = np.where(ins & d['flat'], d['high'], 0.0).astype(np.float32)
        top = np.where(ins, np.maximum(d['topmost'], np.where(d['flat'], d['high'], 0.0)), 0.0).astype(np.float32)
        if len(d['broken_spots']):                                          # what is kept above a gap, over the broken spots
            hs = d['mesh']; bs = d['broken_spots']; Kb = np.unpackbits(d['broken_cols'], axis=1)[:, :len(hs)].astype(bool)
            Kb &= hs[None, :] > d['high'][bs[:, 0], bs[:, 1]][:, None] + float(hs[1]) / 2.0; vol[bs[:, 0], bs[:, 1]] += Kb.sum(axis=1) * float(hs[1])
        some = top > 0; broken = d['broken'] & ins
        for y, x in d['outside_spots'] if option == 'peak' else (): some[y, x] = True; broken[y, x] = True
        t = PS.top(option, k)
        L = {'some': some, 'topmost': top, 'broken': broken, 'vol': vol, 'on': t is None, 'best': t, 'at_cut': top >= cut * (1 - 1e-6)}
    else:
        C = count(option, k); some = C['topmost'] > 0                       # kept at a judged height above the plate (a height of the mesh or one tried while halving)
        L = {'some': some, 'topmost': C['topmost'], 'broken': C['broken'] & some, 'vol': C['vol'], 'on': bool(C['on'].any()), 'at_cut': C['on'],
             'best': (float(C['best'][1]), complex(C['best'][2], C['best'][3])) if C['best'][0] else None}
    if len(_layer_kept) > 14: _layer_kept.pop(next(iter(_layer_kept)))
    _layer_kept[key] = L; return L


def _tint(base, t):
    """seen from above: the colour `base` of a spot whose highest kept height is the share t of CUT: pale at 0, the
    colour itself half way, dark at 1 (one rule for every colour, fractal and option)"""
    t = np.asarray(t, np.float32)[..., None]
    pale = 255 - (255 - base) * (ABOVE_PALE + (1 - ABOVE_PALE) * np.clip(t * 2, 0, 1))
    return pale * (1 - (1 - ABOVE_DARK) * np.clip(t * 2 - 1, 0, 1))


_keys = {}


def key_place(k):
    """where the key of the picture from above stands for fractal k, the same for its twelve options: the first of the
    frame's corners (lower left, upper left, lower right, upper right) where it has white ground with KEY_ROOM points
    round it in all twelve pictures. -> (left, top, wide, high) in finished points"""
    if k in _keys: return _keys[k]
    path = os.path.join(B.CACHE, 'pair8_key_%d.json' % k)
    sig = '|'.join([DRAWN, TEXT_LOW, TEXT_UP, repr((KEY_WIDE, KEY_ROW, KEY_ROOM, KEY_EDGE))] + [_own_sig(o, k) for o in sorted(OPTIONS)])      # by key: the place does not depend on the options' order
    try:
        with open(path, 'r', encoding='utf-8') as fh: kept = json.load(fh)
        if kept.get('sig') == sig: _keys[k] = tuple(kept['place']); return _keys[k]
    except Exception: pass
    w = PS.win(k); v = B.view3(k, 90.0); PH, PW = w['PH'], w['PW']; busy = w['ins'].copy()
    for option in OPTIONS: busy |= _layers(k, option)['some']
    x = int(round(v.corner()[0])); y = int(round(v.mid[1] * SS - PH / 2.0)); full = np.zeros((FH, FW), bool)
    ya, yb, xa, xb = max(0, y), min(FH, y + PH), max(0, x), min(FW, x + PW); full[ya:yb, xa:xb] = busy[ya - y:yb - y, xa - x:xb - x]
    tw_low, tw_up = M._text_wide(TEXT_LOW), M._text_wide(TEXT_UP); rows = B.F[k]['colours'] + 1
    wide = int(math.ceil(tw_low + 8 + KEY_WIDE + 8 + tw_up)); high = max(30, rows * KEY_ROW + 2)
    places = [(KEY_EDGE, B.SIZE[1] - KEY_EDGE - high), (KEY_EDGE, KEY_EDGE), (B.SIZE[0] - KEY_EDGE - wide, B.SIZE[1] - KEY_EDGE - high), (B.SIZE[0] - KEY_EDGE - wide, KEY_EDGE)]
    best = None
    for px, py in places:
        part = full[(py - KEY_ROOM) * SS:(py + high + KEY_ROOM) * SS, (px - KEY_ROOM) * SS:(px + wide + KEY_ROOM) * SS]; n = int(part.sum())
        if best is None or n < best[0]: best = (n, (px, py, wide, high))
        if n == 0: break
    tmp = path + '.%d.part' % os.getpid()
    with open(tmp, 'w', encoding='utf-8') as fh: json.dump({'sig': sig, 'place': list(best[1]), 'covered': best[0]}, fh)
    os.replace(tmp, path); _keys[k] = best[1]; return best[1]


def _draw_above(k, option):
    """an option's shape seen from straight above (base's view from above, B.view3(k, 90)): every spot over which
    something is kept in its bulb's colour (GREY_OUT outside the flat fractal), the darker the higher its highest kept
    height; nothing kept: white; over it the flat fractal's edge as a thin ink line; the key"""
    w = PS.win(k); v = B.view3(k, 90.0); PH, PW = w['PH'], w['PW']; L = _layers(k, option)
    base = np.where(w['ins'][..., None], np.array(B.COLOURS, np.float32)[w['num']], np.array(GREY_OUT, np.float32))
    rgb = np.where(L['some'][..., None], _tint(base, np.clip(L['topmost'] / CUT[k], 0, 1)), 255.0)
    rgb = 255 - (255 - rgb) * w['ramp'][None, :, None]
    img = B.frame(); x = int(round(v.corner()[0])); y = int(round(v.mid[1] * SS - PH / 2.0))
    B._put_tile(img, Image.fromarray(np.dstack([rgb, np.full((PH, PW), 255.0)]).astype(np.uint8), 'RGBA'), x, y)
    M.outline(img, v, k)
    px, py, wide, high = key_place(k); tw_low = M._text_wide(TEXT_LOW); rows = B.F[k]['colours'] + 1

    def put(img):                                                          # the key: each colour's row from low to high, lettered
        fnt = B.font(24 * SS, False); ov = B._layer(img); dr = ImageDraw.Draw(ov); ym = (py + high / 2.0) * SS
        dr.text((px * SS, ym - fnt.size * 0.66), TEXT_LOW, fill=B.INK + (255,), font=fnt)
        sx = int(round((px + tw_low + 8) * SS)); sy = int(round(ym - rows * KEY_ROW * SS / 2.0)); tt = (np.arange(KEY_WIDE * SS) + 0.5) / (KEY_WIDE * SS)
        cols = [np.array(B.COLOURS[i], np.float32) for i in range(B.F[k]['colours'])] + [np.array(GREY_OUT, np.float32)]
        strip = np.concatenate([np.repeat(_tint(np.repeat(c[None, :], len(tt), axis=0), tt)[None, :, :], KEY_ROW * SS, axis=0) for c in cols], axis=0)
        ov.paste(Image.fromarray(strip.astype(np.uint8)), (sx, sy))
        dr.rectangle((sx - SS, sy - SS, sx + KEY_WIDE * SS + SS - 1, sy + rows * KEY_ROW * SS + SS - 1), outline=B.GREY + (255,), width=SS)
        dr.text((sx + (KEY_WIDE + 8) * SS, ym - fnt.size * 0.66), TEXT_UP, fill=B.INK + (255,), font=fnt)
        img.alpha_composite(ov)
    labels = [{'text': TEXT_LOW, 'box': [px, py, px + tw_low, py + high]}, {'text': TEXT_UP, 'box': [px + wide - M._text_wide(TEXT_UP), py, px + wide, py + high]}]
    return img, labels, [], {'key': [px, py, wide, high]}, put


# ------------------------------------------------------------------------------------------ the pictures, kept
def _own_sig(option, k):
    """what an option's counted shape depends on"""
    return _sig(option, k) if option in Q.PAIRS else (PS._sig(option, k) if option in P.PICKS else B._sig(k) + '|circle')


def _draw_sig(view, option, k):
    option = _opt(option)
    return '|'.join([DRAWN, view, option, _own_sig(option, k), repr(PS.view(k).mid), repr(PS.side_scale(k)), repr((LINK, EVEN, GAPR, GREY_OUT, ABOVE_PALE, ABOVE_DARK, KEY_WIDE, KEY_ROW)),
                     TEXT_CUT_OFF, TEXT_HIGH, TEXT_PLANE, TEXT_SIX, TEXT_LOW, TEXT_UP])


def picture_path(view, option, k, plain=False): return os.path.join(B.CACHE, 'pair8_%s_%s_%d%s.png' % (view, _opt(option), k, '_plain' if plain else ''))


def note_path(view, option, k): return os.path.join(B.CACHE, 'pair8_%s_%s_%d.json' % (view, _opt(option), k))


def _own(view, option): return option in P.PICKS and view in ('solid', 'side')      # a picture pickshape draws itself


def _mine(view, option, k):
    """what this file keeps beside a picture (None when the picture is not kept or not the one drawn now)"""
    try:
        with open(note_path(view, option, k), 'r', encoding='utf-8') as fh: nt = json.load(fh)
        ok = nt.get('sig') == _draw_sig(view, option, k) and os.path.isfile(picture_path(view, option, k, True)) and (_own(view, option) or os.path.isfile(picture_path(view, option, k)))
        return nt if ok else None
    except Exception: return None


def note(k, option, view):
    """what is kept beside a finished picture: its labels (text, line, words' box, in finished points), the texts that
    found no white ground; None when the picture is not kept. For the two pictures of a pick that pickshape draws
    (solid, side) it is pickshape's own note."""
    option = _opt(option)
    return PS.note(view, option, k) if _own(view, option) else _mine(view, option, k)


_pictures = {}


def _make(view, k, option):
    """draws one picture and keeps it twice: plain (no labels, no key: for the small pictures) and finished"""
    t0 = time.time()
    if _own(view, option):                                                 # pickshape's own picture; once more without its labels
        out = PS.solid(k, option) if view == 'solid' else PS.side(k, option)
        keep = PS._put_label; PS._put_label = lambda img, L: None
        try: img = (PS._draw_solid if view == 'solid' else PS._draw_side)(k, option)[0]
        finally: PS._put_label = keep
        plain = B.finish(img, picture_path(view, option, k, True)); nt = {'labels': 'see pickshape', 'missing': []}
    else:
        img, labels, missing, more, put = {'solid': _draw_solid, 'side': _draw_side, 'above': _draw_above}[view](k, option)
        plain = B.finish(img, picture_path(view, option, k, True)); put(img); out = B.finish(img, picture_path(view, option, k))
        nt = {'labels': [PS._note(L, L.get('how', '')) if 'frm' in L else L for L in labels], 'missing': missing}; nt.update(more)
    nt['sig'] = _draw_sig(view, option, k); nt['seconds'] = time.time() - t0
    tmp = note_path(view, option, k) + '.%d.part' % os.getpid()
    with open(tmp, 'w', encoding='utf-8') as fh: json.dump(nt, fh, indent=1)
    os.replace(tmp, note_path(view, option, k))
    return out, plain


def picture(k, option, view, plain=False, fresh=False):
    """the finished picture, 960 x 600, RGB, of an option (its key or its number 0..11) for fractal k:
      view 'solid'   the shape above the plate seen from 38 degrees, in pickshape's view; for a pick pickshape's own
      view 'side'    the cut through the fractal's middle seen from the side, at pickshape's scale; for a pick pickshape's own
      view 'above'   seen from straight above: the darker, the higher
    plain=True: the same picture without labels and key (what the small pictures of `twelve` are made of).
    Kept in cache\\pair8_<view>_<option>_<k>.png and ..._plain.png; drawn when it is not there."""
    option = _opt(option); key = (view, k, option, bool(plain))
    if key in _pictures and not fresh: return _pictures[key]
    if not fresh and _mine(view, option, k) is not None:
        if _own(view, option) and not plain: out = PS.solid(k, option) if view == 'solid' else PS.side(k, option)
        else:
            with Image.open(picture_path(view, option, k, plain)) as im: out = im.convert('RGB')
    else:
        both = _make(view, k, option); out = both[1 if plain else 0]
    if len(_pictures) > 60: _pictures.pop(next(iter(_pictures)))
    _pictures[key] = out; return out


def _picture_job(job):
    view, k, option = job; t0 = time.time(); _make(view, k, option); return view, k, option, time.time() - t0


def draw_all(procs=5, fresh=False, ks=None, say=print):
    """draws the pictures that are not kept yet (all anew with fresh) on `procs` processes: the three views of the twelve
    options for the fractals ks (all three unless given) -> seconds"""
    import multiprocessing as mp
    ks = list(ks or B.K_ALL)
    jobs = [(view, k, option) for view in VIEWS for k in ks for option in OPTIONS if fresh or _mine(view, option, k) is None]
    if not jobs: return 0.0
    jobs.sort(key=lambda j: 0 if j[0] == 'solid' and not _own(j[0], j[2]) else 1)      # the longest first
    t0 = time.time(); say('the pictures: %d to draw, on %d processes' % (len(jobs), procs))
    for k in ks: key_place(k)                                               # one place of the key for a fractal's twelve pictures from above, found before the processes start
    if procs > 1 and not mp.current_process().daemon:
        with mp.Pool(procs, maxtasksperchild=6) as pool:
            for view, k, option, sec in pool.imap_unordered(_picture_job, jobs, chunksize=1): say('   %-5s %-8s %-6s drawn in %.1f s' % (view, B.F[k]['name'], option, sec))
    else:
        for job in jobs: _picture_job(job)
    _pictures.clear(); sec = time.time() - t0; say('the pictures: done in %.0f s' % sec); return sec


# ========================================================================================================= the facts
BODY_WIDE = 0.1                      # a stretch of the flat cut is a body when it is wider than this
WAIST = 0.60                         # a waist: the kept width falls under this share of a later width
PINCH = 1.0                          # a spot of the flat cut nearer than this many grid steps to the flat fractal's edge ends a stretch: two bodies meet in a point there


def side_xy(k, col, high):
    """where the place `high` units over the column `col` of the cut stands in the picture from the side, finished points"""
    w = PS.win(k); sc = PS.side_scale(k); f = sc / B.F[k]['pxu']; x0 = int(round(B.SIZE[0] * SS / 2.0 - int(round(w['PW'] * f)) / 2.0))
    return [round((x0 + (col + 0.5) * f) / SS, 1), round(B.SIZE[1] / 2.0 - high * sc, 1)]


def stretches(k):
    """the bodies of the flat cut through the middle of fractal k: (list of (first column, one past the last), how
    many stretches wider than BODY_WIDE were left out because they run out of the picture's end). A stretch is an
    unbroken run of spots of the middle row that lie in the flat fractal, at least PINCH grid steps from its edge."""
    w = PS.win(k); r = w['row_mid']; on = w['ins'][r] & (w['edge'][r] >= PINCH * w['step'])
    d = np.diff(np.concatenate([[0], on.astype(np.int8), [0]])); out = []; left = 0
    for a, b in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)):
        if (b - a) * w['step'] <= BODY_WIDE: continue
        if a == 0 or b == w['PW']: left += 1
        else: out.append((int(a), int(b)))
    return out, left


def _narrows(W):
    """the rule of the waist on the kept widths W (from the plate up): the first height where the width is under WAIST
    of the greatest width above it -> (the narrowest place under that greatest width, the place of that greatest
    width), or None when the width never narrows and widens again so"""
    if not (W > 0).any(): return None
    later = np.concatenate([np.maximum.accumulate(W[::-1])[::-1][1:], [0.0]])
    first = np.flatnonzero(W < WAIST * later)
    if not len(first): return None
    j1 = int(first[0]); j2 = j1 + 1 + int(np.argmax(W[j1 + 1:])); return int(np.argmin(W[:j2])), j2


def _bodies(k, option):
    w = PS.win(k); step = w['step']; hc = PS.cut_heights(k); K, _ = _cut_of(k, option); runs, left = stretches(k); out = []; sc = PS.side_scale(k)
    z = PS.spots(k, np.full(w['PW'], w['row_mid']), np.arange(w['PW'])); mid = int(np.argmin(np.abs(z)))
    g = max(1, int(math.ceil(PS.CUT_SPECK / (sc * step))))                  # pickshape's speck (finished points of the cut's picture) in spots of the cut
    for a, b in runs:
        Kb = K[a:b]; W_all = Kb.sum(axis=0) * step; jj = np.flatnonzero(W_all > 0)
        body = {'ends': [round((a - mid) * step, 4), round((b - 1 - mid) * step, 4)], 'cols': [a, b], 'top': round(float(hc[jj[-1]]), 4) if len(jj) else 0.0,
                'goes_on': bool(W_all[-1] > 0), 'waist': None, 'bulb_top': None, 'as_written': None}
        # as written: everything kept over the body, whatever its size, joined to the body or not
        n = _narrows(W_all)
        if n: body['as_written'] = {'waist': round(float(hc[n[0]]), 4), 'waist_wide': round(float(W_all[n[0]]), 4), 'bulb_wide': round(float(W_all[n[1]]), 4),
                                    'bulb_widest_at': round(float(hc[n[1]]), 4), 'bulb_points': round(float(W_all[n[1]]) * sc, 1)}
        # what stands on the body: the kept places joined to the plate (a gap smaller than a speck does not part them)
        closed = ndi.binary_closing(np.pad(Kb, g, mode='constant'), structure=np.ones((g, g), bool))[g:-g, g:-g] | Kb
        lab, _ = ndi.label(closed, structure=np.ones((3, 3), bool)); low = np.unique(lab[:, 0]); joined = Kb & np.isin(lab, low[low > 0])
        W = joined.sum(axis=0) * step; n = _narrows(W[hc <= CUT[k] * (1 - PS.SOFT / 2.0)])      # followed up to the middle of the faded upper edge: above it the picture shows less than half
        if n and W[n[1]] * sc >= PS.CUT_SPECK:
            jw, j2 = n; cols = np.flatnonzero(joined[:, jw] if W[jw] > 0 else joined[:, j2]) + a; up = np.flatnonzero(W > 0)
            body.update({'waist': round(float(hc[jw]), 4), 'bulb_top': round(float(hc[up[-1]]), 4), 'waist_wide': round(float(W[jw]), 4), 'bulb_wide': round(float(W[j2]), 4),
                         'bulb_widest_at': round(float(hc[j2]), 4), 'bulb_points': round(float(W[j2]) * sc, 1),
                         'waist_at': side_xy(k, float(cols.mean()), float(hc[jw])), 'bulb_at': side_xy(k, float((np.flatnonzero(joined[:, j2]) + a).mean()), float(hc[j2]))})
        out.append(body)
    return out, left


_facts = {}


def facts(k, option):
    """what the slides' sentences are chosen by, for an option (its key or its number 0..11) and fractal k. Counted
    over the spots of the window's grid (pickshape.win: the part of the plate the pictures show). A dict:
      'top'       the highest kept height, or None when the shape is kept at CUT[k] somewhere (it goes on)
      'outside'   of the spots with something kept, the share that lies outside the flat fractal
      'gaps'      of the spots with something kept, the share whose kept heights are not one unbroken stretch from the plate
      'bare'      of the flat fractal's spots, the share with nothing kept above them at any judged height above the plate
      'volume'    the kept volume under CUT[k], as a multiple of the volume of 'circle'
      'at_cut'    (more than was asked) of the spots with something kept, the share kept at CUT[k]: how wide what goes on is
      'low'       (more than was asked) of the flat fractal's spots, the share whose highest kept height is under
                  CUT[k] / 160 (one step of the mesh): nothing, or next to nothing, stands there
      'bodies'    on the cut through the middle, for each body (see stretches) a dict: 'ends' (units along the cut from
                  the fractal's middle), 'cols' (the window's columns: first, one past the last), 'top' the highest kept
                  height over it, 'goes_on' kept at the cut's highest height, and 'waist': the kept width (at each
                  height of the cut, the kept length inside the body's ends) is followed up from the plate to the
                  first height where it is under WAIST of the greatest width above it; then 'waist' is the height of
                  the narrowest place under that greatest width, 'bulb_top' the highest kept height above it, and
                  'waist_wide', 'bulb_wide', 'bulb_widest_at' the two widths and the height of the second,
                  'waist_at', 'bulb_at' their places in the picture from the side (finished points). No such height:
                  'waist' and 'bulb_top' are None
      'bodies_left_out'   (more than was asked) how many bodies were left out because they run out of the picture's end"""
    option = _opt(option); key = (k, option)
    if key not in _facts:
        L = _layers(k, option); w = PS.win(k); ins = w['ins']; some = L['some']; n = max(1, int(some.sum())); circle = float(np.minimum(np.where(ins, w['edge'], 0.0), CUT[k]).sum())
        bodies, left = _bodies(k, option)
        _facts[key] = {'top': None if L['on'] else (round(float(L['best'][0]), 4) if L['best'] else 0.0),
                       'outside': round(float((some & ~ins).sum()) / n, 5), 'gaps': round(float((L['broken'] & some).sum()) / n, 5),
                       'bare': round(float((ins & ~some).sum()) / float(ins.sum()), 5), 'volume': round(float(L['vol'].sum(dtype=np.float64)) / circle, 4),
                       'at_cut': round(float((L['at_cut'] & some).sum()) / n, 6), 'low': round(float((ins & (L['topmost'] < CUT[k] / (HEIGHTS - 1.0))).sum()) / float(ins.sum()), 5),
                       'bodies': bodies, 'bodies_left_out': left}
    return _facts[key]


FACTS_FILE = os.path.join(OUT, 'facts8.json')


def write_facts():
    """the facts of the 36 pairs of option and fractal -> shapes8\\facts8.json: {'options': the twelve keys in the
    order of the lists, 'cut': {k: CUT[k]}, 'facts': {k: {the option's number 0..11: facts(k, option)}}} (k and the
    numbers as text, as a JSON file wants its keys). A number is the option's place in 'options': who reads the file
    finds an option's facts by its key as json['facts'][str(k)][str(json['options'].index(key))]."""
    d = {'options': list(OPTIONS), 'cut': {str(k): round(float(CUT[k]), 5) for k in B.K_ALL},
         'facts': {str(k): {str(OPTIONS.index(option)): facts(k, option) for option in OPTIONS} for k in B.K_ALL}}
    os.makedirs(OUT, exist_ok=True); tmp = FACTS_FILE + '.part'
    with open(tmp, 'w', encoding='utf-8') as fh: json.dump(d, fh, indent=1)
    os.replace(tmp, FACTS_FILE); return d


# ================================================================================================ the twelve, the sheets
CELL = (B.SIZE[0] // 4, B.SIZE[1] // 3)      # the twelve small pictures: four across, three down
SMALL_TOP = 34                       # a small picture (the frame at a quarter) begins this far under its cell's upper edge; the number stands above it
NUMBER_PX, NUMBER_AT = 22, (10, 5)   # the option's number in its cell's upper left corner
BOX_IN = 2                           # a cell's box lies this far inside the cell
_twelves = {}


def twelve(k, view, keep=False):
    """the twelve options of fractal k in one picture: (the finished picture 960 x 600, RGB; the twelve cells' boxes
    [left, top, right, bottom] in finished points, in OPTIONS' order). Four across, three down; each cell holds the
    option's picture without labels and key at a quarter of its size, and the option's number 1..12 in its upper left
    corner. keep=True also writes shapes8\\twelve-<view>-<k>.png."""
    key = (k, view)
    if key not in _twelves:
        img = Image.new('RGB', B.SIZE, B.WHITE); dr = ImageDraw.Draw(img); fnt = B.font(NUMBER_PX, True); boxes = []; sw = CELL[0]; sh = int(round(sw * B.SIZE[1] / float(B.SIZE[0])))
        for i, option in enumerate(OPTIONS):
            x, y = (i % 4) * CELL[0], (i // 4) * CELL[1]
            img.paste(picture(k, option, view, plain=True).resize((sw, sh), Image.LANCZOS), (x, y + SMALL_TOP))
            dr.text((x + NUMBER_AT[0], y + NUMBER_AT[1]), str(i + 1), fill=B.INK, font=fnt)
            boxes.append([x + BOX_IN, y + BOX_IN, x + CELL[0] - BOX_IN, y + CELL[1] - BOX_IN])
        _twelves[key] = (img, boxes)
    img, boxes = _twelves[key]
    if keep:
        os.makedirs(OUT, exist_ok=True); path = os.path.join(OUT, 'twelve-%s-%d.png' % (view, k)); tmp = path + '.part'; img.save(tmp, 'PNG', optimize=True); os.replace(tmp, path)
    return img.copy(), [list(b) for b in boxes]


SHEET_WIDE = PS.SHEET_WIDE
HEADINGS = {'solid': 'Two points and a reset: the 3D shape each choice gives',
            'side': 'Two points and a reset: each shape cut through the middle and seen from the side. Blue line: the shape of slide 6.',
            'above': 'Two points and a reset: each shape seen from above. The darker, the higher.'}
SHEET_NAMES = {'solid': 'pairs-solid-sheet.png', 'side': 'pairs-side-sheet.png', 'above': 'pairs-above-sheet.png'}


def sheet(view):
    """the sheet of one view: six rows (the pairs, each named by its number and pairs.WORD) by three columns (the
    fractals), each cell the finished picture; the heading on top, the fractals' names over the columns. Laid out and
    lettered as pickshape's sheets. -> (the sheet, its path in shapes8\\)"""
    import re
    m, gap = 40, 26; cw = (SHEET_WIDE - 2 * m - 2 * gap) // 3; u = cw / 480.0; ch = int(round(cw * B.SIZE[1] / float(B.SIZE[0])))
    Wt = 2 * m + 3 * cw + 2 * gap; wide = Wt - 2 * m; names = ['%d. %s' % (i + 1, Q.WORD[p]) for i, p in enumerate(Q.PAIRS)]

    def fit(texts, top):
        px = int(round(top))
        while px > 8 and max(B.font(px, True).getlength(t) for t in texts) > wide: px -= 1
        return px
    name_px = fit(names, 36 * u); f_name = B.font(name_px, True)
    heads = [HEADINGS[view]]; head_px = fit(heads, 72 * u)
    if head_px < name_px * 1.15:                                           # too long for one row: each sentence begins a row of its own
        heads = re.split(r'(?<=[.!?]) +', HEADINGS[view]); head_px = fit(heads, 72 * u)
    f_head = B.font(head_px, True); lh_head = int(round(head_px * 1.27)); lh_name = int(round(name_px * 1.36)); row_gap = int(round(30 * u))
    y_head = m - int(round(head_px * 0.18)); y_cols = y_head + len(heads) * lh_head + int(round(34 * u)); y = y_cols + lh_name + int(round(10 * u))
    Ht = y + len(names) * (lh_name + int(round(8 * u)) + ch) + (len(names) - 1) * row_gap + m
    sh = Image.new('RGB', (Wt, Ht), B.WHITE); dr = ImageDraw.Draw(sh); xs = [m + j * (cw + gap) for j in range(3)]
    for i, t in enumerate(heads): dr.text((m, y_head + i * lh_head), t, fill=B.INK, font=f_head)
    for x, k in zip(xs, B.K_ALL): dr.text((x, y_cols), B.F[k]['name'], fill=B.INK, font=f_name)
    for i, pair in enumerate(Q.PAIRS):
        dr.line([(m, y - int(round(4 * u))), (Wt - m, y - int(round(4 * u)))], fill=PS.RULE, width=max(1, int(round(1.5 * u))))
        dr.text((m, y + int(round(4 * u))), names[i], fill=B.INK, font=f_name); y += lh_name + int(round(8 * u))
        for x, k in zip(xs, B.K_ALL): sh.paste(picture(k, pair, view).resize((cw, ch), Image.LANCZOS), (x, y))
        y += ch + row_gap
    os.makedirs(OUT, exist_ok=True); path = os.path.join(OUT, SHEET_NAMES[view]); tmp = path + '.part'; sh.save(tmp, 'PNG', optimize=True); os.replace(tmp, path)
    return sh, path


# ======================================================================================================== the checks
CASE = (complex(0.24, 0.08), 0.20)   # the worked case: a point over this spot of the Basilica, this high
CASE_KNOWN = {'sides': (-0.9808, 0.0144), 'sides0': (-0.9808, 0.0144), 'ends': (-0.9168, 0.0624), 'ends0': (-0.9168, 0.0624), 'cross': (-0.9888, 0.0384), 'along': (-0.9088, 0.0384)}
CASE_HIGH = 0.10119
ROUGH_TOP = {0: 0.9, 1: 0.7, 3: 0.5}                                      # the rough count before this one judged heights up to these
ROUGH = {(0, 'sides'): (0.900, 11686, 4804, 1580, 198, 10304), (0, 'ends'): (0.900, 9432, 92, 0, 872, 10304), (0, 'sides0'): (0.900, 10098, 1100, 360, 566, 10304),
         (0, 'ends0'): (0.900, 11580, 2808, 1576, 300, 10304), (0, 'cross'): (0.758, 9614, 880, 0, 690, 10304), (0, 'along'): (0.900, 17316, 7120, 7020, 8, 10304),
         (1, 'sides'): (0.700, 15192, 6436, 1812, 564, 13944), (1, 'ends'): (0.700, 12474, 1762, 322, 1792, 13944), (1, 'sides0'): (0.700, 13891, 2289, 1303, 1356, 13944),
         (1, 'ends0'): (0.700, 16704, 6820, 3438, 678, 13944), (1, 'cross'): (0.356, 12400, 0, 0, 1544, 13944), (1, 'along'): (0.700, 17288, 15214, 3766, 422, 13944),
         (3, 'sides'): (0.500, 22482, 16826, 8184, 562, 14860), (3, 'ends'): (0.500, 13052, 4970, 1076, 2884, 14860), (3, 'sides0'): (0.500, 14924, 3584, 2704, 2640, 14860),
         (3, 'ends0'): (0.500, 20862, 11972, 7218, 1216, 14860), (3, 'cross'): (0.321, 15774, 2912, 2416, 1502, 14860), (3, 'along'): (0.500, 11926, 2358, 454, 3388, 14860)}
# the rough count: (highest kept height, spots with something kept, of them with a gap, of them outside the flat fractal, spots of the flat fractal with nothing above, of so many)
SIX_FOLDER = os.path.join(HERE, 's6')                                     # slide 6: its frames and its timeline (read only)
SIX_MID = (480, 345)                                                      # where the window's middle stands in slide 6's frames


def _column(pair, z, c, lo, hi, n=401):
    """the kept stretches of heights lo..hi over the spot z, as text, by pairs.kept itself"""
    hs = np.linspace(lo, hi, n)
    with np.errstate(all='ignore'): kp = np.array([bool(Q.kept(pair, complex(z), float(h), c)) for h in hs])
    d = np.diff(np.concatenate([[0], kp.astype(np.int8), [0]])); return ', '.join('%.4f to %.4f' % (hs[a], hs[b - 1]) for a, b in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1))) or 'none'


def facts_table():
    """the facts of the 36 pairs of option and fractal as lines of text; each line names its option by its number
    (its place in the lists' order) and by its key"""
    lines = ['%-9s %2s %-7s %-5s %8s %7s %7s %7s %7s %7s  %s' % ('fractal', 'no', 'key', 'top', 'outside', 'gaps', 'bare', 'volume', 'at cut', 'low', 'bodies of the cut: highest kept height, and where a bulb stands on it: waist > the bulb\'s top (its width in the picture)')]
    for k in B.K_ALL:
        for option in OPTIONS:
            f = facts(k, option); bs = []
            for b in f['bodies']: bs.append(('%.2f' % b['top']) + ('+' if b['goes_on'] else '') + ('' if b['waist'] is None else ' waist %.2f > %.2f (%.0f points)' % (b['waist'], b['bulb_top'], b['bulb_points'])))
            lines.append('%-9s %2d %-7s %-5s %8.4f %7.4f %7.4f %7.3f %7.4f %7.4f  %s' % (B.F[k]['name'], OPTIONS.index(option), option, 'None' if f['top'] is None else '%.3f' % f['top'], f['outside'], f['gaps'], f['bare'], f['volume'], f['at_cut'], f['low'], ' | '.join(bs)))
    return lines


def checks(say=print):
    """makes the checks, prints them and writes them to shapes8\\check.txt (and the pictures check-circle.png and
    check-picks-above.png to look at) -> True when nothing is marked NOT AS EXPECTED"""
    lines = []; bad = []

    def out(t=''): lines.append(t); say(t)

    def mark(ok, t):
        out(('   ok    ' if ok else '   NOT AS EXPECTED    ') + t)
        if not ok: bad.append(t)
    name = lambda k: B.F[k]['name']
    out('The checks of pairshape.py'); out()
    out('1. The worked case: the Basilica, a point over the spot (%.2f, %.2f), %.2f high' % (CASE[0].real, CASE[0].imag, CASE[1]))
    c = B.F[0]['c']; w = PS.win(0); iy, ix = np.mgrid[0:w['PH'], 0:w['PW']]; zz = PS.spots(0, iy.ravel(), ix.ravel()); near = int(np.argmin(np.abs(zz - CASE[0]))); ny, nx = divmod(near, w['PW'])
    for pair in Q.PAIRS:
        z1, h1 = Q.step(pair, np.array([CASE[0]]), np.array([CASE[1]]), c, np.array([CASE[0]])); z1 = complex(np.ravel(z1)[0]); h1 = float(np.ravel(h1)[0]); kn = CASE_KNOWN[pair]
        with np.errstate(all='ignore'): k1 = bool(np.ravel(Q.kept(pair, np.array([CASE[0]]), np.array([CASE[1]]), c))[0])
        k2 = bool(_kept(pair, [CASE[0]], [CASE[1]], c)[0]); C = count(pair, 0); hs = C['mesh']; j = int(np.argmin(np.abs(hs - CASE[1]))); k3 = bool(np.unpackbits(C['kept'][ny, nx])[j])
        mark(abs(z1.real - kn[0]) < 5e-5 and abs(z1.imag - kn[1]) < 5e-5 and abs(h1 - CASE_HIGH) < 5e-6 and k1 and k2 and k3,
             'option %d: after one iteration the spot (%.4f, %.4f), known (%.4f, %.4f); the height %.5f, known %.5f; kept by pairs.kept: %s, by this file: %s, in the count at the '
             'nearest spot and height (%.4f, %.4f), %.4f: %s' % (OPTIONS.index(pair), z1.real, z1.imag, kn[0], kn[1], h1, CASE_HIGH, k1, k2, zz[near].real, zz[near].imag, hs[j], k3))
    out(); out('2. The highest kept heights against the rough count before (300 spots across, 120 heights, 200 iterations; heights up to 0.9, 0.7, 0.5)')
    for k in B.K_ALL:
        for pair in Q.PAIRS:
            C = count(pair, k); f = facts(k, pair); r = ROUGH[(k, pair)]; mine = 'kept at the cut-off %.4f over %d spots' % (CUT[k], int(C['on'].sum())) if f['top'] is None else 'highest %.4f over (%.4f, %.4f)' % (f['top'], C['best'][2], C['best'][3])
            rough_on = r[0] >= ROUGH_TOP[k] - 1e-9; rough = 'kept up to its last height %.1f' % r[0] if rough_on else 'highest %.3f' % r[0]
            same = (f['top'] is None) if (rough_on or r[0] >= CUT[k]) else (f['top'] is not None and abs(f['top'] - r[0]) <= 0.01)
            mark(same, '%-8s option %2d: %s; the rough count: %s' % (name(k), OPTIONS.index(pair), mine, rough))
            if not same and f['top'] is None:
                yy, xx = np.nonzero(C['on']); a = int(np.argmin(np.abs(yy - PS.win(k)['row_mid']) + np.abs(xx - xx.mean()))); z = complex(PS.spots(k, yy[a:a + 1], xx[a:a + 1])[0])
                out('            the spots kept at the cut-off lie in rows %d to %d and columns %d to %d; over the spot (%.5f, %.5f) pairs.kept keeps the heights %s (judged from %.3f to %.3f)'
                    % (yy.min(), yy.max(), xx.min(), xx.max(), z.real, z.imag, _column(pair, z, B.F[k]['c'], 0.9 * CUT[k], 1.1 * CUT[k]), 0.9 * CUT[k], 1.1 * CUT[k]))
    out('   the shares, this count against the rough one (the rough one: heights up to its own last height, a coarser grid)')
    for k in B.K_ALL:
        for pair in Q.PAIRS:
            f = facts(k, pair); r = ROUGH[(k, pair)]
            out('   %-8s option %2d: outside %.3f (rough %.3f) | gaps %.3f (rough %.3f) | bare %.3f (rough %.3f)' % (name(k), OPTIONS.index(pair), f['outside'], r[3] / float(r[1]), f['gaps'], r[2] / float(r[1]), f['bare'], r[4] / float(r[5])))
    out(); out('3. The whole circle (option 0): its solid against the solid of slide 6 (the same shape, slide 6\'s window stands lower or higher in the frame)')
    tiles = []
    for k in B.K_ALL:
        try:
            with open(os.path.join(SIX_FOLDER, 'timeline_%d.json' % k), 'r', encoding='utf-8') as fh: tl = json.load(fh)
            with Image.open(os.path.join(SIX_FOLDER, 'frames', str(k), tl['frames'][int(tl['switch']['off'])])) as im: six = np.asarray(im.convert('RGB'), np.int16)
            mine = np.asarray(picture(k, 'circle', 'solid', plain=True), np.int16); dy = SIX_MID[1] - PS.view(k).mid[1]; dx = SIX_MID[0] - PS.view(k).mid[0]
            moved = np.full_like(mine, 255); H, W = mine.shape[:2]
            moved[max(0, dy):min(H, H + dy), max(0, dx):min(W, W + dx)] = mine[max(0, -dy):min(H, H - dy), max(0, -dx):min(W, W - dx)]
            diff = np.abs(moved - six).max(axis=2); a = (moved < 250).any(axis=2); b = (six < 250).any(axis=2); both = a & b
            mark(float((diff > 24).mean()) < 0.02, '%s: moved by (%d, %d) points, %.2f %% of the frame differs by more than 24 of 255 (slide 6\'s frame has its label); of the drawn points %.2f %% are '
                 'drawn in only one of the two; where both are drawn the colours differ by %.1f of 255 on average' % (name(k), dx, dy, 100.0 * (diff > 24).mean(), 100.0 * (a ^ b).sum() / max(1, (a | b).sum()), float(diff[both].mean())))
            tiles.append((np.clip(moved, 0, 255).astype(np.uint8), six.astype(np.uint8)))
        except Exception as e: mark(False, '%s: slide 6\'s frame could not be read (%s)' % (name(k), e))
    if tiles:
        sh = Image.new('RGB', (2 * 960 + 10, len(tiles) * 610 - 10), B.WHITE)
        for i, (a, b) in enumerate(tiles): sh.paste(Image.fromarray(a), (0, i * 610)); sh.paste(Image.fromarray(b), (970, i * 610))
        sh.save(os.path.join(OUT, 'check-circle.png')); out('   to look at: check-circle.png (left: option 0 here, moved; right: slide 6\'s frame)')
    out(); out('4. The five shapes of slide 7 seen from above against their solids: to look at, check-picks-above.png (each row a shape, each fractal its solid and its picture from above)')
    sh = Image.new('RGB', (6 * 480 + 50, 5 * 310 - 10), B.WHITE)
    for i, pick in enumerate(P.PICKS):
        for j, k in enumerate(B.K_ALL):
            sh.paste(picture(k, pick, 'solid').resize((480, 300), Image.LANCZOS), (j * 970, i * 310)); sh.paste(picture(k, pick, 'above').resize((480, 300), Image.LANCZOS), (j * 970 + 480, i * 310))
    sh.save(os.path.join(OUT, 'check-picks-above.png'))
    for k in B.K_ALL:
        for pick in P.PICKS:
            L = _layers(k, pick); t = PS.top(pick, k); y, x = np.unravel_index(int(np.argmax(L['topmost'])), L['topmost'].shape); z = complex(PS.spots(k, np.array([y]), np.array([x]))[0])
            if t is None: mark(bool(L['on']) and float(L['topmost'].max()) >= CUT[k] * (1 - 1e-6), '%-8s option %d: cut off in the solid; from above its darkest spots stand at the cut-off (%d spots)' % (name(k), OPTIONS.index(pick), int(L['at_cut'].sum())))
            else: mark(abs(z - t[1]) <= 3 * PS.win(k)['step'] or abs(float(L['topmost'].max()) - t[0]) < 0.005, '%-8s option %d: the solid\'s highest place %.4f over (%.4f, %.4f); from above the darkest spot %.4f over (%.4f, %.4f)'
                       % (name(k), OPTIONS.index(pick), t[0], t[1].real, t[1].imag, float(L['topmost'].max()), z.real, z.imag))
    out(); out('5. A sample judged once more: 600 places per pair and fractal (any spot of the grid, any height of the mesh), by pairs.kept against the count')
    rng = np.random.default_rng(8)
    for k in B.K_ALL:
        w = PS.win(k); c = B.F[k]['c']
        for pair in Q.PAIRS:
            C = count(pair, k); hs = C['mesh']; some = np.flatnonzero((C['some'] | w['ins']).ravel()); sel = rng.choice(some, 600, replace=False); y, x = np.divmod(sel, w['PW']); j = rng.integers(0, len(hs), 600)
            got = np.unpackbits(C['kept'][y, x], axis=1)[np.arange(600), j].astype(bool)
            with np.errstate(all='ignore'): want = np.asarray(Q.kept(pair, PS.spots(k, y, x), hs[j], c), bool)
            mark(int((got != want).sum()) == 0, '%-8s option %2d: %d of 600 differ (%d of them kept)' % (name(k), OPTIONS.index(pair), int((got != want).sum()), int(want.sum())))
    out(); out('6. The grid is wide enough: nothing is kept over its outermost %d rows at the back and the front and its outermost %d columns at the left (the right end fades out of the picture)' % (BORDER, BORDER))
    for k in B.K_ALL:
        w = PS.win(k)
        for pair in Q.PAIRS:
            s = count(pair, k)['some']; n = int(s[:BORDER].sum() + s[-BORDER:].sum() + s[:, :BORDER].sum()); rows = np.flatnonzero(s.any(axis=1)); cols = np.flatnonzero(s.any(axis=0))
            mark(n == 0, '%-8s option %2d: %d spots there with something kept; kept rows %d to %d of 0 to %d, the leftmost kept column %d' % (name(k), OPTIONS.index(pair), n, rows[0], rows[-1], w['PH'] - 1, cols[0]))
    out(); out('7. The labels of the %d pictures: every one there, inside the frame, none on another' % (len(VIEWS) * len(OPTIONS) * len(B.K_ALL)))
    for view in VIEWS:
        for k in B.K_ALL:
            for i, option in enumerate(OPTIONS):
                nt = note(k, option, view)
                if nt is None: mark(False, '%-5s %-8s option %2d: the picture is not kept' % (view, name(k), i)); continue
                L = _layers(k, option)
                if view == 'above': want = [TEXT_LOW, TEXT_UP]
                elif _own(view, option):
                    t = PS.top(option, k) if view == 'solid' else PS.top_on_cut(option, k); cut_off = PS.top(option, k) is None
                    want = ([PS.TEXT_NO_TOP] if cut_off and option == 'top' else []) + ([TEXT_CUT_OFF] if cut_off else []) + ([TEXT_HIGH % t[0]] if t is not None else []) + ([TEXT_PLANE, TEXT_SIX] if view == 'side' else [])
                elif view == 'solid': want = [TEXT_CUT_OFF] if L['on'] else [TEXT_HIGH % L['best'][0]]
                else:
                    K, best = _cut_of(k, option); want = ([TEXT_CUT_OFF] if K[:, -1].any() else ([TEXT_HIGH % best[0]] if best else [])) + [TEXT_PLANE] + ([TEXT_SIX] if option != 'circle' else [])
                got = [l['text'] for l in nt['labels']]; bx = [l['box'] for l in nt['labels']]
                inside = all(b[0] >= 0 and b[1] >= 0 and b[2] <= B.SIZE[0] and b[3] <= B.SIZE[1] and ('frm' not in l or (0 <= l['frm'][0] <= B.SIZE[0] and 0 <= l['frm'][1] <= B.SIZE[1])) for l, b in zip(nt['labels'], bx))
                apart = all(a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1] for n, a in enumerate(bx) for b in bx[n + 1:])
                mark(sorted(got) == sorted(want) and inside and apart and not nt['missing'], '%-5s %-8s option %2d: %s%s%s%s' % (view, name(k), i, ', '.join('"%s"' % g for g in got),
                     '' if sorted(got) == sorted(want) else '   WANTED: ' + ', '.join(want), '' if inside else '   OUTSIDE THE FRAME', '' if apart else '   ONE ON ANOTHER'))
    out(); out('8. The key of the pictures from above: its place for each fractal (left, top, wide, high; finished points), and how many drawn points of the twelve shapes lie under it')
    for k in B.K_ALL:
        place = key_place(k)
        with open(os.path.join(B.CACHE, 'pair8_key_%d.json' % k), 'r', encoding='utf-8') as fh: cov = json.load(fh).get('covered', -1)
        mark(cov == 0, '%-8s %s, %d drawn points under it' % (name(k), list(place), cov))
    out(); out('9. The facts (shapes8\\facts8.json), option by its number 0 to 11 (its place in the lists\' order: %s) and by its key. top: None where the shape is kept at the cut-off; a + after a body\'s height: it goes on' % ', '.join(OPTIONS))
    for t in facts_table(): out('   ' + t)
    out(); out('10. The times')
    work = sum(float(count(p, k)['seconds']) for k in B.K_ALL for p in Q.PAIRS)
    out('   the count of the 18 pairs of pair and fractal: %.0f s of work in all (%.0f s of it for the upper ends)' % (work, sum(float(count(p, k)['seconds_ends']) for k in B.K_ALL for p in Q.PAIRS)))
    if os.path.isfile(TIME_FILE):
        with open(TIME_FILE, 'r', encoding='utf-8') as fh: out('   ' + fh.read().strip())
    secs = [nt['seconds'] for nt in (_mine(v, o, k) for v in VIEWS for k in B.K_ALL for o in OPTIONS) if nt]
    out('   the %d pictures: %.0f s of work in all (%.1f s the longest)' % (len(secs), sum(secs), max(secs) if secs else 0))
    out(); out('NOT AS EXPECTED: %d' % len(bad))
    for t in bad: out('   ' + t[:220])
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'check.txt'), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
    return not bad


def main(argv):
    procs = int(argv[argv.index('--procs') + 1]) if '--procs' in argv else 5
    fresh = '--fresh' in argv; t0 = time.time()
    todo = None
    if '--pairs' in argv:                                                  # for trials: --pairs cross:0,sides:0
        todo = [(a.split(':')[0], int(a.split(':')[1])) for a in argv[argv.index('--pairs') + 1].split(',')]
    n_all = sum(1 for k in B.K_ALL for p in Q.PAIRS if fresh or _read(p, k, light=True) is None)
    sec = count_all(todo, procs=procs, fresh=fresh)
    if todo is None and n_all == len(B.K_ALL) * len(Q.PAIRS):
        with open(TIME_FILE, 'w', encoding='utf-8') as fh: fh.write('the last count of all 18 pairs of pair and fractal took %.0f s on %d processes' % (sec, procs))
    if '--count' in argv or todo is not None:
        print('all of it: %.0f s (the count %.0f s)' % (time.time() - t0, sec), flush=True); return 0
    ks = [int(a) for a in argv[argv.index('--only') + 1].split(',')] if '--only' in argv else None
    sec_draw = draw_all(procs=procs, fresh=fresh or '--redraw' in argv, ks=ks)
    if ks is None:
        write_facts(); print('facts8.json  %.0f kB' % (os.path.getsize(FACTS_FILE) / 1e3), flush=True)
        for view in VIEWS:
            sh, path = sheet(view); print('%s  %d x %d  %.2f MB' % (os.path.basename(path), sh.size[0], sh.size[1], os.path.getsize(path) / 1e6), flush=True)
        for k in B.K_ALL:
            for view in VIEWS: twelve(k, view, keep=True)
        print('twelve-<view>-<k>.png  9 pictures', flush=True)
        checks()
    print('all of it: %.0f s (the count %.0f s, the pictures %.0f s)' % (time.time() - t0, sec, sec_draw), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
