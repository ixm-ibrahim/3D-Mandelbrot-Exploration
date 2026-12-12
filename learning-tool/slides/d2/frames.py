# -*- coding: utf-8 -*-
"""frames.py : the pictures of part D's second slide: how the skin between the line of slide 1 and the bulbs that are
there already is filled. Run by cslide.py (one folder up):

    python ..\\cslide.py d2               the whole slide

Everything is placed by the manual approach, as on slide 1 (..\\d1): the flat fractal and its vertical bulbs by
wish.py (approach 3), the lines and the raised skin by skin.py, whose head tells the wish in full.

After slide 1 three lines of bulbs bound each eighth of the middle bulb's skin, a bare triangle: the flat edge (the
flat bulbs hang on it), the line over the spine (the vertical bulbs stand on it) and the line of slide 1. Each of the
three is set into the triangle again and again, smaller towards the corner that lies across from it: three families
of lines. Then the skin is raised to all of them.

The five steps (the numbers of frames are the same for the three fractals; the picture stays close to the middle
bulb, the eye a little off its spine; the red lines are those of the eighth that faces the eye):
    0  one frame: where slide 1 ends, and the triangle (red)
    1  one frame: the lines across the spine: the line of slide 1 for every pair of flat bulbs
    2  one frame: the lines along the spine: the line the vertical bulbs stand on, moved to either side
    3  one frame: the lines level with the plate: the flat edge, lifted and lowered
       (steps 2 and 3 keep the line of slide 1: their lines end on it)
    4  all three families, and the skin of the middle bulb rises to them; the copies of the bulb, whose own bodies
       would stand out of it, grow thin as it rises: their bulbs stay
In steps 1 to 3 the copies' own bodies are drawn thinner than they are (SLAB), so that each copy is seen for itself:
at their full thickness the copies of one family run into each other.
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C
import skin

S = C.words(HERE)
PARTS = {
    0: (('triangle', 1),),
    1: (('across', 1),),
    2: (('along', 1),),
    3: (('level', 1),),
    4: (('rise', 10),),
}
BOARD = C.Board(PARTS)
SHOW = {0: '', 1: 'x', 2: 'y', 3: 'z', 4: 'xyz'}       # the families of lines each step shows (the line of slide 1 is in every step)
CUT_HIGH = 640.0                     # how high the cut across the middle bulb stands in the picture (picture points)
BULB_LONG = 760.0                    # ... and at most how long the middle bulb's spine would be, seen from the side
NEAR_MOST = 3.4                      # the picture is at most this many times as large as the picture of the whole fractal
EYE = (38.0, 26.0)                   # the eye: (degrees off the spine's direction, degrees above the plate)
APPROACH = skin.WAY                  # how a bulb is stood upright (wish.WAYS): what part C's slide 8 settles on
SLAB = 0.4                           # what is left of the thickness of a copy's own body in steps 1 to 3 (skin.where: thick)
WIDE = (2.6, 1.7)                    # how wide the red lines are drawn: the triangle's three sides, the lines set into it
VERSION = 'd2 6'


def view(k):
    """the view: close to the middle bulb, the eye a little off its spine and above the plate"""
    f = W.fit(k); G = W.geo(k); mid = G['mid']; So = skin.source(G, mid); tp = skin.top_pair(G, mid)
    high = 2.0 * (abs(tp[0]['HANG']) + G['bodies'][tp[0]['q']]['long']); pxu = min(NEAR_MOST * f[0], CUT_HIGH / high, BULB_LONG / G['bodies'][mid]['long'])
    az = (skin.along(G, mid) + 180.0) % 360.0 - 180.0 + EYE[0]
    return W.View(k, EYE[1], pxu=pxu, centre=(So['M'].real, So['M'].imag), az=az)


def state(i):
    """what frame i shows: 'show' (the families of lines: 'x' across the spine, 'y' along it, 'z' level with the
    plate), 'thick' (what is left of the thickness of the copies' own bodies), 'rise' (how far the skin has risen to
    the lines: 0 not at all, 1 all the way) and 'red' (how strong the red lines are)"""
    n, name, j, c = BOARD.where(i); rise = j / float(c) if n == 4 else 0.0
    return {'show': SHOW[n], 'thick': 1.0 if n == 0 else SLAB * (1.0 - rise), 'rise': rise, 'red': 0.0 if n == 4 else 1.0, 'labels': {}}


def eighth(G, mid, v):
    """the eighth of the middle bulb's skin that faces the eye most -> (the end of the spine it reaches to: 1 far,
    0 root; the side of the spine: 1 left, -1 right; 1 if the vertical bulb above the plate is the left column's,
    else -1)"""
    So = skin.source(G, mid); Fi = skin.firsts(G, mid); u = 1 if Fi['y']['sides'][1][1] > 0 else -1; T = Fi['y']['sides'][u]

    def far(e, s): F = Fi['z']['sides'][s]; return float(v.far(T[0], T[1])) + float(v.far(F[0], F[1])) + float(v.far(So['E'][e], 0.0))
    e, s = min(((e, s) for e in (1, 0) for s in (1, -1)), key=lambda a: far(*a)); return e, s, u


def red_lines(G, mid, v, show):
    """the red lines: [(plate places, heights, how wide)]. The three sides of the triangle; and of the families
    `show` the stretches that cross it"""
    e, s, u = eighth(G, mid, v); Fi = skin.firsts(G, mid); out = []; cross = 1 if s > 0 else 0       # slide 1 laid the far end of the spine on the left flat bulb
    p = skin.rim(G, mid, e, s); out.append((p, np.zeros(len(p)), WIDE[0]))                     # the flat edge
    out.append(skin.line4(G, mid, Fi['y'], e, u) + (WIDE[0],))                                  # the line the vertical bulbs stand on
    out.append(skin.line4(G, mid, Fi['x'], cross, u) + (WIDE[0],))                              # the line of slide 1
    if 'x' in show:
        for cl, cr in skin.pairs_of(G, mid)[1:]:
            if (cl['t'] > 0.25) == bool(e): out.append(skin.line(G, mid, (cl, cr), cross, u) + (WIDE[1],))
    M = skin.more_lines(G, mid)
    if 'y' in show: out += [skin.line4(G, mid, ln, e, u) + (WIDE[1],) for ln in M['y'] if ln['half'] == s]
    if 'z' in show: out += [skin.line4(G, mid, ln, e, s) + (WIDE[1],) for ln in M['z'] if ln['ends'][1][1] > 0]
    return out


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    v = view(k); Sc = W.Scene(k, v); Sc.way = APPROACH; Sc.swell_to(1.0); G = Sc.G; Sc.flat(1.0); mid = G['mid']
    for b in W.spine(G): Sc.copy((b,), 1.0, 1.0)
    P = skin.pairs_of(G, mid); M = skin.more_lines(G, mid); thick = st['thick']
    for p in (P if 'x' in st['show'] else P[:1]): skin.put(Sc, mid, p, thick=thick)
    for fam in 'yz':
        if fam in st['show']:
            for ln in M[fam]: skin.put_line(Sc, mid, ln, thick=thick)
    if st['rise'] > 0: skin.raise_skin(Sc, mid, st['rise'])
    img = B.frame(); img.alpha_composite(Sc.image())
    if st['red'] > 0:
        for q, h, wide in red_lines(G, mid, v, st['show']): Sc.curve(img, q, h, skin.RED, wide, st['red'], slack=0.02)
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: the solid's pieces and the raised skin are worked out once"""
    G = W.geo(k); skin.loft3(G, G['mid'])
