# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 10, the Mandelbrot set with vertical bulbs. Run by cslide.py (one folder up):

    python ..\\cslide.py c9 --way 2      the shapes of the menu's second inflation (and so for 3 to 5)
    python ..\\cslide.py c9              the shapes of the first inflation, the finer solids, and the page

Before: python ..\\mset.py (the flat shape and the count of every option on it), as for ..\\b10.

Slide 9's pictures (..\\c7\\frames.py), for the one flat shape mset.py keeps as the row 9 of base's table. What that
shape needs of its own is in three places:
    ..\\mlines.py     its bulbs' spines and the partner points of their edges. The three fractals' are found by steps
                     back through the formula; this shape has none (every point is its own c). They are found from
                     how strongly each bulb's cycle pulls in.
    ..\\wish.py       _own_bodies: its bulbs are told apart by how many iterations bring a point back (the grid
                     cannot part them where one hangs on another); pairs: the partner points come from mlines.py.
    here             the inflation is the page's one menu (cslide.py's ways: wish.WAY is the inflation's number), and
                     the bulbs are stood upright by approach 3 in every picture (APPROACH).

The four steps, one frame each:
    0  the Mandelbrot set with the inflation picked
    1  and its vertical bulbs: the copies about the spines of the bulbs along the x-axis
    2  and the line across of slide 2 (..\\cy; ..\\across.py), on the bulbs whose side bulbs the grid shows: the round
       bulb beside the heart, and the heart (its 90 bulbs hang over its cusp: its arm bends forward to them, and its body is laid like any bulb's)
    3  and a copy about the spine of every bulb of those copies, and of every bulb of those
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C
import mset as MS
import optshape as OS
import skin
import across as AC
import rules as R

S = C.words(HERE)
MS.shape()
PARTS = {0: (('still', 1),), 1: (('up', 1),), 2: (('line', 1),), 3: (('all', 1),)}
BOARD = C.Board(PARTS)
ROUNDS = 3                           # how many bodies a chain has at most
APPROACH = 3                         # how a bulb is stood upright (wish.WAYS): what slide 9 settles on
EYE = 25.0                           # the eye stands this many degrees above the plate,
ROUND = 35.0                         # and this many round to the side: the upright bulbs are seen from the side
HEART_MESH = 0.2                     # the heart is the largest bulb by far and its line's body smooth: the 3D view's surface of it takes every fifth of the places a side bulb's takes (across.FIN_MESH: every third)
VERSION = 'c9 3'
_heights = {}


def option_now():
    """the inflation that is recorded: the page's menu numbers them from 1 (cslide.py's ways: wish.WAY)"""
    return S.OPTIONS[min(len(S.OPTIONS), max(1, int(getattr(W, 'WAY', 1)))) - 1]


def heights(k, option):
    """(how high the inflation stands over each place of the flat shape's grid, the places it stands over at all;
    None: every place of the flat shape). While a view is worked out finer (wish.ZOOM) no count is read: the
    heights are worked out afresh, coarsely (optshape.fresh_field), and picture() gives the Scene the finer ones."""
    zoom = W.ZOOM is not None
    if (k, option, zoom) not in _heights:
        G = W.geo(k)
        if option == 'circle': got = (G['far'], None)
        else:
            if zoom: mem, up = OS.fresh_field(k, option)
            else:
                s = W.MESH_STRIDE; W.MESH_STRIDE = 1                         # the counted shape over every place of the grid, not only over those the 3D view takes
                try: mem, up = OS.field(k, option)
                finally: W.MESH_STRIDE = s
            if up.shape != G['inside'].shape: raise SystemExit('the counted shape of %s is of another grid than the flat shape' % option)
            H = np.where(G['inside'] & mem, up, 0.0).astype(np.float32); got = (H, G['inside'] & (H > 0))
        _heights.clear(); _heights[(k, option, zoom)] = got                  # (one at a time: a run is of one inflation)
    return _heights[(k, option, zoom)]


def ZOOM_BUDGET(k):
    """a view worked out finer: from how many places at most (zoom.py). The whole circle needs no judging."""
    return None if option_now() == 'circle' else OS.ZOOM_BUDGET


def state(i):
    n, name, j, c = BOARD.where(i)
    return {'n': n, 'labels': {}}


def picture(k, st, labels=True):
    """the frame in the state st (RGBA at drawn size)"""
    H, only = heights(k, option_now()); Sc = W.Scene(k, W.View(k, EYE, az=ROUND)); Sc.way = APPROACH; Sc.swell_to(1.0); Sc.heights = H; G = Sc.G
    if W.ZOOM is not None and only is not None: Sc.fine = lambda X, Y, ask, o=option_now(): OS.fine_tops(k, o, X, Y, ask)
    Sc._piece((), (), 1.0, only)
    first = [(b,) for b in W.spine(G)]
    if st['n'] >= 1:
        for ch in first: Sc.copy(ch, 1.0, 1.0, only=only)
    if st['n'] >= 2: AC.put_all(Sc, mesh={int(R.look(G, G['full'], np.array([0j]), 0)[0]): HEART_MESH})
    if st['n'] >= 3:
        for ch in W.chains(G, ROUNDS):
            if ch not in first: Sc.piece(ch, [1.0] * len(ch), [1.0] * len(ch), only=only)
    img = B.frame(); img.alpha_composite(Sc.image())
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: the flat shape and its bulbs are worked out once"""
    MS.shape(); G = W.geo(k); AC.bulbs_of(G, APPROACH)
