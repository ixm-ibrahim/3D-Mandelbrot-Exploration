# -*- coding: utf-8 -*-
"""across.py : the line across a bulb (its yz bulbs) on EVERY bulb, from the one rule of part C.

A BULB'S OWN COORDINATES (own.py). Every bulb is laid onto a round disc: its root at 1, its far end at -1, the
roots of its 90 bulbs at i and -i, and the place the formula's own count gives to every bulb on its edge at that
angle. Its SPINE is the disc's line from -1 to 1, its ARM the line from -i to i (a curve in the flat picture, for a
bulb that is not round), its MIDDLE where they cross. For the Basilica and the Rabbit one round of the formula
squares these coordinates and a step onto the middle bulb keeps them (own.check_square, own.check_step): the
coordinates are the formula's own count of a bulb, not a table made beside it.

THE ONE RULE. A bulb has three pages through its middle, at right angles: the flat page (xy), the page through its
spine and straight up (xz), the page through its arm and straight up (yz). Where two pages cross they hold the same
places:

    xz crosses xy along the spine    the xz page is the flat page rotated a quarter about the spine: the vertical
                                     bulbs (wish.py's standing up; part C's slide 1)
    yz crosses xy along the arm      next to the plate the yz page is the flat page rotated a quarter about the arm
    yz crosses xz along the upright  next to the top the yz page is the xz page rotated a quarter about the upright

The spine takes the whole page because a quarter about it sends 0 bulbs to 0 bulbs and 90 bulbs to 90 bulbs. A
quarter about the arm or the upright would send a 0 bulb to where a 90 bulb stands: so each of them takes only its
own half of the way, and the two halves meet in the 45 bulb. (That is the line across as its slide tells it: from
the flat 90 bulb to the upright one, 90 -> 45 -> 90.)

ONE FORMULA FOR THE THREE. Standing a bulb up is a rotation about its spine by any angle (Scene.stand, by the
picture's approach: its slides along the spine included). The arm rotated about the spine by the angle psi draws
the surface the line across lies in:

    X(rho, psi) = the arm's place at rho (0: the middle, 1: the 90 bulb's root), rotated psi about the spine

It is the flat arm at psi = 0 and the upright arm at psi = 90 degrees, in the approach's own warped space, and
between them it goes over from the one space to the other. The flat edge between a 90 bulb and the 45 bulb next to
it is set on X by the edge's own angle: the bulb that hangs delta from the 90 bulb on the flat edge stands delta
from that 90 bulb on the line, rho = 1. A side bulb is set whole, with all that hangs on it (a similarity: its root
on the ring rho = 1, its length along the ring as it has along the flat edge).

THE BODY OF THE LINE is the same rotation of the places BESIDE the arm (strips of the bulb's own page):

    a place of the body, rho out and lam round its quarter in own coordinates, at the height h
        -> the bulb's place that lies rho out along the arm and h / scale beside it (own coordinates; scale:
           how long one unit of them is at the place, own.scale), rotated psi about the spine

with psi = 1 - lam next to the plate and lam next to the top. In own coordinates that is the quarter about the arm
(or the upright) itself: the height goes beside the arm, and the angle round the middle becomes the angle about
the spine. Because it is a rotation of a page, places that lie side by side in the page lie side by side in the
line: the body does not crease. Turned round (back) it says, for a point of space, which place of the body at which
height stands there: lie.py's test.

CROSSING QUARTERS. Of the four quarters of a line, two are one rotation from end to end: the flat 90 bulb is the
one that stands upright there. The other two cross over to the upright bulb the OTHER side's 90 bulb gave. A bulb
that is the same on both sides of its spine does that by itself (rotated the other way round, the mirror image).
For any other bulb (Twisted's) the two ends differ, and the quarter is shifted over from the one to the other: by
nothing next to the plate, by all of the difference at the top (surface, _strip). That shift is the one thing here
that is chosen and not derived, and near the top it lays about 1 in 100 of such a quarter's places over others.

EVERY BULB. Nothing here is fitted to a bulb: the middle, the arms and the edge's angles are the bulb's own
coordinates, the rotation is the Scene's own. A bulb of an upright copy has its line the same way: the copy's chain
of bulbs is stood up first (chain), then the last bulb's arm is rotated about its spine inside that copy.

THE MANDELBROT SET'S HEART has its line like any bulb: its middle is c = 0, its arm the curve from there to the
roots of its 90 bulbs at 0.25 + 0.5i and 0.25 - 0.5i. One thing is its own: the part of the heart in front of its
cusp has no place on the spine to stand over, and the Scene stands all of it on the edge over the cusp. The line
across is the rotation of that standing, so next to the cusp its body is pressed thin, and a few places of it lie
over others there.

    import across as AC
    AC.has(G, b, way)                  # does body b have a line across (a middle with a bulb over and under it)
    AC.put(Sc, (b,), a=1.0)            # draws the line across of the flat bulb b into the Scene
    AC.put(Sc, (c, b), a=1.0)          # ... of bulb b as it stands in the upright copy of bulb c
    AC.put_all(Sc, a=1.0, depth=2)     # on every bulb of the flat fractal and of the upright copies of the spine
    AC.ring(Sc, chain, side, up, n)    # the ring (rho = 1) of one quarter of the line, for a red line
"""
import math
import numpy as np
import wish as W
import rules as R
import skin
import own as OW

