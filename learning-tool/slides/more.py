# -*- coding: utf-8 -*-
"""more.py : the pieces the slides 4, 5 and 6 share, to go with base.py (MORE.md says it at length).

    python more.py            draws trial pictures of every piece for the three fractals into morework\\, makes the
                              checks and prints the numbers (what it prints is kept in morework\\more_check.txt)
    python more.py 1 3        only these fractals

    import base as B, more as M
    k = 1; v = M.view(k); img = B.frame()
    M.point_picture(img, v, k, M.N[k]['high'], labels=('verdict', 'stays', 'flies'))
    B.finish(img, 'f_000.png')

What is shown. A point in space stands h units above its spot z0. Its sphere has the spot as its middle and meets the
flat plane in the circle of size h round the spot. The point is KEPT when every place of that circle's rim lies in
the flat fractal, DISCARDED when any place lies outside. The EDGE DISTANCE of a flat place is how far it is to the
nearest place outside the flat fractal: a point is kept exactly up to the edge distance of its spot.

The flat fractal is base's grid (B.shape): one small square per grid place, in the fractal or not. The edge distance
is measured to the nearest square that is not in the fractal, so it fits B.is_inside to the last grid place.
It is worked out once per fractal and kept in cache\\edge_<k>.npz.

The pieces, in the order of this file:
    edge, edge_at, kept, grid_place, plane_place          the edge distance and what is kept at a height
    rim_parts, share, is_kept, rim_line, rim              the circle's rim, dark where it stays and red where it flies off
    N, slider_height                                      the numbers of each fractal
    view, gauge                                           the view of slides 4 and 5, the drawn height gauge
    sphere, point_dot, point_parts, point_picture         the picture of one point
    label_place, named, white_place                       the labels and where they find white ground
    faint_plate, sheet, outline                           the kept part lifted as a sheet, the line round the flat fractal
"""
import os, sys, math, time
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B

SS = B.SS
RED = (212, 64, 58)                  # what flies off, what is discarded
SEE = 0.36                           # the see-through sphere: base's ball at this strength, nothing under the plate

# ---- the numbers of M.N, one rule for the three fractals (E is the edge distance of the fractal's spot)
LOW, HIGH, TOP = 0.42, 1.55, 1.9     # the low point, the higher point, the upper end of gauge and slider: times E
STEPS = 30                           # the slider has the positions 0..STEPS; position j is the height top * j / STEPS
FIVE = (0.17, 0.36, 0.55, 0.74, 0.93)        # the five heights of the lifted sheets: times the biggest edge distance shown

# ---- the view of slides 4 and 5, and the gauge (finished points of the 960 x 600 frame)
GAUGE_X, GAUGE_TOP, GAUGE_BOTTOM = 914, 220, 460     # the gauge's track: where it stands, its upper and lower end
GAUGE_LEFT = 879                     # where the gauge's strip of the frame begins: the left end of its word
GAUGE_WORD = 'height'
GAUGE_ROOM = 20                      # a label's words end at least this far left of the gauge's strip
VIEW_DOWN = 10                       # the window's middle stands this much lower than in slide 3

# ---- how things are drawn
RIM_WIDE = 4.8                       # the circle's rim, finished points
LINE_INK = 0.85                      # the dashed line from the point down to the spot, and the line round a sheet
FAINT_PLATE = 0.42                   # how much of the plate is there under the lifted sheets
SPECK = 160                          # a kept part with fewer drawn points than this (seen from above) is left out
LINE_ROUND = 3                       # the thin ink line round a sheet, drawn points
TEXTS = {'kept': 'kept', 'discarded': 'discarded', 'stays': 'stays', 'flies': 'flies off'}

# ---- where a label may stand (finished points)
LABEL_ROOM = 6                       # white ground this far round a label's words
LABEL_EDGE = 8                       # and this far from the frame's edges
LABEL_STEP = 3                       # the places tried are this far apart
LINE_LEAST = 36.0                    # a label's line is at least this long
RUN_SHARE = 0.5                      # a rim label names a stretch of the rim at least this share as long as the longest of its colour ...
RUN_MIDDLE = (0.25, 0.75)            # ... and a place in this middle part of the stretch
THROUGH = 2.0                        # a stretch of a label's line that crosses the sphere counts this many times more


# =============================================================================================== the edge distance
_edges = {}


def _work_out_edge(k):
    """for every place of base's grid: how far its middle is from the nearest grid square that is not in the flat
    fractal (units; 0 where the place itself is not in it). Exact: the nearest place of such a square to a grid
    place's middle is one of the square's corners or the middle of one of its sides, and all of these are places of
    a grid twice as fine, on which the distances are found in one go."""
    S = B.shape(k); out = ~np.pad(S['inside'], 1)                    # what lies beyond the grid is outside
    H, W = out.shape; fine = np.zeros((2 * H + 1, 2 * W + 1), bool)
    for dy in (0, 1, 2):
        for dx in (0, 1, 2): fine[dy:dy + 2 * H:2, dx:dx + 2 * W:2] |= out      # each outside square: its middle, corners, side middles
    d = ndi.distance_transform_edt(~fine)[1::2, 1::2]                # at the middles of the grid places
    return (d[1:-1, 1:-1] * (S['step'] / 2.0)).astype(np.float32)


def edge(k):
    """the edge distance of every place of base's grid of fractal k, in units ([down, across] as B.shape(k)['inside'];
    0 outside the flat fractal). Worked out once and kept in cache\\edge_<k>.npz."""
    if k in _edges: return _edges[k]
    path = os.path.join(B.CACHE, 'edge_%d.npz' % k); sig = B._sig(k) + '|edge to the nearest square'; D = None
    if os.path.isfile(path):
        try:
            with np.load(path, allow_pickle=False) as Z:
                if str(Z['sig']) == sig: D = Z['edge']
        except Exception: D = None
    if D is None:
        D = _work_out_edge(k)
        os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'edge_%d.%d.part.npz' % (k, os.getpid()))
        np.savez_compressed(tmp, sig=sig, edge=D); os.replace(tmp, path)
    _edges[k] = D; return D


def grid_place(k, z):
    """the place z of the fractal's own plane (one or an array) on base's grid: -> (across, down), not rounded"""
    S = B.shape(k); p = np.asarray(z, complex) * B._rot(k)
    return (p.real - S['x0']) / S['step'], (S['y0'] - p.imag) / S['step']


