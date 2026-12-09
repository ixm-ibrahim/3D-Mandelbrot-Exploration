# -*- coding: utf-8 -*-
"""shape3d.py : this slide's own drawing: the kept points as a solid, the upright cut, the haze.

    import shape3d as D
    G = D.ground(k)                                   # the flat fractal with free ground round it, for fractal k
    D.lay(img, G, D.surface(G, 38.0))                 # the whole solid above the plate, seen from 38 degrees
    D.lay(img, G, D.surface(G, 38.0, cap=h))          # cut off level at the height h (a flat top)
    D.lay(img, G, D.surface(G, el, behind_cut=True))  # the front half taken away, any height of the eye from 38 to 0 ...
    D.cut_face(img, G, el, upper=1.0, lower=0.0)      # ... and the cut face (also the half under the plate)
    T, A = D.haze(k)                                  # the haze round the whole solid seen from 38 degrees (kept in cache\\)

The view is B.View(k, el, D.MID): one place of the window's middle for the whole slide and for the three fractals.

What the solid is. Over each spot of the flat fractal the shape is as high as the spot's edge distance (more.py:
M.edge) and the same shape lies under the plate. For every place of the frame the line of sight is followed from the
near side to the far side, and the first place is taken whose height above (or below) the plate is not more than the
edge distance of the spot under it.
  the half above the plate (surface)   found fast: seen from an eye above the plate, a place of the frame sees the
                                       first row of the grid, counted from the front, whose upper side stands at or
                                       above the line of sight
  any option (sure_way)                the rule itself, row by row; slow; used for the check and for both halves
Faces are shaded by the way they face (the light comes from the front left and above), each in the colour of the
bulb of the spot under it; a thin darker line runs round the outline and where a nearer part stands in front of a
farther one. Nothing is softened: the frame is drawn at twice the size and made smaller.

What the haze is. For every spot and height, the share of the circle that stays is the mean of the flat fractal's
shape (1 inside, 0 outside) over a thin ring of that radius; one fast convolution with a ring gives it for all
spots of one height. Space is gone through level by level from the plate upward (from this eye that is from the far
side to the near side); each level lays a thin veil in the softened, lightened colour of the bulb below over what
is there, as strong as HAZE_K x share ** HAZE_POWER asks, only in front of the solid's seen side.
"""
import os, sys, math, time, hashlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from scipy import fft as sfft

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import more as M

SS = B.SS
FW, FH = B.SIZE[0] * SS, B.SIZE[1] * SS      # the frame as it is drawn
EYE = B.EYE_LOW                      # the lowered eye, degrees above the plate
MID = (480, 345)                     # where the window's middle stands in every frame of this slide (finished points):
                                     # the frame's middle across, 45 points under slide 3's, the same for the three fractals
LIGHT = (-0.50, -0.87, 0.90)         # where the light comes from: the left, the front, above
SHADE = (0.50, 0.48)                 # a face is drawn at SHADE[0] + SHADE[1] * (how much it faces the light) of its colour
LINE_DARK = 0.38                     # how much darker the thin line round the outline is
GAP = 6                              # a nearer part stands in front of a farther one when this many rows between them are hidden
CUT_LINE = 1.6                       # the ink line round the cut face, finished points
CUT_SPECK = 3.2                      # a part of the cut face lower than this (finished points, twice the line) gets no line round it
PLANE_LINE = 1.4                     # the flat plane's line, finished points
PLANE_MARGIN = 22                    # the flat plane's line ends this far from the frame's left and right edge

PAD = 0.30                           # free ground laid behind and in front of the fractal's grid, units (room for the haze)
PAD_LEFT = 64                        # free columns laid to the left of it (more where the frame is wider than the grid)
H_TOP = 1.20                         # the greatest height the share is worked out for, units
HAZE_K = 12.0                        # how solid the haze is: a stretch of length 1 where the whole circle stays lets exp(-HAZE_K) through
HAZE_POWER = 4.0                     # the haze's strength falls as share ** HAZE_POWER
HAZE_TINT = 0.90                     # the haze's colour: the bulb colour made this much lighter towards white (1: the colour itself)
HAZE_SOFT = 0.03                     # the haze's colour is the colour of the spot below, softened over this many units
TOP_FADE = 70                        # the haze goes white over this many finished points under the frame's upper edge
FFT_WORKERS = 1                      # how many threads one fast convolution may use


