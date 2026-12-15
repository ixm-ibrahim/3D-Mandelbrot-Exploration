# -*- coding: utf-8 -*-
"""across.py : the line across a bulb (its yz bulbs) on EVERY bulb: the bulb's own edge from a 90 bulb to the 45 bulb
beside it, copied over.

THE THREE PAGES. A bulb has three pages through its middle, at right angles: the flat page (xy), the page through
its spine and straight up (xz: the vertical bulbs, wish.py's standing up), the page through its arm and straight up
(yz: the line across). Where two pages cross they hold the same places:

    xz crosses xy along the spine    the xz page is the flat page rotated a quarter about the spine
    yz crosses xy along the arm      next to the plate the yz page is the flat page rotated a quarter about the arm
    yz crosses xz along the upright  next to the top the yz page is the xz page rotated a quarter about the upright

A quarter about the spine sends 0 bulbs to 0 bulbs and 90 bulbs to 90 bulbs, so the spine takes the whole page. A
quarter about the arm or the upright would send a 0 bulb to where a 90 bulb stands: each of them takes only its own
half of the way, the stretch of the bulb within 45 degrees of it, and the two halves meet in the 45 bulb. So a
quarter of the line across runs 90 -> 45 -> 90: it is the bulb's own edge from a 90 bulb to the 45 bulb beside it,
twice.

THE TWO HALVES of a quarter of the line.

    low    next to the flat 90 bulb: the FLAT bulb's wedge between its arm and the ray to the 45 bulb, as it lies
           (the solid, with the bulbs on its edge), rotated a quarter about the arm. The far end of the spine goes
           up, the root end down.
    high   next to the upright 90 bulb: the UPRIGHT copy's wedge between the upright and the ray to its 45 bulb, as
           the picture's approach stands it (Scene.stand: the warped xz space), brought round the upright onto the
           arm's page. The far end of the spine goes to the side that stands up.

Nothing is laid over a circle. A round bulb's line comes out round because its edge is; any other bulb's line has
the shape of that bulb's own edge.

THE ARM is the bulb's own line from one 90 bulb through the middle to the other (arms.py: the net's arm between
those two partner points; straight on the Basilica, a slow S on Twisted): the line slide 1 draws. The flat wedge is
rotated about it as a shear along the straight line between the two 90 bulbs: a place keeps how far it lies along
that line, and what it has across from the arm's place there goes up (_lam3). The arm's own places stay where they
are, and no place is laid over another. So the line's page is the upright sheet over the arm (flat where the arm
is straight). THE UPRIGHT is the arm as the upright copy has it (approach 3: one straight upright line). The upright
copy stands over its own line on the plate (the spine, as the approach draws it: its foot line). A place of it is
brought round the upright onto the arm's page (_ups3): it keeps its height, lies as far along the arm's straight
line as it stood from the upright along the foot line, and as far out of the arm's page as it stood out of the
copy's. That is a quarter about the upright where the spine is straight and the arm crosses it at right angles (the
Basilica, the Rabbit). Twisted's spine bends and its arm crosses it at a slant, about half a quarter off: there the
copy's bent page is unrolled onto the arm's.

THE WEDGES are told by the bulb's own coordinates (own.py: its root at 1, its far end at -1, the roots of its 90
bulbs at i and -i, every bulb of its edge at the angle the formula's own count gives it): rho is how far out a place
lies (0 the middle, 1 the edge), lam how far round its quarter (0 the spine's end, 1/2 the ray to the 45 bulb, 1
the arm). On Twisted the arm does not lie where those coordinates have 0 along the spine: lam is counted so that it
is 1 ON the arm at every rho (_own, _place).

WHERE THE HALVES MEET. The low half lays the ray to its 45 bulb in the real flat space, the high half lays the ray
to its own in the approach's upright space: two curves, close together for a bulb that is the same on both sides,
further apart on Twisted. Both rays are moved onto the middle between them, place by place by rho (the seam), and a
half's other places by a share of what its ray is moved by: none on the arm (the upright), all of it on the ray,
eased (_half). How thick the line is goes over the same way from the one half's measure to the other's. So next to
the plate the line is the flat solid itself, rotated; at the top it is the upright copy itself, rotated; between
them it goes over from the one space to the other: the blend of the two spaces.

THE BULBS OF THE LINE. A side bulb that hangs on a wedge's edge is set whole, with all that hangs on it, where its
half lays its root: along the laid edge there and out of it, as large as the laid edge is against the flat one
(SIZE). The 45 bulb is set once (by the low half).

WHERE THE BODY BEGINS. Near the bulb's middle a half is no shape of its own: it lies inside the flat bulb's and the
upright copy's solids. Its height grows from nothing at FIN_FROM to all of it at FIN_FULL (_grown; back divides by
the same share). Its places are laid from the middle out all the same: while the solids are flat plates the line is
a plate as thick, the third through the bulb's middle, and it thins away to nothing there as the solids swell.

THE CUTS. The two halves of a quarter are two pieces, cut on the ray to the 45 bulb, and one surface: both end ON
the seam. A surface made of patches cannot end on a ray by itself, so a patch that reaches across the cut has its
places past the cut laid on the seam itself, as far out as they lie, as high as the seam's own side stands there by
their share of their height (_laid): the two halves end on the same curve, and neither lies in the other. (Each
half went on past the cut as the other half's surface before, from its own places: two surfaces of patches that
did not fall on each other, and each showed through the other in splinters.) A piece holds no place past its cut
but near the bulb's middle, where the body has no height of its own (_fin_part, _even), and is told which places
next to it are the bulb's own (_fin_part's `on`, Scene.graft's `on`): they keep their heights, and the piece's
surface ends open, not in a wall down to its middle. The two low halves of one side are one copy, cut on the arm;
so are the two high halves of one end of the upright. While a half is on its way round its cut is closed, and
opens over the last of the way (OPEN_FROM).

THE UPPER HALF FROM EVEN PLACES. A half's surface for the 3D view is made of patches between places of the grid. The
low half takes the flat bulb's own places of the grid, which it only rotates. The high half is the upright copy's,
and approach 3 stands a bulb upright by its arms: where the arms lie close together in the flat bulb (Twisted: along
most of its spine) places next to each other in the flat bulb stand ten and twenty times as far apart in the upright
copy, and patches between THEM would be long splinters, some of them folded over. So there the high half is drawn
from places that lie evenly in the upright copy's own page (_even): for each, the flat place whose copy stands there
(the arm that stands there, and the share of it that is so high: wish.Scene.flat_of's way), laid as any place of the
half is. The same surface, from places that suit it.

EVERY BULB. Nothing here is fitted to a bulb: the middle, the arm and the edge's angles are the bulb's own, the
upright copy is the Scene's own. A bulb too small for the grid to show its 90 bulbs has its coordinates from a
bigger bulb's, by the formula's own steps (own._pulled), so every bulb a picture can show has its line. A bulb of
an upright copy has its line the same way: the line is worked out on the bulb as it lies flat, and carried along
whole as each bulb before it in the chain is stood upright (_carry), as the bulb itself is. A bulb without a net of
arms (a fractal whose every point has its own c: the Mandelbrot set) takes the arm of its own coordinates.

THE MANDELBROT SET'S HEART has its line like any bulb. Its 90 bulbs are the bulbs at its TOP and BOTTOM, where
its edge lies furthest from its spine: the two bulbs of three rounds, at -0.125 + 0.65i and -0.125 - 0.65i (a round
bulb's top and bottom are a quarter round its edge from its root; the heart's a third: mlines.top). Its middle is
where its own coordinates are 0, close to where the line between them crosses the spine.

THE RULE TURNED ROUND (back), for the test (lie.py): a point of space near a line is taken back the quarter that
set it there. A half lays the bulb's own places one to one; which place a point is the copy of is found from the
nearest of a table of the half's laid places, in a few of Newton's steps.

    import across as AC
    AC.has(G, b, way)                  # does body b have a line across (a middle with a bulb over and under it)
    AC.put(Sc, (b,), a=1.0)            # draws the line across of the flat bulb b into the Scene
    AC.put(Sc, (c, b), a=1.0)          # ... of bulb b as it stands in the upright copy of bulb c
    AC.put_all(Sc, a=1.0, depth=2)     # on every bulb of the flat fractal and of the upright copies of the spine
    AC.ring(Sc, chain, side, up, n)    # the rim (rho = 1) of one quarter of the line, for a red line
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
NPSI = 97                            # ... and the places of a quarter of the line: from the flat 90 bulb (0) to the upright one (the last), the 45 bulb the middle one
HALF_NEAR = 0.02                     # a side bulb this near the middle of a quarter (lam 1/2) is the 45 bulb: set once
FIN_FROM = 0.2                       # the body has a height of its own from this far out, and is as high as its places are from FIN_FULL out: between the
FIN_FULL = 0.4                       # two the body's height grows from nothing (_grown). Nearer the middle the body is no shape of its own: it lies
                                     # inside the flat bulb's and the upright copy's solids
SIZE = (0.6, 1.35)                   # a side bulb is set no smaller and no larger than this against the flat fractal
SIZE_OVER = 0.06                     # ... as large as the laid edge is against the flat one over this share of a quarter either side of its root
FIN_MESH = 1.0 / 3.0                 # the body of a line is smooth: the 3D view's surface of it takes every third of the places a side bulb's takes
                                     # (Scene.graft's mesh). A page holds a ninth of the places for it; the bodies were nine tenths of what the lines took.
CELLS = 10                           # a side bulb of fewer places of the grid than this is left out of a picture (it could not be seen)
LEAST = 0.05                         # a bulb whose spine is shorter than this (units) gets no line across in a picture of the whole fractal
OVER_ROOM = 2                        # the two halves of a quarter's body are cut on the ray to the 45 bulb. Past the arm, and near the bulb's middle,
                                     # a half's places reach this many places of the grid further and half a patch of its surface for the 3D view more (_fin_part)
OPEN_FROM = 0.9                      # while a half is on its way its cut is closed (a wall down to its middle); it opens over the last of the way
EVEN_ROOM = 4                        # (approach 3) the even places a high half is drawn from reach this many places of the grid round all the half holds
ARM_ENDS = 8.0                       # the net's arm is taken as the bulb's arm if it ends within this many steps of the grid of the two 90 bulbs' roots
ARM_EASE = 0.2                       # ... and is taken onto the bulb's middle over this share of each half of it
ARM_NECK = 0.9                       # ... how far out its places lie is asked of the bulb's own coordinates up to this far out; from there on: evenly along it
ARM_LOW = 0.08                       # at which angle about the middle the arm lies is asked from this far out (nearer the middle: as it is there),
LAM_MOST = 0.25                      # and is at most this share of a quarter from where the bulb's own coordinates have it
FOOT_FINE = 4                        # the upright copy's foot line is known at this many places to a step of the grid,
FOOT_EVEN = 6.0                      # ... and which way it runs is evened out over this many of them
SEAM_EVEN = 1.0                      # the seam's tables are evened out over this many of RHO's steps
RIM_BACK = 4                         # past the edge (rho beyond 1) a surface goes straight on as over its last so many of RHO's steps


def src(G, b, way=skin.WAY):
    """body b's 90 bulbs, the ends of its spine and the angles of its edge (skin.source) with its own coordinates
    ('_chart': own.chart), its arm ('_arm': _arms) and where the arm lies in those coordinates ('_la') -> None: no
    line across. They are the flat fractal's own and the same for every approach; skin.source reads them through
    approach 2's or 3's tables, so a picture of approach 1 reads them through approach 3's. The MIDDLE of a bulb
    is where its own coordinates are 0 (So['_chart']['M']): the arm goes through it. (skin.source's own middle,
    halfway between the roots of the two 90 bulbs, is the same place for a bulb that is the same on both sides of
    its arm, and close by for the others: the Mandelbrot set's heart has it at -0.125 and its own coordinates' 0
    at -0.153.)"""
    w = int(way) if int(way) >= 2 else skin.WAY; b = int(b)
    if b not in G['bodies']: return None
    C = OW.chart(G, b, w)
    if C is None: return None
    So = skin.source(G, b, w)
    if So is None: So = skin.source(G, b, w, middle=C['M'])
    if So is not None and '_chart' not in So: So['_chart'] = C; So['_b'] = b; So['_arm'] = _arms(G, So); So['_la'] = _arm_lams(G, So)
    return So


def has(G, b, way=skin.WAY):
    """does body b have a line across: a middle with a bulb over it and a bulb under it"""
    try: return b in G['bodies'] and src(G, b, way) is not None
    except Exception: return False


def _rooted(G, b, So):
    """the side bulbs of body b in the order of skin.source's rows -> their body numbers"""
    Bd = G['bodies'][b]; near = skin.SAME_AT * G['step']; R = So['R']
    return [int(q) for q, at, kind in Bd['kids'] if kind == 'side' and min(abs(at - R[1]), abs(at - R[-1])) > near]


