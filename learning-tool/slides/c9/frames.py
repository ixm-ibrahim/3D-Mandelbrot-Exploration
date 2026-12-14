# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 9, the Mandelbrot set with vertical bulbs. Run by cslide.py (one folder up):

    python ..\\cslide.py c9 --way 2      the shapes of the menu's second inflation (and so for 3 to 5)
    python ..\\cslide.py c9              the shapes of the first inflation, the finer solids, and the page

Before: python ..\\mset.py (the flat shape and the count of every option on it), as for ..\\b10.

Slide 8's pieces (..\\c6\\frames.py), for the one flat shape mset.py keeps as the row 9 of base's table. What that
shape needs of its own is in three places:
    ..\\mlines.py     its bulbs' spines and the partner points of their edges. The three fractals' are found by steps
                     back through the formula; this shape has none (every point is its own c). They are found from
                     how strongly each bulb's cycle pulls in.
    ..\\wish.py       _own_bodies: its bulbs are told apart by how many iterations bring a point back (the grid
                     cannot part them where one hangs on another); pairs: the partner points come from mlines.py.
    here             the inflation is the page's one menu (cslide.py's ways: wish.WAY is the inflation's number), and
                     the bulbs are stood upright by approach 3 in every picture (APPROACH).

The four steps:
    0  one frame: the Mandelbrot set with the inflation picked
    1  its vertical bulbs rise: the copies about the spines of the bulbs along the x-axis
    2  the line across of slide 1 (..\\across.py), on every bulb: the heart's is rotated in over the first half of
       the step (its 90 bulbs are its top and bottom bulbs, where its cycle pulls a third of the way round:
       ..\\mlines.py), then the other bulbs' lines come, the largest bulb's first, each where it stands
    3  a copy rises about the spine of every other bulb, then of every bulb of the copies, then of every bulb of those
"""
import os, sys, math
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
PARTS = {0: (('still', 1),), 1: (('up', 12),), 2: (('line', 14),), 3: (('one', 8), ('two', 8), ('three', 8))}
BOARD = C.Board(PARTS)
ROUNDS = 3                           # how many bodies a chain has at most
APPROACH = 3                         # how a bulb is stood upright (wish.WAYS): what slide 8 settles on
EYE = 25.0                           # the eye stands this many degrees above the plate,
ROUND = 35.0                         # and this many round to the side: the upright bulbs are seen from the side
HEART_MESH = 0.2                     # the heart is the largest bulb by far and its line's body smooth: the 3D view's surface of it takes every fifth of the places a side bulb's takes (across.FIN_MESH: every third)
VERSION = 'c9 4'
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
    """what frame i shows: up (how far the vertical bulbs of the x-axis have risen), line (how far the lines across
    have come: None, not there), rise (how far the copies about the other bulbs, the chains of two and the chains
    of three have risen)"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'n': n, 'up': 0.0 if n == 0 else 1.0, 'line': None, 'rise': (0.0, 0.0, 0.0), 'labels': {}}
    if n == 1: st['up'] = C.ease(t)
    elif n == 2: st['line'] = C.ease(t)
    elif n == 3: st.update(line=1.0, rise={'one': (C.ease(t), 0.0, 0.0), 'two': (1.0, C.ease(t), 0.0), 'three': (1.0, 1.0, C.ease(t))}[name])
    return st


def picture(k, st, labels=True):
    """the frame in the state st (RGBA at drawn size)"""
    H, only = heights(k, option_now()); Sc = W.Scene(k, W.View(k, EYE, az=ROUND)); Sc.way = APPROACH; Sc.swell_to(1.0); Sc.heights = H; G = Sc.G
    if W.ZOOM is not None and only is not None: Sc.fine = lambda X, Y, ask, o=option_now(): OS.fine_tops(k, o, X, Y, ask)
    Sc._piece((), (), 1.0, only)
    first = [(b,) for b in W.spine(G)]
    if st['up'] > 0:
        for ch in first: Sc.copy(ch, st['up'], st['up'], only=only)
    if st['line'] is not None and st['line'] > 0:
        # the heart's line is rotated in over the first half of the step; then the other bulbs' lines come, the largest
        # bulb's first, each where it stands (a piece on its way is another solid in every frame, a piece that stands is one)
        t = st['line']; heart = int(R.look(G, G['full'], np.array([0j]), 0)[0]); lines = AC.bulbs_of(G, APPROACH); rest = [ch for ch in lines if ch != (heart,)]
        if (heart,) in lines: AC.put(Sc, (heart,), turn=min(1.0, 2.0 * t), mesh=HEART_MESH)
        for ch in rest[:int(math.ceil(min(1.0, max(0.0, 2.0 * t - 1.0)) * len(rest) - 1e-9))]: AC.put(Sc, ch)
    if st['rise'][0] > 0:
        for ch in W.chains(G, ROUNDS):
            r = st['rise'][len(ch) - 1]
            if ch not in first and r > 0: Sc.piece(ch, [1.0] * (len(ch) - 1) + [r], [1.0] * (len(ch) - 1) + [r], only=only)
    img = B.frame(); img.alpha_composite(Sc.image())
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: the flat shape and its bulbs are worked out once"""
    MS.shape(); G = W.geo(k); AC.bulbs_of(G, APPROACH)
