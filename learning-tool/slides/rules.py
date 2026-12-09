# -*- coding: utf-8 -*-
"""rules.py : part C's rules that are RUN, not drawn by hand: what squaring and adding c keeps.

Two rules, both made of part B's pieces and of the bodies' own lines (lines.py, wish.py):

  1. TWO POINTS ACROSS THE BODY'S OWN LINE (part B's slide 8 with a seventh line). A point in space is (z, h): the
     flat spot under it and its height. Two points of its circle are followed: z + h*d and z - h*d, where d points
     across the own line of the body the spot lies in (to the left of the line; a body without a line: the line of
     the body it hangs on; a spot outside the fractal: the nearest body). One iteration moves both, then the reset
     of pairs.py: the new spot is half way between the two moved points, z*z + h*h*d*d + c, the new height half
     their distance, 2*|z|*h, and d is found again at the new spot. Kept: not flown off after NIT iterations.
     For a point straight above a line the two points are the point itself, rotated a quarter of the way round the
     line to the left and to the right.

       stood(k)       which places of the flat fractal stand when their family is stood upright on its line and
                      every point of the upright surface is followed that way: a grid like wish's (bool). A place
                      w of a family stands over the line at (L, |off|), L the place of the line it is laid to and
                      off its distance from the line; it stands if that point of space is kept.
       path(k, q, h)  one point followed: its spots and heights, iteration after iteration
       volume(k)      the kept places of space on a grid, for the 3D shape of the rule
       solid(k, v)    that shape as a picture from wish's view v

  2. ONE POINT FOR EACH SIDE, AND A SPHERE ON THE UPRIGHT SURFACE. A point above a line is rotated a quarter of the
     way to the left only, a point underneath to the right; it is kept if that one flat point stays. So every place of
     a body's family has its own place on the upright surface: the second copy of slide 1, whole. A point in space
     beside the surface gets a sphere with its middle on the surface; laid down with the surface, its circle is a
     circle of the flat plane, and part B's rule of slide 4 decides: kept if the whole circle stays, that is, if the
     laid-down middle is at least as far from the flat fractal's edge as the point is from the surface. The shape
     this gives is part B's shape of slide 6 and the same shape standing on every upright surface. It needs no
     iteration of its own: wish.py draws it (Scene.swell_to(1): the bodies as high as the place is far from the edge).

    python rules.py            prints the numbers of each fractal and draws looks\\rules_<what>_<k>.png

Everything that takes time is kept in cache\\rules_*_<k>.npz.
"""
import os, sys, math, time
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import pairs as Q
import wish as W

NIT_STOOD = Q.NIT                    # iterations for the places of the upright surfaces (as part B's shapes)
NIT_SPACE = 120                      # iterations for the grid of space
STEP_SPACE = 0.006                   # how far the places of the grid of space are apart (units)
MARGIN = 0.12                        # the grid of space reaches this far beyond the flat fractal
VERSION = 'rules 1'


def look(G, A, p, fill=0):
    """the value of the grid A (like wish's grids) at the plate places p: the nearest place; fill outside the grid"""
    ix = np.round((p.real - G['x0']) / G['step']).astype(np.int64); iy = np.round((G['y0'] - p.imag) / G['step']).astype(np.int64)
    ok = (ix >= 0) & (ix < A.shape[1]) & (iy >= 0) & (iy < A.shape[0]); out = np.full(p.shape, fill, A.dtype)
    out[ok] = A[iy[ok], ix[ok]]; return out


_across = {}


def across(k):
    """for every place of wish's grid: the direction across the own line of the body the place belongs to (to the
    left of the line at its nearest place; a complex number of length 1, on the ROTATED plate)"""
    if k in _across: return _across[k]
    G = W.geo(k); full = G['full']; bodies = G['bodies']; parent = G['parent']; n = G['n']
    own = np.zeros(n + 1, np.int64)
    for b in range(1, n + 1):
        a = b; seen = 0
        while a and a not in bodies and seen < 10000: a = int(parent[a]); seen += 1
        own[b] = a if a in bodies else G['mid']
    lab = own[full]; N = np.zeros(full.shape, complex); step = G['step']
    for b in np.unique(lab):
        ys, xs = np.nonzero(lab == b); P = (G['x0'] + xs * step) + 1j * (G['y0'] - ys * step)
        s, off, ok = W.chart(bodies[int(b)], P); N[ys, xs] = W.on_line(bodies[int(b)], s)[1]
    _across[k] = N; return N