RHO = np.linspace(0.0, 1.3, 53)      # the arm's places a surface is known at (1: the root of the bulb over the middle)
NPSI = 31                            # ... and the angles of a quarter
GRID = 72                            # a bulb's standing at those angles is known at this many places along the bulb's longer side
HALF_NEAR = 0.02                     # a side bulb this near the middle of a quarter (lam 1/2) is the 45 bulb: set once
FIN_FROM = 0.3                       # the body's own places are laid from this far out (nearer the middle they lie inside the solid)
SIZE = (0.6, 1.35)                   # a side bulb is set no smaller and no larger than this against the flat fractal
FIN_MESH = 1.0 / 3.0                 # the body of a line is smooth: the 3D view's surface of it takes every third of the places a side bulb's takes
                                     # (wish.laid_stride). A page holds a ninth of the places for it; the bodies were nine tenths of what the lines took
CELLS = 10                           # a side bulb of fewer places of the grid than this is left out of a picture (it could not be seen)
LEAST = 0.05                         # a bulb whose spine is shorter than this (units) gets no line across in a picture of the whole fractal


def src(G, b, way=skin.WAY):
    """body b's 90 bulbs, the ends of its spine and the angles of its edge (skin.source) with its own coordinates
    ('_chart': own.chart) -> None: no line across. They are the flat fractal's own and the same for every approach;
    skin.source reads them through approach 2's or 3's tables, so a picture of approach 1 reads them through
    approach 3's. The MIDDLE of a bulb is where its own coordinates are 0 (So['_chart']['M']): for a bulb that is
    the same on both sides of its arm that is halfway between the roots of its two 90 bulbs, where skin.source has
    it; for the Mandelbrot set's heart it is the point 0, and skin.source is given it."""
    w = int(way) if int(way) >= 2 else skin.WAY; b = int(b)
    if b not in G['bodies']: return None
    C = OW.chart(G, b, w)
    if C is None: return None
    So = skin.source(G, b, w)
    if So is None: So = skin.source(G, b, w, middle=C['M'])
    if So is not None and '_chart' not in So: So['_chart'] = C
    return So


def has(G, b, way=skin.WAY):
    """does body b have a line across: a middle with a bulb over it and a bulb under it"""
    try: return b in G['bodies'] and src(G, b, way) is not None
    except Exception: return False


def _rooted(G, b, So):
    """the side bulbs of body b in the order of skin.source's rows -> their body numbers"""
    Bd = G['bodies'][b]; near = skin.SAME_AT * G['step']; R = So['R']
    return [int(q) for q, at, kind in Bd['kids'] if kind == 'side' and min(abs(at - R[1]), abs(at - R[-1])) > near]


def _stood(Sc, chain, P, t, a=1.0, back=False, labs=None, h=0.0):
    """the places of space (plate places P with the heights h) of the last body of the chain, rotated t quarters about
    that body's spine inside the copy the bodies before it give (each stood upright) -> (x, y, z). back: rotated the
    other way round. labs: the number of the body each place belongs to (without it: the body itself)."""
    b = int(chain[-1]); P = np.asarray(P, complex); q = P; h = np.broadcast_to(np.asarray(h, float), P.shape)
    if labs is None: labs = np.full(P.shape, b, np.int64)
    put, Sc._put = Sc._put, None                                            # (asked from inside a graft: the standing alone)
    try:
        if t != 0.0: q, h = Sc.stand((b,), (float(t),), a, P, labs, h)
        if back: h = -np.asarray(h)
        if len(chain) > 1: q, h = Sc.stand(tuple(chain), (1.0,) * (len(chain) - 1) + (0.0,), a, q, labs, h)
    finally: Sc._put = put
    return np.stack([np.real(q), np.imag(q), np.asarray(h, float)], -1)


def _arm(So, side):
    """the arm of the bulb on `side` at the places RHO: where its own coordinates are 0 along the spine (own.arm),
    from the middle to the root of the 90 bulb (rho 1: that root itself) and straight on past it"""
    C = So['_chart']; z = OW.arm(C, side, RHO); return z + np.clip(RHO, 0.0, 1.0) * (So['R'][side] - complex(OW.arm(C, side, np.array([1.0]))[0]))


def _carry(Sc, chain, x, a=1.0):
    """places of space of the chain's last body (x, y, height) as the bodies before it in the chain stand them (each upright) -> (x, y, z)"""
    if len(chain) < 2: return x
    b = int(chain[-1]); sh = x.shape[:-1]; q = (x[..., 0] + 1j * x[..., 1]).ravel(); put, Sc._put = Sc._put, None
    try: q, h = Sc.stand(tuple(chain), (1.0,) * (len(chain) - 1) + (0.0,), a, q, np.full(q.shape, b, np.int64), x[..., 2].ravel())
    finally: Sc._put = put
    return np.stack([np.real(q), np.imag(q), np.asarray(h, float)], -1).reshape(sh + (3,))


