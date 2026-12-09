# -*- coding: utf-8 -*-
"""carry.py : flat places carried through iteration after iteration of the 2D formula, and the see-through sphere
that rides on them. To go with base.py and more.py (one folder up).

    import carry as C
    O = C.Orbit(k, places)                       # where each flat place is after 0, 1, ... 5 iterations
    w, grown, there = O.at(('glide', 2, 0.4))    # 40 % of the straight way from 2 iterations to 3
    C.ball(img, view, k, z0, size, ('glide', 2, 0.4), strong=M.SEE)      # the sphere round z0 at that moment

A moment is one of
    ('moves', sq, mv)    inside the FIRST iteration played in two moves: first the square move (sq from 0 to 1 with
                         mv 0), then the move by c (mv from 0 to 1 with sq 1), as B.moved plays them
    ('glide', n, s)      on the straight way from where a place is after n iterations to where it is after n + 1,
                         the share s of the way done (0: after n iterations, 1: after n + 1)

How a sphere is carried. Every bit of the sphere's skin stands over a flat point p of the circle's disc, at the
height sqrt(size^2 - |p - z0|^2). The bit stays over its flat point while that point moves, and its height is
multiplied by how much the moves so far have stretched the plane at that point: one whole iteration stretches the
plane at the place w by 2 |w|. Inside the square move the stretch so far is (1 + sq) |p| ** sq, the move by c
stretches nothing; on a straight way from one iteration to the next the height goes by equal ratios from what it was
to what it will be: times (2 |w|) ** s. So the sphere's foot is at every moment the moved rim of its circle.

A flat place farther than 2 from the fractal's middle has flown off and never comes back: from the next iteration on
it is not drawn, and a piece of skin with a corner that has flown off is not drawn.

How it is drawn (as warp.py draws its sphere): the skin of the half above the plate is a fine net of four-cornered
pieces, each shaded with base's light and highlight from the way it faces (worked out from its corners), painted
from the far side to the near side on a layer finer than the frame, the finished layer laid on the frame at the
strength asked for. Only what lies in the frame is painted.
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B

ITER = 5                 # how many iterations a place is carried through
OFF = 2.0                # a flat place farther than this from the fractal's middle has flown off
FINE = 4                 # the net's layer is this many times as fine as the frame is drawn ...
FINE_BIG = 2             # ... or this many, when the layer would have more than AREA points
AREA = 12e6
PIECE = 6.0              # the longest side a piece of the net may have on the fine layer, in its points
MOST = 300000            # the most pieces a net may have
SOLID = 0.93             # how much of the sphere is there at strong = 1 (B.ball's own number)
EDGE = 1.2               # drawn points over which the outline goes soft (B.ball's own number)
FAT = 0.5                # fine points by which a painted net is bigger all round than the net itself
ROOM = 4                 # drawn points round the frame that are still painted


class Orbit:
    """flat places carried through the iterations. w[n]: where each place is after n iterations (not a number once
    it has flown off); grow[n]: how much the plane has been stretched there by then; gone[n]: has it flown off by then"""
    def __init__(self, k, places, n_iter=ITER):
        c = B.F[k]['c']; p = np.asarray(places, complex)
        self.k = k; self.w = [p]; self.grow = [np.ones(p.shape)]; self.gone = [~(np.abs(p) <= OFF)]
        for _ in range(n_iter):
            w = self.w[-1]; g = self.gone[-1]
            with np.errstate(all='ignore'):
                nw = np.where(g, np.nan, w * w + c); gr = np.where(g, np.nan, self.grow[-1] * 2.0 * np.abs(w))
            self.w.append(nw); self.grow.append(gr); self.gone.append(g | ~(np.abs(nw) <= OFF))

    def at(self, moment, about=None):
        """-> (where each place is at the moment, how much the plane has been stretched there so far, is it still
        there). A place that flies off during the iteration that is being played is still there, on its way out.
        about: for ('moves', ...) the circle's middle, from which B.moved counts the angle on."""
        if moment[0] == 'moves':
            _, sq, mv = moment; p = self.w[0]
            with np.errstate(all='ignore'):
                return B.moved(self.k, p, sq, mv, about=about), (1.0 + sq) * np.abs(p) ** sq, ~self.gone[0]
        _, n, s = moment
        if s <= 0: return self.w[n], self.grow[n], ~self.gone[n]
        with np.errstate(all='ignore'):
            w = (1.0 - s) * self.w[n] + s * self.w[n + 1]; gr = self.grow[n] * (2.0 * np.abs(self.w[n])) ** s
        return w, gr, ~self.gone[n]


