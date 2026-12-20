# -*- coding: utf-8 -*-
"""formula2.py : THE FORMULA FOR SPACE, VERSION 2. One step, repeated on the point itself, with no table for any c.

WITHDRAWN. The formula is version 3: formula.py (version 1 with two changes). What failed here, seen on sharp
pictures and not in the number `walls` gives:
    the lay-down is a mirror   it shows one quarter of the flat picture twice on each standing page, so every bulb
                               that does not stand on a fold line comes twice (Twisted's upright page: two bulbs on
                               top where the flat page has one). formula.py had tried a mirror already (FOLD).
    the share is a straight    the quarter beside the page across is not ended at the arm's ends: what hangs on the
    cone about the spine       arm is copied into the page across (four bulbs at an arm's end for two). Where four
                               or more bulbs meet the cone is a diamond that cuts the bulbs on the arm.
    the root's coordinate      is right near the spine. Far from it, with a large twist (Twisted: 0.85), a height
    with its twist             times the size of the map is no height: arcs and sheets stand far from the body.
What holds from it (measured for formula.py's version 3): the root r and the twist give the spine in closed form,
z = r tanh(t / (1 - i kappa)), within 0.003 to 0.008 of the drawn spine where c is at most half way from the centre of
its bulb and 0.055 off for Twisted; with K = artanh(B(0)) / artanh(z_p / r) (z_p: where 0 comes after one round, B(0)
the same in the bulb laid out as a disc, from the cycle's multiplier; K = r D at a centre) the map
tanh(K artanh(z / r)) lays the middle bulb out as nearly the unit disc for every c tried. Neither is used yet.

What follows is version 2 as it was written.

Version 1 is formula.py (kept as it was). It lays a point down by quarter turns and needs, for every c, the bent
spine drawn out, the middle bulb's piece cut out along its rays and the page across opened by a table. Version 2
keeps v1's step and changes how a point lies down, in two ways, and needs three numbers of c.

THE THREE NUMBERS OF c (numbers): from the path of 0 under the flat formula.
    r      the middle bulb's root: the place on its edge that one round of the cycle leaves where it is
    q      how many bulbs meet at the root
    kappa  the twist at the root: M = the root's multiplier over one turn of its q bulbs, kappa = arg M / ln |M|.
           Everything that hangs on the root winds about it as a spiral that turns kappa radians each time the
           distance grows e times. kappa = 0 on the real line, nearly 0 where c is the centre of its bulb of the
           Mandelbrot set, 0.80 for Twisted.

THE STEP for a point (z, h):

    1. MEASURE the point in the root's own coordinate:    zeta = tanh((1 - i kappa) artanh(z / r))
       and its height times the size of that map there. The map is conformal (it keeps every shape), puts 0 at 0
       and the two ends of the spine at +1 and -1, and unwinds the spiral at both ends: the bent spine becomes the
       line from -1 to 1, the arm the line across it. With kappa = 0 it is z / r. zeta = x + iy.
    2. LIE DOWN. The smallest of |x|, |y|, |h| becomes the height. Where that is not |h| (and the point is inside
       the middle bulb's share of the turn at each root, 180 / q degrees either side of the spine, and within two
       spine half lengths of 0):
           |y| smallest : place (s |x|, |h|),                         height |y|      s = the sign of h
           |x| smallest : place (s min(|y|, |h|), max(|y|, |h|)),     height |x|
       then back through the map of 1.
    3. PART B'S STEP (as in v1):    z <- z*z + c,    h <- h (2 |z| + |h|)       (|z| + |h| is squared)

A point is kept if it never leaves the ball of radius BAIL. On the flat page (h = 0) the formula is z*z + c.

WHY STEP 2 IS THIS ONE. Space round 0 is cut by the six planes where two of |x|, |y|, |h| are equal into 24 cells: 8
beside the flat page, 8 beside the upright page, 8 beside the page across. A lay-down gives each cell a turn or
mirror onto a flat cell, and the solid has no cut on the wall between two cells exactly where the two agree up to
what the flat solid has of its own: z*z + c gives every one of its sets the half turn z -> -z and nothing else.
    * No lay-down fits on all 36 walls unless c is on the real line: round each half of the spine and of the arm
      lie four cells, two of them flat and fixed, and the two cells between them cannot fit both (formula.seams
      says why). That leaves 8 walls that must break: 4 about the spine, 4 about the arm.
    * Step 2 is the lay-down that fits on the other 28, for every c. Above the flat page every standing cell shows
      the quarter of the flat picture between the front of the spine and the left of the arm (and its half turn),
      mirrored from cell to cell; below, the next quarter. v1's quarter turns break on 20 walls, among them both
      diagonals of the page across: the flat cut the page across showed half way between the arm and the upright.

WHY STEP 1. v1 folds about the bent spine (a table), cuts the bulb's piece out along its rays (a table) and opens
the page across (a table). All three mend one thing: off the centre of its bulb c winds everything about the two
roots, by kappa. The map of step 1 unwinds exactly that, in closed form, and is conformal, so a bulb laid down
through it is still a bulb.

OTHER POWERS. For z^n + c the same step is made after w = z^(n/2) in the wedge of the nearest of the bulb's n ends
(the n-th power is the square of w, and the set's turn by 1/n of a circle is the half turn of w), with
h <- (|z| + |h|)^n - |z|^n. NOT SOLVED: the map w = z^(n/2) shrinks a height to nothing at 0, so every height
over 0 is laid onto a place near 0 and is kept: a spike stands on the upright (the page shows it for c = 0, n = 3).

THE MANDELBROT SOLID (mandel). The parameter plane has one symmetry, the mirror in the real line, so only the quarter
about the real line is made, and the point stands up again before c is added:
    the larger of y, h (in size) is squared together with x, the smaller is the height;    p <- Q(p) + c, from 0
Its cuts through the real line, flat and upright, are both the Mandelbrot set. `kind`: 'ship' (the sizes of x and
of the larger are taken first: the burning ship), 'conj' (the larger with its sign turned: the tricorn).
NOT SOLVED: between its two pages this solid is thin sheets, not bulbs. c's height is added every round, so a height
stays only while it is under about (1 - |m|)^2 / 4, m the cycle's multiplier: 0.25 at most, 0 at the edge. The other
solid tried, {(c, h): the point (c, h) is kept by c's own Julia solid}, is as high as c is far from its Julia set:
that is not 0 on the Mandelbrot set's edge (a cliff all the way round) and a blade stands on every pinch.

    import formula2 as F2
    F2.numbers(c)                        # r, q, kappa
    F2.kept(c, X, Y, H)                  # points of space (the fractal's own plane, heights) -> kept
    F2.pages(c)                          # the three pages in the root's coordinate
    F2.walls(c)                          # how well the cells fit: the share one side of a wall keeps alone
    F2.mandel(CX, CY, CH)                # the Mandelbrot solid

    python slides/formula2.py            the numbers and the walls for each fractal, looks/formula2_*.png
    python slides/formula2.py --solid    the shaded pictures as well
"""
import os, sys, math, time
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LOOKS = os.path.join(HERE, 'looks')
BAIL = 4.0
ROUNDS = 80
FRACTALS = {0: ('Basilica', complex(-1.0, 0.0)), 1: ('Rabbit', complex(-.122561, .744862)), 3: ('Twisted', complex(.255, .555))}
MORE = {'Twisted, centre': complex(.2819, .5301), 'Rabbit, off centre': complex(-.08, .70), 'Basilica, off centre': complex(-.95, .12),
        '1/5': complex(.379514, .334932), '2/5': complex(-.504340, .562766), 'Airplane': complex(-1.754878, 0),
        'inside the cardioid': complex(-.4, .3)}