def _smooth(w): return w * w * (3.0 - 2.0 * w)


def standing(Sc, b, a=1.0):
    """body b's places rotated about its spine at the angles of a quarter, as the Scene stands a bulb up (before any
    bulb it hangs in is stood up): a table -> {'S': [angle, down, across] (x, y, height) at the places of a grid
    that holds the bulb, 'D': what a crossing quarter needs (_strip): at each place, how far the place with the same
    own coordinates on the OTHER side of the spine stands, upright, from this place's upright mirror image (0 for a
    bulb that is the same on both sides of its spine), 'x0', 'y0', 'dx': the grid}. The strips of a line across are
    read from it (_strip)."""
    G = Sc.G; b = int(b); So = src(G, b, Sc.way); C = So['_chart']; key = ('_standing', b, Sc.way, float(a), Sc.squeeze); kept = G.setdefault('_across', {})
    if key in kept: return kept[key]
    r0, r1, c0, c1 = C['box']; st = G['step']; xa = G['x0'] + st * c0; xb = G['x0'] + st * (c1 - 1); yb = G['y0'] - st * r0; ya = G['y0'] - st * (r1 - 1)
    pad = 0.06 * max(xb - xa, yb - ya); dx = (max(xb - xa, yb - ya) + 2.0 * pad) / (GRID - 1.0); nx = int(math.ceil((xb - xa + 2.0 * pad) / dx)) + 1; ny = int(math.ceil((yb - ya + 2.0 * pad) / dx)) + 1
    Z = (xa - pad + dx * np.arange(nx))[None, :] + 1j * (ya - pad + dx * np.arange(ny))[:, None]; ts = np.linspace(0.0, 1.0, NPSI)
    S = np.stack([_stood(Sc, (b,), Z.ravel(), t, a).reshape(ny, nx, 3) for t in ts], 0)
    w = OW.at(C, G, Z, near=True); Zt = OW.place(C, np.abs(w), -np.angle(w) / (2.0 * math.pi)); D = _stood(Sc, (b,), Zt.ravel(), 1.0, a).reshape(ny, nx, 3) - S[-1] * np.array([1.0, 1.0, -1.0])
    # outside the bulb a place has no own coordinates: the difference there is the one at the nearest place of the bulb
    ins = R.look(G, G['inside'], Z, False) & (R.look(G, G['full'], Z, 0) == b)
    if ins.any() and not ins.all():
        from scipy import ndimage as ndi
        iy, ix = ndi.distance_transform_edt(~ins, return_distances=False, return_indices=True); D = D[iy, ix]
    kept[key] = {'S': S, 'D': D, 'x0': float(xa - pad), 'y0': float(ya - pad), 'dx': float(dx)}; return kept[key]


def _strip(T, blend, psi, z):
    """the place z of the bulb (plate place) rotated the share psi of a quarter about the spine, read from the table
    T (standing) -> (x, y, height). blend (a crossing quarter, see surface): rotated the other way round (the first
    rotation's mirror image) and shifted over to the other side's upright standing: by nothing next to the flat
    bulb, by all of T['D'] at the upright one."""
    S = T['S']; psi, z = np.broadcast_arrays(np.clip(np.asarray(psi, float), 0.0, 1.0), np.asarray(z, complex)); p = psi * (S.shape[0] - 1.000001)
    fx = np.clip((z.real - T['x0']) / T['dx'], 0.0, S.shape[2] - 1.000001); fy = np.clip((z.imag - T['y0']) / T['dx'], 0.0, S.shape[1] - 1.000001)
    j = p.astype(int); fp = (p - j)[..., None]; iy = fy.astype(int); ix = fx.astype(int); ay = (fy - iy)[..., None]; ax = (fx - ix)[..., None]; out = 0.0
    for dj, wp in ((0, 1 - fp), (1, fp)):
        out = out + wp * ((1 - ay) * ((1 - ax) * S[j + dj, iy, ix] + ax * S[j + dj, iy, ix + 1]) + ay * ((1 - ax) * S[j + dj, iy + 1, ix] + ax * S[j + dj, iy + 1, ix + 1]))
    if not blend: return out
    D = T['D']; d = (1 - ay) * ((1 - ax) * D[iy, ix] + ax * D[iy, ix + 1]) + ay * ((1 - ax) * D[iy + 1, ix] + ax * D[iy + 1, ix + 1])
    return out * np.array([1.0, 1.0, -1.0]) + _smooth(psi)[..., None] * d