def plane_place(k, across, down):
    """the grid place (across, down) of base's grid as a place of the fractal's own plane"""
    S = B.shape(k); return (S['x0'] + np.asarray(across) * S['step'] + 1j * (S['y0'] - np.asarray(down) * S['step'])) / B._rot(k)


def edge_at(k, z):
    """the edge distance of the flat place z (a place of the fractal's own plane; one, or an array): how far it is
    to the nearest grid square that is not in the flat fractal; 0 when z itself is not in it. Exact for the place
    itself (not only for the grid place nearest to it). About a thousandth of a second a place."""
    S = B.shape(k); ins = S['inside']; step = S['step']; D = edge(k); H, W = ins.shape
    zz = np.atleast_1d(np.asarray(z, complex)); out = np.zeros(zz.shape); fx, fy = grid_place(k, zz)
    for i in np.ndindex(zz.shape):
        x, y = float(fx[i]), float(fy[i]); ix, iy = int(np.round(x)), int(np.round(y))
        if not (0 <= ix < W and 0 <= iy < H) or not ins[iy, ix]: continue
        r = int(math.ceil(D[iy, ix] / step)) + 3
        a0, a1, b0, b1 = max(0, iy - r), min(H, iy + r + 1), max(0, ix - r), min(W, ix + r + 1)
        yy, xx = np.nonzero(~ins[a0:a1, b0:b1])
        best = min(x + 0.5, W - 0.5 - x, y + 0.5, H - 0.5 - y)          # the grid's own border
        if len(yy):
            best = min(best, float(np.hypot(np.maximum(np.abs(xx + b0 - x) - 0.5, 0), np.maximum(np.abs(yy + a0 - y) - 0.5, 0)).min()))
        out[i] = best * step
    return out if np.ndim(z) else float(out[0])


def kept(k, h):
    """the places of base's grid that are kept at height h: in the flat fractal, and their edge distance not less
    than h ([down, across] as B.shape(k)['inside']; at h = 0 it is the flat fractal itself)"""
    return B.shape(k)['inside'] & (edge(k) >= h)


# =============================================================================================== the circle's rim
def rim_parts(k, z0, h, n=None):
    """the circle of size h round the flat place z0, place by place along its rim: -> (z, stays). z: n places,
    the first at the circle's right end on the picture, counted on towards the back and round; stays: for each
    place whether it lies in the flat fractal. n: by default so many that neighbours are half a grid place apart
    (at least 720)."""
    if n is None: n = max(720, 8 * int(math.ceil(2 * math.pi * h / B.shape(k)['step'] * 2 / 8.0)))
    a = np.arange(n) * (2 * math.pi / n); z = z0 + h * (np.cos(a) + 1j * np.sin(a)) / B._rot(k)
    return z, B.is_inside(k, z)


def share(k, z0, h):
    """the share of the rim of the circle of size h round z0 that lies in the flat fractal (1: all of it, 0: none)"""
    return float(rim_parts(k, z0, h)[1].mean())


def is_kept(k, z0, h):
    """True when every place of the rim of the circle of size h round z0 lies in the flat fractal"""
    return bool(rim_parts(k, z0, h)[1].all())


def rim_line(img, v, z, stays, strong=1.0, closed=True, longest=None):
    """a rim drawn from its places: the flat places z joined in their order by a line 4.8 points wide, each bit ink
    where `stays` says so and red where not (stays: one value per place, or one for all). closed: the last place is
    joined to the first. A place that is not a number, or lies far outside the frame, breaks the line there.
    longest: a bit between two neighbours that is longer than this many finished points is left out."""
    if strong <= 0: return
    z = np.atleast_1d(np.asarray(z, complex)); n = len(z)
    if n < 2: return
    stays = np.broadcast_to(np.asarray(stays, bool), z.shape)
    W, H = img.size
    with np.errstate(all='ignore'):
        x, y = v.xy(z); ok = np.isfinite(x) & np.isfinite(y)
        x = np.where(ok, x, 0.0); y = np.where(ok, y, 0.0); ok &= (np.abs(x - W / 2.0) < 3 * W) & (np.abs(y - H / 2.0) < 3 * H)
    idx = np.arange(n + 1) % n if closed else np.arange(n)
    kind = stays[idx[:-1]]; there = ok[idx[:-1]] & ok[idx[1:]]         # each bit runs from a place to the next and has the first one's colour
    if longest is not None: there &= np.hypot(x[idx[1:]] - x[idx[:-1]], y[idx[1:]] - y[idx[:-1]]) <= longest * SS
    ov = B._layer(img); d = ImageDraw.Draw(ov); w = int(RIM_WIDE * SS)
    for st, col in ((True, B.INK), (False, RED)):                      # the red bits last, over the ends of the dark ones
        take = there & (kind == st)
        ends = np.flatnonzero(np.diff(np.concatenate([[0], take.astype(np.int8), [0]])))
        for a, b in zip(ends[::2], ends[1::2]):
            j = idx[a:b + 1]; d.line(list(zip(x[j].tolist(), y[j].tolist())), fill=col + (255,), width=w, joint='curve')
    B._put(img, ov, strong)


def rim(img, v, z0, h, strong=1.0):
    """the rim of the circle of size h round the flat place z0, 4.8 points wide: ink where it lies in the flat
    fractal, red where it lies outside, place by place along the rim. A very small circle comes in softly (as
    base's ring does)."""
    if strong <= 0 or h <= 0: return
    z, stays = rim_parts(v.k, z0, h)
    rim_line(img, v, z, stays, strong * min(1.0, h * v.u / (6.0 * SS)))


# ============================================================================================ the numbers M.N[k]
def _numbers(k):
    row = B.F[k]; z0 = row['spot']; E = edge_at(k, z0); top = TOP * E
    last = max(j for j in range(STEPS + 1) if is_kept(k, z0, top * j / STEPS))
    C = B._crop(k); D = edge(k)[C['iy0']:C['iy0'] + C['PH'], C['ix0']:C['ix0'] + C['PW']]
    jy, jx = np.unravel_index(int(np.argmax(D)), D.shape); peak = float(D[jy, jx])
    return {'E': E, 'low': LOW * E, 'high': HIGH * E, 'top': top, 'steps': STEPS, 'last': last, 'peak': peak,
            'peak_at': complex(plane_place(k, jx + C['ix0'], jy + C['iy0'])), 'five': tuple(peak * f for f in FIVE)}