# ------------------------------------------------------------------------------------------------ the three numbers
def cycle(c, n=2, most=48, warm=3000, tol=1e-7):
    """the length of the cycle 0 is drawn to under z^n + c (0: none)"""
    c = complex(c); z = 0j
    for _ in range(warm):
        z = z ** n + c
        if abs(z) > 1e3: return 0
    w = z; m = 1 + 0j
    for p in range(1, most + 1):
        m *= n * w ** (n - 1); w = w ** n + c
        if abs(w - z) < tol: return p if abs(m) < 1 else 0
    return 0


def _round(c, n, p, w):
    """one round of the cycle from w -> (where it comes, its derivative there)"""
    d = 1 + 0j
    for _ in range(p): d *= n * w ** (n - 1); w = w ** n + c
    return w, d


def numbers(c, n=2):
    """-> (r, q, kappa): the middle bulb's root, how many bulbs meet there, the twist there. Where 0 is drawn to no
    cycle the root is the place the flat formula itself leaves where it is (as for a cycle of length 1)."""
    c = complex(c); key = (c, n)
    if key in _NUM: return _NUM[key]
    p = max(1, cycle(c, n)); z = c; D = 1 + 0j
    for _ in range(1, p): D *= n * z ** (n - 1); z = z ** n + c
    w0 = D ** (-1.0 / (n - 1)) if abs(D) > 1e-12 else 1 + 0j; best = None
    for s in (1, 1.25, .8, 1.6, .6, np.exp(.4j), np.exp(-.4j), 2.2, np.exp(1j), np.exp(-1j)):
        w = w0 * s
        for _ in range(100):
            v, d = _round(c, n, p, w)
            if abs(d - 1) < 1e-14 or not np.isfinite(abs(v)): break
            w, was = w - (v - w) / (d - 1), w
            if abs(w - was) < 1e-14: break
        v, d = _round(c, n, p, w)
        if np.isfinite(abs(v)) and abs(v - w) < 1e-9 and abs(d) > 1 - 1e-9 and abs(w) > 1e-9:
            if best is None or abs(w - w0) < abs(best - w0): best = w
            if s == 1: break
    r = complex(best if best is not None else w0); m = p
    for k in range(1, p + 1):
        if p % k == 0 and abs(_round(c, n, k, r)[0] - r) < 1e-7: m = k; break
    q = p // m; M = _round(c, n, m, r)[1] ** q
    kap = math.atan2(M.imag, M.real) / math.log(abs(M)) if abs(M) > 1 + 1e-6 else 0.0
    _NUM[key] = (r, q, float(np.clip(kap, -3, 3))); return _NUM[key]


