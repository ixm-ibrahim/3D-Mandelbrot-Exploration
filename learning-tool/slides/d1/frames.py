# -*- coding: utf-8 -*-
"""frames.py : the pictures of part D's first slide: the seam between a flat bulb and its vertical bulb, and the line
we expect in its place. Run by cslide.py (one folder up):

    python ..\\cslide.py d1               the whole slide

Everything is placed by the manual approach, on the solid part C ends with: the flat fractal and its vertical bulbs
by wish.py (approach 3, which part C's slide 8 settles on), the line by skin.py, whose head tells the wish in full
(THE LINE: 90, 45, 90): the bulb itself, with the bulbs on its edge from the bulb over the middle of the spine (at 90
degrees) to the bulb halfway to the end of the spine (at 45), stood upright about its spine, turned a quarter round
and laid between the two flat bulbs and the two vertical bulbs over and under the middle of the spine; and those
bulbs once more, flipped over, from the 45 bulb to the flat bulb.

The three steps (the numbers of frames are the same for the three fractals):
    0  the picture goes close to the middle bulb, the eye looking along its spine: the seam (a red line)
    1  the eye goes up over the bulb: the stretch of the flat fractal's edge from the same bulb to the 45 bulb
    2  the copy of the bulb stands upright about the spine, then turns round and is laid, while the eye comes down
       again: the stretch of the edge runs from the xz bulb to the 45 bulb; then its second copy is flipped over
       and runs from the 45 bulb to the xy bulb: the stretch lies twice where the seam was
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
    0: (('closer', 12),),
    1: (('above', 10),),
    2: (('stand', 8), ('turn', 12), ('flip', 10)),
}
BOARD = C.Board(PARTS)
CUT_HIGH = 470.0                     # how high the cut across the middle bulb stands in the close picture (picture points)
NEAR_MOST = 4.0                      # the close picture is at most this many times as large as the picture of the whole fractal
EYE_CUT = (14.0, 14.0)               # the eye that looks at the cut: (degrees off the spine's direction, degrees above the plate)
EYE_OVER = (90.0, 68.0)              # the eye that looks down on the bulb, its spine across the picture
APPROACH = skin.WAY                  # how a bulb is stood upright (wish.WAYS): what part C's slide 8 settles on
VERSION = 'd1 10'


def view(k, near, over=0.0):
    """the view. near: 0 the whole fractal, 1 close to the middle bulb; over: 0 the eye looks at the cut across the
    bulb, 1 it looks down on the bulb. Between them the picture and the eye go evenly."""
    f = W.fit(k)
    if near <= 0: return W.View(k, W.EYE)
    G = W.geo(k); mid = G['mid']; So = skin.source(G, mid); tp = skin.top_pair(G, mid); e = C.ease(near); o = C.ease(over)
    high = 2.0 * (abs(tp[0]['HANG']) + G['bodies'][tp[0]['q']]['long']); most = min(NEAR_MOST * f[0], CUT_HIGH / high); pxu = f[0] * (most / f[0]) ** e
    c = complex(f[1][0], f[1][1]); c = c + (So['M'] - c) * e
    off = EYE_CUT[0] + (EYE_OVER[0] - EYE_CUT[0]) * o; el = EYE_CUT[1] + (EYE_OVER[1] - EYE_CUT[1]) * o
    az = (skin.along(G, mid) + 180.0) % 360.0 - 180.0 + off                        # from the whole picture's eye (0) the shorter way round
    return W.View(k, W.EYE + (el - W.EYE) * e, pxu=pxu, centre=(c.real, c.imag), az=az * e)


def state(i):
    """what frame i shows: 'near', 'over' (the view); 'turn' how far the copy of the bulb has come (None: there is
    none; skin.where_yz: 1 stood upright, 2 laid, 3 its second copy flipped over); and how strong the red lines are:
    'seam', 'edge' (the stretch of the flat edge), 'line' (the same stretch in the copy)"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    if n == 0: return {'near': t, 'over': 0.0, 'turn': None, 'seam': 1.0 if j == c else 0.0, 'edge': 0.0, 'line': 0.0, 'labels': {}}
    if n == 1: return {'near': 1.0, 'over': t, 'turn': None, 'seam': 1.0 if t < 0.5 else 0.0, 'edge': 1.0 if t >= 0.5 else 0.0, 'line': 0.0, 'labels': {}}
    if name == 'stand': return {'near': 1.0, 'over': 1.0 - 0.4 * t, 'turn': t, 'seam': 0.0, 'edge': 0.5, 'line': 1.0, 'labels': {}}
    if name == 'turn': return {'near': 1.0, 'over': 0.6 * (1.0 - t), 'turn': 1.0 + t, 'seam': 0.0, 'edge': 0.5, 'line': 1.0, 'labels': {}}
    return {'near': 1.0, 'over': 0.0, 'turn': 2.0 + C.ease(t), 'seam': 0.0, 'edge': 0.5, 'line': 1.0, 'labels': {}}


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    Sc = W.Scene(k, view(k, st['near'], st['over'])); Sc.way = APPROACH; Sc.swell_to(1.0); G = Sc.G; Sc.flat(1.0); mid = G['mid']
    for b in W.spine(G): Sc.copy((b,), 1.0, 1.0)
    tp = skin.top_pair(G, mid)
    if st['turn'] is not None: skin.put_yz(Sc, mid, turn=st['turn'], moves=True)
    img = B.frame(); img.alpha_composite(Sc.image())
    if st['seam'] > 0: q, h = skin.seam(tp, 1, 1, G['bodies'][mid]['up']); Sc.curve(img, q, h, skin.RED, 2.6, st['seam'], slack=0.02)
    if st['edge'] > 0: Sc.curve(img, skin.yz_edge(G, mid, 1, 1)[0], 0.0, skin.RED, 2.6 if st['edge'] >= 1 else 1.6, st['edge'], slack=0.02)
    if st['line'] > 0:
        for q, h in skin.yz_line(G, mid, 1, 1, st['turn']): Sc.curve(img, q, h, skin.RED, 2.6, st['line'], slack=0.02)
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: the solid's pieces are worked out once"""
    G = W.geo(k); skin.inner(G, G['mid']); skin.yz_parts(G, G['mid'])
