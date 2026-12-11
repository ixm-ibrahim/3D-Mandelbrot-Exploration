# -*- coding: utf-8 -*-
"""bspace.py : part B's pictures as shapes of space, so that a part B slide can have the 3D view of cslide.py.

Part B's frames are drawn from the pieces of base.py, more.py and warp.py (the plate, the pushed-up solid, a point,
a spot, a dashed line, a circle, a sphere, an arrow, a rim, a lifted sheet, a label ...). cslide.py makes a slide's
3D view from the shapes of space its frames are made of: while wish.REC is a list, what is drawn is put on that
list (see wish.rec and cslide.shapes). This file makes the pieces of part B do the same:

    import bspace as BS
    BS.install()                 once: every piece of base.py, more.py and warp.py listed in PIECES is replaced by
                                 one that, inside `with BS.live():` and while wish.REC is a list, puts its shape of
                                 space on the list (and draws as before if BS.DRAW is True); else it only draws, as before
    with BS.live(): ...          a slide's picture() draws inside this
    F = BS.load('s2')            the slide's own frames.py (its folder is put on sys.path for what stands beside it)
    with BS.fade(0.4): ...       everything recorded inside is that much fainter (for a picture that is the blend
                                 of two pictures)

A slide in cslide's form then needs only a small frames.py (see b2\\frames.py): its picture() calls the old slide's
own drawing code, and cslide.shapes() gets the shapes. Nothing in base.py, more.py or warp.py is changed on disk.

Places. base.View and wish.View put a place of space into the picture in the same way, so a view of base is
recorded as it is (wish.rec_view), and a place `up` units above the flat place z is the place of space
(z * view.rot, up). The plate's upper side is at height 0 (as base draws it) and it is wish.PLATE thick.

What the 3D view cannot show, and what is done instead (said here once, for all slides):
    - a solid cannot be faint: a plate, a sheet or a solid is there from LEAST of its strength on, else left out;
      the faint plate under the lifted sheets is the plate itself
    - the plate under base.solid is left out: the solid's own lower side is the plate's lower side
    - the far half of base.ring (dashed and pale in the picture) is one dark line all round
    - the sphere carried and warped with its circle (warp.ball) is a net of see-through lines: the 3D view has
      spheres, but no see-through surface of another shape
    - more.gauge (the height gauge at the picture's right edge) is not a shape of space: left out
    - more.outline (the thin line round the flat fractal) is left out: the plate's own edge is seen
"""
import os, sys, math, contextlib, importlib.util
import numpy as np
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import more as M
import warp as WARP
import wish as W

VERSION = 'bspace 1'
DRAW = False             # True: while shapes are recorded the pieces also draw (for a slide that finds a label's place on its drawn picture)
LEAST = 0.3              # a plate, a sheet or a solid is there from this much of its strength on
FLOOR = 0.0015           # a mark that lies on the plate is recorded this far above it
SOFT = 0.34              # how much of a see-through patch the 3D view shows (cslide_view.js lays every patch on at this strength)
SPECK = 5                # a part of a sheet with fewer places of the taken grid than this is left out
NET = (8, 3)             # the net of a carried sphere: so many lines over the top, so many level lines
RIM_APART = 2.5          # the places of a long rim that are recorded are this many picture points apart, or more
RIM_MOST = 64            # a line of the 3D view has at most this many places (cslide.LINE_MOST)
_FADE = [1.0]
_OLD = {}


_LIVE = [0]


def on():
    """are shapes recorded now, for a part B slide? (only inside `with live():`, so that a slide of another part that
    is read by the same process and uses a piece of base.py is drawn and recorded as ever)"""
    return W.REC is not None and _LIVE[0] > 0


@contextlib.contextmanager
def live():
    """a part B slide's picture() draws inside this: there the pieces record (while wish.REC is a list)"""
    _LIVE[0] += 1
    try: yield
    finally: _LIVE[0] -= 1


@contextlib.contextmanager
def fade(strong):
    """everything recorded inside is `strong` times as strong"""
    _FADE.append(_FADE[-1] * max(0.0, min(1.0, float(strong))))
    try: yield
    finally: _FADE.pop()


def _s(strong): return float(max(0.0, min(1.0, strong))) * _FADE[-1]


def see(view):
    """the picture's view: recorded once for a frame, before its first shape"""
    if not on() or any(r['kind'] == 'view' for r in W.REC): return
    W.rec_view(view); W.REC.insert(0, W.REC.pop())


