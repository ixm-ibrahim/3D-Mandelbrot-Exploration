# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 9, the mix of an inflation of part B with an approach to the vertical
bulbs. Run by cslide.py (one folder up):

    python ..\\cslide.py c7 --way 2      the shapes of the second pair of choices (and so for 3 to 15: see below)
    python ..\\cslide.py c7              the shapes of the first pair, and the page

Before: the counted shapes of part B's options (..\\pickshape.py, ..\\pairshape.py), as for ..\\b9.

The page has two menus (cslide.py: WAYS and WAY2). cslide.py numbers the pairs of their choices: (the inflation - 1) * 3
+ the approach, and sets wish.WAY (the approach) and wish.WAY2 (the inflation) for the run.

Everything is placed by the manual approach, as on slide 4 (..\\c2\\frames.py): the copies of the bulbs are stood upright
with wish.py, three rounds. What is new is how thick they are. A solid of wish.py is a part of the flat fractal's
grid that is as thick over each place as Scene.heights says. On slides 1 to 8 that is the place's distance to the
fractal's edge (part B's whole circle, never reset). Here it is the height of the inflation picked: how high its
counted shape stands over the place (optshape.field, from every place of the grid). A copy is inflated like the part
of the flat fractal it is a copy of. Where the inflation keeps nothing over a place of the flat fractal, the place is
left out of every solid.

The four steps, one frame each:
    0  the flat fractal with the inflation picked
    1  and its vertical bulbs: the copies about the spines of the middle row of bulbs (the last picture of slide 3)
    2  and the yz line of slide 2 (..\\cy), on the bulb skin.yz_bulbs names: the bulb laid across itself, as high as the
       inflation picked stands (skin.put_yz_all; its head says with which approaches there is a line: yz_way)
    3  and a copy about the spine of every bulb of those copies, and of every bulb of those (the last picture of slide 4)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C
import optshape as OS
import skin

S = C.words(HERE)
PARTS = {0: (('still', 1),), 1: (('up', 1),), 2: (('line', 1),), 3: (('all', 1),)}
BOARD = C.Board(PARTS)
ROUNDS = 3                           # how many bodies a chain has at most
VERSION = 'c7 2'
_heights = {}


def option_now():
    """the inflation that is recorded: the page's second menu numbers them from 1 (wish.WAY2, set by cslide.py)"""
    return S.OPTIONS[min(len(S.OPTIONS), max(1, int(getattr(W, 'WAY2', 1)))) - 1]


def heights(k, option):
    """(how high the inflation stands over each place of the flat fractal's grid, the places it stands over at all;
    None: every place of the flat fractal). While a view is worked out finer (wish.ZOOM) no count is read: the
    heights are worked out afresh, coarsely (optshape.fresh_field), and picture() gives the Scene the finer ones."""
    zoom = W.ZOOM is not None
    if (k, option, zoom) not in _heights:
        G = W.geo(k)
        if option == 'circle': got = (G['far'], None)                       # as on slides 1 to 8 (Scene.swell_to(1))
        else:
            if zoom: mem, up = OS.fresh_field(k, option)
            else:
                s = W.MESH_STRIDE; W.MESH_STRIDE = 1                         # the counted shape over every place of the grid, not only over those the 3D view takes
                try: mem, up = OS.field(k, option)
                finally: W.MESH_STRIDE = s
            if up.shape != G['inside'].shape: raise SystemExit('fractal %d: the counted shape of %s is of another grid than the flat fractal' % (k, option))
            H = np.where(G['inside'] & mem, up, 0.0).astype(np.float32); got = (H, G['inside'] & (H > 0))
        _heights.clear(); _heights[(k, option, zoom)] = got                  # (one at a time: a run is of one fractal and one inflation)
    return _heights[(k, option, zoom)]


def ZOOM_BUDGET(k):
    """a view worked out finer: from how many places at most (zoom.py). The whole circle needs no judging."""
    return None if option_now() == 'circle' else OS.ZOOM_BUDGET


def state(i):
    n, name, j, c = BOARD.where(i)
    return {'n': n, 'labels': {}}


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    H, only = heights(k, option_now()); Sc = W.Scene(k, W.View(k, W.EYE)); Sc.swell_to(1.0); Sc.heights = H; G = Sc.G
    if W.ZOOM is not None and only is not None: Sc.fine = lambda X, Y, ask, o=option_now(): OS.fine_tops(k, o, X, Y, ask)
    Sc._piece((), (), 1.0, only)
    first = [(b,) for b in W.spine(G)]
    if st['n'] >= 1:
        for ch in first: Sc.copy(ch, 1.0, 1.0, only=only)
    if st['n'] >= 2: skin.put_yz_all(Sc)
    if st['n'] >= 3:
        for ch in W.chains(G, ROUNDS):
            if ch not in first: Sc.piece(ch, [1.0] * len(ch), [1.0] * len(ch), only=only)
    img = B.frame(); img.alpha_composite(Sc.image())
    return img


def draw(k, i): return picture(k, state(i))


def line_way(k, way):
    """the approach the yz line is laid by for the page's pair of choices `way` (cslide.py numbers them: (the
    inflation - 1) * 3 + the approach) -> None: that pair has no line (skin.yz_way)"""
    G = W.geo(k); return skin.yz_way(G, G['mid'], (int(way) - 1) % len(S.WAYS) + 1)


def lines(k, way):
    """the lines of the slide's own for fractal k and the pair of choices `way`: the step of the yz line says
    whether the approach picked has one"""
    if line_way(k, way) is None: return {2: S.NO_LINE}
    return {}


def prepare(k):
    """before the frames are drawn by several processes: the solid's pieces are worked out once"""
    G = W.geo(k)
    for b in skin.yz_bulbs(G, W.WAY): skin.yz_parts(G, b, skin.yz_way(G, b, W.WAY))
