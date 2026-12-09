# -*- coding: utf-8 -*-
"""frames.py : the pictures of part A's slide 3, "squaring a disc": step 3 of the frame page (frame.html), taken by
arec.py. Run by cslide.py (one folder up):   python ..\\cslide.py a3

The steps:
    0  the painted disc, opened at 60 degrees
    1  it is stretched round: the slider "Stretch the disc, then press it flat" from 0 to 50
    2  it is pressed flat: the same slider from 50 to 100
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C
import arec as A

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: (('stretch', 28),), 2: (('press', 24),)}
BOARD = C.Board(PARTS)


def setting(k, i):
    """what the frame page is set to for frame i (see arec.py)"""
    n, name, j, c = BOARD.where(i); t = C.ease(j / float(c))
    return {'v': [0 if n == 0 else int(round(50 * t)) if n == 1 else 50 + int(round(50 * t)), 60]}


R = A.Rec(HERE, S.STEP, BOARD, setting)


def draw(k, i): return R.draw(k, i)


def prepare(k): R.prepare(k)