_NUM = {}


# ------------------------------------------------------------------------------------------------ step 1: the root's coordinate
def _ends(u, n):
    """z / r turned into the wedge of the nearest of the bulb's n ends, then w = u^(n/2) -> (w, the size of dw/du)"""
    if n == 2: return u, 1.0
    u = u * np.exp(-2j * math.pi / n * np.round(np.angle(u) * n / (2 * math.pi)))
    return u ** (n / 2.0), (n / 2.0) * np.abs(u) ** (n / 2.0 - 1)


def to_root(z, h, r, kap, n=2):
    """(z, h) -> (zeta, the height in zeta's measure)"""
    U, dU = _ends(z / r, n); s = (1 - 1j * kap) * np.arctanh(U); k = -np.round(s.imag / math.pi)
    zt = np.tanh(s + kap * math.pi * k)
    return zt, h * np.abs((1 - 1j * kap) * (1 - zt * zt) / (1 - U * U)) * dU / abs(r)


def from_root(zt, eta, r, kap, n=2):
    U = np.tanh(np.arctanh(zt) / (1 - 1j * kap)); u = U if n == 2 else U ** (2.0 / n)
    dU = 1.0 if n == 2 else (n / 2.0) * np.abs(u) ** (n / 2.0 - 1)
    return u * r, eta / (np.abs((1 - 1j * kap) * (1 - zt * zt) / (1 - U * U)) * dU / abs(r))


# ------------------------------------------------------------------------------------------------ step 2: lie down
def lay(x, y, h, on=None):
    """version 2's lay-down (the docstring's step 2). `on`: where it may be made."""
    a, b, d = np.abs(x), np.abs(y), np.abs(h); s = np.where(h < 0, -1.0, 1.0)
    flat = (d <= a) & (d <= b); xz = ~flat & (b <= a); yz = ~flat & ~xz
    if on is not None: xz, yz = xz & on, yz & on
    return (np.where(xz, s * a, np.where(yz, s * np.minimum(b, d), x)),
            np.where(xz, d, np.where(yz, np.maximum(b, d), y)), np.where(xz, b, np.where(yz, a, h)))


