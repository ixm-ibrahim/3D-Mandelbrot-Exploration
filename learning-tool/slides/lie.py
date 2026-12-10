# -*- coding: utf-8 -*-
"""lie.py : part C's rule for every point of space, RUN, not drawn by hand: a point lies down, then part B decides.

Slide 5's rule had to be told which bulb's own line a point takes. Here the point finds it: the own line of the
bulb UNDER it. A point of space is (z, h): the flat place under it and its height.

  1. PART B'S RULE of its slide 4: the point is kept if its sphere's whole circle stays, that is, if the place
     under it is at least as far from the flat fractal's edge as the point is high (passes).
  2. LIE DOWN. A point that is not kept yet takes the own line of the bulb under it (a bulb too small to have a
     line: the line of the bulb it hangs on; no bulb under it: it cannot lie down). It is rotated a quarter round
     that line, the way that brings what slide 1 stood up above the line back down to its side: a point `a` to the
     left of the line and h above the plane then lies h to the left and a under the plane. That is done only
     beside the line itself, not past its ends, and only if the place the point comes down over belongs to the
     bulb or to what hangs on the bulb's sides (the bulb's family, as slide 1 stood it up). What hangs on a side
     was stood up as it is, round the line's direction at the place where it hangs (wish.lay), so it is laid down
     the same way (_once).
  3. AGAIN from 1, with the bulb that is under the point now. Not round the same line twice running: so each own
     line belongs to a bulb that hangs on a side of the bulb before, and that ends by itself.

A point kept without lying down is a point of part B's shape. A point kept after lying down once is a point of a
vertical bulb of slide 1 (slide 5's rule, with the line found, not told). A point kept after lying down twice is a
point of a bulb on a bulb of slide 3, and so on: no rounds are counted by hand.

What is still read from the flat fractal's tables (wish.geo): where each bulb's own line runs (slide 4 finds the
lines from the 2D formula) and which bulbs hang on a bulb's sides.

    import lie as LI
    LI.kept(k, p, h)                 # plate places p (ROTATED plate, complex) at the heights h (with their sign)
                                     # -> (kept, how many times each kept point lay down)
    LI.steps(k, p, h)                # one point followed (see there)
    LI.volume(k)                     # the rule on a grid of space (kept in cache\\lie_space_<k>.npz)
    LI.against(k)                    # the rule against the pieces slide 3 placed by hand: numbers
    LI.numbers(k)                    # what the slides say of both (kept in cache\\lie_numbers_<k>.json)

    python lie.py            prints the numbers of each fractal and draws looks\\lie_solid_<k>.png, lie_above_<k>.png
                             and lie_times_<k>.png (coloured by how many times the places lay down)
"""
import os, sys, math, time
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import wish as W
import rules as R

MOST = 8                             # a point lies down at most this many times (python lie.py prints the most that was seen)
STEP_SPACE = 0.006                   # how far the places of the grid of space are apart (units)
MARGIN = 0.12                        # the grid of space reaches this far beyond the flat fractal
ROUNDS = 3                           # the rounds slide 3 placed by hand
NEAREST = False                      # True: a point with no bulb under it takes the nearest bulb's own line (tried: it changes little)
VERSION = 'lie 4'

_owner = {}


def owner(k):
    """by body number: the number of the body whose own line applies under a place of that body (itself, or the
    first body it hangs on that has a line)"""
    if k not in _owner:
        G = W.geo(k); n = G['n']; parent = G['parent']; bodies = G['bodies']; own = np.zeros(n + 1, np.int64)
        for b in range(1, n + 1):
            a = b; seen = 0
            while a and a not in bodies and seen < 10000: a = int(parent[a]); seen += 1
            own[b] = a if a in bodies else G['mid']
        _owner[k] = own
    return _owner[k]


def _once(G, Bd, p, h):
    """the points (plate places p, heights h) over body Bd's reach, laid down round its line once where the rule
    allows it -> (did it lie down, the new places, the new heights)"""
    s, a, ok = W.chart(Bd, p); u = Bd['up']; want = ok & (s >= 0.0) & (s <= Bd['long'])
    if not NEAREST: want &= R.look(G, G['inside'], p, False)
    q = p.copy(); t = h.copy(); done = np.zeros(len(p), bool)
    if not want.any(): return done, q, t
    i = np.nonzero(want)[0]; Lz, n = W.on_line(Bd, s[i]); q0 = Lz + (u * h[i]) * n
    lab = R.look(G, G['full'], q0, 0); ins = R.look(G, G['inside'], q0, False); mem = ins & Bd['member'][lab]; rg = mem & Bd['rigid'][lab]
    own = mem & ~rg; j = i[own]; q[j] = q0[own]; t[j] = -u * a[j]; done[j] = True
    if rg.any():
        # what hangs on a side: laid down as it was stood up, round the line's direction at the place where it hangs
        j = i[rg]; fl = Bd['fl'][lab[rg]]; fn = Bd['fn'][lab[rg]]; tt = -1j * fn; rel = p[j] - fl
        q1 = fl + (rel * np.conj(tt)).real * tt + (u * h[j]) * fn; a1 = (rel * np.conj(fn)).real
        lab1 = R.look(G, G['full'], q1, 0); good = R.look(G, G['inside'], q1, False) & Bd['rigid'][lab1] & (np.abs(Bd['fl'][lab1] - fl) < 1e-9)
        jj = j[good]; q[jj] = q1[good]; t[jj] = -u * a1[good]; done[jj] = True
    return done, q, t