def kept(k, p0, h0, nit=NIT_STOOD, chunk=400000):
    """rule 1 for points of space over the plate places p0 (ROTATED plate, complex) at the heights h0 (>= 0):
    True where the point has not flown off after nit iterations"""
    rot = B._rot(k); c = complex(B.F[k]['c']); G = W.geo(k); N = across(k)
    p0 = np.asarray(p0, complex).ravel(); h0 = np.asarray(h0, float).ravel(); out = np.zeros(len(p0), bool)
    for a in range(0, len(p0), chunk):
        z = p0[a:a + chunk] / rot; h = h0[a:a + chunk].copy(); idx = np.arange(a, a + len(z))
        for it in range(nit):
            d = look(G, N, z * rot, 1j) / rot; r = np.abs(z)
            z = z * z + h * h * d * d + c; h = 2 * r * h
            ok = (np.abs(z) < Q.FAR_OFF) & (h < Q.HIGH_OFF)
            if not ok.all():
                z, h, idx = z[ok], h[ok], idx[ok]
                if len(idx) == 0: break
        out[idx] = True
    return out


def path(k, q, h, n=NIT_STOOD):
    """rule 1 for one point of space over the plate place q (ROTATED plate) at the height h: [(spot, height)] after
    0, 1, ... iterations, ended when it has flown off (then it is shorter than n + 1)"""
    rot = B._rot(k); c = complex(B.F[k]['c']); G = W.geo(k); N = across(k); z = complex(q) / rot; h = float(h); out = [(z * rot, h)]
    for it in range(n):
        d = complex(look(G, N, np.array([z * rot]), 1j)[0]) / rot; r = abs(z); z = z * z + h * h * d * d + c; h = 2 * r * h; out.append((z * rot, h))
        if abs(z) >= Q.FAR_OFF or h >= Q.HIGH_OFF: break
    return out


def _sig(k): return '%s|%s|%d|%d|%g|%g' % (VERSION, W._sig(k), NIT_STOOD, NIT_SPACE, STEP_SPACE, MARGIN)


def _cached(name, k, make):
    """what make() gives (a dict of arrays), kept in cache\\rules_<name>_<k>.npz"""
    path = os.path.join(B.CACHE, 'rules_%s_%d.npz' % (name, k))
    if os.path.isfile(path):
        try:
            Z = dict(np.load(path, allow_pickle=False))
            if str(Z['sig']) == _sig(k): return Z
        except Exception: pass
    Z = make(); Z['sig'] = _sig(k); os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'rules_%s_%d.%d.part.npz' % (name, k, os.getpid()))
    np.savez_compressed(tmp, **Z); os.replace(tmp, path); return Z


_stood = {}


def stood(k):
    """rule 1 on the upright surfaces of the spine: the places of the flat fractal that stand (a grid like wish's,
    bool), and beside it for looking: {'mask', 'share' (of all places of the spine's families), 'bulbs' (the share
    of the places that hang on a side of a body of the spine: its bulbs)}"""
    if k in _stood: return _stood[k]

    def make():
        G = W.geo(k); mask = np.zeros(G['inside'].shape, bool); step = G['step']; n_all = 0; n_side = 0; k_side = 0
        for b in W.spine(G):
            Bd = G['bodies'][b]; ys, xs = np.nonzero(Bd['member'][G['full']] & G['inside'])
            if not len(ys): continue
            labs = G['full'][ys, xs]; Lz, n, off = W.lay(Bd, (G['x0'] + xs * step) + 1j * (G['y0'] - ys * step), labs)
            kp = kept(k, Lz, np.abs(off)); mask[ys, xs] = kp; side = Bd['rigid'][labs]
            n_all += len(ys); n_side += int(side.sum()); k_side += int((kp & side).sum())
        return {'mask': np.packbits(mask), 'shape': np.array(mask.shape), 'share': np.array(mask.sum() / max(1, n_all)), 'bulbs': np.array(k_side / max(1, n_side))}
    Z = _cached('stood', k, make); shape = tuple(int(a) for a in Z['shape'])
    _stood[k] = {'mask': np.unpackbits(Z['mask'])[:shape[0] * shape[1]].reshape(shape).astype(bool), 'share': float(Z['share']), 'bulbs': float(Z['bulbs'])}
    return _stood[k]