def lay1(x, y, h, on=None):
    """version 1's lay-down (formula.fold's quarter turns), to compare"""
    a, b, d = np.abs(x), np.abs(y), np.abs(h)
    flat = (d <= a) & (d <= b); xz = ~flat & (b <= a); yz = ~flat & ~xz; arm = yz & (b >= d); up = yz & ~arm
    if on is not None: xz, arm, up = xz & on, arm & on, up & on
    return np.where(arm, h, np.where(up, y, x)), np.where(xz | up, -h, y), np.where(xz, y, np.where(arm | up, -x, h))


LAYS = {'v2': lay, 'v1': lay1}


REACH = 2.0                          # step 2 is made inside the ball of this many spine half lengths about 0 (zeta's measure)


def share(q):
    """inside the middle bulb's share of the turn at each root (zeta's measure: the roots at +1 and -1), and inside
    the ball of radius REACH: with a twist the map of step 1 has a pole at a finite place (zeta = infinity), and
    points beyond it would be laid onto places that are not theirs"""
    ball = lambda x, y, h: x * x + y * y + h * h < REACH * REACH
    if q <= 1: return ball
    co, si = math.cos(math.pi / q), math.sin(math.pi / q)
    return lambda x, y, h: ball(x, y, h) & (np.abs(x) < 1) & (np.sqrt(y * y + h * h) * co <= (1 - np.abs(x)) * si)


# ------------------------------------------------------------------------------------------------ the formula
def kept(c, X, Y, H, n=2, twist=True, how='v2', rounds=ROUNDS, bail=BAIL):
    """the points of space over the places X + iY at the heights H -> kept (bool). n: the power. twist=False:
    step 1 without kappa (zeta = z / r). how='v1': v1's quarter turns in step 2."""
    c = complex(c); r, q, kap = numbers(c, n); kap = kap if twist else 0.0; inside = share(q); L = LAYS[how]
    X = np.asarray(X, float); shape = X.shape
    z = (X + 1j * np.asarray(Y, float)).ravel(); h = (np.asarray(H, float) + 0 * X).ravel().copy()
    alive = np.arange(z.size); out = np.zeros(z.size, bool)
    for _ in range(rounds):
        with np.errstate(all='ignore'):
            zt, eta = to_root(z, h, r, kap, n); x, y = zt.real, zt.imag
            ok = np.isfinite(x) & np.isfinite(y) & np.isfinite(eta)
            x, y, eta = np.where(ok, x, 9.0), np.where(ok, y, 9.0), np.where(ok, eta, 0.0)
            on = ok & inside(x, y, eta) & ~((np.abs(eta) <= np.abs(x)) & (np.abs(eta) <= np.abs(y)))
            x2, y2, e2 = L(x, y, eta, on); on = on & inside(x2, y2, e2)
            z2, h2 = from_root(x2 + 1j * y2, e2, r, kap, n)
            on = on & np.isfinite(z2.real) & np.isfinite(z2.imag) & np.isfinite(h2)
            z = np.where(on, z2, z); h = np.where(on, h2, h)
            a = np.abs(z); h = np.sign(h) * ((a + np.abs(h)) ** n - a ** n); z = z ** n + c
        good = (z.real ** 2 + z.imag ** 2 + h * h) < bail * bail
        if not good.all(): z, h, alive = z[good], h[good], alive[good]
        if alive.size == 0: break
    out[alive] = True; return out.reshape(shape)


def quarter(x, y, h, n=2, kind='plain'):
    """the Mandelbrot solid's Q: the larger of y, h is raised with x, the smaller is the height; stood up again"""
    up = np.abs(h) > np.abs(y); b = np.where(up, h, y); d = np.where(up, y, h)
    if kind == 'ship': x, b = np.abs(x), np.abs(b)
    if kind == 'conj': b = -b
    w = (x + 1j * b) ** n; r = np.hypot(x, b); d = np.sign(d) * ((r + np.abs(d)) ** n - r ** n)
    return w.real, np.where(up, d, w.imag), np.where(up, w.imag, d)


