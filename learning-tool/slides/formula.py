# -*- coding: utf-8 -*-
"""formula.py : part C's test (lie.py) as ONE FORMULA FOR SPACE: one step, repeated on the point itself.

The test of slides 7 and 8 looks up, for every bulb, its three lines (spine, arm, upright) and which bulb hangs on
which. The formula looks up no bulb. It stands on one fact of the flat formula:

    one step of z*z + c carries every bulb onto the next bulb of its chain, lines and all, one to one, except the
    MIDDLE bulb (the one that holds 0), which it folds double.

So every bulb's lines are the middle bulb's three lines taken back through the formula, and a point that is followed
forward comes to them by itself. Only the middle bulb's lines are named: the three lines through 0, the spine, the
arm across it, the upright. What says where they are comes from c alone, from the path of 0 under the flat formula:
the spine itself (spine), how far the arm reaches (arm_end) and how many bulbs meet at the root (meet). The same
count of bulbs meets at the arm's ends.

THE SPINE IS THE BULB'S OWN STRAIGHT LINE, AND IN THE PLANE IT IS BENT. Laid out as a round disc with its middle at
the disc's middle, the bulb has the disc's straight line to the root for its spine (the tool's spine, lines.py, is
the same line, found by warmth). It is a straight line of the plane only for a c on the real line. For a c that is
the centre of its bulb of the Mandelbrot set (0 comes back to 0: the Basilica, the Rabbit) it leaves 0 along
e = conj(D) / |D| and bends little (the Rabbit: 0.010 off that line at most). For a c off the centre it leaves 0 in
another direction and bends much: Twisted's leaves 0 at 133.17 degrees, where e points to 77.63 and the root lies
at 92.64, and it ends 0.35 off its own direction at 0. The formula folds about the spine as it is.

THE STEP for a point (z, h), z its flat place and h its height with its sign. x: how far along the spine z's nearest
place of the spine is from 0 (towards the root +). y: how far z is from the spine, to its left +. Where the spine is
straight that is z * conj(e) = x + iy. L: the spine's length from 0 to the root. A: how far the arm's end is from
the spine. q: how many bulbs meet at each end.

    1. LIE DOWN. The smallest of |x|, |y|, |h| says which of the middle bulb's three pages the point stands beside:
           |h| smallest : the flat page.     It stays.
           |y| smallest : the upright page.  A quarter about the spine:   (x, y, h) <- (x, -h, y)
           |x| smallest : the page across.   |y| >= |h|, a quarter about the arm:   (x, y, h) <- (h, y, -x)
                                             |h| >  |y|, about the upright and the spine: (x, y, h) <- (y, -h, -x)
       The point's new flat place is the spine's place x along it, and y to the left of it. A quarter is made
       between the ends of its line (|x| < L, |y| < A, |h| < A), inside the middle bulb's own share of the full
       turn at each end: q bulbs meet there, so within 180/q degrees of the line as seen from the end. Beyond an
       end of a straight spine it is made in the bulb that stands in line with the line: there is one when q is
       even, within the same 180/q degrees on the far side. A point that gets no quarter stays as it is: another
       bulb is under it, and step 2 takes it on (see fold).
    2. PART B'S STEP (its first pick, picks.py 'far'):   z <- z*z + c,   h <- h * (2 |z| + |h|)
    3. STAND UP AGAIN, only a point that step 1 laid down about a straight spine or its arm beyond that line's
       end: (x', y', h') <- (x', h', -y'), a quarter back about the line step 2 has laid the spine and the arm
       onto. Steps 1 to 3 together are part B's step taken on the page the point stands beside instead of the flat
       page: the bulb in line has that page for its own upright page.

A point is kept if it never leaves the ball of radius BAIL. Step 1 is the test's "rotated a quarter about one of the
three lines and asked again", step 2 is "part B decides", one step of it at a time. On the flat page (h = 0) the
formula is z*z + c. For a c on the real line whose bulbs meet two at a time (the Basilica, San Marco) it is z*z + c
on the upright page as well, x + ih for z: that page is the flat page, place for place.

Folded about the straight line along e, as the formula was, Twisted and the test (lie.kept) share 0.557 of the
places either keeps; about the straight line along the spine's own direction at 0 (BENT = False), 0.625; about the
spine, 0.739. The tool's two ways of rotating (approaches 1 and 3) share 0.785 of what either keeps there.

What was tried besides (STEPS): 'top', 'side', 'near' (part B's other heights), 'ball' (squared about the upright:
the angle above the plane doubled as well) and `three` (no fold: the point is squared about the line it stands
beside; it puts the Rabbit's top pair of bulbs into the page across, not the upright page).

    import formula as FM
    FM.spine(c), FM.spine_dir(c), FM.root(c), FM.arm_end(c), FM.meet(c)   # the spine, its direction at 0, the root, the arm's reach, how many bulbs meet: from c alone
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
    """the length of the cycle 0 is drawn to (0: 0 leaves, or is drawn to no cycle of at most `most` points). On the
    edge between two bulbs of the set (San Marco, c = -0.75) 0 creeps to its cycle and never settles within tol:
    there the path is followed fifty times longer, and the length is the first p after which 0 is back a hundred
    times nearer than after any shorter count."""
    c = complex(c); z = 0j
    if c in _PERIOD: return _PERIOD[c]
    for _ in range(4000):
        z = z * z + c
        if abs(z) > 4: _PERIOD[c] = 0; return 0
    w = z
    for p in range(1, most + 1):
        w = w * w + c
        if abs(w - z) < tol: _PERIOD[c] = p; return p
    for _ in range(200000): z = z * z + c
    w = z; least = np.inf; _PERIOD[c] = 0
    for p in range(1, most + 1):
        w = w * w + c; d = abs(w - z)
        if d < 1e-4 and d < 1e-2 * least: _PERIOD[c] = p; break
        least = min(least, d)
    return _PERIOD[c]


_PERIOD = {}


def spine_dir(c):
    """the direction of the middle bulb's spine at 0, from c alone. One round of the cycle (p steps) is, near 0,
    z -> z_p + D z*z with D = 2 z_1 * 2 z_2 * ... * 2 z_(p-1) (z_j: 0 after j steps). Where 0 comes back to 0
    (z_p = 0: c the centre of its bulb of the set) a direction e is kept by the round if D e*e points along e:
    e = conj(D) / |D|. Where it does not, the spine leaves 0 in another direction, which spine() finds: Twisted
    133.17 degrees (the tool's spine: 133.00), where conj(D) points to 77.63."""
    c = complex(c); p = period(c)
    if p <= 1: return 1 + 0j
    if spine(c) is not None: return _SPINE[c][1]
    z = c; D = 1 + 0j
    for _ in range(1, p): D *= 2 * z; z = z * z + c
    return D.conjugate() / abs(D)


def _round(c, p, w):
    """one round of the cycle from w, and how much it stretches there -> (f^p(w), its derivative)"""
    v = w; d = 1 + 0j
    for _ in range(p): d *= 2 * v; v = v * v + c
    return v, d


def _round2(c, p, w):
    """one round of the cycle from w -> (f^p(w), its derivative, its second derivative)"""
    v = w; d = 1 + 0j; dd = 0j
    for _ in range(p): dd = 2 * d * d + 2 * v * dd; d *= 2 * v; v = v * v + c
    return v, d, dd


def _newton(c, p, w, most=80, tol=1e-14):
    """Newton's method for f^p(w) = w from w -> the answer it settles near (None: it settles on none)"""
    for _ in range(most):
        v, d = _round(c, p, w)
        if d == 1 or not np.isfinite(abs(v)): break
        w, was = w - (v - w) / (d - 1), w
        if abs(w - was) < tol: break
    v, d = _round(c, p, w)
    return complex(w) if np.isfinite(abs(v)) and abs(v - w) < 1e-6 else None


def root(c):
    """the middle bulb's root (where its spine ends, the internal ray 0). The round of the cycle (p steps) leaves it
    where it is, f^p(w) = w, and it does not draw its neighbourhood in. Newton's method is started from e / |D|
    (where the round's first part D z*z alone has the root) and from 30 places along e; of the answers that are
    not drawing in and lie within 45 degrees of e, the root is the one nearest 0. (Started from e / |D| alone,
    Newton's method lands on the bulb's own drawing-in point when c is near the edge of its bulb of the set:
    c = -0.76 gave -0.6, the root is -0.505.) Where bulbs meet at the root it goes round in fewer steps than
    the bulb; asked that way it is a plain answer, found to the last digit also where the bulbs only touch
    (San Marco, c = -0.75), which the round of p steps cannot give."""
    c = complex(c); p = period(c)
    if p <= 1: return complex(0.5 - np.sqrt(0.25 - c + 0j))         # (one bulb alone: the place the flat formula leaves where it is)
    if c in _ROOT: return _ROOT[c]
    z = c; D = 1 + 0j
    for _ in range(1, p): D *= 2 * z; z = z * z + c
    e = D.conjugate() / abs(D); found = []
    for t in [1.0 / abs(D)] + list(np.linspace(0.05, 1.5, 30)):
        w = _newton(c, p, t * e)
        if w is None: continue
        for m in range(1, p):
            if p % m or abs(_round(c, m, w)[0] - w) > 1e-2: continue
            w = _newton(c, m, w) or w; break
        if abs(_round(c, p, w)[1]) < 1 - 1e-6: continue             # the bulb's own drawing-in point
        if (w * e.conjugate()).real < abs(w) * math.cos(math.pi / 4): continue
        found.append(w)
    _ROOT[c] = min(found, key=abs) if found else complex(e / abs(D)); return _ROOT[c]


_ROOT = {}


def meet(c):
    """how many bulbs of the cycle meet at the middle bulb's root: the cycle's length over the root's own (the
    Basilica 2, the Rabbit 3, Twisted 4; 1 where the middle bulb hangs on nothing of its cycle)"""
    c = complex(c); p = period(c); w = root(c); v = w
    for m in range(1, p + 1):
        v = v * v + c
        if abs(v - w) < 1e-9: return p // m
    return 1


def arm_end(c):
    """how far the middle bulb's arm reaches from 0 (its internal rays 1/4 and 3/4, across the spine at 0). The round
    of the cycle takes the arm's ends to the spine's far end, f^p(w) = -root. Newton's method is started from
    i e sqrt(L / |D|) (where the round's first part D z*z alone has the end) and from 40 places along i e; of the
    answers within 45 degrees of the arm, the end is the one nearest 0. The same q bulbs meet there as at the
    root: the round lays the end's neighbourhood onto the root's without folding it."""
    c = complex(c); p = period(c)
    if p <= 1: return np.inf
    if c in _ARM: return _ARM[c]
    _ARM[c] = abs(arm_place(c) or np.inf); return _ARM[c]


def arm_place(c):
    """the end of the middle bulb's arm as a place (None: none found), see arm_end"""
    c = complex(c); p = period(c)
    r = root(c); z = c; D = 1 + 0j
    for _ in range(1, p): D *= 2 * z; z = z * z + c
    e = D.conjugate() / abs(D); found = []
    for t in [math.sqrt(abs(r) / abs(D))] + list(np.linspace(0.03, 1.5, 40)):
        w = 1j * e * t
        for _ in range(80):
            v, d = _round(c, p, w)
            if d == 0 or not np.isfinite(abs(v)): break
            w, was = w - (v + r) / d, w
            if abs(w - was) < 1e-14: break
        v, d = _round(c, p, w)
        if not np.isfinite(abs(v)) or abs(v + r) > 1e-9: continue
        if abs((w * (1j * e).conjugate()).real) < abs(w) * math.cos(math.pi / 4): continue
        found.append(w)
    return min(found, key=abs) if found else None


_ARM = {}
ARM_END = 'line'                     # where the quarters about the arm and the upright end: 'line' (the rule of fold), or one that was tried: 'none', 'slab', 'cone', 'place'
BENT = True                          # the fold is made about the bent spine where the spine is bent (chart); False: about the straight line along spine_dir
BEYOND_BENT = 'nothing'              # the same where the spine is bent: 'nothing' (no quarter beyond any end, the upright's too), or one that was tried: 'none' (the upright's quarter goes on)
BEYOND = 'up'                        # the spine and the arm beyond their ends, in the bulb in line: 'up' (the rule of fold), or one that was tried: 'none' (no quarter), 'stay' (the point stays down)


# ------------------------------------------------------------------------------------------------ the bent spine
def _mob(M, u): return (M[0, 0] * u + M[0, 1]) / (M[1, 0] * u + M[1, 1])


def _to0(a, one):
    """the turn of the round disc onto itself that takes a to its middle and `one` to 1, as a matrix"""
    M = np.array([[1, -a], [-a.conjugate(), 1]], complex); k = 1 / _mob(M, one); return np.array([[k, -k * a], [-a.conjugate(), 1]], complex)


def drawn(c):
    """the middle bulb's drawing-in point (the point of the cycle 0 is drawn to that lies in the middle bulb) and how
    much one round draws in there, mu (0 where c is the centre of its bulb of the set, 1 in size on that bulb's edge)"""
    c = complex(c); p = period(c); z = 0j
    for _ in range(4000 * max(p, 1)): z = z * z + c
    best = None
    for _ in range(max(p, 1)):
        w = _newton(c, p, z) if p else None; w = z if w is None or abs(w - z) > 1e-2 else w
        if best is None or abs(w) < abs(best): best = w
        z = z * z + c
    return best, (_round(c, p, best)[1] if p else 0j)


def _layout(c, p, D, r, z0, mu, drho=0.1, eps=0.02):
    """the middle bulb's spine from 0 to the root, and its direction at 0 -> (places, direction).

    THE BULB AS A ROUND DISC. The bulb is laid out as a round disc, its middle 0 at the disc's middle and its root
    at 1. F lays the disc onto the bulb. The spine is the disc's straight line from -1 to 1: the places F(t), t
    from 0 to 1, and the same through 0 (F is odd: the round does not tell z from -z). On the disc one round is
        b(w) = M(w*w),   M a turn of the disc onto itself,   F(b(w)) = round(F(w)).
    M is named by mu alone: b is the round's model u (u + mu) / (1 + conj(mu) u) seen from its folding point,
    turned to have its place that stays, on the edge, at 1. For a centre (mu = 0) b(w) = w*w.

    F NEXT TO THE DRAWING-IN POINT. Disc and plane are both drawn in by mu there (w0 on the disc, z0 in the plane),
    so the path of 0 in the plane over the path of 0 on the disc gives how F stretches there, F1, and the rule
    above, taken twice over at w0, how it bends, F2. Where c is the centre or next to it (w0 within 0.001 of the
    disc's middle) F is read off at the middle instead: there the round is D z*z and b is M'(0) w*w, so F
    stretches by M'(0) / D, and it does not bend (it is odd). For a centre that is 1 / D.

    F ON THE STRAIGHT LINE. A place t of the line is taken round after round on the disc until it lies next to w0
    (within eps, as the disc measures; n rounds). There F is known. F(t) is the place of the plane the same n
    rounds take there: Newton's method, started from the place found for the t before (the first from 0 along
    the direction the fold at 0 gives). t goes out by steps of drho as the disc measures, until F(t) is at the
    root: the disc's last hair's breadth is most of the way in the plane (Twisted: the last 0.08 of the spine is
    the disc's last millionth), so t is kept as 1 - t."""
    if abs(mu) < 1e-12: M = np.eye(2, dtype=complex); w0 = 0j
    else:
        uc = -mu / (1 + math.sqrt(1 - abs(mu) ** 2)); ur = (1 - mu) / (1 - mu.conjugate()); vb = uc * (uc + mu) / (1 + mu.conjugate() * uc)
        T0 = _to0(uc, ur); M = T0 @ np.linalg.inv(_to0(vb, ur)); w0 = _mob(T0, 0j)
    al, be, ga, de = M.ravel(); det = al * de - be * ga
    b = lambda w: (al * w * w + be) / (ga * w * w + de); db = lambda w: det / (ga * w * w + de) ** 2 * 2 * w
    ddb = lambda w: -8 * ga * det * w * w / (ga * w * w + de) ** 3 + 2 * det / (ga * w * w + de) ** 2
    if abs(w0) < 1e-3: w0 = z0 = 0j; G1 = F0 = det / (de * de) / D; G2 = 0j     # read off at the middle
    else:
        V = [0j]; A = [0j]                                                    # the path of 0: in the plane, on the disc
        while abs((A[-1] - w0) / (1 - w0.conjugate() * A[-1])) > 1e-3 and len(A) < 200000: V.append(_round(c, p, V[-1])[0]); A.append(b(A[-1]))
        rho = (V[-1] - z0) / (A[-1] - w0); v2 = _round(c, p, V[-1])[0]; a2 = b(A[-1])
        F1 = ((v2 - z0) / (a2 - w0) - mu * rho) / (1 - mu) if abs(a2 - w0) > 1e-10 else rho
        F2 = (_round2(c, p, z0)[2] * F1 * F1 - F1 * ddb(w0)) / (mu * mu - mu)
        Fa = F1 + F2 * (A[-1] - w0)                                           # how F stretches where 0 first comes to, b(0)
        for j in range(len(A) - 2, 0, -1): Fa = Fa * db(A[j]) / _round(c, p, V[j])[1]
        g = 1 - abs(w0) ** 2; G1 = F1 * g; G2 = g * (F2 * g - 2 * w0.conjugate() * F1)
        F0 = np.sqrt(Fa * det / (de * de) / D)                                # the fold at 0: round = D z*z, b = M'(0) w*w
        if (F0 * r.conjugate()).real < 0: F0 = -F0
    near = lambda w: (w - w0) / (1 - w0.conjugate() * w)                      # the disc seen from where F is read off

    def where(sig):
        """the disc's place 1 - sig, n rounds on -> (n, the place of the plane F has for it there)"""
        n = 0; w = 1 - sig
        while abs(near(w)) > eps and n < 100000: sig = (al - ga) * sig * (2 - sig) / (ga * (1 - sig) ** 2 + de); w = 1 - sig; n += 1
        s = near(w); return n, z0 + G1 * s + G2 * s * s / 2

    pts = [0j]; rho = 0.0
    while len(pts) < 3000:
        rho += drho; sig = 2 / (math.exp(rho) + 1); n, tg = where(sig); z = F0 * (1 - sig) if len(pts) == 1 else 2 * pts[-1] - pts[-2]
        for _ in range(60):
            v = z; d = 1 + 0j
            for _ in range(n * p): d *= 2 * v; v = v * v + c
            if d == 0 or not np.isfinite(abs(v)): break
            z, was = z - (v - tg) / d, z
            if abs(z - was) < 1e-13: break
        pts.append(z)
        if abs(z - r) < 2e-3 or abs(z + r) < 2e-3: break
    pts = np.array(pts)
    if abs(pts[-1] + r) < abs(pts[-1] - r): pts = -pts; F0 = -F0                # (the other half was followed)
    return pts, F0


def spine(c):
    """the middle bulb's spine from 0 to its root as places of the plane, from c alone (None: the straight line along
    e: c on the real line, or no chain of bulbs). The spine is the middle bulb's own straight line: the bulb laid
    out as a round disc, the middle at the disc's middle, it is the disc's straight line to the root (_layout). In
    the plane it is bent, a little where c is the centre of its bulb of the set (the Rabbit: 0.010 off the straight
    line along e at most) and much where it is not (Twisted: 0.35). Its other half is this half through 0.

    Where c lies on the edge of its bulb of the set (one round draws in by less than 1 in 200) the bulb has no
    drawing-in point to start from. There the path of 0 itself runs along the spine to the root: the places 0
    comes to, round after round, and then the root.

    Checked against the spine the tool draws by warmth (lines.py), for three fractals whose c is off the centre.
    The furthest a place of one spine lies from the other: Twisted 0.0002, c = 0.26845+0.54255i 0.0009,
    c = -0.1+0.75i 0.0001 (the bulbs are 1.1 long)."""
    c = complex(c)
    if c in _SPINE: return _SPINE[c][0]
    p = period(c); out = (None, None)
    if p > 1 and abs(c.imag) > 1e-12:
        z = c; D = 1 + 0j
        for _ in range(1, p): D *= 2 * z; z = z * z + c
        r = root(c); v = z; z0, mu = drawn(c)
        if abs(mu) < 0.995: out = _layout(c, p, D, r, z0, mu)
        else:
            pts = [0j, v]
            for _ in range(600):
                w = _round(c, p, pts[-1])[0]
                if abs(w - r) >= abs(pts[-1] - r) or abs(w - r) < 2e-3: break
                pts.append(w)
            out = (np.array(pts[:1] + pts[1::max(1, len(pts) // 60)] + [r]), v / abs(v))
        out = (out[0], complex(out[1] / abs(out[1])))
    _SPINE[c] = out; return out[0]


_SPINE = {}


class Chart:
    """the places beside a bent spine: how far along it and how far to its left. The spine is drawn through the
    places of spine(c), on to the root, and through 0 to the far end."""
    def __init__(self, c, pts=None, step=0.002):
        from scipy.interpolate import CubicSpline
        from scipy.spatial import cKDTree
        c = complex(c); P = np.asarray(spine(c) if pts is None else pts, complex); r = root(c); P = np.r_[P[np.abs(P - r) > 2e-3], r]
        Q = np.r_[-P[:0:-1], P]; t = np.r_[0.0, np.cumsum(np.abs(np.diff(Q)))]; cs = CubicSpline(t, np.c_[Q.real, Q.imag])
        z = cs(np.linspace(0, t[-1], int(t[-1] / (step / 4)) + 1)); z = z[:, 0] + 1j * z[:, 1]; s = np.r_[0.0, np.cumsum(np.abs(np.diff(z)))]
        self.long = s[-1]; self.half = self.long / 2; self.s = np.linspace(0, self.long, int(self.long / step) + 1)
        self.z = np.interp(self.s, s, z.real) + 1j * np.interp(self.s, s, z.imag); self.kd = cKDTree(np.c_[self.z.real, self.z.imag])

    def of(self, p):
        """-> (x: how far along the spine from 0, towards the root +; y: how far to the left of it; ok: not beyond an end)"""
        zz, s = self.z, self.s; flat = np.asarray(p, complex).ravel(); _, i = self.kd.query(np.c_[flat.real, flat.imag]); n = len(zz)
        best = np.full(len(flat), np.inf); bs = np.zeros(len(flat)); bd = np.zeros(len(flat))
        for a in (np.maximum(i - 1, 0), np.minimum(i, n - 2)):
            e = zz[a + 1] - zz[a]; t = np.clip(((flat - zz[a]) * np.conj(e)).real / np.abs(e) ** 2, 0, 1); off = flat - zz[a] - t * e; dist = np.abs(off); better = dist < best
            best = np.where(better, dist, best); bs = np.where(better, s[a] + t * (s[a + 1] - s[a]), bs); bd = np.where(better, np.where((np.conj(e) * off).imag >= 0, dist, -dist), bd)
        return bs - self.half, bd, (bs > 1e-9) & (bs < self.long - 1e-9)

    def at(self, x):
        """the spine's place x along it, and the direction to its left there"""
        s = np.clip(np.asarray(x, float) + self.half, 0, self.long); g = 3 * (self.s[1] - self.s[0])
        f = lambda k: np.interp(k, self.s, self.z.real) + 1j * np.interp(k, self.s, self.z.imag)
        d = f(np.clip(s + g, 0, self.long)) - f(np.clip(s - g, 0, self.long)); return f(s), 1j * d / np.maximum(np.abs(d), 1e-30)


def chart(c):
    """the Chart of c's bent spine (None: the spine is straight)"""
    c = complex(c)
    if c not in _CHART: _CHART[c] = None if spine(c) is None else Chart(c)
    return _CHART[c]


_CHART = {}


def measures(c):
    """L, A, q as the fold has them: the spine's length from 0 to the root, how far the arm's end is from the spine,
    how many bulbs meet at each end"""
    c = complex(c)
    if period(c) <= 1: return np.inf, np.inf, 1                      # (no chain of bulbs: nothing ends the lines)
    Ch = chart(c); w = arm_place(c)
    if Ch is None: return abs(root(c)), arm_end(c), meet(c)
    return Ch.half, (np.inf if w is None else abs(float(Ch.of(np.array([w]))[1][0]))), meet(c)


# ------------------------------------------------------------------------------------------------ the step
def fold(x, y, h, L=np.inf, q=2, u=None, t=None, s=None, A=np.inf, beyond=None):
    """step 1: the point lies down onto the flat page about the middle bulb's line it stands beside -> (x, y, h laid
    down; up: True where the point is stood up again after step 2). x, y: along the spine and to its left, measured
    on the spine where it is bent (Chart). L: how far the bulb's root is from 0 along the spine (the spine's ends);
    A: how far its arm reaches; q: how many bulbs meet at each of these ends. beyond: BEYOND for this call. A quarter is made
    where the middle bulb is the bulb under the point and the quarter lays the point over the middle bulb again:
    between the line's ends, inside the middle bulb's own share of the full turn at each end. That share is 1/q of
    the turn: within 180/q degrees of the line as seen from that end (q = 2: all that lies between the ends; q = 1:
    nothing hangs on the end, between the ends alone).

    BEYOND AN END a quarter is made in the one bulb that stands in line with the line. There is such a bulb when q
    is even, and it fills the same 180/q degrees about the line on the far side of the end. The line is that bulb's
    own spine, so the page through it is that bulb's upright page too:
        the upright   the quarter goes on (the bulb in line stands on top of the upright; nothing flat is under it).
        the spine,    the point is laid down for step 2 alone and stood up again after it (`up`): step 2 is taken on
        the arm       the page the point stands beside. The place on that page is squared as the flat formula
                      squares a flat place, and how far the point is from the page follows part B's law. Without
                      this the bulb in line is carried by part B's step on the flat page, whose height is right
                      for a low point only: h (2|x| + |h|) and x*x + c, where the page itself gives 2 x h and
                      x*x - h*h + c. For a c on the real line (q = 2) the upright page then is the flat page, place
                      for place, and so is the page across beside the arm (San Marco, 600 x 600 places on each:
                      4936 and 580 places differed, now none).
    Everywhere else another bulb is under the point: step 2 takes the point on, and the fold is made once it comes
    over the middle bulb.

    Tried in place of this rule for the arm and the upright (ARM_END), space as against() and against_space() give
    it, both of either, for the Basilica, the Rabbit, and the fractals of c = 0.2819+0.5301i (q = 4) and
    -0.5044+0.5628i (q = 5), before the spine and the arm went on beyond their ends: no end at all 0.843, 0.844,
    0.798, 0.730 (chunks of the neighbouring bulbs stand up on the page across); between the ends ('slab') 0.841,
    0.857, 0.847, 0.777; the share at each end without the bulb in line ('cone') 0.841, 0.861, 0.869, 0.792 (the
    Basilica loses the bulb on top of its upright); 'line' 0.843, 0.861, 0.869, 0.792. Tried for the spine beyond
    its end (BEYOND): the quarter goes on and the point stays down ('stay': the Basilica as 'up', Twisted 0.433 in
    space where 'up' has 0.549)."""
    u = UP if u is None else u; t = ARM if t is None else t; s = SIDE if s is None else s
    a, b, d = np.abs(x), np.abs(y), np.abs(h)
    flat = (d <= a) & (d <= b); xz = ~flat & (b <= a); yz = ~flat & ~xz; arm = yz & (b >= d); up = yz & ~arm
    beyond = BEYOND if beyond is None else beyond
    half = math.pi / q; co, si = math.cos(half), math.sin(half); line = (q % 2 == 0) and beyond not in ('none', 'nothing'); on = np.zeros(np.shape(a), bool)
    if np.isfinite(L):
        rr = np.sqrt(y * y + h * h); far_ = (a >= L) & (rr * co <= (a - L) * si) if line else False
        on = on | (xz & far_); xz = xz & (((a < L) & (rr * co <= (L - a) * si)) | far_)
    if np.isfinite(A) and ARM_END == 'line':
        rr = np.sqrt(x * x + h * h); far_ = (b >= A) & (rr * co <= (b - A) * si) if line else False
        on = on | (arm & far_); arm = arm & (((b < A) & (rr * co <= (A - b) * si)) | far_); rr = np.sqrt(x * x + y * y)
        up = up & (((d < A) & (rr * co <= (A - d) * si)) | ((q % 2 == 0) & (beyond != 'nothing') & (d >= A) & (rr * co <= (d - A) * si)))
    elif np.isfinite(A) and ARM_END == 'place':
        arm = arm & (b < A) & (np.sqrt(x * x + h * h) * co <= (A - b) * si); up = up & (b < A) & (a * co <= (A - b) * si)
    elif np.isfinite(A) and ARM_END != 'none':
        arm = arm & (b < A); up = up & (d < A)
        if ARM_END == 'cone':
            arm = arm & (np.sqrt(x * x + h * h) * co <= (A - b) * si); up = up & (np.sqrt(x * x + y * y) * co <= (A - d) * si)
    X = np.where(arm, t * h, np.where(up, s * y, x))
    Y = np.where(xz | up, -u * h, y)
    H = np.where(xz, u * y, np.where(arm, -t * x, np.where(up, -u * s * x, h)))
    return X, Y, H, (on if beyond == 'up' else np.zeros(np.shape(a), bool))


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
    """the whole step without c where the spine is the straight line along e, in the frame of e: the fold and then
    STEPS[name] (or a step of BARE, or a function). Where the spine is bent kept() makes the step itself (_kept_bent)."""
    if callable(name): return name
    if name in BARE: return BARE[name]
    g = STEPS[name]; one = period(c) <= 1; L = np.inf if one else abs(root(c)); q = 1 if one else meet(c)   # (no chain of bulbs: nothing ends the lines)
    A = np.inf if one else arm_end(c)                                 # (measures(c) where the spine is straight)

    def whole(x, y, h):
        X, Y, H, up = fold(x, y, h, L, q, A=A); a, b, d = g(X, Y, H)
        return a, np.where(up, UP * d, b), np.where(up, -UP * b, d)       # (stood up again: the quarter about the spine's image, back)
    return whole


def kept(c, X, Y, H, step=None, e=None, rounds=ROUNDS, bail=BAIL):
    """the points of space over the places X + iY of the fractal's own plane at the heights H -> kept (bool)"""
    c = complex(c); name = STEP if step is None else step
    if e is None and BENT and name in STEPS and chart(c) is not None: return _kept_bent(c, X, Y, H, STEPS[name], rounds, bail)
    e = complex(spine_dir(c) if e is None else e); e2 = e * e
    step = step_of(name, c)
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


def _kept_bent(c, X, Y, H, g, rounds=ROUNDS, bail=BAIL):
    """kept() where the middle bulb's spine is bent: step 1 is made in the spine's own measure, x how far along the
    spine from 0 and y how far to the left of it, square to it (Chart). The quarters are the same quarters: a point
    laid down about the spine comes to lie at the spine's place x, to its side by its old height. L is the spine's
    length from 0 to the root, A how far the arm's end lies from the spine. Step 2 is the same step. No quarter is
    made beyond an end, the upright's neither (BEYOND_BENT): the bulb in line there has a bent spine of its own, and
    a point laid down beyond the upright's end comes to lie further from the spine than the bulb is wide, where
    "to the left of the spine" names no place of the bulb (c = 0.26845+0.54255i, formula_look's grid: 1432 kept
    places further than 0.056 from the test's solid with that quarter, 168 without; 0.818 and 0.823 in space).

    Measured against the test (against_space, both of either; the pages of against for Twisted): Twisted 0.739
    (pages 0.935, 0.782, 0.681), where the fold about the straight line along the spine's direction at 0 has 0.625
    and about the line along conj(D), as the formula was, 0.557 (pages 0.935, 0.461, 0.708). The Rabbit 0.864
    (straight 0.862).
    c = 0.2819+0.5301i 0.871 (0.866), c = -0.5044+0.5628i 0.792 (0.792), c = 0.26845+0.54255i 0.823 (0.701 along
    conj(D)), c = -0.1+0.75i 0.830 (0.774 along conj(D)); the last four on formula_look's grid."""
    Ch = chart(c); L, A, q = measures(c)
    X = np.asarray(X, float); shape = X.shape; z = (X + 1j * np.asarray(Y, float)).ravel(); h = (np.asarray(H, float) + 0 * X).ravel().copy()
    alive = np.arange(z.size); out = np.zeros(z.size, bool); reach = L + (A if np.isfinite(A) else L)
    for _ in range(rounds):
        near = np.abs(z) < reach
        if near.any():
            i = np.nonzero(near)[0]; x, y, ok = Ch.of(z[i]); x2, y2, h2, _up = fold(x, y, h[i], L, q, A=A, beyond=BEYOND_BENT)
            mv = ok & ((x2 != x) | (y2 != y) | (h2 != h[i])) & (np.abs(x2) < L)
            if mv.any(): j = i[mv]; at, left = Ch.at(x2[mv]); z[j] = at + y2[mv] * left; h[j] = h2[mv]
        a, b, d = g(z.real, z.imag, h); z = a + 1j * b + c; h = d
        ok = (z.real * z.real + z.imag * z.imag + h * h) < bail * bail
        if not ok.all(): z, h, alive = z[ok], h[ok], alive[ok]
        if alive.size == 0: break
    out[alive] = True
    return out.reshape(shape)


def cut(c, plane, step=None, e=None, frame=None, lim=1.0, n=420, rounds=ROUNDS):
    """a cut through 0: plane 'xy' (flat), 'xz' (upright over the spine), 'yz' (across). `frame`: the direction the
    cut's x runs along (else e)."""
    f = complex((spine_dir(c) if e is None else e) if frame is None else frame)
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


def solid(c, path, step=None, e=None, lim=1.6, n=300, rounds=36, el=38.0, az=0.0, size=(900, 620), zoom=1.0, V=None):
    """a shaded picture of the kept shape: the volume on a grid, lit, seen from el degrees above the plate; az rotates the plate"""
    from scipy import ndimage as ndi
    s = np.linspace(-lim, lim, n); hs = np.linspace(-lim * 0.62, lim * 0.62, int(n * 0.62))
    if V is None:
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
