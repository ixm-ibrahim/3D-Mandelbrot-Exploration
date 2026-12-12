# -*- coding: utf-8 -*-
"""frames.py : the pictures of part D's first slide: the techniques to fill a bare triangle of a bulb's skin. Run
by cslide.py (one folder up):

    python ..\\cslide.py dt               the whole slide, with the first choice of its menu
    python ..\\cslide.py dt --way 2       the shapes of the menu's second choice (and --way 3 ... --way 6)
    python ..\\cslide.py dt --page        the page, from all of them

Everything is placed by the manual approach, on the solid part C ends with: the flat fractal and its vertical bulbs
(the xz bulbs) by wish.py (approach 3), the line of part C's slide 2 (the yz bulbs) by skin.py, the skin through the three
lines and the techniques' lines and points on it by mid.py, whose head tells each technique in full.

The slide's menu chooses the technique (mid.TECHS numbers them the same; the words: ..\\techs.py):
    1  to the corners     2  to the sides     3  to both     4  split in four     5  a triangle in the middle     6  circles
While cslide.py records the shapes of a choice, wish.WAY is its number: `technique` reads it. (wish.WAY is made for
the approach a bulb is stood upright by. This slide's menu is not about that: every Scene here is set to approach 3.)
The solids are the same for every choice: the choices differ in their red lines and points alone.

The four steps, one frame each (the picture stays close to the middle bulb, the eye a little off its spine; the red
lines and points are drawn on the eighth of the skin that faces the eye):
    0  the bare triangle (red): its corners and the 45 bulbs of its three sides (dots)
    1  the technique's move, once: its lines and its points
    2  the move again, on every piece the first one leaves (thinner)
    3  and again (thinner still)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C
import skin
import mid

S = C.words(HERE)
PARTS = {
    0: (('triangle', 1),),
    1: (('move', 1),),
    2: (('again', 1),),
    3: (('more', 1),),
}
BOARD = C.Board(PARTS)
CUT_HIGH = 640.0                     # how high the cut across the middle bulb stands in the picture (picture points)
BULB_LONG = 760.0                    # ... and at most how long the middle bulb's spine would be, seen from the side
NEAR_MOST = 3.4                      # the picture is at most this many times as large as the picture of the whole fractal
EYE = (38.0, 26.0)                   # the eye: (degrees off the spine's direction, degrees above the plate)
APPROACH = skin.WAY                  # how a bulb is stood upright (wish.WAYS): what part C's slide 9 settles on
WIDE = (2.6, 2.3, 1.6, 1.0)          # how wide the red lines are drawn: the triangle's three sides, the lines of the rounds 1, 2, 3
THIN = (1, 2, 4)                     # a line of the rounds 1, 2, 3 is drawn through every so many of its places
DOT = {'corner': (5.5,), 'side': (4.2, 4.2, 3.0, 0.0), 'point': (0.0, 6.5, 4.0, 0.0)}       # how large the red dots are, by the round (0: the bare triangle; the third round has none)
VERSION = 'dt 1'


def technique():
    """the menu's choice whose lines are being made (mid.TECHS)"""
    w = int(getattr(W, 'WAY', 1) or 1); return w if w in mid.TECHS else 1


def view(k):
    """the view: close to the middle bulb, the eye a little off its spine and above the plate"""
    f = W.fit(k); G = W.geo(k); b = G['mid']; So = skin.source(G, b); tp = skin.top_pair(G, b)
    high = 2.0 * (abs(tp[0]['HANG']) + G['bodies'][tp[0]['q']]['long']); pxu = min(NEAR_MOST * f[0], CUT_HIGH / high, BULB_LONG / G['bodies'][b]['long'])
    az = (skin.along(G, b) + 180.0) % 360.0 - 180.0 + EYE[0]
    return W.View(k, EYE[1], pxu=pxu, centre=(So['M'].real, So['M'].imag), az=az)


def state(i):
    """what frame i shows: 'upto' (the rounds of the technique that are drawn)"""
    n, name, j, c = BOARD.where(i)
    return {'upto': n, 'labels': {}}


def eighth(G, b, v):
    """the eighth of the middle bulb's skin above the plate whose middle is nearest the eye -> (the end of the spine
    it reaches to: 1 far, 0 root; the side of the spine: 1 left, -1 right; 1 above the plate)"""
    def far(e8): X = mid.at(G, b, e8, mid.N / 3.0, mid.N / 3.0); return float(v.far(complex(X[0], X[1]), float(X[2])))
    return min((e8 for e8 in mid.eighths(G, b) if e8[2] > 0), key=far)


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    tech = technique(); v = view(k); Sc = W.Scene(k, v); Sc.way = APPROACH; Sc.swell_to(1.0); G = Sc.G; Sc.flat(1.0); b = G['mid']
    for q in W.spine(G): Sc.copy((q,), 1.0, 1.0)
    skin.put_yz(Sc, b, body=False)                                       # the line of part C's slide 2: its bulbs (its own body lies under the skin)
    mid.put_skin(Sc, b)
    img = B.frame(); img.alpha_composite(Sc.image()); e8 = eighth(G, b, v); Sch = mid.scheme(G, b, tech, e8)
    for q, h in mid.triangle(G, b, e8): Sc.curve(img, q, h, skin.RED, WIDE[0], 1.0, slack=0.02)
    for X, rd in Sch['net']:
        if rd <= st['upto']: X = X[::THIN[rd - 1]]; Sc.curve(img, X[:, 0] + 1j * X[:, 1], X[:, 2], skin.RED, WIDE[rd], 1.0, slack=0.02)
    for X, rd, lam, what in Sch['dots']:
        if rd <= st['upto'] and what in DOT and DOT[what][rd] > 0: Sc.dot(img, complex(X[0], X[1]), float(X[2]), skin.RED, DOT[what][rd], 1.0, slack=0.02)
    return img


def draw(k, i): return picture(k, state(i))


def lines(k, way):
    """the steps' lines for the menu's choice `way` (the same for every fractal): the page shows them in place of
    the fixed lines"""
    return dict(S.STEP_LINES[int(way)])


def prepare(k):
    """before the frames are drawn by several processes: the skin and the technique's lines are worked out once"""
    G = W.geo(k); b = G['mid']; skin.inner(G, b); skin.yz_parts(G, b)
    for e8 in mid.eighths(G, b):
        if e8[2] > 0: mid.scheme(G, b, technique(), e8)