def mandel(CX, CY, CH, n=2, kind='plain', rounds=ROUNDS, bail=BAIL, start=None):
    """the Mandelbrot solid: the points c of space whose 0 stays, p <- Q(p) + c. `start`: a fixed c of space
    instead (the solid's own Julia set: CX, CY, CH are then the points)."""
    CX = np.asarray(CX, float); shape = CX.shape; cx = CX.ravel(); cy = (np.asarray(CY, float) + 0 * CX).ravel(); ch = (np.asarray(CH, float) + 0 * CX).ravel()
    if start is None: x, y, h = np.zeros_like(cx), np.zeros_like(cx), np.zeros_like(cx)
    else: x, y, h = cx.copy(), cy.copy(), ch.copy(); cx, cy, ch = [np.full_like(x, v) for v in start]
    alive = np.arange(cx.size); out = np.zeros(cx.size, bool)
    for _ in range(rounds):
        x, y, h = quarter(x, y, h, n, kind); x, y, h = x + cx, y + cy, h + ch
        good = (x * x + y * y + h * h) < bail * bail
        if not good.all(): x, y, h, cx, cy, ch, alive = x[good], y[good], h[good], cx[good], cy[good], ch[good], alive[good]
        if alive.size == 0: break
    out[alive] = True; return out.reshape(shape)


# ------------------------------------------------------------------------------------------------ measures and pictures
def world(c, x, y, h, n=2, twist=True):
    """a point of the root's coordinate -> (place, height)"""
    r, q, kap = numbers(c, n)
    with np.errstate(all='ignore'): z, hh = from_root(np.asarray(x, float) + 1j * np.asarray(y, float), np.asarray(h, float), r, kap if twist else 0.0, n)
    bad = ~(np.isfinite(z.real) & np.isfinite(z.imag) & np.isfinite(hh)); return np.where(bad, 9.0, z), np.where(bad, 9.0, hh), bad


def pages(c, lim=1.6, n=300, **kw):
    """the three pages through 0 in the root's coordinate (the spine from -1 to 1): flat, upright, across"""
    s = np.linspace(-lim, lim, n); A, B = np.meshgrid(s, s[::-1]); Z = np.zeros_like(A); out = []
    tw = kw.get('twist', True); pw = kw.get('n', 2)
    for pl in ('xy', 'xz', 'yz'):
        x, y, h = (A, B, Z) if pl == 'xy' else (A, Z, B) if pl == 'xz' else (Z, A, B)
        z, hh, bad = world(c, x, y, h, pw, tw); out.append(kept(c, z.real, z.imag, hh, **kw) & ~bad)
    return out


def walls(c, T=0.62, n=90, eps=0.006, **kw):
    """HOW WELL THE CELLS FIT. For each kind of wall, pairs of points eps either side of it -> (of the points
    either side keeps, the share one side alone keeps: all kinds together; each kind). F|U: flat cell | upright
    page's, about the spine. F|A: flat | page across's, about the arm. A|B: the page across's two diagonals.
    V|B: upright page's | page across's, about the upright. U|V: inside the upright page's cell (no wall: what the
    measure reads where nothing breaks)."""
    t, u = np.meshgrid(np.linspace(0.04, T, n), np.linspace(0.02, 0.98, n)); res = {}
    tw = kw.get('twist', True); pw = kw.get('n', 2)

    def ask(p): z, hh, bad = world(c, p[0], p[1], p[2], pw, tw); return kept(c, z.real, z.imag, hh, **kw) & ~bad

    def wall(i, j, k, big, name):
        x = (t + u * 0.6) if big else t * u * 0.98
        for si in (1, -1):
            for sj in (1, -1):
                for sk in (1, -1):
                    p = [None] * 3; q = [None] * 3
                    p[i], p[j], p[k] = si * (t + eps), sj * (t - eps), sk * x
                    q[i], q[j], q[k] = si * (t - eps), sj * (t + eps), sk * x
                    a, b = ask(p), ask(q); v = res.setdefault(name, [0, 0]); v[0] += int((a ^ b).sum()); v[1] += int((a | b).sum())
    wall(1, 2, 0, True, 'F|U'); wall(0, 2, 1, True, 'F|A'); wall(1, 2, 0, False, 'A|B'); wall(0, 1, 2, True, 'V|B'); wall(0, 2, 1, False, 'U|V')
    real = [k for k in res if k != 'U|V']
    return sum(res[k][0] for k in real) / max(1, sum(res[k][1] for k in real)), {k: round(v[0] / max(1, v[1]), 3) for k, v in res.items()}


