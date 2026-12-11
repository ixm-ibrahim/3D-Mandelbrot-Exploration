# -*- coding: utf-8 -*-
"""frames.py : the pictures of part D's second slide: how the skin between the line of slide 1 and the bulbs that are
there already is filled. Run by cslide.py (one folder up):

    python ..\\cslide.py d2               the whole slide

Everything is placed by the manual approach, as on slide 1 (..\\d1): the flat fractal and its vertical bulbs by
wish.py (approach 3), the lines and the raised skin by skin.py, whose head tells the wish in full.

The three steps (the numbers of frames are the same for the three fractals; the picture stays close to the middle
bulb, the eye a little off its spine):
    0  one frame: the line of the pair over and under the middle of the spine (where slide 1 ends)
    1  one frame: the line of every pair of the middle bulb
    2  the skin of the middle bulb rises to the lines; the copies of the bulb, whose own bodies would stand out of
       it, grow thin as it rises: their bulbs stay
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
    0: (('line', 1),),
    1: (('lines', 1),),
    2: (('rise', 10),),
}
BOARD = C.Board(PARTS)
CUT_HIGH = 640.0                     # how high the cut across the middle bulb stands in the picture (picture points)
BULB_LONG = 760.0                    # ... and at most how long the middle bulb's spine would be, seen from the side
NEAR_MOST = 3.4                      # the picture is at most this many times as large as the picture of the whole fractal
EYE = (38.0, 26.0)                   # the eye: (degrees off the spine's direction, degrees above the plate)
APPROACH = skin.WAY                  # how a bulb is stood upright (wish.WAYS): what part C's slide 8 settles on
VERSION = 'd2 3'


def view(k):
    """the view: close to the middle bulb, the eye a little off its spine and above the plate"""
    f = W.fit(k); G = W.geo(k); mid = G['mid']; So = skin.source(G, mid); tp = skin.top_pair(G, mid)
    high = 2.0 * (abs(tp[0]['HANG']) + G['bodies'][tp[0]['q']]['long']); pxu = min(NEAR_MOST * f[0], CUT_HIGH / high, BULB_LONG / G['bodies'][mid]['long'])
    az = (skin.along(G, mid) + 180.0) % 360.0 - 180.0 + EYE[0]
    return W.View(k, EYE[1], pxu=pxu, centre=(So['M'].real, So['M'].imag), az=az)


def state(i):
    """what frame i shows: 'lines' (1 the line of the pair over the middle, 2 the lines of every pair) and 'rise'
    (how far the skin has risen to them: 0 not at all, 1 all the way)"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    if n in (0, 1): return {'lines': n + 1, 'rise': 0.0, 'labels': {}}
    return {'lines': 2, 'rise': t, 'labels': {}}


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    Sc = W.Scene(k, view(k)); Sc.way = APPROACH; Sc.swell_to(1.0); G = Sc.G; Sc.flat(1.0); mid = G['mid']
    for b in W.spine(G): Sc.copy((b,), 1.0, 1.0)
    P = skin.pairs_of(G, mid)
    for p in (P[:1] if st['lines'] == 1 else P): skin.put(Sc, mid, p, thick=1.0 - st['rise'])
    if st['rise'] > 0: skin.raise_skin(Sc, mid, st['rise'])
    img = B.frame(); img.alpha_composite(Sc.image())
    if st['lines'] == 1: q, h = skin.line(G, mid, P[0], 1, 1); Sc.curve(img, q, h, skin.RED, 2.6, 1.0, slack=0.02)
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: the solid's pieces are worked out once"""
    W.geo(k)
