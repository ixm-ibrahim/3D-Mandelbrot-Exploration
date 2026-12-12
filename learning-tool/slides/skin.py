# -*- coding: utf-8 -*-
"""skin.py : what goes on a bulb's skin between its flat bulbs and its vertical bulbs, by the manual approach: the
wish of part D's first two slides.

THE NAMES. A bulb has three directions of its own: x along its spine, y across the spine in the flat plane, z up.
They go with the bulb: where its spine bends, they bend with it. The bulbs that hang on a bulb are named by the two
directions they lie in:

    xy bulbs   the flat bulbs: they hang on the bulb's edge, in the flat plane (parts A and B)
    xz bulbs   the vertical bulbs: the same bulbs, stood upright over the spine (part C; wish.py, approach 3)
    yz bulbs   the bulbs of slide 1's line here: round the bulb, across its spine

Cut the solid of part C across the spine, through the bulb over the middle of the spine: the cut is a square on its
corner, with an xy bulb at the left and the right corner and an xz bulb at the upper and the lower one. Its four
sides are bare and straight: the SEAM between an xy bulb and its xz bulb. The flat fractal has nothing like it: its
edge bends all the way, and bulbs hang all along it.

The wish of slide 1: THE LINE. In the flat fractal, go along the bulb's edge from the bulb over the middle of the
spine to an end of the spine. That stretch of the edge, with the bulbs that hang on it, is what goes between an xz
bulb and an xy bulb: the bulb where the stretch begins is the xz bulb, the end of the spine is the xy bulb. All four
stretches of the edge are placed at once, so that seen along the spine the cut IS the flat bulb's own shape again:

    the bulb's own rim, with the bulbs that hang on it,
      1  stood upright about the spine (as part C stands a bulb upright: what is left of the spine goes up),
      2  turned a quarter round the upright line through the bulb's middle (the spine comes to lie across the bulb:
         its far end at the xy bulb on the left, its root end at the xy bulb on the right),
      3  and fitted: the two ends of the spine on the two xy bulbs' roots, the roots of the bulbs over and under
         the middle on the two xz bulbs' roots.

Step 3 is where the copy is laid into the room it has. HOW A COPY IS LAID:

    EVENLY ROUND  The flat fractal counts the points of a bulb's edge by an angle (0 the root end of the spine, a
                  quarter the bulb over the middle, a half the far end). The rim is laid by that angle: the point
                  that lies the share lam of the way round a quarter of the edge (from an end of the spine to the
                  bulb over or under the middle) comes to lie the same share of a quarter round the middle of the
                  cut. So the bulb halfway round a quarter (the angle 1/8) stands at 45 degrees, halfway between
                  the xy bulb and the xz bulb. (Laid as the flat outline lies it would stand nearer the xz bulb:
                  the outline is longer than it is wide; and on the Twisted fractal it is an S, which would lay an
                  S of its own across the bulb, a second twist over the one that is there.)
                  How far out from the middle the rim lies at each angle is the flat rim's own measure, the mean
                  of its four quarters and of the two ways round a quarter: all four quarters of a cut are alike
                  (the RIM; profile).
    WHOLE BULBS   A bulb that hangs on the rim is not warped. It goes with its root to the root's place on the
                  laid rim, whole: rotated, and made as much larger or smaller, as the stretch of the edge about
                  its root is (STRETCH of the KNOTS' steps to either side) when that stretch is laid on the same
                  stretch of the laid rim.
    A LENS        is the copy's own body: the body's own places are laid into the laid rim by how far along the
                  spine and how far across the bulb they lie (what lies straight across the spine stays straight
                  across the cut), and the body is as thick at a place as the place lies from the laid rim (as
                  the flat body is swollen: as high as a place is far from the edge).

(Which end of the spine goes to which xy bulb is a choice: the other way round the picture is its mirror image.
The choice made here keeps the three directions in their order: spine -> across -> up -> spine.)

The wish of slide 2: THE SKIN BETWEEN. Slide 1's line leaves the skin in triangles: an eighth of it, between
E an end of the spine, T the root of the xz bulb over the middle, and S the root of the xy bulb across from the
middle. Each of its three sides is a line of bulbs:

    E - S   the flat edge: the xy bulbs hang on it
    E - T   the line over the spine: the xz bulbs stand on it
    T - S   the line of slide 1: the yz bulbs

and each of the three is set into the triangle again and again, smaller towards the corner across from it. That is
three FAMILIES of lines; every line of them is the bulb's own rim again, fitted to four roots as in slide 1:

    x  across the spine. Every xy bulb has a partner on the other side of the spine and each of the two has its
       xz bulb: the same cut can be made through every such PAIR, and the line of slide 1 is put into it.
       Smaller towards E. It joins the xy bulb at the angle t of the edge to the xz bulb at t.
    y  along the spine, upright, on either side of it. For an xy bulb at t and the one of its own side at 1/2 - t:
       the rim's two ends on their two roots, its roots over and under the middle on the line of slide 1 above and
       below (where that line carries the bulbs that hang t away from the ones over and under the middle). Smaller
       towards S. It joins the xy bulb at t to the yz bulb that is as far from T.
    z  level with the plate, above and below it. For the same two xy bulbs: the rim's two ends on the roots of
       their two xz bulbs, its two side roots on the line of slide 1 on either side, where that line carries
       those two bulbs. Smaller towards T. It joins the xz bulb at t to the same yz bulb from the other side.

So one more line of each family across a triangle joins the middles of its three sides, and cuts it into four. Every
copy, slide 1's line too, is laid by the bulb's own spine (where_own): the four roots are counted from the spine
(how far along it, how far to its left, how high), the copy is laid in those three numbers, and it is laid back
along the spine, so that where the spine bends (Twisted) the copy bends with it; the bulbs on it are carried whole.
(Where the spine is straight, Basilica and Rabbit, that is the same as laying it straight.) So a line across the
spine leaves the spine where the spine is and stands highest over it: its xz bulb stands on the spine.

FROM XY SPACE TO XZ SPACE. The xy bulbs hang where the flat fractal has them, and an xy bulb and its partner need
not hang at the same place of the spine: on the Twisted fractal the two over and under the middle hang at 0.34 and
at 0.66 of the spine's length. The xz bulbs are the same bulbs in a space of their own, a warped one: there each
stands over the spine, and the two of a pair over one place of it (those two over 0.49 and 0.51). On the Basilica
the two spaces are the same, on the Rabbit nearly. A line across the spine goes from the one space to the other
(_laid). Where it leaves an xy bulb it stands at THAT bulb's place of the spine, and climbs the bulb's side there
as the swollen flat body does, straight across the spine; where it meets the xz bulb it stands at the xz bulb's
place. Between the two, how far along the spine a point of the rim lies is mixed by the angle a round the middle of
the cut: cos(a) squared of the xy bulb's place and sin(a) squared of the xz bulb's. So the yz bulb at 45 degrees
stands halfway between the two along the spine as well, and the line leaves both bulbs square to the spine. How far
to the left and how high a point lies is as HOW A COPY IS LAID says. (Laid straight from one xy bulb to the other,
the line was a slanted wall through the bulb: where it left the xy bulbs it lay 36 degrees off the direction
across the spine on the Twisted fractal, and cut through the side of the swollen body.) The lines along the spine
and the level ones are laid as before; they hang on slide 1's line, and so go with it.

Then the skin itself is raised to the lines (LOFT). For the lines across the spine (loft): a place of the bulb lies
on one such line. Seen from above every one of them goes as slide 1's line does: it leaves the spine square to it,
over the place its xz bulbs stand at, and bends over to its partner point of the edge on that side, which lies
before or behind that place of the spine (_mix: how far it has bent over at each share of the way across; _rays:
the lines, evened out so that no two of them cross inside the bulb; _chord: the line a place lies on). Over the
place the skin stands as the rim's copy would in a line put there. How high such a line stands is known at the pairs (as high as their xz bulbs
stand); between two pairs it goes evenly, evened out: a tent over the lines of the pairs, its ridge over the spine.
The raised skin never stands lower than the swollen flat body (raise_skin). For the other two families (lofts) the copies' outlines are laid
for every point of the edge. The three skins are not one surface (they would be if the rim were an ellipse or a
diamond), so the skin of slide 2 is the highest of the three (loft3): no copy stands out of it.

    a PAIR     two side bulbs of the body (COLUMNS) that hang at partner points of its edge (wish.pairs), one on
               either side, with the xz bulbs approach 3 makes of them
    a QUARTER  of the body: (the end of the spine it reaches to, the side it lies on), SECS. A copy is laid on four
               places of space: where the two ends of the spine go (A) and where the roots of the bulbs over and
               under the middle go (V), counted from the copy's middle P0 (halfway between the two ends). The rim
               point at lam of a quarter goes to P0 + r(lam) (cos(90 lam) A + sin(90 lam) V); of a line across the
               spine, how far along the spine it lies is mixed anew (FROM XY SPACE TO XZ SPACE).

    import skin
    for pair in skin.pairs_of(G, b): skin.put(Sc, b, pair)       # the lines of body b across its spine, into the Scene Sc
    M = skin.more_lines(G, b)
    for ln in M['y'] + M['z']: skin.put_line(Sc, b, ln)          # the lines along the spine and the level ones
    skin.raise_skin(Sc, b)                                       # the skin raised to them (the lines then with thick=0:
                                                                 # the copies' own bodies would stand out of it)
"""
import os, sys, math
import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wish as W