def _t_of(qi, lam):
    """the edge's angle t of the share lam of quarter qi (skin.SECS; lam 0 at the quarter's end of the spine, 1 at its 90 bulb's root)"""
    end, side = skin.SECS[qi]; lam = np.asarray(lam, float)
    return ((0.5 - 0.25 * lam) if end else 0.25 * lam) if side > 0 else ((0.5 + 0.25 * lam) if end else 1.0 - 0.25 * lam)


def _about(c, d, ang, x):
    """the points x (x, y, z) rotated by the angle ang about the line through c in the direction d (length 1)"""
    v = x - c; cs, sn = math.cos(ang), math.sin(ang)
    return c + v * cs + np.cross(d, v) * sn + d * (v * d).sum(-1, keepdims=True) * (1.0 - cs)


def surface(Sc, chain, a=1.0):
    """the four quarters of the surface the line across of the chain's last body lies in -> {(side of the flat 90
    bulb, +1 the upright 90 bulb on top / -1 underneath): X[rho, psi] (x, y, z)}, psi from the flat 90 bulb (0) to
    the upright one (90 degrees), or None (no line). X is the bulb's arm rotated psi about the spine, as the Scene
    stands a bulb up. Where the flat bulb and the upright one are the two ends of one rotation (the flat 90 bulb is
    the one that stands upright there) X is that rotation. The other two quarters CROSS OVER: the flat 90 bulb is
    rotated the other way round (the first rotation's mirror image in the bulb's own page). A bulb that is the same
    on both sides of its spine then ends on the upright 90 bulb by itself; for any other bulb the arm ends beside it,
    and it is shifted over to where the upright 90 bulb's own arm stands: by nothing next to the flat bulb, by all of
    the difference at the upright one (the two spaces of the line: the flat bulb's own next to the plate, the
    upright bulb's own next to it)."""
    G = Sc.G; b = int(chain[-1]); So = src(G, b, Sc.way)
    if So is None: return None
    key = ('_across', tuple(chain), Sc.way, float(a), Sc.squeeze); kept = G.setdefault('_across', {})
    if key in kept: return kept[key]
    u = 1 if G['bodies'][b]['up'] >= 0 else -1; ts = np.linspace(0.0, 1.0, NPSI); out = {}
    for jf in (1, -1):
        arm = _arm(So, jf)
        out[(jf, jf * u)] = np.stack([_stood(Sc, chain, arm, t, a) for t in ts], 1)           # the flat 90 bulb's own way up (or down)
        bck = np.stack([_stood(Sc, chain, arm, t, a, back=True) for t in ts], 1)              # the other way round
        end = _stood(Sc, chain, _arm(So, -jf), 1.0, a)                                        # the other 90 bulb's arm, upright
        out[(jf, -jf * u)] = bck + _smooth(ts)[None, :, None] * (end - bck[:, -1])[:, None, :]
    kept[key] = out; return out


def _at(X, rho, psi):
    """the surface X at rho and psi (psi: a share of the quarter, 0..1) -> (x, y, z)"""
    r = np.clip((np.asarray(rho, float) - RHO[0]) / (RHO[1] - RHO[0]), 0.0, len(RHO) - 1.000001); p = np.clip(np.asarray(psi, float), 0.0, 1.0) * (NPSI - 1.000001)
    i = r.astype(int); j = p.astype(int); fr = (r - i)[..., None]; fp = (p - j)[..., None]
    return (1 - fr) * (1 - fp) * X[i, j] + fr * (1 - fp) * X[i + 1, j] + (1 - fr) * fp * X[i, j + 1] + fr * fp * X[i + 1, j + 1]


def _unit(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)


def _frame(X, rho, psi, d=0.03):
    """at rho and psi of the surface X: the place, the direction along the ring as psi grows, the direction out
    along the arm (at right angles to the first) and the direction across the surface -> four of (x, y, z)"""
    p0 = np.clip(psi - d, 0.0, 1.0); p1 = np.clip(psi + d, 0.0, 1.0); e_psi = _unit(_at(X, rho, p1) - _at(X, rho, p0))
    o = _at(X, rho + d, psi) - _at(X, rho - d, psi); e_out = _unit(o - (o * e_psi).sum(-1, keepdims=True) * e_psi)
    return _at(X, rho, psi), e_psi, e_out, np.cross(e_psi, e_out)


def _own(G, So, qi, P):
    """the plate places P by the bulb's own coordinates, seen from quarter qi -> (rho: how far out, 0 the middle,
    1 the edge; lam: how far round the quarter, 0 at the spine's end, 1 at the 90 bulb's root; a place on the other
    side of the arm has a lam beyond 1). A place that is not the bulb's own: as the bulb's nearest place."""
    rho, t = OW.polar(So['_chart'], G, P, near=True); end, side = skin.SECS[qi]; tR = 0.25 if side > 0 else 0.75
    d = ((t - tR + 0.5) % 1.0) - 0.5; d = d if (side > 0) == bool(end) else -d
    return rho, 1.0 - 4.0 * d


