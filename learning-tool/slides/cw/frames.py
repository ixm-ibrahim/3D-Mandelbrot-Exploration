# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 2, "three ways to stand a bulb upright". Run by cslide.py (one folder up):

    python ..\\cslide.py cw               the whole slide, way 1       python ..\\cslide.py cw --way 2     Twisted in way 2
    python ..\\cslide.py cw --only 0,9,40 --way 3      a first look at a way

Every frame is placed by hand with wish.py, as on slide 1: nothing here follows a rule of squaring. The way bulbs are
stood upright in is wish.WAY, which cslide.py sets for the run (--way): the frames are the same in every way but for
where the upright bulbs stand, so the page can show the same frame in the way the reader picks.

The red lines: of the bodies of the spine with a line of STRETCH_LEAST or longer, some pairs of partner points
(wish.pairs), each pair joined by the bulb's ARM through the two (arms.py): the bulb's own straight line between
them, of which the arm of slide 5, through the two 90 bulbs, is one. On the Basilica and the Rabbit the arms cross
the spine at a right angle; on Twisted they cross it at a slant, as its arm does. When the bodies are stood upright,
every place of an arm stands up with its body, as the approach of the run puts it: an arm whose two ends come to
stand one over the other has its bulbs on top over the bulbs underneath. Approach 3 stands every arm up as one
straight upright line (wish.py: WAY 3): there an arm's places go straight to their shares of that line
(wish.arm_stands), and the bulb's own places follow the arms. (A pair whose arm is not found, or a fractal of the
reader's own without one, gets the straight stretch between the two points.)

The five steps (the numbers of frames are the same for the three fractals and the three ways):
    0  one frame: the flat fractal from straight above, with the lines of the bodies of the spine
    1  the red arms come in, with a dot at each of their ends
    2  the eye comes down to 38 degrees; then every body of the spine, with all that hangs on its sides, is stood
       upright on its line, and the red arms with it
    3  the eye comes down further, until the upright bodies are seen face on
    4  the eye goes back up while the lines go; the flat fractal and what stands upright swell together. (The line
       across is not laid here: the slide is about the vertical bulbs alone, and slide 3 lays it on this picture.)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import arms as AR
import cslide as C

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('pairs', 8), ('hold', 2)),
    2: (('eye', 12), ('rotate', 22), ('hold', 2)),
    3: (('side', 12), ('hold', 2)),
    4: (('back', 10), ('swell', 16), ('hold', 2)),
}
BOARD = C.Board(PARTS)
EYE_TOP, EYE_LOW, EYE_SIDE = 90.0, float(W.EYE), 5.0
SURFACE_LEAST = 0.1                  # bodies of the spine with a line shorter than this get no line drawn (they are stood upright all the same)
STRETCH_LEAST = 0.5                  # the bodies of the spine with a line of this or longer get red arms
STRETCH_EVERY = 4                    # of the partner points wish.pairs finds, every so many-th pair gets one
RED = (176, 52, 44)                  # the colour of the arms between partner points
VERSION = 'cw 6'


def state(i):
    """what frame i shows: the eye's height, how far the bodies are stood up (None: not at all), how swollen
    everything is, how strong the own lines and the red lines are drawn"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'el': EYE_LOW, 'turn': None, 'a': 0.0, 'lines': 1.0, 'red': 1.0}
    if n == 0: st.update(el=EYE_TOP, red=0.0)
    elif n == 1: st.update(el=EYE_TOP, red=t if name == 'pairs' else 1.0)
    elif n == 2:
        if name == 'eye': st.update(el=EYE_TOP + (EYE_LOW - EYE_TOP) * C.ease(t))
        else: st.update(turn=C.ease(t) if name == 'rotate' else 1.0)
    elif n == 3: st.update(turn=1.0, el=EYE_LOW + (EYE_SIDE - EYE_LOW) * (C.ease(t) if name == 'side' else 1.0))
    else:
        st.update(turn=1.0)
        if name == 'back': st.update(el=EYE_SIDE + (EYE_LOW - EYE_SIDE) * C.ease(t), red=1.0 - t, lines=1.0 - t)
        else: st.update(red=0.0, lines=0.0, a=C.ease(t) if name == 'swell' else 1.0)
    return st


_stretches = {}


def stretches(k):
    """the red arms of fractal k, flat: [(body, the arm's places on the plate, from the partner point on the right of
    the body's line to its partner on the left, the arm's row of wish.pairs, the share of the arm's length each
    place lies at (None: a straight stretch, the arm is not found))]"""
    if k not in _stretches:
        G = W.geo(k); out = []
        for b in W.spine(G):
            if G['bodies'][b]['long'] < STRETCH_LEAST: continue
            K = W.pairs(G, b)
            if K is None: continue
            rows = list(range(STRETCH_EVERY, len(K['x']) - 1, STRETCH_EVERY))
            try: A = AR.of(G, b, rows, shares=True) or {}
            except Exception: A = {}                                         # a fractal of the reader's own whose arms are not found: straight stretches
            for i in rows: out.append((b,) + (A[i] if i in A else (complex(K['zr'][i]) + (complex(K['zl'][i]) - complex(K['zr'][i])) * np.linspace(0.0, 1.0, AR.PLACES), None)) + (i,))
        _stretches[k] = out
    return _stretches[k]


def red_line(Sc, b, z, turn, out, lam=None, row=None):
    """the arm z of body b (plate places) while the body is stood up by `turn`, `out` out of its surface: every place
    of it goes where the scene's approach puts that place of the body. Approach 3 stands an arm up as one straight
    upright line (wish.arm_stands): there the places go to their shares lam of that line -> (plate places, heights)"""
    if turn <= 0: return z, np.full(len(z), float(out))
    s0, b0, s1, b1 = Sc.own_at(b, z); stands = W.arm_stands(Sc.G, b, Sc.way, row, lam) if lam is not None else None
    return Sc.on_surface(b, s0, b0, turn, out, stands)


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    v = W.View(k, st['el']); Sc = W.Scene(k, v); Sc.swell_to(1.0); G = Sc.G; Sc.flat(st['a']); turn = st['turn'] or 0.0; up = W.PLATE / 2.0 + 0.002
    if turn > 0:
        for b in W.spine(G): Sc.copy((b,), turn, st['a'])
    img = B.frame(); img.alpha_composite(Sc.image())
    if st['lines'] > 0:
        for zz, reach, ids in W.surfaces(G, SURFACE_LEAST): Sc.curve(img, zz, up, W.LINE, 2.2, st['lines'], slack=W.PLATE)
    if st['red'] > 0:
        for b, z, lam, row in stretches(k):
            for side in (1.0, -1.0):                                         # on both faces of the plate, and of the body that stands
                q, h = red_line(Sc, b, z, turn, side * up, lam, row)
                Sc.curve(img, q, h, RED, 1.8, st['red'])
                for i in (0, -1): Sc.dot(img, q[i], h[i], RED, 3.0, st['red'])
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: what they share is worked out once"""
    W.geo(k); stretches(k)
