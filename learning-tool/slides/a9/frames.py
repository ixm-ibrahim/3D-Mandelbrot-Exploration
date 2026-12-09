# -*- coding: utf-8 -*-
"""frames.py : the storyboard of part A's slide 9, "the inflation wish": what the engine of the frame page (frame.html) is set to for
each frame (alive.py). Run by cslide.py (one folder up):   python ..\\cslide.py a9

The steps:
    0  the slider "Air blown in" at 10
    1  the same slider from 10 to 100
    2  the slice along the flat plane, switched on
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: (('air', 60),), 2: (('slice', 1),)}
BOARD = C.Board(PARTS)


def setting(k, i):
    """what the engine is set to for frame i of fractal k (see alive.py)"""
    n, name, j, c = BOARD.where(i); t = C.ease(j / float(c))
    if n == 2: return {'v': [100], 'slice': True}
    return {'v': [10 if n == 0 else round(10 + 90 * t, 1)]}
