# -*- coding: utf-8 -*-
"""mid.py : how a bare triangle of a bulb's skin is filled with bulbs, by the manual approach: the wish of part D's
slides 1 and 2 (..\\dt: the techniques; ..\\dm: what each of them puts on the skin).

After part C the skin of a bulb lies in eight bare triangles, each between three lines of bulbs. Name the bulbs of
the flat edge by degrees (skin.py's head): 0 at an end of the spine, 90 over (under) its middle, 45 halfway. Then a
triangle has the corners

    1   the end of the spine: where the xy line and the xz line meet                    (a 0 bulb)
    2   the root of the xy bulb across from the spine's middle: xy line and yz line      (a 90 bulb)
    3   the root of the xz bulb over (under) the spine's middle: xz line and yz line     (a 90 bulb)

and its three sides are the xy line 1 - 2 (the flat edge: 0, 45, 90), the xz line 1 - 3 (the same bulbs upright:
0, 45, 90) and the yz line 2 - 3 (part C's slide 2: 90, 45, 90). A 45 bulb stands halfway along each side.

THE FLAT EDGE'S OWN WAY fills a LINE: between two bulbs that are next to each other stands the largest bulb
between them, halfway by the angle, and so on between each two.

    NEXT TO. Two bulbs of the edge are next to each other when no bulb as large as the smaller of them hangs between
        them: 0 and 90 are (the 45 bulb between them is smaller than both), 45 is next to 0 and to 90, 22.5 to 0 and
        to 45, 67.5 to 45 and to 90. (By the angle as a share of a quarter, lam: 0, 1, 1/2, 1/4, 3/4 ...: two are next
        to each other when they are 1 / 2 ** L apart, L the level of the smaller: the odd number its lam is over
        2 ** L. next_to.) The yz line joins bulbs that are next to each other: 90 and 45.

A TRIANGLE has no such way given. THE TECHNIQUES (TECHS; the menu of both slides): each is one move, made on the
triangle and then again on every piece the move leaves (a round):

    1  TO THE CORNERS    a bulb in the middle (4), joined to the three corners: three triangles
    2  TO THE SIDES      a bulb in the middle, joined to the largest bulb of each side: three four-sided pieces
                         (and then the middle of a piece to the largest bulb of each of its four sides)
    3  TO BOTH           the middle joined to the corners and to the largest bulbs of the sides: six triangles
    4  SPLIT IN FOUR     no bulb in the middle: the largest bulbs of the three sides are joined to each other:
                         four triangles
    5  A TRIANGLE IN THE MIDDLE   three bulbs in place of one (4, 5, 6): each between two corners and joined to
                         both, and the three joined to each other: seven triangles
    6  CIRCLES           the largest circle that fits between the three sides; then the largest in each gap it
                         leaves (between three of: a side, a circle); and so on

TWO RULES say what a technique puts on the skin. They are the same for all six:

    P  A POINT'S BULB. Of the bulbs smaller than every bulb the point's lines go to, the one that is next to the
       most of them (pick). When several are as good there is NO SINGLE ANSWER: the larger is taken (more places in
       the flat fractal), or, where a line cuts a corner off, the one towards that corner's bulb (lean).
    L  A LINE'S BULBS. The flat edge's stretch between the bulbs at its two ends, with every bulb that hangs on it,
       laid whole: as many times as large as the line is longer than the stretch is on the flat edge (both measured
       along their bends). (All of the triangle's own quarter of the bulb.) BETWEEN TWO BULBS OF ONE KIND the flat
       edge has no stretch: halfway along such a line stands the bulb rule P gives for the two, and each half is the
       stretch to it. The yz line is that: between two 90 bulbs a 45 bulb, and 45 to 90 on either side.
       THE LARGEST BULB OF A LINE is the largest that hangs on its stretch (between), where it stands on the line;
       of a line between two of a kind, the bulb halfway.

    HOW LARGE A POINT'S BULB IS: as the mean of its lines says (the root of their numbers' product). The lines need
        not agree: the slide tells the numbers. WHICH WAY IT FACES: a bulb of a line is flat along its line; a bulb
        that ends several lines is drawn flat along the first of them.
    THE CIRCLES lie on the skin itself: a circle is the skin's places as far as its radius from its middle
        (straight through space), it touches a side where the side comes as near its middle as that, and another
        circle where their middles are as far apart as both radii together. A circle's bulb stands on its middle. It
        is the one rule P gives for what the circle lies between: the bulb at the corner where two sides meet, and
        the bulb of every circle it touches. (A side alone says nothing, as the plate says nothing to the bulbs of
        the flat edge.) HOW LARGE: as rule L measures a line: how far the middle lies from each of those neighbours'
        places, over how long the flat edge is between the two bulbs (the mean of them). `fill` tells how many times
        as wide the circle then is as its bulb (span: how wide the bulb is on the flat edge, with all that hangs on
        it). The bulb faces away from corner 1.

What comes of it (counted; the slides tell it for the fractal that shows):

    1  the bulb on 4 is to be next to 0, 90 and 90: a 45 bulb is, and no other. The three lines agree on its size
       on the Basilica and the Rabbit (sizes, fit: 1.20, 1.20 and 1.20 times as large; 1.14, 1.26, 1.20). The round
       after: between 90, 90 and 45 a 67.5 bulb; between 0, 90 and 45 a 22.5 bulb or a 67.5 bulb, each next to two
       of the three: no single answer.
    2  the bulb on 4 is to be next to 45, 45 and 45: a 22.5 bulb and a 67.5 bulb both are: no single answer.
    3  next to 0, 90, 90, 45, 45 and 45: no bulb is next to all six; a 67.5 bulb is next to five.
    4  every joining line runs between two 45 bulbs: halfway a 22.5 bulb (the line that cuts corner 1 off) or a
       67.5 bulb (the two that cut the 90 corners off).
    5  the bulbs 4, 5 and 6 are each next to two corners: three 45 bulbs, the 45 bulbs of the three sides again,
       one row in.
    6  the first circle lies between the three corners: a 45 bulb, as in 1. Every later circle lies between two
       bulbs that are next to each other (a corner's and a circle's, or two circles'): the bulb between them, one
       answer everywhere (22.5 and 67.5; then 11.25, 33.75, 56.25, 78.75). But the flat edge's bulbs do not touch
       each other: the circles are several times as wide as the bulbs that stand in them, and stay nearly empty.

(WHERE A BULB FITS, fit: the place of the triangle where the numbers of the three lines from the corners differ
least. A 45 bulb fits on the middle; a 22.5 bulb a quarter of the way from corner 1; a 67.5 bulb nowhere. On the
Twisted fractal the triangles are lopsided, their own three sides are not laid at one size, and a 45 bulb's three
numbers differ on the middle by up to a factor of 1.9.)

THE SKIN the lines run on passes through the triangle's three sides as they are (the Twisted fractal's yz line
overhangs the flat body's outline: no skin that is a height over the plate passes through it). A LINE ACROSS THE
SPINE joins the edge's point at an angle to the place over the spine where the xz bulbs of that angle stand
(skin.py: the lines across the spine). The yz line is the one through the 90 bulbs. Every other one is the yz line
again, made as much smaller as its two ends lie nearer each other, and rotated onto them: the skin is those lines,
from the yz line to the end of the spine (at). So every cut across the spine has the yz line's own shape, as the
skins of the other slides have, and the skin passes through the xy line, the xz line and the yz line. SMOOTH: the
three lines are fractal edges, full of small bends, and a skin of such lines is ridged all over. So away from its
sides the skin is made of each side's EVEN RUN (the even line through its places at every quarter of its way: its
0, 22.5, 45, 67.5 and 90 bulbs), and only within BAND of a side it takes up what that side is off its even run,
all of it on the side itself. A place of a
triangle has two counts (i, j), from 0 to N with i + j <= N (as fill.py counts them): corner 1 is (0, 0), 2 is
(N, 0), 3 is (0, N); (i + j) / N says which line across the spine, j / (i + j) how far along it from the xy line.
The middle 4 is (N / 3, N / 3). A line from a corner to a middle runs straight in the counts.
(The sides: the flat edge through its points at the KNOTS' angles, the places of the xz bulbs' roots (skin.crest),
the yz line through its rim's points at the same angles: each evened through those points.)

    import mid
    mid.put_skin(Sc, b)                      # the skin, into the Scene Sc
    mid.put(Sc, b, 1, bulbs=2, laid=1)       # technique 1: the bulbs of two rounds, the lines of one
    mid.net(G, b, 1, eighth, 2)              # the red lines of one triangle: [(plate places, heights, the round)]
"""
import os, sys, math
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wish as W
import skin

