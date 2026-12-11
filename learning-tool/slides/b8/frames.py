# -*- coding: utf-8 -*-
"""frames.py : part B's slide "Two points in place of the circle" in the form of cslide.py, for its page with the 3D view

    python ..\\cslide.py b8 --way 2      the shapes of the menu's second entry (and so for 3 to 6), for every fractal
    python ..\\cslide.py b8              the shapes of the first entry and the page two-points-slide.html
    python ..\\cslide.py b8 --look       the same, and the page is looked at in a headless browser

Before: python ..\\pairshape.py (the counted shapes and their facts), then python ..\\mend\\more_facts.py (the numbers
the lines' rules need).

The six entries of the old slide's list are the choices of the page's menu: for cslide.py they are the slide's ways
(wish.WAY is the entry's number while shapes are recorded, 1 to 6 in the order of pairs.PAIRS), so the page holds the
shapes of every entry for every fractal and the reader changes between them at any step.

What is shown is what ..\\s8\\frames.py draws, from its own pieces and its own count, as shapes of space (..\\bspace.py);
the pieces the old slide draws by hand are recorded (the two amber dots, their dashed line, the thin line that gives
it, the cross at the fractal's middle, the diamond at c and the traces here; the hops, the upright line and the labels
by ..\\bspace.py, for the slide before and this one).
    0  the point with its see-through sphere and its circle
    1  the two points come in on the circle, with their line and what gives it; one iteration in two moves: the two
       dots move, each leaving a thin trace, and a pale copy stays where the point, its sphere and the dots were
    2  the fresh round sphere comes up on the two moved points; the next two points as open dots on their line;
       two labels
    3  the reset's picture goes; six hops, each drawn out from its dot to the next; the verdict at the starting
       point; the upright line over the starting spot, with its label
    4  the counted 3D shape of the entry (..\\optshape.py), whole, with its label
    5  the eye comes down to 0; then only a thin slice along the cut through the middle stays, with the shape of
       slide 6 on the same cut as a blue line
    6  the whole shape again, the eye goes up to straight above

What is not as in the old slide, and why:
    - a hop takes HOP_FRAMES frames (the old slide lets a frame of the hops stay 450 ms; cslide.py has no slow frames)
    - the marks on the plate (the cross, the diamond, the dots) lie on the plate and are seen as the plate is seen
    - the steps 4 to 6 show the counted shape itself, not a picture of it, and the whole of it: the old pictures show
      the part of the fractal that was counted (pickshape.win), ..\\optshape.py takes the rest from the places opposite
      through the fractal's middle, and the eye stands back far enough to show it. The shape is shown as far as
      ..\\optshape.py makes solids of it (specks are left out)
    - step 5 has no mirror under the flat plane, and what is kept on the cut is a slice of the solids; the half behind
      the cut is not shown by itself (six entries of several solids each: the page would grow too big)
    - from above the shape is not darker where it is higher, and no outline of the flat fractal is drawn: what is kept
      over a place outside the flat fractal is grey (slide_common.ABOVE_OUTSIDE says so in the line)
    - the facts of the lines always come from ..\\pairshape.py (the old slide takes a stand-in while a file that marks
      the counted shapes as built is missing): this page shows the counted shapes themselves"""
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
import optshape as OS

S = C.words(HERE)
BS.install()
OLD = BS.load('s8')
OLD.shapes_module = lambda: (PQ, False)
SO = OLD.S
PAIRS = OLD.PAIRS
COLOURS = OS.COLOURS
HOPS = OLD.HOPS
HOP_FRAMES = 5                       # a hop is drawn out over this many frames
PARTS = {0: (('still', 1),),
         1: (('come', 2), ('square', 7), ('by c', 4)),
         2: (('fresh', 4), ('next', 1), ('labels', 1)),
         3: (('go', 2), ('hops', HOPS * HOP_FRAMES), ('verdict', 1), ('column', 3)),
         4: (('shape', 1), ('top', 1)),
         5: (('eye', 8), ('line', 2)),
         6: (('up', 8),)}
BOARD = C.Board(PARTS)
TRACE_MOST = BS.RIM_MOST - 2         # a trace has at most this many places while the two points are squared
MARK_WIDE = 2.2                      # the cross at the fractal's middle and the diamond's rim at c: how wide their lines are

_facts = {}
_fine_count = {}


def pair_now():
    """the entry that is recorded: the page's menu numbers them 1 to 6 (cslide.py's ways)"""
    return PAIRS[min(len(PAIRS), max(1, int(getattr(W, 'WAY', 1)))) - 1]