def _q(view, z): return np.asarray(z, complex) * view.rot


# ------------------------------------------------------------------------------------------------------- solids
class Part:
    """a window of the plate on a finer grid, for a solid's fine form: ins, far (grids: where the flat fractal is, and
    its edge distance, both asked anew on that grid, wish.finer), X (a row) and Y (a column): the places; at: the
    nearest place of base's grid for each (A[at] is base's grid A at the window's places); step: base's, ds: the finer one's"""


def level(k):
    """base's grid of fractal k as wish.finer takes it, with part B's own edge distance"""
    S = B.shape(k); lv = W.Level(); lv.x0 = float(S['x0']); lv.y0 = float(S['y0']); lv.step = float(S['step']); lv.ins = S['inside']; lv.far = M.edge(k); lv.rise = None
    return lv


def part(k, win, f):
    """a window of base's grid (first row, last row, first column, last column; whole or not) on a grid f times as
    fine, the places as wish.Scene._mesh takes them there -> a Part ('ins', 'far' there; 'X', 'Y' the plate places
    across and down; 'at' the nearest place of base's grid of each; 'step', 'ds'), or None (the row has no finer grid)"""
    S = B.shape(k); step = S['step']; R0, R1, C0, C1 = [float(v) for v in win]; ds = step / f
    lv = W.finer(k, level(k), (S['x0'] + C0 * step, S['x0'] + C1 * step, S['y0'] - R1 * step, S['y0'] - R0 * step), f, rounded=False)
    if lv is None: return None
    j0 = int(math.floor((S['x0'] + C0 * step - lv.x0) / ds + 1e-9)) - 1; i0 = int(math.floor((lv.y0 - (S['y0'] - R0 * step)) / ds + 1e-9)) - 1
    wsl = (slice(max(i0, 0), i0 + int(math.ceil((R1 - R0) * f - 1e-9)) + 3), slice(max(j0, 0), j0 + int(math.ceil((C1 - C0) * f - 1e-9)) + 3))
    P = Part(); P.ins = lv.ins[wsl]; P.far = lv.far[wsl].astype(np.float64); P.step = step; P.ds = ds
    P.gx0 = lv.x0 + wsl[1].start * ds; P.gy0 = lv.y0 - wsl[0].start * ds; nr, nc = P.ins.shape
    P.X = (P.gx0 + np.arange(nc) * ds)[None, :]; P.Y = (P.gy0 - np.arange(nr) * ds)[:, None]
    P.at = np.ix_(np.clip(np.round((S['y0'] - P.Y[:, 0]) / step).astype(np.int64), 0, S['inside'].shape[0] - 1),
                  np.clip(np.round((P.X[0] - S['x0']) / step).astype(np.int64), 0, S['inside'].shape[1] - 1))
    return P


def record(key, P, m, up, lo, mid, num, most=255):
    """the solid over the places m of a Part's grid (see mesh: up, lo, mid; num: the colour number of every place
    there, at most `most`) -> its record, or None"""
    m = np.asarray(m, bool)
    if not m.any(): return None
    need = ndi.binary_dilation(m, structure=np.ones((3, 3), bool))

    def grid(v): return np.asarray(v, np.float64) if np.ndim(v) else np.full(m.shape, float(v))
    X = np.where(need, P.X, 0.0); Y = np.where(need, P.Y, 0.0)
    quad = m[:-1, :-1] | m[:-1, 1:] | m[1:, :-1] | m[1:, 1:]
    numq = np.where(m[:-1, :-1], num[:-1, :-1], np.where(m[:-1, 1:], num[:-1, 1:], np.where(m[1:, :-1], num[1:, :-1], num[1:, 1:])))
    sides = [(X, Y, np.where(need, np.where(m, grid(t), grid(mid)), 0.0), quad.copy()) for t in (up, lo)]
    return {'kind': 'solid', 'key': key, 'need': need, 'sides': sides, 'numq': np.clip(numq, 0, most).astype(np.uint8), 'place': (float(P.gx0), float(P.gy0), float(P.ds))}


def _fine_mesh(k, key, win, f, fine, num):
    """mesh() for one window of base's grid, from a grid f times as fine: the solid as fine(Part) says it"""
    P = part(k, win, f)
    if P is None: return None
    m, up, lo, mid = fine(P); most = len(B.COLOURS) - 1 if num is None else 255
    return record(key, P, m, up, lo, mid, (B.shape(k)['num'] if num is None else np.asarray(num))[P.at], most)


