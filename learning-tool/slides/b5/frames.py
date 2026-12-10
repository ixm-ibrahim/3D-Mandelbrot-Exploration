# -*- coding: utf-8 -*-
"""frames.py : part B's slide "The two ends" in the form of cslide.py, for its page with the 3D view

    python ..\\cslide.py b5            the shapes of every frame, the finer solids, and the page two-ends-slide.html
    python ..\\cslide.py b5 --look     the same, and the page is looked at in a headless browser

The frames are those of ..\\s5\\frames.py, built from its own two pictures (point_frame and stack_frame): the same
steps, the same frames, the same pieces of base.py and more.py. While cslide.py records the shapes of a frame, the
pieces put their shapes of space on its list (..\\bspace.py) and draw as well, because the slide finds the places of
its labels on the drawn picture. The first part of step 3 is the blend of two pictures in the old slide: here the
shapes of the one go as the shapes of the other come. The height gauge is not a shape of space and is not shown."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import more as M
import cslide as C
import bspace as BS

S = C.words(HERE)
BS.install(); BS.DRAW = True
OLD = BS.load('s5')
PARTS = OLD.PARTS
BOARD = C.Board(PARTS)
if BOARD.n != OLD.NFRAMES: raise SystemExit('b5: the frames of s5 are counted otherwise')
ALL = {'verdict': 1.0, 'stays': 1.0, 'flies': 1.0}


def state(i): return {'i': int(i), 'labels': {}}


_READY = set()


def _ready(k):
    """the places of the slide's own two labels are found on pictures drawn for that alone: not while shapes are recorded"""
    if k in _READY: return
    import wish as W
    was, W.REC = W.REC, None
    try: OLD.own_label(k, 'flat'); OLD.own_label(k, 'last')
    finally: W.REC = was
    _READY.add(k)


def picture(k, st, labels=True):
    """frame st['i'] of fractal k (RGBA at drawn size); while shapes are recorded, its shapes go on wish.REC"""
    i = st['i']; s = OLD.state(i); n = M.N[k]; _ready(k)
    with BS.live():
        if 'point' in s: return OLD.point_frame(k, OLD.height_of(k, i), s['labels'], s['line'])
        if 'cross' in s:
            t = s['cross']
            with BS.fade(1.0 - t): img = OLD.point_frame(k, n['top'], ALL)
            with BS.fade(t): OLD.stack_frame(k, 0.0)
            return img
        return OLD.stack_frame(k, None if s['rising'] is None else n['peak'] * s['rising'], s['label'])


def draw(k, i): return OLD.draw(k, i)


def prepare(k): B.shape(k); M.edge(k); _ready(k)