def state(i): return {'i': int(i), 'labels': {}}


# ============================================================================= the old slide's hand-drawn pieces, recorded
def _dot(img, v, z, strong=1.0, open_=False):
    """one of the two points on the plate: an amber dot with a dark rim; open_: a white dot with an amber rim"""
    if open_: BS._dot(BS._q(v, z), BS.FLOOR, B.WHITE, OLD.DOT_R, BS._s(strong), rim=OLD.DOT_COLOUR)
    else: BS._dot(BS._q(v, z), BS.FLOOR, OLD.DOT_COLOUR, OLD.DOT_R, BS._s(strong), rim=B.INK)


def _flat_line(img, v, a, b, strong=1.0, wide=OLD.THIN, dash=None, ink=1.0):
    BS._line(v, BS._q(v, np.array([a, b])), BS.FLOOR, B.faint(B.INK, ink), wide, BS._s(strong), dash=dash is not None)


def _middle_mark(img, v, strong=1.0):
    s = OLD.CROSS / v.pxu
    for d in (complex(s, s), complex(s, -s)): BS._line(v, np.array([-d, d]), BS.FLOOR, B.INK, MARK_WIDE, BS._s(strong))


def _c_mark(img, v, c, strong=1.0):
    q = complex(BS._q(v, c)); s = OLD.DIAMOND / v.pxu; d = np.array([q + 1j * s, q + s, q - 1j * s, q - s, q + 1j * s])
    BS._fill(d[:4], BS.FLOOR, B.INK, BS._s(strong)); BS._line(v, d, BS.FLOOR, B.INK, MARK_WIDE, BS._s(strong))


def _trace(img, v, k, cs, pair, sq, mv, strong=1.0):
    if strong <= 0 or (sq <= 0 and mv <= 0): return
    for a in cs[pair]['place']['before']:
        pts = [B.moved(k, a, float(x), 0.0, about=cs['z0']) for x in np.linspace(0.0, sq, max(2, min(TRACE_MOST, int(round(80 * sq)) + 1)))]
        if mv > 0: pts.append(B.moved(k, a, 1.0, mv, about=cs['z0']))
        BS._line(v, BS._q(v, np.array(pts)), BS.FLOOR, OLD.TRACE, OLD.TRACE_WIDE, BS._s(strong))


for _name, _new in (('dot', _dot), ('flat_line', _flat_line), ('middle_mark', _middle_mark), ('c_mark', _c_mark), ('trace', _trace)):
    setattr(OLD, _name, BS._both(getattr(OLD, _name), _new))


# ====================================================================================================== the labels
# found by the old slide on the picture as it draws it (it keeps them), with nothing recorded meanwhile
@BS.quiet
def labels1(k, pair):
    """step 1: `the two points` at one of the two dots, and the mark's lettering"""
    try: return OLD.step1_labels(k, OLD.context(k)['count'], pair)
    except RuntimeError: return ()


@BS.quiet
def labels2(k, pair):
    """step 2: the new point's height at the fresh sphere's top, `the next two points` at one of the open dots"""
    try: return OLD.step2_labels(k, OLD.context(k)['count'], pair)
    except RuntimeError: return ()


@BS.quiet
def labels3(k, pair):
    """step 3: -> (where the hops' numbers stand, the verdict's label, the upright line's label)"""
    NP, Lv, Lc, at = OLD.step3_labels(k, OLD.context(k)['count'], pair); return NP, Lv, Lc


# ====================================================================================================== the lines
def facts(k, pair):
    """what the old slide's timeline says about an entry: the numbers and the choices of the lines' sentences"""
    if (k, pair) not in _facts:
        _facts[(k, pair)] = OLD.facts(OLD.context(k)['count'], pair, OLD.shape_facts(PQ.facts(k, pair), OLD.more_facts()[str(k)][pair]))
    return _facts[(k, pair)]


def lines(k, way):
    """the old slide's lines for fractal k and the menu's choice `way`, with their counted numbers: the page shows
    them in place of the fixed lines (..\\s8\\slide_common.stage_line). Step 6's line is this page's own."""
    p = int(way) - 1; f = facts(k, PAIRS[p]); out = {n: SO.stage_line(n, p, f) for n in S.STAGES}
    out[6] = S.LINE_6 + (S.ABOVE_OUTSIDE if SO.above_sentence(f) else ''); return out


