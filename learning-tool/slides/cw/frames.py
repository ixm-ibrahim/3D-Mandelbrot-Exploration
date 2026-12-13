# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 2, "three ways to stand a bulb upright". Run by cslide.py (one folder up):

    python ..\\cslide.py cw               the whole slide, way 1       python ..\\cslide.py cw --way 2     Twisted in way 2
    python ..\\cslide.py cw --only 0,9,40 --way 3      a first look at a way

Every frame is placed by hand with wish.py, as on slide 1: nothing here follows a rule of squaring. The way bulbs are
stood upright in is wish.WAY, which cslide.py sets for the run (--way): the frames are the same in every way but for
where the upright bulbs stand, so the page can show the same frame in the way the reader picks.

The red lines: of the bodies of the spine with a line of STRETCH_LEAST or longer, some pairs of partner points
(wish.pairs), each pair joined by the straight stretch between its two points. When the bodies are stood upright,
the two points stand up with their body, and the line between them goes over into the straight line between them in
the upright surface: slanted where the one stands further along the own line than the other, upright where they
stand over the same place of it.

The five steps (the numbers of frames are the same for the three fractals and the three ways):
    0  one frame: the flat fractal from straight above, with the lines of the bodies of the spine
    1  the red lines come in, with a dot at each of their ends
    2  the eye comes down to 38 degrees; then every body of the spine, with all that hangs on its sides, is stood
       upright on its line, and the red lines with it
    3  the eye comes down further, until the upright bodies are seen face on
    4  the eye goes back up while the lines go; the flat fractal and what stands upright swell together; then the
       line across (slide 1; across.py) comes in on every bulb that is big enough, the largest bulb's first, laid by
       the way of the run. It comes when all is swollen: while it swelled, a page would hold its bodies once for
       every frame (cslide.blends). On a finer grid than the pictures' it is not worked out: the last picture draws
       nothing there (cslide.py --tiles 4: it has no tiles of that grid, and the 3D view shows the next finest)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C
import custom
import across as AC

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('pairs', 8), ('hold', 2)),
    2: (('eye', 12), ('rotate', 22), ('hold', 2)),
    3: (('side', 12), ('hold', 2)),
    4: (('back', 10), ('swell', 16), ('across', 8), ('hold', 2)),
}
BOARD = C.Board(PARTS)
EYE_TOP, EYE_LOW, EYE_SIDE = 90.0, float(W.EYE), 5.0
SURFACE_LEAST = 0.1                  # bodies of the spine with a line shorter than this get no line drawn (they are stood upright all the same)
STRETCH_LEAST = 0.5                  # the bodies of the spine with a line of this or longer get red lines
STRETCH_EVERY = 4                    # of the partner points wish.pairs finds, every so many-th pair gets one
STRETCH_PLACES = 24                  # a red line is drawn through this many places
RED = (176, 52, 44)                  # the colour of the lines between partner points
VERSION = 'cw 3'


def state(i):
    """what frame i shows: the eye's height, how far the bodies are stood up (None: not at all), how swollen
    everything is, how strong the own lines and the red lines are drawn, across (the share of the lines across that
    are there, the largest bulb's first; None: none)"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'el': EYE_LOW, 'turn': None, 'a': 0.0, 'lines': 1.0, 'red': 1.0, 'across': None}
    if n == 0: st.update(el=EYE_TOP, red=0.0)
    elif n == 1: st.update(el=EYE_TOP, red=t if name == 'pairs' else 1.0)
    elif n == 2:
        if name == 'eye': st.update(el=EYE_TOP + (EYE_LOW - EYE_TOP) * C.ease(t))
        else: st.update(turn=C.ease(t) if name == 'rotate' else 1.0)
    elif n == 3: st.update(turn=1.0, el=EYE_LOW + (EYE_SIDE - EYE_LOW) * (C.ease(t) if name == 'side' else 1.0))
    else:
        st.update(turn=1.0)
        if name == 'back': st.update(el=EYE_SIDE + (EYE_LOW - EYE_SIDE) * C.ease(t), red=1.0 - t, lines=1.0 - t)
        else: st.update(red=0.0, lines=0.0, a=C.ease(t) if name == 'swell' else 1.0, across=None if name == 'swell' else (t if name == 'across' else 1.0))
    return st


_stretches = {}


def stretches(k):
    """the red lines of fractal k, flat: [(body, the point on the right of the body's line, its partner on the left)]"""
    if k not in _stretches:
        G = W.geo(k); out = []
        for b in W.spine(G):
            if G['bodies'][b]['long'] < STRETCH_LEAST: continue
            K = W.pairs(G, b)
            if K is None: continue
            for i in range(STRETCH_EVERY, len(K['x']) - 1, STRETCH_EVERY): out.append((b, complex(K['zr'][i]), complex(K['zl'][i])))
        _stretches[k] = out
    return _stretches[k]


def red_line(Sc, b, zr, zl, turn, out):
    """the line between two partner points of body b while the body is stood up by `turn`, `out` out of its surface:
    flat it is the straight stretch between them; upright the straight line between them in the upright surface;
    between the two it goes over from the one into the other, always on the body -> (plate places, heights)"""
    u = np.linspace(0.0, 1.0, STRETCH_PLACES); s0, b0, s1, b1 = Sc.own_at(b, zr + (zl - zr) * u)
    sm, bm = Sc.flat_of(b, s1[0] + (s1[-1] - s1[0]) * u, b1[0] + (b1[-1] - b1[0]) * u)     # the places of the body that the upright line runs over
    return Sc.on_surface(b, s0 + turn * (sm - s0), b0 + turn * (bm - b0), turn, out)


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    if st['across'] and B.GRID > 1: return B.frame()
    v = W.View(k, st['el']); Sc = W.Scene(k, v); Sc.swell_to(1.0); G = Sc.G; Sc.flat(st['a']); turn = st['turn'] or 0.0; up = W.PLATE / 2.0 + 0.002
    if turn > 0:
        for b in W.spine(G): Sc.copy((b,), turn, st['a'])
    if st['across']:
        try:
            chains = AC.bulbs_of(G, Sc.way)
            for ch in chains[:int(math.ceil(st['across'] * len(chains) - 1e-9))]: AC.put(Sc, ch, st['a'])
        except Exception:
            if k != custom.K: raise              # a fractal of the reader's own on which across.py cannot lay the line goes without it
    img = B.frame(); img.alpha_composite(Sc.image())
    if st['lines'] > 0:
        for zz, reach, ids in W.surfaces(G, SURFACE_LEAST): Sc.curve(img, zz, up, W.LINE, 2.2, st['lines'], slack=W.PLATE)
    if st['red'] > 0:
        for b, zr, zl in stretches(k):
            for side in (1.0, -1.0):                                         # on both faces of the plate, and of the body that stands
                q, h = red_line(Sc, b, zr, zl, turn, side * up)
                Sc.curve(img, q, h, RED, 1.8, st['red'])
                for i in (0, -1): Sc.dot(img, q[i], h[i], RED, 3.0, st['red'])
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: what they share is worked out once"""
    W.geo(k); stretches(k)