def _smooth(w): return w * w * (3.0 - 2.0 * w)


def _arms(G, So):
    """THE ARM of the bulb (the head), its two halves -> {side: its places at RHO, from the middle (rho 0) to the root
    of the 90 bulb on that side (rho 1: that root itself) and straight on past it}; rho is how far out the bulb's
    own coordinates have a place. The net's arm between the two partner points that are the 90 bulbs' roots
    (arms.of), taken onto the bulb's middle where it passes it (ARM_EASE). A bulb without a net, or whose net does
    not end in those roots: the arm of its own coordinates (own.arm: where they are 0 along the spine).
    So['_arm_net'] says which."""
    C = So['_chart']; b = So['_b']; Rt = So['R']; M = C['M']; z = None; out = {}; fine = {}
    try:
        import arms as AR
        K = W.pairs(G, b)
        if K is not None: row = (len(K['x']) - 1) // 2; A = AR.of(G, b, [row]); z = A.get(row) if A else None
    except Exception: z = None
    if z is not None:
        z = np.asarray(z, complex)
        if abs(z[0] - Rt[1]) < abs(z[0] - Rt[-1]): z = z[::-1]
        if max(abs(z[0] - Rt[-1]), abs(z[-1] - Rt[1])) > ARM_ENDS * G['step']: z = None
    if z is not None:
        s = np.r_[0.0, np.cumsum(np.abs(np.diff(z)))]; zf = W._cinterp(np.linspace(0.0, s[-1], 8 * len(z)), s, z); i0 = int(np.argmin(np.abs(OW.at(C, G, zf, near=True))))
        if 0 < i0 < len(zf) - 1 and abs(zf[i0] - M) <= 0.5 * ARM_EASE * min(abs(Rt[1] - M), abs(Rt[-1] - M)):
            for side, part in ((1, zf[i0:]), (-1, zf[:i0 + 1][::-1])):
                part = part.copy(); part[-1] = Rt[side]; sh = np.r_[0.0, np.cumsum(np.abs(np.diff(part)))]; sh = sh / max(sh[-1], 1e-12)
                part = part + (M - part[0]) * (1.0 - _smooth(np.clip(sh / ARM_EASE, 0.0, 1.0)))
                # how far out: as the bulb's own coordinates have its places, up to ARM_NECK; from there on evenly along it to the
                # root (where a bulb narrows to the point its 90 bulb hangs at, Twisted, all of that neck is as good as on the edge)
                r = np.abs(OW.at(C, G, part, near=True)); r[0] = 0.0; r = np.maximum.accumulate(r); j = int(np.argmax(r >= ARM_NECK)) if (r >= ARM_NECK).any() else len(r) - 1
                j = min(j, len(r) - 2); r[j:] = r[j] + (1.0 - r[j]) * (sh[j:] - sh[j]) / max(1.0 - sh[j], 1e-12); r = r + 1e-9 * np.arange(len(r))
                k9 = complex(W._cinterp(np.array([0.9]), r, part)[0]); t = (part[-1] - k9) / max(abs(part[-1] - k9), 1e-12); fine[side] = part
                out[side] = W._cinterp(np.clip(RHO, 0.0, 1.0), r, part) + np.maximum(RHO - 1.0, 0.0) * abs(Rt[side] - M) * t
    So['_arm_net'] = len(out) == 2
    if not So['_arm_net']:
        out = {}
        for side in (1, -1): zc = OW.arm(C, side, RHO); out[side] = zc + np.clip(RHO, 0.0, 1.0) * (Rt[side] - complex(OW.arm(C, side, np.array([1.0]))[0])); fine[side] = out[side][RHO <= 1.0 + 1e-9]
    So['_arm_fine'] = np.concatenate([fine[-1][::-1], fine[1][1:]])           # (the whole arm, from the 90 bulb on the right through the middle to the one on the left)
    return out


def _arm(So, side):
    """the arm of the bulb on `side` at the places RHO (_arms)"""
    return So['_arm'][side]


def _t_of(qi, lam):
    """the edge's angle t of the share lam of quarter qi (skin.SECS; lam 0 at the quarter's end of the spine, 1 at its 90 bulb's root)"""
    end, side = skin.SECS[qi]; lam = np.asarray(lam, float)
    return ((0.5 - 0.25 * lam) if end else 0.25 * lam) if side > 0 else ((0.5 + 0.25 * lam) if end else 1.0 - 0.25 * lam)


