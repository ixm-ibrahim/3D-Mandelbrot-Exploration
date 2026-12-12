# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 8, "one test for every point of space". Run by cslide.py:

    python ..\\cslide.py c6               the whole slide          python ..\\cslide.py c6 --only 0,15,35    a first look

The test is lie.py's: part B's sphere test, and a point that is not kept is rotated a quarter about one of the three
lines of a bulb (its spine, its arm, its upright: slide 2) and is asked again, in the way of standing bulbs upright
that is picked (wish.WAY).

WHAT IS DRAWN. The solids are the manual approach's pieces: the flat fractal, every chain of up to ROUNDS bulbs
stood upright (wish.py) and the lines across (across.py), swollen as part B's sphere test swells them. The points
kept after n quarters about spines are the points of the chains of n bulbs, because lying down is standing upright
taken back (lie._once); the points kept after a quarter about an arm or an upright are the points of a line across,
because across.back is across.put taken back. They are drawn from the pieces, not from a grid of space, so that they
are as fine as the other slides' solids. The pictures hold no words and no numbers.

The six steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal, thin
    1  it swells into part B's shape: the points that are kept at once
    2  every bulb's vertical bulbs rise (chains of one bulb): kept after a quarter about a spine
    3  every bulb's line across comes in (the middle bulb's is rotated in, then the others appear, the largest
       bulb's first): kept after a quarter about an arm or an upright
    4  the picture comes close to the bulb slide 4 goes close to; the bulbs on bulbs rise (chains of two), and the
       lines across of the bulbs of the first upright copies come with them
    5  the chains of three rise; the picture goes back to the whole fractal
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C
import across as AC

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('swell', 12),),
    2: (('rise', 14),),
    3: (('across', 14),),
    4: (('closer', 12), ('rise', 12)),
    5: (('rise', 10), ('out', 12)),
}
BOARD = C.Board(PARTS)
ROUNDS = 3                           # the chains have at most this many bulbs (as slide 4)
VERSION = 'c6 9'


def F2(): return C._module(os.path.join(HERE, '..', 'c2'), 'frames')          # slide 4: the bulb it goes close to, and its close view


def state(i):
    """what frame i shows: near (0 the whole fractal, 1 close to slide 4's bulb), flat (how swollen the flat fractal
    is), rise (how far the chains of one, two and three bulbs have risen), across (how far the lines across have
    come on their quarter: None, not there)"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'near': 0.0, 'flat': 0.0, 'rise': (0.0, 0.0, 0.0), 'across': None}
    if n == 1: st['flat'] = C.ease(t)
    elif n == 2: st.update(flat=1.0, rise=(C.ease(t), 0.0, 0.0))
    elif n == 3: st.update(flat=1.0, rise=(1.0, 0.0, 0.0), across=C.ease(t))
    elif n == 4: st.update(flat=1.0, near=t if name == 'closer' else 1.0, rise=(1.0, C.ease(t) if name == 'rise' else 0.0, 0.0), across=1.0)
    elif n == 5: st.update(flat=1.0, near=1.0 if name == 'rise' else 1.0 - t, rise=(1.0, 1.0, C.ease(t) if name == 'rise' else 1.0), across=1.0)
    return st


def view(k, st): return F2().view(k, st['near']) if st['near'] > 0 else W.View(k)


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    v = view(k, st); Sc = W.Scene(k, v); Sc.swell_to(1.0); G = Sc.G; Sc.flat(st['flat'])
    if st['rise'][0] > 0:
        for ch in W.chains(G, ROUNDS):
            r = st['rise'][len(ch) - 1]
            if r > 0: Sc.piece(ch, [1.0] * (len(ch) - 1) + [r], [1.0] * (len(ch) - 1) + [r])
    if st['across'] is not None:
        # the middle bulb's line is rotated in over the first half of the step, as slide 2 shows it; then the other
        # bulbs' lines come, the largest bulb's first, each where it stands (a piece on its way round is another solid
        # in every frame, a piece that stands is one)
        t = st['across']; lines = AC.bulbs_of(G, Sc.way, depth=2 if st['rise'][1] >= 1.0 else 1); rest = [ch for ch in lines if ch != (G['mid'],)]
        if (G['mid'],) in lines: AC.put(Sc, (G['mid'],), turn=min(1.0, 2.0 * t))
        for n, ch in enumerate(rest):
            if t >= 1.0 or 2.0 * t - 1.0 >= (n + 1.0) / len(rest) - 1e-9: AC.put(Sc, ch)
    img = B.frame(); img.alpha_composite(Sc.image())
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: what they share is worked out once"""
    W.geo(k); F2().target(k)