WAY = skin.WAY               # the approach the vertical bulbs are stood upright by (wish.WAYS)
N = 128                      # a triangle's sides are kept at N + 1 places; a place of it has counts from 0 to N
TECHS = (1, 2, 3, 4, 5, 6)   # the techniques (the head), as the slides' menu numbers them
ROUNDS = {1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 3}        # how many rounds of each are made with their bulbs (plan)
DRAWN = 3                    # ... and how many are drawn as lines and points alone (slide 1)
LEVELS = 5                   # a middle bulb is looked for among the bulbs down to this level (lam an odd number over 2 ** level)
PATH = 49                    # a line between two points of a triangle is kept at this many places
LEAST = 40                   # a bulb or a stretch with fewer places than this in the flat fractal is not made
EVEN = 4                     # the skin away from its sides follows each side's even run: through its places at every 1 / EVEN of its way
BAND = 0.15                  # ... and takes up a side's own bends within this share of the triangle from that side
SKIN_GRID = 72               # a triangle's skin is drawn from a square of this many grid places a side
SKIN_DEEP = 0.35             # ... as a shell: its inner side lies up to this share of the way towards the spine


# ------------------------------------------------------------------------------------------------ the bulbs of the edge, by degrees
def level(lam):
    """the level of the bulb at lam of a quarter: 0 for the two ends (0, 1), else L when lam is an odd number over
    2 ** L (None: none down to LEVELS + 3)"""
    lam = float(lam)
    if abs(lam) < 1e-9 or abs(lam - 1.0) < 1e-9: return 0
    for L in range(1, LEVELS + 4):
        x = lam * 2 ** L
        if abs(x - round(x)) < 1e-6 and int(round(x)) & 1: return L
    return None


def next_to(a, c):
    """whether the bulbs at lam a and lam c are next to each other (NEXT TO in the head)"""
    la, lc = level(a), level(c)
    return la is not None and lc is not None and abs(a - c) > 1e-9 and abs(abs(a - c) - 2.0 ** -max(la, lc)) < 1e-9


def degrees(lam):
    """the name of the bulb at lam: its degrees, as a word"""
    d = 90.0 * float(lam); return ('%.2f' % d).rstrip('0').rstrip('.')


def eighths(G, b, way=WAY):
    """the eight triangles of body b's skin: [(e, s, u)]: the end of the spine (1 far, 0 root), the side of the
    spine (1 left, -1 right), above the plate (1) or below it (-1)"""
    return [(e, s, u) for u in (1, -1) for e in (1, 0) for s in (1, -1)] if skin.top_pair(G, b, way) is not None else []


def _kept(G, b, name, way=WAY):
    return G['bodies'][b].setdefault('_mid_%s%d' % (name, way), {})


def rows(G, b, way=WAY):
    """the side bulbs of body b for this file (skin.source's 'kids', by their rows) -> {'lam': where each hangs (-1:
    at the root of a 90 bulb, with it: skin.ROOT_NEAR), 'quarter', 'places': how many places of the flat fractal each
    has with all that hangs on it, 'kid': for every place of the flat fractal's grid the row it belongs to (-1: none)}"""
    K = _kept(G, b, 'rows', way)
    if not K:
        So = skin.source(G, b, way); Kd = So['kids']; kid = np.where(G['inside'], So['kid'][G['full']], -1); at = Kd['at']
        lam = np.where(np.minimum(np.abs(at - So['R'][1]), np.abs(at - So['R'][-1])) <= skin.ROOT_NEAR * So['half'], -1.0, Kd['lam'])
        K.update({'lam': lam, 'quarter': Kd['quarter'], 'places': np.bincount(kid[kid >= 0], minlength=len(lam)), 'kid': kid})
    return K


def bulb_rows(G, b, qi, lam, way=WAY):
    """the rows of the bulbs that hang at lam of the quarter qi (several may hang at one point)"""
    R = rows(G, b, way); return np.nonzero((R['quarter'] == qi) & (np.abs(R['lam'] - lam) <= skin.HALF_NEAR))[0]


def stretch_rows(G, b, qi, la, lb, way=WAY):
    """the rows of the bulbs that hang on the stretch of the quarter qi between the bulbs at lam la and lam lb, those
    two not counted"""
    R = rows(G, b, way); lo, hi = min(la, lb), max(la, lb)
    lo = lo + skin.HALF_NEAR if level(lo) else lo; hi = hi - skin.HALF_NEAR if level(hi) else hi
    return np.nonzero((R['quarter'] == qi) & (R['lam'] > max(lo, 1e-9)) & (R['lam'] < hi))[0]


def between(la, lb):
    """the largest bulb that hangs between the bulbs at lam la and lam lb: the one of the lowest level (None: none
    down to LEVELS + 2)"""
    lo, hi = min(la, lb), max(la, lb)
    for L in range(1, LEVELS + 3):
        for m in range(1, 2 ** L, 2):
            if lo + 1e-9 < m / float(2 ** L) < hi - 1e-9: return m / float(2 ** L)
    return None