def view(k, el=EYE):
    """the view of this slide for fractal k and a height of the eye"""
    return B.View(k, el, MID)


# --------------------------------------------------------------------------------- the flat fractal with free ground
class Ground:
    """the flat fractal of fractal k on base's grid with free places laid round it, and for every place:
    ins      is it in the flat fractal             d        its edge distance in units (M.edge; 0 outside)
    gx, gy   the direction in which the edge distance grows (to the right, to the back)
    num      the colour number of the bulb there (outside the fractal: of the nearest place of the fractal)
    ramp     for every column how much of the plate is there (1; going to 0 over the fading end; 0 beyond it)
    The shown part (base's window) is the rows r0..r1 and the columns c0..c1; row_mid is the row at depth 0, through
    the fractal's middle, running from left to right across the picture; col0 is the column under the frame's column 0."""
    def __init__(self, k):
        S = B.shape(k); A = S['inside']; C = B._crop(k); self.k = k; self.step = step = S['step']
        self.PW, self.PH = C['PW'], C['PH']; self.u = B.F[k]['pxu'] * SS
        self.xp = int(round(MID[0] * SS - self.PW / 2.0))                    # the frame column of the window's first column
        H, W = A.shape; pr = int(round(PAD / step))
        pl = max(PAD_LEFT, self.xp - C['ix0'] + 4)                            # the frame's whole width has ground under it
        pright = max(0, (FW - self.xp) - (W - C['ix0']) + 4)
        shp = (H + 2 * pr, W + pl + pright); inner = (slice(pr, pr + H), slice(pl, pl + W))
        self.ins = np.zeros(shp, bool); self.ins[inner] = A
        self.d = np.zeros(shp, np.float32); self.d[inner] = M.edge(k)
        edt, idx = ndi.distance_transform_edt(self.ins, return_indices=True)
        rr, cc = np.indices(shp, sparse=True); e = np.maximum(edt, 1e-9)
        self.gx = ((cc - idx[1]) / e).astype(np.float32); self.gy = (-(rr - idx[0]) / e).astype(np.float32)
        del edt, idx, e
        num = np.zeros(shp, np.uint8); num[inner] = S['num']
        near = ndi.distance_transform_edt(~self.ins, return_distances=False, return_indices=True)
        self.num = num[near[0], near[1]]; del near
        self.r0 = pr + C['iy0']; self.r1 = self.r0 + self.PH; self.c0 = pl + C['ix0']; self.c1 = self.c0 + self.PW
        self.row_mid = pr + int(round(S['y0'] / step))                        # depth 0
        self.col0 = self.c0 - self.xp
        self.ramp = np.zeros(shp[1], np.float32); self.ramp[:self.c0] = 1.0; self.ramp[self.c0:self.c1] = C['ramp']
        if 'l' in B.F[k]['fades']: self.ramp[:self.c0] = 0.0


_grounds = {}


def ground(k):
    if k not in _grounds: _grounds[k] = Ground(k)
    return _grounds[k]


class Geo:
    """where the rows of the window stand in the frame for a height of the eye: the middle of the window's row r
    (0: the back row) lies on the plate at the frame's height yp + (r + 0.5) * kk (drawn points, counted down from
    the frame's upper edge), and a unit of height is ucos drawn points. At the lowered eye this is to the point
    where base's plate and more's sheets are drawn (their tilted picture has a whole number of rows)."""
    def __init__(self, G, el):
        self.el = float(el); e = math.radians(self.el); self.sin, self.cos = math.sin(e), math.cos(e)
        if abs(self.el - EYE) < 1e-9:
            TP = max(1, int(round(G.PH * self.sin))); self.yp = float(int(round(MID[1] * SS - TP / 2.0)))
        else:
            TP = G.PH * self.sin; self.yp = MID[1] * SS - TP / 2.0
        self.kk = TP / float(G.PH); self.ucos = G.u * self.cos

    def on_plate(self, r):
        return self.yp + (np.asarray(r, np.float64) + 0.5) * self.kk

    def row_at(self, y, h=0.0):
        """the window's row (not whole) that the frame's height y sees on the level h units above the plate"""
        return (np.asarray(y, np.float64) + h * self.ucos - self.yp) / self.kk - 0.5


def plane_y(G, el):
    """where the flat plane meets the cut, as a height of the frame (drawn points)"""
    return float(Geo(G, el).on_plate(G.row_mid - G.r0))