def key_of(k, tag, a, extra=None):
    """what a solid of mesh() is known by (wish.ZOOM names the solids by it)"""
    return (k, tuple(tag), (), round(float(a), 7), 0, extra)


def mesh(k, tag, a, mem, up, lo, mid, extra=None, num=None, fine=None):
    """a solid over the places `mem` of base's grid (bool, [down, across]) as a surface of space, in the form of
    wish.Scene._mesh, from every wish.MESH_STRIDE-th row and column. up, lo: how high its upper and its lower side
    stand (a number, or a grid); mid: how high both stand at the rim (the places next to mem, where the sides meet).
    tag: what the solid is (solids with the same tag that follow one another with the same places are played as one
    run by cslide.blends); a: the number that tells the solids of a tag apart. num: the colour number of every place
    (a grid; without it base's bulb numbers), for a slide whose colours are more than base's (its frames.COLOURS).
    fine: the same solid on a finer grid, fine(Part) -> (mem, up, lo, mid) there: a solid that has it can be worked
    out finer for the part of it a reader looks at (zoom.py), and is while wish.ZOOM names it and its windows.
    -> the record, or None (while wish.ZOOM names solids: a list, a record for each window)"""
    key = key_of(k, tag, a, extra)
    if W.ZOOM is not None and W.ZOOM.get('asks') is not None:
        if fine is None: return None
        got = [_fine_mesh(k, key, w, int(W.ZOOM['fine']), fine, num) for w in W.ZOOM['asks'].get(key) or ()]
        return [r for r in got if r is not None]
    S = B.shape(k); s = int(W.MESH_STRIDE); sl = (slice(None, None, s), slice(None, None, s)); m = np.asarray(mem, bool)[sl]
    if not m.any(): return None
    need = ndi.binary_dilation(m, structure=np.ones((3, 3), bool)); nr, nc = m.shape

    def grid(v): return np.broadcast_to(np.asarray(v, np.float64), S['inside'].shape)[sl] if np.ndim(v) else np.full(m.shape, float(v))
    X = np.where(need, (S['x0'] + np.arange(nc) * s * S['step'])[None, :], 0.0).astype(np.float32)
    Y = np.where(need, (S['y0'] - np.arange(nr) * s * S['step'])[:, None], 0.0).astype(np.float32)
    quad = m[:-1, :-1] | m[:-1, 1:] | m[1:, :-1] | m[1:, 1:]; most = len(B.COLOURS) - 1 if num is None else 255; num = (S['num'] if num is None else np.asarray(num))[sl]
    numq = np.where(m[:-1, :-1], num[:-1, :-1], np.where(m[:-1, 1:], num[:-1, 1:], np.where(m[1:, :-1], num[1:, :-1], num[1:, 1:])))
    sides = [(X, Y, np.where(need, np.where(m, grid(t), grid(mid)), 0.0).astype(np.float32), quad.copy()) for t in (up, lo)]
    out = {'kind': 'solid', 'key': key, 'need': need, 'sides': sides, 'numq': np.clip(numq, 0, most).astype(np.uint8)}
    # (where its first place lies on the plate and how far apart its places are: only a solid that has a fine form says so)
    if fine is not None: out['place'] = (float(S['x0']), float(S['y0']), float(s * S['step']))
    return out


def put(m):
    if m is None or not on(): return
    if isinstance(m, list): W.REC.extend(m)
    else: W.REC.append(m)


def plate_mesh(k): return mesh(k, ('plate',), 0.0, B.shape(k)['inside'], 0.0, -W.PLATE, -W.PLATE / 2.0, fine=lambda P: (P.ins, 0.0, -W.PLATE, -W.PLATE / 2.0))


def prism_mesh(k, height):
    """the flat fractal pushed straight up to `height`: its lower side is the plate's lower side"""
    return mesh(k, ('prism',), height, B.shape(k)['inside'], float(height), -W.PLATE, -W.PLATE / 2.0, fine=lambda P: (P.ins, float(height), -W.PLATE, -W.PLATE / 2.0))


