# -*- coding: utf-8 -*-
"""warp.py : the see-through sphere carried along and warped by one iteration, to go with the pieces of base.py.

    import base as B, warp as W
    W.ball(img, v, z0, size, sq, mv, strong=0.20)      # the sphere round the flat place z0 at the moment (sq, mv)

How a sphere is carried. Every bit of the sphere's skin stands over a flat point p of the circle's disc, at the
height sqrt(size^2 - |p - z0|^2). The bit stays over its flat point while that point makes the iteration's two moves
(B.moved: first the square move, sq from 0 to 1, then the move by c, mv from 0 to 1), and its height is multiplied by
how much the move has stretched the plane at that point so far: (1 + sq) * |p| ** sq for the square move; the move by
c stretches nothing. So the sphere's foot is at every moment the circle B.circle draws, and the sphere shrinks where
the circle shrinks and grows where it grows.

How it is drawn. The skin of the half above the plate is a fine net of four-cornered pieces. Each piece is shaded as
B.ball shades its sphere (the same light, the same highlight, worked out from the way the piece faces), the pieces
are painted from the far side to the near side onto a layer of their own, FINE times as fine as the frame is drawn,
and the finished layer is laid on the frame at the strength asked for. So pieces that lie behind one another never
show as a darker patch. The outline is soft over 1.2 drawn points, as B.ball's is. With sq = 0 and mv = 0 the result
is B.ball(img, v, z0, size, strong, under=0) to within a few of 255 along the outline (python warp.py counts it).
Only the half above the plate is drawn. One call takes 0.2 to 1.5 seconds, by the sphere's size in the frame.

    python warp.py                 the checks by numbers (what they print is kept in s3\\ftrial\\warp_check.txt) and
                                   the trial pictures s3\\ftrial\\warp_*.png
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B

FINE = 4                 # the net's layer is this many times as fine as the frame is drawn
PIECE = 6.0              # the longest side a piece of the net may have on that layer, in its points
MOST = 300000            # the most pieces a net may have
SOLID = 0.93             # how much of the sphere is there at strong = 1 (B.ball's own number)
EDGE = 1.2               # drawn points over which the outline goes soft (B.ball's own number)
FAT = 0.5                # fine points by which a painted net is bigger all round than the net itself


def stretch(z, sq):
    """how much the square move has stretched the plane at the flat place z by the moment sq (0: not at all)"""
    return (1.0 + sq) * np.abs(z) ** sq


def carried(k, z0, size, p, sq, mv):
    """where the bit of skin that stands over the flat place p is at the moment (sq, mv):
    -> (the flat place it stands over now, how high it stands)"""
    p = np.asarray(p, complex); d = np.abs(p - z0)
    return B.moved(k, p, sq, mv, about=z0), np.sqrt(np.clip(size * size - d * d, 0, None)) * stretch(p, sq)


def top(k, z0, size, sq, mv):
    """the bit that was the sphere's top: -> (flat place, height)"""
    return B.moved(k, z0, sq, mv), size * float(stretch(z0, sq))


def _net(view, z0, size, sq, mv, nt, nph):
    """the net at nt x nph pieces: the corners' places in the picture (drawn points), and for the middle of every
    piece how near it is to the eye and which way it faces as the eye sees it (right, up, towards the eye)"""
    k = view.k
    def at(th, ph):
        p = z0 + size * np.sin(th) * np.exp(1j * ph); h0 = size * np.cos(th)
        return p, h0
    th = np.linspace(0.0, math.pi / 2, nt + 1)[:, None]; ph = np.linspace(0.0, 2 * math.pi, nph + 1)[None, :]
    p, h0 = at(th, ph); w, up = B.moved(k, p, sq, mv, about=z0), h0 * stretch(p, sq)
    sx, sy = view.xy(w, up)
    thc = (th[:-1] + th[1:]) / 2; phc = (ph[:, :-1] + ph[:, 1:]) / 2
    p, h0 = at(thc, phc); s = stretch(p, sq); r = np.abs(p)
    a = math.atan2(z0.imag, z0.real) + np.angle(p / z0)                    # the angle counted on from the middle's, as B.moved counts it
    slope = (1.0 + sq) * r ** sq * np.exp(1j * sq * a)                     # what the square move does to a small step at p
    grow = (1.0 + sq) * sq * r ** (sq - 2.0) * p                           # the way the stretch grows across the plane
    nf = (s * (p - z0) - h0 * h0 * grow) / np.conj(slope); nz = h0 + 0 * r
    nf = nf * view.rot; nn = np.sqrt(np.abs(nf) ** 2 + nz * nz) + 1e-30
    nx, ny, nz = nf.real / nn, nf.imag / nn, nz / nn
    w, up = B.moved(k, p, sq, mv, about=z0), h0 * s
    near = -(w * view.rot).imag * view.cos + up * view.sin
    face = (nx, ny * view.sin + nz * view.cos, -ny * view.cos + nz * view.sin)
    return sx, sy, near, face


