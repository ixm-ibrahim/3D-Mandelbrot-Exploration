# -*- coding: utf-8 -*-
"""frames.py : the pictures of part D's second slide: which bulb stands in the middle of a bare triangle of a bulb's
skin. Run by cslide.py (one folder up):

    python ..\\cslide.py dm               the whole slide, with the first choice of its menu
    python ..\\cslide.py dm --way 2       the shapes of the menu's second choice (and --way 3: of its third)
    python ..\\cslide.py dm --page        the page, from all of them

Everything is placed by the manual approach, on the solid part C ends with: the flat fractal and its vertical bulbs
(the xz bulbs) by wish.py (approach 3), the line of slide 1 (the yz bulbs) by skin.py, the skin through the three
lines and all that stands on it by mid.py, whose head tells the wish in full.

The slide's menu chooses the bulb that stands on 4, the middle of the triangle (mid.LAMS numbers them the same):
    1  a 45 bulb       2  a 22.5 bulb       3  a 67.5 bulb
While cslide.py records the shapes of a choice, wish.WAY is its number: `answer` reads it. (wish.WAY is made for the
approach a bulb is stood upright by. This slide's menu is not about that: every Scene here is set to approach 3.)

The five steps, one frame each (the picture stays close to the middle bulb, the eye a little off its spine; the red
lines and dots are those of the eighth of the skin that faces the eye, the bulbs stand on all eight):
    0  the bare triangle (red) on the skin, its corners 1, 2, 3 and its middle 4 (dots)
    1  the bulb on 4 and the three lines from the corners to it (red)
    2  the stretches of the flat edge laid on the three lines, with their bulbs
    3  again: the middle bulbs of the three new triangles, and the lines to them (red, thin)
    4  their stretches laid too, without the red lines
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
    1: (('bulb', 1),),
    2: (('lines', 1),),
    3: (('again', 1),),
    4: (('result', 1),),
}
BOARD = C.Board(PARTS)
CUT_HIGH = 640.0                     # how high the cut across the middle bulb stands in the picture (picture points)
BULB_LONG = 760.0                    # ... and at most how long the middle bulb's spine would be, seen from the side
NEAR_MOST = 3.4                      # the picture is at most this many times as large as the picture of the whole fractal
EYE = (38.0, 26.0)                   # the eye: (degrees off the spine's direction, degrees above the plate)
APPROACH = skin.WAY                  # how a bulb is stood upright (wish.WAYS): what part C's slide 8 settles on
WIDE = (2.6, 2.2, 1.5)               # how wide the red lines are drawn: the triangle's three sides, the lines to 4, the lines of the round after
DOT = (5.0, 6.5)                     # how large the red dots are: the corners 1, 2, 3; the middle 4
VERSION = 'dm 1'


def answer():
    """the menu's choice whose shapes are being made (mid.WAYS)"""
    w = int(getattr(W, 'WAY', 1) or 1); return w if w in mid.WAYS else 1


def view(k):
    """the view: close to the middle bulb, the eye a little off its spine and above the plate"""
    f = W.fit(k); G = W.geo(k); b = G['mid']; So = skin.source(G, b); tp = skin.top_pair(G, b)
    high = 2.0 * (abs(tp[0]['HANG']) + G['bodies'][tp[0]['q']]['long']); pxu = min(NEAR_MOST * f[0], CUT_HIGH / high, BULB_LONG / G['bodies'][b]['long'])
    az = (skin.along(G, b) + 180.0) % 360.0 - 180.0 + EYE[0]
    return W.View(k, EYE[1], pxu=pxu, centre=(So['M'].real, So['M'].imag), az=az)


def state(i):
    """what frame i shows: 'bulbs', 'laid' (the rounds whose middle bulbs and whose stretches are there), 'net' (the
    rounds whose lines are drawn red), 'red' (how strong the red lines are)"""
    n, name, j, c = BOARD.where(i)
    return {'bulbs': (0, 1, 1, 2, 2)[n], 'laid': (0, 0, 1, 1, 2)[n], 'net': (0, 1, 1, 2, 0)[n], 'red': 0.0 if n == 4 else 1.0, 'labels': {}}