def _chart_lam(G, So, qi, P):
    """the plate places P by the bulb's own coordinates as they are, seen from quarter qi -> (rho, lam: 1 where those
    coordinates are 0 along the spine). A place that is not the bulb's own: as the bulb's nearest place."""
    rho, t = OW.polar(So['_chart'], G, P, near=True); end, side = skin.SECS[qi]; tR = 0.25 if side > 0 else 0.75
    d = ((t - tR + 0.5) % 1.0) - 0.5; d = d if (side > 0) == bool(end) else -d
    return rho, 1.0 - 4.0 * d


def _arm_lams(G, So):
    """by quarter, at RHO: at which lam of the bulb's own coordinates (_chart_lam) the arm lies. 1 where the arm is
    the own coordinates' own (the Basilica, the Rabbit: the two are one line); on Twisted up to a tenth of a quarter off"""
    from scipy import ndimage as ndi
    out = {}
    for qi, (end, side) in enumerate(skin.SECS):
        la = np.ones(len(RHO))
        if So.get('_arm_net'):
            lam = _chart_lam(G, So, qi, So['_arm'][side])[1]; la = np.where(RHO < 1.0 - 1e-9, lam, 1.0); k = int(np.searchsorted(RHO, ARM_LOW)); la[:k] = la[k]
            la = np.clip(ndi.gaussian_filter1d(la, 1.0, mode='nearest'), 1.0 - LAM_MOST, 1.0 + LAM_MOST); la[RHO >= 1.0 - 1e-9] = 1.0
        out[qi] = la
    return out


def _own(G, So, qi, P):
    """the plate places P by the bulb's own coordinates, seen from quarter qi -> (rho: how far out, 0 the middle,
    1 the edge; lam: how far round the quarter, 0 at the spine's end, 1/2 on the ray to the 45 bulb, 1 ON THE ARM;
    a place on the other side of the arm has a lam beyond 1). A place that is not the bulb's own: as the bulb's
    nearest place."""
    rho, lam = _chart_lam(G, So, qi, P); la = np.interp(np.clip(rho, 0.0, RHO[-1]), RHO, So['_la'][qi])
    return rho, 0.5 + 0.5 * (lam - 0.5) / (la - 0.5)


def _place(G, So, qi, rho, lam):
    """_own the other way round: the plate places that lie rho out and lam round quarter qi (rho beyond 1: straight on past the edge)"""
    rho = np.asarray(rho, float); la = np.interp(np.clip(rho, 0.0, RHO[-1]), RHO, So['_la'][qi])
    return OW.place(So['_chart'], rho, _t_of(qi, 0.5 + (np.asarray(lam, float) - 0.5) * (la - 0.5) / 0.5))


def _stand(Sc, chain, turns, a, P, labs, h, page=None):
    """Scene.stand, asked from inside a graft too: the standing alone (and past upright the mirror image of before upright).
    page: (how far along the last body's spine, how high) its own places P stand in its upright copy, where they were
    found from there (_even): they stand there, not where the way back from the flat place comes out"""
    put, Sc._put = Sc._put, None; even, Sc._even = getattr(Sc, '_even', False), True; Sc._page = None if page is None else (int(chain[-1]), np.asarray(page[0], float), np.asarray(page[1], float))
    try: return Sc.stand(tuple(chain), tuple(turns), a, P, labs, h)
    finally: Sc._put = put; Sc._even = even; Sc._page = None


def _stood(Sc, chain, P, t, a=1.0, back=False, labs=None, h=0.0):
    """the places of space (plate places P with the heights h) of the last body of the chain, rotated t quarters about
    that body's spine inside the copy the bodies before it give (each stood upright) -> (x, y, z). back: rotated the
    other way round. labs: the number of the body each place belongs to (without it: the body itself)."""
    b = int(chain[-1]); P = np.asarray(P, complex); q = P; h = np.broadcast_to(np.asarray(h, float), P.shape)
    if labs is None: labs = np.full(P.shape, b, np.int64)
    if t != 0.0: q, h = _stand(Sc, (b,), (float(t),), a, P, labs, h)
    if back: h = -np.asarray(h)
    if len(chain) > 1: q, h = _stand(Sc, chain, (1.0,) * (len(chain) - 1) + (0.0,), a, q, labs, h)
    return np.stack([np.real(q), np.imag(q), np.asarray(h, float)], -1)


def _carry(Sc, chain, a, x):
    """places of space (x, y, z) worked out on the chain's last bulb as it lies flat, carried along as each bulb before
    it in the chain is stood upright (Scene.stand carries what hangs on a bulb whole) -> (x, y, z)"""
    if len(chain) < 2: return x
    sh = x.shape; x = x.reshape(-1, 3); q, h = _stand(Sc, chain, (1.0,) * (len(chain) - 1) + (0.0,), a, x[:, 0] + 1j * x[:, 1], np.full(len(x), int(chain[-1]), np.int64), x[:, 2])
    return np.stack([np.real(q), np.imag(q), np.asarray(h, float)], -1).reshape(sh)


def _about(c, d, ang, x):
    """the points x (x, y, z) rotated by the angle ang about the line through c in the direction d (length 1)"""
    v = x - c; cs, sn = math.cos(ang), math.sin(ang)
    return c + v * cs + np.cross(d, v) * sn + d * (v * d).sum(-1, keepdims=True) * (1.0 - cs)


def _hkey(Sc):
    """what tells the shapes of one Scene from another's, for the tables kept: how far a copy is pressed down, and the heights the solids swell to"""
    return (float(Sc.squeeze), float(np.asarray(Sc.heights[::37, ::41], np.float64).sum()))


def _kept_for(kept, key):
    """the tables kept under `key` (kind, chain, way, swelling, _hkey) are the chain's only ones but those of the
    full swelling of the same shapes: a picture that swells level by level (slide 1) would else keep every level's"""
    for other in [o for o in kept if isinstance(o, tuple) and len(o) > 4 and o[:3] == key[:3] and o != key and not (o[3] == 1.0 and o[4:] == key[4:])]: del kept[other]


def _hs(Sc, a, P):
    """how high the swollen solid stands over the bulb's own places P, as Scene.graft hands their heights to a piece"""
    P = np.asarray(P, complex); lo = (1.0 - a) * W.PLATE / 2.0; sw = a * (1.0 - Sc.squeeze) if (Sc.squeeze > 0 and a > 0) else a
    return np.maximum(np.maximum(lo, sw * W.Level(Sc.G).at(Sc.heights, P.real, P.imag)), 1e-5)


def _lam3(Q, P, h):
    """THE QUARTER ABOUT THE ARM: the bulb's flat places P with the heights h -> (x, y, z). A place lies al along the
    straight line between the two 90 bulbs and sg across from it; the arm's place there lies de across. The place
    keeps al; what it has across from the arm goes up (the far end of the spine: up), and its height goes across."""
    P = np.asarray(P, complex); v = P - Q['M']; al = (v * np.conj(Q['d'])).real; sg = (v * np.conj(Q['n'])).real; de = np.interp(al, Q['al'], Q['de'])
    q = Q['M'] + al * Q['d'] + (de - Q['tau'] * np.asarray(h, float)) * Q['n']; return np.stack([q.real, q.imag, Q['tau'] * (sg - de)], -1)


def _foot(Q, q):
    """the upright copy's foot line seen from the plate places q -> (how far along it the nearest place of it lies
    from the upright: towards the far end of the spine +, the line's direction there)"""
    F = Q['foot']; q = np.asarray(q, complex).ravel(); _, i = F['tree'].query(np.c_[q.real, q.imag]); t = F['t'][i]
    return F['s'][i] + ((q - F['z'][i]) * np.conj(t)).real, t