WAY = 3                      # the approach the vertical bulbs are stood upright by (wish.WAYS)
SAME_AT = 4.0                # side bulbs that hang within this many grid steps of each other hang at one point: one column
PAIR_T = 1.0 / 100           # two columns are a pair when their angles of the edge are t and 1 - t, this near
RING = 1.0                   # the part of the body that is copied with the bulbs: its own places no further from its edge than this share of its half-width (1: all of it, so that the copy has no open cut)
LEAST = 0.004                # a pair whose vertical bulbs stand lower than this (units): no line
CHORD_PAST = 1.35            # the lines across the spine may not cross each other this far past the partner points of the edge (1: up to them)
RAY_EVEN = 2.0               # which way a line across the spine runs is evened out over this many partner points of the edge,
RAY_FINE = 16                # and known at this many places from one partner point to the next
SPINE_EVEN = 6.0             # how far along the spine a place lies is evened out over this many grid steps, for the raised skin
BINS = 360                   # the rim's shape in a quarter is kept at this many places
LOFT_EVEN = 2.0              # the raised skin is evened out over this many grid steps
LOFT_FINE = 1.6              # the outlines of the copies along the spine and level with the plate are laid into the grid at this many places to a grid step
LOFT_GAP = 3.0               # a place that no such outline came over, and none within this many grid steps: the skin of the lines across the spine stands there
RED = (198, 40, 40)          # the colour of the lines drawn on the solids (the seam, the stretch of the edge, the line)
SECS = [(1, 1), (0, 1), (0, -1), (1, -1)]      # the four quarters of a body, in their order round its middle from the far end: (the end of the spine, the side)
KNOTS = 16                   # a quarter of the edge is known at this many steps of the angle, evenly (the partner points of wish.pairs)
RIM_N = 257                  # how far out the laid rim lies is kept at this many angles of a quarter,
RIM_EVEN = 1.0               # evened out over this many of the KNOTS' steps
STRETCH = 2.0                # a side bulb goes with the stretch of the edge this many of the KNOTS' steps to either side of its root (WHOLE BULBS)
REACH_EVEN = 1.0             # how far the body reaches along the lines across its spine is evened out over this many 32nds of the spine's length
CREST_EVEN = 0.35            # how high the lines across the spine stand between two pairs is evened out over this share of the way from pair to pair
SLOPE = 3.0                  # over the body's own edge the raised skin stands no steeper than this,
FOOT_EVEN = 4.0              # the distance from the edge evened out over this many grid steps (a ragged edge would fold the skin's foot)


def layout(G, b, way=WAY):
    """the side bulbs of body b that have a spine of their own, as approach `way` measures them -> None (the body has
    no partner points), or {'kids': [{'q', 't', 'side' (1 left of b's spine, -1 right), 'size', 'at', 'C', 'DL', 'F',
    'AD', 'HANG'}], 'cols': the kids that are columns, 'top': {1: the size of the bulb over the middle, -1: under it}}"""
    Bd = G['bodies'][b]; key = '_skin%d' % way
    if key in Bd: return Bd[key]
    Bd[key] = None; K = W.pairs(G, b); Pl = W.plan(G, b, way)
    if K is None or Pl is None: return None
    n = float(len(K['x']) - 1); kids = []
    for q, at, kind in Bd['kids']:
        if kind != 'side' or q not in G['bodies']: continue
        s_, o_, _ok = W.chart(Bd, np.array([at])); s_ = float(np.clip(s_[0], 0.0, Bd['long'])); left = o_[0] >= 0
        x = float(np.interp(s_, K['sl'] if left else K['sr'], K['x'])); t = 0.5 * x / n if left else 1.0 - 0.5 * x / n
        kids.append({'q': int(q), 't': t, 'side': 1.0 if left else -1.0, 'size': float(G['bodies'][q]['long']), 'at': complex(at),
                     'C': complex(Pl['C'][q]), 'DL': complex(Pl['DL'][q]), 'F': complex(Pl['F'][q]), 'AD': complex(Pl['AD'][q]), 'HANG': float(Pl['HANG'][q])})
    if not kids: return None
    top = {}
    for side, t0 in ((1.0, 0.25), (-1.0, 0.75)):
        near = [e for e in kids if e['side'] == side and abs(e['t'] - t0) <= 0.06]
        if near: top[side] = max(e['size'] for e in near)
    if len(top) < 2: return None
    cols = []
    for e in sorted(kids, key=lambda e: -e['size']):                       # of the bulbs that hang at one point the biggest is the column
        if all(abs(e['at'] - c['at']) > SAME_AT * G['step'] for c in cols): cols.append(e)
    Bd[key] = {'kids': kids, 'cols': cols, 'top': top}; return Bd[key]


def pairs_of(G, b, way=WAY, least=LEAST):
    """the pairs of body b: [(the column on the left, its partner on the right)], the pair over and under the middle
    of the spine first, then by how far from it"""
    Lo = layout(G, b, way)
    if Lo is None or source(G, b, way) is None: return []
    right = [c for c in Lo['cols'] if c['side'] < 0]; out = []
    for cl in Lo['cols']:
        if cl['side'] < 0 or not right: continue
        cr = min(right, key=lambda c: abs(c['t'] - (1.0 - cl['t'])))
        if abs(cr['t'] - (1.0 - cl['t'])) <= PAIR_T and min(abs(cl['HANG']), abs(cr['HANG'])) >= least: out.append((cl, cr))
    return sorted(out, key=lambda p: abs(p[0]['t'] - 0.25))


def top_pair(G, b, way=WAY):
    """the pair over and under the middle of body b's spine, or None"""
    P = pairs_of(G, b, way)
    return P[0] if P and abs(P[0][0]['t'] - 0.25) <= 0.06 else None


def _box(m):
    rows = np.nonzero(m.any(axis=1))[0]; cols = np.nonzero(m.any(axis=0))[0]
    return (max(rows[0] - 3, 0), min(rows[-1] + 4, m.shape[0]), max(cols[0] - 3, 0), min(cols[-1] + 4, m.shape[1])) if len(rows) else (0, 0, 0, 0)


def _snap(t):
    """the edge angle t, or the angle of the KNOTS it lies within PAIR_T of (a column hangs at such a point)"""
    n = 4.0 * KNOTS; r = round(float(t) * n) / n; return r if abs(r - float(t)) <= PAIR_T else float(t)


def _quarter(t):
    """the quarter (its number in SECS) the edge angles t lie in, and how far round it they lie (lam: 0 at the
    quarter's end of the spine, 1 at the root of the bulb over or under the middle)"""
    t = np.asarray(t, float) % 1.0
    qi = np.where(t <= 0.25, 1, np.where(t <= 0.5, 0, np.where(t <= 0.75, 3, 2)))
    return qi, np.where(t <= 0.25, t, np.where(t <= 0.5, 0.5 - t, np.where(t <= 0.75, t - 0.5, 1.0 - t))) / 0.25


