# -*- coding: utf-8 -*-
"""frames.py : part B's slide "Every point its own c" (the Mandelbrot set) in the form of cslide.py, for its page with the 3D view

    python ..\\cslide.py b10 --way 2     the shapes of the menu's second option (and so for 3 to 12)
    python ..\\cslide.py b10             the shapes of the first option, the finer solids, and the page its-own-c-slide.html
    python ..\\cslide.py b10 --look      the same, and the page is looked at in a headless browser

Before: python ..\\mset.py (the flat shape and the count of every option on it).

As ..\\b9\\frames.py, for the one flat shape mset.py keeps as the row 9 of base's table: the twelve options are the
choices of the page's menu (cslide.py's ways), the old slide's three views are the steps:
    0  the shape: the counted shape itself (..\\optshape.py), whole, with a label at its highest place
    1  from the side: the eye comes down to 0; then only a thin slice along the cut through the middle stays, with
       the shape without a reset on the same cut as a blue line
    2  from above: the whole shape again, the eye goes up to straight above

What is not as in the old slide, and why: see ..\\b9\\frames.py (the last three points); and the menu opens on its
first option, the old slide on its second."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import more as M
import wish as W
import cslide as C
import bspace as BS
import pickshape as PS
import pairshape as PQ
import mset as MS
import optshape as OS

S = C.words(HERE)
BS.install()
MS.shape()
OLD = BS.load('s10')
SO = OLD.S
K = S.K
COLOURS = OS.COLOURS
PARTS = {0: (('still', 1),),
         1: (('eye', 8), ('line', 2)),
         2: (('up', 8),)}
BOARD = C.Board(PARTS)

_facts = {}


def option_now():
    """the option that is recorded: the page's menu numbers them 1 to 12 (cslide.py's ways)"""
    return S.OPTIONS[min(len(S.OPTIONS), max(1, int(getattr(W, 'WAY', 1)))) - 1]


def state(i): return {'i': int(i), 'labels': {}}


def facts(key):
    """the counted facts the old slide's lines are chosen by (..\\s10\\frames.facts_of)"""
    if key not in _facts: _facts[key] = OLD.facts_of(MS, PQ, PS, key)
    return _facts[key]


def lines(k, way):
    """the old slide's line for the menu's choice `way` in each of the three views (..\\s10\\slide_common: option_line
    and what a view adds), parted at the colon as on the old page"""
    i = int(way) - 1; f = facts(S.OPTIONS[i]); t = SO.option_line(i, f)
    above = S.ABOVE_OUTSIDE if SO.more(i, 2, f) else ''
    return {0: SO.line_parts(t), 1: SO.line_parts(t + SO.more(i, 1, f)), 2: SO.line_parts(t + above)}


# ====================================================================================================== one frame
def picture(k, st, labels=True):
    """the shapes of frame st['i'] go on wish.REC (while shapes are recorded; nothing is drawn here)"""
    with BS.live(): return _shapes(k, st['i'])


def _shapes(k, i):
    n, part, j, c = BOARD.where(i); t = j / float(c); last = j == c; img = B.frame()
    if not BS.on(): return img
    key = option_now(); fine = W.ZOOM is not None       # a view is worked out finer (zoom.py): the solids only, and nothing that reads a count
    f = None if fine else facts(key)
    if n == 0:
        v = OS.view(k, PS.EYE); BS.see(v); OS.put(k, key)
        if not fine: OS.labels(k, key, v, f['top'])
    elif n == 1:
        r, behind, on_it = BS.cut_rows(k)
        v = OS.view(k, PS.EYE * (1.0 - B.ease(t)) if part == 'eye' else 0.0); BS.see(v)
        if part == 'eye': OS.put(k, key)
        else:
            OS.put(k, key, only=on_it, tag='opt slice')
            if key != 'circle': OS.six_line(k, key, v, t)
            if last and not fine:
                OS.labels(k, key, v, f['cut_top'], only=on_it)
                if key != 'circle': OS.six_label(k, key, v, text=MS.TEXT_NO_RESET)
    else:
        v = OS.view(k, PS.EYE + (90.0 - PS.EYE) * B.ease(t)); BS.see(v); OS.put(k, key)
    return img


def draw(k, i):
    """this slide has no drawn pictures of its own (the old slide's are ..\\pairshape.py's): an empty frame"""
    return B.frame()


def ZOOM_BUDGET(k):
    """a view worked out finer: from how many places at most (zoom.py). The whole circle needs no judging."""
    return None if option_now() == 'circle' else OS.ZOOM_BUDGET


def prepare(k): MS.shape(); M.edge(k); M.N[k]
