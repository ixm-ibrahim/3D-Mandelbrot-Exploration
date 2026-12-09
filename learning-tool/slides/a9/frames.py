# -*- coding: utf-8 -*-
"""frames.py : the pictures of part A's slide 9, "what the Lathe gives": step 9 of the frame page (frame.html), taken by
arec.py. Run by cslide.py (one folder up):   python ..\\cslide.py a9

The steps:
    0  the solid
    1  the slice along the flat plane comes in ("Show the 2D fractal"): the two pictures blended
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C
import arec as A

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: (('slice', 10),)}
BOARD = C.Board(PARTS)


def setting(k, i):
    """what the frame page is set to for frame i (see arec.py)"""
    n, name, j, c = BOARD.where(i); t = C.ease(j / float(c))
    whole, cut = {'v': [], 'slice': False}, {'v': [], 'slice': True}
    return whole if n == 0 else cut if j == c else {'mix': (whole, cut, round(j / float(c), 3))}


R = A.Rec(HERE, S.STEP, BOARD, setting)


def draw(k, i): return R.draw(k, i)


def prepare(k): R.prepare(k)