# ------------------------------------------------------------------------------------------------------ the solid
def surface(G, el, cap=None, behind_cut=False):
    """the half of the shape above the plate as the eye el degrees above the plate sees it (el from EYE down to 0).
    cap: cut off level at this height (everything above is left out; the flat top is painted in the plain bulb
    colours). behind_cut: only what lies behind the upright plane through the fractal's middle (the cut face itself
    is drawn by cut_face). -> dict: 'rgb' [FH, PW, 3] the colours of the window's columns, 'seen' [FH, PW] where the
    solid is, 'high' [FH, PW] how high the seen place is (units; -1 where no solid is seen)."""
    g = Geo(G, el); r0, c0, c1, PW = G.r0, G.c0, G.c1, G.PW
    r_hi = G.row_mid if behind_cut else G.r1
    sl = (slice(r0, r_hi), slice(c0, c1)); n = r_hi - r0
    d = G.d[sl][::-1]                                                          # the front row first
    h = d if cap is None else np.minimum(d, np.float32(cap))
    on_plate = g.on_plate(np.arange(n)[::-1]).astype(np.float32)              # the frame height of each row on the plate
    V = h * np.float32(g.ucos) - on_plate[:, None]                             # minus the frame height of each row's upper side
    Mx = np.maximum.accumulate(V, axis=0)
    rows = np.arange(n, dtype=np.int32)[:, None]
    hold = np.maximum.accumulate(np.where(V >= Mx, rows, 0), axis=0)           # the row that stands highest in the frame so far
    tau = -(np.arange(FH, dtype=np.float32) + 0.5); J = np.empty((FH, PW), np.int32)
    for c in range(PW): J[:, c] = np.searchsorted(Mx[:, c], tau, side='left')  # the first row from the front that reaches the line of sight
    hit = J < n; j1 = np.minimum(J, n - 1); j0 = np.maximum(j1 - 1, 0); cc = np.arange(PW)[None, :]
    V0, V1 = V[j0, cc], V[j1, cc]
    f = np.where(J > 0, (tau[:, None] - V0) / np.maximum(V1 - V0, 1e-6), 1.0).clip(0, 1).astype(np.float32)   # how far between the two rows
    ins = G.ins[sl][::-1]
    seen = hit & ((ins[j0, cc] * (1 - f) + ins[j1, cc] * f) >= 0.5)
    if behind_cut: seen &= (J > 0)                                             # the first row behind the cut: the cut face stands there
    else: seen &= (J > 0) | ((-tau[:, None]) <= on_plate[0] + 0.5 * g.kk)
    hv = h[j0, cc] * (1 - f) + h[j1, cc] * f
    jn = np.where(f >= 0.5, j1, j0)
    gx = G.gx[sl][::-1][jn, cc]; gy = G.gy[sl][::-1][jn, cc]; num = G.num[sl][::-1][jn, cc]
    L = np.array(LIGHT, float); L = L / np.linalg.norm(L)
    lam = np.clip((-gx * L[0] - gy * L[1] + L[2]) / math.sqrt(2.0), 0, 1)       # every face rises at 45 degrees
    shade = (SHADE[0] + SHADE[1] * lam).astype(np.float32)
    if cap is not None: shade[seen & (hv >= cap - 0.25 * G.step)] = 1.0        # the flat top
    rgb = np.array(B.COLOURS, np.float32)[num] * shade[..., None]
    behind = seen & (J > 0) & ((j0 - hold[j0, cc]) >= GAP)                      # just above the upper edge of a nearer part
    line = seen & ~ndi.binary_erosion(seen, iterations=SS)
    for s in range(1, SS + 1): line[s:] |= behind[:-s] & seen[s:]
    rgb[line] *= (1 - LINE_DARK)
    rgb = 255 - (255 - rgb) * G.ramp[c0:c1][None, :, None]
    return {'rgb': rgb, 'seen': seen, 'high': np.where(seen, hv, np.float32(-1.0)).astype(np.float32)}


def lay(img, G, surf, strong=1.0):
    """lays a solid of surface() into the frame (the whole of it weaker by strong)"""
    if strong <= 0: return
    tile = np.dstack([np.clip(surf['rgb'], 0, 255), surf['seen'] * (255.0 * min(1.0, strong))]).astype(np.uint8)
    B._put_tile(img, Image.fromarray(tile, 'RGBA'), G.xp, 0)