class _Numbers(dict):
    """M.N[k]: worked out when first asked for"""
    def __missing__(self, k):
        self[k] = _numbers(k); return self[k]


N = _Numbers()


def slider_height(k, j):
    """the height of the slider's position j (0..steps): top * j / steps"""
    return N[k]['top'] * j / float(N[k]['steps'])


# ======================================================================================================= the view
def view(k, el=B.EYE_LOW):
    """the view of slides 4 and 5: the window's right end stands where the gauge's strip begins and its middle
    VIEW_DOWN points lower than in slide 3. The three windows are equally wide, so the middle is (446, 310) for all."""
    X0, X1, _, _ = B.F[k]['window']
    return B.View(k, el, (int(round(GAUGE_LEFT - (X1 - X0) * B.F[k]['pxu'] / 2.0)), B.F[k]['mid3'][1] + VIEW_DOWN))


# ====================================================================================================== the gauge
def gauge(img, k, h, strong=1.0):
    """the drawn height gauge near the frame's right edge: an upright track from height 0 (below) to M.N[k]['top']
    (above), filled up to the knob, the knob at h, five short marks, the word "height" above it"""
    if strong <= 0: return
    ov = B._layer(img); d = ImageDraw.Draw(ov); x = GAUGE_X * SS; y0, y1 = GAUGE_TOP * SS, GAUGE_BOTTOM * SS
    yk = y1 - (y1 - y0) * min(1.0, max(0.0, h / N[k]['top'])); w = 3.2 * SS
    d.rounded_rectangle((x - w, y0 - w, x + w, y1 + w), radius=w, fill=(222, 225, 229, 255))
    d.rounded_rectangle((x - w, yk, x + w, y1 + w), radius=w, fill=B.GREY + (255,))
    for f in (0.0, 0.25, 0.5, 0.75, 1.0):
        y = y1 - (y1 - y0) * f; d.line([(x - 15 * SS, y), (x - 8 * SS, y)], fill=(170, 174, 180, 255), width=int(1.4 * SS))
    r = 10.5 * SS
    d.ellipse((x - r, yk - r, x + r, yk + r), fill=B.WHITE + (255,), outline=B.INK + (255,), width=int(2.6 * SS))
    fnt = B.font(24 * SS, False); tw = d.textlength(GAUGE_WORD, font=fnt)
    d.text((x - tw / 2.0, y0 - 46 * SS), GAUGE_WORD, fill=B.INK + (255,), font=fnt)
    B._put(img, ov, strong)


_draw_gauge = gauge


# ====================================================================================== the picture of one point
def sphere(img, v, z0, h, strong=1.0):
    """the see-through sphere of size h round the flat place z0: base's ball at strength M.SEE, nothing under the plate"""
    B.ball(img, v, z0, h, SEE * strong, 0.0)


def point_dot(img, v, z, up, kept=True, strong=1.0):
    """the point in space as base draws it (a white dot), its rim ink when it is kept and red when it is discarded"""
    if strong <= 0: return
    x, y = v.at(z, up); r = B.R_POINT * SS; ov = B._layer(img)
    ImageDraw.Draw(ov).ellipse((x - r, y - r, x + r, y + r), fill=B.WHITE + (255,), outline=(B.INK if kept else RED) + (255,), width=int(2.4 * SS))
    B._put(img, ov, strong)


def point_parts(img, v, k, h, strong=1.0, judged=True):
    """what stands on the plate in the picture of one point at height h over the fractal's spot: the see-through
    sphere, the circle's rim, the dashed line, the spot, the point. judged=False: the point's rim stays ink also
    when the point is discarded. At h = 0: the spot, and the point's dot lying on it."""
    z0 = B.F[k]['spot']; h = max(0.0, float(h))
    sphere(img, v, z0, h, strong)
    rim(img, v, z0, h, strong)
    B.line_down(img, v, z0, h, strong=strong, ink=LINE_INK, trim=(B.R_POINT, B.R_SPOT))
    B.spot(img, v, z0, strong)
    point_dot(img, v, z0, h, kept=(not judged) or is_kept(k, z0, h), strong=strong)


def point_picture(img, v, k, h, labels=(), gauge=True, judged=True):
    """the whole picture of one point at height h over the fractal's spot: plate, see-through sphere, rim, dashed
    line, spot, point (its rim red when it is discarded), labels, gauge.
    labels: any of 'verdict' ("kept" / "discarded" at the point), 'stays', 'flies' (at the rim); a list of names,
    or {name: strength} to let a label come in. gauge=False leaves the gauge out. judged: see point_parts."""
    B.plate(img, v)
    point_parts(img, v, k, h, 1.0, judged)
    for name, s in (labels.items() if isinstance(labels, dict) else [(n, 1.0) for n in labels]): named(img, v, k, h, name, s)
    if gauge: _draw_gauge(img, k, h)
    return img


# ===================================================================================================== the labels
_places = {}
_frees = {}


def _text_wide(text):
    return B.font(24 * SS, False).getlength(text) / float(SS)


def _free(k, v, h):
    """where a label's words may stand in the picture of the point at height h (finished points, [down, across]):
    the frame is white there and for LABEL_ROOM points around, and it is not the gauge's strip"""
    key = (k, round(v.el, 4), v.mid, round(float(h), 9))
    if key in _frees: return _frees[key]
    img = B.frame(); B.plate(img, v); point_parts(img, v, k, h)
    busy = (np.asarray(B.finish(img)) < 250).any(axis=2); busy[:, GAUGE_LEFT - GAUGE_ROOM + LABEL_ROOM:] = True
    free = ~ndi.binary_dilation(busy, structure=ndi.generate_binary_structure(2, 2), iterations=LABEL_ROOM)
    if len(_frees) > 6: _frees.pop(next(iter(_frees)))
    _frees[key] = free; return free