def passes(G, p, h):
    """part B's rule of its slide 4: the place under the point is at least as far from the flat fractal's edge as the point is high"""
    return R.look(G, G['inside'], p, False) & (np.abs(h) <= R.look(G, G['far'], p, 0.0))


def kept(k, p, h, most=MOST):
    """the whole rule for the points over the plate places p (ROTATED plate, complex) at the heights h (with their
    sign) -> (kept, how many times each kept point lay down before it passed)"""
    G = W.geo(k); own = owner(k); p = np.array(p, complex).ravel(); h = np.array(h, float).ravel() + 0.0
    yes = np.zeros(len(p), bool); times = np.zeros(len(p), np.int64); last = np.zeros(len(p), np.int64); live = np.arange(len(p))
    for r in range(most + 1):
        if not len(live): break
        ok = passes(G, p[live], h[live]); yes[live[ok]] = True; live = live[~ok]
        if r == most or not len(live): break
        lab = own[R.look(G, G['full'], p[live], 0)]; nxt = []
        for b in np.unique(lab):
            if b == 0: continue
            m = live[lab == b]; m = m[last[m] != b]                        # not round the same line twice running
            if not len(m): continue
            done, q, t = _once(G, G['bodies'][int(b)], p[m], h[m])
            if done.any(): mm = m[done]; p[mm] = q[done]; h[mm] = t[done]; times[mm] += 1; last[mm] = b; nxt.append(mm)
        live = np.concatenate(nxt) if nxt else np.zeros(0, np.int64)
    return yes, np.where(yes, times, 0)


def steps(k, p, h, most=MOST):
    """one point followed -> [(place, height, passes, body, line place, left)]: where it is before each lying down,
    whether part B's rule keeps it there, the body whose line it lies down round next, the place of that line under
    it and the direction to the side it comes down on; the last entry is where it ends (body None)"""
    G = W.geo(k); own = owner(k); p = np.array([complex(p)]); h = np.array([float(h)]); out = []; last = 0
    for r in range(most + 1):
        ok = bool(passes(G, p, h)[0]); b = int(own[R.look(G, G['full'], p, 0)[0]])
        if ok or r == most or not b or b == last: out.append((complex(p[0]), float(h[0]), ok, None, None, None)); break
        Bd = G['bodies'][b]; done, q, t = _once(G, Bd, p, h)
        if not done[0]: out.append((complex(p[0]), float(h[0]), ok, None, None, None)); break
        lab = int(R.look(G, G['full'], q, 0)[0])
        if Bd['rigid'][lab]: fl = Bd['fl'][lab]; n = Bd['fn'][lab]; tt = -1j * n; Lz = fl + ((p[0] - fl) * np.conj(tt)).real * tt
        else: s, a, _ok = W.chart(Bd, p); Lz, n = W.on_line(Bd, s); Lz = Lz[0]; n = n[0]
        out.append((complex(p[0]), float(h[0]), ok, b, complex(Lz), complex(n) * Bd['up'] * (1.0 if h[0] >= 0 else -1.0))); p, h = q, t; last = b
    return out


def _sig(k): return '%s|%s|%d|%g|%g|%d' % (VERSION, W._sig(k), MOST, STEP_SPACE, MARGIN, NEAREST)


def _cached(name, k, make):
    path = os.path.join(B.CACHE, 'lie_%s_%d.npz' % (name, k))
    if os.path.isfile(path):
        try:
            Z = dict(np.load(path, allow_pickle=False))
            if str(Z['sig']) == _sig(k): return Z
        except Exception: pass
    Z = make(); Z['sig'] = _sig(k); os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'lie_%s_%d.%d.part.npz' % (name, k, os.getpid()))
    np.savez_compressed(tmp, **Z); os.replace(tmp, path); return Z


_volume = {}


