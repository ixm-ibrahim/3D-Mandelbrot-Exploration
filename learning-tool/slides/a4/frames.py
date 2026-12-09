# -*- coding: utf-8 -*-
"""frames.py : the pictures of part A's slide 4, "one iteration": step 4 of the frame page (frame.html), taken by
arec.py. Run by cslide.py (one folder up):   python ..\\cslide.py a4

The steps:
    0  the point, c and the move by c
    1  the point is squared: the slider "Square, then move by c" from 0 to 60
    2  it is moved by c: the same slider from 60 to 100
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C
import arec as A

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: (('square', 24),), 2: (('move', 20),)}
BOARD = C.Board(PARTS)


def setting(k, i):
    """what the frame page is set to for frame i (see arec.py)"""
    n, name, j, c = BOARD.where(i); t = C.ease(j / float(c))
    return {'v': [0 if n == 0 else int(round(60 * t)) if n == 1 else 60 + int(round(40 * t))]}


R = A.Rec(HERE, S.STEP, BOARD, setting)


def draw(k, i): return R.draw(k, i)


def prepare(k): R.prepare(k)