def _boxes(free, tw, taken=()):
    """for every place tried as a label's line end: may the words (tw wide) stand to its right ('l': they begin
    there), may they stand to its left ('r')? -> (xs, ys, ok_l, ok_r). taken: boxes (x0, y0, x1, y1) of other labels."""
    H, W = free.shape; busy = ~free
    for x0, y0, x1, y1 in taken:
        busy = busy.copy(); busy[max(0, int(y0) - LABEL_ROOM):int(y1) + LABEL_ROOM + 1, max(0, int(x0) - LABEL_ROOM):int(x1) + LABEL_ROOM + 1] = True
    I = np.zeros((H + 1, W + 1), np.int32); I[1:, 1:] = busy.cumsum(0).cumsum(1)
    xs = np.arange(0, W, LABEL_STEP); ys = np.arange(0, H, LABEL_STEP); out = []
    y0 = ys - 15; y1 = ys + 16; oky = (y0 >= LABEL_EDGE) & (y1 <= H - LABEL_EDGE)
    for a, b in ((2, 10 + tw), (-10 - tw, -2)):                       # base's label: the words begin 6 points from the line's end, 4 points of white round them
        x0 = np.floor(xs + a).astype(int); x1 = np.ceil(xs + b).astype(int) + 1; okx = (x0 >= LABEL_EDGE) & (x1 <= W - LABEL_EDGE)
        X0, X1, Y0, Y1 = np.clip(x0, 0, W), np.clip(x1, 0, W), np.clip(y0, 0, H), np.clip(y1, 0, H)
        s = I[np.ix_(Y1, X1)] - I[np.ix_(Y0, X1)] - I[np.ix_(Y1, X0)] + I[np.ix_(Y0, X0)]
        out.append((s == 0) & oky[:, None] & okx[None, :])
    return xs, ys, out[0], out[1]


def _box(to, side, tw):
    """the box of a label's words (finished points) for its line end and side"""
    return (to[0] + 2, to[1] - 15, to[0] + 10 + tw, to[1] + 15) if side == 'l' else (to[0] - 10 - tw, to[1] - 15, to[0] - 2, to[1] + 15)


def _search(free, tw, anchors, taken=(), through=None):
    """the shortest label line from one of the anchors (finished points, [n, 2]) to a place where the words have
    white ground; the words stand on the side away from the line. through(x, y): places a line should not cross
    (each stretch that does counts THROUGH times more). -> (number of the anchor, (x, y) of the line's end, side)"""
    xs, ys, ok_l, ok_r = _boxes(free, tw, taken); cx, cy = np.meshgrid(xs.astype(np.float32), ys.astype(np.float32))
    cx, cy = cx.ravel(), cy.ravel(); ok_l, ok_r = ok_l.ravel(), ok_r.ravel(); some = ok_l | ok_r
    cx, cy, ok_l, ok_r = cx[some], cy[some], ok_l[some], ok_r[some]
    if not len(cx): return None
    A = np.asarray(anchors, np.float32).reshape(-1, 2); ax, ay = A[:, 0][None, :], A[:, 1][None, :]
    d = np.hypot(cx[:, None] - ax, cy[:, None] - ay)
    ok = np.where(cx[:, None] > ax, ok_l[:, None], ok_r[:, None]) & (d >= LINE_LEAST)
    cost = np.where(ok, d, np.inf).ravel()
    if not np.isfinite(cost).any(): return None
    if through is not None:                                           # the best few thousand lines, looked at along their length
        few = np.argpartition(cost, min(6000, len(cost) - 1))[:6000]; few = few[np.isfinite(cost[few])]
        ci, ai = np.unravel_index(few, d.shape); t = np.linspace(0.08, 1.0, 24)[None, :]
        px = A[ai, 0][:, None] + t * (cx[ci] - A[ai, 0])[:, None]; py = A[ai, 1][:, None] + t * (cy[ci] - A[ai, 1])[:, None]
        total = cost[few] * (1.0 + THROUGH * through(px, py).mean(axis=1)); best = int(few[int(np.argmin(total))])
    else: best = int(np.argmin(cost))
    ci, ai = np.unravel_index(best, d.shape)
    return int(ai), (float(cx[ci]), float(cy[ci])), ('l' if cx[ci] > A[ai, 0] else 'r')


def _fin(p): return (p[0] / float(SS), p[1] / float(SS))


def _verdict_place(k, v):
    """where the words "kept" / "discarded" stand: at ONE place for every height (so they do not hop while the
    point moves): the white ground nearest to the point at its highest (M.N[k]['top']), clear of the biggest sphere"""
    key = (k, round(v.el, 4), v.mid, 'verdict')
    if key not in _places:
        z0 = B.F[k]['spot']; top = N[k]['top']; tw = max(_text_wide(TEXTS['kept']), _text_wide(TEXTS['discarded']))
        got = _search(_free(k, v, top), tw, [_fin(v.at(z0, top))])
        _places[key] = None if got is None else (got[1], got[2], _box(got[1], got[2], tw))
    return _places[key]