def full(a, G, fill):
    """an array of the window's columns [FH, PW] laid into one of the frame's width [FH, FW]"""
    out = np.full((FH, FW) + a.shape[2:], fill, a.dtype); x0, x1 = max(0, G.xp), min(FW, G.xp + G.PW)
    out[:, x0:x1] = a[:, x0 - G.xp:x1 - G.xp]; return out


def sure_way(G, el, cols, cap=None, behind_cut=False, both=False):
    """the rule itself, for the window's columns `cols` (a list of numbers 0..PW-1): for every place of the frame and
    every row of the grid from near to far, how high the line of sight is there; the first row is taken where that
    height is not more than the edge distance of the spot under it (and not more than cap), above the plate, and
    below it too when both halves are asked for. With behind_cut the rows start at the cut. Slow.
    -> (row [FH, len(cols)]: the window's row that is seen, counted from the front row of what is looked at, -1 where
    nothing is seen; height [FH, len(cols)]: the height of the line of sight there, units)"""
    g = Geo(G, el); r_hi = G.row_mid + 1 if behind_cut else G.r1; n = r_hi - G.r0
    y = np.arange(FH, dtype=np.float64)[:, None] + 0.5; on_plate = g.on_plate(np.arange(n)[::-1])[None, :]
    up = (on_plate - y) / g.ucos                                               # [FH, n]: the height of the line of sight over each row
    row = np.full((FH, len(cols)), -1, np.int32); height = np.zeros((FH, len(cols)), np.float32)
    for a, c in enumerate(cols):
        d = G.d[G.r0:r_hi, G.c0 + c][::-1].astype(np.float64); inside = G.ins[G.r0:r_hi, G.c0 + c][::-1]
        top = d if cap is None else np.minimum(d, cap)
        ok = inside[None, :] & (up <= top[None, :] + 1e-9) & ((up >= -1e-9) if not both else (up >= -top[None, :] - 1e-9))
        first = np.argmax(ok, axis=1); has = ok[np.arange(FH), first]
        row[:, a] = np.where(has, first, -1); height[:, a] = np.where(has, up[np.arange(FH), first], 0.0)
    return row, height


# ---------------------------------------------------------------------------------------------------- the cut face
def cut_face(img, G, el, upper=1.0, lower=0.0):
    """the cut face: the upright cut through the fractal's middle, from left to right across the picture, filled in
    the bulb colours of the spots where the height is not more than the edge distance of the spot under it, a thin
    ink line round it. upper, lower: how much of the half above and of the half under the plate is there."""
    g = Geo(G, el); c0, c1 = G.c0, G.c1; yp = float(g.on_plate(G.row_mid - G.r0))
    hp = G.d[G.row_mid, c0:c1].astype(np.float32) * np.float32(g.ucos); num = G.num[G.row_mid, c0:c1]; ramp = G.ramp[c0:c1]
    rows = np.arange(FH, dtype=np.float32)[:, None] + 0.5
    cov = np.zeros((FH, G.PW), np.float32)
    if upper > 0: cov += upper * np.clip(hp[None, :] - (yp - rows) + 0.5, 0, 1) * np.clip(yp - rows + 0.5, 0, 1)
    if lower > 0: cov += lower * np.clip(hp[None, :] - (rows - yp) + 0.5, 0, 1) * np.clip(rows - yp + 0.5, 0, 1)
    cov *= (hp[None, :] > 0.5)
    col = np.array(B.COLOURS, np.float32)[num]; col = 255 - (255 - col) * ramp[:, None]
    tile = np.empty((FH, G.PW, 4), np.uint8); tile[..., :3] = col[None, :, :].astype(np.uint8); tile[..., 3] = (np.clip(cov, 0, 1) * 255).astype(np.uint8)
    B._put_tile(img, Image.fromarray(tile, 'RGBA'), G.xp, 0)
    # the thin ink line round it, going white with the fading end
    xs = G.xp + np.arange(G.PW) + 0.5; on = hp > 0.75
    ends = np.flatnonzero(np.diff(np.concatenate([[0], on.astype(np.int8), [0]])))
    fade = np.zeros((FH, FW), np.float32); x0, x1 = max(0, G.xp), min(FW, G.xp + G.PW); fade[:, x0:x1] = ramp[None, x0 - G.xp:x1 - G.xp]
    for sign, strong in ((-1, upper), (1, lower)):
        if strong <= 0: continue
        ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
        for s, e in zip(ends[::2], ends[1::2]):
            if e - s < 2 or float(hp[s:e].max()) < CUT_SPECK * SS: continue           # a speck: filled, no line round it
            pts =[(float(xs[max(s - 1, 0)]), yp)] + list(zip(xs[s:e].tolist(), (yp + sign * hp[s:e]).tolist())) + [(float(xs[min(e, G.PW - 1)]), yp)]
            dr.line(pts, fill=B.INK + (255,), width=int(CUT_LINE * SS), joint='curve')
            if sign < 0: dr.line([pts[0], pts[-1]], fill=B.INK + (255,), width=int(PLANE_LINE * SS))     # its foot on the flat plane
        ov.putalpha(Image.fromarray((np.asarray(ov.getchannel('A'), np.float32) * fade * min(1.0, strong)).astype(np.uint8)))
        img.alpha_composite(ov)


