# -*- coding: utf-8 -*-
"""frames.py : the storyboard of part A's slide 8, "what the Lathe gives": what the engine of the frame page (frame.html) is set to for
each frame (alive.py). Run by cslide.py (one folder up):   python ..\\cslide.py a8

The steps:
    0  the solid
    1  the slice along the flat plane, switched on
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: (('slice', 1),)}
BOARD = C.Board(PARTS)


def setting(k, i):
    """what the engine is set to for frame i of fractal k (see alive.py)"""
    n, name, j, c = BOARD.where(i); t = C.ease(j / float(c))
    return {'v': [], 'slice': n == 1}
