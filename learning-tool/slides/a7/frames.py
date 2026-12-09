# -*- coding: utf-8 -*-
"""frames.py : the storyboard of part A's slide 7, "the Rabbit's page": what the engine of the frame page (frame.html) is set to for
each frame (alive.py). Run by cslide.py (one folder up):   python ..\\cslide.py a7

The steps:
    0  the page on the faint Rabbit (the step "a_rabbit")
    1  the slider "Rotate the page" from 0 to 180
    2  the step "a_rabbit_pages" (alive.py adds it to the engine): the slider "Pages drawn" from 0 to 360
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: (('rotate', 120),), 2: (('pages', 144),)}
BOARD = C.Board(PARTS)


def setting(k, i):
    """what the engine is set to for frame i of fractal k (see alive.py)"""
    n, name, j, c = BOARD.where(i); t = C.ease(j / float(c))
    if n == 2: return {'id': 'a_rabbit_pages', 'v': [round(360.0 * j / c, 1)]}
    return {'v': [0 if n == 0 else round(180 * t, 1)]}