def source(G, b, way=WAY):
    """body b as its lines copy it -> None (no pair over the middle), or
        'M'            the middle: halfway between the roots of the bulbs over and under the middle of the spine
        'E', 'R'       {1: the far end of the spine, 0: its root end}, {1: the root of the bulb on the left, -1: on the right}
        'secs'         the four quarters, in their order round M from the far end: [(end, side)]
        'poly'         for each quarter the edge's points at lam = 0, 1 / KNOTS, ..., 1 (plate places; _poly)
        'rim'          (lam, how far out the laid rim lies there: _rim)
        'kid'          by body number: the number of the side bulb it belongs to (-1: none; the body's own places)
        'kids'         by side bulb: 'quarter', 'lam' (where its root hangs), 'at' (the root), 'ts', 'ns' (the
                       directions along the edge there, as lam grows, and out of the body: complex, length 1),
                       'long' (how long the stretch of the edge about the root is, straight from its one end 'l0'
                       to its other 'l1'): see WHOLE BULBS
        'sM'           how far along the spine the middle lies
        'part'         (the places that are copied: the body and every side bulb but those over and under the middle; their part of the grid)
        'own'          the body's own places (bool grid)"""
    Bd = G['bodies'][b]; key = '_skinsrc%d' % way
    if key in Bd: return Bd[key]
    Bd[key] = None; Lo = layout(G, b, way)
    if Lo is None: return None
    tl = [c for c in Lo['cols'] if c['side'] > 0 and abs(c['t'] - 0.25) <= 0.06]; tr = [c for c in Lo['cols'] if c['side'] < 0 and abs(c['t'] - 0.75) <= 0.06]
    if not tl or not tr: return None
    RL = min(tl, key=lambda c: abs(c['t'] - 0.25))['at']; RR = min(tr, key=lambda c: abs(c['t'] - 0.75))['at']
    z = Bd['line']; E = {0: complex(z[0]), 1: complex(z[-1])}; R = {1: complex(RL), -1: complex(RR)}; M = 0.5 * (RL + RR)
    e1 = E[1] - M

    def ang(p): return float(np.angle((p - M) / e1) % (2 * math.pi))
    cuts = [ang(R[1]), ang(E[0]), ang(R[-1])]
    if not (0.0 < cuts[0] < cuts[1] < cuts[2] < 2 * math.pi): return None
    poly = _poly(G, b, E, R, way); lk = np.arange(KNOTS + 1) / float(KNOTS)
    segA = np.concatenate([p[:-1] for p in poly]); segD = np.concatenate([p[1:] - p[:-1] for p in poly]); segQ = np.repeat(np.arange(4), KNOTS); segL = np.tile(lk[:-1], 4)

    def hangs(at):                                                          # the quarter and lam of the edge's point nearest a root
        u = np.clip(((at - segA) * np.conj(segD)).real / np.maximum(np.abs(segD) ** 2, 1e-18), 0.0, 1.0); i = int(np.argmin(np.abs(at - segA - u * segD)))
        return int(segQ[i]), float(segL[i] + u[i] / KNOTS)
    cols = {int(c['q']): c for c in Lo['cols']}; n = G['n']; kid = np.full(n + 1, -1, np.int64); rows = []; near = SAME_AT * G['step']; d = STRETCH / float(KNOTS)
    for q, at, kind in Bd['kids']:
        if kind != 'side' or min(abs(at - R[1]), abs(at - R[-1])) <= near: continue
        if int(q) in cols: qi, lam = _quarter(_snap(cols[int(q)]['t'])); qi = int(qi); lam = float(lam)
        else: qi, lam = hangs(complex(at))
        l0 = max(0.0, lam - d); l1 = min(1.0, lam + d); p = poly[qi]
        ch = complex(np.interp(l1, lk, p.real) - np.interp(l0, lk, p.real), np.interp(l1, lk, p.imag) - np.interp(l0, lk, p.imag)); ts = ch / max(abs(ch), 1e-12)
        stack = [int(q)]
        while stack: a = stack.pop(); kid[a] = len(rows); stack.extend(G['kids'].get(a, ()))
        rows.append((qi, lam, complex(at), ts, (-1j if qi in (0, 2) else 1j) * ts, max(abs(ch), 1e-12), l0, l1))
    kids = {nm: np.array([r[i] for r in rows], tp) for i, (nm, tp) in enumerate((('quarter', np.int64), ('lam', float), ('at', complex), ('ts', complex), ('ns', complex), ('long', float), ('l0', float), ('l1', float)))}
    own = (G['full'] == b) & G['inside']; half = 0.5 * abs(RL - RR)
    m = ((kid[G['full']] >= 0) & G['inside']) | (own & (G['far'] <= RING * half))
    sM = float(np.clip(W.chart(Bd, np.array([M]))[0][0], 0.0, Bd['long']))
    Bd[key] = {'M': M, 'E': E, 'R': R, 'secs': SECS, 'poly': poly, 'rim': _rim(poly, M, E, R), 'kid': kid, 'kids': kids, 'sM': sM, 'part': (m, _box(m)), 'own': own, 'half': half}
    return Bd[key]


def _poly(G, b, E, R, way=WAY):
    """the edge of body b in its four quarters: for each (SECS) the plate places of its points at lam = 0,
    1 / KNOTS, ..., 1, by the angle the flat fractal counts its bulbs by: the roots of the columns that hang there,
    the edge's own points elsewhere (_edge); the first is the quarter's end of the spine, the last the root of the
    bulb over (under) the middle"""
    out = []
    for end, side in SECS:
        pts = [E[end]]
        for j in range(1, KNOTS):
            l = j / float(KNOTS); pts.append(_edge(G, b, (((0.5 - 0.25 * l) if end else 0.25 * l) if side > 0 else ((0.5 + 0.25 * l) if end else 1.0 - 0.25 * l)), way))
        pts.append(R[side]); out.append(np.array(pts, complex))
    return out


def _rim(poly, M, E, R):
    """how far from the middle the rim lies as it is laid (EVENLY ROUND in the head) -> (lam at RIM_N places, how
    far out there: 1 at a quarter's two ends). A point of the edge is M + al (E - M) + be (R - M) in its quarter;
    how far out it lies: the length of (al, be). The mean of the four quarters and of lam and 1 - lam, evened out."""
    lg = np.linspace(0.0, 1.0, RIM_N); lk = np.arange(KNOTS + 1) / float(KNOTS); got = []
    for (end, side), p in zip(SECS, poly):
        eE = E[end] - M; eR = R[side] - M; det = (np.conj(eE) * eR).imag; v = p - M
        rho = np.hypot((np.conj(v) * eR).imag / det, (np.conj(eE) * v).imag / det); rho[0] = rho[-1] = 1.0
        got.append(0.5 * (np.interp(lg, lk, rho) + np.interp(1.0 - lg, lk, rho)))
    rg = np.mean(got, axis=0); rg = 1.0 + ndi.gaussian_filter1d(rg - 1.0, RIM_EVEN * (RIM_N - 1) / float(KNOTS), mode='constant'); rg[0] = rg[-1] = 1.0
    return lg, rg


def _copy(So, A, V, across=False):
    """a copy of the body laid on four places of space (HOW A COPY IS LAID in the head). A: {end: where that end of
    the spine goes}, V: {side: where the root of the bulb over (under) the middle goes}, three numbers each, counted
    from the copy's middle. across: the copy is a line across the spine and its places are counted from the spine
    (the first of the three numbers: how far along it): its points go from xy space to xz space (_laid) -> 'A', 'V',
    'N' (by quarter: A, V and the direction the copy is thick in, length 1), 'across', 'tree' (the laid rim's
    points, to ask how far a place lies from it), 'root', 'tab' (by side bulb: where its root goes, and the 3 x 3
    table that takes a place of it, counted from the root: along the edge, out of the body, up, to the same of its
    copy)"""
    lg, rg = So['rim']
    Aq = np.array([A[e] for e, d in SECS], float); Vq = np.array([V[d] for e, d in SECS], float); Nq = np.cross(Aq, Vq)
    Nq = Nq / np.maximum(np.linalg.norm(Nq, axis=1), 1e-12)[:, None] * np.array([1.0, -1.0, 1.0, -1.0])[:, None]
    Cp = {'A': Aq, 'V': Vq, 'N': Nq, 'across': bool(across)}
    Cp['tree'] = cKDTree(np.concatenate([_rim3(So, Cp, np.full(len(lg), i), lg) for i in range(4)]))
    Kd = So['kids']; q = Kd['quarter']
    if len(q):
        root = _rim3(So, Cp, q, Kd['lam']); ch = _rim3(So, Cp, q, Kd['l1']) - _rim3(So, Cp, q, Kd['l0']); ln = np.maximum(np.linalg.norm(ch, axis=1), 1e-12); T = ch / ln[:, None]
        Nk = Nq[q] - np.sum(Nq[q] * T, axis=1)[:, None] * T; Nk = Nk / np.maximum(np.linalg.norm(Nk, axis=1), 1e-12)[:, None]      # (the laid rim of a line across the spine does not lie in one plane: the bulb's three directions stay square to each other)
        Wd = np.cross(T, Nk); Wd = Wd / np.maximum(np.linalg.norm(Wd, axis=1), 1e-12)[:, None]; Wd = Wd * np.where(np.sum(Wd * root, axis=1) < 0, -1.0, 1.0)[:, None]
        Cp['root'] = root; Cp['tab'] = (ln / Kd['long'])[:, None, None] * np.stack([T, Wd, Nk], axis=2)
    else: Cp['root'] = np.zeros((0, 3)); Cp['tab'] = np.zeros((0, 3, 3))
    return Cp