def _shade(face):
    """the colour of a piece that faces this way: B.ball's light and highlight"""
    a, b, w = face
    L = np.array([-0.45, 0.55, 0.70]); L = L / np.linalg.norm(L); Hh = L + np.array([0, 0, 1.0]); Hh = Hh / np.linalg.norm(Hh)
    lam = np.clip(a * L[0] + b * L[1] + w * L[2], 0, 1); spec = np.clip(a * Hh[0] + b * Hh[1] + w * Hh[2], 0, 1) ** 46
    shade = 0.38 + 0.62 * lam
    return np.clip(np.array(B.BALL)[None, None, :] * shade[..., None] + 255 * 0.42 * spec[..., None], 0, 255)


_kept = {}


def layer(view, z0, size, sq=0.0, mv=0.0):
    """the warped sphere on a layer of its own, all of it there: -> (colours [h, w, 3], how much is there [h, w]
    from 0 to 1, and the layer's top left corner x, y in drawn points)"""
    key = (view.k, round(view.el, 4), view.mid, complex(z0), float(size), round(float(sq), 6), round(float(mv), 6))
    if key in _kept: return _kept[key]
    sx, sy, _, _ = _net(view, z0, size, sq, mv, 24, 96)                   # a coarse net first: how fine must the real one be?
    long_t = float(np.hypot(np.diff(sx, axis=0), np.diff(sy, axis=0)).max()) * FINE
    long_p = float(np.hypot(np.diff(sx, axis=1), np.diff(sy, axis=1)).max()) * FINE
    nt = max(24, int(math.ceil(24 * long_t / PIECE))); nph = max(96, int(math.ceil(96 * long_p / PIECE)))
    if nt * nph > MOST:
        f = math.sqrt(MOST / float(nt * nph)); nt = max(24, int(nt * f)); nph = max(96, int(nph * f))
    sx, sy, near, face = _net(view, z0, size, sq, mv, nt, nph)
    x0 = int(math.floor(sx.min())) - 3; y0 = int(math.floor(sy.min())) - 3
    wd = int(math.ceil(sx.max())) + 4 - x0; hg = int(math.ceil(sy.max())) + 4 - y0
    # A drawn point's middle has a whole number as its place, and so has a fine point's on the fine layer (FINE of
    # them to a drawn point). The corners go to whole fine points, and a filled piece takes the fine points on its
    # sides too: so what is painted is half a fine point bigger all round than the net (FAT), which is taken off below.
    tx = np.rint((sx - x0 + 0.5) * FINE - 0.5).astype(int); ty = np.rint((sy - y0 + 0.5) * FINE - 0.5).astype(int)
    col = np.rint(_shade(face)).astype(np.uint8).reshape(-1, 3)
    quads = np.stack([tx[:-1, :-1], ty[:-1, :-1], tx[:-1, 1:], ty[:-1, 1:], tx[1:, 1:], ty[1:, 1:], tx[1:, :-1], ty[1:, :-1]], axis=-1).reshape(-1, 8)
    order = np.argsort(near.ravel(), kind='stable')                        # the far pieces first
    fine = Image.new('RGBA', (wd * FINE, hg * FINE), (0, 0, 0, 0)); d = ImageDraw.Draw(fine)
    for q, c in zip(quads[order].tolist(), col[order].tolist()):
        d.polygon(q, fill=(c[0], c[1], c[2], 255))
    arr = np.array(fine, np.float32); there = arr[..., 3] > 0
    # The foot. Wherever the painted sphere ends downward it stands on the plate (its skin rises straight up from
    # the circle). B.ball lets it go soft there over 1.2 drawn points of HEIGHT, half above the plate and half
    # under it: the same here, from how many fine points of the sphere lie straight under each of its points.
    per = FINE * EDGE * view.cos                                           # fine points down the picture for the whole soft line
    reach = int(math.ceil(per / 2.0)) + 1; under = np.zeros(there.shape, np.float32); run = there.copy()
    for j in range(1, reach + 1):
        run[:-j] &= there[j:]; run[-j:] = False; under += run
    foot = np.where(there, np.clip((under + 0.5 - FAT) / per + 0.5, 0, 1), 0).astype(np.float32)
    wide = there.copy()
    for j in range(1, int(math.ceil(per / 2.0)) + 1):                      # the half of the soft line under the plate: the colours go on downward
        new = np.zeros_like(there); new[j:] = there[:-j]; new &= ~wide
        if not new.any(): continue
        src = np.zeros_like(arr); src[j:] = arr[:-j]; arr[new] = src[new]
        foot[new] = max(0.0, 0.5 - (j - 0.5 + FAT) / per); wide |= new
    # The outline. Soft over EDGE drawn points inward from the outline of the sphere as it would go on under the plate.
    body = there.copy(); deepest = int(math.ceil(FINE * EDGE)) + reach + 2
    for j in range(1, deepest + 1): body[j:] |= there[:-j]
    deep = ndi.distance_transform_edt(body)                                # how far inside the outline, in the fine layer's points
    soft = (np.clip((deep - 0.5 - FAT) / FINE / EDGE, 0, 1) * foot).astype(np.float32)
    def small(x): return x.reshape(hg, FINE, wd, FINE, *x.shape[2:]).sum(axis=(1, 3))
    part = small(soft); rgb = small(arr[..., :3] * soft[..., None]) / np.maximum(part, 1e-6)[..., None]
    out = (rgb, part / (FINE * FINE), x0, y0)
    if len(_kept) > 4: _kept.pop(next(iter(_kept)))
    _kept[key] = out; return out


