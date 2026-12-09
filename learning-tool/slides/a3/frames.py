# -*- coding: utf-8 -*-
"""frames.py : the storyboard of part A's slide 3, "squaring a disc": what the engine of the frame page (frame.html) is set to for
each frame (alive.py). Run by cslide.py (one folder up):   python ..\\cslide.py a3

The steps:
    0  the disc
    1  the slider "Stretch the disc, then press it flat" from 0 to 50
    2  the same slider from 50 to 100
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: (('stretch', 56),), 2: (('press', 48),)}
BOARD = C.Board(PARTS)


def setting(k, i):
    """what the engine is set to for frame i of fractal k (see alive.py)"""
    n, name, j, c = BOARD.where(i); t = C.ease(j / float(c))
    return {'v': [0 if n == 0 else round(50 * t, 1) if n == 1 else round(50 + 50 * t, 1), 60]}