def corners(k, z0, size, moment, nt, nph, only=None):
    """the net of nt x nph pieces at a moment: -> (the flat place each corner stands over now, its height, is it
    there). only: a function of the flat places the corners start over -> which of them are drawn at all."""
    th = np.linspace(0.0, math.pi / 2, nt + 1)[:, None]; ph = np.linspace(0.0, 2 * math.pi, nph + 1)[None, :]
    p = z0 + size * np.sin(th) * np.exp(1j * ph); h0 = size * np.cos(th) + 0.0 * ph
    w, gr, ok = Orbit(k, p).at(moment, about=z0)
    if only is not None: ok = ok & only(p)
    with np.errstate(all='ignore'): up = h0 * gr
    return w, up, ok


def _shade(face):
    """the colour of a piece that faces this way (right, up, towards the eye): B.ball's light and highlight"""
    a, b, w = face
    L = np.array([-0.45, 0.55, 0.70]); L = L / np.linalg.norm(L); Hh = L + np.array([0, 0, 1.0]); Hh = Hh / np.linalg.norm(Hh)
    lam = np.clip(a * L[0] + b * L[1] + w * L[2], 0, 1); spec = np.clip(a * Hh[0] + b * Hh[1] + w * Hh[2], 0, 1) ** 46
    shade = 0.38 + 0.62 * lam
    return np.clip(np.array(B.BALL)[None, :] * shade[:, None] + 255 * 0.42 * spec[:, None], 0, 255)


def _in_frame(view, w, up, ok):
    """the net's corners in the picture (drawn points), which pieces are whole, and which of those reach into the frame"""
    with np.errstate(all='ignore'): sx, sy = view.xy(w, up)
    fin = ok & np.isfinite(sx) & np.isfinite(sy)
    sx = np.where(fin, sx, 0.0); sy = np.where(fin, sy, 0.0)
    whole = fin[:-1, :-1] & fin[:-1, 1:] & fin[1:, 1:] & fin[1:, :-1]
    qx = np.stack([sx[:-1, :-1], sx[:-1, 1:], sx[1:, 1:], sx[1:, :-1]]); qy = np.stack([sy[:-1, :-1], sy[:-1, 1:], sy[1:, 1:], sy[1:, :-1]])
    WW, HH = B.SIZE[0] * B.SS, B.SIZE[1] * B.SS
    seen = whole & (qx.max(0) >= -ROOM) & (qx.min(0) <= WW + ROOM) & (qy.max(0) >= -ROOM) & (qy.min(0) <= HH + ROOM)
    return sx, sy, qx, qy, seen


