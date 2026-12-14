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

THE BODY OF THE LINE is the same rule read in the bulb's own coordinates. There the bulb is a round disc and its
solid is the round disc's solid, and a quarter about the arm is a quarter about the arm, exactly:

    a place of the solid: rho out and psi from the arm round the middle, at the own height a
        -> the angle psi about the spine, rho out, and a along the spine

(next to the top the same with the upright page: psi counted from the upright). Space takes that page by page: the
places a + i rho of the disc are a strip of the bulb's own page, and the Scene's rotation about the spine by psi
sets that page up (body). So the body of a line is made of nothing but the bulb's own pages, each as the approach
stands it at its angle: a page is one to one and two pages do not meet off the spine, so no place of the body
lies over another one, however the bulb bends. The own height of a place is its height by the bulb's own measure:
where the solid is as high as the place is far from the fractal's edge (part B's whole circle) it is 1 - rho, the
round disc's solid (_laid). Turned round (back) it says, for a point of space, which place of the body at which
height stands there: lie.py's test. Measured on the body as it is drawn (the sign of its volume element, place by
place): see the README for the numbers.

WHERE THE BODY BEGINS. Near the bulb's middle the body is no shape of its own: on a round bulb it lies inside the
flat bulb's and the upright bulb's solids as far out as 0.58 of the arm. It is laid from FIN_FROM out, and its
height grows from nothing there to all of it at FIN_FULL (_grown; back divides by the same share).

THE TWO HALVES OF A QUARTER are two pieces, cut on the 45 bulb's page, and one surface. With part B's inflation
both lay a place of that page at the same spot. So that the 3D view shows no edge there, each half goes on a
little past the cut on the same surface (OVER_ROOM), and its piece is told which places next to it are the bulb's
own (_fin_part's `on`, Scene.graft's `on`): they keep their heights, and the piece's surface ends open, not in a
wall down to its middle. With another inflation a place's height is measured in its own page (the flat one, the
upright one); round the cut the one measure goes over into the other (MEET). While a half is on its way round
its cut is closed, and opens over the last of the way (OPEN_FROM).

CROSSING QUARTERS. Of the four quarters of a line, two are one rotation from end to end: the flat 90 bulb is the
one that stands upright there. The other two cross over to the upright bulb the OTHER side's 90 bulb gave. The
rule fixes both ends: next to the plate the quarter is this side's own page (rotated the other way round: the
first rotation's mirror image in the flat page), at the top it is the other side's upright page. That page can be
rotated on past upright, back down towards this side (its mirror image in the upright page), so at every angle
both pages are there, in the same place about the spine, and the quarter is the blend of the two inside that
angle's page: all of the first next to the flat bulb, all of the second at the upright one (surface). A bulb that
is the same on both sides of its spine has the two pages alike, and the blend changes nothing. For Twisted's
bulbs they differ: this is the blend of the two spaces the line goes through.

EVERY BULB. Nothing here is fitted to a bulb: the middle, the arms and the edge's angles are the bulb's own
coordinates, the rotation is the Scene's own. A bulb too small for the grid to show its 90 bulbs has its
coordinates from a bigger bulb's, by the formula's own steps (own._pulled), so every bulb a picture can show has
its line. A bulb of an upright copy has its line the same way: the copy's chain
of bulbs is stood up first (chain), then the last bulb's arm is rotated about its spine inside that copy.

THE MANDELBROT SET'S HEART has its line like any bulb. Its 90 bulbs are the bulbs at its TOP and BOTTOM, where
its edge lies furthest from its spine: the two bulbs of three rounds, at -0.125 + 0.65i and -0.125 - 0.65i (a round
bulb's top and bottom are a quarter round its edge from its root; the heart's a third: mlines.top). Its middle is
where its own coordinates are 0, close to where the line between them crosses the spine.

    import across as AC
    AC.has(G, b, way)                  # does body b have a line across (a middle with a bulb over and under it)
    AC.put(Sc, (b,), a=1.0)            # draws the line across of the flat bulb b into the Scene
    AC.put(Sc, (c, b), a=1.0)          # ... of bulb b as it stands in the upright copy of bulb c
    AC.put_all(Sc, a=1.0, depth=2)     # on every bulb of the flat fractal and of the upright copies of the spine
    AC.ring(Sc, chain, side, up, n)    # the ring (rho = 1) of one quarter of the line, for a red line
    AC.half_line(Sc, chain, side, up, low, turn)   # one half of a quarter as the stretch of edge it is a copy of, on its way