_volume = {}


def volume(k):
    """rule 1 on a grid of space: {'V' [down the plate, across, height] (bool; heights from 0 up: the shape is the
    same above and below), 'x0', 'y1' (the plate place of V[0, 0]), 'step', 'k', 'share' (kept)}"""
    if k in _volume: return _volume[k]

    def make():
        G = W.geo(k); ys, xs = np.nonzero(G['inside']); gs = G['step']; step = STEP_SPACE
        x0, x1 = G['x0'] + xs.min() * gs - MARGIN, G['x0'] + xs.max() * gs + MARGIN; y0, y1 = G['y0'] - ys.max() * gs - MARGIN, G['y0'] - ys.min() * gs + MARGIN
        nx = int((x1 - x0) / step) + 1; ny = int((y1 - y0) / step) + 1; nh = int((y1 - y0) / 2.0 / step) + 1
        X = x0 + np.arange(nx) * step; Y = y1 - np.arange(ny) * step; Hh = np.arange(nh) * step; V = np.zeros((ny, nx, nh), bool)
        for j in range(ny):
            P = (X[:, None] + 1j * Y[j]) + 0 * Hh[None, :]
            V[j] = kept(k, P.ravel(), np.broadcast_to(Hh[None, :], P.shape).ravel(), NIT_SPACE).reshape(nx, nh)
        return {'V': np.packbits(V), 'shape': np.array(V.shape), 'x0': np.array(x0), 'y1': np.array(y1), 'step': np.array(step), 'share': np.array(V.mean())}
    Z = _cached('space', k, make); shape = tuple(int(a) for a in Z['shape'])
    _volume[k] = {'V': np.unpackbits(Z['V'])[:shape[0] * shape[1] * shape[2]].reshape(shape).astype(bool), 'x0': float(Z['x0']), 'y1': float(Z['y1']),
                  'step': float(Z['step']), 'k': k, 'share': float(Z['share'])}
    return _volume[k]