def _ups(Sc, Q, P, h, page=None):
    """THE UPRIGHT COPY ONTO THE ARM'S PAGE: the bulb's own flat places P with the heights h, as the upright copy has
    them (Scene.stand, the picture's approach), brought round the upright -> (the places (x, y, z) their middles (no
    height) come to, how far along Q['n'] their heights take them from there). A place keeps how high it stands; it
    lies as far along the arm's straight line as it stood from the upright along the copy's foot line (the far end
    of the spine: to the side that stands up), on the arm's page there; and as far out of that page as it stood
    out of the copy's. page: where the places stand in the upright copy, where that is known (_stand)."""
    b = Q['b']; P = np.asarray(P, complex).ravel(); n = len(P); h = np.array(np.broadcast_to(np.asarray(h, float), (n,)), float); thick = bool(h.any())
    if page is not None and thick: page = (np.concatenate([page[0], page[0]]), np.concatenate([page[1], page[1]]))
    q1, z1 = _stand(Sc, (b,), (1.0,), Q['a'], np.concatenate([P, P]) if thick else P, np.full(2 * n if thick else n, b, np.int64), np.concatenate([np.zeros(n), h]) if thick else np.zeros(n), page)
    q1 = np.asarray(q1, complex); sg, t = _foot(Q, q1[:n]); al = Q['u'] * sg; q = Q['M'] + al * Q['d'] + np.interp(al, Q['al'], Q['de']) * Q['n']
    return np.stack([q.real, q.imag, np.asarray(z1, float)[:n]], -1), (Q['u'] * ((q1[n:] - q1[:n]) * np.conj(1j * t)).real if thick else np.zeros(n))


def _ups3(Sc, Q, P, h):
    """the bulb's own flat places P with the heights h, as the upright copy brought onto the arm's page has them (_ups) -> (x, y, z)"""
    x, w = _ups(Sc, Q, P, h); return x + w[:, None] * np.array([Q['n'].real, Q['n'].imag, 0.0])