def eighth(G, b, v):
    """the eighth of the middle bulb's skin above the plate whose middle is nearest the eye -> (the end of the spine
    it reaches to: 1 far, 0 root; the side of the spine: 1 left, -1 right; 1 above the plate)"""
    def far(e8): X = mid.at(G, b, e8, mid.N / 3.0, mid.N / 3.0); return float(v.far(complex(X[0], X[1]), float(X[2])))
    return min((e8 for e8 in mid.eighths(G, b) if e8[2] > 0), key=far)


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    which = answer(); v = view(k); Sc = W.Scene(k, v); Sc.way = APPROACH; Sc.swell_to(1.0); G = Sc.G; Sc.flat(1.0); b = G['mid']
    for q in W.spine(G): Sc.copy((q,), 1.0, 1.0)
    skin.put_yz(Sc, b, body=False)                                       # the line of slide 1: its bulbs (its own body lies under the skin)
    mid.put_skin(Sc, b)
    if st['bulbs'] > 0: mid.put(Sc, b, which, st['bulbs'], st['laid'])
    img = B.frame(); img.alpha_composite(Sc.image())
    if st['red'] > 0:
        e8 = eighth(G, b, v); Sd = mid.sides(G, b, e8)
        for q, h in mid.triangle(G, b, e8): Sc.curve(img, q, h, skin.RED, WIDE[0], st['red'], slack=0.02)
        for q, h, rd in mid.net(G, b, which, e8, st['net']): Sc.curve(img, q, h, skin.RED, WIDE[1] if rd == 1 else WIDE[2], st['red'], slack=0.02)
        for X in (Sd['ES'][0], Sd['ES'][-1], Sd['ET'][-1]): Sc.dot(img, complex(X[0], X[1]), float(X[2]), skin.RED, DOT[0], st['red'], slack=0.02)
        X = mid.at(G, b, e8, mid.N / 3.0, mid.N / 3.0); Sc.dot(img, complex(X[0], X[1]), float(X[2]), skin.RED, DOT[1], st['red'], slack=0.02)
    return img


def draw(k, i): return picture(k, state(i))


def lines(k, way):
    """the steps' lines for fractal k and the menu's choice `way`, with the numbers counted for the fractal (how many
    times as large the three stretches are laid, on the triangle the red lines are drawn on): the page shows them in
    place of the fixed lines (slide_common.STEP_LINES). Step 2's line ends as the numbers say (slide_common.AGREE;
    mid.fit: where on the triangle the bulb would fit)"""
    way = int(way); L = dict(S.STEP_LINES[way]); G = W.geo(k); b = G['mid']
    old = getattr(W, 'WAY', None); W.WAY = way
    try: v = view(k)
    finally: W.WAY = old
    e8 = eighth(G, b, v); Ft = mid.fit(G, b, e8, mid.LAMS[way]); sz = Ft['mid']
    if float(sz.max() / sz.min()) <= S.AGREE_WITHIN: end = S.AGREE['here']
    elif way == 1: end = S.AGREE['lopsided']
    elif Ft['spread'] <= S.AGREE_WITHIN: end = S.AGREE['elsewhere'] % S.WHERE['near' if Ft['share'] < 0.5 else 'far' if Ft['share'] > 0.8 else 'by']
    else: end = S.AGREE['nowhere']
    L[2] = L[2] % (tuple('%.2f' % x for x in sz) + (end,))
    return L


def prepare(k):
    """before the frames are drawn by several processes: the skin and all that stands on it are worked out once"""
    G = W.geo(k); b = G['mid']; skin.inner(G, b); skin.yz_parts(G, b); mid.plan(G, b, answer())