def sheet(rows, path, gap=6):
    hs = [max(m.shape[0] for m in r) for r in rows]; W = max(sum(m.shape[1] for m in r) + gap * (len(r) - 1) for r in rows)
    im = Image.new('RGB', (W, sum(hs) + gap * (len(rows) - 1)), (255, 255, 255)); y = 0
    for r, hh in zip(rows, hs):
        x = 0
        for m in r:
            im.paste(Image.fromarray(np.repeat(np.where(m, 40, 245).astype(np.uint8)[:, :, None], 3, 2), 'RGB'), (x, y)); x += m.shape[1] + gap
        y += hh + gap
    os.makedirs(os.path.dirname(path), exist_ok=True); im.save(path)


def volume(f, lim=1.25, n=230, turn=1 + 0j):
    """f(X, Y, H) -> kept, on the grid formula.solid draws; `turn`: the direction the picture's x runs along"""
    s = np.linspace(-lim, lim, n); hs = np.linspace(-lim * 0.62, lim * 0.62, int(n * 0.62)); V = np.zeros((n, n, len(hs)), bool)
    A, B = np.meshgrid(s, s, indexing='ij'); zz = (A + 1j * B) * turn
    for j, hh in enumerate(hs): V[:, :, j] = f(zz.real, zz.imag, np.full_like(A, hh))
    return V


def solid(f, path, lim=1.25, n=230, turn=1 + 0j, views=((38, 0), (20, 60))):
    """shaded pictures of the kept shape side by side (formula.solid draws them)"""
    import formula as FM
    V = volume(f, lim, n, turn); ims = []
    for i, (el, az) in enumerate(views):
        p = path[:-4] + '_%d.png' % i; FM.solid(0j, p, lim=lim, n=n, el=el, az=az, size=(600, 420), zoom=1.25, V=V); ims.append(Image.open(p).copy()); os.remove(p)
    W = Image.new('RGB', (600 * len(ims), 420), (255, 255, 255))
    for i, im in enumerate(ims): W.paste(im, (600 * i, 0))
    W.save(path)


if __name__ == '__main__':
    t0 = time.time(); every = dict((v[0], v[1]) for v in FRACTALS.values()); every.update(MORE)
    print('%-22s %-20s %2s %7s | walls v2 %-52s | v1 turns %-6s | no twist' % ('', 'root', 'q', 'kappa', '', ''))
    for name, c in every.items():
        r, q, kap = numbers(c); a, pa = walls(c); b, _ = walls(c, how='v1'); d, _ = walls(c, twist=False)
        print('%-22s %+.4f%+.4fi %2d %+7.3f | %.3f %-58s | %.3f    | %.3f' % (name, r.real, r.imag, q, kap, a, pa, b, d))
    for k, (name, c) in FRACTALS.items():
        sheet([pages(c, how='v1', twist=False), pages(c)], os.path.join(LOOKS, 'formula2_pages_%d.png' % k))
    s = np.linspace(-2.1, 0.9, 420); t = np.linspace(-1.5, 1.5, 420); A, B = np.meshgrid(s, t[::-1]); Z = np.zeros_like(A)
    sheet([[mandel(A, B, Z), mandel(A, Z, B), mandel(Z - 0.6, A + 0.6, B)]], os.path.join(LOOKS, 'formula2_mandel_pages.png'))
    if '--solid' in sys.argv:
        for k, (name, c) in FRACTALS.items():
            r = numbers(c)[0]; solid(lambda X, Y, H: kept(c, X, Y, H, rounds=40), os.path.join(LOOKS, 'formula2_solid_%d.png' % k), turn=r / abs(r))
        solid(lambda X, Y, H: mandel(X - 0.6, Y, H, rounds=40), os.path.join(LOOKS, 'formula2_mandel.png'), lim=1.5)
    print('%.0f s' % (time.time() - t0))