def _laid(So, Cp, qi, al, be):
    """where the point with the two numbers al, be (see QUARTER) of the quarters qi lies in the copy Cp: three
    numbers each, counted from the copy's middle: al A + be V. Of a line across the spine (FROM XY SPACE TO XZ
    SPACE in the head) the first of the three, how far along the spine, is mixed anew for a point of the rim: by the
    angle a round the middle of the cut, cos(a) squared of A's and sin(a) squared of V's. Inside the rim: as much
    of that as the point lies out towards the rim, squared (the copy's own body stays whole across its middle)."""
    al = np.abs(np.asarray(al, float)); be = np.abs(np.asarray(be, float)); A = Cp['A'][qi]; V = Cp['V'][qi]; X = al[:, None] * A + be[:, None] * V
    if Cp.get('across'):
        lg, rg = So['rim']; r2 = al * al + be * be; c2 = al * al / np.maximum(r2, 1e-18)
        m = np.clip(r2 / np.maximum(np.interp(np.arctan2(be, al) / (0.5 * math.pi), lg, rg), 1e-9) ** 2, 0.0, 1.0)
        X[:, 0] += m * ((c2 - al) * A[:, 0] + (1.0 - c2 - be) * V[:, 0])
    return X


def _rim3(So, Cp, qi, lam):
    """the points of a copy's rim at lam of the quarters qi: three numbers each, counted from the copy's middle"""
    lg, rg = So['rim']; lam = np.asarray(lam, float); r = np.interp(lam, lg, rg); ph = 0.5 * math.pi * lam
    return _laid(So, Cp, qi, r * np.cos(ph), r * np.sin(ph))


