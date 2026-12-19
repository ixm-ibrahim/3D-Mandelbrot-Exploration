# -*- coding: utf-8 -*-
"""formula.py : part C's test (lie.py) as ONE FORMULA FOR SPACE: one step, repeated on the point itself.

The test of slides 7 and 8 looks up, for every bulb, its three lines (spine, arm, upright) and which bulb hangs on
which. The formula looks up no bulb. It stands on one fact of the flat formula:

    one step of z*z + c carries every bulb onto the next bulb of its chain, lines and all, one to one, except the
    MIDDLE bulb (the one that holds 0), which it folds double.

So every bulb's lines are the middle bulb's three lines taken back through the formula, and a point that is followed
forward comes to them by itself. Only the middle bulb's lines are named: the three lines through 0, the spine along
e, the arm across it, the upright. Three numbers of c say where they are: e (spine_dir), how far the bulb's root is
from 0 (root) and how many bulbs meet at the root (meet), all from the path of 0 under the flat formula.

THE STEP for a point (z, h), z its flat place and h its height with its sign. w = z * conj(e) = x + iy: x along the
spine, y across it (to the left of e).

    1. LIE DOWN. The smallest of |x|, |y|, |h| says which of the middle bulb's three pages the point stands beside:
           |h| smallest : the flat page.     It stays.
           |y| smallest : the upright page.  A quarter about the spine:   (x, y, h) <- (x, -h, y)
                          (only between the spine's ends and inside the middle bulb's own share of the turn at
                          each end: q bulbs meet at the root, so within 180/q degrees of the spine seen from there)
           |x| smallest : the page across.   |y| >= |h|, a quarter about the arm:   (x, y, h) <- (h, y, -x)
                                             |h| >  |y|, about the upright and the spine: (x, y, h) <- (y, -h, -x)
    2. PART B'S STEP (its first pick, picks.py 'far'):   z <- (x + iy)^2 * e^2 + c,   h <- h * (2 |x + iy| + |h|)

A point is kept if it never leaves the ball of radius BAIL. Step 1 is the test's "rotated a quarter about one of the
three lines and asked again", step 2 is "part B decides", one step of it at a time. On the flat page (h = 0) the
formula is z*z + c.

What was tried besides (STEPS): 'top', 'side', 'near' (part B's other heights), 'ball' (squared about the upright:
the angle above the plane doubled as well) and `three` (no fold: the point is squared about the line it stands
beside; it puts the Rabbit's top pair of bulbs into the page across, not the upright page).

    import formula as FM
    FM.spine_dir(c), FM.root(c), FM.meet(c)   # e, the middle bulb's root, how many bulbs meet there: from c alone
    FM.kept(c, X, Y, H)                  # points of space (the fractal's own plane, heights) -> kept
    FM.cut(c, 'yz')                      # a cut through the middle bulb's middle, in the frame of e
    FM.against(k), FM.against_space(k)   # the formula against the test (lie.kept): the three pages, the whole solid

    python slides/formula.py             prints both for each fractal and draws looks/formula_*.png (minutes: the
                                         test's tables are made first)
    python slides/formula.py --solid     the shaded pictures of the whole shapes as well
    python slides/formula.py --all       part B's other heights and the step squared about the upright as well
"""
import os, sys, math, time
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LOOKS = os.path.join(HERE, 'looks')
BAIL = 4.0                           # a point further than this from 0 has left
ROUNDS = 80                          # steps a point is followed
UP, ARM, SIDE = 1, 1, 1              # the three signs u, t, s of the fold (which side of a line goes up). The mirror choices give mirror shapes.
FRACTALS = {0: ('Basilica', complex(-1.0, 0.0)), 1: ('Rabbit', complex(-.122561, .744862)), 3: ('Twisted', complex(.255, .555))}


# ------------------------------------------------------------------------------------------------ e from c
def period(c, most=64, tol=1e-6):
    """the length of the cycle 0 is drawn to (0: 0 leaves)"""
    c = complex(c); z = 0j
    for _ in range(4000):
        z = z * z + c
        if abs(z) > 4: return 0
    w = z
    for p in range(1, most + 1):
        w = w * w + c
        if abs(w - z) < tol: return p
    return 0


