# -*- coding: utf-8 -*-
"""frames.py : part B's slide "every point of the circle has to stay" in the form of cslide.py, for its page with the 3D view

    python ..\\cslide.py b4            the shapes of every frame, the finer solids, and the page stay-or-fly-off-slide.html
    python ..\\cslide.py b4 --look     the same, and the page is looked at in a headless browser

The frames are those of ..\\s4\\frames.py, drawn by its own draw(): the same steps, the same frames, the same
pieces of base.py and more.py. While cslide.py records the shapes of a frame, the pieces put their shapes of space
on its list instead of drawing (..\\bspace.py). Three things of the old slide are its own and are recorded here:
    - the sphere carried through the iterations (carry.ball) is a net of see-through lines (carry.corners)
    - the counting label ("after 2 iterations") is a label of the 3D view at the old slide's place
    - the last step, a slider in the old slide, is the slider's positions played one after the other
The height gauge is not a shape of space and is not shown."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from PIL import Image, ImageDraw
import base as B
import more as M
import cslide as C
import bspace as BS

S = C.words(HERE)
BS.install()
OLD = BS.load('s4')
PARTS = OLD.PARTS
BOARD = C.Board(PARTS)
if BOARD.n != OLD.NFRAMES: raise SystemExit('b4: the frames of s4 are counted otherwise')
NET = (12, 16)            # the net of the carried sphere: so many pieces from the top down to the rim, so many round
_old_ball = OLD.C.ball; _old_count = OLD.count_label


def carried(img, view, k, z0, size, moment, strong=1.0, only=None):
    if not BS.on(): return _old_ball(img, view, k, z0, size, moment, strong, only)
    if strong <= 0 or size * view.u < 0.4: return
    w, up, ok = OLD.C.corners(k, z0, size, moment, NET[0], NET[1], only)
    BS.net(view, w, up, ok, BS.net_strength(BS._s(strong)))


def count_label(img, frm, mid, text, strong=1.0):
    if not BS.on(): return _old_count(img, frm, mid, text, strong)
    fnt = B.font(24 * B.SS, False); d = ImageDraw.Draw(Image.new('L', (4, 4))); tw = max(d.textlength(t, font=fnt) for t in OLD.COUNT_TEXTS)
    B.label(img, frm, (mid[0] - tw / 2.0 - 6 * B.SS, mid[1]), text, 'l', strong)


OLD.C.ball = carried; OLD.count_label = count_label; OLD.count_place = BS.quiet(OLD.count_place)


def state(i): return {'i': int(i), 'labels': {}}


def picture(k, st, labels=True):
    """frame st['i'] of fractal k; while shapes are recorded, its shapes go on wish.REC"""
    with BS.live(): return OLD.draw(k, st['i'])


def draw(k, i): return OLD.draw(k, i)


def prepare(k): B.shape(k); M.edge(k); M.N[k]; OLD.count_place(k)
