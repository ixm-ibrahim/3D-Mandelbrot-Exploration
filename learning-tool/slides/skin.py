# -*- coding: utf-8 -*-
"""skin.py : what goes on a bulb's skin between its flat bulbs and its vertical bulbs, by the manual approach: the
wish of part D's first two slides.

Part C ends with two kinds of bulbs on a bulb. The flat bulbs hang on its edge, in the flat plane. The vertical bulbs
stand over its spine: the same bulbs, stood upright (wish.py, approach 3). Cut the solid across the spine, through the
bulb over the middle of the spine: the cut is a square on its corner, with a flat bulb at the left and the right
corner and a vertical bulb at the upper and the lower one. Its four sides are bare and straight: the SEAM between a
flat bulb and its vertical bulb. The flat fractal has nothing like it: its edge bends all the way, and bulbs hang all
along it.

The wish of slide 1: THE LINE. In the flat fractal, go along the bulb's edge from the bulb over the middle of the
spine to an end of the spine. That stretch of the edge, with the bulbs that hang on it, is what goes between a
vertical bulb and a flat bulb: the bulb where the stretch begins is the vertical bulb, the end of the spine is the
flat bulb. All four stretches of the edge are placed at once, so that seen along the spine the cut IS the flat bulb's
own shape again:

    the bulb's own rim, with the bulbs that hang on it,
      1  stood upright about the spine (as part C stands a bulb upright: what is left of the spine goes up),
      2  turned a quarter round the upright line through the bulb's middle (the spine comes to lie across the bulb:
         its far end at the flat bulb on the left, its root end at the flat bulb on the right),
      3  and fitted: squeezed until the two ends of the spine lie on the two flat bulbs' roots and the roots of the
         bulbs over and under the middle lie on the two vertical bulbs' roots.

Step 3 is where the copy is warped to the room it has. The four roots are corners of four triangles about the middle
of the cut, and the bulb's own shape is cut into four at the same four places (the two ends of the spine, the two
roots over and under the middle); each quarter is laid on its triangle evenly (SECTORS). Where a bulb's two sides lie
straight across its spine from each other (Basilica, Rabbit) that is only a squeeze along the spine. On the Twisted
fractal approach 3 stands a vertical bulb over another place of the spine than the one its flat bulb hangs across
from, and the four triangles lean with it.

(Which end of the spine goes to which flat bulb is a choice: turned the other way round the picture is its mirror
image. The choice made here keeps the three directions in their order: spine -> across -> up -> spine.)

The wish of slide 2: THE SKIN BETWEEN. Slide 1's line leaves the skin in triangles: an eighth of it, between
E an end of the spine, T the root of the vertical bulb over the middle, and S the root of the flat bulb across from
the middle. Each of its three sides is a line of bulbs:

    E - S   the flat edge: the flat bulbs hang on it
    E - T   the line over the spine: the vertical bulbs stand on it
    T - S   the line of slide 1

and each of the three is set into the triangle again and again, smaller towards the corner across from it. That is
three FAMILIES of lines; every line of them is the bulb's own rim again, fitted to four roots as in slide 1:

    x  across the spine. Every flat bulb has a partner on the other side of the spine and each of the two has its
       vertical bulb: the same cut can be made through every such PAIR, and the line of slide 1 is put into it.
       Smaller towards E. It joins the flat bulb at the angle t of the edge to the vertical bulb at t.
    y  along the spine, upright, on either side of it. For a flat bulb at t and the one of its own side at 1/2 - t:
       the rim's two ends on their two roots, its roots over and under the middle on the line of slide 1 above and
       below (where that line carries the bulbs that hang t away from the ones over and under the middle). Smaller
       towards S. It joins the flat bulb at t to the bulb of slide 1's line that is as far from T.
    z  level with the plate, above and below it. For the same two flat bulbs: the rim's two ends on the roots of
       their two vertical bulbs, its two side roots on the line of slide 1 on either side, where that line carries
       those two flat bulbs. Smaller towards T. It joins the vertical bulb at t to the same bulb of slide 1's line
       from the other side.

So one more line of each family across a triangle joins the middles of its three sides, and cuts it into four. A copy
of the families y and z is laid by the bulb's own spine (OWN FRAME): by how far along the spine a place lies and how
far to its side, so that where the spine bends (Twisted) the copy bends with it; the bulbs on it are carried whole.

Then the skin itself is raised to the lines (LOFT): for each family, over every place of the bulb it stands as high
as the rim's copy would, were a line of the family put just there, and not only at the bulbs. The three skins are not
one surface (they would be if the rim were an ellipse or a diamond), so the skin shown is the highest of the three:
no copy stands out of it.

    a PAIR     two side bulbs of the body (COLUMNS) that hang at partner points of its edge (wish.pairs), one on
               either side, with the vertical bulbs approach 3 makes of them
    a SECTOR   one of the four quarters the body is cut into about its middle M: (the end of the spine it reaches
               to, the side it lies on). A place of the body is M + al (E - M) + be (R - M): E the end, R the root
               of the bulb over (under) the middle; al and be say where it lies in the quarter
    the COPY   of that place for a pair: P0 + al (the flat root - P0) + be (the vertical root - P0), P0 the middle
               between the pair's two flat roots; and what the solid is thick there, across the triangle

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

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wish as W

WAY = 3                      # the approach the vertical bulbs are stood upright by (wish.WAYS)
SAME_AT = 4.0                # side bulbs that hang within this many grid steps of each other hang at one point: one column
PAIR_T = 1.0 / 100           # two columns are a pair when their angles of the edge are t and 1 - t, this near
RING = 1.0                   # the part of the body that is copied with the bulbs: its own places no further from its edge than this share of its half-width (1: all of it, so that the copy has no open cut)
LEAST = 0.004                # a pair whose vertical bulbs stand lower than this (units): no line
CHORD_FINE = 3.0             # the grid of a body is asked along and across its partner chords at this many places to a grid step
CHORD_PAST = 1.35            # ... and this far past the chords' ends (1: to the ends)
BINS = 360                   # the rim's shape in a quarter is kept at this many places
LOFT_EVEN = 2.0              # the raised skin is evened out over this many grid steps
LOFT_FINE = 1.6              # the outlines of the copies along the spine and level with the plate are laid into the grid at this many places to a grid step
LOFT_GAP = 3.0               # a place that no such outline came over, and none within this many grid steps: the skin of the lines across the spine stands there
RED = (198, 40, 40)          # the colour of the lines drawn on the solids (the seam, the stretch of the edge, the line)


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


def source(G, b, way=WAY):
    """body b as its line copies it -> None (no pair over the middle), or
        'M'            the middle: halfway between the roots of the bulbs over and under the middle of the spine
        'E', 'R'       {1: the far end of the spine, 0: its root end}, {1: the root of the bulb on the left, -1: on the right}
        'secs'         the four SECTORS, in their order round M from the far end: [(end, side)]
        'cuts'         the angles (from the far end, counted to the left) at which a sector ends
        'sec_of'       by body number: the sector of what hangs on a side (-1: the body's own places, sorted by where they lie)
        'part'         (the places that are copied: the rim and every side bulb but those over and under the middle; their part of the grid)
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
    secs = [(1, 1), (0, 1), (0, -1), (1, -1)]
    n = G['n']; sec_of = np.full(n + 1, -1, np.int64); incl = np.zeros(n + 1, bool); near = SAME_AT * G['step']
    for q, at, kind in Bd['kids']:
        if kind != 'side' or min(abs(at - R[1]), abs(at - R[-1])) <= near: continue
        s = int(np.searchsorted(cuts, ang(at), side='right')); stack = [int(q)]
        while stack: a = stack.pop(); sec_of[a] = s; incl[a] = True; stack.extend(G['kids'].get(a, ()))
    own = (G['full'] == b) & G['inside']; half = 0.5 * abs(RL - RR)
    m = (incl[G['full']] & G['inside']) | (own & (G['far'] <= RING * half))
    Bd[key] = {'M': M, 'E': E, 'R': R, 'secs': secs, 'cuts': np.array(cuts), 'sec_of': sec_of, 'part': (m, _box(m)), 'own': own, 'half': half}
    return Bd[key]


def _sector(So, rel):
    """the sector of places by where they lie: rel = the places less the middle"""
    return np.searchsorted(So['cuts'], np.angle(rel / (So['E'][1] - So['M'])) % (2 * math.pi), side='right')


def _about(axis, th):
    """the turn by th about the direction `axis` (three numbers, length 1): a 3 x 3 table"""
    x, y, z = axis; c, s = math.cos(th), math.sin(th); C = 1.0 - c
    return np.array([[c + x * x * C, x * y * C - z * s, x * z * C + y * s], [y * x * C + z * s, c + y * y * C, y * z * C - x * s], [z * x * C - y * s, z * y * C + x * s, c + z * z * C]])


def fit(G, b, pair, way=WAY):
    """where the copy of body b goes for the pair -> {'P0' (the middle of the cut, a plate place), 'maps' (for each
    sector the 3 x 3 table that takes (across, up the plate, height) of a place, counted from M, to the same of its
    copy, counted from P0), 'stand', 'turn' (the two turns of the head: about which direction and how far), 'scale'}"""
    So = source(G, b, way); cl, cr = pair; up = float(G['bodies'][b]['up'])
    flat = {1: complex(cl['at']), 0: complex(cr['at'])}                    # the far end of the spine goes to the flat bulb on the left
    vert = {1: (complex(cl['F']), cl['HANG'] * up), -1: (complex(cr['F']), cr['HANG'] * up)}
    P0 = 0.5 * (flat[1] + flat[0]); M = So['M']; maps = []; scale = []
    for end, side in So['secs']:
        eE = So['E'][end] - M; eR = So['R'][side] - M
        A = np.array([(flat[end] - P0).real, (flat[end] - P0).imag, 0.0]); V = np.array([(vert[side][0] - P0).real, (vert[side][0] - P0).imag, vert[side][1]])
        J = np.c_[A, V] @ np.linalg.inv(np.array([[eE.real, eR.real], [eE.imag, eR.imag]]))      # the plate's two directions, as they lie in the copy
        N = np.cross(J[:, 0], J[:, 1]); area = float(np.linalg.norm(N)); f = math.sqrt(area)
        maps.append(np.c_[J, f * N / area]); scale.append(f)             # as thick as the copy is large: the square root of what its plate places are spread by
    T = (So['E'][1] - So['E'][0]); T = T / abs(T); a1 = flat[1] - flat[0]; a1 = a1 / abs(a1)
    return {'P0': P0, 'maps': maps, 'stand': ((T.real, T.imag, 0.0), up * math.pi / 2.0), 'turn': ((0.0, 0.0, 1.0), float(np.angle(a1 / T))), 'scale': float(np.mean(scale))}


def where(G, b, pair, way=WAY, turn=2.0, thick=1.0):
    """for the copy of body b's rim for the pair: the function wish.Scene.graft asks where the source's places go.
    turn: how far the copy has come: 0 it lies where it is copied from, 1 it stands upright about the spine, 2 it is
    turned round and fitted (the head's steps 1, then 2 and 3 together). thick: what is left of the thickness of the
    body's own places (1 all; 0 the body is a sheet with its bulbs on its edge: for when the skin is raised to it)"""
    So = source(G, b, way); Ft = fit(G, b, pair, way); M = So['M']
    u = min(1.0, max(0.0, float(turn))); w = min(1.0, max(0.0, float(turn) - 1.0))
    R1 = _about(*Ft['stand']); R2 = _about(*Ft['turn']); whole = R2 @ R1
    now = _about(Ft['turn'][0], w * Ft['turn'][1]) @ _about(Ft['stand'][0], u * Ft['stand'][1])
    tables = np.array([now @ ((1.0 - w) * np.eye(3) + w * (whole.T @ L)) for L in Ft['maps']]); P1 = M + w * (Ft['P0'] - M)
    return _lay(So, b, tables, P1, 0.0, thick)


def _lay(So, b, tables, P1, high, thick):
    """the function wish.Scene.graft asks: a place of body b's family, counted from the middle M, goes by its
    sector's table (see fit) to the place of space (P1, high) and on from there"""
    M = So['M']; sec_of = So['sec_of']

    def fn(P, h, labs):
        P = np.asarray(P, complex); rel = P - M; sec = sec_of[np.asarray(labs)] if labs is not None else np.full(P.shape, -1)
        free = sec < 0
        if free.any(): sec = np.where(free, _sector(So, np.where(rel == 0, 1e-12, rel)), sec)
        h = np.broadcast_to(np.asarray(h, float), P.shape)
        if thick != 1.0 and labs is not None: h = np.where(np.asarray(labs) == b, thick * h, h)
        X = np.stack([rel.real, rel.imag, h], axis=-1); Y = np.einsum('nij,nj->ni', tables[sec], X)
        return P1 + Y[:, 0] + 1j * Y[:, 1], Y[:, 2] + high
    return fn


def put(Sc, b, pair, a=1.0, turn=2.0, way=WAY, thick=1.0):
    """draws body b's rim, with the bulbs on it, as the line of the pair into the Scene Sc (turn, thick: see where)"""
    So = source(Sc.G, b, way)
    if So is None: return
    thick = min(1.0, max(0.0, float(thick)))
    Sc.graft(b, None, where(Sc.G, b, pair, way, turn, thick), ('line', int(b), pair[0]['q'], pair[1]['q'], way), a, part=So['part'], phase=turn + 8.0 * (1.0 - thick))


# ------------------------------------------------------------------------------------------------ the other two families of lines
def _edge(G, b, t, way=WAY):
    """the point of body b's edge at the angle t (0 and 1: the root end of the spine, 0.25: over the middle, 0.5: the
    far end, 0.75: under the middle): the root of the column that hangs there, or the edge's own point where none does"""
    Lo = layout(G, b, way); t = t % 1.0; near = [c for c in Lo['cols'] if abs(c['t'] - t) <= PAIR_T]
    if near: return complex(min(near, key=lambda c: abs(c['t'] - t))['at'])
    K = W.pairs(G, b); n = float(len(K['x']) - 1)
    return complex(W._cinterp(2.0 * t * n, K['x'], K['zl']) if t <= 0.5 else W._cinterp(2.0 * (1.0 - t) * n, K['x'], K['zr']))


def _in_first(G, b, p, way=WAY):
    """where points p of body b's edge lie in the line of slide 1 (the copy for the pair over the middle) -> (plate places, heights)"""
    p = np.atleast_1d(np.asarray(p, complex)); return where(G, b, top_pair(G, b, way), way)(p, np.zeros(len(p)), np.full(len(p), int(b)))


def firsts(G, b, way=WAY):
    """the three lines that bound the bare skin after slide 1, each as a copy of body b's rim: {'x': the line of
    slide 1 (across the spine, through the pair over the middle), 'y': the line the vertical bulbs stand on (the rim
    upright over the spine), 'z': the edge the flat bulbs hang on (the rim as it lies)}; a copy: {'tag', 'ends': {1:
    where the far end of the spine goes, 0: the root end}, 'sides': {1: where the root of the bulb over the middle
    goes, -1: of the one under it}}, each a (plate place, height)"""
    So = source(G, b, way); cl, cr = top_pair(G, b, way); up = float(G['bodies'][b]['up'])
    E = {e: (complex(So['E'][e]), 0.0) for e in (1, 0)}; V = {1: (complex(cl['F']), cl['HANG'] * up), -1: (complex(cr['F']), cr['HANG'] * up)}
    return {'x': {'tag': ('x', 0), 'ends': {1: (complex(cl['at']), 0.0), 0: (complex(cr['at']), 0.0)}, 'sides': V},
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

    def first(p): q, h = _in_first(G, b, p, way); return (complex(q[0]), float(h[0]))
    for c0 in sorted(Lo['cols'], key=lambda c: (-c['side'], c['t'])):
        s = c0['side']; t = c0['t'] if s > 0 else 1.0 - c0['t']
        if not (PAIR_T < t < 0.25) or abs(t - 0.25) <= 0.06: continue          # the columns between the root end and the middle
        c1 = col(0.5 - t if s > 0 else 0.5 + t, s)                            # ... and the one as far from the far end
        if c1 is None: continue
        y = {'tag': ('y', c0['q'], c1['q']), 'half': s, 't': t, 'ends': {1: flat(c1), 0: flat(c0)},
             'sides': {1: first(_edge(G, b, 0.25 + s * t, way)), -1: first(_edge(G, b, 0.75 - s * t, way))}}
        z = {'tag': ('z', c0['q'], c1['q']), 'half': s, 't': t, 'ends': {1: vert(c1), 0: vert(c0)}, 'sides': {1: first(c1['at']), -1: first(c0['at'])}}
        if min(abs(y['sides'][1][1]), abs(y['sides'][-1][1])) >= least: out['y'].append(y)
        if min(abs(z['ends'][1][1]), abs(z['ends'][0][1])) >= least: out['z'].append(z)
    return out


def fit4(G, b, ln, way=WAY):
    """where the copy `ln` of body b goes (see firsts) -> (P0: the middle between the copy's two ends, three numbers;
    for each sector the 3 x 3 table that takes (across, up the plate, height) of a place, counted from M, to the same
    of its copy, counted from P0). As fit, for any four places of space."""
    So = source(G, b, way); M = So['M']
    E3 = {e: np.array([ln['ends'][e][0].real, ln['ends'][e][0].imag, ln['ends'][e][1]]) for e in (1, 0)}
    S3 = {d: np.array([ln['sides'][d][0].real, ln['sides'][d][0].imag, ln['sides'][d][1]]) for d in (1, -1)}
    P0 = 0.5 * (E3[1] + E3[0]); maps = []
    for end, side in So['secs']:
        eE = So['E'][end] - M; eR = So['R'][side] - M
        J = np.c_[E3[end] - P0, S3[side] - P0] @ np.linalg.inv(np.array([[eE.real, eR.real], [eE.imag, eR.imag]]))
        N = np.cross(J[:, 0], J[:, 1]); area = float(np.linalg.norm(N)); maps.append(np.c_[J, math.sqrt(area) * N / area])
    return P0, np.array(maps)


def where4(G, b, ln, way=WAY, thick=1.0):
    """for the copy `ln` of body b's rim: the function wish.Scene.graft asks (thick: see where)"""
    P0, tables = fit4(G, b, ln, way); return _lay(source(G, b, way), b, tables, complex(P0[0], P0[1]), float(P0[2]), thick)


def own_frame(G, b, way=WAY):
    """body b seen from its spine, for the copies that keep the spine's bend (see where_own) -> None (the body's four
    quarters do not lie round its middle in their order when seen so: such a body is copied straight), or
        'M'          the middle M: (how far along the spine, how far to its left)
        'E', 'R'     the two ends of the spine and the two roots over and under the middle, counted from M: complex
                     numbers, along the spine + i to the left
        'cuts', 'a1' as source has them: the angles at which a quarter ends, counted from the direction a1 of the far end
        by body number, for everything that hangs on the rim: 'has' (it does), 's' + i 'o' = 'u' (where its side
        bulb's root lies, counted from M), 'at' (that root, a plate place), 't' (the spine's direction under it),
        'sec' (its quarter)"""
    Bd = G['bodies'][b]; key = '_skinown%d' % way
    if key in Bd: return Bd[key]
    Bd[key] = None; So = source(G, b, way)
    if So is None: return None
    M = to_own(G, b, So['M'])[0]; E = {e: to_own(G, b, So['E'][e])[0] - M for e in (1, 0)}; R = {d: to_own(G, b, So['R'][d])[0] - M for d in (1, -1)}
    a1 = float(np.angle(E[1])); cuts = [float((np.angle(v) - a1) % (2 * math.pi)) for v in (R[1], E[0], R[-1])]
    if not (0.0 < cuts[0] < cuts[1] < cuts[2] < 2 * math.pi): return None
    n = G['n']; has = np.zeros(n + 1, bool); u = np.zeros(n + 1, complex); at_ = np.zeros(n + 1, complex); t_ = np.ones(n + 1, complex); sec = np.zeros(n + 1, np.int64)
    for q, at, kind in Bd['kids']:
        if kind != 'side' or So['sec_of'][q] < 0: continue
        v = to_own(G, b, at)[0]; nl = W.on_line(Bd, np.array([v.real]))[1][0]; sc = int(np.searchsorted(cuts, (np.angle(v - M) - a1) % (2 * math.pi), side='right')); stack = [int(q)]
        while stack: a = stack.pop(); has[a] = True; u[a] = v - M; at_[a] = at; t_[a] = -1j * nl; sec[a] = sc; stack.extend(G['kids'].get(a, ()))
    Bd[key] = {'M': M, 'E': E, 'R': R, 'cuts': np.array(cuts), 'a1': a1, 'has': has, 'u': u, 'at': at_, 't': t_, 'sec': sec}; return Bd[key]


def to_own(G, b, p):
    """plate places p seen from body b's spine: how far along it + i how far to its left (wish.chart)"""
    p = np.atleast_1d(np.asarray(p, complex)); s_, o_, _ok = W.chart(G['bodies'][b], p); return s_ + 1j * o_


def from_own(G, b, u):
    """the other way round: the plate places that lie u.real along body b's spine and u.imag to its left"""
    u = np.asarray(u, complex); z, nl = W.on_line(G['bodies'][b], np.ravel(u.real)); return z.reshape(u.shape) + u.imag * nl.reshape(u.shape)


def fit_own(G, b, ln, way=WAY):
    """as fit4, with every place counted from body b's spine (along it, to its left, height): P0 and the tables say
    where the copy goes in those three numbers"""
    So = source(G, b, way); Fr = own_frame(G, b, way)

    def u3(e): v = to_own(G, b, e[0])[0]; return np.array([v.real, v.imag, e[1]])
    E3 = {e: u3(ln['ends'][e]) for e in (1, 0)}; S3 = {d: u3(ln['sides'][d]) for d in (1, -1)}; P0 = 0.5 * (E3[1] + E3[0]); maps = []
    for end, side in So['secs']:
        eE = Fr['E'][end]; eR = Fr['R'][side]
        J = np.c_[E3[end] - P0, S3[side] - P0] @ np.linalg.inv(np.array([[eE.real, eR.real], [eE.imag, eR.imag]]))
        N = np.cross(J[:, 0], J[:, 1]); area = float(np.linalg.norm(N)); maps.append(np.c_[J, math.sqrt(area) * N / area])
    return P0, np.array(maps)


def where_own(G, b, ln, way=WAY, thick=1.0):
    """for the copy `ln` of body b's rim, laid by the body's own spine: the function wish.Scene.graft asks.

    where4 lays the rim as it is: straight where the bulb is. A copy that runs along a bent spine (Twisted) would
    leave the bulb. So here every place is counted from the spine: how far along it, how far to its left, how high.
    The body's own places are fitted in those three numbers (fit_own) and laid back along the spine, so the copy
    bends as the spine does where it comes to lie. A side bulb of the rim is not bent: it goes with its root, whole,
    by what the fit does at the root. Where the spine is straight (Basilica) this is where4."""
    Fr = own_frame(G, b, way)
    if Fr is None: return where4(G, b, ln, way, thick)
    P0, tables = fit_own(G, b, ln, way); Bd = G['bodies'][b]; M = Fr['M']

    def fn(P, h, labs):
        P = np.asarray(P, complex); h = np.array(np.broadcast_to(np.asarray(h, float), P.shape)); lab = None if labs is None else np.asarray(labs)
        rg = np.zeros(P.shape, bool) if lab is None else Fr['has'][lab]; own = ~rg
        if thick != 1.0 and lab is not None: h = np.where(lab == b, thick * h, h)
        base = np.zeros(P.shape + (3,)); more = np.zeros(P.shape + (3,)); sec = np.zeros(P.shape, np.int64)
        if own.any():
            v = to_own(G, b, P[own]) - M; base[own, 0] = v.real; base[own, 1] = v.imag; base[own, 2] = h[own]
            sec[own] = np.searchsorted(Fr['cuts'], (np.angle(np.where(v == 0, 1e-12, v)) - Fr['a1']) % (2 * math.pi), side='right')
        if rg.any():
            l = lab[rg]; d = (P[rg] - Fr['at'][l]) * np.conj(Fr['t'][l]); v = Fr['u'][l]
            base[rg, 0] = v.real; base[rg, 1] = v.imag; more[rg, 0] = d.real; more[rg, 1] = d.imag; more[rg, 2] = h[rg]; sec[rg] = Fr['sec'][l]
        T = tables[sec]; Y = np.einsum('nij,nj->ni', T, base) + P0; D = np.einsum('nij,nj->ni', T, more)
        z, nl = W.on_line(Bd, Y[:, 0])
        return z + (Y[:, 1] + D[:, 1]) * nl + D[:, 0] * (-1j * nl), Y[:, 2] + D[:, 2]
    return fn


def lay_of(G, b, ln, way=WAY, thick=1.0):
    """the function that lays the copy `ln`: a line across the spine as slide 1 lays its line (straight), a line
    along the spine or level with the plate by the body's own spine"""
    return where4(G, b, ln, way, thick) if ln['tag'][0] == 'x' else where_own(G, b, ln, way, thick)


def put_line(Sc, b, ln, a=1.0, way=WAY, thick=1.0):
    """draws body b's rim, with the bulbs on it, as the copy `ln` into the Scene Sc (see more_lines)"""
    So = source(Sc.G, b, way)
    if So is None: return
    thick = min(1.0, max(0.0, float(thick)))
    Sc.graft(b, None, lay_of(Sc.G, b, ln, way, thick), ('line', int(b)) + tuple(ln['tag']) + (way,), a, part=So['part'], phase=2.0 + 8.0 * (1.0 - thick))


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
def profile(G, b, way=WAY, own_spine=False):
    """the rim of body b as a line's copy lays it: (al: -1 the root end of the spine ... 1 the far end, at 2 BINS + 1
    places; {1: be over those places on the left side, -1: on the right}): how far to the side the body's own places
    reach in each quarter, by the two numbers al and be (see SECTOR): 0 at the ends, 1 at the roots of the bulbs over
    and under the middle. own_spine: as a copy laid by the body's own spine has it (where_own)"""
    Bd = G['bodies'][b]; key = '_skinprof%d%d' % (way, int(bool(own_spine)))
    if key in Bd: return Bd[key]
    So = source(G, b, way); step = G['step']; own = So['own']; r0, r1, c0, c1 = _box(own); o = own[r0:r1, c0:c1]; Fr = own_frame(G, b, way) if own_spine else None
    ys, xs = np.nonzero(o); P = (G['x0'] + (c0 + xs) * step) + 1j * (G['y0'] - (r0 + ys) * step)
    if Fr is None: rel = P - So['M']; sec = _sector(So, np.where(rel == 0, 1e-12, rel)); vE = {e: So['E'][e] - So['M'] for e in (1, 0)}; vR = {d: So['R'][d] - So['M'] for d in (1, -1)}
    else: rel = to_own(G, b, P) - Fr['M']; sec = np.searchsorted(Fr['cuts'], (np.angle(np.where(rel == 0, 1e-12, rel)) - Fr['a1']) % (2 * math.pi), side='right'); vE = Fr['E']; vR = Fr['R']
    prof = {}
    for side in (1, -1):
        be = np.zeros(2 * BINS + 1)
        for s_, (end, sd) in enumerate(So['secs']):
            if sd != side or not (sec == s_).any(): continue
            eE = vE[end]; eR = vR[side]; det = (np.conj(eE) * eR).imag; r = rel[sec == s_]
            a_ = (np.conj(r) * eR).imag / det * (1.0 if end else -1.0); b_ = (np.conj(eE) * r).imag / det        # the far end: al > 0, as the left end of a chord
            np.maximum.at(be, np.clip(np.round((a_ + 1.0) * BINS).astype(np.int64), 0, 2 * BINS), b_)
        be = ndi.gaussian_filter1d(ndi.maximum_filter1d(be, 3), 1.0, mode='nearest'); be[0] = be[-1] = 0.0; prof[side] = be
    Bd[key] = (np.linspace(-1.0, 1.0, 2 * BINS + 1), prof); return Bd[key]


def loft(G, b, way=WAY):
    """how high the skin of body b stands over each of its places when it is raised to the lines of all its pairs
    -> None, or (the height above the plate, the depth below it: grids like the flat fractal's, 0 where the body is
    not). Over the place that lies on the chord between two partner points of the edge, at the share al of the way
    from the chord's middle to its end, the skin stands as high as the rim's copy would in a line put there: the
    height the pair's vertical bulbs would have, times the rim's height be(al) in its quarter (see SECTOR)."""
    Bd = G['bodies'][b]; key = '_loft%d' % way
    if key in Bd: return Bd[key]
    Bd[key] = None; So = source(G, b, way); K = W.pairs(G, b)
    if So is None or K is None: return None
    step = G['step']; own = So['own']; r0, r1, c0, c1 = _box(own); sub = (slice(r0, r1), slice(c0, c1)); o = own[sub]; shape = o.shape
    # 1. every place of the body: on which chord it lies (x: the chord's number, as wish.pairs counts the partner
    #    points from the root end) and where on it (lam: 0 its middle, 1 the left end, -1 the right end)
    n = len(K['x']) - 1; nx = int(CHORD_FINE * max(shape)); nl = int(CHORD_FINE * max(shape)) | 1
    xf = np.linspace(0.0, float(n), nx); zl = W._cinterp(xf, K['x'], K['zl']); zr = W._cinterp(xf, K['x'], K['zr'])
    lam = np.linspace(-CHORD_PAST, CHORD_PAST, nl); lam = lam[np.argsort(-np.abs(lam), kind='stable')]            # what lies nearer to a chord's middle is written last, and stays
    X = np.full(shape, np.nan, np.float32); Lm = np.zeros(shape, np.float32)
    for j in range(0, nl, 64):
        l_ = lam[j:j + 64]; P = 0.5 * (zl + zr)[None, :] + l_[:, None] * (0.5 * (zl - zr))[None, :]
        ix = np.round((P.real - G['x0']) / step).astype(np.int64) - c0; iy = np.round((G['y0'] - P.imag) / step).astype(np.int64) - r0
        ok = (ix >= 0) & (ix < shape[1]) & (iy >= 0) & (iy < shape[0])
        X[iy[ok], ix[ok]] = np.broadcast_to(xf[None, :], P.shape)[ok]; Lm[iy[ok], ix[ok]] = np.broadcast_to(l_[:, None], P.shape)[ok]
    miss = np.isnan(X)
    if miss.any():
        idx = ndi.distance_transform_edt(miss, return_distances=False, return_indices=True); X = X[idx[0], idx[1]]; Lm = Lm[idx[0], idx[1]]
    # 2. how far the body reaches along each chord, past its ends where the edge bulges between two pinch points
    nb = 8 * n + 1; i = np.clip(np.round(X[o] / n * (nb - 1)).astype(np.int64), 0, nb - 1); hi = np.ones(nb); lo = np.ones(nb)
    np.maximum.at(hi, i, Lm[o]); np.maximum.at(lo, i, -Lm[o])
    hi = ndi.gaussian_filter1d(ndi.maximum_filter1d(hi, 3), 1.0, mode='nearest'); lo = ndi.gaussian_filter1d(ndi.maximum_filter1d(lo, 3), 1.0, mode='nearest')
    xb = np.linspace(0.0, float(n), nb); reach = np.where(Lm >= 0, np.interp(X, xb, hi), np.interp(X, xb, lo)); al = np.clip(Lm / np.maximum(reach, 1e-9), -1.0, 1.0)
    # 3. the rim's height in each quarter: of the body's own places, by the same two numbers al and be (see SECTOR)
    ab, prof = profile(G, b, way)
    # 4. as high as a pair's vertical bulbs would stand there
    high = np.interp(X, K['x'], K['wm']) * np.interp(X, xb, 0.5 * (hi + lo)); up = float(Bd['up'])
    over = np.zeros(G['inside'].shape, np.float32); under = np.zeros(G['inside'].shape, np.float32)
    wt = ndi.gaussian_filter(o.astype(np.float32), LOFT_EVEN)                  # evened out over the body's own places: the chords' numbers are known place by place only
    for grid, side in ((over, 1 if up > 0 else -1), (under, -1 if up > 0 else 1)):
        g = np.where(o, high * np.interp(al, ab, prof[side]), 0.0).astype(np.float32)
        grid[sub] = np.where(o, ndi.gaussian_filter(g, LOFT_EVEN) / np.maximum(wt, 1e-6), 0.0)
    Bd[key] = (over, under); return Bd[key]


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
    n = len(K['x']) - 1; nx = int(LOFT_FINE * max(shape)); up = float(Bd['up']); bent = own_frame(G, b, way) is not None; ab, prof = profile(G, b, way, bent)
    xx = np.linspace(0.0, 0.5 * n, nx)[:, None]; al = np.linspace(-1.0, 1.0, nx | 1)[None, :]; be = {d: np.interp(al, ab, prof[d]) for d in (1, -1)}

    def spined(p): return to_own(G, b, np.ravel(p)).reshape(p.shape) if bent else p          # as the copies are laid: by the body's own spine (where_own)

    def back(u): return from_own(G, b, u) if bent else u

    def edge(x, left): return W._cinterp(x, K['x'], K['zl'] if left else K['zr'])

    def first(p): q, h = _in_first(G, b, np.ravel(p), way); return spined(q.reshape(p.shape)), h.reshape(p.shape)

    def over_spine(x):                                                      # where a pair hanging at the chord x would have its vertical bulbs: over which place of the spine, and how high
        return spined(W._over(Bd, np.interp(np.ravel(x), K['x'], K['cc']))[0].reshape(x.shape)), np.interp(x, K['x'], K['wm'])
    out = {'x': Lx}
    for fam in ('y', 'z'):
        over = np.full(shape, -1.0, np.float32); under = np.full(shape, -1.0, np.float32)
        for half in (1, -1):
            if fam == 'y':                                                  # upright along the spine, on the side `half` of it
                e0 = spined(edge(xx, half > 0)); e1 = spined(edge(n - xx, half > 0)); z0 = z1 = np.zeros(xx.shape)
                S = {1: first(edge(0.5 * n + half * xx, True)), -1: first(edge(0.5 * n + half * xx, False))}
            else:                                                           # level, above (half 1) or below the plate
                (e0, z0), (e1, z1) = over_spine(xx), over_spine(n - xx); z0 = half * up * z0; z1 = half * up * z1
                S = {1: first(edge(n - xx, half * up > 0)), -1: first(edge(xx, half * up > 0))}
            p0 = 0.5 * (e0 + e1); zm = 0.5 * (z0 + z1)
            for d in (1, -1):
                _fill(G, box, back(p0 + al * 0.5 * (e1 - e0) + be[d] * (S[d][0] - p0)), zm + al * 0.5 * (z1 - z0) + be[d] * (S[d][1] - zm), over, under)
        wt = ndi.gaussian_filter(o.astype(np.float32), LOFT_EVEN); got = []
        for i, grid in enumerate((over, under)):
            miss = grid < 0
            if miss.all(): got.append(Lx[i]); continue
            if miss.any():                                                  # a few places between the outlines: as the nearest; a part none came over: as the lines across the spine have it
                dist, idx = ndi.distance_transform_edt(miss, return_indices=True); grid = np.where(dist > LOFT_GAP, Lx[i][sub], grid[idx[0], idx[1]])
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
        return P, (1.0 - r) * h + r * np.where(h > 0, o, np.where(h < 0, -u, 0.0))
    Sc.graft(b, None, fn, ('loft', int(b), way) + (('across',) if across else ()), 1.0, part=(So['own'], _box(So['own'])), phase=r)