def plane_line(img, G, strong=1.0):
    """the flat plane as a thin ink line through the cut, seen from the side (the eye at 0 degrees)"""
    if strong <= 0: return
    y = plane_y(G, 0.0); ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).line([(PLANE_MARGIN * SS, y), (FW - PLANE_MARGIN * SS, y)], fill=B.INK + (255,), width=int(PLANE_LINE * SS))
    B._put(img, ov, strong)


# ------------------------------------------------------------------------------------------- the share and the haze
class Shares:
    """the share of the circle that stays, for every spot at once, one height at a time: the mean of the flat
    fractal's shape over a thin ring of that radius (a ring-shaped kernel, laid over every spot by one fast
    convolution). At height 0 it is the shape itself."""
    def __init__(self, G, h_top, workers=FFT_WORKERS):
        self.G = G; self.shape = G.ins.shape; mx = int(math.ceil(h_top / G.step)) + 4; self.workers = workers
        self.P = sfft.next_fast_len(self.shape[0] + mx, real=True); self.Q = sfft.next_fast_len(self.shape[1] + mx, real=True)
        big = np.zeros((self.P, self.Q), np.float32); big[:self.shape[0], :self.shape[1]] = G.ins
        self.FA = sfft.rfft2(big, workers=workers); self.K = np.zeros((self.P, self.Q), np.float32)

    def at(self, h):
        if h <= 0: return self.G.ins.astype(np.float32)
        r = h / self.G.step; mm = int(math.ceil(r)) + 2; g = np.arange(-mm, mm + 1, dtype=np.float32)
        w = np.clip(1 - np.abs(np.hypot(g[None, :], g[:, None]) - r), 0, 1); w /= w.sum()       # the ring: two places thick, weights adding up to 1
        ix = np.ix_(np.arange(-mm, mm + 1) % self.P, np.arange(-mm, mm + 1) % self.Q)
        self.K[ix] = w; FK = sfft.rfft2(self.K, workers=self.workers); self.K[ix] = 0
        s = sfft.irfft2(self.FA * FK, s=(self.P, self.Q), workers=self.workers)[:self.shape[0], :self.shape[1]]
        return np.clip(s, 0, 1)


def haze_step(k):
    """the heights the share is worked out for are this far apart: one finished point"""
    return 1.0 / B.F[k]['pxu']


def _haze_sig(k, high):
    return '|'.join([B._sig(k), repr(MID), repr(EYE), repr((PAD, H_TOP, HAZE_K, HAZE_POWER, HAZE_TINT, HAZE_SOFT)), repr(haze_step(k)),
                     hashlib.sha1(np.round(high * 2000).astype(np.int16).tobytes()).hexdigest()])


def haze_path(k): return os.path.join(B.CACHE, 'haze6_%d.npz' % k)


