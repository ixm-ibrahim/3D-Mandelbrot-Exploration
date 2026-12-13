# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 7, "one test for every point of space". Run by cslide.py:

    python ..\\cslide.py c6               the shapes of the first pair of choices, and the page
    python ..\\cslide.py c6 --way 2       the shapes of the second pair (and so for 3 to 15: see below)
    python ..\\cslide.py c6 --only 0,15,35    a first look

Before: the counted shapes of part B's options (..\\pickshape.py, ..\\pairshape.py), as for ..\\b9.

The test is lie.py's: part B's test for a point (is it inside the flat fractal's inflation?), and a point that is
not kept is rotated a quarter about one of the three lines of a bulb (its spine, its arm, its upright: slide 1) and
is asked again, in the way of standing bulbs upright that is picked (wish.WAY).

THE TWO MENUS (cslide.py: WAYS and WAY2). cslide.py numbers the pairs of their choices: (the inflation - 1) * 3 +
the approach, and sets wish.WAY (the approach) and wish.WAY2 (the inflation) for the run. The inflation is what
part B's test asks about: how high the solid stands over each place of the flat fractal. A solid of wish.py is a
part of the flat fractal's grid that is as thick over each place as Scene.heights says. With the first inflation
that is the place's distance to the fractal's edge (part B's whole circle, never reset: the sphere test). With
another it is how high that inflation's counted shape stands over the place (optshape.field, from every place of
the grid); where it keeps nothing over a place of the flat fractal, the place is left out of every solid. A copy
is inflated like the part of the flat fractal it is a copy of, and so is a line across: that is the test, since a
point lies down to the place it is a copy of and is asked part B's question there.

WHAT IS DRAWN. The solids are the manual approach's pieces: the flat fractal, every chain of up to ROUNDS bulbs
stood upright (wish.py) and the lines across (across.py), as thick as the inflation picked. The points kept after
n quarters about spines are the points of the chains of n bulbs, because lying down is standing upright taken back
(lie._once); the points kept after a quarter about an arm or an upright are the points of a line across, because
across.back is across.put taken back. They are drawn from the pieces, not from a grid of space, so that they are
as fine as the other slides' solids. The pictures hold no words and no numbers.

The six steps (the numbers of frames are the same for the three fractals and for every pair of choices):
    0  one frame: the flat fractal, thin
    1  it swells into part B's shape: the points that are kept at once
    2  every bulb's vertical bulbs (chains of one bulb): kept after a quarter about a spine
    3  every bulb's line across: kept after a quarter about an arm or an upright
    4  the picture comes close to the bulb slide 3 goes close to; the bulbs on bulbs (chains of two), and with them
       the lines across of the bulbs of the first upright copies
    5  the chains of three; the picture goes back to the whole fractal
With the first inflation the bulbs of a step rise, and the middle bulb's line is rotated in. A piece on its way is
another solid in every frame, and the page holds the shapes of fifteen pairs for each fractal: with another
inflation the bulbs and the lines of a step come one after the other, the largest first, each standing as it stays
(one solid, however many frames show it).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C
import optshape as OS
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
ROUNDS = 3                           # the chains have at most this many bulbs (as slide 3)
VERSION = 'c6 10'
_heights = {}


def F2(): return C._module(os.path.join(HERE, '..', 'c2'), 'frames')          # slide 3: the bulb it goes close to, and its close view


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
        if option == S.OPTIONS[0]: got = (G['far'], None)                   # the whole circle, never reset: as on the other slides (Scene.swell_to(1))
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
    return None if option_now() == S.OPTIONS[0] else OS.ZOOM_BUDGET


def state(i):
    """what frame i shows: near (0 the whole fractal, 1 close to slide 3's bulb), flat (how swollen the flat fractal
    is), rise (how far the chains of one, two and three bulbs have come), across (how far the lines across have
    come: None, not there)"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'near': 0.0, 'flat': 0.0, 'rise': (0.0, 0.0, 0.0), 'across': None}
    if n == 1: st['flat'] = C.ease(t)
    elif n == 2: st.update(flat=1.0, rise=(C.ease(t), 0.0, 0.0))
    elif n == 3: st.update(flat=1.0, rise=(1.0, 0.0, 0.0), across=C.ease(t))
    elif n == 4: st.update(flat=1.0, near=t if name == 'closer' else 1.0, rise=(1.0, C.ease(t) if name == 'rise' else 0.0, 0.0), across=1.0)
    elif n == 5: st.update(flat=1.0, near=1.0 if name == 'rise' else 1.0 - t, rise=(1.0, 1.0, C.ease(t) if name == 'rise' else 1.0), across=1.0)
    return st


def view(k, st): return F2().view(k, st['near']) if st['near'] > 0 else W.View(k)


def _first(things, share):
    """the first of a list that have come when `share` of the step is over (all of them at 1, none at 0)"""
    return things[:int(math.ceil(min(1.0, max(0.0, share)) * len(things) - 1e-9))]


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    opt = option_now(); H, only = heights(k, opt); plays = opt == S.OPTIONS[0]
    v = view(k, st); Sc = W.Scene(k, v); Sc.swell_to(1.0); G = Sc.G
    if not plays:
        Sc.heights = H
        if W.ZOOM is not None and only is not None: Sc.fine = lambda X, Y, ask, o=opt: OS.fine_tops(k, o, X, Y, ask)
    Sc._piece((), (), float(st['flat']), only)
    if st['rise'][0] > 0:
        chains = W.chains(G, ROUNDS)
        for n in range(ROUNDS):
            r = st['rise'][n]; mine = [ch for ch in chains if len(ch) == n + 1]
            if r <= 0: continue
            if plays:
                for ch in mine: Sc.piece(ch, [1.0] * n + [r], [1.0] * n + [r])
            else:
                for ch in _first(mine, r): Sc.piece(ch, [1.0] * (n + 1), [1.0] * (n + 1), only=only)
    if st['across'] is not None:
        # the middle bulb's line comes over the first half of the step (with the first inflation it is rotated in, as
        # slide 1 shows it); then the other bulbs' lines, the largest bulb's first, each where it stands. The lines of
        # the bulbs of the first upright copies come with the bulbs on bulbs, in the same way.
        t = st['across']; lines = AC.bulbs_of(G, Sc.way, depth=2); mid = (G['mid'],)
        rest = [ch for ch in lines if len(ch) == 1 and ch != mid]; deep = [ch for ch in lines if len(ch) > 1]
        if mid in lines and t > 0: AC.put(Sc, mid, turn=min(1.0, 2.0 * t) if plays else 1.0)
        for ch in _first(rest, 2.0 * t - 1.0) + _first(deep, st['rise'][1]): AC.put(Sc, ch)
    img = B.frame(); img.alpha_composite(Sc.image())
    return img


def draw(k, i): return picture(k, state(i))


def prepare(k):
    """before the frames are drawn by several processes: what they share is worked out once"""
    G = W.geo(k); F2().target(k); AC.bulbs_of(G, W.WAY)