def sheet_mesh(k, h, tag=None):
    """the kept part at height h, lifted to its height: a sheet as thick as the plate, its upper side at h"""
    keep = M.kept(k, h); s = int(W.MESH_STRIDE); part, n = ndi.label(keep[::s, ::s])
    if n and W.ZOOM is None:                                # (for a view that is worked out finer no speck is left out: there it is no speck)
        small = np.bincount(part.ravel()) < SPECK; small[0] = False
        if small.any():
            gone = np.zeros(keep.shape, bool); gone[::s, ::s] = small[part]; keep = keep & ~ndi.binary_dilation(gone, structure=np.ones((2 * s + 1, 2 * s + 1), bool))
    return mesh(k, tag or ('sheet', round(float(h), 7)), h, keep, float(h), float(h) - W.PLATE, float(h) - W.PLATE / 2.0,
                fine=lambda P: (P.ins & (P.far >= h), float(h), float(h) - W.PLATE, float(h) - W.PLATE / 2.0))


def cap_mesh(k, level=None, lower=0.0, only=None, tag=('cap',)):
    """part B's 3D shape (over each place as high as the place is far from the flat fractal's edge), cut off level at
    `level` (None: not cut off). lower: 0: it stands on the plate, its lower side is the plate's lower side; 1: the
    same shape lies under the flat plane as in a mirror; between: that share of the way. only: a bool grid, the
    places taken (a part of the shape: the half behind a cut, a thin slice)."""
    E = M.edge(k); ins = B.shape(k)['inside']; up = E if level is None else np.minimum(E, float(level)); l = float(lower)
    mem = ins if only is None else ins & only

    def fine(P):
        # (a part of the shape is cut where base's grid says: the cut itself is no finer than that grid)
        e = P.far; top = e if level is None else np.minimum(e, float(level))
        return (P.ins if only is None else P.ins & np.asarray(only, bool)[P.at]), np.where(P.ins, top, 0.0), np.where(P.ins, -((1.0 - l) * W.PLATE + l * e), 0.0), -(1.0 - l) * W.PLATE / 2.0
    return mesh(k, tag, (9.0 if level is None else float(level)) + 100.0 * l, mem, np.where(ins, up, 0.0), np.where(ins, -((1.0 - l) * W.PLATE + l * E), 0.0), -(1.0 - l) * W.PLATE / 2.0, fine=fine)


def cut_rows(k):
    """the cut of slide 6 runs through the middle from left to right, along the rotated plate's line of depth 0:
    -> (the row of base's grid it runs along, among the rows the 3D view's solids take; a bool grid: the places
    behind the cut and on it; a bool grid: the places on it)"""
    S = B.shape(k); s = int(W.MESH_STRIDE); r = int(round(S['y0'] / S['step'] / s)) * s; rows = np.arange(S['inside'].shape[0])[:, None]
    return r, np.broadcast_to(rows <= r, S['inside'].shape), np.broadcast_to(rows == r, S['inside'].shape)


# ---------------------------------------------------------------------------------- the pieces of base.py, recorded
def _line(view, q, h, colour, width, strong, dash=False, through=False):
    if strong <= 0.02: return
    W.rec('line', q=np.asarray(q, complex).ravel(), h=h, colour=tuple(int(c) for c in colour), width=float(width), strong=float(strong), dash=bool(dash), through=bool(through))


def _fill(q, h, colour, strong, width=0.0):
    if strong <= 0.02: return
    W.rec('fill', q=np.asarray(q, complex).ravel(), h=h, colour=tuple(int(c) for c in colour), width=float(width), strong=float(min(1.0, strong)))


def _dot(q, h, colour, radius, strong, rim=None, through=False):
    if strong <= 0.02: return
    W.rec('dot', q=complex(q), h=float(h), colour=tuple(int(c) for c in colour), radius=float(radius), strong=float(strong), rim=None if rim is None else tuple(int(c) for c in rim), through=bool(through))


def plate(img, view, strong=1.0):
    see(view)
    if _s(strong) < LEAST * (1.0 if _FADE[-1] < 1.0 else 0.5) or any(r['kind'] == 'solid' and r['key'][1] in (('prism',), ('plate',)) for r in W.REC): return
    put(plate_mesh(view.k))


def solid(img, view, height, strong=1.0):
    see(view)
    if _s(strong) < LEAST: return
    W.REC[:] = [r for r in W.REC if not (r['kind'] == 'solid' and r['key'][1] == ('plate',))]
    put(prism_mesh(view.k, height))