def pick(G, b, qi, labels, lean=None, way=WAY):
    """RULE P (the head): the bulb of a point whose lines go to the bulbs at the lams `labels` -> None, or {'lam',
    'next': how many of them it is next to, 'of': how many there are, 'ties': the other bulbs that are as good}.
    lean: of several as good, the one nearest this lam (else: the one with more places in the flat fractal)"""
    R = rows(G, b, way); labels = [float(l) for l in labels]; got = []
    if not labels or any(level(l) is None for l in labels): return None
    for L in range(max(level(l) for l in labels) + 1, LEVELS + 1):
        for m in range(1, 2 ** L, 2):
            y = m / float(2 ** L); n = sum(1 for l in labels if next_to(y, l))
            if n: got.append((n, -L, int(R['places'][bulb_rows(G, b, qi, y, way)].sum()), y))
    if not got: return None
    top = max(g[:2] for g in got); same = sorted((g for g in got if g[:2] == top), key=(lambda g: (-g[2], g[3])) if lean is None else (lambda g: (abs(g[3] - lean), -g[2])))
    return {'lam': same[0][3], 'next': top[0], 'of': len(labels), 'ties': [g[3] for g in same[1:]]}


# ------------------------------------------------------------------------------------------------ the skin through the three lines
def _even(P, n):
    """the points P (rows; evenly apart in what they are counted by) as an even line through them, at n + 1 places"""
    return CubicSpline(np.linspace(0.0, 1.0, len(P)), np.asarray(P, float), axis=0)(np.linspace(0.0, 1.0, n + 1))


def sides(G, b, eighth, way=WAY):
    """the three sides of the triangle (THE SKIN in the head), each N + 1 places of space (three numbers a place):
    'ES' the xy line from corner 1 to corner 2, 'ET' the xz line from 1 to 3, 'ST' the yz line from 2 to 3;
    'ES0', 'ET0', 'ST0': their even runs, 'dES', 'dET', 'dST': what each side is off its even run; 'C': the place of
    the spine under each place of 'ET0'; 'flat': how long the flat edge is from corner 1 to each place of 'ES' (the
    stretches' own measure)"""
    K = _kept(G, b, 'sides', way)
    if eighth not in K:
        e, s, u = eighth; Bd = G['bodies'][b]; So = skin.source(G, b, way); qi = skin.SECS.index((e, s)); r = np.arange(N + 1) / float(N)
        p = So['poly'][qi]; ES = _even(np.stack([p.real, p.imag, np.zeros(len(p))], axis=-1), N); ES[0] = [p[0].real, p[0].imag, 0.0]; ES[-1] = [p[-1].real, p[-1].imag, 0.0]
        Kp = W.pairs(G, b); n = float(len(Kp['x']) - 1); x = 0.5 * n * r if not e else n - 0.5 * n * r; cc = np.interp(x, Kp['x'], Kp['cc'])
        z = W._over(Bd, cc)[0]; ET = np.stack([z.real, z.imag, u * np.interp(cc, *skin.crest(G, b, way))], axis=-1)
        q, h = skin.yz_at(G, b, s, u, np.arange(skin.KNOTS + 1) / float(skin.KNOTS), way); ST = _even(np.stack([q.real, q.imag, h], axis=-1), N)
        # the three lines come from three counts: where two of them end they are made to meet (the xy bulb's root as the
        # flat edge has it, the xz bulb's as the yz line has it), each moved by the more the nearer that end
        ST = ST + (1.0 - r)[:, None] * (ES[-1] - ST[0]); ET = ET + r[:, None] * (ST[-1] - ET[-1]); ET[0] = ES[0]
        flat = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(ES, axis=0), axis=1))])
        K[eighth] = {'ES': ES, 'ET': ET, 'ST': ST, 'flat': flat, 'quarter': qi}
        for key in ('ES', 'ET', 'ST'):                                     # each side's even run (SMOOTH in the head) and what the side itself is off it
            K[eighth][key + '0'] = _even(K[eighth][key][::N // EVEN], N); K[eighth]['d' + key] = K[eighth][key] - K[eighth][key + '0']
        C = K[eighth]['ET0'].copy(); C[:, 2] = 0.0; K[eighth]['C'] = C
    return K[eighth]


def _at(Sd, x):
    """a side's place at the share x of its way (rows of three numbers)"""
    x = np.clip(np.asarray(x, float), 0.0, 1.0) * N; i = np.minimum(x.astype(np.int64), N - 1); t = (x - i)[..., None]
    return (1.0 - t) * Sd[i] + t * Sd[i + 1]


def _near(x):
    """how much of a side's own bends the skin has at the share x of the way from that side: all of them on it (1),
    none from BAND on"""
    t = np.clip(np.asarray(x, float) / BAND, 0.0, 1.0); return 1.0 - t * t * (3.0 - 2.0 * t)


def _frame(pE, pT, c):
    """a line across the spine from pE (on the xy line) to pT (on the xz line), c the spine's place under pT -> (how
    long it is straight, its three directions: along it, out of the bulb, across both)"""
    d = pT - pE; ln = np.linalg.norm(d, axis=-1); f1 = d / np.maximum(ln, 1e-12)[..., None]; o = 0.5 * (pE + pT) - c
    f2 = o - np.sum(o * f1, axis=-1)[..., None] * f1; f2 = f2 / np.maximum(np.linalg.norm(f2, axis=-1), 1e-12)[..., None]
    return ln, f1, f2, np.cross(f1, f2)


def at(G, b, eighth, i, j, way=WAY):
    """the place of the skin with the counts (i, j) (THE SKIN in the head; arrays) -> three numbers each"""
    Sd = sides(G, b, eighth, way); i = np.asarray(i, float); j = np.asarray(j, float); shape = np.broadcast(i, j).shape
    i = np.clip(np.ravel(np.broadcast_to(i, shape)), 0.0, N); j = np.clip(np.ravel(np.broadcast_to(j, shape)), 0.0, N - i)
    r = (i + j) / N; a = j / np.maximum(i + j, 1e-9); pE = _at(Sd['ES0'], r); pT = _at(Sd['ET0'], r); c = _at(Sd['C'], r)
    S = Sd['ES0'][-1]; l1, e1, e2, e3 = _frame(S[None, :], Sd['ET0'][-1][None, :], Sd['C'][-1][None, :]); w = _at(Sd['ST0'], a) - S
    ln, f1, f2, f3 = _frame(pE, pT, c)
    X = pE + (ln / l1)[:, None] * (np.sum(w * e1, axis=-1)[:, None] * f1 + np.sum(w * e2, axis=-1)[:, None] * f2 + np.sum(w * e3, axis=-1)[:, None] * f3)
    X = X + _near(a)[:, None] * _at(Sd['dES'], r) + _near(1.0 - a)[:, None] * _at(Sd['dET'], r) + _near(1.0 - r)[:, None] * _at(Sd['dST'], a)       # near a side: the side itself
    return X.reshape(shape + (3,))


def normal(G, b, eighth, i, j, way=WAY, d=1.0):
    """the direction straight out of the skin at the counts (i, j) (arrays): three numbers each, length 1"""
    Sd = sides(G, b, eighth, way); i = np.asarray(i, float); j = np.asarray(j, float); shape = np.broadcast(i, j).shape
    i = np.clip(np.ravel(np.broadcast_to(i, shape)), 0.0, N); j = np.clip(np.ravel(np.broadcast_to(j, shape)), 0.0, N - i)
    i0 = np.clip(i, d, N - 2.0 * d); j0 = np.clip(j, d, np.maximum(N - i0 - d, d))          # (asked a little inside the triangle: at a corner the counts tell no direction)
    A = at(G, b, eighth, i0 + d, j0 - d, way) - at(G, b, eighth, i0 - d, j0 + d, way); Bv = at(G, b, eighth, i0 + d, j0, way) - at(G, b, eighth, i0 - d, j0, way)
    Nm = np.cross(A, Bv); Nm = Nm / np.maximum(np.linalg.norm(Nm, axis=-1), 1e-12)[:, None]; out = at(G, b, eighth, i0, j0, way) - _at(Sd['C'], (i0 + j0) / N)
    return (Nm * np.where(np.sum(Nm * out, axis=-1) < 0, -1.0, 1.0)[:, None]).reshape(shape + (3,))


def put_skin(Sc, b, way=WAY):
    """draws the skin of body b into the Scene Sc: each of its eight triangles a shell of its own, drawn from a
    square of the grid's places (wish.Scene.graft, anywhere): across the square the lines across the spine, from the
    xy line to the xz line; up the square from the end of the spine to the yz line. Its outer side is the skin."""
    G = Sc.G; So = skin.source(G, b, way); step = G['step']; n = SKIN_GRID; shape = G['inside'].shape
    r0 = int(np.clip(round((G['y0'] - So['M'].imag) / step) - n // 2, 4, shape[0] - n - 5)); c0 = int(np.clip(round((So['M'].real - G['x0']) / step) - n // 2, 4, shape[1] - n - 5))
    m = np.zeros(shape, bool); m[r0:r0 + n + 1, c0:c0 + n + 1] = True; part = (m, skin._box(m))
    for eighth in eighths(G, b, way):
        Sd = sides(G, b, eighth, way); mid_ = at(G, b, eighth, N / 3.0, N / 3.0, way); out = normal(G, b, eighth, N / 3.0, N / 3.0, way)
        da = at(G, b, eighth, N / 3.0 - 1.0, N / 3.0 + 1.0, way) - mid_; dr = at(G, b, eighth, N / 3.0 + 0.5, N / 3.0 + 0.5, way) - mid_
        flip = float(np.dot(np.cross(da, dr), out)) < 0                      # the square's own up (its heights) is to be the skin's outside
        long = max(float(np.linalg.norm(np.diff(Sd[key], axis=0), axis=1).sum()) for key in ('ES', 'ET', 'ST'))

        def fn(P, h, labs, eighth=eighth, Sd=Sd, flip=flip):
            P, h, labs, shp = skin._row(P, h, labs); a = np.clip((P.real - (G['x0'] + c0 * step)) / (n * step), 0.0, 1.0); r = np.clip((P.imag - (G['y0'] - (r0 + n) * step)) / (n * step), 0.0, 1.0)
            if flip: a = 1.0 - a
            X = at(G, b, eighth, N * r * (1.0 - a), N * r * a, way)
            if float(np.sum(h)) < 0: c = _at(Sd['C'], r); X = c + (1.0 - SKIN_DEEP * np.sin(math.pi * a) * np.sin(math.pi * r))[:, None] * (X - c)      # the shell's inner side
            return (X[:, 0] + 1j * X[:, 1]).reshape(shp), X[:, 2].reshape(shp)
        Sc.graft(b, None, fn, ('mid', 'skin', int(b), eighth, way), 1.0, part=part, size=long / (n * step), anywhere=True)


# ------------------------------------------------------------------------------------------------ the techniques: points, lines, pieces
def _path(G, b, eighth, c0, c1, way=WAY):
    """the line from the counts c0 to the counts c1, straight in the counts -> (the counts at PATH places, their
    places of space, how far along the line each lies: 0 ... its length)"""
    t = np.linspace(0.0, 1.0, PATH); cnt = np.stack([c0[0] + t * (c1[0] - c0[0]), c0[1] + t * (c1[1] - c0[1])], axis=-1); X = at(G, b, eighth, cnt[:, 0], cnt[:, 1], way)
    return cnt, X, np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))])