def work_out_haze(G, high, say=None):
    """the haze round the whole solid seen from the lowered eye. high: surface(G, EYE)['high'] laid into the frame's
    width. -> (T [FH, FW]: how much of what is behind the haze still shows, A [FH, FW, 3]: the haze's own colour
    as it adds up (the frame with all of the haze is T * frame + A), cut [heights, PW]: the share in the upright
    cut through the fractal's middle, one row per height from 0 up)"""
    k = G.k; g = Geo(G, EYE); dh = haze_step(k); n = int(round(H_TOP / dh)); t0 = time.time()
    sh = Shares(G, H_TOP); nrows = G.ins.shape[0]
    hazecol = 255 - (255 - np.array(B.COLOURS, np.float32)[G.num]) * HAZE_TINT
    soft = HAZE_SOFT / G.step
    hazecol = np.dstack([ndi.gaussian_filter(hazecol[..., i], soft) for i in range(3)]).astype(np.float32)
    cs = slice(G.col0, G.col0 + FW); ramp = G.ramp[cs][None, :]; path = dh / g.sin        # the stretch of the line of sight inside one level
    T = np.ones((FH, FW), np.float32); A = np.zeros((FH, FW, 3), np.float32)
    cut = np.zeros((n + 1, G.PW), np.float32); ys = np.arange(FH, dtype=np.float64) + 0.5
    for i in range(n + 1):
        h = i * dh; s_all = sh.at(h); cut[i] = s_all[G.row_mid, G.c0:G.c1]
        if i == 0: continue                                                    # at height 0 the share is the shape itself: the plate
        wr = g.row_at(ys, h) + G.r0; i0 = np.floor(wr).astype(int); fr = (wr - i0).astype(np.float32)
        ok = np.flatnonzero((i0 >= 0) & (i0 + 1 < nrows))
        if not len(ok): continue
        a_, b_ = int(ok[0]), int(ok[-1]) + 1; i0 = i0[a_:b_]; fr = fr[a_:b_, None]
        s = s_all[i0, cs] * (1 - fr) + s_all[i0 + 1, cs] * fr
        front = ramp * np.clip((h + dh / 2 - high[a_:b_]) / dh, 0, 1)          # only the part of the level in front of the solid's seen side
        s *= s; s *= s                                                         # share ** HAZE_POWER
        if HAZE_POWER != 4.0: s = s ** (HAZE_POWER / 4.0)
        a = (1 - np.exp(-HAZE_K * path * s)) * front
        if float(a.max()) < 1e-4: continue
        col = hazecol[np.clip(np.rint(wr[a_:b_]).astype(int), 0, nrows - 1), cs]
        keep = 1 - a
        T[a_:b_] *= keep; A[a_:b_] *= keep[..., None]; A[a_:b_] += a[..., None] * col
        if say and i % 60 == 0: say('   %s: the share at height %d of %d, %.0f s' % (B.F[k]['name'], i, n, time.time() - t0))
    return T, A, cut


_hazes = {}


def haze(k, say=None, fresh=False):
    """the haze round the whole solid of fractal k seen from the lowered eye: (T, A) as work_out_haze gives them,
    each as float32. Worked out once (the share at every height: minutes) and kept in cache\\haze6_<k>.npz; worked
    out again by itself when the fractal's row, the view, the haze's numbers or the solid's picture have changed."""
    if k in _hazes and not fresh: return _hazes[k]
    G = ground(k); high = full(surface(G, EYE)['high'], G, np.float32(-1.0)); sig = _haze_sig(k, high); path = haze_path(k); got = None
    if os.path.isfile(path) and not fresh:
        try:
            with np.load(path, allow_pickle=False) as Z:
                if str(Z['sig']) == sig: got = (Z['T'].astype(np.float32), Z['A'].astype(np.float32))
        except Exception: got = None
    if got is None:
        T, A, cut = work_out_haze(G, high, say)
        os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'haze6_%d.%d.part.npz' % (k, os.getpid()))
        np.savez_compressed(tmp, sig=sig, T=T.astype(np.float16), A=A.astype(np.float16), cut=(cut * 255).astype(np.uint8), step=haze_step(k)); os.replace(tmp, path)
        got = (T.astype(np.float16).astype(np.float32), A.astype(np.float16).astype(np.float32))       # as a second run reads them
    _hazes[k] = got; return got


def haze_is_kept(k):
    """is the haze of fractal k in cache\\ and does it fit the solid as it is drawn now?"""
    path = haze_path(k)
    if not os.path.isfile(path): return False
    G = ground(k); high = full(surface(G, EYE)['high'], G, np.float32(-1.0))
    try:
        with np.load(path, allow_pickle=False) as Z: return str(Z['sig']) == _haze_sig(k, high)
    except Exception: return False


def with_haze(rgb, T, A, strong=1.0):
    """the frame rgb [FH, FW, 3] (numbers 0..255) with the haze laid over it, `strong` of it (0 none, 1 all);
    the haze goes white under the frame's upper edge"""
    fade = (np.clip((np.arange(FH, dtype=np.float32) + 0.5) / float(TOP_FADE * SS), 0, 1) * np.float32(strong))[:, None, None]
    return rgb + fade * ((T[..., None] - 1) * rgb + A)