def strokes(img, view, strong=1.0, height=None):
    see(view); st = _s(strong)
    if st <= 0.02: return
    h = B.F[view.k]['cut'] if height is None else height; up = 1.0 / (view.pxu * view.cos); across = 1.0 / view.pxu
    for p in B.stroke_places(view.k):
        for i in range(3):
            _line(view, [p, p], np.array([h + (12 + i * 22) * up, h + (24 + i * 22) * up]), B.faint(B.GREY, 1.0 - 0.28 * i), 2.0, st)
        q = []; hs = []
        for f in np.linspace(-1.0, 1.0, 7): q += [p, p + 6.0 * f * across]; hs += [h + 82 * up, h + 68 * up]
        _line(view, q, np.array(hs), B.faint(B.GREY, 0.45), 2.0, st)


def point(img, view, z, up, strong=1.0, ink=1.0):
    see(view); _dot(_q(view, z), up, B.WHITE, B.R_POINT, _s(strong), rim=B.faint(B.INK, ink))


def spot(img, view, z, strong=1.0, ink=1.0):
    see(view); _dot(_q(view, z), 0.0, B.faint(B.INK, ink), B.R_SPOT, _s(strong), rim=B.WHITE)


def line_down(img, view, z, top, bottom=0.0, strong=1.0, ink=1.0, light=False, trim=(0.0, 0.0), dash=None):
    see(view); up = 1.0 / (view.pxu * max(view.cos, 0.05)); a = float(top) - trim[0] * up; b = float(bottom) + trim[1] * up
    if a - b < 0.5 * up: return
    p = _q(view, z); _line(view, [p, p], np.array([a, b]), B.LIGHT if light else B.faint(B.INK, ink), 2.0, _s(strong), dash=True)


def circle(img, view, z0, size, sq=0.0, mv=0.0, strong=1.0):
    see(view); st = _s(strong)
    if st <= 0.02 or size <= 0: return
    k = view.k

    def go(z): return _q(view, B.moved(k, z, sq, mv, about=z0) if (sq or mv) else z)
    t = np.linspace(0, 1, 9)[:, None]
    for q in range(4):
        a0 = math.radians(25 + 90 * q); a1 = a0 + math.pi / 2; d0, d1 = view.on_plate(a0), view.on_plate(a1)
        poly = np.concatenate([(z0 + size * t * d0).ravel(), B.rim(view, z0, size, 25, a0, a1), (z0 + size * t[::-1] * d1).ravel()])
        _fill(go(poly), FLOOR, B.INK, st * (92 if q % 2 else 40) / 255.0 / SOFT)
    _line(view, go(B.rim(view, z0, size, 64)), FLOOR, B.INK, 3.2, st)


def ball(img, view, z0, size, strong=1.0, under=1.0):
    see(view); st = _s(strong)
    if st <= 0.02 or size * view.u < 0.4: return
    W.rec('ball', q=complex(_q(view, z0)), h=0.0, colour=B.BALL, r=float(size), strong=float(0.93 * st))


def ring(img, view, z0, size, strong=1.0):
    see(view)
    if size <= 0: return
    _line(view, _q(view, B.rim(view, z0, size, 64)), FLOOR, B.INK, 3.2, _s(strong) * min(1.0, size * view.u / (6.0 * B.SS)))


def arrow(img, view, a, b, strong=1.0, grown=1.0):
    see(view); st = _s(strong)
    if st <= 0.02 or grown <= 0: return
    a = complex(_q(view, a)); b = complex(_q(view, b)); L = abs(b - a)
    if L < 1e-9: return
    d = (b - a) / L; g = min(1.0, grown); tip = a + d * L * g; hd = min(13.0 / view.pxu, L * g)
    if L * g > hd: _line(view, [a, tip - d * hd * 0.8], FLOOR, B.INK, 2.2, st)
    q = []
    for f in np.linspace(-1.0, 1.0, 7): q += [tip, tip - d * hd + 1j * d * hd * 0.42 * f]
    _line(view, q, FLOOR, B.INK, 2.0, st)


def label(img, frm, to, text, side='l', strong=1.0):
    st = _s(strong)
    if st <= 0: return
    W.rec('label', text=text, frm=[float(v) / B.SS for v in frm], to=[float(v) / B.SS for v in to], side=side, strong=float(st))


