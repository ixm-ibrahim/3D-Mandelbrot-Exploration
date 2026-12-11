# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 7, "one test for every point of space". Run by cslide.py:

    python ..\\cslide.py c6               the whole slide          python ..\\cslide.py c6 --only 0,15,35    a first look

The test is lie.py's: part B's sphere test, and a point that is not kept lies down round the own line of the bulb under it
and is asked again, in the way of standing bulbs upright that is picked (wish.WAY).

WHAT IS DRAWN. The solids are wish's pieces (the flat fractal and every chain of up to ROUNDS bulbs stood upright,
swollen as part B's sphere test swells them): the points kept after lying down n times are the points of the chains of n
bulbs, because lying down is standing upright taken back (lie._once). They are drawn from the pieces, not from a
grid of space, so that they are as fine as the other slides' solids. The pictures hold no words and no numbers.

The five steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal, thin
    1  it swells into part B's shape: the points that never lie down
    2  every bulb's vertical bulbs rise (chains of one bulb): kept after lying down once
    3  the picture comes close to the bulb slide 3 goes close to; the bulbs on bulbs rise (chains of two)
    4  the chains of three rise; the picture goes back to the whole fractal
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('swell', 12),),
    2: (('rise', 14),),
    3: (('closer', 12), ('rise', 12)),
    4: (('rise', 10), ('out', 12)),
}
BOARD = C.Board(PARTS)
ROUNDS = 3                           # the chains have at most this many bulbs (as slide 3)
VERSION = 'c6 7'


def F2(): return C._module(os.path.join(HERE, '..', 'c2'), 'frames')          # slide 3: the bulb it goes close to, and its close view


def state(i):
    """what frame i shows: near (0 the whole fractal, 1 close to slide 3's bulb), flat (how swollen the flat fractal
    is), rise (how far the chains of one, two and three bulbs have risen)"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'near': 0.0, 'flat': 0.0, 'rise': (0.0, 0.0, 0.0)}
    if n == 1: st['flat'] = C.ease(t)
    elif n == 2: st.update(flat=1.0, rise=(C.ease(t), 0.0, 0.0))
    elif n == 3: st.update(flat=1.0, near=t if name == 'closer' else 1.0, rise=(1.0, C.ease(t) if name == 'rise' else 0.0, 0.0))
    elif n == 4: st.update(flat=1.0, near=1.0 if name == 'rise' else 1.0 - t, rise=(1.0, 1.0, C.ease(t) if name == 'rise' else 1.0))
    return st


def view(k, st): return F2().view(k, st['near']) if st['near'] > 0 else W.View(k)


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    v = view(k, st); Sc = W.Scene(k, v); Sc.swell_to(1.0); G = Sc.G; Sc.flat(st['flat'])
    if st['rise'][0] > 0:
        for ch in W.chains(G, ROUNDS):
            r = st['rise'][len(ch) - 1]
            if r > 0: Sc.piece(ch, [1.0] * (len(ch) - 1) + [r], [1.0] * (len(ch) - 1) + [r])
    img = B.frame(); img.alpha_composite(Sc.image())
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: what they share is worked out once"""
    W.geo(k); F2().target(k)