def volume(k):
    """the rule on a grid of space: {'V' [down the plate, across, height] (bool; the height index 'nh' - 1 is the
    plate), 'N' (how many times each kept place lay down), 'x0', 'y1' (the plate place of V[0, 0]), 'step',
    'by' (how many kept places lay down 0, 1, 2, ... times)}"""
    if k in _volume: return _volume[k]

    def make():
        G = W.geo(k); ys, xs = np.nonzero(G['inside']); gs = G['step']; step = STEP_SPACE
        x0, x1 = G['x0'] + xs.min() * gs - MARGIN, G['x0'] + xs.max() * gs + MARGIN; y0, y1 = G['y0'] - ys.max() * gs - MARGIN, G['y0'] - ys.min() * gs + MARGIN
        nx = int((x1 - x0) / step) + 1; ny = int((y1 - y0) / step) + 1; nh = int((y1 - y0) / 2.0 / step) + 1
        X = x0 + np.arange(nx) * step; Y = y1 - np.arange(ny) * step; Hh = (np.arange(2 * nh - 1) - (nh - 1)) * step
        V = np.zeros((ny, nx, 2 * nh - 1), bool); N = np.zeros(V.shape, np.uint8)
        for j in range(ny):
            P = (X[:, None] + 1j * Y[j]) + 0 * Hh[None, :]; kp, n = kept(k, P.ravel(), np.broadcast_to(Hh[None, :], P.shape).ravel())
            V[j] = kp.reshape(P.shape); N[j] = n.reshape(P.shape)
        return {'V': np.packbits(V), 'N': N, 'shape': np.array(V.shape), 'x0': np.array(x0), 'y1': np.array(y1), 'step': np.array(step), 'nh': np.array(nh)}
    Z = _cached('space', k, make); shape = tuple(int(a) for a in Z['shape'])
    V = np.unpackbits(Z['V'])[:shape[0] * shape[1] * shape[2]].reshape(shape).astype(bool)
    _volume[k] = {'V': V, 'N': Z['N'], 'x0': float(Z['x0']), 'y1': float(Z['y1']), 'step': float(Z['step']), 'nh': int(Z['nh']), 'k': k,
                  'by': [int((V & (Z['N'] == i)).sum()) for i in range(MOST + 1)]}
    return _volume[k]


_against = {}


def against(k, rounds=ROUNDS, most=4000, inside=0.85, outside=1.25):
    """the rule against the pieces placed by hand (the flat fractal swollen as part B's rule swells it, and every
    chain of up to `rounds` bulbs stood up, as slide 3 places them): places of each piece's two sides are taken at
    `inside` times their height from the piece's middle surface (inside the piece) and at `outside` times.
    -> {'pieces', 'places', 'in' (the share of the places inside a piece that the rule keeps), 'out' (the share of
    the places outside their piece that the rule does not keep; such a place may lie inside another piece)}"""
    key = (k, rounds)
    if key in _against: return _against[key]
    G = W.geo(k); v = W.View(k); Sc = W.Scene(k, v); Sc.swell_to(1.0); step = G['step']; rng = np.random.default_rng(3)
    n_in = k_in = n_out = k_out = 0; pieces = 0
    for chain in [()] + list(W.chains(G, rounds)):
        if chain: mem = G['inside'] & G['bodies'][chain[-1]]['member'][G['full']]
        else: mem = G['inside']
        ys, xs = np.nonzero(mem & (G['far'] > 3 * step))
        if not len(ys): continue
        pick = rng.choice(len(ys), size=min(len(ys), most), replace=False); ys, xs = ys[pick], xs[pick]
        P = (G['x0'] + xs * step) + 1j * (G['y0'] - ys * step); w = G['far'][ys, xs].astype(np.float64); labs = G['full'][ys, xs]; pieces += 1
        for sign in (1.0, -1.0):
            for share, isin in ((inside, True), (outside, False)):
                if chain: q, h = Sc.stand(chain, (1.0,) * len(chain), 1.0, P, labs, sign * share * w)
                else: q, h = P, sign * share * w
                kp, n = kept(k, q, h)
                if isin: n_in += len(kp); k_in += int(kp.sum())
                else: n_out += len(kp); k_out += int((~kp).sum())
    _against[key] = {'pieces': pieces, 'places': n_in, 'in': k_in / max(1, n_in), 'out': k_out / max(1, n_out)}
    return _against[key]


