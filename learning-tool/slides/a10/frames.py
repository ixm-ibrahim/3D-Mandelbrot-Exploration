# -*- coding: utf-8 -*-
"""frames.py : the pictures of part A's slide 10, "the inflation wish": step 10 of the frame page (frame.html), taken by
arec.py. Run by cslide.py (one folder up):   python ..\\cslide.py a10

The steps:
    0  the slider "Air blown in" at 10
    1  the same slider from 10 to 100
    2  the slice along the flat plane comes in: the two pictures blended
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C
import arec as A

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: (('air', 30),), 2: (('slice', 10),)}
BOARD = C.Board(PARTS)


def setting(k, i):
    """what the frame page is set to for frame i (see arec.py)"""
    n, name, j, c = BOARD.where(i); t = C.ease(j / float(c))
    whole, cut = {'v': [100], 'slice': False}, {'v': [100], 'slice': True}
    if n < 2: return {'v': [10 if n == 0 else 10 + int(round(90 * t))], 'slice': False}
    return cut if j == c else {'mix': (whole, cut, round(j / float(c), 3))}


R = A.Rec(HERE, S.STEP, BOARD, setting)


def draw(k, i): return R.draw(k, i)


def prepare(k): R.prepare(k)