def _long(X): return float(np.linalg.norm(np.diff(X, axis=0), axis=1).sum())


def span(G, b, rs, way=WAY):
    """how wide the side bulbs of the rows rs are together, along the edge they hang on (all that hangs on them
    counted)"""
    So = skin.source(G, b, way); Kd = So['kids']; R = rows(G, b, way); rs = np.asarray(rs, np.int64); a = int(rs[int(np.argmax(R['places'][rs]))])
    iy, ix = np.nonzero(np.isin(R['kid'], rs)); u = ((G['x0'] + ix * G['step'] + 1j * (G['y0'] - iy * G['step']) - Kd['at'][a]) * np.conj(Kd['ts'][a])).real
    return float(u.max() - u.min()) if len(u) else 0.0


class _Work(object):
    """one triangle while a technique is made on it. A POINT: {'c': its counts, 'lam': its bulb (None: none)}.
    A LINE: {'A', 'B': its two points, 'la', 'lb': the bulbs its stretch runs between, 'cnt', 'X', 'far' (_path),
    's': how many times as large its stretch is laid (None: a bare line), 'round', 't': where a bulb of its stretch
    stands on it (lam -> the share of its way in the counts), 'mid': its largest bulb (a point), 'halves': the two
    lines from its ends to that}. A PIECE: (its corners in order, its sides: side k joins corner k and the next).
    What is to be put on the skin gathers in `items` (plan), the lines to draw in `net`, the points in `dots`:
    (place, the round, the bulb's lam or None, what it is: 'corner', 'side' (the largest bulb of a side, when a move
    first asks for it), 'point' (a point a move makes), 'half' (the bulb halfway on a line between two of a kind))."""

    def __init__(self, G, b, eighth, way=WAY):
        self.G = G; self.b = b; self.e8 = eighth; self.way = way; self.Sd = sides(G, b, eighth, way); self.qi = self.Sd['quarter']
        self.ag = np.arange(N + 1) / float(N); self.u = np.linspace(0.0, 1.0, PATH); self.items = []; self.kept = {}; self.net = []; self.dots = []; self.pieces = 0

    def flat(self, lam): return float(np.interp(lam, self.ag, self.Sd['flat']))            # how far along the flat edge the bulb at lam hangs

    def point(self, c, lam=None): return {'c': (float(c[0]), float(c[1])), 'lam': lam}

    def space(self, c): return at(self.G, self.b, self.e8, c[0], c[1], self.way)

    def given(self, A, B, la, lb, s, t=None, rd=0):
        """a line that is there already: a side of the first triangle, or a part of a line"""
        cnt, X, far = _path(self.G, self.b, self.e8, A['c'], B['c'], self.way); even = la is not None and lb is not None and abs(la - lb) > 1e-9
        return {'A': A, 'B': B, 'la': la, 'lb': lb, 'cnt': cnt, 'X': X, 'far': far, 's': s, 'round': rd, 't': t or ((lambda lam: (lam - la) / (lb - la)) if even else None), 'mid': None, 'halves': None}

    def mid(self, Ln, rd=None):
        """the largest bulb of a line: its point (without a bulb: the middle of a bare line). rd: the round that
        asks for it (the point is then among the points to draw)"""
        if Ln['mid'] is None:
            la, lb, t = Ln['la'], Ln['lb'], Ln['t']; m = between(la, lb) if t else None; u = float(np.clip(t(m), 0.02, 0.98)) if m is not None else 0.5
            M = self.point((Ln['A']['c'][0] + u * (Ln['B']['c'][0] - Ln['A']['c'][0]), Ln['A']['c'][1] + u * (Ln['B']['c'][1] - Ln['A']['c'][1])), m)
            if m is None: Ln['halves'] = (self.given(Ln['A'], M, None, None, None, rd=Ln['round']), self.given(M, Ln['B'], None, None, None, rd=Ln['round']))
            else: Ln['halves'] = (self.given(Ln['A'], M, la, m, Ln['s'], lambda lam: t(lam) / u, Ln['round']), self.given(M, Ln['B'], m, lb, Ln['s'], lambda lam: (t(lam) - u) / (1.0 - u), Ln['round']))
            Ln['mid'] = M
        if rd is not None and not Ln.get('asked'): Ln['asked'] = True; self.dots.append((self.space(Ln['mid']['c']), rd, Ln['mid']['lam'], 'side'))
        return Ln['mid']

    def half(self, Ln, P):
        """the part of a line between its end P and its largest bulb"""
        self.mid(Ln); return Ln['halves'][0 if Ln['A'] is P else 1]

    def line(self, A, B, rd, lean=None):
        """a new line from the point A to the point B, with what RULE L puts on it (the head)"""
        for key in ((id(A), id(B)), (id(B), id(A))):
            if key in self.kept: return self.kept[key]
        G, b = self.G, self.b; la, lb = A['lam'], B['lam']; cnt, X, far = _path(G, b, self.e8, A['c'], B['c'], self.way)
        Ln = {'A': A, 'B': B, 'la': la, 'lb': lb, 'cnt': cnt, 'X': X, 'far': far, 's': None, 'round': rd, 't': None, 'mid': None, 'halves': None}; self.kept[(id(A), id(B))] = Ln
        got = pick(G, b, self.qi, [la, lb], lean, self.way) if la is not None and lb is not None and abs(la - lb) <= 1e-9 else None
        if la is None or lb is None or (abs(la - lb) <= 1e-9 and got is None): self.net.append((X, rd)); return Ln                 # a bare line
        if got is None:                                                    # the flat edge's stretch between the two bulbs
            fl = abs(self.flat(la) - self.flat(lb)); s = float(far[-1]) / max(fl, 1e-9); u = self.u; flat = self.flat
            Ln['s'] = s; Ln['t'] = lambda lam: float(np.interp(abs(flat(lam) - flat(la)) / max(fl, 1e-9) * far[-1], far, u)); self.net.append((X, rd))
            self.items.append({'kind': 'line', 'eighth': self.e8, 'round': rd, 'la': la, 'lb': lb, 'cnt': cnt, 'X': X, 'far': far, 'flat': fl, 's': s, 'rows': stretch_rows(G, b, self.qi, la, lb, self.way)})
        else:                                                              # two bulbs of one kind: a bulb halfway, and the stretch to it on either side
            uh = float(np.interp(0.5 * far[-1], far, self.u)); M = self.point((A['c'][0] + uh * (B['c'][0] - A['c'][0]), A['c'][1] + uh * (B['c'][1] - A['c'][1])), got['lam'])
            h0 = self.line(A, M, rd); h1 = self.line(M, B, rd); Ln['mid'] = M; Ln['halves'] = (h0, h1); Ln['s'] = math.sqrt(h0['s'] * h1['s']); self.node(M, [h0, h1], rd, got, [la, lb], True)
        return Ln

    def spot(self, c, labels, lean=None):
        """a new point at the counts c, with the bulb RULE P gives it -> (the point, what pick says of it)"""
        got = pick(self.G, self.b, self.qi, labels, lean, self.way) if all(l is not None for l in labels) else None
        return self.point(c, got['lam'] if got else None), got

    def node(self, C, lines, rd, got, labels, on=False, sizes=None, A=None, more=None):
        """the bulb on the point C, which ends the lines `lines` (on: it stands on a line, halfway). sizes: what says
        how large it is, in place of the lines; A: the direction it is flat along; more: what else its entry holds"""
        V = self.space(C['c']); self.dots.append((V, rd, C['lam'], 'half' if on else 'point')); ok = [l for l in lines if l['s']]
        if C['lam'] is None or got is None or not (ok or sizes): return
        Nm = normal(self.G, self.b, self.e8, C['c'][0], C['c'][1], self.way)
        if A is None:                                                      # flat along its first line, the way the flat edge runs there (as the angle grows)
            Ln = ([l for l in ok if l['t']] or ok)[0]; X = Ln['X']; other = Ln['A'] if Ln['B'] is C else Ln['B']
            A = ((X[-1] - X[-3]) if Ln['B'] is C else (X[0] - X[2])) * (-1.0 if other['lam'] is not None and other['lam'] > C['lam'] else 1.0)
        A = A - np.dot(A, Nm) * Nm; A = A / max(float(np.linalg.norm(A)), 1e-12); sz = [float(x) for x in sizes] if sizes else [float(l['s']) for l in ok]
        self.items.append({'kind': 'bulb', 'eighth': self.e8, 'round': rd, 'lam': C['lam'], 'next': got['next'], 'of': got['of'], 'ties': got['ties'], 'labels': list(labels), 'on': on, 'at': C['c'], 'V': V, 'N': Nm, 'A': A,
                           'f': float(np.prod(sz) ** (1.0 / len(sz))), 'sizes': sz, 'rows': bulb_rows(self.G, self.b, self.qi, C['lam'], self.way)})
        if more: self.items[-1].update(more)

    def centre(self, P): return (sum(p['c'][0] for p in P) / float(len(P)), sum(p['c'][1] for p in P) / float(len(P)))

    # ---- the moves: each takes a piece and gives the pieces it leaves
    def corners(self, pc, rd):
        P, S = pc; n = len(P); lab = [p['lam'] for p in P]; C, got = self.spot(self.centre(P), lab); L = [self.line(p, C, rd) for p in P]; self.node(C, L, rd, got, lab)
        return [([P[k], P[(k + 1) % n], C], [S[k], L[(k + 1) % n], L[k]]) for k in range(n)]

    def to_sides(self, pc, rd):
        P, S = pc; n = len(P); M = [self.mid(s, rd) for s in S]; lab = [m['lam'] for m in M]; C, got = self.spot(self.centre(P), lab); L = [self.line(m, C, rd) for m in M]; self.node(C, L, rd, got, lab)
        return [([P[k], M[k], C, M[k - 1]], [self.half(S[k], P[k]), L[k], L[k - 1], self.half(S[k - 1], P[k])]) for k in range(n)]

    def to_both(self, pc, rd):
        P, S = pc; n = len(P); M = [self.mid(s, rd) for s in S]; lab = [p['lam'] for p in P] + [m['lam'] for m in M]; C, got = self.spot(self.centre(P), lab)
        LP = [self.line(p, C, rd) for p in P]; LM = [self.line(m, C, rd) for m in M]; self.node(C, LP + LM, rd, got, lab); out = []
        for k in range(n):
            k1 = (k + 1) % n; out.append(([P[k], M[k], C], [self.half(S[k], P[k]), LM[k], LP[k]])); out.append(([M[k], P[k1], C], [self.half(S[k], P[k1]), LP[k1], LM[k]]))
        return out

    def in_four(self, pc, rd):
        P, S = pc; M = [self.mid(s, rd) for s in S]; J = [self.line(M[k], M[k - 1], rd, P[k]['lam']) for k in range(3)]        # J[k] cuts corner k off
        return [([P[k], M[k], M[k - 1]], [self.half(S[k], P[k]), J[k], self.half(S[k - 1], P[k])]) for k in range(3)] + [([M[0], M[1], M[2]], [J[1], J[2], J[0]])]

    def inner(self, pc, rd):
        P, S = pc; g = self.centre(P); Q = []; got = []
        for k in range(3):
            a, c = P[k], P[(k + 1) % 3]; q, gt = self.spot(((a['c'][0] + c['c'][0] + g[0]) / 3.0, (a['c'][1] + c['c'][1] + g[1]) / 3.0), [a['lam'], c['lam']], P[(k + 2) % 3]['lam']); Q.append(q); got.append(gt)
        A = [self.line(P[k], Q[k], rd) for k in range(3)]; Bq = [self.line(Q[k], P[(k + 1) % 3], rd) for k in range(3)]
        for k in range(3): self.node(Q[k], [A[k], Bq[k]], rd, got[k], [P[k]['lam'], P[(k + 1) % 3]['lam']])
        I = [self.line(Q[k], Q[(k + 1) % 3], rd, P[(k + 1) % 3]['lam']) for k in range(3)]; out = [([Q[0], Q[1], Q[2]], [I[0], I[1], I[2]])]
        for k in range(3):
            k1 = (k + 1) % 3; out.append(([P[k], P[k1], Q[k]], [S[k], Bq[k], A[k]])); out.append(([P[k1], Q[k1], Q[k]], [A[k1], I[k], Bq[k]]))
        return out

    def circles(self, rounds):
        """technique 6 (THE CIRCLES in the head). What a circle lies between: a side {'kind': 'L', 'k': which (side k
        joins corner k and the next), 'ends'} or a circle {'kind': 'C', 'c' (its middle's counts), 'X' (its middle's
        place), 'r', 'lam' (its bulb)}"""
        G, b, way, Sd = self.G, self.b, self.way, self.Sd; side = [Sd['ES'], Sd['ST'], Sd['ET'][::-1]]; cs = [np.array(p['c']) for p in self.corner]
        unit = _long(Sd['ES']) / N; inside = lambda p: (p[..., 0] >= 0) & (p[..., 1] >= 0) & (p[..., 0] + p[..., 1] <= N)

        def space(c): c = np.asarray(c, float); return at(G, b, self.e8, c[..., 0], c[..., 1], way)

        def to_side(k, X):                                                 # from the place X to side k -> (how far, at which share of the side's way)
            P = side[k]; d = P[1:] - P[:-1]; t = np.clip(np.sum((X - P[:-1]) * d, axis=1) / np.maximum(np.sum(d * d, axis=1), 1e-18), 0.0, 1.0)
            dd = np.linalg.norm(P[:-1] + t[:, None] * d - X, axis=1); n = int(np.argmin(dd)); return float(dd[n]), (n + float(t[n])) / N

        def dist(e, X): return to_side(e['k'], X)[0] if e['kind'] == 'L' else float(np.linalg.norm(X - e['X'])) - e['r']

        def meet(e, f):                                                    # the counts of the place where two of a gap's three touch
            if e['kind'] == 'L' and f['kind'] == 'L': return cs[(set(e['ends']) & set(f['ends'])).pop()]
            if e['kind'] == 'C' and f['kind'] == 'C': return e['c'] + (f['c'] - e['c']) * e['r'] / (e['r'] + f['r'])
            if e['kind'] == 'C': e, f = f, e
            u = to_side(e['k'], f['X'])[1]; return cs[e['k']] + u * (cs[(e['k'] + 1) % 3] - cs[e['k']])

        def bulbs(els):                                                    # what a gap lies between: the corner where two sides meet, each circle -> [(its bulb, its place)]
            L = [e for e in els if e['kind'] == 'L']; cn = [(set(e['ends']) & set(f['ends'])).pop() for n, e in enumerate(L) for f in L[n + 1:]]
            return [(self.corner[n]['lam'], space(cs[n])) for n in cn] + [(e['lam'], e['X']) for e in els if e['kind'] == 'C']

        def ring(c, X, r):                                                 # the circle's own line: the skin's places as far as r from its middle
            w = np.linspace(0.0, 2.0 * math.pi, PATH); D = np.stack([np.cos(w), np.sin(w)], axis=-1); lo = np.zeros(PATH); hi = np.full(PATH, np.nan)
            for t in np.arange(1.0, 2.0 * N, 1.5):
                p = c + t * D; out = ~inside(p) | (np.linalg.norm(space(p) - X, axis=1) >= r); new = out & np.isnan(hi); hi[new] = t; lo[np.isnan(hi)] = t
                if not np.isnan(hi).any(): break
            hi = np.where(np.isnan(hi), lo, hi)
            for n in range(14):
                m = 0.5 * (lo + hi); p = c + m[:, None] * D; ok = inside(p) & (np.linalg.norm(space(p) - X, axis=1) < r); lo = np.where(ok, m, lo); hi = np.where(ok, hi, m)
            return space(c + lo[:, None] * D)

        gaps = [[{'kind': 'L', 'k': k, 'ends': (k, (k + 1) % 3)} for k in range(3)]]
        for rd in range(1, rounds + 1):
            nxt = []
            for els in gaps:
                V3 = [meet(els[0], els[1]), meet(els[1], els[2]), meet(els[0], els[2])]; best = None       # the gap lies about inside the triangle of the three places where its sides touch
                for i in range(1, 12):
                    for j in range(1, 12 - i):
                        p = (i * V3[0] + j * V3[1] + (12 - i - j) * V3[2]) / 12.0; X = space(p); m = min(dist(e, X) for e in els)
                        if best is None or m > best[0]: best = (m, p)
                if best[0] <= 0: continue

                def off(v): X = space(v[:2]); return [(dist(e, X) - v[2] * unit) / unit for e in els] + [1e3 * min(v[0], 0.0), 1e3 * min(v[1], 0.0), 1e3 * max(v[0] + v[1] - N, 0.0)]
                from scipy.optimize import least_squares             # (only the circles need it)
                sol = least_squares(off, [best[1][0], best[1][1], best[0] / unit], xtol=1e-12, ftol=1e-12)
                if sol.cost > 1e-4 or sol.x[2] * unit < 2e-4 * N * unit: continue
                c = np.array(sol.x[:2]); r = float(sol.x[2]) * unit; X = space(c); nb = bulbs(els); lab = [l for l, Xn in nb]; C, got = self.spot(c, lab); self.net.append((ring(c, X, r), rd))
                if got:                                                    # as large as the flat edge's stretches to its neighbours say
                    sz = [float(np.linalg.norm(X - Xn)) / max(abs(self.flat(C['lam']) - self.flat(l)), 1e-9) for l, Xn in nb]; rs = bulb_rows(G, b, self.qi, C['lam'], way)
                    wide = span(G, b, rs, way) if len(rs) else 0.0; f = float(np.prod(sz) ** (1.0 / len(sz)))
                    self.node(C, [], rd, got, lab, sizes=sz, A=X - space(0.98 * c), more={'fill': 2.0 * r / (wide * f) if wide > 0 else None})
                else: self.node(C, [], rd, got, lab)
                me = {'kind': 'C', 'c': c, 'X': X, 'r': r, 'lam': C['lam']}
                for i, j in ((0, 1), (1, 2), (0, 2)): nxt.append([els[i], els[j], me])
            gaps = nxt
            self.pieces = len(gaps)

    def run(self, tech, rounds):
        """makes `rounds` rounds of the technique on the triangle"""
        Sd = self.Sd; P1 = self.point((0.0, 0.0), 0.0); P2 = self.point((N, 0.0), 1.0); P3 = self.point((0.0, N), 1.0); M = self.point((N / 2.0, N / 2.0), 0.5)
        syz = 0.5 * _long(Sd['ST']) / max(self.flat(1.0) - self.flat(0.5), 1e-9); ES = self.given(P1, P2, 0.0, 1.0, 1.0); ET = self.given(P1, P3, 0.0, 1.0, _long(Sd['ET']) / max(self.flat(1.0), 1e-9))
        ST = self.given(P2, P3, 1.0, 1.0, syz); ST['mid'] = M; ST['halves'] = (self.given(P2, M, 1.0, 0.5, syz), self.given(M, P3, 0.5, 1.0, syz))
        self.corner = (P1, P2, P3); self.side = (ES, ST, ET); pieces = [([P1, P2, P3], [ES, ST, ET])]
        for p in (P1, P2, P3): self.dots.append((self.space(p['c']), 0, p['lam'], 'corner'))
        for s in (ES, ST, ET): self.mid(s, 0)
        if tech == 6: self.circles(rounds); return self
        move = {1: self.corners, 2: self.to_sides, 3: self.to_both, 4: self.in_four, 5: self.inner}[tech]
        for rd in range(1, rounds + 1): pieces = [q for pc in pieces for q in move(pc, rd)]
        self.pieces = len(pieces); return self