def spine_dir(c):
    """the direction of the middle bulb's spine at 0, from c alone. One round of the cycle (p steps) is, near 0,
    z -> z_p + D z*z with D = 2 z_1 * 2 z_2 * ... * 2 z_(p-1) (z_j: 0 after j steps). A direction e is kept by the
    round if D e*e points along e: e = conj(D) / |D|. It points from 0 to the bulb's root (the internal ray 0)."""
    c = complex(c); p = period(c)
    if p <= 1: return 1 + 0j
    z = c; D = 1 + 0j
    for _ in range(1, p): D *= 2 * z; z = z * z + c
    return D.conjugate() / abs(D)


def root(c):
    """the middle bulb's root (where its spine ends, the internal ray 0): the place the round of the cycle leaves
    where it is, f^p(w) = w, found by Newton's method from e / |D|, where the round's first part D z*z alone has it"""
    c = complex(c); p = period(c)
    if p <= 1: return complex(0.5 - np.sqrt(0.25 - c + 0j))         # (one bulb alone: the place the flat formula leaves where it is)
    z = c; D = 1 + 0j
    for _ in range(1, p): D *= 2 * z; z = z * z + c
    w = D.conjugate() / abs(D) ** 2
    for _ in range(80):
        v = w; d = 1 + 0j
        for _j in range(p): d *= 2 * v; v = v * v + c
        w, was = w - (v - w) / (d - 1), w
        if abs(w - was) < 1e-14: break
    return complex(w)


def meet(c):
    """how many bulbs of the cycle meet at the middle bulb's root: the cycle's length over the root's own (the
    Basilica 2, the Rabbit 3, Twisted 4; 1 where the middle bulb hangs on nothing of its cycle)"""
    c = complex(c); p = period(c); w = root(c); v = w
    for m in range(1, p + 1):
        v = v * v + c
        if abs(v - w) < 1e-9: return p // m
    return 1


# ------------------------------------------------------------------------------------------------ the step
def fold(x, y, h, L=np.inf, q=2, u=None, t=None, s=None):
    """step 1: the point lies down onto the flat page about the middle bulb's line it stands beside. L: how far the
    bulb's root is from 0; q: how many bulbs meet there. The quarter about the spine is made between the spine's
    ends, inside the middle bulb's own share of the full turn at each end: 1/q of it, so within 180/q degrees of the
    spine as seen from that end (q = 2: all that lies between the ends)."""
    u = UP if u is None else u; t = ARM if t is None else t; s = SIDE if s is None else s
    a, b, d = np.abs(x), np.abs(y), np.abs(h)
    flat = (d <= a) & (d <= b); xz = ~flat & (b <= a); yz = ~flat & ~xz; arm = yz & (b >= d); up = yz & ~arm
    if q >= 2 and np.isfinite(L):
        half = math.pi / q; xz = xz & (a < L) & (np.sqrt(y * y + h * h) * math.cos(half) <= (L - a) * math.sin(half))
    X = np.where(arm, t * h, np.where(up, s * y, x))
    Y = np.where(xz | up, -u * h, y)
    H = np.where(xz, u * y, np.where(arm, -t * x, np.where(up, -u * s * x, h)))
    return X, Y, H


def far(x, y, h):
    """step 2 without c: part B's first pick. The circle round the place, as wide as the point is high, is squared; the new height is how far its furthest point lands"""
    r = np.sqrt(x * x + y * y); return x * x - y * y, 2 * x * y, h * (2 * r + np.abs(h))


def top(x, y, h): r = np.sqrt(x * x + y * y); return x * x - y * y, 2 * x * y, 2 * r * h
def side(x, y, h): r = np.sqrt(x * x + y * y); return x * x - y * y, 2 * x * y, h * np.sqrt(4 * r * r + h * h)
def near(x, y, h): r = np.sqrt(x * x + y * y); return x * x - y * y, 2 * x * y, h * np.abs(2 * r - np.abs(h))


def ball(x, y, h):
    """squared about the upright: the direction in the plane is doubled, and so is the angle above the plane"""
    r2 = x * x + y * y; k = 1.0 - h * h / np.maximum(r2, 1e-300)
    return (x * x - y * y) * k, 2 * x * y * k, 2 * np.sqrt(r2) * h


def sq_spine(x, y, h): return x * x - y * y - h * h, 2 * x * y, 2 * x * h
def sq_arm(x, y, h): return x * x - y * y + h * h, 2 * x * y, 2 * y * h
def sq_upright(x, y, h): return x * x + y * y - h * h, 2 * h * y, 2 * h * x


