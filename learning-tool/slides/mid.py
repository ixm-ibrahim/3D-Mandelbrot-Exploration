# -*- coding: utf-8 -*-
"""mid.py : which bulb stands in the middle of a bare triangle of a bulb's skin, by the manual approach: the wish
of part D's second slide (..\\dm).

After slide 1 the skin of a bulb lies in eight bare triangles, each between three lines of bulbs. Name the bulbs of
the flat edge by degrees (skin.py's head): 0 at an end of the spine, 90 over (under) its middle, 45 halfway. Then a
triangle has the corners

    1   the end of the spine: where the xy line and the xz line meet                    (a 0 bulb)
    2   the root of the xy bulb across from the spine's middle: xy line and yz line      (a 90 bulb)
    3   the root of the xz bulb over (under) the spine's middle: xz line and yz line     (a 90 bulb)

and its three sides are the xy line 1 - 2 (the flat edge: 0, 45, 90), the xz line 1 - 3 (the same bulbs upright:
0, 45, 90) and the yz line 2 - 3 (slide 1's: 90, 45, 90). A 45 bulb stands halfway along each side.

THE QUESTION: which bulb stands on 4, the middle of the triangle (the middle of those three 45 bulbs)? Three
answers are tried (LAMS; the slide's menu): a 45 bulb, a 22.5 bulb, a 67.5 bulb.

APPROACH 1 (this file): WHATEVER STANDS ON 4, THE LINES FROM THE CORNERS TO IT ARE STRETCHES OF THE FLAT EDGE. As
slide 1's line is the flat edge's stretch between a 90 bulb and a 45 bulb, twice: the line 1 - 4 is the flat edge's
stretch between the 0 end and the bulb on 4, the lines 2 - 4 and 3 - 4 its stretch between the 90 bulb and the bulb
on 4, each with every bulb that hangs on it. (All of the triangle's own quarter of the bulb: the one at its end of
the spine and on its side.) What that says about the three answers:

    NEXT TO. Two bulbs of the edge are next to each other when no bulb as large as the smaller of them hangs between
        them: 0 and 90 are (the 45 bulb between them is smaller than both), 45 is next to 0 and to 90, 22.5 to 0 and
        to 45, 67.5 to 45 and to 90. (By the angle as a share of a quarter, lam: 0, 1, 1/2, 1/4, 3/4 ...: two are next
        to each other when they are 1 / 2 ** L apart, L the level of the smaller: the odd number its lam is over
        2 ** L. next_to.) Slide 1's line joins bulbs that are next to each other: 90 and 45.
    A 45 BULB is next to all three corners. Each of the three lines is then a stretch between two bulbs that are next
        to each other, and nothing on a line is larger than the bulb at its end. And any two of the three lines
        together are one of the triangle's sides again: 1 - 4 - 2 is 0, 45, 90 (the xy line), 1 - 4 - 3 the same (the
        xz line), 2 - 4 - 3 is 90, 45, 90 (the yz line).
    A 22.5 BULB is next to corner 1 alone. The lines 2 - 4 and 3 - 4 are the stretch from 90 to 22.5: a 45 bulb hangs
        on it, larger than the bulb on 4.
    A 67.5 BULB is next to corners 2 and 3. The line 1 - 4 is the stretch from 0 to 67.5, with a 45 bulb on it.

    HOW LARGE. A stretch is laid whole, as many times as large as the line is longer than the stretch is on the flat
        edge (both measured along their bends). The three lines need not agree on that number: the bulb on 4 is made
        as large as the mean of the three says (their product's third root), and the slide tells the three numbers.
        4 is the middle of the triangle whatever stands on it. WHERE A BULB FITS (fit): the place of the
        triangle where the three numbers differ least. Counted on the Basilica and the Rabbit: a 45 bulb fits on
        the middle (the three numbers within a few hundredths of each other there); a 22.5 bulb fits too, but a
        quarter of the way from corner 1 (the middle of the smaller triangle between corner 1 and the 45 bulbs of
        the xy line and the xz line), not on 4; a 67.5 bulb fits nowhere (at best the numbers differ by a factor
        of 1.6 and more). On the Twisted fractal the triangles are lopsided (their own three sides are not laid
        at one size: the yz line is up to 1.5 times as large as the xy line it is made of), and the numbers of a
        45 bulb differ on the middle by up to a factor of 1.9. The slide tells what is counted for the fractal
        that shows.
    WHICH WAY IT FACES. A bulb of a line is flat along its line. The bulb on 4 ends three lines, and they do not
        agree: it is drawn flat along the line from corner 1 (the first corner of its triangle).

AGAIN. The three lines cut the triangle into three, and each new triangle is again between three bulbs: (1, 2, 4),
(1, 3, 4), (2, 3, 4). The same is done in each (ROUNDS times in all). Which bulb stands in the middle of a new
triangle is asked of its corners (pick): of the bulbs that hang between the corners' bulbs on the flat edge, the
one that is next to the most of the three; of several, the larger (the lower level; then the one with more places
in the flat fractal).

    with a 45 bulb on 4:   (2, 3, 4) is between 90, 90 and 45: a 67.5 bulb is next to all three. (1, 2, 4) and
        (1, 3, 4) are between 0, 90 and 45: NO bulb is next to all three. A 22.5 bulb is next to two (0 and 45),
        a 67.5 bulb to the other two (90 and 45): approach 1 has no single answer there. The larger is drawn (22.5).
        (Such a triangle is a strip between two copies of one line, 0 - 45 - 90: its side 1 - 2 and the lines
        1 - 4 - 2. A line from 4 to the 45 bulb of the side cuts it into (0, 45, 45) and (90, 45, 45), and in those
        a 22.5 bulb and a 67.5 bulb are next to all three corners: that is another approach, not this slide's.)
    with a 22.5 bulb:      a 45 bulb is next to all three corners of each new triangle.
    with a 67.5 bulb:      a 45 bulb in (1, 2, 4) and (1, 3, 4), a 78.75 bulb in (2, 3, 4): each next to all three.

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
slide 1's line through its rim's points at the same angles: each evened through those points.)

    import mid
    mid.put_skin(Sc, b)                      # the skin, into the Scene Sc
    mid.put(Sc, b, 1, bulbs=2, laid=1)       # answer 1 (a 45 bulb): the middle bulbs of two rounds, the lines of one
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
LAMS = {1: 0.5, 2: 0.25, 3: 0.75}        # the answers: the bulb on 4 by its lam (a 45 bulb, a 22.5 bulb, a 67.5 bulb)
WAYS = (1, 2, 3)
ROUNDS = 2                   # the middles of this many rounds of triangles are made (1: the bulb on 4 alone)
LEVELS = 5                   # a middle bulb is looked for among the bulbs down to this level (lam an odd number over 2 ** level)
PATH = 49                    # a line from a corner to a middle is kept at this many places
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


def pick(G, b, qi, labels, way=WAY):
    """which bulb stands in the middle of a triangle between the bulbs at the lams `labels` (AGAIN in the head) ->
    (its lam, how many of the three corners it is next to), or None"""
    R = rows(G, b, way); best = None
    for L in range(1, LEVELS + 1):
        for m in range(1, 2 ** L, 2):
            y = m / float(2 ** L)
            if any(abs(y - l) < 1e-9 for l in labels) or not min(labels) < y < max(labels): continue
            key = (sum(1 for l in labels if next_to(y, l)), -L, int(R['places'][bulb_rows(G, b, qi, y, way)].sum()), -y)
            if best is None or key > best[0]: best = (key, y)
    return None if best is None or best[0][0] == 0 else (best[1], best[0][0])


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
        # flat edge has it, the xz bulb's as slide 1's line has it), each moved by the more the nearer that end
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


# ------------------------------------------------------------------------------------------------ the middles and the lines to them
def _path(G, b, eighth, c0, c1, way=WAY):
    """the line from the counts c0 to the counts c1, straight in the counts -> (the counts at PATH places, their
    places of space, how far along the line each lies: 0 ... its length)"""
    t = np.linspace(0.0, 1.0, PATH); cnt = np.stack([c0[0] + t * (c1[0] - c0[0]), c0[1] + t * (c1[1] - c0[1])], axis=-1); X = at(G, b, eighth, cnt[:, 0], cnt[:, 1], way)
    return cnt, X, np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))])


def plan(G, b, choice, way=WAY):
    """all that answer `choice` (LAMS) puts on body b's skin -> a list of
    {'kind': 'bulb', 'eighth', 'round', 'lam' (the bulb), 'next' (how many of its triangle's corners it is next to),
     'labels' (the corners' lams), 'at' (its counts), 'V' (where its root stands), 'N' (straight out of the skin),
     'A' (the direction it is flat along), 'f' (how many times as large as in the flat fractal), 'rows'}
    {'kind': 'line', 'eighth', 'round', 'corner' (which of its triangle's corners it comes from: 0, 1, 2), 'la', 'lb'
     (the lams of the bulbs at its two ends: the corner's, the middle's), 'cnt', 'X', 'far' (_path), 'flat' (how long
     the stretch is on the flat edge), 's' (how many times as large it is laid), 'rows'}
    in the order they are made: a triangle's middle bulb, its three lines, then the same of the three triangles
    they leave"""
    K = _kept(G, b, 'plan', way); choice = int(choice)
    if choice in K: return K[choice]
    out = []
    for eighth in eighths(G, b, way):
        Sd = sides(G, b, eighth, way); qi = Sd['quarter']; R = rows(G, b, way)

        def flat_at(lam): return float(np.interp(lam, np.arange(N + 1) / float(N), Sd['flat']))

        def middle(tri, rd, y=None):
            labels = [l for c, l in tri]
            if y is None: got = pick(G, b, qi, labels, way)
            else: got = (y, sum(1 for l in labels if next_to(y, l)))
            if got is None: return
            y, nxt = got; c = (sum(c_[0] for c_, l in tri) / 3.0, sum(c_[1] for c_, l in tri) / 3.0); lines = []
            for n_, (c_, l) in enumerate(tri):
                cnt, X, far = _path(G, b, eighth, c_, c, way); flat = abs(flat_at(y) - flat_at(l)); rs = stretch_rows(G, b, qi, l, y, way)
                lines.append({'kind': 'line', 'eighth': eighth, 'round': rd, 'corner': n_, 'la': l, 'lb': y, 'cnt': cnt, 'X': X, 'far': far, 'flat': flat, 's': float(far[-1]) / max(flat, 1e-9), 'rows': rs})
            V = lines[0]['X'][-1]; Nm = normal(G, b, eighth, c[0], c[1], way); A = lines[0]['X'][-1] - lines[0]['X'][-3]; A = A - np.dot(A, Nm) * Nm; A = A / max(float(np.linalg.norm(A)), 1e-12)
            f = float(np.prod([ln['s'] for ln in lines]) ** (1.0 / 3.0))
            out.append({'kind': 'bulb', 'eighth': eighth, 'round': rd, 'lam': y, 'next': nxt, 'labels': labels, 'at': c, 'V': V, 'N': Nm, 'A': A, 'f': f, 'rows': bulb_rows(G, b, qi, y, way)}); out.extend(lines)
            if rd < ROUNDS:
                for n_ in range(3): middle([((c, y) if m_ == n_ else tri[m_]) for m_ in range(3)], rd + 1)
        middle([((0.0, 0.0), 0.0), ((float(N), 0.0), 1.0), ((0.0, float(N)), 1.0)], 1, LAMS[choice])
    K[choice] = out; return out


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


def put(Sc, b, choice, bulbs=None, laid=None, way=WAY):
    """draws answer `choice` into the Scene Sc: the middle bulbs of the rounds up to `bulbs`, the stretches on the
    lines of the rounds up to `laid` (None: all there are)"""
    G = Sc.G; R = rows(G, b, way); bulbs = ROUNDS if bulbs is None else int(bulbs); laid = ROUNDS if laid is None else int(laid)
    for n, It in enumerate(plan(G, b, choice, way)):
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
        Sc.graft(b, None, fn, ('mid', int(b), int(choice), n, way), 1.0, part=part, size=size)


def net(G, b, choice, eighth, upto, way=WAY):
    """the lines from the corners to the middles on one triangle, of the rounds up to `upto` -> [(plate places,
    heights, the round)]"""
    return [(It['X'][:, 0] + 1j * It['X'][:, 1], It['X'][:, 2], It['round']) for It in plan(G, b, choice, way) if It['kind'] == 'line' and It['eighth'] == eighth and It['round'] <= upto]


def triangle(G, b, eighth, way=WAY):
    """the three sides of a triangle -> [(plate places, heights)]: the xy line, the xz line, the yz line"""
    Sd = sides(G, b, eighth, way); return [(Sd[key][:, 0] + 1j * Sd[key][:, 1], Sd[key][:, 2]) for key in ('ES', 'ET', 'ST')]


def first(G, b, choice, eighth, way=WAY):
    """the first round on one triangle -> (the bulb on 4, its three lines from the corners 1, 2, 3) (plan's entries)"""
    P = [It for It in plan(G, b, choice, way) if It['eighth'] == eighth and It['round'] == 1]
    return P[0], P[1:4]
