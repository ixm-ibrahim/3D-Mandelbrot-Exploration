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

The wish of slide 2: THE SKIN BETWEEN. Every flat bulb B has a partner on the other side of the spine and each of the
two has its vertical bulb, so the same cut can be made through every such PAIR, and the same line is put into it,
fitted to its four roots: a smaller copy of the rim for a smaller pair. Then the skin itself is raised to the lines
(LOFT): over every place of the bulb it stands as high as the rim's copy would, were a pair hanging just there. So
every cut across the spine is the bulb's own shape, as wide as the bulb is there.

    a PAIR     two side bulbs of the body (COLUMNS) that hang at partner points of its edge (wish.pairs), one on
               either side, with the vertical bulbs approach 3 makes of them
    a SECTOR   one of the four quarters the body is cut into about its middle M: (the end of the spine it reaches
               to, the side it lies on). A place of the body is M + al (E - M) + be (R - M): E the end, R the root
               of the bulb over (under) the middle; al and be say where it lies in the quarter
    the COPY   of that place for a pair: P0 + al (the flat root - P0) + be (the vertical root - P0), P0 the middle
               between the pair's two flat roots; and what the solid is thick there, across the triangle

    import skin
    for pair in skin.pairs_of(G, b): skin.put(Sc, b, pair)       # the lines of body b, into the Scene Sc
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
    tables = np.array([now @ ((1.0 - w) * np.eye(3) + w * (whole.T @ L)) for L in Ft['maps']]); P1 = M + w * (Ft['P0'] - M); sec_of = So['sec_of']

    def fn(P, h, labs):
        P = np.asarray(P, complex); rel = P - M; sec = sec_of[np.asarray(labs)] if labs is not None else np.full(P.shape, -1)
        free = sec < 0
        if free.any(): sec = np.where(free, _sector(So, np.where(rel == 0, 1e-12, rel)), sec)
        h = np.broadcast_to(np.asarray(h, float), P.shape)
        if thick != 1.0 and labs is not None: h = np.where(np.asarray(labs) == b, thick * h, h)
        X = np.stack([rel.real, rel.imag, h], axis=-1); Y = np.einsum('nij,nj->ni', tables[sec], X)
        return P1 + Y[:, 0] + 1j * Y[:, 1], Y[:, 2]
    return fn


def put(Sc, b, pair, a=1.0, turn=2.0, way=WAY, thick=1.0):
    """draws body b's rim, with the bulbs on it, as the line of the pair into the Scene Sc (turn, thick: see where)"""
    So = source(Sc.G, b, way)
    if So is None: return
    thick = min(1.0, max(0.0, float(thick)))
    Sc.graft(b, None, where(Sc.G, b, pair, way, turn, thick), ('line', int(b), pair[0]['q'], pair[1]['q'], way), a, part=So['part'], phase=turn + 8.0 * (1.0 - thick))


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
    ys, xs = np.nonzero(o); P = (G['x0'] + (c0 + xs) * step) + 1j * (G['y0'] - (r0 + ys) * step); rel = P - So['M']; sec = _sector(So, np.where(rel == 0, 1e-12, rel))
    prof = {}
    for side in (1, -1):
        be = np.zeros(2 * BINS + 1)
        for s_, (end, sd) in enumerate(So['secs']):
            if sd != side or not (sec == s_).any(): continue
            eE = So['E'][end] - So['M']; eR = So['R'][side] - So['M']; det = (np.conj(eE) * eR).imag; r = rel[sec == s_]
            a_ = (np.conj(r) * eR).imag / det * (1.0 if end else -1.0); b_ = (np.conj(eE) * r).imag / det        # the far end: al > 0, as the left end of a chord
            np.maximum.at(be, np.clip(np.round((a_ + 1.0) * BINS).astype(np.int64), 0, 2 * BINS), b_)
        be = ndi.gaussian_filter1d(ndi.maximum_filter1d(be, 3), 1.0, mode='nearest'); be[0] = be[-1] = 0.0; prof[side] = be
    ab = np.linspace(-1.0, 1.0, 2 * BINS + 1)
    # 4. as high as a pair's vertical bulbs would stand there
    high = np.interp(X, K['x'], K['wm']) * np.interp(X, xb, 0.5 * (hi + lo)); up = float(Bd['up'])
    over = np.zeros(G['inside'].shape, np.float32); under = np.zeros(G['inside'].shape, np.float32)
    wt = ndi.gaussian_filter(o.astype(np.float32), LOFT_EVEN)                  # evened out over the body's own places: the chords' numbers are known place by place only
    for grid, side in ((over, 1 if up > 0 else -1), (under, -1 if up > 0 else 1)):
        g = np.where(o, high * np.interp(al, ab, prof[side]), 0.0).astype(np.float32)
        grid[sub] = np.where(o, ndi.gaussian_filter(g, LOFT_EVEN) / np.maximum(wt, 1e-6), 0.0)
    Bd[key] = (over, under); return Bd[key]


def raise_skin(Sc, b, rise=1.0, way=WAY):
    """draws the skin of body b raised to its lines (loft) into the Scene Sc: the body's own places, as high as loft
    says. rise: how far it has risen, from the swollen body as it is (0) to the lines (1)"""
    G = Sc.G; Lf = loft(G, b, way); So = source(G, b, way)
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
    Sc.graft(b, None, fn, ('loft', int(b), way), 1.0, part=(So['own'], _box(So['own'])), phase=r)