def three(x, y, h):
    """the other candidate, without a fold: the point is squared about the line it stands beside (the largest of
    |x|, |y|, |h|), as a number of the half plane that holds it and the line"""
    ax, ay, ah = np.abs(x), np.abs(y), np.abs(h)
    A = sq_spine(x, y, h); Bm = sq_arm(x, y, h); C = sq_upright(x, y, h)
    arm = (ay > ax) & (ay >= ah); up = (ah > ax) & (ah > ay)
    return tuple(np.where(up, C[i], np.where(arm, Bm[i], A[i])) for i in range(3))


STEPS = {'far': far, 'top': top, 'side': side, 'near': near, 'ball': ball}     # step 2, after the fold
BARE = {'three': three, 'lathe': sq_spine, 'flat': far}                         # whole steps without a fold ('flat': part B alone)
STEP = 'far'


def step_of(name, c):
    """the whole step without c, in the frame of e: the fold and then STEPS[name] (or a step of BARE, or a function)"""
    if callable(name): return name
    if name in BARE: return BARE[name]
    g = STEPS[name]; one = period(c) <= 1; L = np.inf if one else abs(root(c)); q = 1 if one else meet(c)   # (no chain of bulbs: nothing ends the spine)
    return lambda x, y, h: g(*fold(x, y, h, L, q))


def kept(c, X, Y, H, step=None, e=None, rounds=ROUNDS, bail=BAIL):
    """the points of space over the places X + iY of the fractal's own plane at the heights H -> kept (bool)"""
    c = complex(c); e = complex(spine_dir(c) if e is None else e); e2 = e * e
    step = step_of(STEP if step is None else step, c)
    X = np.asarray(X, float); shape = X.shape
    z = (X + 1j * np.asarray(Y, float)).ravel(); h = (np.asarray(H, float) + 0 * X).ravel().copy()
    alive = np.arange(z.size); out = np.zeros(z.size, bool)
    for _ in range(rounds):
        w = z * np.conj(e); a, b, d = step(w.real, w.imag, h)
        z = (a + 1j * b) * e2 + c; h = d
        ok = (z.real * z.real + z.imag * z.imag + h * h) < bail * bail
        if not ok.all(): z, h, alive = z[ok], h[ok], alive[ok]
        if alive.size == 0: break
    out[alive] = True
    return out.reshape(shape)


def cut(c, plane, step=None, e=None, frame=None, lim=1.0, n=420, rounds=ROUNDS):
    """a cut through 0: plane 'xy' (flat), 'xz' (upright over the spine), 'yz' (across). `frame`: the direction the
    cut's x runs along (else e)."""
    e = complex(spine_dir(c) if e is None else e); f = complex(e if frame is None else frame)
    s = np.linspace(-lim, lim, n); A, Bb = np.meshgrid(s, s[::-1]); Z0 = np.zeros_like(A)
    x, y, h = (A, Bb, Z0) if plane == 'xy' else (A, Z0, Bb) if plane == 'xz' else (Z0, A, Bb)
    zz = (x + 1j * y) * f
    return kept(c, zz.real, zz.imag, h, step, e, rounds)


# ------------------------------------------------------------------------------------------------ pictures
def sheet(masks, path, gap=6):
    hgt = max(m.shape[0] for m in masks); wid = sum(m.shape[1] for m in masks) + gap * (len(masks) - 1)
    im = Image.new('RGB', (wid, hgt), (255, 255, 255)); x = 0
    for m in masks:
        a = m if m.ndim == 3 else np.repeat(np.where(m, 40, 245).astype(np.uint8)[:, :, None], 3, 2)
        im.paste(Image.fromarray(a, 'RGB'), (x, 0)); x += m.shape[1] + gap
    os.makedirs(os.path.dirname(path), exist_ok=True); im.save(path)


def overlay(t, f):
    """test and formula in one picture: grey both, blue the test alone, red the formula alone"""
    img = np.zeros(t.shape + (3,), np.uint8) + 245
    img[t & f] = (60, 60, 60); img[t & ~f] = (40, 90, 220); img[~t & f] = (220, 70, 40)
    return img


