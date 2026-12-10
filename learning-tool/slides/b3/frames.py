# -*- coding: utf-8 -*-
"""frames.py : part B's slide "the point gets a sphere" in the form of cslide.py, for its page with the 3D view

    python ..\\cslide.py b3            the shapes of every frame, the finer solids, and the page sphere-slide.html
    python ..\\cslide.py b3 --look     the same, and the page is looked at in a headless browser
    python ..\\cslide.py b3 --only 0,51,102      trial pictures (the old slide's own drawing) into ftrial\\<k>\\

The frames are those of ..\\s3\\frames.py, drawn by its own draw(): the same steps, the same frames, the same
pieces of base.py and warp.py. While cslide.py records the shapes of a frame, the pieces put their shapes of space on its list
instead of drawing (..\\bspace.py), so the page shows every frame in the 3D view."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import cslide as C
import bspace as BS

S = C.words(HERE)
BS.install()
OLD = BS.load('s3')
PARTS = OLD.PARTS
BOARD = C.Board(PARTS)
if BOARD.n != OLD.NFRAMES: raise SystemExit('b3: the frames of s3 are counted otherwise')


def state(i): return {'i': int(i), 'labels': {}}


def picture(k, st, labels=True):
    """frame st['i'] of fractal k (RGBA at drawn size); while shapes are recorded, its shapes go on wish.REC"""
    with BS.live(): return OLD.draw(k, st['i'])


def draw(k, i): return OLD.draw(k, i)


def prepare(k): B.shape(k)