# ---------------------------------------------------------------------------------- the pieces of more.py, recorded
def rim_line(img, v, z, stays, strong=1.0, closed=True, longest=None):
    see(v); st = _s(strong)
    if st <= 0.02: return
    z = np.atleast_1d(np.asarray(z, complex)); n = len(z)
    if n < 2: return
    stays = np.broadcast_to(np.asarray(stays, bool), z.shape); q = _q(v, z); ok = np.isfinite(q.real) & np.isfinite(q.imag) & (np.abs(np.where(np.isfinite(q), q, 0)) < 2.4)
    idx = np.arange(n + 1) % n if closed else np.arange(n); kind = stays[idx[:-1]]; there = ok[idx[:-1]] & ok[idx[1:]]
    if longest is not None: there &= np.abs(q[idx[1:]] - q[idx[:-1]]) * v.pxu <= longest
    for stay, col in ((True, B.INK), (False, M.RED)):
        take = there & (kind == stay); ends = np.flatnonzero(np.diff(np.concatenate([[0], take.astype(np.int8), [0]])))
        for a, b in zip(ends[::2], ends[1::2]):
            for part in stretches(q[idx[a:b + 1]], v.pxu): _line(v, part, FLOOR, col, M.RIM_WIDE, st)


def stretches(q, pxu, apart=RIM_APART, most=RIM_MOST):
    """a line of many places -> the same line in stretches of at most `most` places that are `apart` picture points
    and more from one another (a stretch begins on the place the one before ends on): cslide.py takes at most 64
    places of a line, so a long rim is given to it piece by piece"""
    q = np.asarray(q, complex)
    if len(q) > 2:
        d = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(q)))]) * pxu; n = int(d[-1] / apart) + 2
        if n < len(q): q = q[np.unique(np.searchsorted(d, np.linspace(0.0, d[-1], n)).clip(0, len(q) - 1))]
    return [q[i:i + most] for i in range(0, max(1, len(q) - 1), most - 1)]


def net(view, w, up, ok, strong, colour=None, width=1.6):
    """a see-through surface as a net of lines: w, up, ok are grids (the flat place each corner stands over, its
    height, is it there); every row and every column of the grid is a line, broken where a corner is not there"""
    see(view)
    if strong <= 0.02: return
    with np.errstate(all='ignore'):
        q = _q(view, w); up = np.asarray(up, float); ok = np.asarray(ok, bool) & np.isfinite(q.real) & np.isfinite(q.imag) & np.isfinite(up) & (np.abs(np.nan_to_num(q)) < 2.4) & (np.abs(np.nan_to_num(up)) < 2.4)
    for Q, U, O in [(q[i], up[i], ok[i]) for i in range(q.shape[0])] + [(q[:, j], up[:, j], ok[:, j]) for j in range(q.shape[1])]:
        ends = np.flatnonzero(np.diff(np.concatenate([[0], O.astype(np.int8), [0]])))
        for a, b in zip(ends[::2], ends[1::2]):
            if b - a >= 2 and (np.abs(np.diff(Q[a:b])).sum() + np.abs(np.diff(U[a:b])).sum()) * view.pxu > 2.0: _line(view, Q[a:b], U[a:b], colour or B.BALL, width, strong)


def point_dot(img, v, z, up, kept=True, strong=1.0):
    see(v); _dot(_q(v, z), up, B.WHITE, B.R_POINT, _s(strong), rim=B.INK if kept else M.RED)


def gauge(img, k, h, strong=1.0): pass


def sheet(img, v, k, h, strong=1.0, under=True):
    see(v)
    if _s(strong) < LEAST: return
    if h <= 1e-9: return plate(img, v, 1.0)                 # the kept part at height 0 is the flat fractal itself: the plate
    put(sheet_mesh(k, max(0.0, float(h))))


def outline(img, v, k, strong=1.0): see(v)


# ---------------------------------------------------------------------------------------- warp.ball, recorded
def net_strength(strong): return min(1.0, 0.25 + 2.2 * strong)       # a net of thin lines stands for a surface that is `strong` solid


def carried_ball(img, view, z0, size, sq=0.0, mv=0.0, strong=1.0):
    """the sphere carried and warped with its circle, as a net of see-through lines: lines over the top from rim to
    rim and level lines, each the places warp.carried gives for the sphere's own places"""
    see(view); st = _s(strong)
    if st <= 0.02 or size <= 0: return
    k = view.k; st = net_strength(st); t = np.linspace(-1.0, 1.0, 41)
    for j in range(NET[0]):
        d = view.on_plate(math.pi * j / NET[0]); p, h = WARP.carried(k, z0, size, z0 + size * t * d, sq, mv)
        _line(view, _q(view, p), np.asarray(h, float), B.BALL, 1.6, st)
    a = np.linspace(0, 2 * math.pi, 61)
    for j in range(1, NET[1] + 1):
        r = size * math.cos(0.5 * math.pi * j / (NET[1] + 1)); p, h = WARP.carried(k, z0, size, z0 + r * np.exp(1j * a), sq, mv)
        _line(view, _q(view, p), np.asarray(h, float), B.BALL, 1.6, st)


