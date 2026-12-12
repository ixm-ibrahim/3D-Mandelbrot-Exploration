# -*- coding: utf-8 -*-
"""frames.py : the pictures of part D's fourth slide: other ways to fill a bulb's bare skin with bulbs than slide 3's.
Run by cslide.py (one folder up):

    python ..\\cslide.py d3               the whole slide, with the first choice of its menu
    python ..\\cslide.py d3 --way 2       the shapes of the menu's second choice (and --way 3: of its third)
    python ..\\cslide.py d3 --page        the page, from all of them

Everything is placed by the manual approach, as on part C's slide 2 and on slide 3 (..\\cy, ..\\d2): the flat fractal and its vertical
bulbs (the xz bulbs) by wish.py (approach 3), the yz line (the yz bulbs) and the raised skin by skin.py, the
bulbs on the skin by fill.py, whose head tells the wish in full.

The slide's menu chooses the filling (fill.py numbers them the same):
    1  filling the space: the widest bulb that fits, then the widest that fits in what is left, down to small
       ones; smaller bulbs stand under the sides of larger ones, and hardly any bare skin is left
    2  split in four: a bulb in the middle of the triangle, the biggest bulb of each side joined to the other two,
       four triangles, again and again; each bulb a copy of the flat fractal's bulb of its level
    3  a bulb in every gap of the circles that touch the three sides, each bulb a copy of the flat fractal's bulb of
       its level
While cslide.py records the shapes of a choice, wish.WAY is its number: `filling` reads it. (wish.WAY is made for the
approach a bulb is stood upright by. This slide's menu is not about that: every Scene here is set to approach 3.)

The five steps, one frame each (the picture stays close to the middle bulb, the eye a little off its spine; the red
lines are those of the eighth of the skin that faces the eye, the bulbs stand on all eight). Choice 1's bulbs are
large: its picture is taken from further off (ROOM), so that they are in it whole.
    0  the bare triangle (red), on the skin raised to the lines across the spine
    1  the first round: the bulb in the middle of the triangle; choice 2 also joins the three biggest bulbs of the
       sides (those three stand already)
    2  the second round
    3  the third round
    4  all there is (the later rounds), without the red lines
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C
import skin
import fill

S = C.words(HERE)
PARTS = {
    0: (('triangle', 1),),
    1: (('once', 1),),
    2: (('twice', 1),),
    3: (('thrice', 1),),
    4: (('result', 1),),
}
BOARD = C.Board(PARTS)
CUT_HIGH = 640.0                     # how high the cut across the middle bulb stands in the picture (picture points)
BULB_LONG = 760.0                    # ... and at most how long the middle bulb's spine would be, seen from the side
NEAR_MOST = 3.4                      # the picture is at most this many times as large as the picture of the whole fractal
ROOM = 540.0                         # choice 1: the middle bulb with the largest bulbs on its skin is at most this wide in the picture
EYE = (38.0, 26.0)                   # the eye: (degrees off the spine's direction, degrees above the plate)
APPROACH = skin.WAY                  # how a bulb is stood upright (wish.WAYS): what part C's slide 9 settles on
WIDE = (2.6, 1.7)                    # how wide the red lines are drawn: the triangle's three sides, the lines inside it
VERSION = 'd3 4'


def filling():
    """the menu's choice whose shapes are being made (fill.WAYS)"""
    w = int(getattr(W, 'WAY', 1) or 1); return w if w in fill.WAYS else 1


def view(k):
    """the view: close to the middle bulb, the eye a little off its spine and above the plate (slide 3's)"""
    f = W.fit(k); G = W.geo(k); mid = G['mid']; So = skin.source(G, mid); tp = skin.top_pair(G, mid)
    high = 2.0 * (abs(tp[0]['HANG']) + G['bodies'][tp[0]['q']]['long']); pxu = min(NEAR_MOST * f[0], CUT_HIGH / high, BULB_LONG / G['bodies'][mid]['long'])
    if filling() == 1:                                                    # the bulbs that fill the space reach far out of the skin
        M = np.array([So['M'].real, So['M'].imag, 0.0]); pxu = min(pxu, ROOM / (2.0 * max(float(np.linalg.norm(b['V'] + 1.25 * b['long'] * b['N'] - M)) for b in fill.bulbs(G, mid, 1))))
    az = (skin.along(G, mid) + 180.0) % 360.0 - 180.0 + EYE[0]
    return W.View(k, EYE[1], pxu=pxu, centre=(So['M'].real, So['M'].imag), az=az)


def state(i):
    """what frame i shows: 'upto' (the rounds whose bulbs and lines are there) and 'red' (how strong the red lines are)"""
    n, name, j, c = BOARD.where(i)
    return {'upto': n, 'all': n == 4, 'red': 0.0 if n == 4 else 1.0, 'labels': {}}


def eighth(G, mid, v):
    """the eighth of the middle bulb's skin that faces the eye most -> (the end of the spine it reaches to: 1 far,
    0 root; the side of the spine: 1 left, -1 right; 1 above the plate, -1 below)"""
    So = skin.source(G, mid); Fi = skin.firsts(G, mid); u = 1 if Fi['y']['sides'][1][1] > 0 else -1; T = Fi['y']['sides'][u]

    def far(e, s): F = Fi['z']['sides'][s]; return float(v.far(T[0], T[1])) + float(v.far(F[0], F[1])) + float(v.far(So['E'][e], 0.0))
    e, s = min(((e, s) for e in (1, 0) for s in (1, -1)), key=lambda a: far(*a)); return e, s, 1


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    which = filling(); v = view(k); Sc = W.Scene(k, v); Sc.way = APPROACH; Sc.swell_to(1.0); G = Sc.G; Sc.flat(1.0); mid = G['mid']
    for b in W.spine(G): Sc.copy((b,), 1.0, 1.0)
    skin.put(Sc, mid, skin.top_pair(G, mid), thick=0.0)                  # the yz line: its bulbs, without the copy's own body
    skin.raise_skin(Sc, mid, 1.0, across=True)
    if st['upto'] > 0: fill.put(Sc, mid, which, None if st.get('all') else st['upto'])
    img = B.frame(); img.alpha_composite(Sc.image())
    if st['red'] > 0:
        e8 = eighth(G, mid, v)
        for q, h in fill.triangle(G, mid, e8): Sc.curve(img, q, h, skin.RED, WIDE[0], st['red'], slack=0.02)
        for q, h, rd in fill.net(G, mid, which, e8, st['upto']): Sc.curve(img, q, h, skin.RED, WIDE[1], st['red'], slack=0.02)
    return img


def draw(k, i): return picture(k, state(i))


def lines(k, way):
    """the steps' lines for fractal k and the menu's choice `way`, with the number counted for the fractal: the
    page shows them in place of the fixed lines (slide_common.STEP_LINES)"""
    way = int(way); L = dict(S.STEP_LINES[way])
    if way in (1, 3):
        G = W.geo(k); mid = G['mid']; up = float(G['bodies'][skin.top_pair(G, mid)[0]['q']]['long']); Bs = fill.bulbs(G, mid, way)
        L[1] = L[1] % ('%.1f' % (float(np.mean([b['long'] for b in Bs if b['round'] == 1])) / up))
        if way == 1: L[4] = L[4] % int(round(len(Bs) / float(len(fill.eighths(G, mid)))))
    return L


def prepare(k):
    """before the frames are drawn by several processes: the raised skin and the bulbs' places are worked out once"""
    G = W.geo(k); mid = G['mid']; skin.loft(G, mid); fill.bulbs(G, mid, filling())