def _work(G, b, tech, eighth, rounds, way=WAY):
    """a technique made on one triangle, `rounds` rounds of it -> {'items', 'net', 'dots'} (plan, scheme)"""
    K = _kept(G, b, 'work', way); key = (int(tech), eighth, int(rounds))
    if key not in K: Wk = _Work(G, b, eighth, way).run(int(tech), int(rounds)); K[key] = {'items': Wk.items, 'net': Wk.net, 'dots': Wk.dots, 'pieces': Wk.pieces}
    return K[key]


def plan(G, b, tech, way=WAY):
    """all that technique `tech` puts on body b's skin in its ROUNDS rounds -> a list of
    {'kind': 'bulb', 'eighth', 'round', 'lam' (the bulb), 'next', 'of', 'ties', 'labels' (RULE P: how many of the
     bulbs its lines go to it is next to, how many there are, the bulbs as good, those bulbs), 'on' (it stands
     halfway on a line), 'at' (its counts), 'V' (where its root stands), 'N' (straight out of the skin), 'A' (the
     direction it is flat along), 'f' (how many times as large as in the flat fractal), 'sizes' (what each of its
     lines says of that), 'rows'}
     a circle's bulb also 'fill': how many times as wide its circle is as the bulb
    {'kind': 'line', 'eighth', 'round', 'la', 'lb' (the bulbs at its two ends), 'cnt', 'X', 'far' (_path), 'flat'
     (how long the stretch is on the flat edge), 's' (how many times as large it is laid), 'rows'}"""
    K = _kept(G, b, 'plan', way); tech = int(tech)
    if tech not in K: K[tech] = [It for e8 in eighths(G, b, way) for It in _work(G, b, tech, e8, ROUNDS[tech], way)['items']]
    return K[tech]