"""
import os, io, json, math
import numpy as np
import base as B
import wish as W
import rules as R
import skin
import own as OW

RHO = np.linspace(0.0, 1.3, 53)      # the arm's places a surface is known at (1: the root of the bulb over the middle)
NPSI = 31                            # ... and the angles of a quarter
HALF_NEAR = 0.02                     # a side bulb this near the middle of a quarter (lam 1/2) is the 45 bulb: set once
FIN_FROM = 0.2                       # the body's own places are laid from this far out, and are as high as they are from FIN_FULL out: between the
FIN_FULL = 0.4                       # two the body's height grows from nothing (_grown). Nearer the middle the body is no shape of its own: on a round
                                     # bulb it lies inside the flat bulb's and the upright bulb's solids up to 0.58. (Cut off at one place it showed its
                                     # cut on Twisted's middle bulb, where the crossing quarters come out of the other solids near the middle; laid from
                                     # the middle itself it grew a horn along the spine there.)
SIZE = (0.6, 1.35)                   # a side bulb is set no smaller and no larger than this against the flat fractal
FIN_MESH = 1.0 / 3.0                 # the body of a line is smooth: the 3D view's surface of it takes every third of the places a side bulb's takes
                                     # (Scene.graft's mesh). A page holds a ninth of the places for it; the bodies were nine tenths of what the lines took.
                                     # (It was first handed on as the piece's SIZE: a third as large. The patches, three times as long as that size
                                     # has them, were then called torn where the body is steep, and a tenth of them were left out: teeth along the crest.)
CELLS = 10                           # a side bulb of fewer places of the grid than this is left out of a picture (it could not be seen)
LEAST = 0.05                         # a bulb whose spine is shorter than this (units) gets no line across in a picture of the whole fractal
BODY_RHO = np.linspace(0.16, 1.0, 43)  # the body of a line is known at these places out along the arm,
BODY_BETA = np.linspace(-1.15, 1.15, 49)   # ... and these beside it: a share of the way from the arm to the edge of the bulb's own disc (1: the edge)
BODY_SMOOTH = (1.2, 1.5, 1.5)        # ... and at least over this many of its own steps (angle, out, beside)
BODY_EVEN = 1.5                      # ... evened out over this many steps of the grid (the standing presses a swollen copy down place by place)
BODY_MEND = 16                       # ... and where it still lies over itself it is evened out once more, at most this many times (_mended)
OVER = 0.4                           # the two halves of a quarter's body are cut on the 45 bulb's page. Each goes on a little past it, by the same
OVER_ROOM = 2                        # formula, as one surface with the other half (at most this share of the quarter): its places reach this many
                                     # places of the grid past the page and half a patch of its surface for the 3D view more (_fin_part)
MEET = 0.25                          # how high a place of the body stands is its own height by its own page's measure: next to the plate the flat
                                     # page's, next to the top the upright page's. Within this share of the quarter of the 45 bulb's page the measure
                                     # goes over from the one to the other, so that the two halves are one surface there whatever the inflation
OPEN_FROM = 0.9                      # while a half is on its way its cut is closed (a wall down to its middle); it opens over the last of the way


def src(G, b, way=skin.WAY):
    """body b's 90 bulbs, the ends of its spine and the angles of its edge (skin.source) with its own coordinates
    ('_chart': own.chart) -> None: no line across. They are the flat fractal's own and the same for every approach;
    skin.source reads them through approach 2's or 3's tables, so a picture of approach 1 reads them through
    approach 3's. The MIDDLE of a bulb is where its own coordinates are 0 (So['_chart']['M']): the arm starts
    there. (skin.source's own middle, halfway between the roots of the two 90 bulbs, is the same place for a bulb
    that is the same on both sides of its arm, and close by for the others: the Mandelbrot set's heart has it at
    -0.125 and its own coordinates' 0 at -0.153.)"""
    w = int(way) if int(way) >= 2 else skin.WAY; b = int(b)
    if b not in G['bodies']: return None
    C = OW.chart(G, b, w)
    if C is None: return None
    So = skin.source(G, b, w)
    if So is None: So = skin.source(G, b, w, middle=C['M'])
    if So is not None and '_chart' not in So: So['_chart'] = C; So['_b'] = b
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
    other way round. labs: the number of the body each place belongs to (without it: the body itself). t between 1
    and 2: rotated on PAST upright, towards lying flat on the other side of the spine: the mirror image, in the
    upright page, of the same angle before upright (wish.Scene.stand)."""
    b = int(chain[-1]); P = np.asarray(P, complex); q = P; h = np.broadcast_to(np.asarray(h, float), P.shape)
    if labs is None: labs = np.full(P.shape, b, np.int64)
    put, Sc._put = Sc._put, None                                            # (asked from inside a graft: the standing alone)
    even, Sc._even = getattr(Sc, '_even', False), True
    try:
        if t != 0.0: q, h = Sc.stand((b,), (float(t),), a, P, labs, h)
        if back: h = -np.asarray(h)
        if len(chain) > 1: q, h = Sc.stand(tuple(chain), (1.0,) * (len(chain) - 1) + (0.0,), a, q, labs, h)
    finally: Sc._put = put; Sc._even = even
    return np.stack([np.real(q), np.imag(q), np.asarray(h, float)], -1)


def _arm(So, side):
    """the arm of the bulb on `side` at the places RHO: where its own coordinates are 0 along the spine (own.arm),
    from the middle to the root of the 90 bulb (rho 1: that root itself) and straight on past it"""
    C = So['_chart']; z = OW.arm(C, side, RHO); return z + np.clip(RHO, 0.0, 1.0) * (So['R'][side] - complex(OW.arm(C, side, np.array([1.0]))[0]))


def _smooth(w): return w * w * (3.0 - 2.0 * w)


def _t_of(qi, lam):
    """the edge's angle t of the share lam of quarter qi (skin.SECS; lam 0 at the quarter's end of the spine, 1 at its 90 bulb's root)"""
    end, side = skin.SECS[qi]; lam = np.asarray(lam, float)
    return ((0.5 - 0.25 * lam) if end else 0.25 * lam) if side > 0 else ((0.5 + 0.25 * lam) if end else 1.0 - 0.25 * lam)


def _about(c, d, ang, x):
    """the points x (x, y, z) rotated by the angle ang about the line through c in the direction d (length 1)"""
    v = x - c; cs, sn = math.cos(ang), math.sin(ang)
    return c + v * cs + np.cross(d, v) * sn + d * (v * d).sum(-1, keepdims=True) * (1.0 - cs)


def _kept_for(kept, key):
    """the tables kept under `key` (kind, chain, way, swelling, squeeze) are the chain's only ones but those of the
    full swelling: a picture that swells level by level (slide 1) would else keep every level's, 6 MB a chain each"""
    for other in [o for o in kept if o[:3] == key[:3] and o[4:] == key[4:] and o[3] not in (key[3], 1.0)]: del kept[other]


def surface(Sc, chain, a=1.0):
    """the four quarters of the surface the line across of the chain's last body lies in -> {(side of the flat 90
    bulb, +1 the upright 90 bulb on top / -1 underneath): X[rho, psi] (x, y, z)}, psi from the flat 90 bulb (0) to
    the upright one (90 degrees), or None (no line). X is the bulb's arm rotated psi about the spine, as the Scene
    stands a bulb up. Where the flat bulb and the upright one are the two ends of one rotation (the flat 90 bulb is
    the one that stands upright there) X is that rotation. The other two quarters CROSS OVER to the upright bulb
    the other side's 90 bulb gave: at each angle X is a blend, inside that angle's page, of this side's arm rotated
    the other way round (the first rotation's mirror image in the flat page) and the other side's arm rotated on
    PAST upright (its mirror image in the upright page): all of the first next to the flat bulb, all of the second
    at the upright one. A bulb that is the same on both sides of its spine has the two alike, and the blend changes
    nothing."""
    G = Sc.G; b = int(chain[-1]); So = src(G, b, Sc.way)
    if So is None: return None
    key = ('_across', tuple(chain), Sc.way, float(a), Sc.squeeze); kept = G.setdefault('_across', {})
    if key not in kept:
        u = 1 if G['bodies'][b]['up'] >= 0 else -1; ts = np.linspace(0.0, 1.0, NPSI); sm = _smooth(ts)[None, :, None]; X = {}
        for jf in (1, -1):
            X[(jf, jf * u)] = np.stack([_stood(Sc, chain, _arm(So, jf), t, a) for t in ts], 1)                # the flat 90 bulb's own way up (or down)
            X[(jf, -jf * u)] = (1.0 - sm) * np.stack([_stood(Sc, chain, _arm(So, jf), t, a, back=True) for t in ts], 1) + sm * np.stack([_stood(Sc, chain, _arm(So, -jf), 2.0 - t, a) for t in ts], 1)
        kept[key] = X; _kept_for(kept, key)
    return kept[key]


def _strips(So, side):
    """the places of the bulb's own disc a body is made of, on one side of the spine -> plate places [rho, beta]:
    rho out along the arm (BODY_RHO) and, beside it, the share beta of the way from the arm to the disc's edge
    (BODY_BETA; in own coordinates the place beta * sqrt(1 - rho^2) + i rho; past the edge: straight on)"""
    C = So['_chart']; rho = BODY_RHO[:, None]; w = BODY_BETA[None, :] * np.sqrt(np.maximum(1.0 - rho ** 2, 0.0)) + 1j * side * rho      # (at the rim the strip is one place: the 90 bulb's root)
    return OW.place(C, np.abs(w), np.angle(w) / (2.0 * math.pi)) + rho * (So['R'][side] - complex(OW.arm(C, side, np.array([1.0]))[0]))


def body(Sc, chain, a=1.0):
    """THE BODY OF A LINE, its four quarters -> {(side of the flat 90 bulb, +1 / -1 as surface): T[psi, rho, beta]
    (x, y, z)}. IN THE BULB'S OWN COORDINATES the flat bulb is a round disc, and its solid is rotated a quarter about
    the arm as it is: a place rho out and under the angle psi from the arm, at the own height a, goes to the angle psi
    about the spine, rho out, and a along the spine. In space that is a place of the page that stands at the angle
    psi about the spine: the bulb's own place a + i rho, as the Scene's rotation about the spine carries it there.
    So the table holds the bulb's places (_strips) rotated psi about the spine; the crossing quarters as surface has
    them: this side's page rotated the other way round, blended inside the page with the other side's rotated on
    past upright. A page is one to one and the pages of different angles do not meet off the spine: no place of a
    body lies over another one, whatever the bulb's shape."""
    from scipy import ndimage as ndi
    G = Sc.G; b = int(chain[-1]); So = src(G, b, Sc.way)
    if So is None: return None
    key = ('_body', tuple(chain), Sc.way, float(a), Sc.squeeze); kept = G.setdefault('_across', {})
    if key not in kept:
        u = 1 if G['bodies'][b]['up'] >= 0 else -1; ts = np.linspace(0.0, 1.0, NPSI); sm = _smooth(ts)[:, None, None, None]; T = {}; Z = {jf: _strips(So, jf) for jf in (1, -1)}

        def at(side, t, back=False): return _stood(Sc, chain, Z[side].ravel(), t, a, back=back).reshape(Z[side].shape + (3,))
        for jf in (1, -1):
            T[(jf, jf * u)] = np.stack([at(jf, t) for t in ts], 0)
            T[(jf, -jf * u)] = (1.0 - sm) * np.stack([at(jf, t, back=True) for t in ts], 0) + sm * np.stack([at(-jf, 2.0 - t) for t in ts], 0)
        # evened out over BODY_EVEN steps of the grid
        L = 0.5 * abs(So['R'][1] - So['R'][-1]); want = BODY_EVEN * G['step'] / max(L, 1e-9)
        sr = float(np.clip(want / (BODY_RHO[1] - BODY_RHO[0]), BODY_SMOOTH[1], 5.0)); sb = float(np.clip(want / (0.7 * (BODY_BETA[1] - BODY_BETA[0])), BODY_SMOOTH[2], 5.0))
        kept[key] = {q: _mended(ndi.gaussian_filter(v, (BODY_SMOOTH[0], sr, sb, 0.0), mode='nearest')) for q, v in T.items()}; _kept_for(kept, key)
    return kept[key]


def _mended(T):
    """a quarter's table (body) with the places evened out where it lies over itself. Where the volume element of
    (psi, rho, beta) -> space has the other sign than in the rest of the table, the table is blended with itself
    evened over a step more, round those places only, until none is left (BODY_MEND times at most). Such places are
    few and lie next to the rim of a bulb that bends (Twisted), where a strip of the bulb's page is as good as a
    line and the two pages of a crossing quarter do not agree. (At the rim itself a strip is one place, and the
    volume element nothing: only the other sign counts.)"""
    from scipy import ndimage as ndi
    use = np.zeros(T.shape[:3], bool); use[:, BODY_RHO >= FIN_FROM - 0.05, :] = True; use[:, :, np.abs(BODY_BETA) > 1.0] = False
    for _ in range(BODY_MEND):
        det = np.linalg.det(np.stack(np.gradient(T, axis=(0, 1, 2)), -1)); mid = float(np.median(det)); bad = (det * np.sign(mid) < -1e-6 * abs(mid)) & use
        if not bad.any(): break
        w = np.clip(1.5 * ndi.gaussian_filter(ndi.binary_dilation(bad, iterations=2).astype(float), 1.0), 0.0, 1.0)[..., None]
        T = (1.0 - w) * T + w * ndi.gaussian_filter(T, (1.0, 1.5, 1.5, 0.0), mode='nearest')
    return T


def _body(T, psi, rho, beta):
    """the body's table T (body) at the angle psi (a share of the quarter), rho out along the arm and beta beside it -> (x, y, z)"""
    psi, rho, beta = np.broadcast_arrays(np.asarray(psi, float), np.asarray(rho, float), np.asarray(beta, float))
    p = np.clip(psi, 0.0, 1.0) * (NPSI - 1.000001); r = np.clip((rho - BODY_RHO[0]) / (BODY_RHO[1] - BODY_RHO[0]), 0.0, len(BODY_RHO) - 1.000001)
    e = np.clip((beta - BODY_BETA[0]) / (BODY_BETA[1] - BODY_BETA[0]), 0.0, len(BODY_BETA) - 1.000001)
    j = p.astype(int); i = r.astype(int); k = e.astype(int); fp = (p - j)[..., None]; fr = (r - i)[..., None]; fe = (e - k)[..., None]; out = 0.0
    for dj, wp in ((0, 1 - fp), (1, fp)):
        for di, wr in ((0, 1 - fr), (1, fr)):
            out = out + wp * wr * ((1 - fe) * T[j + dj, i + di, k] + fe * T[j + dj, i + di, k + 1])
    return out


def _grown(rho):
    """the share of its height a place of the body has, rho out along the arm: nothing at FIN_FROM, all of it from FIN_FULL out"""
    return _smooth(np.clip((np.asarray(rho, float) - FIN_FROM) / (FIN_FULL - FIN_FROM), 0.0, 1.0))


def _laid(G, T, psi, rho, P, h, sg):
    """where the body (its table T) has the plate place P, rho out and at the angle psi, with the height h -> (x, y, z).
    The height goes beside the arm in the bulb's own page, as a share of the way to the edge of the bulb's own
    disc: in its own coordinates the bulb's solid is the round disc's, as high as the place is far from the disc's
    edge (1 - rho) where the solid is as high as the place is far from the fractal's edge. A solid that is higher
    over the place than the disc reaches (part B's other inflations stand several times as high as the whole
    circle's) goes straight on from the disc's edge, by as much as it is higher. sg: which way a height goes.
    Near the middle of the bulb the body has a share of its height only (_grown)."""
    far = np.maximum(R.look(G, G['far'], P, 0.0), 0.5 * G['step']); r = np.minimum(np.asarray(rho, float), 0.999); h = np.asarray(h, float) * _grown(rho)
    full = far * np.sqrt((1.0 + r) / (1.0 - r)); be = np.clip(h / full, -1.0, 1.0)             # full: the height that reaches the disc's edge
    x = _body(T, psi, rho, sg * be); more = np.maximum(np.abs(h) - np.abs(be) * full, 0.0)
    if (more > 1e-12).any(): x = x + more[..., None] * _unit(x - _body(T, psi, rho, sg * (be - 0.5 * np.sign(be))))
    return x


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


def _fin_part(G, So, qi, mesh=None):
    """the bulb's own places that a half of the body of its line is made from, seen from quarter qi: from the ray to
    the 45 bulb to the arm, by its own coordinates, from FIN_FROM out -> (a grid of the flat fractal (bool), the part
    of the grid they lie in, `on`: the bulb's own places next to them (a grid, bool)).
    The half is cut on the 45 bulb's page, where the other half goes on with the same surface (pieces). A surface
    made of patches cannot end ON a page: the places reach OVER_ROOM places of the grid past the two cuts and half
    a patch of the 3D view's surface more (mesh: wish.laid_stride), and at the places `on` the surface goes one
    patch further as high as it is (Scene.graft): the two halves lie in each other along the page, with no wall
    and no gap between them."""
    from scipy import ndimage as ndi
    C = So['_chart']; r0, r1, c0, c1 = C['box']; fm = So.setdefault('_fin', {})
    if qi not in fm:
        w = C['w']; ok = np.isfinite(w.real); end, side = skin.SECS[qi]
        t = (np.angle(np.where(ok, w, 1.0)) / (2.0 * math.pi)) % 1.0; d = ((t - (0.25 if side > 0 else 0.75) + 0.5) % 1.0) - 0.5; lam = 1.0 - 4.0 * (d if (side > 0) == bool(end) else -d)
        own = ok & So['own'][r0:r1, c0:c1] & (np.abs(np.where(ok, w, 0.0)) >= FIN_FROM); exact = own & (lam >= 0.5) & (lam <= 1.0)
        fm[qi] = {'own': own, 'far': ndi.distance_transform_edt(~exact).astype(np.float32) if exact.any() else np.full(own.shape, 1e9, np.float32), 'by': {}}
    F = fm[qi]

    def whole(part_):
        # (kept as the part of the grid the bulb lies in: a whole grid for each half of each bulb was 2 GB on Twisted)
        m = np.zeros(G['full'].shape, bool); m[r0:r1, c0:c1] = part_; return m

    def part(reach):
        if reach not in F['by']:
            mm = F['own'] & (F['far'] <= reach); ys, xs = np.nonzero(mm); H, Wd = G['full'].shape           # (the part of the grid: as skin._box, three places of room round it)
            F['by'][reach] = (mm, (max(r0 + int(ys.min()) - 3, 0), min(r0 + int(ys.max()) + 4, H), max(c0 + int(xs.min()) - 3, 0), min(c0 + int(xs.max()) + 4, Wd)) if len(ys) else (0, 0, 0, 0))
        return F['by'][reach]
    mesh = FIN_MESH if mesh is None else mesh; want = max(1, int(round(W.MESH_STRIDE / max(float(mesh), 1e-6)))); reach = OVER_ROOM
    for _ in range(4):
        m, box = part(reach); need = OVER_ROOM + min(W.laid_stride(mesh, box[1] - box[0], box[3] - box[2]), want) // 2
        if need <= reach: break
        reach = need
    m, box = part(reach)
    return whole(m), box, whole(F['own'])


def _move(Sc, chain, X, pl, low, a=1.0):
    """how a half of a quarter of the line goes while it is on its way: about the arm from where it lies flat (low),
    about the upright from where it stands in the upright copy (the line from the middle to the 90 bulb's root, as
    the Scene has it there). X: the quarter's surface; pl: the flat edge of the quarter the half is a copy of
    -> (the 90 bulb's root, the direction of the line it goes about, the angle, the quarters about the spine it
    starts at: 0 flat, 1 upright)"""
    c0 = _at(X, 0.0, 0.0 if low else 1.0); c1 = _at(X, 1.0, 0.0 if low else 1.0); d = _unit(c1 - c0); pk = pl[(3 * len(pl)) // 4]
    s0 = _stood(Sc, chain, np.array([pk]), 0.0 if low else 1.0, a)[0]; s1 = _at(X, 1.0, 0.25 if low else 0.75)
    sg = 1.0 if np.linalg.norm(_about(c1, d, 0.5 * math.pi, s0) - s1) <= np.linalg.norm(_about(c1, d, -0.5 * math.pi, s0) - s1) else -1.0
    return (c1, d, sg * 0.5 * math.pi, 0.0 if low else 1.0)


def half_line(Sc, chain, side, top, low, turn=1.0, n=25, a=1.0):
    """one half of one quarter of the line across of the chain's last body, as a line: the stretch of the bulb's
    edge from its 90 bulb to the 45 bulb next to it that the half is a copy of (pieces: low, the flat edge next to
    the flat 90 bulb on `side`; not low, the edge of the upright copy next to the upright 90 bulb on top, top 1, or
    underneath), where it is when the half has come `turn` of its way: 0 the stretch itself, on the edge it is a
    copy of; 1 on the line (the ring rho = 1, each place of the edge at its own angle from the 90 bulb)
    -> (plate places, heights) from the 90 bulb's root to the 45 bulb's place, for a red line; None: no line"""
    G = Sc.G; b = int(chain[-1]); So = src(G, b, Sc.way); Xs = surface(Sc, chain, a)
    if Xs is None or (int(side), int(top)) not in Xs: return None
    X = Xs[(int(side), int(top))]; u = 1 if G['bodies'][b]['up'] >= 0 else -1; ju = int(top) * u; secs = [tuple(s) for s in So['secs']]
    qi = secs.index(((1 if top > 0 else 0), int(side))) if low else secs.index(((1 if int(side) == u else 0), ju))
    pl = So['poly'][qi]; lam = np.linspace(1.0, 0.5, int(n)); turn = min(1.0, max(0.0, float(turn)))
    x = _at(X, np.ones(len(lam)), (1.0 - lam) if low else lam)
    if turn < 1.0:
        P = W._cinterp(lam, np.arange(len(pl)) / float(len(pl) - 1), pl); c, d, ang, t0 = _move(Sc, chain, X, pl, low, a)
        x = _about(c, d, turn * ang, (1.0 - turn) * _stood(Sc, chain, P, t0, a) + turn * _about(c, d, -ang, x))
    return x[:, 0] + 1j * x[:, 1], x[:, 2]


def pieces(Sc, chain, a=1.0, turn=1.0, cells=CELLS, mesh=None):
    """the pieces of the line across of the chain's last body -> [{'q': the side bulb (None: the body's own fin),
    'where': where its places of space go (Scene.graft), 'tag', 'part': the fin's places, 'size', 'low'}]. Each
    quarter of the line has two halves: next to the flat 90 bulb the flat edge from that bulb to the 45 bulb (the
    quarter about the arm: low), next to the upright 90 bulb the flat edge from THAT bulb to its 45 bulb (the
    quarter about the upright). turn: how far each half has come on its quarter (1: there; 0: the first still lies
    flat, the second still stands in the upright copy). cells: side bulbs of fewer places of the grid are left out.
    mesh: how fine the 3D view's surface of the body is to be (put): the body's places reach past its two cuts by
    half a patch of that surface (_fin_part). 'on': where the surface goes on past the piece's edge (Scene.graft)."""
    G = Sc.G; b = int(chain[-1]); So = src(G, b, Sc.way); Xs = surface(Sc, chain, a)
    if Xs is None: return []
    Ts = body(Sc, chain, a); C = So['_chart']
    u = 1 if G['bodies'][b]['up'] >= 0 else -1; rows = So['kids']; nums = _rooted(G, b, So); secs = [tuple(s) for s in So['secs']]; out = []
    if '_cells' not in So: So['_cells'] = np.bincount(So['kid'][G['full']][G['inside'] & (So['kid'][G['full']] >= 0)], minlength=len(nums) + 1)
    big = So['_cells']; turn = min(1.0, max(0.0, float(turn))); M3 = np.array([So['M'].real, So['M'].imag, 0.0])
    for (jf, top), X in Xs.items():
        ju = top * u                                                        # the side whose 90 bulb stands upright at this end of the quarter
        for low in (True, False):
            # next to the flat 90 bulb the end of the spine that goes up is the far end; next to the upright one the
            # far end goes to the side that stands up (spine -> across -> up)
            qi = secs.index(((1 if top > 0 else 0), jf)) if low else secs.index(((1 if jf == u else 0), ju))
            # how large the half is set: as long along the ring as the flat edge is from the 45 bulb's root to the 90 bulb's
            pl = So['poly'][qi]; hp = pl[len(pl) // 2:]; rg = _at(X, np.ones(24), np.linspace(0.0, 0.5, 24) if low else np.linspace(0.5, 1.0, 24))
            size = float(np.clip(np.linalg.norm(np.diff(rg, axis=0), axis=1).sum() / max(float(np.abs(np.diff(hp)).sum()), 1e-9), SIZE[0], SIZE[1]))
            move = _move(Sc, chain, X, pl, low, a) if turn < 1.0 else None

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
            m, mbox, on = _fin_part(G, So, qi, mesh)
            if not m.any(): continue
            T = Ts[(jf, top)]; qo = secs.index(((1 if jf == u else 0), ju)) if low else secs.index(((1 if top > 0 else 0), jf))    # the other half's quarter
            # which way a height goes beside the arm: as the surface's own direction across has it (_frame)
            pm = np.array([0.25 if low else 0.75]); f0 = _frame(X, np.array([0.7]), pm); r7 = np.array([0.7])
            sg = 1.0 if ((_body(T, pm, r7, np.array([0.2])) - _body(T, pm, r7, np.array([0.0]))) * f0[3]).sum() >= 0 else -1.0

            def lay(P, h, labs, T=T, qi=qi, qo=qo, low=low, moved=moved, sg=sg, m=m):
                """a place of the body with its height: the quarter about the arm (or the upright), in the bulb's
                own coordinates (body). The place lies rho out and lam round its quarter: it goes to the angle psi
                about the spine, rho out; its height goes beside the arm (_laid), by its own page's measure. Near
                the 45 bulb's page that measure goes over to the other half's (MEET): there the height is a mix of
                the place's own and the height of the other half's place that goes to the same angle and rho, each
                by its own measure. So both halves are one surface on that page and past it, where a half goes on
                inside the other (_fin_part). With part B's rule (as high as the place is far from the edge) the
                two measures are the same. A place past the arm is laid on the arm's page. While the half is on
                its way, a place past its cut has no height: the cut is closed."""
                rho, lam = _own(G, So, qi, P); h = np.array(np.broadcast_to(np.asarray(h, float), np.shape(P)), float); P = np.asarray(P, complex)
                lam = np.clip(lam, 0.5 - OVER, 1.0); psi = (1.0 - lam) if low else lam; rho = np.clip(rho, 0.0, 1.0)
                if turn < 1.0:
                    iy = np.clip(np.rint((G['y0'] - P.imag) / G['step']).astype(int), 0, m.shape[0] - 1); ix = np.clip(np.rint((P.real - G['x0']) / G['step']).astype(int), 0, m.shape[1] - 1)
                    h = np.where(m[iy, ix], h, h * min(1.0, max(0.0, (turn - OPEN_FROM) / (1.0 - OPEN_FROM))))
                other = _smooth(np.clip((psi - 0.5 + MEET) / (2.0 * MEET), 0.0, 1.0)); other = other if low else 1.0 - other      # the other half's share of the measure
                if Sc.heights is not G['far'] and (other > 0).any():
                    use = other > 0; Po = OW.place(C, rho[use], _t_of(qo, psi[use] if low else 1.0 - psi[use])); floor = 0.5 * G['step']
                    mine = R.look(G, Sc.heights, P[use], 0.0) / np.maximum(R.look(G, G['far'], P[use], 0.0), floor)
                    theirs = R.look(G, Sc.heights, Po, 0.0) / np.maximum(R.look(G, G['far'], Po, 0.0), floor)
                    h[use] = h[use] * (1.0 + other[use] * (np.clip(theirs / np.maximum(mine, 1e-9), 0.25, 4.0) - 1.0))
                return moved(P, h, b, _laid(G, T, psi, rho, P, h, sg))
            out.append({'q': None, 'where': lay, 'tag': ('across', tuple(chain), jf, top, low, 'fin'), 'part': (m, mbox), 'size': 1.0, 'low': low, 'set': (jf, top, qi, sg), 'on': on})
    return out


BACK_PSI = 13                        # the test: the body of a half of a line is first looked up at this many angles of its half quarter,
BACK_RHO = 41                        # ... this many places out along the arm
BACK_ACR = 17                        # ... and this many beside it
BACK_FROM = 3                         # ... from the nearest so many of them the place is looked for (where the standing lays a bulb over itself a strip holds a point more than once)
BACK_STEPS = 8                       # ... in this many steps (_found)
BACK_REACH = 1.5                     # a side bulb of the line is asked about a point no further from its root than this many of its lengths


def _found(T, x, psi, rho, beta, lo, hi, n=BACK_STEPS):
    """the points of space x in the body of a line (_body): at which angle psi (kept between lo and hi) which place
    (rho out along the arm, beta beside it) stands there, and how far that still is from the point (0: found). From
    the start (psi, rho, beta), in n steps: each takes the body as straight about the place it has come to."""
    dp = 0.5 / (NPSI - 1.0); dr = 0.5 * (BODY_RHO[1] - BODY_RHO[0]); de = 0.5 * (BODY_BETA[1] - BODY_BETA[0]); r_lo, r_hi = BODY_RHO[0], 1.0; e_lo, e_hi = BODY_BETA[0], BODY_BETA[-1]
    for _ in range(n):
        v = x - _body(T, psi, rho, beta); p0 = np.clip(psi - dp, 0.0, 1.0); p1 = np.clip(psi + dp, 0.0, 1.0); r0 = np.clip(rho - dr, r_lo, r_hi); r1 = np.clip(rho + dr, r_lo, r_hi)
        e0 = np.clip(beta - de, e_lo, e_hi); e1 = np.clip(beta + de, e_lo, e_hi)
        J = np.stack([(_body(T, p1, rho, beta) - _body(T, p0, rho, beta)) / (p1 - p0)[:, None], (_body(T, psi, r1, beta) - _body(T, psi, r0, beta)) / (r1 - r0)[:, None],
                      (_body(T, psi, rho, e1) - _body(T, psi, rho, e0)) / (e1 - e0)[:, None]], -1)
        det = np.linalg.det(J); good = np.abs(det) > 1e-14; step = np.zeros_like(v); step[good] = np.linalg.solve(J[good], v[good][..., None])[..., 0]
        psi = np.clip(psi + np.clip(step[:, 0], -0.2, 0.2), lo, hi); rho = np.clip(rho + np.clip(step[:, 1], -0.15, 0.15), r_lo, r_hi); beta = np.clip(beta + np.clip(step[:, 2], -0.4, 0.4), e_lo, e_hi)
    return psi, rho, beta, np.linalg.norm(x - _body(T, psi, rho, beta), axis=1)


def _back_tables(Sc, b):
    """what back needs of the flat bulb b, made once: its line's side bulbs as they are set (K) and the bodies of its halves (F)"""
    from scipy.spatial import cKDTree
    G = Sc.G; So = src(G, b, Sc.way); key = ('_back', int(b), Sc.way, Sc.squeeze); kept = G.setdefault('_across', {})
    if key in kept: return kept[key]
    pcs = pieces(Sc, (int(b),), 1.0, 1.0, cells=4); lab = So['kid'][G['full']]; ins = G['inside'] & (lab >= 0); iy, ix = np.nonzero(ins)
    z = (G['x0'] + G['step'] * ix) + 1j * (G['y0'] - G['step'] * iy); li = lab[iy, ix]; rad = np.zeros(len(So['kids']['lam']) + 1)
    np.maximum.at(rad, li, np.abs(z - So['kids']['at'][li])); ks = [(Pc['set'], Pc['q']) for Pc in pcs if Pc['q'] is not None]; K = None
    if ks:
        K = {nm: np.array([e[0][i] for e in ks]) for i, nm in enumerate(('i', 'root', 'tz', 'nz', 'at', 'to', 'out', 'h', 'size'))}
        K['q'] = np.array([e[1] for e in ks], np.int64); K['rad'] = BACK_REACH * K['size'] * rad[K['i']] + 2.0 * G['step']
    F = []; Ts = body(Sc, (int(b),), 1.0)
    for Pc in pcs:
        if Pc['q'] is not None: continue
        jf, top, qi, sg = Pc['set']; lo, hi = (0.0, 0.5) if Pc['low'] else (0.5, 1.0); T = Ts[(jf, top)]
        # starts: places of the body all through this half
        P_, R_, A_ = np.meshgrid(np.linspace(lo, hi, BACK_PSI), np.linspace(max(FIN_FROM - 0.05, BODY_RHO[0]), 1.0, BACK_RHO), np.linspace(BODY_BETA[0], BODY_BETA[-1], BACK_ACR), indexing='ij'); g = _body(T, P_, R_, A_)
        gap = max(float(np.percentile(np.linalg.norm(np.diff(g, axis=k), axis=-1), 98)) for k in (0, 1, 2))
        F.append({'T': T, 'qi': int(qi), 'sg': float(sg), 'low': bool(Pc['low']), 'lo': lo, 'hi': hi, 'psi': P_.ravel(), 'rho': R_.ravel(), 'beta': A_.ravel(), 'tree': cKDTree(g.reshape(-1, 3)), 'far': 1.5 * gap})
    kept[key] = (K, F); return kept[key]


def back(Sc, b, x):
    """THE RULE TURNED ROUND, for the test (lie.py): the points of space x (x, y, z) that the line across of the flat
    bulb b could hold, taken back the quarter about the arm (or the upright) that set them there -> (which point
    each answer is of, its plate place, its height, the side bulb the place hangs on: 0 the bulb's own body). A
    point can have more than one answer: one for every piece of the line it could be a place of. A point near a side
    bulb of the line goes back to that bulb as it hangs on the flat edge (the piece's own placing, turned round). A
    point in a fin: the angle psi, how far out along the arm (rho) and how far beside it (beta) the point stands in
    the body's table are found (_found: the body's rule solved for the three); rho and psi are the body's own place
    it came from (own.place), beta its height there (_laid, turned round).
    Whether the point is KEPT there is the test's next question (part B's test at the place it came down over, or
    the quarter of a bulb that hangs there)."""
    from scipy.spatial import cKDTree
    G = Sc.G; So = src(G, b, Sc.way); x = np.asarray(x, float); n = len(x); none = (np.zeros(0, np.int64), np.zeros(0, complex), np.zeros(0), np.zeros(0, np.int64))
    if So is None or not n: return none
    K, F = _back_tables(Sc, b); I, P, H, V = [], [], [], []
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
        j = j[m, c]; psi, rho, beta, off = _found(Fp['T'], x[m], Fp['psi'][j], Fp['rho'][j], Fp['beta'][j], Fp['lo'], Fp['hi'])
        ok = (off <= 0.25 * G['step']) & (rho >= FIN_FROM - 0.01) & (np.abs(beta) < BODY_BETA[-1] - 1e-6)
        if not ok.any(): continue
        m = m[ok]; psi = psi[ok]; rho = rho[ok]; beta = beta[ok]
        # one answer for each place found (the starts of a point mostly end in the same place)
        _u, first = np.unique(np.stack([m, np.round(rho / 0.005), np.round(psi / 0.005), np.round(beta / 0.01)], -1).astype(np.int64), axis=0, return_index=True)
        m = m[first]; rho = rho[first]; psi = psi[first]; beta = beta[first]
        q = OW.place(C, rho, _t_of(Fp['qi'], (1.0 - psi) if Fp['low'] else psi))
        hh = Fp['sg'] * beta * np.maximum(R.look(G, G['far'], q, 0.0), 0.5 * G['step']) * np.sqrt((1.0 + np.minimum(rho, 0.999)) / (1.0 - np.minimum(rho, 0.999))) / np.maximum(_grown(rho), 1e-3)
        ok = R.look(G, G['inside'], q, False) & (R.look(G, G['full'], q, 0) == b)
        I.append(m[ok]); P.append(q[ok]); H.append(hh[ok]); V.append(np.zeros(int(ok.sum()), np.int64))
    if not I: return none
    return np.concatenate(I), np.concatenate(P), np.concatenate(H), np.concatenate(V)


def put(Sc, chain, a=1.0, turn=1.0, fin=True, bulbs=True, halves=(True, False), cells=CELLS, mesh=FIN_MESH):
    """draws the line across of the chain's last body into the Scene (see the head) -> how many pieces. turn: see
    pieces. halves: (True,) the halves about the arm alone, (False,) those about the upright. mesh: how fine the 3D
    view's surface of the line's body is (FIN_MESH)."""
    chain = tuple(int(c) for c in chain); b = chain[-1]; n = 0
    for Pc in pieces(Sc, chain, a, turn, cells, mesh):
        if Pc['low'] not in halves: continue
        if Pc['q'] is None:
            if fin: Sc.graft(b, None, Pc['where'], Pc['tag'], a, part=Pc['part'], phase=turn, mesh=mesh, on=Pc['on']); n += 1
        elif bulbs: Sc.graft(b, Pc['q'], Pc['where'], Pc['tag'], a, phase=turn, size=Pc['size']); n += 1
    return n


PIN_NEAR = 0.5                       # on a finer grid a bulb is the pictures' grid's bulb when the two ends and the middle of its spine lie, taken
                                     # together, no further from that bulb's than this share of its spine's length (_followed)


def _count(G, way, least, depth):
    """bulbs_of by the grid's own measure"""
    bodies = G['bodies']; flat = [(int(b),) for b in sorted(bodies, key=lambda b: -bodies[b]['long']) if bodies[b]['long'] >= least and has(G, b, way)]
    out = list(flat)
    if depth >= 2:
        for c in W.spine(G):
            fam = bodies[c]['family']
            out += [(int(c), int(q)) for q in fam.tolist() if q != c and q in bodies and bodies[q]['long'] >= least and has(G, q, way)]
    return out


def _mark(Bd):
    """where a bulb lies: the ends and the middle of its spine, and how long it is (a finer grid finds the bulb by them)"""
    L = Bd['line']; return [round(float(v), 6) for z in (L[0], L[len(L) // 2], L[-1]) for v in (z.real, z.imag)] + [round(float(Bd['long']), 6)]


def _kept_path(G, way, least, depth):
    # (the pictures' grid's cache, whatever grid this run works on)
    return os.path.join(B.HERE, 'cache', 'across_%s_w%d_%s_%d.json' % (G['k'], way, ('%.4f' % least).replace('.', '-'), depth))


def _followed(G, way, kept):
    """the pictures' grid's chains (their bulbs as _mark has them) on this grid -> ([chain], [what could not be followed])"""
    bodies = G['bodies']; ids = sorted(bodies); mid = lambda b: bodies[b]['line'][len(bodies[b]['line']) // 2]
    A = np.array([bodies[b]['line'][0] for b in ids]); Z = np.array([bodies[b]['line'][-1] for b in ids]); M = np.array([mid(b) for b in ids])
    spine = set(int(c) for c in W.spine(G)); to = {}; out = []; lost = []

    def found(m):
        key = tuple(m)
        if key not in to:
            a, c, z = complex(m[0], m[1]), complex(m[2], m[3]), complex(m[4], m[5])
            d = np.minimum(abs(A - a) + abs(Z - z), abs(A - z) + abs(Z - a)) + abs(M - c); i = int(np.argmin(d))
            to[key] = int(ids[i]) if d[i] <= PIN_NEAR * m[6] and has(G, ids[i], way) else None
        return to[key]
    for marks in kept:
        ch = tuple(found(m) for m in marks)
        if None in ch or (len(ch) == 2 and (ch[0] not in spine or ch[1] not in bodies[ch[0]]['family'].tolist())): lost.append(marks[-1][:2])
        else: out.append(ch)
    return out, lost


def bulbs_of(G, way=skin.WAY, least=LEAST, depth=2):
    """the bulbs a picture of the whole fractal draws a line across on -> [chain]: every bulb of the flat fractal
    whose spine is `least` long or longer, and (depth 2) every such bulb of the upright copies of the spine's bulbs.
    (That is every such bulb of every upright copy a picture can hold: a bulb whose family has a bulb with a spine
    that long is a bulb of the spine, and no chain of three bulbs ends in one.)
    Which bulbs those are is the pictures' grid's count. A finer grid (base.GRID, for the tiles of the finest
    choice) measures a spine a little longer or shorter and would count other bulbs in near `least`; so the
    pictures' grid keeps where its bulbs lie (cache/across_...json) and a finer grid follows that list, bulb by
    bulb and in its order (_followed)."""
    w = int(way) if int(way) >= 2 else skin.WAY; key = (w, float(least), int(depth)); got = G.setdefault('_across', {})
    if key in got: return list(got[key])
    path = _kept_path(G, w, least, depth)
    if B.GRID == 1:
        out = _count(G, w, least, depth); bodies = G['bodies']; s = json.dumps({'chains': [[_mark(bodies[b]) for b in ch] for ch in out]}, separators=(',', ':'))
        try:
            if not os.path.isfile(path) or io.open(path, encoding='utf-8').read() != s:
                with io.open(path + '.part%d' % os.getpid(), 'w', encoding='utf-8', newline='\n') as fh: fh.write(s)
                os.replace(path + '.part%d' % os.getpid(), path)
        except OSError: pass                                                # (a place without that folder: nothing finer is made there)
    else:
        try: kept = json.load(io.open(path, encoding='utf-8'))['chains']
        except (OSError, ValueError, KeyError, TypeError): raise SystemExit('fractal %s: the lines across are counted on the pictures\' grid first (kept there: %s)' % (G['k'], path))
        out, lost = _followed(G, w, kept)
        if lost: raise SystemExit('fractal %s, grid %d: %d of the %d bulbs with a line across are not found (at %s)' % (G['k'], B.GRID, len(lost), len(kept), lost[:4]))
    got[key] = list(out)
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