def count_of(k):
    """the old slide's numbers of the slide's point (..\\s8\\frames.count). While a view is worked out finer (zoom.py)
    they are got the stand-in's way: the facts' file is not read (a reader's browser has none), and what it adds
    is for the labels and the lines, which are not made then"""
    if W.ZOOM is None: return OLD.context(k)['count']
    if k not in _fine_count:
        was = OLD.shapes_module; OLD.shapes_module = lambda: (PQ, True)
        try: _fine_count[k] = OLD.count(k)
        finally: OLD.shapes_module = was
    return _fine_count[k]


# ====================================================================================================== one frame
def picture(k, st, labels=True):
    """the shapes of frame st['i'] of fractal k go on wish.REC (while shapes are recorded; nothing is drawn here)"""
    with BS.live(): return _shapes(k, st['i'])


def _shapes(k, i):
    n, part, j, c = BOARD.where(i); t = j / float(c); last = j == c; img = B.frame()
    if not BS.on(): return img
    pair = pair_now(); cs = count_of(k); v = B.view3(k); z0, h0 = cs['z0'], cs['h0']
    fine = W.ZOOM is not None                    # a view is worked out finer (zoom.py): the solids only, and nothing that reads a count
    if n == 0:
        B.plate(img, v); M.sphere(img, v, z0, h0); OLD.round_rim(img, v, k, z0, h0); OLD.point_at(img, v, z0, h0)
    elif n == 1:
        if part == 'come': a, sq, mv, copy = t, 0.0, 0.0, 0.0
        elif part == 'square': a, sq, mv, copy = 1.0, B.ease(t), 0.0, min(1.0, j / 3.0)
        else: a, sq, mv, copy = 1.0, 1.0, B.ease(t), 1.0
        OLD.step1_picture(img, v, k, cs, pair, a, sq, mv, copy)
        for L in (() if fine else labels1(k, pair)): BS.found(L, a)
    elif n == 2:
        OLD.step2_picture(img, v, k, cs, pair, t if part == 'fresh' else 1.0, 0.0 if part == 'fresh' else 1.0)
        if part == 'labels' and not fine:
            for L in labels2(k, pair): BS.found(L)
    elif n == 3:
        NP, Lv, Lc = ((), None, None) if fine else labels3(k, pair)
        if part == 'go':                                                          # the reset's picture goes, the starting point stays
            with BS.fade(1.0 - t): OLD.step2_picture(img, v, k, cs, pair, 1.0, 1.0)
            BS.hops(OLD, img, v, k, cs, pair, 0, NP=NP)
        elif part == 'hops':
            done = (j - 1) // HOP_FRAMES; g = ((j - 1) % HOP_FRAMES + 1) / float(HOP_FRAMES)
            if g >= 1.0: BS.hops(OLD, img, v, k, cs, pair, done + 1, NP=NP)
            else: BS.hops(OLD, img, v, k, cs, pair, done, grown=g, NP=NP)
        else:
            BS.hops(OLD, img, v, k, cs, pair, HOPS, verdict=True, col=t if part == 'column' else 0.0, NP=NP)
            if not fine:
                BS.found(Lv)
                if part == 'column' and last: BS.found(Lc)
    elif n == 4:
        v4 = OS.view(k, PS.EYE); BS.see(v4); OS.put(k, pair)
        if part == 'top' and not fine: OS.labels(k, pair, v4, facts(k, pair)['top'])
    elif n == 5:
        r, behind, on_it = BS.cut_rows(k)
        v5 = OS.view(k, PS.EYE * (1.0 - B.ease(t)) if part == 'eye' else 0.0); BS.see(v5)
        if part == 'eye': OS.put(k, pair)
        else:
            OS.put(k, pair, only=on_it, tag='opt slice'); OS.six_line(k, pair, v5, t)
            if last and not fine:
                OS.labels(k, pair, v5, facts(k, pair)['cut_top'], only=on_it); OS.six_label(k, pair, v5)
    else:
        v6 = OS.view(k, PS.EYE + (90.0 - PS.EYE) * B.ease(t)); BS.see(v6); OS.put(k, pair)
    return img


def draw(k, i):
    """this slide has no drawn pictures of its own (the old slide's are ..\\s8\\frames.py's): an empty frame"""
    return B.frame()


ZOOM_BUDGET = OS.ZOOM_BUDGET         # a view worked out finer: from how many places at most (zoom.py)


def prepare(k): B.shape(k); M.edge(k); M.N[k]; OLD.context(k)