def layer(view, k, z0, size, moment, only=None, most=MOST):
    """the carried sphere at a moment on a layer of its own, all of it there: -> (colours [h, w, 3], how much is
    there [h, w] from 0 to 1, the layer's top left corner x, y in drawn points), or None when nothing of it lies in
    the frame"""
    w, up, ok = corners(k, z0, size, moment, 24, 96, only)                # a coarse net first: how fine must the real one be?
    sx, sy, qx, qy, seen = _in_frame(view, w, up, ok)
    if not seen.any(): return None
    lt = np.hypot(qx[3] - qx[0], qy[3] - qy[0])[seen].max(); lp = np.hypot(qx[1] - qx[0], qy[1] - qy[0])[seen].max()
    lp = max(lp, np.hypot(qx[2] - qx[3], qy[2] - qy[3])[seen].max())
    nt = max(24, int(math.ceil(24 * lt * FINE / PIECE))); nph = max(96, int(math.ceil(96 * lp * FINE / PIECE)))
    if nt * nph > most:
        f = math.sqrt(most / float(nt * nph)); nt = max(24, int(nt * f)); nph = max(96, int(nph * f))
    w, up, ok = corners(k, z0, size, moment, nt, nph, only)
    sx, sy, qx, qy, seen = _in_frame(view, w, up, ok)
    if not seen.any(): return None
    WW, HH = B.SIZE[0] * B.SS, B.SIZE[1] * B.SS
    x0 = int(math.floor(max(-ROOM, qx.min(0)[seen].min()))) - 3; y0 = int(math.floor(max(-ROOM, qy.min(0)[seen].min()))) - 3
    x1 = int(math.ceil(min(WW + ROOM, qx.max(0)[seen].max()))) + 4; y1 = int(math.ceil(min(HH + ROOM, qy.max(0)[seen].max()))) + 4
    wd, hg = x1 - x0, y1 - y0; fine = FINE if wd * hg * FINE * FINE <= AREA else FINE_BIG
    # which way every piece faces, from its corners: across the plate to the right, to the back, upward
    P = np.stack([(w * view.rot).real, (w * view.rot).imag, up], axis=-1); P = np.where(np.isfinite(P), P, 0.0)
    d1 = P[1:, 1:] - P[:-1, :-1]; d2 = P[1:, :-1] - P[:-1, 1:]; nrm = np.cross(d2, d1)[seen]
    nrm = nrm / (np.linalg.norm(nrm, axis=1)[:, None] + 1e-30)
    face = (nrm[:, 0], nrm[:, 1] * view.sin + nrm[:, 2] * view.cos, -nrm[:, 1] * view.cos + nrm[:, 2] * view.sin)
    col = np.rint(_shade(face)).astype(np.uint8)
    mid = (P[:-1, :-1] + P[:-1, 1:] + P[1:, 1:] + P[1:, :-1])[seen] / 4.0; near = -mid[:, 1] * view.cos + mid[:, 2] * view.sin
    # A drawn point's middle has a whole number as its place, and so has a fine point's on the fine layer. The
    # corners go to whole fine points, and a filled piece takes the fine points on its sides too: so what is painted
    # is half a fine point bigger all round than the net (FAT), which is taken off below.
    far = 4.0 * max(WW, HH)
    tx = np.rint((np.clip(qx[:, seen], -far, far) - x0 + 0.5) * fine - 0.5).astype(int)
    ty = np.rint((np.clip(qy[:, seen], -far, far) - y0 + 0.5) * fine - 0.5).astype(int)
    quads = np.stack([tx[0], ty[0], tx[1], ty[1], tx[2], ty[2], tx[3], ty[3]], axis=-1)
    order = np.argsort(near, kind='stable')                                # the far pieces first
    img = Image.new('RGBA', (wd * fine, hg * fine), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for q, c in zip(quads[order].tolist(), col[order].tolist()):
        d.polygon(q, fill=(c[0], c[1], c[2], 255))
    arr = np.asarray(img); there = arr[..., 3] > 0; rgb = arr[..., :3].copy(); del arr, img, d
    # The foot. Where the painted sphere ends downward it goes soft over EDGE drawn points of height, half above
    # its end and half under it (as B.ball's foot does): from how many fine points of the sphere lie straight
    # under each of its points.
    per = fine * EDGE * view.cos; reach = int(math.ceil(per / 2.0)) + 1
    under = np.zeros(there.shape, np.float32); run = there.copy()
    for j in range(1, reach + 1):
        run[:-j] &= there[j:]; run[-j:] = False; under += run
    foot = np.where(there, np.clip((under + 0.5 - FAT) / per + 0.5, 0, 1), 0).astype(np.float32); del under, run
    wide = there.copy()
    for j in range(1, int(math.ceil(per / 2.0)) + 1):                      # the half of the soft line under the end: the colours go on downward
        new = np.zeros_like(there); new[j:] = there[:-j]; new &= ~wide
        if not new.any(): continue
        yy, xx = np.nonzero(new); rgb[yy, xx] = rgb[yy - j, xx]
        foot[new] = max(0.0, 0.5 - (j - 0.5 + FAT) / per); wide |= new
    # The outline: soft over EDGE drawn points inward.
    body = there.copy(); deepest = int(math.ceil(fine * EDGE)) + reach + 2
    for j in range(1, deepest + 1): body[j:] |= there[:-j]
    deep = ndi.distance_transform_edt(body).astype(np.float32); del body, wide
    soft = np.clip((deep - 0.5 - FAT) / fine / EDGE, 0, 1) * foot; del deep, foot

    def small(x): return x.reshape(hg, fine, wd, fine).sum(axis=(1, 3))
    part = small(soft); out = np.empty((hg, wd, 3), np.float32)
    for c in range(3): out[..., c] = small(rgb[..., c] * soft) / np.maximum(part, 1e-6)
    return out, part / float(fine * fine), x0, y0


def _lay(img, tile, x, y):
    """lays the RGBA tile over img with its top left at (x, y); what sticks out of img is left out"""
    W, H = img.size; w, h = tile.size; x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    if (x0, y0, x1, y1) != (x, y, x + w, y + h): tile = tile.crop((x0 - x, y0 - y, x1 - x, y1 - y))
    img.alpha_composite(tile, (x0, y0))


def ball(img, view, k, z0, size, moment, strong=1.0, only=None):
    """the sphere round the flat place z0 as it is at the moment, the half above the plate, shaded, see-through by
    `strong` (M.SEE: the see-through sphere of the point's picture). Its foot is the moved rim; draw the rim after it."""
    if strong <= 0 or size * view.u < 0.4: return
    got = layer(view, k, z0, size, moment, only)
    if got is None: return
    rgb, part, x0, y0 = got
    tile = Image.fromarray(np.dstack([rgb, part * (255.0 * SOLID * min(1.0, strong))]).astype(np.uint8), 'RGBA')
    _lay(img, tile, x0, y0)


def outline_of(view, k, z0, size, moment, only=None, nt=16, nph=96):
    """the pieces of a coarse net at a moment as four-cornered shapes in the picture (drawn points): a quick stand-in
    for where the carried sphere is, for finding room. -> a list of [(x, y) * 4]"""
    w, up, ok = corners(k, z0, size, moment, nt, nph, only)
    sx, sy, qx, qy, seen = _in_frame(view, w, up, ok)
    return [list(zip(qx[:, i, j].tolist(), qy[:, i, j].tolist())) for i, j in zip(*np.nonzero(seen))]