# ------------------------------------------------- the hops and the labels of the slides 7 and 8, recorded
# old: the old slide's frames.py (..\\s7 or ..\\s8), for its sizes; cs: its count of the fractal; key: the pick, or the two points
NUMBER_GAP = 2.0             # a hop's number: its label's line ends this far before its words' ground


def found(L, strong=1.0):
    """a label the old slide has found (its places in drawn points) goes on the list"""
    if L is not None and strong > 0: label(None, L['frm'], L['to'], L['text'], L['side'], strong)


def hop_number(N, strong=1.0):
    """a hop's small number as a label: a short line from its dot to its words"""
    x, y = N['at']; b = N['box']; cy = (b[1] + b[3]) / 2.0; left = (b[0] + b[2]) / 2.0 >= x
    to = (b[0] - NUMBER_GAP, cy) if left else (b[2] + NUMBER_GAP, cy); L = math.hypot(to[0] - x, to[1] - y) or 1.0; r = min(B.R_POINT + 1.0, L)
    W.rec('label', text=N['text'], frm=[x + (to[0] - x) / L * r, y + (to[1] - y) / L * r], to=[float(to[0]), float(to[1])], side='l' if left else 'r', strong=float(strong))


def hop_line(old, v, a, b, grown=1.0):
    """a thin line from the place of space a to the place b ((place of the rotated plate, height) each), clear of
    their dots, drawn `grown` of its way, with a small arrowhead at old.HOP_HEAD_AT of the whole way"""
    A = np.array([a[0].real, a[0].imag, a[1]], float); Bp = np.array([b[0].real, b[0].imag, b[1]], float); d = Bp - A; L = float(np.linalg.norm(d))
    room = (B.R_POINT + old.HOP_ROOM) / v.pxu
    if L <= 2 * room + 3.0 / v.pxu or grown <= 0: return
    d /= L; A = A + d * room; way = L - 2 * room; end = A + d * way * min(1.0, grown)
    _line(v, [complex(A[0], A[1]), complex(end[0], end[1])], np.array([A[2], end[2]]), B.INK, old.HOP_WIDE, 1.0)
    if grown < old.HOP_HEAD_AT: return
    tip = A + d * way * old.HOP_HEAD_AT; hd = min(old.HOP_HEAD / v.pxu, 0.8 * way); flat = math.hypot(d[0], d[1])
    n = np.array([-d[2] * d[0] / flat, -d[2] * d[1] / flat, flat]) if flat > 1e-6 else np.array([1.0, 0.0, 0.0])
    m = np.cross(d, n); q = []; h = []
    for w in (n, -n, m, -m):
        for f in (0.4, 0.2):
            e = tip - d * hd + w * hd * f; q += [complex(tip[0], tip[1]), complex(e[0], e[1])]; h += [tip[2], e[2]]
    _line(v, q, np.array(h), B.INK, old.HOP_WIDE, 1.0)


def column(old, v, cs, key, strong):
    """the upright line over the starting spot, from the plate to the height of the old frame's upper edge: ink at the
    heights where a point started there is kept, red where it is discarded"""
    if strong <= 0: return
    q = cs[key]; p = complex(_q(v, cs['z0'])); hh = q['col_h']; kp = q['col_k']
    ends = np.flatnonzero(np.diff(np.concatenate([[2], kp.astype(np.int8), [2]]))); least = 1.0 / v.pxu
    for a, b in zip(ends[:-1], ends[1:]):
        lo = 0.0 if a == 0 else (hh[a - 1] + hh[a]) / 2.0; hi = float(cs['edge']) if b == len(kp) else (hh[b - 1] + hh[b]) / 2.0
        if hi - lo >= least or a == 0: _line(v, [p, p], np.array([lo, hi]), B.INK if kp[a] else M.RED, old.COLUMN_WIDE, strong)