def _lay(img, tile, x, y):
    """lays the RGBA tile over img with its top left at (x, y); what sticks out of img is left out"""
    W, H = img.size; w, h = tile.size; x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    if (x0, y0, x1, y1) != (x, y, x + w, y + h): tile = tile.crop((x0 - x, y0 - y, x1 - x, y1 - y))
    img.alpha_composite(tile, (x0, y0))


def ball(img, view, z0, size, sq=0.0, mv=0.0, strong=1.0):
    """the sphere round the flat place z0 as it is at the moment (sq, mv) of one iteration (0, 0: before; 1, 0:
    squared; 1, 1: after one iteration), the half above the plate, shaded, see-through by `strong` (0.20: the faint
    sphere). Its foot is the circle B.circle(img, view, z0, size, sq, mv) draws; draw that circle after it."""
    if strong <= 0 or size * view.u < 0.4: return
    rgb, part, x0, y0 = layer(view, z0, size, sq, mv)
    tile = Image.fromarray(np.dstack([rgb, part * (255.0 * SOLID * min(1.0, strong))]).astype(np.uint8), 'RGBA')
    _lay(img, tile, x0, y0)


def box(view, z0, size, sq, mv):
    """(left, top, right, bottom) of the warped sphere in the FINISHED frame"""
    sx, sy, _, _ = _net(view, z0, size, sq, mv, 48, 192)
    return float(sx.min()) / B.SS, float(sy.min()) / B.SS, float(sx.max()) / B.SS, float(sy.max()) / B.SS


# ------------------------------------------------------------------------------------------------------ the checks
def _moments(n_sq=13, n_mv=9):
    """the moments of the move as the slide plays them: the square move in n_sq frames, the move by c in n_mv"""
    return [(B.ease((j + 1.0) / n_sq), 0.0) for j in range(n_sq)] + [(1.0, B.ease((j + 1.0) / n_mv)) for j in range(n_mv)]


