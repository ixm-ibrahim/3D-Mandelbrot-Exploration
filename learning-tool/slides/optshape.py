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
    # the solid on the plate: every stretch that begins at the plate, and the plate where nothing is kept above it
    first = s0 == 0; mem0 = np.zeros((n_r, n_c), bool); up0 = np.zeros((n_r, n_c), np.float32)
    mem0[si[first], sj[first]] = True; up0[si[first], sj[first]] = up[first]; mem0 |= L['ins']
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
                if made[t] is None: made[t] = {'mem': np.zeros((n_r, n_c), bool), 'up': np.zeros((n_r, n_c), np.float32), 'lo': np.zeros((n_r, n_c), np.float32)}
                made[t]['mem'][ii, jj] = True; made[t]['up'][ii, jj] = up[idx]; made[t]['lo'][ii, jj] = lo[idx]; shown += float(vol[idx].sum()); break
        sheets += [m for m in made if m is not None]
    tops = [float(sh['up'][sh['mem']].max()) for sh in sheets if sh['mem'].any()]
    return {'sheets': sheets, 'shown': shown / total if total > 0 else 1.0, 'top': max(tops) if tops else 0.0}


def shape(k, option):
    """the option's shape on the taken places: {'sheets': [{'mem', 'up', 'lo' (None: it stands on the plate)}, ...],
    'shown', 'top'}"""
    option = opt(option); key = ('shape', k, option, int(W.MESH_STRIDE))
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
    option = opt(option); L = lattice(k); S = shape(k, option); out = []; num = _full(L, _num(L)); a = 9.0 if level is None else float(level)
    sel = None if only is None else np.asarray(only, bool)[::L['s'], ::L['s']]
    for n, sh in enumerate(S['sheets']):
        mem = sh['mem'] if sel is None else sh['mem'] & sel; up = sh['up']
        if sh['lo'] is None:
            if level is not None: up = np.minimum(up, float(level))
            m = BS.mesh(k, (tag, option, n), a, _full(L, mem, False), _full(L, up), -W.PLATE, -W.PLATE / 2.0, num=num)
        else:
            lo = sh['lo']
            if level is not None:
                mem = mem & (lo < float(level)); up = np.minimum(up, float(level))
            mid = _rim_mid(mem, 0.5 * (up + lo))
            m = BS.mesh(k, (tag, option, n), a, _full(L, mem, False), _full(L, up), _full(L, lo), _full(L, mid), num=num)
        if m is not None: out.append(m)
    return out


def put(k, option, level=None, only=None, tag='opt'):
    for m in solids(k, option, level, only, tag): BS.put(m)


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
    if not BS.on(): return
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
    if strong <= 0.02 or not BS.on(): return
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