def solid(c, path, step=None, e=None, lim=1.6, n=300, rounds=36, el=38.0, az=0.0, size=(900, 620), zoom=1.0):
    """a shaded picture of the kept shape: the volume on a grid, lit, seen from el degrees above the plate; az rotates the plate"""
    from scipy import ndimage as ndi
    e = complex(spine_dir(c) if e is None else e)
    s = np.linspace(-lim, lim, n); hs = np.linspace(-lim * 0.62, lim * 0.62, int(n * 0.62))
    V = np.zeros((n, n, len(hs)), bool); A, Bb = np.meshgrid(s, s, indexing='ij')
    for j, hh in enumerate(hs): V[:, :, j] = kept(c, A, Bb, np.full_like(A, hh), step, e, rounds)
    f = ndi.gaussian_filter(V.astype(np.float32), 1.0)
    edge = V & ~ndi.binary_erosion(V, border_value=1); ix, iy, ih = np.nonzero(edge)
    gx, gy, gh = [g[ix, iy, ih] for g in np.gradient(f)]
    nrm = np.sqrt(gx * gx + gy * gy + gh * gh) + 1e-9; nx, ny, nz = -gx / nrm, -gy / nrm, -gh / nrm
    px, py, pz = s[ix], s[iy], hs[ih]
    ca, sa = math.cos(math.radians(az)), math.sin(math.radians(az))
    qx = px * ca - py * sa; qy = px * sa + py * ca; mx = nx * ca - ny * sa; my = nx * sa + ny * ca
    ce, se = math.cos(math.radians(el)), math.sin(math.radians(el)); u = size[0] / (2 * lim) * zoom
    sx = size[0] / 2 + qx * u; sy = size[1] / 2 - (qy * se + pz * ce) * u; dep = qy * ce - pz * se
    L = np.array([-0.35, -0.45, 0.82]); L = L / np.linalg.norm(L)
    shade = np.clip(0.25 + 0.75 * (mx * L[0] + my * L[1] + nz * L[2]), 0.08, 1.0); facing = (-my * ce + nz * se) > -0.2
    W_, Hh = size; zb = np.full(W_ * Hh, np.inf, np.float32); sh = np.zeros(W_ * Hh, np.float32)
    m = int(math.ceil((s[1] - s[0]) * u)) + 1; offs = np.arange(m) - (m - 1) / 2.0
    for dy in offs:
        for dx in offs:
            ax = np.floor(sx + dx).astype(np.int64); ay = np.floor(sy + dy).astype(np.int64)
            inb = (ax >= 0) & (ax < W_) & (ay >= 0) & (ay < Hh) & facing; at = (ay * W_ + ax)[inb]; dd = dep[inb].astype(np.float32)
            np.minimum.at(zb, at, dd); win = dd <= zb[at]; sh[at[win]] = shade[inb][win]
    hit = np.isfinite(zb); img = np.full((W_ * Hh, 3), 250, np.uint8)
    img[hit] = np.clip(np.array([205, 196, 178], np.float32)[None, :] * sh[hit][:, None], 0, 255).astype(np.uint8)
    os.makedirs(os.path.dirname(path), exist_ok=True); Image.fromarray(img.reshape(Hh, W_, 3), 'RGB').save(path)
    return V


# ------------------------------------------------------------------------------------------------ against the test
def test_cuts(k, way=3, across=True, lim=1.0, n=420):
    """the test (lie.kept) on the three pages through the middle bulb's middle, in the frame of the middle bulb's
    spine as the test has it (the straight stretch from its root to its far end) -> ([xy, xz, yz], that direction
    in the fractal's own plane). Kept in cache."""
    import base as B, wish as W, lie as LI
    path = os.path.join(B.CACHE, 'formula_test_%d_w%d_%d_%d_%g.npz' % (k, way, int(across), n, lim))
    rot = np.exp(1j * np.deg2rad(B.F[k]['angle']))
    if os.path.isfile(path): Z = np.load(path); return list(Z['cuts']), complex(Z['frame'])
    G = W.geo(k); z = G['bodies'][G['mid']]['line']; d = z[-1] - z[0]; ep = d / abs(d); mid = (z[0] + z[-1]) / 2
    s = np.linspace(-lim, lim, n); A, Bb = np.meshgrid(s, s[::-1]); Z0 = np.zeros_like(A); outs = []
    for plane in ('xy', 'xz', 'yz'):
        x, y, h = (A, Bb, Z0) if plane == 'xy' else (A, Z0, Bb) if plane == 'xz' else (Z0, A, Bb)
        kp, _n = LI.kept(k, (mid + (x + 1j * y) * ep).ravel(), h.ravel(), way=way, across=across); outs.append(kp.reshape(A.shape))
    np.savez_compressed(path, cuts=np.array(outs), frame=ep / rot); return outs, ep / rot