def _geom(Sc, chain, a=1.0):
    """what lays the line across of the chain's last body, on that body as it lies flat -> None (no line), or
        'M', 'd', 'n'    the middle, the direction of the straight line from the 90 bulb on the right to the one on the left, and the direction to its left
        'al', 'de'       the arm: how far along that line and how far across from it its places lie (_lam3)
        'tau'            which way round the quarter about the arm goes (the far end of the spine goes up)
        'foot'           the upright copy's foot line (what it stands over on the plate): 'z' its places, 's' how far along it each lies from
                         the upright (towards the far end of the spine: +), 't' its direction there, 'tree' the places for a search
        'seam'           by quarter of the line (side of the flat 90 bulb, +1 the upright 90 bulb on top / -1 underneath), at RHO along the rays to
                         the two 45 bulbs: 'M' the seam itself, the middle between the two rays, evened out; 'F' how far out of it, and which way, the
                         side of the solid stands there that the low half counts as up (the mean of the two halves' own, each as high as its place);
                         'Dl', 'Dh' what the low and the high half's ray is moved by onto the seam; 'Kl', 'Kh' the way out of the surface there for
                         one unit of a place's height, for the low and the high half ('F' by how high the half's place stands); 's' whether the two
                         halves count heights the same way round (1, -1); 'ql', 'qh' the quarters of the bulb (skin.SECS) the low and the high half
                         are copies of"""
    from scipy import ndimage as ndi
    G = Sc.G; chain = tuple(int(c) for c in chain); b = chain[-1]; So = src(G, b, Sc.way)
    if So is None: return None
    a = float(a); key = ('_geom', chain, Sc.way, a) + _hkey(Sc); kept = G.setdefault('_across', {})
    if key in kept: return kept[key]
    Bd = G['bodies'][b]; M = So['_chart']['M']; Rt = So['R']; u = 1 if Bd['up'] >= 0 else -1; d = (Rt[1] - Rt[-1]) / abs(Rt[1] - Rt[-1]); n = 1j * d
    keep = RHO <= 1.0 + 1e-9; arm = So['_arm_fine']
    al = np.maximum.accumulate(((arm - M) * np.conj(d)).real) + 1e-12 * np.arange(len(arm)); de = ((arm - M) * np.conj(n)).real
    Q = {'So': So, 'b': b, 'chain': chain, 'a': a, 'M': M, 'd': d, 'n': n, 'al': al, 'de': de, 'tau': 1.0 if ((So['E'][1] - M) * np.conj(n)).real >= 0 else -1.0, 'u': u}
    # the upright copy's foot line: the spine's places as the copy has them, counted from where it has the arm's (the upright)
    from scipy.spatial import cKDTree
    m = max(65, int(math.ceil(FOOT_FINE * Bd['long'] / G['step']))); sl = np.linspace(0.0, Bd['long'], m); lab = np.full(m, b, np.int64)
    fz = np.asarray(_stand(Sc, (b,), (1.0,), a, W.on_line(Bd, sl)[0], lab, np.zeros(m))[0], complex)
    if abs(fz[0] - So['E'][1]) < abs(fz[-1] - So['E'][1]): fz = fz[::-1]
    ft = np.gradient(ndi.gaussian_filter1d(fz.real, FOOT_EVEN, mode='nearest') + 1j * ndi.gaussian_filter1d(fz.imag, FOOT_EVEN, mode='nearest')); ft = ft / np.maximum(np.abs(ft), 1e-12)
    fs = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(fz)))]); w = max(1, len(arm) // 16); mida = arm[len(arm) // 2 - w:len(arm) // 2 + w + 1]
    qa = np.asarray(_stand(Sc, (b,), (1.0,), a, mida, np.full(len(mida), b, np.int64), np.zeros(len(mida)))[0], complex).mean(); i = int(np.argmin(np.abs(fz - qa)))
    Q['foot'] = {'z': fz, 's': fs - (fs[i] + ((qa - fz[i]) * np.conj(ft[i])).real) + 1e-12 * np.arange(m), 't': ft, 'tree': cKDTree(np.c_[fz.real, fz.imag])}
    secs = [tuple(s) for s in So['secs']]; Q['seam'] = {}; rim = int(np.nonzero(keep)[0][-1]); use = (RHO >= 0.3) & keep

    def held(T): T = T.copy(); T[rim + 1:] = T[rim]; return T

    def even(T): return ndi.gaussian_filter1d(held(T), SEAM_EVEN, axis=0, mode='nearest')
    for jf in (1, -1):
        for top in (1, -1):
            # next to the flat 90 bulb the end of the spine that goes up is the far end; next to the upright one the
            # far end goes to the side that stands up (spine -> across -> up)
            ql = secs.index(((1 if top > 0 else 0), jf)); qh = secs.index(((1 if jf == u else 0), top * u))
            Pl = _place(G, So, ql, RHO, 0.5); Ph = _place(G, So, qh, RHO, 0.5); Hl = _hs(Sc, a, Pl); Hh = _hs(Sc, a, Ph)
            xl = _lam3(Q, Pl, 0.0); xh = _ups3(Sc, Q, Ph, 0.0); ul = (_lam3(Q, Pl, Hl) - xl) / Hl[:, None]; uh = (_ups3(Sc, Q, Ph, Hh) - xh) / Hh[:, None]
            s = 1.0 if float((ul[use] * uh[use]).sum()) >= 0 else -1.0
            Mi = even(0.5 * (xl + xh)); Fc = even(0.5 * (Hl[:, None] * ul + s * Hh[:, None] * uh))
            Q['seam'][(jf, top)] = {'M': Mi, 'F': Fc, 'Dl': held(Mi - xl), 'Dh': held(Mi - xh), 'Kl': held(Fc / Hl[:, None]), 'Kh': held(s * Fc / Hh[:, None]), 's': s, 'ql': ql, 'qh': qh}
    kept[key] = Q; _kept_for(kept, key); return Q


def _half(Sc, Q, key, low, P, rho, lam, hg, page=None):
    """WHERE THE HALVES MEET (the head): the bulb's own places P (rho out, lam round the half's quarter, lam 1/2 to 1)
    with the heights hg, as one half of the quarter `key` of the line lays them, on the bulb as it lies flat -> (x, y, z).
    The half's own quarter (about the arm: low; about the upright), and the share f of what the ray to the 45 bulb is
    moved by to the seam: none on the arm, all of it on the ray. The height goes out of the surface as the half's own
    quarter has it, and on the ray as the seam does."""
    S = Q['seam'][key]; P = np.asarray(P, complex); n = len(P); hg = np.array(np.broadcast_to(np.asarray(hg, float), (n,)), float)
    f = _smooth(np.clip(2.0 * (1.0 - np.asarray(lam, float)), 0.0, 1.0))[:, None]; rc = np.clip(rho, 0.0, 1.0)

    def tab(T): return np.stack([np.interp(rc, RHO, T[:, k]) for k in range(3)], -1)
    if low:
        out = -Q['tau'] * Q['n']; return _lam3(Q, P, 0.0) + f * tab(S['Dl']) + hg[:, None] * ((1.0 - f) * np.array([out.real, out.imag, 0.0]) + f * tab(S['Kl']))
    x, w = _ups(Sc, Q, P, hg, page)
    return x + f * tab(S['Dh']) + (1.0 - f) * w[:, None] * np.array([Q['n'].real, Q['n'].imag, 0.0]) + f * hg[:, None] * tab(S['Kh'])


def _grown(rho):
    """the share of its height a place of the body has, rho out along the arm: nothing at FIN_FROM, all of it from FIN_FULL out"""
    return _smooth(np.clip((np.asarray(rho, float) - FIN_FROM) / (FIN_FULL - FIN_FROM), 0.0, 1.0))


def _laid(Sc, Q, key, low, P, h, page=None):
    """the bulb's own places P with the heights h as a half of the quarter `key` of the line lays them, on the bulb as
    it lies flat -> (x, y, z). Near the middle of the bulb the body has a share of its height only (_grown), and is
    never thinner than the plate that the solids are while they are flat: there the line is a third plate through the
    bulb's middle. A place
    past the half's cut (the ray to the 45 bulb) is laid ON the seam, as far out as it lies: on the seam's own side
    there, by the share of its solid's height that it is handed. So a patch across the cut ends on the seam, and the
    two halves end on one curve. page: where the places stand in the upright copy, where the high half's places
    were found from there (_even)."""
    G = Sc.G; So = Q['So']; S = Q['seam'][key]; qi, qo = (S['ql'], S['qh']) if low else (S['qh'], S['ql']); P = np.asarray(P, complex).ravel()
    h = np.broadcast_to(np.asarray(h, float), P.shape); rho, lam = _own(G, So, qi, P); rho = np.clip(rho, 0.0, 1.0)
    hg = np.sign(h) * np.maximum(np.abs(h) * _grown(rho), np.minimum(np.abs(h), (1.0 - float(Q['a'])) * W.PLATE / 2.0))      # (never thinner than the plate the solids are while they are flat)
    x = np.zeros((len(P), 3)); past = lam < 0.5; m = ~past
    if m.any(): x[m] = _half(Sc, Q, key, low, P[m], rho[m], lam[m], hg[m], None if (page is None or low) else (page[0][m], page[1][m]))
    if past.any():
        rc = rho[past]; r = (hg[past] / _hs(Sc, Q['a'], P[past])) * (1.0 if low else S['s'])
        x[past] = np.stack([np.interp(rc, RHO, S['M'][:, k]) + r * np.interp(rc, RHO, S['F'][:, k]) for k in range(3)], -1)
    return x


def surface(Sc, chain, a=1.0):
    """the middle surface of the four quarters of the line across of the chain's last body -> {(side of the flat 90
    bulb, +1 the upright 90 bulb on top / -1 underneath): X[rho, psi] (x, y, z)}, or None (no line). psi goes from
    the flat 90 bulb (0) over the 45 bulb (the middle one) to the upright 90 bulb (the last): up to the middle the
    low half's places at lam = 1 - psi, from there the high half's at lam = psi (psi as a share of the quarter),
    each as _half lays it. X[:, 0] is the arm itself and X[:, -1] the upright; X[rho = 1] is the line's rim: the
    bulb's own edge from the flat 90 bulb to its 45 bulb, and from the upright copy's 45 bulb to its 90 bulb.
    Past the edge (rho beyond 1) the surface goes straight on."""
    G = Sc.G; chain = tuple(int(c) for c in chain); Q = _geom(Sc, chain, a)
    if Q is None: return None
    So = Q['So']; a = float(a); key = ('_across', chain, Sc.way, a) + _hkey(Sc); kept = G.setdefault('_across', {})
    if key not in kept:
        keep = RHO <= 1.0 + 1e-9; r1 = RHO[keep]; nr = len(r1); psi = np.linspace(0.0, 1.0, NPSI); mid = NPSI // 2; X = {}; u = Q['u']
        for (jf, top), S in Q['seam'].items():
            T = np.zeros((len(RHO), NPSI, 3))
            for low, cols, qi in ((True, np.arange(0, mid + 1), S['ql']), (False, np.arange(mid + 1, NPSI), S['qh'])):
                lam = (1.0 - psi[cols]) if low else psi[cols]; rr = np.repeat(r1, len(cols)); ll = np.tile(lam, nr)
                T[:nr, cols] = _half(Sc, Q, (jf, top), low, _place(G, So, qi, rr, ll), rr, ll, 0.0).reshape(nr, len(cols), 3)
            T[:nr, 0] = _lam3(Q, So['_arm'][jf][keep], 0.0); T[:nr, -1] = _ups3(Sc, Q, So['_arm'][top * u][keep], 0.0)
            T[nr:] = T[nr - 1] + ((RHO[nr:] - RHO[nr - 1]) / (RHO[nr - 1] - RHO[nr - 1 - RIM_BACK]))[:, None, None] * (T[nr - 1] - T[nr - 1 - RIM_BACK])
            X[(jf, top)] = _carry(Sc, chain, a, T)
        kept[key] = X; _kept_for(kept, key)
    return kept[key]


def _at(X, rho, psi):
    """the surface X at rho and psi (psi: a share of the quarter, 0..1) -> (x, y, z)"""
    r = np.clip((np.asarray(rho, float) - RHO[0]) / (RHO[1] - RHO[0]), 0.0, len(RHO) - 1.000001); p = np.clip(np.asarray(psi, float), 0.0, 1.0) * (NPSI - 1.000001)
    i = r.astype(int); j = p.astype(int); fr = (r - i)[..., None]; fp = (p - j)[..., None]
    return (1 - fr) * (1 - fp) * X[i, j] + fr * (1 - fp) * X[i + 1, j] + (1 - fr) * fp * X[i, j + 1] + fr * fp * X[i + 1, j + 1]


def _unit(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)


def _frame(X, rho, psi, d=0.03):
    """at rho and psi of the surface X: the place, the direction along the rim as psi grows, the direction out
    along the arm (at right angles to the first) and the direction across the surface -> four of (x, y, z)"""
    p0 = np.clip(psi - d, 0.0, 1.0); p1 = np.clip(psi + d, 0.0, 1.0); e_psi = _unit(_at(X, rho, p1) - _at(X, rho, p0))
    o = _at(X, rho + d, psi) - _at(X, rho - d, psi); e_out = _unit(o - (o * e_psi).sum(-1, keepdims=True) * e_psi)
    return _at(X, rho, psi), e_psi, e_out, np.cross(e_psi, e_out)


def _fin_part(G, So, qi, mesh=None):
    """the bulb's own places that a half of the body of its line is made from, seen from quarter qi: from the ray to
    the 45 bulb to the arm, by its own coordinates (_own), from the bulb's middle out -> (a grid of the flat fractal (bool),
    the part of the grid they lie in, `on`: the bulb's own places next to them (a grid, bool)).
    The half is cut on the ray to the 45 bulb, where the other half goes on with the same surface. A surface made of
    patches cannot end ON a ray: at the places `on` the surface goes one patch further as high as it is
    (Scene.graft), and of such a patch the places past the ray are laid on the seam (_laid), so there is no wall and
    no gap between the halves, and neither lies in the other. Past the arm, where the half next to it is the same
    copy, and near the bulb's middle (to FIN_FROM out, where the body has no height of its own) the places reach
    OVER_ROOM places of the grid further and half a patch of the 3D view's surface more (mesh: wish.laid_stride)."""
    from scipy import ndimage as ndi
    C = So['_chart']; r0, r1, c0, c1 = C['box']; fm = So.setdefault('_fin', {})
    if qi not in fm:
        w = C['w']; ok = np.isfinite(w.real); end, side = skin.SECS[qi]; rho = np.abs(np.where(ok, w, 0.0))
        t = (np.angle(np.where(ok, w, 1.0)) / (2.0 * math.pi)) % 1.0; d = ((t - (0.25 if side > 0 else 0.75) + 0.5) % 1.0) - 0.5; lam = 1.0 - 4.0 * (d if (side > 0) == bool(end) else -d)
        lam = 0.5 + 0.5 * (lam - 0.5) / (np.interp(np.clip(rho, 0.0, RHO[-1]), RHO, So['_la'][qi]) - 0.5)                  # (1 on the arm: _own)
        own = ok & So['own'][r0:r1, c0:c1]; exact = own & (lam >= 0.5) & (lam <= 1.0)
        fm[qi] = {'own': own, 'far': ndi.distance_transform_edt(~exact).astype(np.float32) if exact.any() else np.full(own.shape, 1e9, np.float32), 'by': {},
                  'side': own & ((lam >= 0.5) | (rho <= FIN_FROM))}                # (the half's side of its cut, and the middle, where the body has no height of its own)
    F = fm[qi]

    def whole(part_):
        # (kept as the part of the grid the bulb lies in: a whole grid for each half of each bulb was 2 GB on Twisted)
        m = np.zeros(G['full'].shape, bool); m[r0:r1, c0:c1] = part_; return m

    def part(reach):
        if reach not in F['by']:
            mm = F['side'] & (F['far'] <= reach); ys, xs = np.nonzero(mm); H, Wd = G['full'].shape           # (the part of the grid: as skin._box, three places of room round it)
            F['by'][reach] = (mm, (max(r0 + int(ys.min()) - 3, 0), min(r0 + int(ys.max()) + 4, H), max(c0 + int(xs.min()) - 3, 0), min(c0 + int(xs.max()) + 4, Wd)) if len(ys) else (0, 0, 0, 0))
        return F['by'][reach]
    mesh = FIN_MESH if mesh is None else mesh; want = max(1, int(round(W.MESH_STRIDE / max(float(mesh), 1e-6)))); reach = OVER_ROOM
    for _ in range(4):
        m, box = part(reach); need = OVER_ROOM + min(W.laid_stride(mesh, box[1] - box[0], box[3] - box[2]), want) // 2
        if need <= reach: break
        reach = need
    m, box = part(reach)
    return whole(m), box, whole(F['own'])


def _even(Sc, Q, key, mesh=None):
    """THE UPPER HALF FROM EVEN PLACES (the head), for the high half of the quarter `key` of the line of the bulb Q
    is of -> None (the picture's approach does not stand this bulb upright by its arms: the half is drawn from the
    flat bulb's own places, _fin_part), or
        'part'    (a grid of the flat fractal (bool), the part of the grid they lie in): the stretch of the grid the half is
                  drawn FROM (Scene.graft, anywhere). Each of its places is taken for a place of the upright copy's page:
                  one place of the grid on is one step of the grid on in the page (along the bulb's spine; up)
        'flat'    flat(P) -> (the bulb's own flat place whose copy stands at the page's place that the grid place P is
                  taken for (a place past the copy's edge: the place of the edge under or over it), whether that is a
                  place of the copy, whether it is one of the piece's own: of the half or within reach of it, the
                  page's place itself: how far along the spine, how high)
    The piece's own places are the half's (lam from 1/2 to 1, by the bulb's own coordinates of the flat place) and,
    as _fin_part's, those within reach of them in the page past the upright and near the bulb's middle."""
    from scipy import ndimage as ndi
    G = Sc.G; b = Q['b']; So = Q['So']; Pl = W.plan(G, b, Sc.way); N = Pl.get('NET') if Pl is not None else None
    if N is None: return None
    import arms as AR
    qi = Q['seam'][key]['qh']; step = G['step']; kept = So.setdefault('_even', {}); kk = (qi, Sc.way); Hh, Wd = G['full'].shape

    def flat_of(s1, b1):
        x = np.interp(s1, N['S'], N['x']); hx = np.interp(x, N['x'], N['H']); ins = (s1 > N['S'][0]) & (s1 < N['S'][-1]) & (np.abs(b1) < hx)
        return AR.places(G, b, x, np.clip(b1 / np.maximum(hx, 1e-9), -1.0, 1.0)), ins, (np.clip(s1, N['S'][0], N['S'][-1]), np.clip(b1, -hx, hx))
    if kk not in kept:
        rr = np.repeat(np.linspace(0.0, 1.0, 41), 33); ll = np.tile(np.linspace(0.5, 1.0, 33), 41); s1, b1 = W.upright(G, b, Sc.way, _place(G, So, qi, rr, ll))[2:]
        pad = (OVER_ROOM + 2 * int(round(W.MESH_STRIDE / FIN_MESH)) + EVEN_ROOM) * step           # (room for the reach of a surface half as fine as the body's own)
        s_lo = float(s1.min()) - pad; b_lo = float(b1.min()) - pad; nc = int(math.ceil((float(s1.max()) + pad - s_lo) / step)) + 1; nr = int(math.ceil((float(b1.max()) + pad - b_lo) / step)) + 1
        if nr > Hh or nc > Wd: kept[kk] = None
        else:
            # (the stretch of the grid: round the bulb's middle. Which places of the grid they are says nothing, but the solid
            #  there is the bulb's own, which is what a picture of the plate under a piece shows)
            M = Q['M']; r0 = min(max(int(round((G['y0'] - M.imag) / step)) - nr // 2, 0), Hh - nr); c0 = min(max(int(round((M.real - G['x0']) / step)) - nc // 2, 0), Wd - nc)
            Pf, ins, _pg = flat_of(np.tile(s_lo + step * np.arange(nc), nr), np.repeat(b_lo + step * np.arange(nr), nc)); exact = np.zeros(nr * nc, bool)
            side = np.zeros(nr * nc, bool)
            if ins.any(): rho, lam = _own(G, So, qi, Pf[ins]); exact[ins] = (lam >= 0.5) & (lam <= 1.0); side[ins] = (lam >= 0.5) | (rho <= FIN_FROM)
            exact = exact.reshape(nr, nc); ins = ins.reshape(nr, nc)
            kept[kk] = {'at': (r0, c0, s_lo, b_lo), 'ins': ins, 'side': side.reshape(nr, nc), 'far': ndi.distance_transform_edt(~exact).astype(np.float32) if exact.any() else np.full(exact.shape, 1e9, np.float32), 'by': {}}
    E = kept[kk]
    if E is None: return None
    r0, c0, s_lo, b_lo = E['at']; nr, nc = E['ins'].shape; mesh = FIN_MESH if mesh is None else mesh; want = max(1, int(round(W.MESH_STRIDE / max(float(mesh), 1e-6))))
    reach = OVER_ROOM + min(W.laid_stride(mesh, nr, nc), want) // 2
    if reach not in E['by']: E['by'][reach] = E['side'] & (E['far'] <= reach)
    mm = E['by'][reach]
    if not mm.any(): return None
    m = np.zeros(G['full'].shape, bool); m[r0:r0 + nr, c0:c0 + nc] = mm

    def flat(P):
        P = np.asarray(P, complex); c = (P.real - G['x0']) / step - c0; r = (G['y0'] - P.imag) / step - r0; Pf, ins, pg = flat_of(s_lo + step * c, b_lo + step * r)
        ri = np.rint(r).astype(np.int64); ci = np.rint(c).astype(np.int64); ok = (ri >= 0) & (ri < nr) & (ci >= 0) & (ci < nc)
        return Pf, ins, ok & mm[np.clip(ri, 0, nr - 1), np.clip(ci, 0, nc - 1)], pg
    return {'part': (m, (max(r0 - 3, 0), min(r0 + nr + 4, Hh), max(c0 - 3, 0), min(c0 + nc + 4, Wd))), 'flat': flat}


def _move(Sc, chain, X, pk, low, a=1.0):
    """how a half of a quarter of the line goes while it is on its way: about the arm from where it lies flat (low),
    about the upright from where it stands in the upright copy (the straight line from the middle to the 90 bulb's
    root, as the Scene has it there). X: the quarter's surface; pk: a place of the flat edge the half is a copy of,
    halfway along it -> (the 90 bulb's root, the direction of the line it goes about, the angle, the quarters about
    the spine it starts at: 0 flat, 1 upright)"""
    c0 = _at(X, 0.0, 0.0 if low else 1.0); c1 = _at(X, 1.0, 0.0 if low else 1.0); d = _unit(c1 - c0)
    s0 = _stood(Sc, chain, np.array([pk]), 0.0 if low else 1.0, a)[0]; s1 = _at(X, 1.0, 0.25 if low else 0.75)
    sg = 1.0 if np.linalg.norm(_about(c1, d, 0.5 * math.pi, s0) - s1) <= np.linalg.norm(_about(c1, d, -0.5 * math.pi, s0) - s1) else -1.0
    return (c1, d, sg * 0.5 * math.pi, 0.0 if low else 1.0)


def half_line(Sc, chain, side, top, low, turn=1.0, n=25, a=1.0):
    """one half of one quarter of the line across of the chain's last body, as a line: the stretch of the bulb's
    edge from its 90 bulb to the 45 bulb next to it that the half is a copy of (pieces: low, the flat edge next to
    the flat 90 bulb on `side`; not low, the edge of the upright copy next to the upright 90 bulb on top, top 1, or
    underneath), where it is when the half has come `turn` of its way: 0 the stretch itself, on the edge it is a
    copy of; 1 on the line (its rim, rho = 1)
    -> (plate places, heights) from the 90 bulb's root to the 45 bulb's place, for a red line; None: no line"""
    G = Sc.G; b = int(chain[-1]); So = src(G, b, Sc.way); Xs = surface(Sc, chain, a)
    if Xs is None or (int(side), int(top)) not in Xs: return None
    X = Xs[(int(side), int(top))]; S = _geom(Sc, chain, a)['seam'][(int(side), int(top))]; qi = S['ql'] if low else S['qh']
    lam = np.linspace(1.0, 0.5, int(n)); turn = min(1.0, max(0.0, float(turn))); x = _at(X, np.ones(len(lam)), (1.0 - lam) if low else lam)
    if turn < 1.0:
        P = _place(G, So, qi, np.ones(len(lam)), lam); c, d, ang, t0 = _move(Sc, chain, X, complex(_place(G, So, qi, 1.0, 0.75)), low, a)
        x = _about(c, d, turn * ang, (1.0 - turn) * _stood(Sc, chain, P, t0, a) + turn * _about(c, d, -ang, x))
    return x[:, 0] + 1j * x[:, 1], x[:, 2]


def pieces(Sc, chain, a=1.0, turn=1.0, cells=CELLS, mesh=None):
    """the pieces of the line across of the chain's last body -> [{'q': the side bulb (None: the body's own fin),
    'where': where its places of space go (Scene.graft), 'tag', 'part': the fin's places, 'size', 'low'; 'free':
    the fin is drawn FROM its places, which are not the bulb's own (_even), 'flat': which of the bulb's they stand for}]. Each
    quarter of the line has two halves: next to the flat 90 bulb the flat bulb's wedge from that bulb to the 45
    bulb (the quarter about the arm: low), next to the upright 90 bulb the upright copy's wedge from THAT bulb to
    its 45 bulb (the quarter about the upright). turn: how far each half has come on its quarter (1: there; 0: the
    first still lies flat, the second still stands in the upright copy). cells: side bulbs of fewer places of the
    grid are left out. mesh: how fine the 3D view's surface of the body is to be (put): the body's places reach past
    its two cuts by half a patch of that surface (_fin_part). 'on': where the surface goes on past the piece's edge
    (Scene.graft)."""
    G = Sc.G; chain = tuple(int(c) for c in chain); b = chain[-1]; So = src(G, b, Sc.way); Xs = surface(Sc, chain, a)
    if Xs is None: return []
    Q = _geom(Sc, chain, a); C = So['_chart']; rows = So['kids']; nums = _rooted(G, b, So); out = []
    if '_cells' not in So: So['_cells'] = np.bincount(So['kid'][G['full']][G['inside'] & (So['kid'][G['full']] >= 0)], minlength=len(nums) + 1)
    big = So['_cells']; turn = min(1.0, max(0.0, float(turn)))
    for (jf, top), X in Xs.items():
        S = Q['seam'][(jf, top)]
        for low in (True, False):
            qi = S['ql'] if low else S['qh']
            move = _move(Sc, chain, X, complex(_place(G, So, qi, 1.0, 0.75)), low, a) if turn < 1.0 else None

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
                e_to = -e_psi if low else e_psi                               # along the rim towards the 90 bulb this half hangs on
                tz, nz, root = complex(rows['ts'][i]), complex(rows['ns'][i]), complex(rows['at'][i]); hand = 1.0 if (np.conj(tz) * nz).imag >= 0 else -1.0
                # how large: as long as the laid edge is about the root against the flat edge there
                l0 = max(0.5, lam - SIZE_OVER); l1 = min(1.0, lam + SIZE_OVER); fl = abs(complex(_place(G, So, qi, 1.0, l1)) - complex(_place(G, So, qi, 1.0, l0)))
                ln = float(np.linalg.norm(_at(X, 1.0, (1.0 - l1) if low else l1) - _at(X, 1.0, (1.0 - l0) if low else l0)))
                size = float(np.clip(ln / max(fl, 1e-9), SIZE[0], SIZE[1])); e_h = hand * np.cross(e_to, e_out); sz = 1.0 + turn * (size - 1.0)

                def where(P, h, labs, root=root, tz=tz, nz=nz, at=at, e_to=e_to, e_out=e_out, e_h=e_h, sz=sz, moved=moved, q=int(q)):
                    rel = np.asarray(P, complex) - root; al = (rel * np.conj(tz)).real; ou = (rel * np.conj(nz)).real
                    return moved(P, h, q, at + sz * (al[..., None] * e_to + ou[..., None] * e_out + np.asarray(h, float)[..., None] * e_h))
                out.append({'q': int(q), 'where': where, 'tag': ('across', chain, jf, top, low, int(q)), 'part': None, 'size': sz, 'low': low,
                            'set': (i, root, tz, nz, at, e_to, e_out, e_h, size)})
            Ev = None if low else _even(Sc, Q, (jf, top), mesh)
            if Ev is not None:
                def lay_even(P, h, labs, key=(jf, top), moved=moved, Ev=Ev, share=1.0):
                    """the high half from even places of the upright copy's page (_even): the grid place P is taken for a
                    place of that page; the flat place whose copy stands there, as high as the solid stands over it (on
                    the side the heights h are handed for), laid as the half lays it (_laid). A place past the copy's
                    edge: the edge's, with no height. While the half is on its way: see lay. share: at that share of
                    the solid's height (a check asks for a place inside the body)."""
                    sh = np.shape(P); Pf, ins, mine, pg = Ev['flat'](np.asarray(P, complex).ravel()); hh = (-1.0 if float(np.sum(h)) < 0 else 1.0) * share * np.where(ins, _hs(Sc, a, Pf), 0.0)
                    if turn < 1.0: hh = np.where(mine, hh, hh * min(1.0, max(0.0, (turn - OPEN_FROM) / (1.0 - OPEN_FROM))))
                    q, z = moved(Pf, hh, b, _carry(Sc, chain, a, _laid(Sc, Q, key, False, Pf, hh, pg))); return np.reshape(q, sh), np.reshape(z, sh)
                out.append({'q': None, 'where': lay_even, 'tag': ('across', chain, jf, top, low, 'fin'), 'part': Ev['part'], 'size': 1.0, 'low': low, 'set': (jf, top, qi), 'on': None, 'free': True, 'flat': Ev['flat']})
                continue
            m, mbox, on = _fin_part(G, So, qi, mesh)
            if not m.any(): continue

            def lay(P, h, labs, key=(jf, top), low=low, moved=moved, m=m):
                """a place of the body with its height, as its half lays it (_laid), carried along with the chain.
                While the half is on its way, a place past its cut has no height: the cut is closed."""
                sh = np.shape(P); P = np.asarray(P, complex); h = np.array(np.broadcast_to(np.asarray(h, float), sh), float)
                if turn < 1.0:
                    iy = np.clip(np.rint((G['y0'] - P.imag) / G['step']).astype(int), 0, m.shape[0] - 1); ix = np.clip(np.rint((P.real - G['x0']) / G['step']).astype(int), 0, m.shape[1] - 1)
                    h = np.where(m[iy, ix], h, h * min(1.0, max(0.0, (turn - OPEN_FROM) / (1.0 - OPEN_FROM))))
                return moved(P, h, b, _carry(Sc, chain, a, _laid(Sc, Q, key, low, P.ravel(), h.ravel())).reshape(sh + (3,)))
            out.append({'q': None, 'where': lay, 'tag': ('across', chain, jf, top, low, 'fin'), 'part': (m, mbox), 'size': 1.0, 'low': low, 'set': (jf, top, qi), 'on': on})
    return out


BACK_REACH = 1.5                     # the test: a side bulb of the line is asked about a point no further from its root than this many of its lengths
BACK_STEPS = 8                       # ... a point of the body is taken back in at most this many steps
BACK_TABLE = (41, 41, 7)             # ... from the nearest of this many places of each half's body (out along the arm, round the half, heights),
BACK_OVER = 1.2                      # ... the heights from this many times the body's own height under its middle surface to as many over it,
BACK_ROOM = 3.0                      # ... if the point lies no further from that place than the places next to it and this many places of the grid
BACK_EPS = 1.0                       # ... a step is worked out from how the laid place moves when its plate place moves this many places of the grid
BACK_MOST = 0.08                     # ... and is no longer than this (units)


def _back_tables(Sc, b):
    """what back needs of the flat bulb b, made once: its line's side bulbs as they are set (K), what lays its body
    (_geom), and by half of each quarter the places of its body a point is taken back from (T: 'tree' the laid
    places for a search, level by level of the heights; 'P' a level's plate places, 'h' the heights; 'reach' how far
    from each a point is still asked)"""
    from scipy.spatial import cKDTree
    G = Sc.G; So = src(G, b, Sc.way); key = ('_back', int(b), Sc.way) + _hkey(Sc); kept = G.setdefault('_across', {})
    if key in kept: return kept[key]
    pcs = pieces(Sc, (int(b),), 1.0, 1.0, cells=4); lab = So['kid'][G['full']]; ins = G['inside'] & (lab >= 0); iy, ix = np.nonzero(ins)
    z = (G['x0'] + G['step'] * ix) + 1j * (G['y0'] - G['step'] * iy); li = lab[iy, ix]; rad = np.zeros(len(So['kids']['lam']) + 1)
    np.maximum.at(rad, li, np.abs(z - So['kids']['at'][li])); ks = [(Pc['set'], Pc['q']) for Pc in pcs if Pc['q'] is not None]; K = None
    if ks:
        K = {nm: np.array([e[0][i] for e in ks]) for i, nm in enumerate(('i', 'root', 'tz', 'nz', 'at', 'to', 'out', 'h', 'size'))}
        K['q'] = np.array([e[1] for e in ks], np.int64); K['rad'] = BACK_REACH * K['size'] * rad[K['i']] + 2.0 * G['step']
    Q = _geom(Sc, (int(b),), 1.0); T = {}; nr, nl, nh = BACK_TABLE; lev = np.linspace(-BACK_OVER, BACK_OVER, nh)
    rr = np.repeat(np.linspace(FIN_FROM - 0.05, 1.0, nr), nl); ll = np.tile(np.linspace(0.5, 1.0, nl), nr)
    for kq, S in Q['seam'].items():
        for low in (True, False):
            P = _place(G, So, S['ql'] if low else S['qh'], rr, ll); hs = _hs(Sc, 1.0, P) * _grown(rr)
            g = np.stack([_half(Sc, Q, kq, low, P, rr, ll, v * hs) for v in lev]).reshape(nh, nr, nl, 3); gap = np.zeros((nh, nr, nl))
            for ax in range(3):
                dd = np.linalg.norm(np.diff(g, axis=ax), axis=3); lo = [slice(None)] * 3; hi = [slice(None)] * 3; lo[ax] = slice(0, -1); hi[ax] = slice(1, None)
                gap[tuple(lo)] = np.maximum(gap[tuple(lo)], dd); gap[tuple(hi)] = np.maximum(gap[tuple(hi)], dd)
            T[(kq, low)] = {'tree': cKDTree(g.reshape(-1, 3)), 'P': P, 'h': (lev[:, None] * hs[None, :]).ravel(), 'reach': gap.ravel() + BACK_ROOM * G['step']}
    kept[key] = (K, Q, T); return kept[key]


def back(Sc, b, x):
    """THE RULE TURNED ROUND, for the test (lie.py): the points of space x (x, y, z) that the line across of the flat
    bulb b could hold, taken back the quarter about the arm (or the upright) that set them there -> (which point
    each answer is of, its plate place, its height, the side bulb the place hangs on: 0 the bulb's own body). A
    point can have more than one answer: one for every piece of the line it could be a place of. A point near a side
    bulb of the line goes back to that bulb as it hangs on the flat edge (the piece's own placing, turned round). A
    point of the body: each half of each quarter lays the bulb's own places one to one (_half), and that placing is
    turned round step by step. The first guess is the nearest of a table of the half's laid places (a point far
    from all of them is none of the body's: it lies more than its height off it); each step asks how the laid
    place moves when the plate place and the height move a little, and moves them by what takes the laid place
    onto the point (Newton's steps). The answer counts if it comes within a quarter of
    a place of the grid of the point, in the half's own wedge (lam from 1/2 to 1), from FIN_FROM out. Whether the
    point is KEPT there is the test's next question (part B's test at the place it came down over, or the quarter
    of a bulb that hangs there)."""
    from scipy.spatial import cKDTree
    G = Sc.G; b = int(b); So = src(G, b, Sc.way); x = np.asarray(x, float); n = len(x); none = (np.zeros(0, np.int64), np.zeros(0, complex), np.zeros(0), np.zeros(0, np.int64))
    if So is None or not n: return none
    K, Q, T = _back_tables(Sc, b); I, P, H, V = [], [], [], []; e = BACK_EPS * G['step']; near = 0.25 * G['step']
    if K is not None:
        got = cKDTree(x).query_ball_point(K['at'], K['rad']); cnt = np.array([len(g) for g in got])
        if cnt.sum():
            m = np.concatenate([np.asarray(g, np.int64) for g in got if len(g)]); jj = np.repeat(np.arange(len(got)), cnt)
            rel = (x[m] - K['at'][jj]) / K['size'][jj][:, None]
            q = K['root'][jj] + (rel * K['to'][jj]).sum(1) * K['tz'][jj] + (rel * K['out'][jj]).sum(1) * K['nz'][jj]; hh = (rel * K['h'][jj]).sum(1)
            ok = R.look(G, G['inside'], q, False) & (So['kid'][R.look(G, G['full'], q, 0)] == K['i'][jj])
            I.append(m[ok]); P.append(q[ok]); H.append(hh[ok]); V.append(K['q'][jj][ok])
    for (kq, low), Tb in T.items():
        S = Q['seam'][kq]; qi = S['ql'] if low else S['qh']; dist, i = Tb['tree'].query(x); c = np.nonzero(dist <= Tb['reach'][i])[0]
        if not len(c): continue

        def lay(Pp, hh):
            rho, lam = _own(G, So, qi, Pp); return _half(Sc, Q, kq, low, Pp, np.clip(rho, 0.0, 1.0), np.clip(lam, 0.5, None), hh), rho, lam
        Pc = Tb['P'][i[c] % len(Tb['P'])].copy(); hc = Tb['h'][i[c]].copy(); xc = x[c]; act = np.arange(len(c))
        Pb = Pc.copy(); hb = hc.copy(); rho = np.zeros(len(c)); lam = np.zeros(len(c)); err = np.full(len(c), np.inf)                   # the best of the steps is kept
        for it in range(BACK_STEPS + 1):
            x0, r_, l_ = lay(Pc[act], hc[act]); res = xc[act] - x0; er = np.linalg.norm(res, axis=1); won = er < err[act]; w = act[won]
            Pb[w] = Pc[w]; hb[w] = hc[w]; rho[w] = r_[won]; lam[w] = l_[won]; err[w] = er[won]; go = er > 0.02 * G['step']
            if it == BACK_STEPS or not go.any(): break
            act = act[go]; x0 = x0[go]; res = res[go]
            u = Q['M'] - Pc[act]; u = np.where(np.abs(u) > 1e-9, u / np.maximum(np.abs(u), 1e-12), 1.0)             # the plate place is moved towards the bulb's middle and across: at the edge that stays on the bulb
            J = np.stack([(lay(Pc[act] + e * u, hc[act])[0] - x0) / e, (lay(Pc[act] + 1j * e * u, hc[act])[0] - x0) / e, (lay(Pc[act], hc[act] + e)[0] - x0) / e], -1)
            fine = np.abs(np.linalg.det(J)) > 1e-3; d = np.zeros_like(res); d[:, 0] = e                              # on the very edge the body has no height and the laid place does not follow: one place of the grid inwards
            if fine.any(): d[fine] = np.linalg.solve(J[fine], res[fine][..., None])[..., 0]
            d *= np.minimum(1.0, BACK_MOST / np.maximum(np.linalg.norm(d, axis=1), 1e-12))[:, None]; Pc[act] = Pc[act] + (d[:, 0] + 1j * d[:, 1]) * u; hc[act] = hc[act] + d[:, 2]
        Pc, hc = Pb, hb
        ok = (err <= near) & (lam >= 0.5 - 1e-3) & (lam <= 1.0 + 1e-3) & (rho >= FIN_FROM - 0.01) & R.look(G, G['inside'], Pc, False) & (R.look(G, G['full'], Pc, 0) == b)
        if not ok.any(): continue
        I.append(c[ok]); P.append(Pc[ok]); H.append(hc[ok] / np.maximum(_grown(rho[ok]), 1e-3)); V.append(np.zeros(int(ok.sum()), np.int64))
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
            if fin: Sc.graft(b, None, Pc['where'], Pc['tag'], a, part=Pc['part'], phase=turn, mesh=mesh, on=Pc['on'], anywhere=bool(Pc.get('free'))); n += 1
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


def ring(Sc, chain, side, top, n=NPSI, a=1.0, rho=1.0):
    """the rim of one quarter of the line across, from the flat 90 bulb on `side` to the upright one on top (top 1)
    or underneath (-1) -> (plate places, heights), for a red line: the bulb's own edge from the 90 bulb to the 45
    bulb, twice (rho: as far out as that share of the way from the middle to the edge)"""
    X = surface(Sc, chain, a)[(int(side), int(top))]; x = _at(X, np.full(n, float(rho)), np.linspace(0.0, 1.0, n))
    return x[:, 0] + 1j * x[:, 1], x[:, 2]
