# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's last slide, 10: the lines the bulbs stand in, more rows, and the wish
for surface bulbs. Run by cslide.py (one folder up):

    python ..\\cslide.py c8               the whole slide

Everything is placed by the manual approach (wish.py), by approach 3 (APPROACH: what slide 8 settles on): a bulb's
family is rotated round the bulb's spine, its side bulbs slid along the spine and straightened on the way. Scene.copy
takes how far as a share of a quarter turn: 1 stands the family upright; 0.5 and 1.5 are an eighth and three eighths
of a full turn, and at these a side bulb is slid and straightened by half (wish.Scene.stand: past upright as far as at
the same angle before it). A copy holds both sides of the spine, so n shares between 0 and 2 give 2 n rows of bulbs
round the bulb. Every picture has the line across of slide 1 too (the yz bulbs: across.put_all), on every bulb.

The five steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal, the copies about the spines of the middle row, inflated, and the yz line (slide 1's last picture, from afar)
    1  the picture goes close to the middle bulb, the eye higher
    2  copies of the middle bulb's family are rotated to an eighth and to three eighths, each from the flat fractal
       on its side (with the flat fractal and the upright copy: eight rows)
    3  four more, to every sixteenth: each from the flat fractal or the upright copy next to it (sixteen rows)
    4  the picture goes back to the whole fractal
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C
import skin
import across as AC

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('closer', 12),),
    2: (('rows', 10),),
    3: (('rows', 10),),
    4: (('out', 10),),
}
BOARD = C.Board(PARTS)
# the shares of a quarter the middle bulb's family is rotated by, beside 1, each with the share it comes from in its step (None: it stands)
ROWS = {0: (), 1: ((0.5, 0.0), (1.5, 2.0)), 2: ((0.5, None), (1.5, None), (0.25, 0.0), (0.75, 1.0), (1.25, 1.0), (1.75, 2.0))}
BULB_LONG = 520.0                    # how long the middle bulb's spine is in the close picture (picture points)
NEAR_MOST = 3.0                      # the close picture is at most this many times as large as the picture of the whole fractal
EYE_NEAR = 40.0                      # how high the eye stands in the close picture (degrees)
APPROACH = 3                         # how a bulb is stood upright (wish.WAYS): what slide 8 settles on
VERSION = 'c8 4'


def view(k, near):
    """the view: 0 the whole fractal, 1 close to the middle bulb from higher up; between them the picture grows evenly"""
    f = W.fit(k)
    if near <= 0: return W.View(k, W.EYE)
    G = W.geo(k); Bd = G['bodies'][G['mid']]; z = W.drawn(Bd); at = complex(z[len(z) // 2]); e = C.ease(near)
    most = min(NEAR_MOST * f[0], BULB_LONG / Bd['long']); pxu = f[0] * (most / f[0]) ** e
    c = complex(f[1][0], f[1][1]); c = c + (at - c) * e
    return W.View(k, W.EYE + (EYE_NEAR - W.EYE) * e, pxu=pxu, centre=(c.real, c.imag))


def state(i):
    """what frame i shows: how near the picture is, which rows the middle bulb has (ROWS), how far the rows of
    this step have come"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    if n == 0: return {'near': 0.0, 'rows': 0, 'come': 1.0, 'labels': {}}
    if n == 1: return {'near': t, 'rows': 0, 'come': 1.0, 'labels': {}}
    if n in (2, 3): return {'near': 1.0, 'rows': n - 1, 'come': C.ease(t), 'labels': {}}
    return {'near': 1.0 - t, 'rows': 2, 'come': 1.0, 'labels': {}}


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    Sc = W.Scene(k, view(k, st['near'])); Sc.way = APPROACH; Sc.swell_to(1.0); G = Sc.G; Sc.flat(1.0)
    for b in W.spine(G): Sc.copy((b,), 1.0, 1.0)
    for share, frm in ROWS[st['rows']]: Sc.copy((G['mid'],), share if frm is None else frm + (share - frm) * st['come'], 1.0)
    AC.put_all(Sc)
    img = B.frame(); img.alpha_composite(Sc.image())
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: the flat fractal's tables are worked out once"""
    G = W.geo(k); AC.bulbs_of(G, APPROACH)
