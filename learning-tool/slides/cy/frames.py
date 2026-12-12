# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 2: the seam between a flat bulb and its vertical bulb, and the one
rule that fills it. Run by cslide.py (one folder up):

    python ..\\cslide.py cy               the whole slide

Everything is placed by the manual approach, on the solid slide 1 ends with: the flat fractal and its vertical bulbs
by wish.py (by approach 3, which slide 9 settles on), the line across by across.py, whose head tells the rule in
full: a bulb has three lines through its middle (its spine, its arm, its upright), and what stands beside one of
them in the flat picture stands the same way all round it, a quarter on. About the spine that is slide 1. About
the arm and about the upright it is the line across: each takes the flat edge from its 90 bulb to the 45 bulb.

The four steps (the numbers of frames are the same for the three fractals):
    0  the picture goes close to the middle bulb, the eye looking along its spine: the seam (a red line)
    1  the bulb's three lines (red): its spine, its arm, its upright
    2  a quarter about the arm: the flat edge round each xy bulb goes up and down; then a quarter about the upright:
       the same edge round each xz bulb goes to either side; the two meet in the 45 bulbs
    3  the picture goes back to the whole fractal: the line on every bulb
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
    0: (('closer', 12),),
    1: (('lines', 8),),
    2: (('arm', 12), ('upright', 12)),
    3: (('out', 12),),
}
BOARD = C.Board(PARTS)
CUT_HIGH = 470.0                     # how high the cut across the middle bulb stands in the close picture (picture points)
NEAR_MOST = 4.0                      # the close picture is at most this many times as large as the picture of the whole fractal
EYE_CUT = (14.0, 14.0)               # the eye that looks at the cut: (degrees off the spine's direction, degrees above the plate)
EYE_OVER = (90.0, 68.0)              # the eye that looks down on the bulb, its spine across the picture
APPROACH = skin.WAY                  # how a bulb is stood upright (wish.WAYS): what slide 9 settles on
EYE_LINES = (38.0, 30.0)             # the eye that looks at the bulb's three lines and at the quarters about them
VERSION = 'cy 1'


def view(k, near, over=0.0):
    """the view. near: 0 the whole fractal, 1 close to the middle bulb; over: 0 the eye looks at the cut across the
    bulb, 1 it looks at the bulb from the side (EYE_LINES). Between them the picture and the eye go evenly."""
    f = W.fit(k)
    if near <= 0: return W.View(k, W.EYE)
    G = W.geo(k); mid = G['mid']; So = skin.source(G, mid); tp = skin.top_pair(G, mid); e = C.ease(near); o = C.ease(over)
    high = 2.0 * (abs(tp[0]['HANG']) + G['bodies'][tp[0]['q']]['long']); most = min(NEAR_MOST * f[0], CUT_HIGH / high); pxu = f[0] * (most / f[0]) ** e
    c = complex(f[1][0], f[1][1]); c = c + (So['M'] - c) * e
    off = EYE_CUT[0] + (EYE_LINES[0] - EYE_CUT[0]) * o; el = EYE_CUT[1] + (EYE_LINES[1] - EYE_CUT[1]) * o
    az = (skin.along(G, mid) + 180.0) % 360.0 - 180.0 + off                        # from the whole picture's eye (0) the shorter way round
    return W.View(k, W.EYE + (el - W.EYE) * e, pxu=pxu, centre=(c.real, c.imag), az=az * e)


def state(i):
    """what frame i shows: 'near', 'over' (the view); 'arm', 'up': how far the halves of the line about the arm and
    about the upright have come (None: not there; across.put's turn); 'all': the line on every bulb; and how strong
    the red lines are: 'seam', 'lines' (the bulb's three lines), 'ring' (where the line across runs)"""
    n, name, j, c = BOARD.where(i); t = j / float(c); st = {'near': 1.0, 'over': 1.0, 'arm': None, 'up': None, 'all': False, 'seam': 0.0, 'lines': 0.0, 'ring': 0.0, 'labels': {}}
    if n == 0: st.update(near=t, over=0.0, seam=1.0 if j == c else 0.0)
    elif n == 1: st.update(over=t, seam=1.0 if t < 0.5 else 0.0, lines=1.0 if t >= 0.5 else 0.0)
    elif name == 'arm': st.update(arm=C.ease(t), lines=1.0, ring=1.0)
    elif name == 'upright': st.update(arm=1.0, up=C.ease(t), lines=1.0 if t < 1 else 0.0, ring=1.0)
    else: st.update(near=1.0 - t, over=1.0 - t, arm=1.0, up=1.0, all=True)
    return st


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    Sc = W.Scene(k, view(k, st['near'], st['over'])); Sc.way = APPROACH; Sc.swell_to(1.0); G = Sc.G; Sc.flat(1.0); mid = G['mid']
    for b in W.spine(G): Sc.copy((b,), 1.0, 1.0)
    tp = skin.top_pair(G, mid); So = AC.src(G, mid, APPROACH)
    if st['all']: AC.put_all(Sc)
    else:
        if st['arm'] is not None: AC.put(Sc, (mid,), turn=st['arm'], halves=(True,))
        if st['up'] is not None: AC.put(Sc, (mid,), turn=st['up'], halves=(False,))
    img = B.frame(); img.alpha_composite(Sc.image())
    if st['seam'] > 0: q, h = skin.seam(tp, 1, 1, G['bodies'][mid]['up']); Sc.curve(img, q, h, skin.RED, 2.6, st['seam'], slack=0.02)
    if st['lines'] > 0:
        # the three lines run inside the solid: they are drawn through it
        M = So['M']; far = 1.25 * abs(So['R'][1] - M); t = np.linspace(-1.25, 1.25, 41)
        Sc.curve(img, G['bodies'][mid]['line'], 0.0, skin.RED, 2.6, st['lines'], slack=1e9)
        Sc.curve(img, np.where(t >= 0, M + t * (So['R'][1] - M), M - t * (So['R'][-1] - M)), 0.0, skin.RED, 2.6, st['lines'], slack=1e9)
        Sc.curve(img, np.full(len(t), M), t / 1.25 * far, skin.RED, 2.6, st['lines'], slack=1e9)
    if st['ring'] > 0:
        for side in (1, -1):
            for top in (1, -1): q, h = AC.ring(Sc, (mid,), side, top); Sc.curve(img, q, h, skin.RED, 1.6, st['ring'], slack=0.02)
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: the flat fractal's tables are worked out once"""
    G = W.geo(k); AC.src(G, G['mid'], APPROACH)