def numbers(k):
    """what the slides say of the rule's run: {'places' (of the grid of space), 'apart', 'kept' (places), 'by' (the
    shares of the kept places that lay down 0, 1, 2, 3 and more times), 'most' (times), 'pieces', 'in' (the share of
    the places inside the pieces placed by hand that the rule keeps)}; kept in cache\\lie_numbers_<k>.json"""
    import json
    path = os.path.join(B.CACHE, 'lie_numbers_%d.json' % k)
    if os.path.isfile(path):
        try:
            Z = json.load(open(path))
            if Z.get('sig') == _sig(k): return Z
        except Exception: pass
    vol = volume(k); A = against(k); by = vol['by']; tot = max(1, sum(by))
    Z = {'sig': _sig(k), 'places': int(vol['V'].size), 'apart': STEP_SPACE, 'kept': int(tot), 'by': [by[0] / tot, by[1] / tot, by[2] / tot, sum(by[3:]) / tot],
         'most': max(i for i, b in enumerate(by) if b), 'pieces': A['pieces'], 'in': A['in']}
    os.makedirs(B.CACHE, exist_ok=True); tmp = path + '.%d.part' % os.getpid(); json.dump(Z, open(tmp, 'w')); os.replace(tmp, path); return Z


def solid(k, v, sigma=1.1, by_times=False):
    """the rule's shape (volume(k)) as a picture from wish's view v, for looking: as rules.solid draws its shape.
    by_times: coloured by how many times the places lay down, not by bulb."""
    vol = volume(k); full = vol['V']; step = vol['step']; G = W.geo(k); nh = vol['nh']
    f = ndi.gaussian_filter(full.astype(np.float32), sigma)
    edge = full & ~ndi.binary_erosion(full, border_value=1); iy, ix, ih = np.nonzero(edge)
    gy, gx, gh = [g[iy, ix, ih] for g in np.gradient(f)]
    norm = np.sqrt(gx * gx + gy * gy + gh * gh) + 1e-9; shift = np.clip((f[iy, ix, ih] - 0.5) / norm, -1.5, 1.5)
    nx_, ny_, nz_ = -gx / norm, gy / norm, -gh / norm
    px = vol['x0'] + (ix + shift * nx_) * step; py = vol['y1'] - iy * step + shift * ny_ * step; pz = (ih - (nh - 1)) * step + shift * nz_ * step
    times = vol['N'][iy, ix, ih]; keep = (-ny_ * v.cos + nz_ * v.sin) > -0.15
    px, py, pz, nx_, ny_, nz_, times = [a[keep] for a in (px, py, pz, nx_, ny_, nz_, times)]
    shade = np.clip(0.50 + 0.50 * (nx_ * W.LIGHT[0] + ny_ * W.LIGHT[1] + nz_ * W.LIGHT[2]) / W.LIGHT[2], 0.38, 1.06).astype(np.float32)
    sx = v.mid[0] * W.SS + (px - v.xc) * v.u; sy = v.mid[1] * W.SS - (py - v.yc) * v.u * v.sin - pz * v.u * v.cos
    dep = ((py - v.yc) * v.cos - pz * v.sin).astype(np.float32)
    Wd, Hd = W.SIZE[0] * W.SS, W.SIZE[1] * W.SS; zb = np.full(Wd * Hd, np.inf, np.float32); sh = np.zeros(Wd * Hd, np.float32); nm = np.zeros(Wd * Hd, np.uint8)
    if by_times: num = np.minimum(times, 3).astype(np.uint8)
    else:
        idx = ndi.distance_transform_edt(~G['inside'], return_distances=False, return_indices=True)
        num = R.look(G, G['num'].astype(np.uint8)[idx[0], idx[1]], px + 1j * py, 0)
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
        t0 = time.time(); vol = volume(k); t1 = time.time(); A = against(k); t2 = time.time(); by = vol['by']; tot = max(1, sum(by))
        print('%s, lie down and then part B\'s rule: %d x %d x %d places of space %.4f apart, %.2f%% kept  [%.0f s]' % (
            B.F[k]['name'], vol['V'].shape[1], vol['V'].shape[0], vol['V'].shape[2], vol['step'], 100 * vol['V'].mean(), t1 - t0))
        print('   of the kept places, lain down 0, 1, 2, ... times: ' + ', '.join('%.2f%%' % (100.0 * b / tot) for b in by if b) + '  (most: %d times)' % max(i for i, b in enumerate(by) if b))
        print('   against the %d pieces placed by hand (%d rounds): of %d places inside a piece the rule keeps %.2f%%; of the places outside their piece it leaves out %.2f%%  [%.0f s]' % (
            A['pieces'], ROUNDS, A['places'], 100 * A['in'], 100 * A['out'], t2 - t1))
        for name, el, bt in (('solid', W.EYE, False), ('above', 62.0, False), ('times', W.EYE, True)):
            v = W.View(k, el); img = B.frame(); img.alpha_composite(solid(k, v, by_times=bt)); B.finish(img, os.path.join(B.LOOKS, 'lie_%s_%d.png' % (name, k)))