def solid(k, v, sigma=1.1):
    """the shape of rule 1 (volume(k), the same above and below the plate) as a picture from wish's view v: RGBA at
    drawn size, clear where nothing is. Every place of the shape's surface is moved onto the smoothed surface and
    drawn as a small patch; of all patches a place of the picture shows the one nearest to the eye. The colours are
    the bulbs' (of the nearest place of the flat fractal), the light is wish's."""
    vol = volume(k); V = vol['V']; step = vol['step']; G = W.geo(k)
    full = np.concatenate([V[:, :, :0:-1], V], axis=2); nh = V.shape[2]            # the height index nh - 1 is the plate
    f = ndi.gaussian_filter(full.astype(np.float32), sigma)
    edge = full & ~ndi.binary_erosion(full, border_value=1); iy, ix, ih = np.nonzero(edge)
    gy, gx, gh = [g[iy, ix, ih] for g in np.gradient(f)]
    norm = np.sqrt(gx * gx + gy * gy + gh * gh) + 1e-9; shift = np.clip((f[iy, ix, ih] - 0.5) / norm, -1.5, 1.5)
    nx_, ny_, nz_ = -gx / norm, gy / norm, -gh / norm                               # outward; rows run toward smaller y
    px = vol['x0'] + (ix + shift * nx_) * step; py = vol['y1'] - iy * step + shift * ny_ * step; pz = (ih - (nh - 1)) * step + shift * nz_ * step
    keep = (-ny_ * v.cos + nz_ * v.sin) > -0.15
    px, py, pz, nx_, ny_, nz_ = [a[keep] for a in (px, py, pz, nx_, ny_, nz_)]
    shade = np.clip(0.50 + 0.50 * (nx_ * W.LIGHT[0] + ny_ * W.LIGHT[1] + nz_ * W.LIGHT[2]) / W.LIGHT[2], 0.38, 1.06).astype(np.float32)
    sx = v.mid[0] * W.SS + (px - v.xc) * v.u; sy = v.mid[1] * W.SS - (py - v.yc) * v.u * v.sin - pz * v.u * v.cos
    dep = ((py - v.yc) * v.cos - pz * v.sin).astype(np.float32)
    Wd, Hd = W.SIZE[0] * W.SS, W.SIZE[1] * W.SS; zb = np.full(Wd * Hd, np.inf, np.float32); sh = np.zeros(Wd * Hd, np.float32); nm = np.zeros(Wd * Hd, np.uint8)
    idx = ndi.distance_transform_edt(~G['inside'], return_distances=False, return_indices=True)
    num = look(G, G['num'].astype(np.uint8)[idx[0], idx[1]], px + 1j * py, 0)
    m = int(math.ceil(step * v.u)) + 2; offs = np.arange(m) - (m - 1) / 2.0
    for dy in offs:
        for dx in offs:
            qx = np.floor(sx + dx).astype(np.int64); qy = np.floor(sy + dy).astype(np.int64)
            inb = (qx >= 0) & (qx < Wd) & (qy >= 0) & (qy < Hd); at = (qy * Wd + qx)[inb]; d = dep[inb]
            np.minimum.at(zb, at, d); win = d <= zb[at]; sh[at[win]] = shade[inb][win]; nm[at[win]] = num[inb][win]
    hit = np.isfinite(zb); col = np.array(B.COLOURS, np.float32)[nm] * sh[:, None]
    out = np.zeros((Wd * Hd, 4), np.uint8); out[:, :3] = np.clip(col, 0, 255); out[:, 3] = hit * 255
    return Image.fromarray(out.reshape(Hd, Wd, 4), 'RGBA')


if __name__ == '__main__':
    os.makedirs(B.LOOKS, exist_ok=True)
    for k in [int(a) for a in sys.argv[1:] if a.isdigit()] or B.K_ALL:
        t0 = time.time(); St = stood(k); t1 = time.time(); Vo = volume(k); t2 = time.time(); G = W.geo(k)
        print('%s, two points across the body\'s own line: of the places of the second copy %.1f%% stand, of its bulbs %.1f%%  [%.0f s]' % (
            B.F[k]['name'], 100 * St['share'], 100 * St['bulbs'], t1 - t0))
        print('   the 3D shape: %d x %d x %d places of space %.4f apart, %.2f%% kept  [%.0f s]' % (Vo['V'].shape[1], Vo['V'].shape[0], Vo['V'].shape[2], Vo['step'], 100 * Vo['share'], t2 - t1))
        v = W.View(k); Sc = W.Scene(k, v); Sc.flat(0.0)
        for b in W.spine(G): Sc.copy((b,), 1.0, 0.0, only=St['mask'])
        img = B.frame(); img.alpha_composite(Sc.image()); B.finish(img, os.path.join(B.LOOKS, 'rules_stood_%d.png' % k))
        img = B.frame(); img.alpha_composite(solid(k, v)); B.finish(img, os.path.join(B.LOOKS, 'rules_solid_%d.png' % k))
        Sc = W.Scene(k, v); Sc.swell_to(1.0); Sc.flat(1.0)
        for b in W.spine(G): Sc.copy((b,), 1.0, 1.0)
        img = B.frame(); img.alpha_composite(Sc.image()); B.finish(img, os.path.join(B.LOOKS, 'rules_spheres_%d.png' % k))