def pieces(Sc, chain, a=1.0, turn=1.0, cells=CELLS):
    """the pieces of the line across of the chain's last body -> [{'q': the side bulb (None: the body's own fin),
    'where': where its places of space go (Scene.graft), 'tag', 'part': the fin's places, 'size', 'low'}]. Each
    quarter of the line has two halves: next to the flat 90 bulb the flat edge from that bulb to the 45 bulb (the
    quarter about the arm: low), next to the upright 90 bulb the flat edge from THAT bulb to its 45 bulb (the
    quarter about the upright). turn: how far each half has come on its quarter (1: there; 0: the first still lies
    flat, the second still stands in the upright copy). cells: side bulbs of fewer places of the grid are left out."""
    G = Sc.G; b = int(chain[-1]); So = src(G, b, Sc.way); Xs = surface(Sc, chain, a)
    if Xs is None: return []
    T = standing(Sc, b, a); C = So['_chart']
    u = 1 if G['bodies'][b]['up'] >= 0 else -1; rows = So['kids']; nums = _rooted(G, b, So); secs = [tuple(s) for s in So['secs']]; out = []
    if '_cells' not in So: So['_cells'] = np.bincount(So['kid'][G['full']][G['inside'] & (So['kid'][G['full']] >= 0)], minlength=len(nums) + 1)
    big = So['_cells']; turn = min(1.0, max(0.0, float(turn))); M3 = np.array([So['M'].real, So['M'].imag, 0.0])
    for (jf, top), X in Xs.items():
        blend = top != jf * u; ju = top * u                                                        # the side whose 90 bulb stands upright at this end of the quarter
        for low in (True, False):
            # next to the flat 90 bulb the end of the spine that goes up is the far end; next to the upright one the
            # far end goes to the side that stands up (spine -> across -> up)
            qi = secs.index(((1 if top > 0 else 0), jf)) if low else secs.index(((1 if jf == u else 0), ju))
            # how large the half is set: as long along the ring as the flat edge is from the 45 bulb's root to the 90 bulb's
            pl = So['poly'][qi]; hp = pl[len(pl) // 2:]; rg = _at(X, np.ones(24), np.linspace(0.0, 0.5, 24) if low else np.linspace(0.5, 1.0, 24))
            size = float(np.clip(np.linalg.norm(np.diff(rg, axis=0), axis=1).sum() / max(float(np.abs(np.diff(hp)).sum()), 1e-9), SIZE[0], SIZE[1]))
            move = None
            if turn < 1.0:
                # on its way: about the arm from where it lies flat, about the upright from where it stands in the
                # upright copy (the line from the middle to the 90 bulb's root, as the Scene has it there)
                c0 = _at(X, 0.0, 0.0 if low else 1.0); c1 = _at(X, 1.0, 0.0 if low else 1.0); d = _unit(c1 - c0); pk = pl[(3 * len(pl)) // 4]
                s0 = _stood(Sc, chain, np.array([pk]), 0.0 if low else 1.0, a)[0]; s1 = _at(X, 1.0, 0.25 if low else 0.75)
                sg = 1.0 if np.linalg.norm(_about(c1, d, 0.5 * math.pi, s0) - s1) <= np.linalg.norm(_about(c1, d, -0.5 * math.pi, s0) - s1) else -1.0
                move = (c1, d, sg * 0.5 * math.pi, 0.0 if low else 1.0)

            def moved(P, h, lab, x1, move=move):
                """where a place is on its way (see turn): x1 where it ends; lab: the body it goes with -> (plate places, heights)"""
                if move is not None:
                    c, d, ang, t0 = move; x0 = _stood(Sc, chain, P, t0, a, labs=np.full(np.shape(P), lab, np.int64), h=h)
                    x1 = _about(c, d, turn * ang, (1.0 - turn) * x0 + turn * _about(c, d, -ang, x1))
                return x1[..., 0] + 1j * x1[..., 1], x1[..., 2]
            for i, q in enumerate(nums):
                lam = float(rows['lam'][i])
                if int(rows['quarter'][i]) != qi or lam >= 1.0 or lam < 0.5 - HALF_NEAR or (not low and lam <= 0.5 + HALF_NEAR) or big[i] < cells: continue
                psi = (1.0 - lam) if low else lam; at, e_psi, e_out, _n = _frame(X, 1.0, psi)
                e_to = -e_psi if low else e_psi                               # along the ring towards the 90 bulb this half hangs on
                tz, nz, root = complex(rows['ts'][i]), complex(rows['ns'][i]), complex(rows['at'][i]); hand = 1.0 if (np.conj(tz) * nz).imag >= 0 else -1.0
                e_h = hand * np.cross(e_to, e_out); sz = 1.0 + turn * (size - 1.0)

                def where(P, h, labs, root=root, tz=tz, nz=nz, at=at, e_to=e_to, e_out=e_out, e_h=e_h, sz=sz, moved=moved, q=int(q)):
                    rel = np.asarray(P, complex) - root; al = (rel * np.conj(tz)).real; ou = (rel * np.conj(nz)).real
                    return moved(P, h, q, at + sz * (al[..., None] * e_to + ou[..., None] * e_out + np.asarray(h, float)[..., None] * e_h))
                out.append({'q': int(q), 'where': where, 'tag': ('across', tuple(chain), jf, top, low, int(q)), 'part': None, 'size': sz, 'low': low,
                            'set': (i, root, tz, nz, at, e_to, e_out, e_h, size)})
            fm = So.setdefault('_fin', {})
            if qi not in fm:
                # the body's own places of this half of the quarter (from the ray to the 45 bulb to the arm), by its own coordinates
                C = So['_chart']; r0, r1, c0, c1 = C['box']; w = C['w']; ok = np.isfinite(w.real); end, side = skin.SECS[qi]
                t = (np.angle(np.where(ok, w, 1.0)) / (2.0 * math.pi)) % 1.0; d = ((t - (0.25 if side > 0 else 0.75) + 0.5) % 1.0) - 0.5; lam = 1.0 - 4.0 * (d if (side > 0) == bool(end) else -d)
                m = np.zeros(G['full'].shape, bool); m[r0:r1, c0:c1] = ok & So['own'][r0:r1, c0:c1] & (lam >= 0.5 - 0.02) & (lam <= 1.0 + 0.02) & (np.abs(np.where(ok, w, 0.0)) >= FIN_FROM)
                fm[qi] = (m, skin._box(m))
            m, mbox = fm[qi]
            if not m.any(): continue


            def strip(rho, psi, acr, jf=jf, blend=blend):
                """the bulb's own place that lies rho out along the arm and acr beside it (own coordinates), at the angle psi of this quarter -> (x, y, z)"""
                w = np.asarray(acr, float) + (1j * jf) * np.asarray(rho, float)
                return _carry(Sc, chain, _strip(T, blend, psi, OW.place(C, np.abs(w), np.angle(w) / (2.0 * math.pi))), a)
            # which way a height goes beside the arm: as the surface's own direction across has it (_frame)
            pm = np.array([0.25 if low else 0.75]); f0 = _frame(X, np.array([0.7]), pm); sg = 1.0 if ((strip(np.array([0.7]), pm, np.array([0.1])) - strip(np.array([0.7]), pm, np.array([0.0]))) * f0[3]).sum() >= 0 else -1.0

            def lay(P, h, labs, strip=strip, qi=qi, low=low, moved=moved, sg=sg):
                """a place of the body with its height: the quarter about the arm (or the upright) in the bulb's own
                coordinates. The place lies rho out and lam round its quarter: it goes to the arm's place at rho, at
                the angle psi. Its height goes beside the arm: h / (the chart's scale at the place) of own coordinates.
                That place of the bulb, rotated psi about the spine, is where it stands: a strip of the bulb's own page."""
                rho, lam = _own(G, So, qi, P); lam = np.clip(lam, 0.5, 1.0); psi = (1.0 - lam) if low else lam
                return moved(P, h, b, strip(np.clip(rho, 0.0, 1.0), psi, sg * np.asarray(h, float) / OW.scale(C, G, P)))
            out.append({'q': None, 'where': lay, 'tag': ('across', tuple(chain), jf, top, low, 'fin'), 'part': (m, mbox), 'size': 1.0, 'low': low, 'set': (jf, blend, qi, sg)})
    return out


BACK_PSI = 13                        # the test: a fin is first looked up at this many angles of its half quarter (and at the table's places of the bulb's side)
BACK_FROM = 3                         # ... from the nearest so many of them the place is looked for (where the standing lays a bulb over itself a strip holds a point more than once)
BACK_STEPS = 8                       # ... in this many steps (_found)
BACK_REACH = 1.5                     # a side bulb of the line is asked about a point no further from its root than this many of its lengths


def _found(T, blend, x, psi, z, lo, hi, n=BACK_STEPS):
    """the points of space x in the strips of the table T: at which angle psi (kept between lo and hi) which place z
    of the bulb stands there, and how far that still is from the point (0: found). From the start (psi, z), in n
    steps: each takes the standing as straight about the place it has come to (and goes no further than a few of
    the table's places at once)"""
    d = 0.5 * T['dx']; dp = 0.5 / (T['S'].shape[0] - 1.0); far = 3.0 * T['dx']
    for _ in range(n):
        v = x - _strip(T, blend, psi, z); p0 = np.clip(psi - dp, 0.0, 1.0); p1 = np.clip(psi + dp, 0.0, 1.0)
        J = np.stack([(_strip(T, blend, p1, z) - _strip(T, blend, p0, z)) / (p1 - p0)[:, None], (_strip(T, blend, psi, z + d) - _strip(T, blend, psi, z - d)) / (2.0 * d),
                      (_strip(T, blend, psi, z + 1j * d) - _strip(T, blend, psi, z - 1j * d)) / (2.0 * d)], -1)
        det = np.linalg.det(J); good = np.abs(det) > 1e-12; step = np.zeros_like(v); step[good] = np.linalg.solve(J[good], v[good][..., None])[..., 0]
        psi = np.clip(psi + np.clip(step[:, 0], -0.2, 0.2), lo, hi); z = z + np.clip(step[:, 1], -far, far) + 1j * np.clip(step[:, 2], -far, far)
    return psi, z, np.linalg.norm(x - _strip(T, blend, psi, z), axis=1)


def _back_tables(Sc, b):
    """what back needs of the flat bulb b, made once: its line's side bulbs as they are set (K) and its fins (F)"""
    from scipy.spatial import cKDTree
    G = Sc.G; So = src(G, b, Sc.way); key = ('_back', int(b), Sc.way); kept = G.setdefault('_across', {})
    if key in kept: return kept[key]
    pcs = pieces(Sc, (int(b),), 1.0, 1.0, cells=4); lab = So['kid'][G['full']]; ins = G['inside'] & (lab >= 0); iy, ix = np.nonzero(ins)
    z = (G['x0'] + G['step'] * ix) + 1j * (G['y0'] - G['step'] * iy); li = lab[iy, ix]; rad = np.zeros(len(So['kids']['lam']) + 1)
    np.maximum.at(rad, li, np.abs(z - So['kids']['at'][li])); ks = [(Pc['set'], Pc['q']) for Pc in pcs if Pc['q'] is not None]; K = None
    if ks:
        K = {nm: np.array([e[0][i] for e in ks]) for i, nm in enumerate(('i', 'root', 'tz', 'nz', 'at', 'to', 'out', 'h', 'size'))}
        K['q'] = np.array([e[1] for e in ks], np.int64); K['rad'] = BACK_REACH * K['size'] * rad[K['i']] + 2.0 * G['step']
    F = []; T = standing(Sc, b, 1.0); C = So['_chart']; S = T['S']; Z = (T['x0'] + T['dx'] * np.arange(S.shape[2]))[None, :] + 1j * (T['y0'] + T['dx'] * np.arange(S.shape[1]))[:, None]
    wz = OW.at(C, G, Z, near=True); own = R.look(G, G['inside'], Z, False) & (R.look(G, G['full'], Z, 0) == b)
    from scipy import ndimage as ndi
    for Pc in pcs:
        if Pc['q'] is not None: continue
        jf, blend, qi, sg = Pc['set']; lo, hi = (0.0, 0.5) if Pc['low'] else (0.5, 1.0)
        m = ndi.binary_dilation(own & (wz.imag * jf >= FIN_FROM - 0.1), iterations=1); zs = Z[m]; ps = np.linspace(lo, hi, BACK_PSI)
        P_, Z_ = np.meshgrid(ps, zs, indexing='ij'); g = _strip(T, blend, P_, Z_)
        F.append({'jf': int(jf), 'blend': bool(blend), 'qi': int(qi), 'sg': float(sg), 'low': bool(Pc['low']), 'lo': lo, 'hi': hi, 'psi': P_.ravel(), 'z': Z_.ravel(),
                  'tree': cKDTree(g.reshape(-1, 3)), 'far': 1.5 * max(T['dx'], float(np.percentile(np.linalg.norm(np.diff(g, axis=0), axis=-1), 98)))})
    kept[key] = (K, F, T); return kept[key]


def back(Sc, b, x):
    """THE RULE TURNED ROUND, for the test (lie.py): the points of space x (x, y, z) that the line across of the flat
    bulb b could hold, taken back the quarter about the arm (or the upright) that set them there -> (which point
    each answer is of, its plate place, its height, the side bulb the place hangs on: 0 the bulb's own body). A
    point can have more than one answer: one for every piece of the line it could be a place of. A point near a side
    bulb of the line goes back to that bulb as it hangs on the flat edge (the piece's own placing, turned round). A
    point in a fin: the angle psi and the place of the bulb that stands there at that angle are found (_found); that
    place's own coordinates say how far out along the arm (rho) and how far beside it the point is; rho and psi are
    the body's own place it came from (own.place), and what it lies beside the arm is its height there (own.scale).
    Whether the point is KEPT there is the test's next question (part B's test at the place it came down over, or
    the quarter of a bulb that hangs there)."""
    from scipy.spatial import cKDTree
    G = Sc.G; So = src(G, b, Sc.way); x = np.asarray(x, float); n = len(x); none = (np.zeros(0, np.int64), np.zeros(0, complex), np.zeros(0), np.zeros(0, np.int64))
    if So is None or not n: return none
    K, F, T = _back_tables(Sc, b); I, P, H, V = [], [], [], []
    if K is not None:
        got = cKDTree(x).query_ball_point(K['at'], K['rad']); cnt = np.array([len(g) for g in got])
        if cnt.sum():
            m = np.concatenate([np.asarray(g, np.int64) for g in got if len(g)]); jj = np.repeat(np.arange(len(got)), cnt)
            rel = (x[m] - K['at'][jj]) / K['size'][jj][:, None]
            q = K['root'][jj] + (rel * K['to'][jj]).sum(1) * K['tz'][jj] + (rel * K['out'][jj]).sum(1) * K['nz'][jj]; hh = (rel * K['h'][jj]).sum(1)
            ok = R.look(G, G['inside'], q, False) & (So['kid'][R.look(G, G['full'], q, 0)] == K['i'][jj])
            I.append(m[ok]); P.append(q[ok]); H.append(hh[ok]); V.append(K['q'][jj][ok])
    C = So['_chart']
    for Fp in F:
        dist, j = Fp['tree'].query(x, k=BACK_FROM, distance_upper_bound=Fp['far']); m, c = np.nonzero(np.isfinite(dist))
        if not len(m): continue
        j = j[m, c]; psi, z, off = _found(T, Fp['blend'], x[m], Fp['psi'][j], Fp['z'][j], Fp['lo'], Fp['hi'])
        ok = (off <= 0.25 * G['step']) & R.look(G, G['inside'], z, False) & (R.look(G, G['full'], z, 0) == b)
        if not ok.any(): continue
        m = m[ok]; psi = psi[ok]; w = OW.at(C, G, z[ok], near=True); rho = w.imag * Fp['jf']; acr = w.real; ok = (rho >= FIN_FROM - 0.01) & (rho <= 1.0)
        m = m[ok]; psi = psi[ok]; rho = rho[ok]; acr = acr[ok]
        if not len(m): continue
        # one answer for each place found (the starts of a point mostly end in the same place)
        _u, first = np.unique(np.stack([m, np.round(rho / 0.005), np.round(psi / 0.005), np.round(acr / 0.005)], -1).astype(np.int64), axis=0, return_index=True)
        m = m[first]; rho = rho[first]; psi = psi[first]; acr = acr[first]
        q = OW.place(C, rho, _t_of(Fp['qi'], (1.0 - psi) if Fp['low'] else psi)); hh = Fp['sg'] * acr * OW.scale(C, G, q)
        ok = R.look(G, G['inside'], q, False) & (R.look(G, G['full'], q, 0) == b)
        I.append(m[ok]); P.append(q[ok]); H.append(hh[ok]); V.append(np.zeros(int(ok.sum()), np.int64))
    if not I: return none
    return np.concatenate(I), np.concatenate(P), np.concatenate(H), np.concatenate(V)


def put(Sc, chain, a=1.0, turn=1.0, fin=True, bulbs=True, halves=(True, False), cells=CELLS, mesh=FIN_MESH):
    """draws the line across of the chain's last body into the Scene (see the head) -> how many pieces. turn: see
    pieces. halves: (True,) the halves about the arm alone, (False,) those about the upright. mesh: how fine the 3D
    view's surface of the line's body is (FIN_MESH)."""
    chain = tuple(int(c) for c in chain); b = chain[-1]; n = 0
    for Pc in pieces(Sc, chain, a, turn, cells):
        if Pc['low'] not in halves: continue
        if Pc['q'] is None:
            if fin: Sc.graft(b, None, Pc['where'], Pc['tag'], a, part=Pc['part'], phase=turn, size=mesh); n += 1
        elif bulbs: Sc.graft(b, Pc['q'], Pc['where'], Pc['tag'], a, phase=turn, size=Pc['size']); n += 1
    return n


def bulbs_of(G, way=skin.WAY, least=LEAST, depth=2):
    """the bulbs a picture of the whole fractal draws a line across on -> [chain]: every bulb of the flat fractal
    whose spine is `least` long or longer, and (depth 2) every such bulb of the upright copies of the spine's bulbs"""
    bodies = G['bodies']; flat = [(int(b),) for b in sorted(bodies, key=lambda b: -bodies[b]['long']) if bodies[b]['long'] >= least and has(G, b, way)]
    out = list(flat)
    if depth >= 2:
        for c in W.spine(G):
            fam = bodies[c]['family']
            out += [(int(c), int(q)) for q in fam.tolist() if q != c and q in bodies and bodies[q]['long'] >= least and has(G, q, way)]
    return out


def put_all(Sc, a=1.0, least=LEAST, depth=2, mesh=None):
    """the line across on every bulb of the picture (bulbs_of) -> the chains it was drawn on. mesh: {bulb: how fine
    the 3D view's surface of its line's body is}, for the bulbs that are not to have FIN_MESH."""
    got = bulbs_of(Sc.G, Sc.way, least, depth)
    for ch in got: put(Sc, ch, a, mesh=(mesh or {}).get(int(ch[-1]), FIN_MESH))
    return got


def ring(Sc, chain, side, top, n=31, a=1.0, rho=1.0):
    """the ring of one quarter of the line across, from the flat 90 bulb on `side` to the upright one on top (top 1)
    or underneath (-1) -> (plate places, heights), for a red line"""
    X = surface(Sc, chain, a)[(int(side), int(top))]; x = _at(X, np.full(n, float(rho)), np.linspace(0.0, 1.0, n))
    return x[:, 0] + 1j * x[:, 1], x[:, 2]