def scheme(G, b, tech, eighth, rounds=None, way=WAY):
    """the technique as lines and points alone, on one triangle, DRAWN rounds of it (or `rounds`) -> {'net':
    [(places of space, the round)]: the lines (the circles), 'dots': [(place, the round, the bulb's lam or None,
    what it is: _Work)]; round 0: the corners and the largest bulbs of the three sides; 'pieces': how many pieces
    the last round leaves}"""
    return _work(G, b, tech, eighth, DRAWN if rounds is None else rounds, way)


def net(G, b, tech, eighth, upto, rounds=None, way=WAY):
    """the lines of a technique on one triangle, of the rounds up to `upto` -> [(plate places, heights, the round)]
    (of the ROUNDS rounds its bulbs are made for; or of `rounds`)"""
    return [(X[:, 0] + 1j * X[:, 1], X[:, 2], rd) for X, rd in scheme(G, b, tech, eighth, ROUNDS[int(tech)] if rounds is None else rounds, way)['net'] if rd <= upto]


def told(G, b, tech, eighth, way=WAY):
    """what the slide tells of a technique on one triangle -> {round: {'bulbs': the bulbs of the round (plan's
    entries), 'sizes': how many times as large the round's lines are laid}}"""
    out = {}
    for It in plan(G, b, tech, way):
        if It['eighth'] != eighth: continue
        D = out.setdefault(It['round'], {'bulbs': [], 'sizes': []})
        if It['kind'] == 'bulb': D['bulbs'].append(It)
        else: D['sizes'].append(It['s'])
    return out


