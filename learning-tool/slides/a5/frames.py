# -*- coding: utf-8 -*-
"""frames.py : the pictures of part A's slide 5, "repeat the iteration": step 5 of the frame page (frame.html), taken by
arec.py. Run by cslide.py (one folder up):   python ..\\cslide.py a5

The steps:
    0  no iteration yet
    1  the slider "Iterations" from 1 to 7, each number for five frames
    2  the same slider from 8 to 60
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C
import arec as A

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: tuple(('it%d' % m, 5) for m in range(1, 8)), 2: (('more', 36),)}
BOARD = C.Board(PARTS)


def setting(k, i):
    """what the frame page is set to for frame i (see arec.py)"""
    n, name, j, c = BOARD.where(i); t = C.ease(j / float(c))
    if n == 0: return {'v': [0]}
    if n == 1: return {'v': [int(name[2:])]}
    return {'v': [min(60, 7 + int(math.ceil(53.0 * j / c)))]}


R = A.Rec(HERE, S.STEP, BOARD, setting)


def draw(k, i): return R.draw(k, i)


def prepare(k): R.prepare(k)
