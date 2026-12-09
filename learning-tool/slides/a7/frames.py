# -*- coding: utf-8 -*-
"""frames.py : the pictures of part A's slide 7, "the Lathe": step 7 of the frame page (frame.html), taken by
arec.py. Run by cslide.py (one folder up):   python ..\\cslide.py a7

The steps:
    0  one page
    1  the slider "Pages drawn" from 0 to 360: one page more with every second frame, 36 at the end
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C
import arec as A

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: (('pages', 70),)}
BOARD = C.Board(PARTS)


def setting(k, i):
    """what the frame page is set to for frame i (see arec.py)"""
    n, name, j, c = BOARD.where(i); t = C.ease(j / float(c))
    return {'v': [0 if n == 0 else min(360, 10 * int(math.ceil(j / 2.0)) + 5)]}


R = A.Rec(HERE, S.STEP, BOARD, setting)


def draw(k, i): return R.draw(k, i)


def prepare(k): R.prepare(k)