def against(k, step=None, way=3, lim=1.0, n=420, e=None, draw=True, tag=''):
    """the formula against the test on the three pages through the middle bulb -> for the flat page, the upright
    page, the page across: of the places either keeps, the share both keep"""
    name, c = FRACTALS[k]; T, fr = test_cuts(k, way, True, lim, n); out = []; pics = []
    for t, plane in zip(T, ('xy', 'xz', 'yz')):
        f = cut(c, plane, step, e, frame=fr, lim=lim, n=n); out.append(float((t & f).sum()) / max(1, int((t | f).sum()))); pics.append(overlay(t, f))
    if draw: sheet(pics, os.path.join(LOOKS, 'formula_against_%d%s.png' % (k, tag)))
    return out


def test_space(k, way=3, step=0.025):
    """the test on a grid of space round the middle bulb, in the frame of test_cuts -> (kept, x, y, h of the grid,
    the frame's direction). Kept in cache."""
    import base as B, wish as W, lie as LI
    xs = np.arange(-1.7, 1.7001, step) if k == 0 else np.arange(-1.0, 1.0001, step)
    ys = np.arange(-0.95, 0.9501, step) if k == 0 else np.arange(-1.0, 1.0001, step); hs = np.arange(-0.8, 0.8001, step)
    X, Y, H = np.meshgrid(xs, ys, hs, indexing='ij'); path = os.path.join(B.CACHE, 'formula_space_%d_w%d_%g.npz' % (k, way, step))
    rot = np.exp(1j * np.deg2rad(B.F[k]['angle']))
    if os.path.isfile(path): Z = np.load(path); return Z['V'], X, Y, H, complex(Z['frame'])
    G = W.geo(k); z = G['bodies'][G['mid']]['line']; d = z[-1] - z[0]; ep = d / abs(d); mid = (z[0] + z[-1]) / 2
    kp, _n = LI.kept(k, (mid + (X + 1j * Y) * ep).ravel(), H.ravel(), way=way, across=True); V = kp.reshape(X.shape)
    np.savez_compressed(path, V=V, frame=ep / rot); return V, X, Y, H, ep / rot


def against_space(k, step=None, way=3, e=None, rounds=60):
    """the formula against the test in space -> (of the places either keeps, the share both keep; the share of the
    test's places the formula keeps; what the formula keeps besides, as a share of the test's places)"""
    name, c = FRACTALS[k]; V, X, Y, H, fr = test_space(k, way); Z = (X + 1j * Y) * fr
    f = kept(c, Z.real, Z.imag, H, step, e, rounds); n = max(1, int(V.sum()))
    return float((V & f).sum()) / max(1, int((V | f).sum())), float((V & f).sum()) / n, float((~V & f).sum()) / n


if __name__ == '__main__':
    t0 = time.time(); ways = ('far', 'top', 'side', 'ball', 'flat', 'three') if '--all' in sys.argv else ('far', 'flat', 'three')
    for k, (name, c) in FRACTALS.items():
        e = spine_dir(c); r = root(c)
        print('%-9s c = %s   period %d   e at %.2f degrees   root %.4f%+.4fi (%.4f from 0, at %.2f degrees)   %d bulbs meet there' % (
            name, c, period(c), math.degrees(math.atan2(e.imag, e.real)), r.real, r.imag, abs(r), math.degrees(math.atan2(r.imag, r.real)), meet(c)))
        sheet([cut(c, p, lim=1.9 if p == 'xy' else 1.1, n=560) for p in ('xy', 'xz', 'yz')], os.path.join(LOOKS, 'formula_cuts_%d.png' % k))
        try:
            for st in ways:
                a = against(k, st, tag='' if st == STEP else '_' + st); b = against_space(k, st)
                print('   %-6s pages: flat %.3f  upright %.3f  across %.3f    space: both of either %.3f  of the test kept %.3f  besides the test %.3f   (%.0f s)' % (
                    (st,) + tuple(a) + tuple(b) + (time.time() - t0,)))
        except Exception as err: print('   (the test could not be run here: %s)' % err)
        if '--solid' in sys.argv:
            az = -math.degrees(math.atan2(e.imag, e.real)) + 180
            solid(c, os.path.join(LOOKS, 'formula_solid_%d.png' % k), az=az + 20); solid(c, os.path.join(LOOKS, 'formula_top_%d.png' % k), el=75, az=az)