def check(say=print):
    """1. at the first moment the warped sphere beside B.ball's faint sphere: the largest difference of a colour
       value in the finished frame, on the plate, at strength 0.20 and at strength 1
    2. at every moment of the move: how far the net's lowest row lies from the circle B.circle draws, and how far
       the lowest place of the painted sphere in every column of the picture lies from that circle
    3. the sphere's box in the frame, how high the top's bit and the highest bit stand, at four moments
    Pictures: s3\\ftrial\\warp_first_<k>_faint.png and _full.png: B.ball, the warped sphere, their difference times 12"""
    out = os.path.join(HERE, 's3', 'ftrial'); os.makedirs(out, exist_ok=True); worst = {}
    for k in B.K_ALL:
        row = B.F[k]; z0, h = row['spot'], row['height']; v = B.view3(k)
        say('%s: spot (%.2f, %.2f), size %.2f, the sphere %.1f points high in the frame before the move' % (row['name'], z0.real, z0.imag, h, h * v.pxu * v.cos))
        for strong in (0.20, 1.0):
            a = B.frame(); B.plate(a, v); B.ball(a, v, z0, h, strong, 0.0); a = np.asarray(B.finish(a), int)
            b = B.frame(); B.plate(b, v); ball(b, v, z0, h, 0.0, 0.0, strong); b = np.asarray(B.finish(b), int)
            dd = np.abs(a - b); worst[(k, strong)] = int(dd.max())
            say('   first moment, strength %.2f: largest difference %d of 255, places that differ by more than 2: %d, by more than 6: %d'
                % (strong, dd.max(), int((dd.max(axis=2) > 2).sum()), int((dd.max(axis=2) > 6).sum())))
            x, y = v.at(z0); x, y = int(x / B.SS), int(y / B.SS); r = int(h * v.pxu) + 14; bx = (x - r, y - r, x + r, y + r // 2)
            A = Image.fromarray(a.astype(np.uint8)).crop(bx); Bm = Image.fromarray(b.astype(np.uint8)).crop(bx)
            D = Image.fromarray((255 - np.clip(dd * 12, 0, 255)).astype(np.uint8)).crop(bx); f = 4
            sheet = Image.new('RGB', (3 * A.size[0] * f + 2 * 8, A.size[1] * f), (150, 154, 160))
            for j, im in enumerate((A, Bm, D)): sheet.paste(im.resize((im.size[0] * f, im.size[1] * f), Image.NEAREST), (j * (A.size[0] * f + 8), 0))
            sheet.save(os.path.join(out, 'warp_first_%d_%s.png' % (k, 'faint' if strong < 1 else 'full')))
        far_net = 0.0; far_out = 0.0; least_y = 1e9; boxes = []
        for sq, mv in [(0.0, 0.0)] + _moments():
            ring = np.array(v.pts(B.moved(k, B.rim(v, z0, h, 2881), sq, mv, about=z0)))          # the circle base draws
            sx, sy, _, _ = _net(v, z0, h, sq, mv, 8, 720); foot = np.stack([sx[-1], sy[-1]], axis=1)
            dist = np.sqrt(((foot[:, None, :] - ring[None, :, :]) ** 2).sum(axis=2)).min(axis=1); far_net = max(far_net, float(dist.max()))
            rgb, part, x0, y0 = layer(v, z0, h, sq, mv)
            s = part > 0.5; cols = np.nonzero(s.any(axis=0))[0]              # the lowest place of the painted sphere in every column
            low = np.stack([cols + x0, (s.shape[0] - 1 - np.argmax(s[::-1], axis=0))[cols] + y0], axis=1).astype(float)
            dist = np.sqrt(((low[:, None, :] - ring[None, :, :]) ** 2).sum(axis=2)).min(axis=1); far_out = max(far_out, float(dist.max()))
            bxx = box(v, z0, h, sq, mv); least_y = min(least_y, bxx[1]); boxes.append((sq, mv, bxx))
        say('   foot at %d moments: the net\'s lowest row lies at most %.4f drawn points from the circle base draws; '
            'in every column of the picture the painted sphere\'s lowest place lies at most %.2f drawn points from that circle' % (len(boxes), far_net, far_out))
        say('   highest place of the sphere in the frame over the whole move: %.1f points from the top (the frame is %d high)' % (least_y, B.SIZE[1]))
        for sq, mv in ((0.0, 0.0), (0.5, 0.0), (1.0, 0.0), (1.0, 1.0)):
            bxx = box(v, z0, h, sq, mv); w, up = top(k, z0, h, sq, mv)
            hi = max(float(carried(k, z0, h, z0 + h * np.sqrt(np.linspace(0, 1, 200))[:, None] * np.exp(1j * np.linspace(0, 2 * math.pi, 361))[None, :], sq, mv)[1].max()), 0.0)
            say('   moment (%.1f, %.1f): box %.0f..%.0f across, %.0f..%.0f down (%.0f x %.0f points); the top\'s bit stands %.3f high (%.0f points), the highest bit %.3f (%.0f points)'
                % (sq, mv, bxx[0], bxx[2], bxx[1], bxx[3], bxx[2] - bxx[0], bxx[3] - bxx[1], up, up * v.pxu, hi, hi * v.pxu))
    return worst


def trial():
    """s3\\ftrial\\warp_run_<k>.png: the faint sphere on its circle at six moments, each a finished frame"""
    import time
    out = os.path.join(HERE, 's3', 'ftrial'); os.makedirs(out, exist_ok=True); paths = []
    for k in B.K_ALL:
        row = B.F[k]; z0, h = row['spot'], row['height']; v = B.view3(k); W_, H_ = B.SIZE; g = 6
        sheet = Image.new('RGB', (3 * W_ + 4 * g, 2 * H_ + 3 * g), (150, 154, 160)); t0 = time.time()
        for j, (sq, mv) in enumerate(((0.0, 0.0), (0.35, 0.0), (0.7, 0.0), (1.0, 0.0), (1.0, 0.5), (1.0, 1.0))):
            img = B.frame(); B.plate(img, v); B.circle(img, v, z0, h, strong=0.32)
            ball(img, v, z0, h, sq, mv, 0.20); B.circle(img, v, z0, h, sq, mv)
            sheet.paste(B.finish(img), (g + (j % 3) * (W_ + g), g + (j // 3) * (H_ + g)))
        p = os.path.join(out, 'warp_run_%d.png' % k); sheet.save(p); paths.append(p)
        print('%s  (%.1f s for six frames)' % (p, time.time() - t0), flush=True)
    return paths


if __name__ == '__main__':
    lines = []
    def say(s):
        print(s, flush=True); lines.append(s)
    check(say)
    with open(os.path.join(HERE, 's3', 'ftrial', 'warp_check.txt'), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
    trial()