def sizes(G, b, eighth, c, lam, way=WAY):
    """were the bulb at lam to stand on the place with the counts c: how many times as large the stretches on the
    three lines from the corners 1, 2, 3 would be laid (HOW LARGE in the head) -> three numbers"""
    Sd = sides(G, b, eighth, way); ag = np.arange(N + 1) / float(N); y = float(np.interp(lam, ag, Sd['flat']))
    return np.array([float(_path(G, b, eighth, c_, c, way)[2][-1]) / max(abs(y - float(np.interp(l, ag, Sd['flat']))), 1e-9)
                     for c_, l in (((0.0, 0.0), 0.0), ((float(N), 0.0), 1.0), ((0.0, float(N)), 1.0))])


def fit(G, b, eighth, lam, way=WAY, step=4.0):
    """where on the triangle the bulb at lam fits best: the place where the three lines' numbers (sizes) differ least
    -> {'mid': the three numbers on 4, 'best': the three numbers at that place, 'at': its counts, 'spread': the
    largest of the three numbers at that place over the smallest, 'share': how far that place lies from corner 1
    towards the yz line (4 lies at 2 / 3)}"""
    K = _kept(G, b, 'fit', way); key = (eighth, round(float(lam), 6))
    if key not in K:
        best = None
        for i in np.arange(step, N - step + 1e-9, step):
            for j in np.arange(step, N - step - i + 1e-9, step):
                sz = sizes(G, b, eighth, (float(i), float(j)), lam, way); sp = float(sz.max() / sz.min())
                if best is None or sp < best[0]: best = (sp, (float(i), float(j)), sz)
        K[key] = {'mid': sizes(G, b, eighth, (N / 3.0, N / 3.0), lam, way), 'best': best[2], 'at': best[1], 'spread': best[0], 'share': (best[1][0] + best[1][1]) / float(N)}
    return K[key]