def hops(old, img, v, k, cs, key, upto, grown=1.0, verdict=False, col=0.0, NP=()):
    """step 3 of both slides: the point after 0 .. upto iterations, each a ringed dot on its dashed line down to its
    spot, joined in order by a thin line with a small arrowhead, at each dot its height; the hop to dot upto + 1 drawn
    `grown` of its way (1: none). A dot above the old frame's upper edge stands at that edge's height, with an arrow up."""
    q = cs[key]; zs, hs = q['zs'], q['hs']; B.plate(img, v); column(old, v, cs, key, col)
    edge = [(old.fin(v.at(z))[1] - (old.ABOVE + 16.0)) / (v.pxu * v.cos) for z in zs]; above = [h > e for h, e in zip(hs, edge)]
    at = [(complex(_q(v, z)), float(min(h, e))) for z, h, e in zip(zs, hs, edge)]
    for i in range(upto): hop_line(old, v, at[i], at[i + 1])
    if upto < old.HOPS and grown < 1.0: hop_line(old, v, at[upto], at[upto + 1], grown)
    for i in range(upto + 1): B.spot(img, v, zs[i])
    for i in range(upto + 1): B.line_down(img, v, zs[i], at[i][1], ink=M.LINE_INK, trim=(B.R_POINT, B.R_SPOT))
    for i in range(upto + 1):
        if above[i]:
            p, h = at[i]; w = 7.0 / v.pxu; up = 13.0 / (v.pxu * v.cos)
            _line(v, [p - w, p, p + w, p], np.array([h, h + up, h, h + up]), B.INK, 2.2, 1.0)
        elif i == 0: M.point_dot(img, v, zs[0], hs[0], kept=not (verdict and not q['kept']))
        else: B.point(img, v, zs[i], hs[i])
    for i in range(upto + 1):
        if i < len(NP): hop_number(NP[i])


# ------------------------------------------------------------------------------------------------- putting it in
PIECES = ((B, 'plate', plate), (B, 'solid', solid), (B, 'strokes', strokes), (B, 'point', point), (B, 'spot', spot), (B, 'line_down', line_down),
          (B, 'circle', circle), (B, 'ball', ball), (B, 'ring', ring), (B, 'arrow', arrow), (B, 'label', label),
          (M, 'rim_line', rim_line), (M, 'point_dot', point_dot), (M, 'gauge', gauge), (M, '_draw_gauge', gauge), (M, 'sheet', sheet), (M, 'outline', outline),
          (WARP, 'ball', carried_ball))


def _both(old, new):
    def piece(*a, **kw):
        if not on(): return old(*a, **kw)
        if DRAW: old(*a, **kw)
        return new(*a, **kw)
    piece.__name__ = old.__name__; piece.__doc__ = old.__doc__; return piece


def _quiet(old):
    def piece(*a, **kw):
        was, W.REC = W.REC, None
        try: return old(*a, **kw)
        finally: W.REC = was
    piece.__name__ = old.__name__; piece.__doc__ = old.__doc__; return piece


quiet = _quiet
QUIET = ((M, '_free'),)      # these draw a picture of their own to measure it: nothing of it is recorded


def install():
    """every piece of PIECES is replaced by one that records while wish.REC is a list (once; asked again it does nothing)"""
    if _OLD: return
    for mod, name, new in PIECES:
        _OLD[(mod.__name__, name)] = getattr(mod, name); setattr(mod, name, _both(getattr(mod, name), new))
    for mod, name in QUIET:
        _OLD[(mod.__name__, name)] = getattr(mod, name); setattr(mod, name, _quiet(getattr(mod, name)))


def old(mod, name):
    """the piece as it was before install()"""
    return _OLD.get((mod.__name__, name), getattr(mod, name))


def load(slide, name='frames'):
    """the file <slide>\\<name>.py of a part B slide as a module of its own (its folder on sys.path, for what stands beside it)"""
    folder = os.path.join(HERE, slide); as_name = '%s_%s_old' % (slide, name)
    if as_name not in sys.modules:
        if folder not in sys.path: sys.path.insert(0, folder)
        spec = importlib.util.spec_from_file_location(as_name, os.path.join(folder, name + '.py'))
        mod = importlib.util.module_from_spec(spec); sys.modules[as_name] = mod; spec.loader.exec_module(mod)
    return sys.modules[as_name]


def words_of(slide, into, names=('NAME', 'HEADING', 'UNDER', 'STAGE_LINE', 'STAGE_BUTTON', 'PLAY', 'FRACTALS', 'STAGES', 'STILL', 'HOLD_MS')):
    """the fixed words of a part B slide (its slide_common.py), put into the dict `into` (a slide_common.py's globals())"""
    S = load(slide, 'slide_common')
    for n in names: into[n] = getattr(S, n)
    into['HOLD_MS'] = {int(a): b for a, b in dict(into['HOLD_MS']).items()}
    return S