def label_place(k, v, h, name):
    """where the label `name` ('verdict', 'stays', 'flies') stands in the picture of the point at height h:
    -> None when there is nothing to name, or {'text', 'frm', 'to', 'side'} with frm and to in DRAWN points, ready
    for B.label(img, frm, to, text, side).
    'verdict': the words at one place for every height, the line from the point's dot.
    'stays' / 'flies': the line starts in the middle half of a dark / red stretch of the rim (the longest stretch
    of that colour, or one at least half as long) and is the shortest that reaches white ground, a stretch of it
    that crosses the sphere counted THROUGH times more. The words never lie on another label's."""
    z0 = B.F[k]['spot']; h = max(0.0, float(h))
    if name == 'verdict':
        got = _verdict_place(k, v)
        if got is None: return None
        to, side, _ = got; p = _fin(v.at(z0, h)); L = math.hypot(to[0] - p[0], to[1] - p[1]) or 1.0
        frm = (p[0] + (to[0] - p[0]) / L * B.R_POINT, p[1] + (to[1] - p[1]) / L * B.R_POINT)
        return {'text': TEXTS['kept' if is_kept(k, z0, h) else 'discarded'], 'frm': (frm[0] * SS, frm[1] * SS), 'to': (to[0] * SS, to[1] * SS), 'side': side}
    key = (k, round(v.el, 4), v.mid, round(h, 9), name)
    if key in _places: return _places[key]
    out = None; want = (name == 'stays'); z, stays = rim_parts(k, z0, h); n = len(z)
    if h > 0 and (stays == want).any():
        x, y = v.xy(z); x, y = x / SS, y / SS; step = np.hypot(np.diff(np.append(x, x[0])), np.diff(np.append(y, y[0])))
        mine = (stays == want)
        if mine.all(): cand = np.arange(n)                            # the whole rim is of the wanted kind: any place of it
        else:
            first = int(np.flatnonzero(mine & ~np.roll(mine, 1))[0]); i = first; runs = []
            while i < first + n:                                      # every stretch of the wanted kind, round the rim
                if not mine[i % n]: i += 1; continue
                j = i
                while j + 1 < first + n and mine[(j + 1) % n]: j += 1
                run = np.arange(i, j + 1) % n; runs.append((run, np.cumsum(step[run]))); i = j + 1
            longest = max(float(along[-1]) for _, along in runs)
            cand = np.concatenate([run[(along >= RUN_MIDDLE[0] * along[-1]) & (along <= RUN_MIDDLE[1] * along[-1])]
                                   for run, along in runs if along[-1] >= RUN_SHARE * longest])
        cand = cand[::max(1, len(cand) // 72)]
        cx, cy = _fin(v.at(z0)); R = h * v.pxu; s = v.sin
        def through(px, py):                                          # the sphere's picture: inside its outline and not below the front half of the circle
            dx, dy = px - cx, py - cy
            return (dx * dx + dy * dy < R * R) & ((dy <= 0) | ((dx / R) ** 2 + (dy / (R * s)) ** 2 < 1))
        taken = [got[2] for got in [_verdict_place(k, v)] if got is not None]
        if name == 'flies':
            other = label_place(k, v, h, 'stays')
            if other is not None: taken.append(_box(_fin(other['to']), other['side'], _text_wide(other['text'])))
        tw = _text_wide(TEXTS[name]); got = _search(_free(k, v, h), tw, np.stack([x[cand], y[cand]], axis=1), taken, through)
        if got is not None:
            a, to, side = got
            out = {'text': TEXTS[name], 'frm': (float(x[cand[a]]) * SS, float(y[cand[a]]) * SS), 'to': (to[0] * SS, to[1] * SS), 'side': side}
    if len(_places) > 64: _places.pop(next(iter(_places)))
    _places[key] = out; return out


def named(img, v, k, h, name, strong=1.0):
    """one label of the point's picture at height h by its name: 'verdict', 'stays' or 'flies' (see label_place)"""
    if strong <= 0: return
    L = label_place(k, v, h, name)
    if L is not None: B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)


def white_place(img, anchors, text, taken=(), gauge=True):
    """for a label of a slide's own: where the words `text` have white ground in the frame AS IT IS DRAWN SO FAR,
    by the rule of the labels above: the shortest line (at least LINE_LEAST points) from one of the anchors to a
    place where the words and LABEL_ROOM points round them are white, inside the frame, the words on the side away
    from the line. anchors: one (x, y) or a list of them, DRAWN points (as v.at gives them). taken: labels found
    before (what this function or label_place gave), whose words these must not touch. gauge=True keeps the gauge's
    strip free as well. -> None, or {'text', 'frm', 'to', 'side', 'anchor'} ready for
    B.label(img, L['frm'], L['to'], L['text'], L['side']); 'anchor' is the number of the anchor taken.
    Find a label's place once, on the frame in which it is first whole, and keep it: do not find it anew per frame."""
    A = np.asarray(anchors, float).reshape(-1, 2) / float(SS)
    busy = (np.asarray(B.finish(img)) < 250).any(axis=2)
    if gauge: busy[:, GAUGE_LEFT - GAUGE_ROOM + LABEL_ROOM:] = True
    free = ~ndi.binary_dilation(busy, structure=ndi.generate_binary_structure(2, 2), iterations=LABEL_ROOM)
    boxes = [_box(_fin(L['to']), L['side'], _text_wide(L['text'])) for L in taken if L is not None]
    got = _search(free, _text_wide(text), A, boxes)
    if got is None: return None
    a, to, side = got
    return {'text': text, 'frm': (float(A[a, 0]) * SS, float(A[a, 1]) * SS), 'to': (to[0] * SS, to[1] * SS), 'side': side, 'anchor': a}


# ============================================================================== the plate under, the lifted sheets
def faint_plate(img, v, strong=1.0):
    """base's plate at 0.42: the plate under the lifted sheets"""
    B.plate(img, v, FAINT_PLATE * strong)


_tiles = {}


def _tile(k, el, h):
    """the kept part at height h (None: the whole flat fractal) as it lies under the eye, for the shown part of the
    plate: how much of it is there at every place, and where the thin line round it runs (two grey pictures of the
    tilted window's size); None when nothing is kept. Parts smaller than SPECK are left out."""
    key = (k, round(el, 3), None if h is None else round(float(h), 7))
    if key in _tiles:
        _tiles[key] = _tiles.pop(key); return _tiles[key]              # the one used last is thrown away last
    C = B._crop(k); top = B._plate_at(k, el)[0]; PW, TP = top.size
    keep = np.asarray(C['ins']) > 0
    if h is not None: keep = keep & (edge(k)[C['iy0']:C['iy0'] + C['PH'], C['ix0']:C['ix0'] + C['PW']] >= h)
    part, _ = ndi.label(keep); keep = keep & (np.bincount(part.ravel())[part] >= SPECK)
    out = None
    if keep.any():
        soft = Image.fromarray((keep * 255).astype(np.uint8))
        if TP != C['PH']: soft = soft.resize((PW, TP), Image.LANCZOS)
        soft = np.asarray(soft); ramp = C['ramp'][None, :]; hard = soft > 127
        line = hard & ~ndi.binary_erosion(np.pad(hard, 1, mode='edge'), iterations=LINE_ROUND)[1:-1, 1:-1]
        out = ((soft * ramp).astype(np.uint8), (line * (255.0 * LINE_INK) * ramp).astype(np.uint8))
    if len(_tiles) > 16: _tiles.pop(next(iter(_tiles)))
    _tiles[key] = out; return out


def _lay_sheet(img, v, tile, up, strong, face, under):
    """a tile laid into the frame `up` units above the plate: its dark underside, its coloured face, its thin line"""
    if tile is None or strong <= 0: return
    top, _, dark = B._plate_at(v.k, v.el); PW, TP = top.size
    mask, line = (Image.fromarray(a) for a in tile)
    if strong < 1: mask = mask.point(lambda a: int(a * strong)); line = line.point(lambda a: int(a * strong))
    x = int(round(v.corner()[0])); y = int(round(v.mid[1] * SS - TP / 2.0)) - int(round(up * v.u * v.cos))
    thick = int(round(B.THICK * SS * v.cos / math.cos(math.radians(B.EYE_LOW))))
    if under and thick > 0: img.paste(dark, (x, y + thick), mask)
    if face: img.paste(top, (x, y), mask)
    img.paste(Image.new('RGB', (PW, TP), B.INK), (x, y), line)


def sheet(img, v, k, h, strong=1.0, under=True):
    """the kept part at height h (the places whose edge distance is not less than h), lifted to its height and drawn
    like the plate: bulb colours, the thin dark underside, a thin ink line round it. It stands straight above its
    own places. Parts smaller than a speck are left out. Above M.N[k]['peak'] nothing is drawn.
    under=False leaves the dark underside out (the sheet as the flat upper side of something that stands under it)."""
    _lay_sheet(img, v, _tile(k, v.el, max(0.0, float(h))), max(0.0, float(h)), strong, True, under)


def outline(img, v, k, strong=1.0):
    """a thin ink line round the whole flat fractal on the plate (round every part that is not a speck)"""
    _lay_sheet(img, v, _tile(k, v.el, None), 0.0, strong, False, False)


# ==================================================================================== trial pictures and checks
WORK = os.path.join(HERE, 'morework')


def _sheet_of(frames, cols, path, gap=6):
    W, H = frames[0].size; rows = (len(frames) + cols - 1) // cols
    out = Image.new('RGB', (cols * W + (cols + 1) * gap, rows * H + (rows + 1) * gap), (150, 154, 160))
    for i, f in enumerate(frames): out.paste(f, (gap + (i % cols) * (W + gap), gap + (i // cols) * (H + gap)))
    out.save(path); return path


def _close(img, box, times=2):
    """the part box = (x0, y0, x1, y1) (finished points) of a frame as it is DRAWN, enlarged `times`"""
    c = img.convert('RGB').crop(tuple(int(b * SS) for b in box))
    return c if times == 1 else c.resize((c.size[0] * times, c.size[1] * times), Image.NEAREST)


def _rim_against_plate(k, v, h):
    """along the rim of the spot's circle at height h: how many of its places are drawn in a colour that does not
    fit the plate under them (ink on white ground, red on a bulb), and the longest run of such places in drawn points"""
    z0 = B.F[k]['spot']; z, stays = rim_parts(k, z0, h); C = B._crop(k); TP = B._plate_at(k, v.el)[0].size[1]
    on = np.asarray(C['ins'].resize((C['PW'], TP), Image.LANCZOS)) > 127
    x, y = v.xy(z); px = np.round(x - int(round(v.corner()[0]))).astype(int); py = np.round(y - int(round(v.mid[1] * SS - TP / 2.0))).astype(int)
    inwin = (px >= 0) & (py >= 0) & (px < C['PW']) & (py < TP)
    plate_there = np.zeros(len(z), bool); plate_there[inwin] = on[py[inwin], px[inwin]]
    wrong = (plate_there != stays); run = best = 0
    for w in np.concatenate([wrong, wrong]):
        run = run + 1 if w else 0; best = max(best, run)
    best = min(best, len(z)); gap = 2 * math.pi * h * v.u / len(z)
    return int(wrong.sum()), len(z), best * gap, int((~stays).sum())


def trial(k, say):
    row = B.F[k]; z0 = row['spot']; t0 = time.time(); D = edge(k); n = N[k]; v = view(k); name = row['name']; S = B.shape(k)
    say('==== %d %s' % (k, name))
    say('   M.N: E %.5f | low %.5f | high %.5f | top %.5f | steps %d | last %d | peak %.5f at (%.4f, %.4f) | five %s'
        % (n['E'], n['low'], n['high'], n['top'], n['steps'], n['last'], n['peak'], n['peak_at'].real, n['peak_at'].imag, ' '.join('%.5f' % f for f in n['five'])))
    say('   the grid %d x %d places, one place 1/%.1f unit; edge distance and numbers ready after %.2f s' % (D.shape[1], D.shape[0], 1 / S['step'], time.time() - t0))
    say('   view: the window\'s middle at (%d, %d); points to a unit %.2f; a unit of height is %.1f points on the picture' % (v.mid[0], v.mid[1], v.pxu, v.pxu * v.cos))
    gx, gy = grid_place(k, z0)
    say('   the spot (%.2f, %.2f): edge distance %.5f exactly, %.5f at the nearest grid place; peak place in the fading end: %s'
        % (z0.real, z0.imag, n['E'], D[int(np.round(gy)), int(np.round(gx))], 'no' if B._crop(k)['ramp'][int(np.round(grid_place(k, n['peak_at'])[0])) - B._crop(k)['ix0']] >= 1 else 'YES'))

    # ---- the verdict at the slider's positions, and where it changes
    verdicts = [is_kept(k, z0, slider_height(k, j)) for j in range(n['steps'] + 1)]
    by_edge = [slider_height(k, j) <= n['E'] for j in range(n['steps'] + 1)]
    say('   slider: kept at the positions %s; by the edge distance %s; the two agree: %s; kept positions are 0..last without a gap: %s'
        % (''.join('K' if b else '-' for b in verdicts), ''.join('K' if b else '-' for b in by_edge), verdicts == by_edge, verdicts == [j <= n['last'] for j in range(n['steps'] + 1)]))
    say('   slider: position %d is %.5f high (%.3f E), position %d is %.5f (%.3f E); share of the rim that stays there: %.4f and %.4f'
        % (n['last'], slider_height(k, n['last']), slider_height(k, n['last']) / n['E'], n['last'] + 1, slider_height(k, n['last'] + 1), slider_height(k, n['last'] + 1) / n['E'],
           share(k, z0, slider_height(k, n['last'])), share(k, z0, slider_height(k, n['last'] + 1))))
    hs = n['E'] * np.linspace(0.97, 1.03, 601); kp = np.array([is_kept(k, z0, h) for h in hs])
    say('   601 heights from 0.97 E to 1.03 E: the highest that is kept %.5f, the lowest that is discarded %.5f (E = %.5f, one grid place = %.5f); kept after a discarded one: %d'
        % (hs[kp].max(), hs[~kp].min(), n['E'], S['step'], int((kp[1:] & ~kp[:-1]).sum())))
    say('   low is kept: %s (share %.4f) | high is discarded: %s (share %.4f) | top: share %.4f'
        % (is_kept(k, z0, n['low']), share(k, z0, n['low']), not is_kept(k, z0, n['high']), share(k, z0, n['high']), share(k, z0, n['top'])))

    # ---- the picture of one point at five heights
    heights = (('0', 0.0), ('low', n['low']), ('edge', n['E']), ('next', slider_height(k, n['last'] + 1)), ('high', n['high']), ('top', n['top']))
    frames = []; times = []; fits = True
    for tag, h in heights:
        t = time.time(); img = B.frame(); point_picture(img, v, k, h, labels=('verdict', 'stays', 'flies'))
        out = B.finish(img, os.path.join(WORK, 'point_%d_%s.png' % (k, tag))); times.append(time.time() - t); frames.append(out)
        x, y = _fin(v.at(z0)); R = h * v.pxu
        if tag in ('high', 'top'):
            _close(img, (max(0, x - R - 40), max(0, y - R - 60), min(960, x + R + 60), min(600, y + R * v.sin + 60)), 1).save(os.path.join(WORK, 'point_%d_%s_close.png' % (k, tag)))
        if tag == 'low':
            _close(img, (x - 110, y - 110, x + 110, y + 70), 2).save(os.path.join(WORK, 'point_%d_low_close.png' % k))
        boxes = []
        for nm in ('verdict', 'stays', 'flies'):
            L = label_place(k, v, h, nm)
            if L is None: boxes.append('%s: none' % nm); continue
            bx = _box(_fin(L['to']), L['side'], _text_wide(L['text'])); ln = math.hypot(L['to'][0] - L['frm'][0], L['to'][1] - L['frm'][1]) / SS
            inside = bx[0] >= 0 and bx[1] >= 0 and bx[2] <= 960 and bx[3] <= 600
            fits &= inside and bx[2] <= GAUGE_LEFT - GAUGE_ROOM
            boxes.append('%s "%s" words %.0f..%.0f across, %.0f..%.0f down, line %.0f long%s%s' % (nm, L['text'], bx[0], bx[2], bx[1], bx[3], ln, '' if inside else ' OUT OF THE FRAME', '' if bx[2] <= GAUGE_LEFT - GAUGE_ROOM else ' IN THE GAUGE'))
        fits &= (x - R >= 0) and (x + R <= GAUGE_LEFT) and (y - R >= 0) and (y + R * v.sin <= 600)
        say('   point at %-4s h %.5f: sphere %.0f..%.0f across, upper end %.0f, the rim\'s lower end %.0f (frame 960 x 600, gauge from %d) | %s'
            % (tag, h, x - R, x + R, y - R, y + R * v.sin, GAUGE_LEFT, ' | '.join(boxes)))
    _sheet_of(frames, 3, os.path.join(WORK, 'point_%d.png' % k))
    a = B.frame(); B.plate(a, v); b = B.frame(); point_picture(b, v, k, n['top'], labels=('verdict', 'stays', 'flies'), gauge=False)
    ys, xs = np.nonzero((np.asarray(B.finish(a), int) != np.asarray(B.finish(b), int)).any(axis=2))
    say('   at top, what the point, its sphere, rim and three labels cover of the frame: %d..%d across, %d..%d down; the sphere at top and every label inside the frame and left of the gauge: %s'
        % (xs.min(), xs.max(), ys.min(), ys.max(), fits and xs.min() >= 4 and ys.min() >= 4 and xs.max() < GAUGE_LEFT and ys.max() <= 595))
    say('   one whole point picture with its labels, made smaller: %s s (the first of a height finds the labels\' places)' % ' '.join('%.2f' % t for t in times))
    t = time.time(); img = B.frame(); point_picture(img, v, k, n['top'], labels=('verdict', 'stays', 'flies')); B.finish(img); say('   the same picture at top once more: %.2f s' % (time.time() - t))

    # ---- the rim against the plate
    for tag in ('high', 'top'):
        wrong, count, run, red = _rim_against_plate(k, v, n[tag])
        say('   rim at %s: %d places, %d red; %d of them are drawn in a colour that does not fit the plate under them; the longest such run is %.2f drawn points' % (tag, count, red, wrong, run))
    img = B.frame(); B.plate(img, v); rim(img, v, z0, n['high'])
    z, stays = rim_parts(k, z0, n['high']); ch = np.flatnonzero(stays != np.roll(stays, 1)); crops = []
    if len(ch):
        x, y = v.xy(z); runs = np.diff(np.append(ch, ch[0] + len(z)))            # the changes that begin the longest stretches
        for i in ch[np.argsort(-runs)[:4]]:
            cx, cy = x[i] / SS, y[i] / SS; crops.append(_close(img, (cx - 40, cy - 30, cx + 40, cy + 30), 4))
        _sheet_of(crops, 2, os.path.join(WORK, 'rim_%d_close.png' % k))

    # ---- the sheets
    frames = []; times = []
    for h in n['five']:
        t = time.time(); img = B.frame(); faint_plate(img, v); sheet(img, v, k, h); times.append(time.time() - t); frames.append(B.finish(img))
    t = time.time(); img = B.frame(); faint_plate(img, v)
    for h in n['five']: sheet(img, v, k, h)
    stack_t = time.time() - t; pk = _fin(v.at(n['peak_at'], n['five'][-1])); B.finish(img, os.path.join(WORK, 'sheet_%d_stack.png' % k))
    _close(img, (max(0, pk[0] - 230), max(0, pk[1] - 120), min(960, pk[0] + 230), min(600, pk[1] + 200)), 1).save(os.path.join(WORK, 'sheet_%d_stack_close.png' % k))
    frames.append(B.finish(img)); _sheet_of(frames, 3, os.path.join(WORK, 'sheet_%d.png' % k))
    for i in (0, 2, 4): frames[i].save(os.path.join(WORK, 'sheet_%d_h%d.png' % (k, i + 1)))
    say('   a sheet the first time: %s s; the stack of five again: %.2f s' % (' '.join('%.2f' % t for t in times), stack_t))
    sizes = []
    for h in n['five']:
        m = kept(k, h); C = B._crop(k); mw = m[C['iy0']:C['iy0'] + C['PH'], C['ix0']:C['ix0'] + C['PW']]; part, cnt = ndi.label(mw)
        big = int((np.bincount(part.ravel())[1:] >= SPECK).sum()) if cnt else 0
        sizes.append('%.4f: %d parts, %d of them specks left out, %.0f square points' % (h, cnt, cnt - big, mw.sum() / float(SS * SS)))
    say('   kept in the window at the five heights (lifted %s points): %s' % (' '.join('%.0f' % (h * v.pxu * v.cos) for h in n['five']), ' | '.join(sizes)))

    # ---- a sheet at a very small height over the plate
    small = S['step'] / 4.0
    a = B.frame(); B.plate(a, v); b = B.frame(); B.plate(b, v); sheet(b, v, k, small)
    A = np.asarray(a.convert('RGB'), int); Bm = np.asarray(b.convert('RGB'), int); diff = np.abs(A - Bm).max(axis=2) > 0
    mask, line = _tile(k, v.el, small); x = int(round(v.corner()[0])); y = int(round(v.mid[1] * SS - mask.shape[0] / 2.0)) - int(round(small * v.u * v.cos))
    on_line = np.zeros(diff.shape, bool); on_line[y:y + line.shape[0], x:x + line.shape[1]] = line > 0
    near_line = ndi.binary_dilation(on_line, iterations=2); much = np.abs(A - Bm).max(axis=2) > 40
    part, cnt = ndi.label(much & ~near_line); biggest = int(np.bincount(part.ravel())[1:].max()) if cnt else 0
    say('   sheet at height %.6f (a quarter of a grid place) laid over the plate: lifted %d drawn points; %d drawn points change, %d of them by more than 40 of 255 and farther than 2 from the sheet\'s thin line, the biggest patch of those %d drawn points'
        % (small, int(round(small * v.u * v.cos)), int(diff.sum()), int((much & ~near_line).sum()), biggest))
    c = B.frame(); faint_plate(c, v); sheet(c, v, k, small); pk = _fin(v.at(n['peak_at']))
    box = (max(0, pk[0] - 150), max(0, pk[1] - 150), min(960, pk[0] + 150), min(600, pk[1] + 150))
    _sheet_of([_close(a, box, 2), _close(b, box, 2), _close(c, box, 2)], 3, os.path.join(WORK, 'sheet_%d_small_close.png' % k))
    B.finish(c, os.path.join(WORK, 'sheet_%d_small.png' % k))

    # ---- the outline
    t = time.time(); img = B.frame(); B.plate(img, v); outline(img, v, k); ot = time.time() - t
    B.finish(img, os.path.join(WORK, 'outline_%d.png' % k)); _close(img, box, 2).save(os.path.join(WORK, 'outline_%d_close.png' % k))

    # ---- the time of each piece, once more with everything known
    marks = []; img = B.frame(); h = n['top']
    for nm, fn in (('plate', lambda: B.plate(img, v)), ('sphere', lambda: sphere(img, v, z0, h)), ('rim', lambda: rim(img, v, z0, h)),
                   ('point_dot', lambda: point_dot(img, v, z0, h, False)), ('gauge', lambda: gauge(img, k, h)), ('named', lambda: named(img, v, k, h, 'flies')),
                   ('point_picture', lambda: point_picture(img, v, k, h, labels=('verdict', 'stays', 'flies'))), ('faint_plate', lambda: faint_plate(img, v)),
                   ('sheet', lambda: sheet(img, v, k, n['five'][1])), ('sheet at a new height', lambda: sheet(img, v, k, n['five'][1] * 1.01)),
                   ('outline', lambda: outline(img, v, k)), ('white_place', lambda: white_place(img, v.at(n['peak_at']), 'the last that is kept')),
                   ('share', lambda: share(k, z0, h)), ('is_kept', lambda: is_kept(k, z0, h)),
                   ('edge_at', lambda: edge_at(k, z0)), ('kept', lambda: kept(k, n['five'][0])), ('finish', lambda: B.finish(img))):
        t = time.time(); fn(); marks.append('%s %.0f' % (nm, 1000 * (time.time() - t)))
    say('   one call of each piece, thousandths of a second: ' + ', '.join(marks) + ' (the outline the first time: %.0f)' % (1000 * ot))


def trial_gauge(say):
    """morework\\gauge.png: the gauge of each fractal at the heights 0, low, E, high, top, enlarged"""
    tiles = []; fnt = B.font(24 * SS, False); tw = fnt.getlength(GAUGE_WORD) / SS
    for k in B.K_ALL:
        for tag in (0.0, N[k]['low'], N[k]['E'], N[k]['high'], N[k]['top']):
            img = B.frame(); B.plate(img, view(k)); gauge(img, k, tag); tiles.append(_close(img, (GAUGE_LEFT - 30, 150, 960, 490), 1))
    _sheet_of(tiles, 5, os.path.join(WORK, 'gauge.png'))
    say('gauge: track at %d across, from %d (top) down to %d (height 0); the word "%s" %.1f points wide, %.1f..%.1f across; the knob %.1f..%.1f across'
        % (GAUGE_X, GAUGE_TOP, GAUGE_BOTTOM, GAUGE_WORD, tw, GAUGE_X - tw / 2, GAUGE_X + tw / 2, GAUGE_X - 10.5, GAUGE_X + 10.5))


if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True); lines = []
    def say(s):
        print(s, flush=True); lines.append(s)
    ks = [int(a) for a in sys.argv[1:] if not a.startswith('--')] or list(B.K_ALL)
    say('RED %s, SEE %.2f; low %.2f E, high %.2f E, top %.2f E; %d steps; five heights: peak times %s' % (RED, SEE, LOW, HIGH, TOP, STEPS, FIVE))
    for k in ks: trial(k, say)
    trial_gauge(say)
    if ks == list(B.K_ALL):
        with open(os.path.join(WORK, 'more_check.txt'), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