def _lens(G, b, So, P, way=WAY):
    """where the body's own places P lie in a copy (A LENS in the head): two numbers each. al: how far along the
    spine, -1 the root end, 0 the middle, 1 the far end; be: how far across, as a share of how far the laid rim
    reaches there (profile), left of the spine +. How far across: how far the place lies from the spine, against
    that and how far it lies from the body's edge together (0 on the spine, 1 on the edge, however ragged the edge)"""
    Bd = G['bodies'][b]; kept = Bd.setdefault('_skinlens%d' % way, {}); key = (P.size, complex(P[0]), complex(P[-1]), complex(P[P.size // 2])) if P.size else None
    if key in kept: return kept[key]
    s, o, _ok = W.chart(Bd, P); s = np.clip(s, 0.0, Bd['long']); sM = So['sM']
    al = np.where(s >= sM, (s - sM) / max(Bd['long'] - sM, 1e-9), (s - sM) / max(sM, 1e-9))
    far = np.maximum(W.Level(G).at(G['far'], P.real, P.imag), 0.0); ab, prof = profile(G, b, way)
    out = (al, o / np.maximum(np.abs(o) + far, 1e-9) * np.interp(al, ab, prof[1]))
    if len(kept) > 256: kept.clear()
    if key is not None: kept[key] = out
    return out


def _target(G, b, So, Cp, P, h, labs, thick=1.0, way=WAY):
    """where the places P (heights h, body numbers labs; all in one row) of body b's family go in the copy Cp ->
    (base, more), three numbers each, counted from the copy's middle; a place goes to base + more. Of a side bulb's
    place base is where the bulb's root goes and more the place counted from the root; of the body's own places
    base is all (their thickness: `thick` of it)"""
    n = len(P); kid = So['kid'][labs] if labs is not None else np.full(n, -1, np.int64); rg = kid >= 0; own = ~rg
    base = np.zeros((n, 3)); more = np.zeros((n, 3))
    if own.any():
        al, be = _lens(G, b, So, P[own], way); qi = np.where(al >= 0, np.where(be >= 0, 0, 3), np.where(be >= 0, 1, 2))
        X = _laid(So, Cp, qi, al, be)
        base[own] = X + (thick * np.sign(h[own]) * Cp['tree'].query(X)[0])[:, None] * Cp['N'][qi]
    if rg.any():
        k = kid[rg]; Kd = So['kids']; rel = P[rg] - Kd['at'][k]
        base[rg] = Cp['root'][k]; more[rg] = np.einsum('nij,nj->ni', Cp['tab'][k], np.stack([(rel * np.conj(Kd['ts'][k])).real, (rel * np.conj(Kd['ns'][k])).real, h[rg]], axis=-1))
    return base, more


def _row(P, h, labs):
    """a call of wish.Scene.graft's function as rows: (places, heights, body numbers or None, the shape to give back)"""
    P = np.asarray(P, complex); shape = P.shape
    return P.ravel(), np.array(np.broadcast_to(np.asarray(h, float), shape)).ravel(), (None if labs is None else np.array(np.broadcast_to(np.asarray(labs), shape)).ravel()), shape


def _about(axis, th):
    """the turn by th about the direction `axis` (three numbers, length 1): a 3 x 3 table"""
    x, y, z = axis; c, s = math.cos(th), math.sin(th); C = 1.0 - c
    return np.array([[c + x * x * C, x * y * C - z * s, x * z * C + y * s], [y * x * C + z * s, c + y * y * C, y * z * C - x * s], [z * x * C - y * s, z * y * C + x * s, c + z * z * C]])


def _pair_ln(G, b, pair):
    """the copy of body b for the pair (a copy: see firsts): the far end of the spine goes to the xy bulb on the left"""
    cl, cr = pair; up = float(G['bodies'][b]['up'])
    return {'tag': ('pair', int(cl['q']), int(cr['q'])), 'ends': {1: (complex(cl['at']), 0.0), 0: (complex(cr['at']), 0.0)},
            'sides': {1: (complex(cl['F']), cl['HANG'] * up), -1: (complex(cr['F']), cr['HANG'] * up)}, 'across': True}


def fit(G, b, pair, way=WAY):
    """the head's steps 1 and 2 for the pair -> {'P0' (the middle of the cut: halfway between the two xy bulbs'
    roots, a plate place), 'stand', 'turn' (the two turns: about which direction and how far)}"""
    So = source(G, b, way); cl, cr = pair; up = float(G['bodies'][b]['up'])
    T = (So['E'][1] - So['E'][0]); T = T / abs(T); a1 = complex(cl['at']) - complex(cr['at']); a1 = a1 / abs(a1)
    return {'P0': 0.5 * (complex(cl['at']) + complex(cr['at'])), 'stand': ((T.real, T.imag, 0.0), up * math.pi / 2.0), 'turn': ((0.0, 0.0, 1.0), float(np.angle(a1 / T)))}


def where(G, b, pair, way=WAY, turn=2.0, thick=1.0):
    """for the copy of body b's rim for the pair: the function wish.Scene.graft asks where the source's places go.
    turn: how far the copy has come: 0 it lies where it is copied from, 1 it stands upright about the spine, 2 it is
    turned round and fitted (the head's steps 1, then 2 and 3 together; fitted: laid by the body's own spine,
    where_own). thick: what is left of the thickness of the body's own places (1 all; 0 the body is a sheet with its
    bulbs on its edge: for when the skin is raised to it)"""
    So = source(G, b, way); lay = where_own(G, b, _pair_ln(G, b, pair), way, thick)
    if float(turn) >= 2.0: return lay
    Ft = fit(G, b, pair, way); M = So['M']; u = min(1.0, max(0.0, float(turn))); w = min(1.0, max(0.0, float(turn) - 1.0))
    whole = _about(*Ft['turn']) @ _about(*Ft['stand']); now = _about(Ft['turn'][0], w * Ft['turn'][1]) @ _about(Ft['stand'][0], u * Ft['stand'][1]); P1 = M + w * (Ft['P0'] - M)

    def fn(P, h, labs):
        # on its way: evenly from where it lies, stood up, to where it is laid
        P, h, labs, shape = _row(P, h, labs); q, z = lay(P, h, labs); rel = P - M; own = np.ones(len(P), bool) if labs is None else So['kid'][labs] < 0
        Y = np.stack([q.real - Ft['P0'].real, q.imag - Ft['P0'].imag, z], axis=-1)
        Y = ((1.0 - w) * np.stack([rel.real, rel.imag, np.where(own, thick * h, h)], axis=-1) + w * (Y @ whole)) @ now.T
        return (P1 + Y[:, 0] + 1j * Y[:, 1]).reshape(shape), Y[:, 2].reshape(shape)
    return fn


def small(G, b, ln, way=WAY):
    """how large the copy `ln` of body b's rim is laid against the rim it is copied from (1: as large): the larger
    of how long and how wide. A copy laid small is drawn in the 3D view from fewer places of the grid
    (wish.Scene.graft, size)"""
    So = source(G, b, way); P0, Cp = fit4(G, b, ln, way, own=bool(own_frame(G, b, way))); A, V = Cp['A'], Cp['V']
    return float(max(np.linalg.norm(A[0] - A[1]) / max(abs(So['E'][1] - So['E'][0]), 1e-12), np.linalg.norm(V[0] - V[2]) / max(2.0 * So['half'], 1e-12)))


def put(Sc, b, pair, a=1.0, turn=2.0, way=WAY, thick=1.0, moves=False):
    """draws body b's rim, with the bulbs on it, as the line of the pair into the Scene Sc (turn, thick: see where).
    moves: the slide also draws this copy on its way (turn < 2), where it is as large as the rim: every picture of
    it is then made from as many places of the grid as the rim itself (see small)"""
    So = source(Sc.G, b, way)
    if So is None: return
    thick = min(1.0, max(0.0, float(thick))); size = 1.0 if moves else small(Sc.G, b, _pair_ln(Sc.G, b, pair), way)
    Sc.graft(b, None, where(Sc.G, b, pair, way, turn, thick), ('line', int(b), pair[0]['q'], pair[1]['q'], way), a, part=So['part'], phase=turn + 8.0 * (1.0 - thick), size=size)


# ------------------------------------------------------------------------------------------------ the other two families of lines
def _edge(G, b, t, way=WAY):
    """the point of body b's edge at the angle t (0 and 1: the root end of the spine, 0.25: over the middle, 0.5: the
    far end, 0.75: under the middle): the root of the column that hangs there, or the edge's own point where none does"""
    Lo = layout(G, b, way); t = t % 1.0; near = [c for c in Lo['cols'] if abs(c['t'] - t) <= PAIR_T]
    if near: return complex(min(near, key=lambda c: abs(c['t'] - t))['at'])
    K = W.pairs(G, b); n = float(len(K['x']) - 1)
    return complex(W._cinterp(2.0 * t * n, K['x'], K['zl']) if t <= 0.5 else W._cinterp(2.0 * (1.0 - t) * n, K['x'], K['zr']))


def first_at(G, b, t, way=WAY):
    """where the line of slide 1 (the copy for the pair over the middle) carries the points of body b's edge at
    the angles t -> (plate places, heights)"""
    So = source(G, b, way); t = np.asarray(t, float); qi, lam = _quarter(np.ravel(t)); bent = own_frame(G, b, way)
    P0, Cp = fit4(G, b, _pair_ln(G, b, top_pair(G, b, way)), way, own=bent); Y = P0 + _rim3(So, Cp, qi, lam)
    if bent: z, nl = W.on_line(G['bodies'][b], Y[:, 0]); q = z + Y[:, 1] * nl
    else: q = Y[:, 0] + 1j * Y[:, 1]
    return q.reshape(t.shape), Y[:, 2].reshape(t.shape)


def firsts(G, b, way=WAY):
    """the three lines that bound the bare skin after slide 1, each as a copy of body b's rim: {'x': the line of
    slide 1 (across the spine, through the pair over the middle), 'y': the line the vertical bulbs stand on (the rim
    upright over the spine), 'z': the edge the flat bulbs hang on (the rim as it lies)}; a copy: {'tag', 'ends': {1:
    where the far end of the spine goes, 0: the root end}, 'sides': {1: where the root of the bulb over the middle
    goes, -1: of the one under it}}, each a (plate place, height)"""
    So = source(G, b, way); cl, cr = top_pair(G, b, way); up = float(G['bodies'][b]['up'])
    E = {e: (complex(So['E'][e]), 0.0) for e in (1, 0)}; V = {1: (complex(cl['F']), cl['HANG'] * up), -1: (complex(cr['F']), cr['HANG'] * up)}
    return {'x': {'tag': ('x', 0), 'ends': {1: (complex(cl['at']), 0.0), 0: (complex(cr['at']), 0.0)}, 'sides': V, 'across': True},
            'y': {'tag': ('y', 0), 'ends': E, 'sides': V},
            'z': {'tag': ('z', 0), 'ends': E, 'sides': {1: (complex(cl['at']), 0.0), -1: (complex(cr['at']), 0.0)}}}


def more_lines(G, b, way=WAY, least=LEAST):
    """the lines of body b that do not run across its spine -> {'y': [copies], 'z': [copies]} (a copy: see firsts;
    and 'half': 1 on the left of the spine or above the plate, -1 on the right or below; 't': the angle of the edge
    its column hangs at, counted from the root end on either side).

    Two columns of one side that hang as far from the two ends of the spine (at the angles t and 0.5 - t on the
    left) are joined twice:
      'y'  ALONG the spine. The rim stands upright as the vertical bulbs do, moved to that side: its two ends on the
           roots of the two flat bulbs, its top and its bottom on the line of slide 1, as far down that line from
           the vertical bulb as the two columns hang from the ends of the spine (the angle 0.25 + t of the rim that
           slide 1 laid there).
      'z'  LEVEL with the plate. The rim lies as the flat fractal does, lifted: its two ends on the roots of the two
           columns' vertical bulbs, its two sides on the line of slide 1, where slide 1 laid the two columns' roots.
    With the lines across the spine (pairs_of) these are three families. Each is one of the three lines that bound
    an eighth of the bulb's skin (firsts), again and again, smaller towards the corner that lies across from it."""
    Bd = G['bodies'][b]; key = '_skinmore%d' % way
    if key in Bd: return Bd[key]
    out = {'y': [], 'z': []}; Bd[key] = out; Lo = layout(G, b, way)
    if Lo is None or source(G, b, way) is None or top_pair(G, b, way) is None: return out
    up = float(Bd['up'])

    def col(t, side):
        c = [c for c in Lo['cols'] if c['side'] == side and abs(c['t'] - t) <= PAIR_T]; return min(c, key=lambda c: abs(c['t'] - t)) if c else None

    def flat(c): return (complex(c['at']), 0.0)

    def vert(c): return (complex(c['F']), c['HANG'] * up)

    def first(t): q, h = first_at(G, b, np.array([_snap(t)]), way); return (complex(q[0]), float(h[0]))
    for c0 in sorted(Lo['cols'], key=lambda c: (-c['side'], c['t'])):
        s = c0['side']; t = c0['t'] if s > 0 else 1.0 - c0['t']
        if not (PAIR_T < t < 0.25) or abs(t - 0.25) <= 0.06: continue          # the columns between the root end and the middle
        c1 = col(0.5 - t if s > 0 else 0.5 + t, s)                            # ... and the one as far from the far end
        if c1 is None: continue
        y = {'tag': ('y', c0['q'], c1['q']), 'half': s, 't': t, 'ends': {1: flat(c1), 0: flat(c0)},
             'sides': {1: first(0.25 + s * t), -1: first(0.75 - s * t)}}
        z = {'tag': ('z', c0['q'], c1['q']), 'half': s, 't': t, 'ends': {1: vert(c1), 0: vert(c0)}, 'sides': {1: first(c1['t']), -1: first(c0['t'])}}
        if min(abs(y['sides'][1][1]), abs(y['sides'][-1][1])) >= least: out['y'].append(y)
        if min(abs(z['ends'][1][1]), abs(z['ends'][0][1])) >= least: out['z'].append(z)
    return out


def fit4(G, b, ln, way=WAY, own=False):
    """where the copy `ln` of body b goes (see firsts) -> (P0: the middle between the copy's two ends, three
    numbers; the copy: _copy). own: every place counted from body b's spine (how far along it, how far to its
    left, how high): P0 and the copy say where it goes in those three numbers (where_own)"""
    Bd = G['bodies'][b]; kept = Bd.setdefault('_skinfit%d' % way, {}); key = (tuple(ln['tag']), bool(own))
    if key not in kept:
        def p3(e): v = to_own(G, b, e[0])[0] if own else complex(e[0]); return np.array([v.real, v.imag, float(e[1])])
        E3 = {e: p3(ln['ends'][e]) for e in (1, 0)}; S3 = {d: p3(ln['sides'][d]) for d in (1, -1)}; P0 = 0.5 * (E3[1] + E3[0])
        kept[key] = (P0, _copy(source(G, b, way), {e: E3[e] - P0 for e in (1, 0)}, {d: S3[d] - P0 for d in (1, -1)}, across=bool(own and ln.get('across'))))
    return kept[key]


def where4(G, b, ln, way=WAY, thick=1.0):
    """for the copy `ln` of body b's rim: the function wish.Scene.graft asks (thick: see where)"""
    So = source(G, b, way); P0, Cp = fit4(G, b, ln, way)

    def fn(P, h, labs):
        P, h, labs, shape = _row(P, h, labs); base, more = _target(G, b, So, Cp, P, h, labs, thick, way); Y = P0 + base + more
        return (Y[:, 0] + 1j * Y[:, 1]).reshape(shape), Y[:, 2].reshape(shape)
    return fn


def own_frame(G, b, way=WAY):
    """whether body b's copies along its spine are laid by the spine (where_own): not if, seen from its spine, the
    body's four quarters do not lie round its middle in their order (such a body is copied straight)"""
    Bd = G['bodies'][b]; key = '_skinown%d' % way
    if key not in Bd:
        So = source(G, b, way); Bd[key] = False
        if So is not None:
            M = to_own(G, b, So['M'])[0]; a = [np.angle(to_own(G, b, p)[0] - M) for p in (So['E'][1], So['R'][1], So['E'][0], So['R'][-1])]
            cuts = [float((x - a[0]) % (2 * math.pi)) for x in a[1:]]; Bd[key] = bool(0.0 < cuts[0] < cuts[1] < cuts[2] < 2 * math.pi)
    return Bd[key]


def to_own(G, b, p):
    """plate places p seen from body b's spine: how far along it + i how far to its left (wish.chart)"""
    p = np.atleast_1d(np.asarray(p, complex)); s_, o_, _ok = W.chart(G['bodies'][b], p); return s_ + 1j * o_


def from_own(G, b, u):
    """the other way round: the plate places that lie u.real along body b's spine and u.imag to its left"""
    u = np.asarray(u, complex); z, nl = W.on_line(G['bodies'][b], np.ravel(u.real)); return z.reshape(u.shape) + u.imag * nl.reshape(u.shape)


def where_own(G, b, ln, way=WAY, thick=1.0):
    """for the copy `ln` of body b's rim, laid by the body's own spine: the function wish.Scene.graft asks.

    where4 lays the rim straight. A copy that runs along a bent spine (Twisted) would leave the bulb, and one that
    runs across it would not stand highest over the spine. So here the copy's four places are counted from the
    spine: how far along it, how far to its left, how high. The copy is laid in those three numbers (fit4, own) and
    laid back along the spine, so it bends as the spine does where it comes to lie. A side bulb of the rim is not
    bent: it goes with its root, whole. Where the spine is straight (Basilica, Rabbit) this is where4. Every line
    is laid this way: those across the spine (slide 1's line, the pairs: where, first_at), those along it and the
    level ones (put_line)."""
    if not own_frame(G, b, way): return where4(G, b, ln, way, thick)
    So = source(G, b, way); P0, Cp = fit4(G, b, ln, way, own=True); Bd = G['bodies'][b]

    def fn(P, h, labs):
        P, h, labs, shape = _row(P, h, labs); base, more = _target(G, b, So, Cp, P, h, labs, thick, way); Y = P0 + base
        z, nl = W.on_line(Bd, Y[:, 0])
        return (z + (Y[:, 1] + more[:, 1]) * nl + more[:, 0] * (-1j * nl)).reshape(shape), (Y[:, 2] + more[:, 2]).reshape(shape)
    return fn


def lay_of(G, b, ln, way=WAY, thick=1.0):
    """the function that lays the copy `ln`: by the body's own spine (where_own)"""
    return where_own(G, b, ln, way, thick)


def put_line(Sc, b, ln, a=1.0, way=WAY, thick=1.0):
    """draws body b's rim, with the bulbs on it, as the copy `ln` into the Scene Sc (see more_lines)"""
    So = source(Sc.G, b, way)
    if So is None: return
    thick = min(1.0, max(0.0, float(thick)))
    Sc.graft(b, None, lay_of(Sc.G, b, ln, way, thick), ('line', int(b)) + tuple(ln['tag']) + (way,), a, part=So['part'], phase=2.0 + 8.0 * (1.0 - thick), size=small(Sc.G, b, ln, way))


def line4(G, b, ln, end=1, side=1, way=WAY):
    """the stretch rim(end, side) as it lies in the copy `ln` -> (plate places, heights)"""
    p = rim(G, b, end, side, way=way); return lay_of(G, b, ln, way)(p, np.zeros(len(p)), np.full(len(p), int(b)))


# ------------------------------------------------------------------------------------------------ lines to draw on the solids
def rim(G, b, end=1, side=1, n=120, way=WAY):
    """the edge of body b from the root of the bulb over (side 1) or under (-1) the middle of its spine to the end
    `end` of the spine (1 far, 0 root): plate places, in that order. (The edge as wish.half_wide has it: without the
    small dents at each pinch point.)"""
    So = source(G, b, way); Bd = G['bodies'][b]; W.half_wide(Bd, G, b)
    s0 = float(np.clip(W.chart(Bd, np.array([So['R'][side]]))[0][0], 0.0, Bd['long'])); s = np.linspace(s0, Bd['long'] if end else 0.0, n)
    z, nl = W.on_line(Bd, s); wide = np.interp(s, Bd['ws'], Bd['wl'] if side > 0 else Bd['wr'])
    p = z + side * wide * nl; p[0] = So['R'][side]; p[-1] = So['E'][end]; return p


def line(G, b, pair, end=1, side=1, turn=2.0, way=WAY):
    """the stretch rim(end, side) as it lies in the copy for the pair -> (plate places, heights)"""
    p = rim(G, b, end, side, way=way); return where(G, b, pair, way, turn)(p, np.zeros(len(p)), np.full(len(p), int(b)))


def seam(pair, flat_side=1, vert_side=1, up=1.0, n=2):
    """the seam of the cut through the pair: the straight stretch from the root of a vertical bulb (vert_side: 1
    the left bulb's, -1 the right one's) to a flat bulb's root (flat_side: 1 left, -1 right) -> (plate places, heights)"""
    cl, cr = pair; v = cl if vert_side > 0 else cr; t = np.linspace(0.0, 1.0, n)
    return v['F'] + ((cl if flat_side > 0 else cr)['at'] - v['F']) * t, v['HANG'] * up * (1.0 - t)


def along(G, b, off=0.0, way=WAY):
    """how far round the eye stands (degrees, as wish.View counts them) when it looks along body b's spine from the
    far end, turned `off` degrees further round towards looking straight down on the bulb's left: at 0 the cut
    across the spine is seen flat on, with the flat bulb of the left side at the right; at 90 the eye looks from
    above along the plate at the spine lying across the picture, the far end at the right"""
    So = source(G, b, way); T = So['E'][1] - So['E'][0]; d = -T / abs(T) * np.exp(-1j * math.radians(off))
    return math.degrees(math.atan2(d.real, d.imag))


# ------------------------------------------------------------------------------------------------ the skin raised to the lines
def profile(G, b, way=WAY):
    """the rim of body b as a line's copy lays it: (al: -1 the root end of the spine ... 1 the far end, at 2 BINS + 1
    places; {1: be over those places on the left side, -1: on the right}): how far to the side the laid rim reaches,
    by the two numbers al and be of a quarter (see QUARTER): 0 at the ends, 1 at the roots of the bulbs over and
    under the middle. It is the same in all four quarters (EVENLY ROUND)."""
    Bd = G['bodies'][b]; key = '_skinprof%d' % way
    if key in Bd: return Bd[key]
    lg, rg = source(G, b, way)['rim']
    al = rg * np.cos(0.5 * math.pi * lg); be = np.maximum.accumulate(rg * np.sin(0.5 * math.pi * lg)); o = np.argsort(al, kind='stable')
    ab = np.linspace(-1.0, 1.0, 2 * BINS + 1); half = np.interp(np.abs(ab), al[o], be[o]); half[0] = half[-1] = 0.0
    Bd[key] = (ab, {1: half, -1: half.copy()}); return Bd[key]


def crest(G, b, way=WAY):
    """how high the lines across body b's spine stand, by the place of the spine they stand over -> (lengths along
    the spine, heights). At a pair's chord: as high as the pair's vertical bulbs stand. Between two pairs: evenly
    from the one to the other, evened out (CREST_EVEN). Nothing at the two ends of the spine."""
    Bd = G['bodies'][b]; key = '_skincrest%d' % way
    if key in Bd: return Bd[key]
    K = W.pairs(G, b); n = float(len(K['x']) - 1); pts = {0.0: 0.0, float(Bd['long']): 0.0}
    for cl, cr in pairs_of(G, b, way): pts[float(np.interp(2.0 * n * _snap(cl['t']), K['x'], K['cc']))] = 0.5 * (abs(cl['HANG']) + abs(cr['HANG']))
    xs = np.array(sorted(pts)); ys = np.array([pts[x] for x in xs]); s = np.linspace(0.0, float(Bd['long']), 513); y = np.interp(s, xs, ys)
    sm = ndi.gaussian_filter1d(y, CREST_EVEN * 512.0 / max(len(xs) - 1, 1), mode='nearest'); sm = sm + np.interp(s, xs, ys - np.interp(xs, s, sm))
    Bd[key] = (s, np.maximum(sm, 0.0)); return Bd[key]


def _mix(G, b, way=WAY):
    """for a line across body b's spine, as it is seen from above: (u: the share of the way from the spine to the
    edge, at 513 places; how much of the way from the place of the spine its xz bulb stands over to the place its
    xy bulb hangs at the line has gone there: 0 over the spine, 1 at the edge). It is _laid's mix for the points of
    the rim: at the share u across the rim stands be(u) high (profile), so the angle round the cut has the cosine
    squared u * u / (u * u + be * be)."""
    ab, prof = profile(G, b, way); u = np.linspace(0.0, 1.0, 513); be = np.interp(u, ab, prof[1]); return u, u * u / np.maximum(u * u + be * be, 1e-18)


RAY_ACROSS = 65              # a line across the spine, seen from above, is known at this many distances from the spine


def _rays(G, b, way=WAY):
    """the lines across body b's spine as the skin is raised to them (loft), seen from the spine -> (x: chord numbers,
    finely; cc: the place of the spine the chord's xz bulbs stand over; a: RAY_ACROSS distances from the spine,
    evenly; {1: off on the left side, -1: on the right}). The chord x leaves the spine at cc(x) to either side and
    at the distance a from the spine it lies off(x, a) further along the spine. It reaches R(x) across, to its
    partner point of the edge, which lies m(x) R(x) further along; on the way it goes as slide 1's line does: at the
    share u of the way across, m R mix(u) further along (_mix). m and R are evened out over RAY_EVEN partner points
    (the edge is ragged: chords laid to its every dent cross each other, and the skin would stand in steps where
    they do). And if chords still cross inside the body, all of them are made more like one another (as the chord
    whose m and R are the means) until none do."""
    Bd = G['bodies'][b]; key = '_skinrays%d' % way
    if key in Bd: return Bd[key]
    K = W.pairs(G, b); n = len(K['x']) - 1; ul = to_own(G, b, K['zl']); ur = to_own(G, b, K['zr']); cc = np.asarray(K['cc'], float)
    xf = np.linspace(0.0, float(n), RAY_FINE * n + 1); ccf = np.interp(xf, K['x'], cc); ccf = np.maximum.accumulate(ccf) + 1e-9 * xf; off = {}; um, mx = _mix(G, b, way)
    wide = CHORD_PAST * float(max(np.abs(ul.imag).max(), np.abs(ur.imag).max())); ag = np.linspace(0.0, wide, RAY_ACROSS); even = {}
    for side, u in ((1, ul), (-1, ur)):
        v = (u.real - cc) / np.maximum(np.abs(u.imag), 1e-9); v[0] = v[1]; v[-1] = v[-2]
        mf = np.interp(xf, K['x'], ndi.gaussian_filter1d(v, RAY_EVEN, mode='nearest'))
        Rf = np.maximum(np.interp(xf, K['x'], ndi.gaussian_filter1d(np.abs(u.imag), RAY_EVEN, mode='nearest')), 2.0 * G['step'])
        full = (mf * Rf)[:, None] * np.interp(np.minimum(ag[None, :] / Rf[:, None], 1.0), um, mx)
        one = float(mf.mean()) * float(Rf.mean()) * np.interp(np.minimum(ag / float(Rf.mean()), 1.0), um, mx)[None, :]
        f = 1.0
        while f > 1e-3 and (np.diff(ccf)[:, None] + f * np.diff(full, axis=0) <= 0).any(): f *= 0.8      # never so uneven that two chords cross inside the body
        f = f if f > 1e-3 else 0.0; off[side] = one + f * (full - one); even[side] = f
    Bd[key] = (xf, ccf, ag, off); Bd[key + 'even'] = even; return Bd[key]


def _chord(G, b, s, o, way=WAY):
    """the number of the line across body b's spine through the places that lie s along the spine and o to its left"""
    xf, ccf, ag, off = _rays(G, b, way); s = np.asarray(s, float); o = np.asarray(o, float); a = np.abs(o); x = np.zeros(s.shape); dx = float(xf[1] - xf[0]); da = float(ag[1] - ag[0])
    for side in (1, -1):
        sel = (o >= 0) if side > 0 else (o < 0)
        if not sel.any(): continue
        lo = np.zeros(int(sel.sum())); hi = np.full(len(lo), float(xf[-1])); ss = s[sel]; aa = np.minimum(a[sel], float(ag[-1])) / da
        for _ in range(26):                                                 # where along the spine a chord lies grows with its number, at any distance from the spine
            mid = 0.5 * (lo + hi)
            go = np.interp(mid, xf, ccf) + ndi.map_coordinates(off[side], [mid / dx, aa], order=1, mode='nearest') < ss; lo = np.where(go, mid, lo); hi = np.where(go, hi, mid)
        x[sel] = 0.5 * (lo + hi)
    return x


def loft(G, b, way=WAY):
    """how high the skin of body b stands over each of its places when it is raised to the lines across its spine
    -> None, or (the height above the plate, the depth below it: grids like the flat fractal's, 0 where the body is
    not). Over the place that lies on the chord x (chord_of), at the share al of the way from the spine to where
    the body ends along that chord, the skin stands as high as the rim's copy would in a line put there: the height
    of such a line (crest) times the laid rim's height be(al) (profile). Over the body's own edge it stands no
    steeper than SLOPE: the edge has dents the chords know nothing of."""
    Bd = G['bodies'][b]; key = '_loft%d' % way
    if key in Bd: return Bd[key]
    Bd[key] = None; So = source(G, b, way); K = W.pairs(G, b)
    if So is None or K is None: return None
    step = G['step']; own = So['own']; r0, r1, c0, c1 = _box(own); sub = (slice(r0, r1), slice(c0, c1)); o = own[sub]; shape = o.shape
    # 1. every place of the body: on which chord it lies, and how far across. Seen from the spine (how far along it:
    #    evened out, SPINE_EVEN; where the spine bends, places on the inner side of the bend lie as near to two
    #    stretches of it, and how far along jumps between them)
    iy, ix = np.nonzero(o); sp, A, _ok = W.chart(Bd, (G['x0'] + (ix + c0) * step) + 1j * (G['y0'] - (iy + r0) * step)); n = len(K['x']) - 1
    sg = np.zeros(shape, np.float32); sg[iy, ix] = sp; wt = ndi.gaussian_filter(o.astype(np.float32), SPINE_EVEN); sp = (ndi.gaussian_filter(sg, SPINE_EVEN) / np.maximum(wt, 1e-6))[iy, ix]
    X = _chord(G, b, sp, A, way)
    # 2. how far the body reaches along each chord, on either side: the furthest of the chords that leave the spine
    #    about where it does, evened out along the spine (REACH_EVEN; not chord by chord: where many chords leave the
    #    spine close together their reaches would change within a few grid steps, and the skin stand in a step);
    #    and at least as far as from the place to the body's edge (a spike of the body that reaches out past its
    #    neighbours: the skin goes down to its edge, and not to the plate where the neighbours end)
    xf, ccf, _a, _off = _rays(G, b, way); C = np.interp(X, xf, ccf); nb = 8 * n + 1; long_ = float(Bd['long']); i = np.clip(np.round(C / long_ * (nb - 1)).astype(np.int64), 0, nb - 1)
    wd = int(round(8 * REACH_EVEN)) | 1; cb = np.linspace(0.0, long_, nb); reach = np.zeros(len(X))
    for side in (1, -1):
        sel = (A >= 0) if side > 0 else (A < 0); far_ = np.full(nb, 2.0 * step); np.maximum.at(far_, i[sel], np.abs(A[sel]))
        far_ = ndi.gaussian_filter1d(ndi.maximum_filter1d(far_, wd), 4.0 * REACH_EVEN, mode='nearest'); reach[sel] = np.interp(C[sel], cb, far_)
    al = np.clip(np.abs(A) / np.maximum(np.maximum(reach, np.abs(A) + np.maximum(G['far'][sub][iy, ix], 0.0)), 1e-9), 0.0, 1.0)
    # 3. as high as a line across would stand there, times the laid rim's height; and no steeper over the body's own edge
    cs, ch = crest(G, b, way); ab, prof = profile(G, b, way); g = np.zeros(shape, np.float32); g[iy, ix] = np.interp(C, cs, ch) * np.interp(al, ab, prof[1])
    wt = ndi.gaussian_filter(o.astype(np.float32), FOOT_EVEN); far = ndi.gaussian_filter(np.where(o, G['far'][sub], 0.0).astype(np.float32), FOOT_EVEN) / np.maximum(wt, 1e-6)
    g = np.minimum(g, SLOPE * far)
    wt = ndi.gaussian_filter(o.astype(np.float32), LOFT_EVEN)                  # evened out over the body's own places
    full = np.zeros(G['inside'].shape, np.float32); full[sub] = np.where(o, ndi.gaussian_filter(np.where(o, g, 0.0).astype(np.float32), LOFT_EVEN) / np.maximum(wt, 1e-6), 0.0)
    Bd[key] = (full, full.copy()); return Bd[key]


def _fill(G, box, P, z, over, under):
    """lays places of space (plate places P, heights z) into the two grids of the part `box` of the flat fractal's
    grid: the highest above the plate at each grid place into `over`, the deepest below it into `under`"""
    step = G['step']; r0, r1, c0, c1 = box; P = np.ravel(P); z = np.ravel(z)
    ix = np.round((P.real - G['x0']) / step).astype(np.int64) - c0; iy = np.round((G['y0'] - P.imag) / step).astype(np.int64) - r0
    ok = (ix >= 0) & (ix < c1 - c0) & (iy >= 0) & (iy < r1 - r0); at = iy[ok] * (c1 - c0) + ix[ok]; z = z[ok]
    for grid, v in ((over, z), (under, -z)):
        m = v >= 0; o = np.argsort(v[m], kind='stable'); grid.ravel()[at[m][o]] = np.maximum(grid.ravel()[at[m][o]], v[m][o])     # the highest is written last


def lofts(G, b, way=WAY):
    """how high the skin of body b stands over each of its places when it is raised to the lines of one family
    -> None, or {'x': loft (the lines across the spine), 'y': ..., 'z': ...}, each (the height above the plate, the
    depth below it), as loft gives them.

    'y' and 'z' are found as more_lines lays its copies, for every point of the edge in place of the columns only:
    the copy's outline is laid into the grid for every such point, and each grid place keeps the highest that came
    over it. (They are three skins and not one: only where the rim is an ellipse or a diamond do the three families
    of copies sweep out the same surface. Where the spine bends hard some of the body is reached by no outline: there
    the skin of the lines across the spine stands, see LOFT_GAP.)"""
    Bd = G['bodies'][b]; key = '_lofts%d' % way
    if key in Bd: return Bd[key]
    Bd[key] = None; Lx = loft(G, b, way); K = W.pairs(G, b)
    if Lx is None or top_pair(G, b, way) is None: return None
    So = source(G, b, way); own = So['own']; box = _box(own); r0, r1, c0, c1 = box; sub = (slice(r0, r1), slice(c0, c1)); o = own[sub]; shape = o.shape
    n = len(K['x']) - 1; nx = int(LOFT_FINE * max(shape)); up = float(Bd['up']); bent = own_frame(G, b, way); ab, prof = profile(G, b, way)
    xx = np.linspace(0.0, 0.5 * n, nx)[:, None]; al = np.linspace(-1.0, 1.0, nx | 1)[None, :]; be = {d: np.interp(al, ab, prof[d]) for d in (1, -1)}

    def spined(p): return to_own(G, b, np.ravel(p)).reshape(p.shape) if bent else p          # as the copies are laid: by the body's own spine (where_own)

    def back(u): return from_own(G, b, u) if bent else u

    def edge(x, left): return W._cinterp(x, K['x'], K['zl'] if left else K['zr'])

    def first(x, left): q, h = first_at(G, b, 0.5 * x / n if left else 1.0 - 0.5 * x / n, way); return spined(q), h          # where the line of slide 1 carries the edge's point at the chord x

    def over_spine(x):                                                      # where a pair hanging at the chord x would have its vertical bulbs: over which place of the spine, and how high
        return spined(W._over(Bd, np.interp(np.ravel(x), K['x'], K['cc']))[0].reshape(x.shape)), np.interp(np.interp(x, K['x'], K['cc']), *crest(G, b, way))
    out = {'x': Lx}
    for fam in ('y', 'z'):
        over = np.full(shape, -1.0, np.float32); under = np.full(shape, -1.0, np.float32)
        for half in (1, -1):
            if fam == 'y':                                                  # upright along the spine, on the side `half` of it
                e0 = spined(edge(xx, half > 0)); e1 = spined(edge(n - xx, half > 0)); z0 = z1 = np.zeros(xx.shape)
                S = {1: first(0.5 * n + half * xx, True), -1: first(0.5 * n + half * xx, False)}
            else:                                                           # level, above (half 1) or below the plate
                (e0, z0), (e1, z1) = over_spine(xx), over_spine(n - xx); z0 = half * up * z0; z1 = half * up * z1
                S = {1: first(n - xx, half * up > 0), -1: first(xx, half * up > 0)}
            p0 = 0.5 * (e0 + e1); zm = 0.5 * (z0 + z1)
            for d in (1, -1):
                _fill(G, box, back(p0 + al * 0.5 * (e1 - e0) + be[d] * (S[d][0] - p0)), zm + al * 0.5 * (z1 - z0) + be[d] * (S[d][1] - zm), over, under)
        wt = ndi.gaussian_filter(o.astype(np.float32), LOFT_EVEN); got = []
        wf = ndi.gaussian_filter(o.astype(np.float32), FOOT_EVEN); foot = SLOPE * ndi.gaussian_filter(np.where(o, G['far'][sub], 0.0).astype(np.float32), FOOT_EVEN) / np.maximum(wf, 1e-6)      # no steeper over the body's own edge, as in loft
        for i, grid in enumerate((over, under)):
            miss = grid < 0
            if miss.all(): got.append(Lx[i]); continue
            if miss.any():                                                  # a few places between the outlines: as the nearest; a part none came over: as the lines across the spine have it
                dist, idx = ndi.distance_transform_edt(miss, return_indices=True); grid = np.where(dist > LOFT_GAP, Lx[i][sub], grid[idx[0], idx[1]])
            grid = np.minimum(grid, foot)
            full = np.zeros(G['inside'].shape, np.float32); full[sub] = np.where(o, ndi.gaussian_filter(np.where(o, grid, 0.0).astype(np.float32), LOFT_EVEN) / np.maximum(wt, 1e-6), 0.0)
            got.append(full)
        out[fam] = tuple(got)
    Bd[key] = out; return out


def loft3(G, b, way=WAY):
    """how high the skin of body b stands when it is raised to the lines of all three families -> None, or (the
    height above the plate, the depth below it): at every place the highest of the three skins (lofts), so that no
    copy stands out of it"""
    Bd = G['bodies'][b]; key = '_loft3%d' % way
    if key not in Bd:
        L = lofts(G, b, way); Bd[key] = None if L is None else tuple(np.maximum(np.maximum(L['x'][i], L['y'][i]), L['z'][i]) for i in (0, 1))
    return Bd[key]


def raise_skin(Sc, b, rise=1.0, way=WAY, across=False):
    """draws the skin of body b raised to its lines (loft3) into the Scene Sc: the body's own places, as high as
    loft3 says. rise: how far it has risen, from the swollen body as it is (0) to the lines (1). across: raised to
    the lines across the spine alone (loft): one even skin, for the fillings that set no lines into it (fill.py)"""
    G = Sc.G; Lf = loft(G, b, way) if across else loft3(G, b, way); So = source(G, b, way)
    if Lf is None: return
    over, under = Lf; step = G['step']; shape = over.shape; r = min(1.0, max(0.0, float(rise)))

    Lv = W.Level(G); fine = W.ZOOM is not None and W.ZOOM.get('asks') is not None

    def fn(P, h, labs):
        P = np.asarray(P, complex); h = np.broadcast_to(np.asarray(h, float), P.shape)
        if fine:
            # places of a finer grid (zoom.py): between four places of the grid evenly, so that they do not stand in steps
            o = Lv.at(over, P.real, P.imag); u = Lv.at(under, P.real, P.imag)
        else:
            ix = np.clip(np.round((P.real - G['x0']) / step).astype(np.int64), 0, shape[1] - 1); iy = np.clip(np.round((G['y0'] - P.imag) / step).astype(np.int64), 0, shape[0] - 1)
            o = over[iy, ix]; u = under[iy, ix]
        return P, (1.0 - r) * h + r * np.where(h > 0, np.maximum(o, h), np.where(h < 0, -np.maximum(u, -h), 0.0))      # never lower than the swollen body it is raised from (the ends of the spine: no line stands there)
    Sc.graft(b, None, fn, ('loft', int(b), way) + (('across',) if across else ()), 1.0, part=(So['own'], _box(So['own'])), phase=r)