def _lay(G, b, rs, root, T, Nm, s, anchor=None, way=WAY):
    """the function wish.Scene.graft asks, for the side bulbs of the rows rs laid whole: root, T, Nm (a row each, or
    one for all): where a bulb's root goes, the direction its stretch of the edge runs in there (as lam grows) and
    the direction out of the skin there; s: how many times as large. anchor: the row whose root and directions all
    of them are laid by (bulbs that hang at one point stay together)"""
    So = skin.source(G, b, way); Kd = So['kids']; R = rows(G, b, way); rs = np.asarray(rs, np.int64); k = len(rs)
    root = np.broadcast_to(np.asarray(root, float), (k, 3)); T = np.broadcast_to(np.asarray(T, float), (k, 3)); Nm = np.broadcast_to(np.asarray(Nm, float), (k, 3))
    T = T / np.maximum(np.linalg.norm(T, axis=1), 1e-12)[:, None]; Wd = Nm - np.sum(Nm * T, axis=1)[:, None] * T; Wd = Wd / np.maximum(np.linalg.norm(Wd, axis=1), 1e-12)[:, None]
    src = rs if anchor is None else np.full(k, int(anchor)); at_ = Kd['at'][src]; ts = Kd['ts'][src]; ns = Kd['ns'][src]
    hand = np.where((np.conj(ts) * ns).imag >= 0, 1.0, -1.0)                 # (the copy is no mirror image: out of the body, along the edge and up keep their order)
    tab = float(s) * np.stack([T, Wd, hand[:, None] * np.cross(T, Wd)], axis=2); lut = np.full(len(Kd['lam']) + 1, -1, np.int64); lut[rs] = np.arange(k)
    tree = cKDTree(np.stack([Kd['at'][rs].real, Kd['at'][rs].imag], axis=-1))

    def fn(P, h, labs):
        P, h, labs, shape = skin._row(P, h, labs); n = lut[So['kid'][labs]] if labs is not None else np.full(len(P), -1, np.int64); miss = n < 0
        if miss.any(): n[miss] = tree.query(np.stack([P[miss].real, P[miss].imag], axis=-1))[1]         # places round a bulb's root that are not its own: with the bulb whose root is nearest
        rel = P - at_[n]; X = root[n] + np.einsum('nij,nj->ni', tab[n], np.stack([(rel * np.conj(ts[n])).real, (rel * np.conj(ns[n])).real, h], axis=-1))
        return (X[:, 0] + 1j * X[:, 1]).reshape(shape), X[:, 2].reshape(shape)
    m = np.isin(R['kid'], rs); return fn, (m, skin._box(m))


def put(Sc, b, tech, bulbs=None, laid=None, way=WAY):
    """draws technique `tech` into the Scene Sc: the points' bulbs of the rounds up to `bulbs`, the stretches on the
    lines of the rounds up to `laid` (None: all there are)"""
    G = Sc.G; R = rows(G, b, way); tech = int(tech); bulbs = ROUNDS[tech] if bulbs is None else int(bulbs); laid = ROUNDS[tech] if laid is None else int(laid)
    for n, It in enumerate(plan(G, b, tech, way)):
        rs = It['rows']
        if not len(rs) or int(R['places'][rs].sum()) < LEAST: continue
        if It['kind'] == 'bulb':
            if It['round'] > bulbs: continue
            fn, part = _lay(G, b, rs, It['V'], It['A'], It['N'], It['f'], anchor=rs[int(np.argmax(R['places'][rs]))], way=way); size = It['f']
        else:
            if It['round'] > laid: continue
            Sd = sides(G, b, It['eighth'], way); lam = R['lam'][rs]; ag = np.arange(N + 1) / float(N); la, lb = It['la'], It['lb']
            x = np.abs(np.interp(lam, ag, Sd['flat']) - np.interp(la, ag, Sd['flat'])) / It['flat'] * It['far'][-1]          # how far along the line each bulb's root stands
            root = np.stack([np.interp(x, It['far'], It['X'][:, i]) for i in range(3)], axis=-1); d = 0.02 * It['far'][-1]
            T = np.stack([np.interp(x + d, It['far'], It['X'][:, i]) - np.interp(x - d, It['far'], It['X'][:, i]) for i in range(3)], axis=-1) * (1.0 if lb > la else -1.0)
            Nm = normal(G, b, It['eighth'], np.interp(x, It['far'], It['cnt'][:, 0]), np.interp(x, It['far'], It['cnt'][:, 1]), way)
            fn, part = _lay(G, b, rs, root, T, Nm, It['s'], way=way); size = It['s']
        Sc.graft(b, None, fn, ('mid', int(b), tech, n, way), 1.0, part=part, size=size)


def triangle(G, b, eighth, way=WAY):
    """the three sides of a triangle -> [(plate places, heights)]: the xy line, the xz line, the yz line"""
    Sd = sides(G, b, eighth, way); return [(Sd[key][:, 0] + 1j * Sd[key][:, 1], Sd[key][:, 2]) for key in ('ES', 'ET', 'ST')]
