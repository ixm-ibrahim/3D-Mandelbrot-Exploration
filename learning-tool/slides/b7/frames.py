# -*- coding: utf-8 -*-
"""frames.py : part B's slide "A reset after each iteration" in the form of cslide.py, for its page with the 3D view

    python ..\\cslide.py b7 --way 2      the shapes of the menu's second pick (and so for 3, 4, 5), for every fractal
    python ..\\cslide.py b7              the shapes of the first pick, the finer solids, and the page the-reset-slide.html
    python ..\\cslide.py b7 --look       the same, and the page is looked at in a headless browser

The five picks of the old slide's list are the choices of the page's menu: for cslide.py they are the slide's ways
(wish.WAY is the pick's number while shapes are recorded, 1 to 5 in the order of picks.PICKS), so the page holds the
shapes of every pick for every fractal and the reader changes between them at any step.

What is shown is what ..\\s7\\frames.py draws, from its own pieces and its own count, as shapes of space (..\\bspace.py);
the pieces the old slide draws by hand are recorded (the amber dot here; the hops, the upright line and the labels
by ..\\bspace.py, for this slide and the next).
    0  the point with its see-through sphere and its circle
    1  one iteration in two moves, the sphere carried with its circle and its top; a pale copy stays where they
       were; then two labels
    2  the eye comes near where the old slide shows an enlarged round picture (see NEAR); the picked place as an
       amber dot, the fresh circle, the warped sphere going faint while the fresh round sphere comes up, two labels
    3  the eye goes back; six hops, each drawn out from its dot to the next; the verdict at the starting point; the
       upright line over the starting spot, with its label
    4  the counted 3D shape of the pick (..\\pickshape.py) grows from the plate upward, as on slide 6; its labels
    5  the front half is taken away and the eye comes down to 0; then a thin slice along the cut stays, and the
       shape of slide 6 on the same cut as a blue line

What is not as in the old slide, and why:
    - no round picture: the 3D view has one eye. Where the old slide draws one (ROUND_LEAST), the eye itself comes
      that much nearer for step 2, and the labels of step 2 are found on that nearer picture
    - a hop takes HOP_FRAMES frames (the old slide lets a frame of the hops stay 450 ms; cslide.py has no slow frames)
    - the warped sphere on its way to a ghost is a net of lines that goes faint; the pale line round its outline is
      left out
    - the steps 4 and 5 show the counted shape itself (..\\optshape.py), not a picture of it, and the whole of it: the
      old pictures show the part of the fractal that was counted (pickshape.win), the rest is taken from the places
      opposite through the fractal's middle, and the eye stands back far enough to show it. Over a spot the shape
      stands as high as the unbroken stretch of kept heights from the plate ('high'); what is kept above a gap (some
      spots of "the highest place") is left out, the old picture draws it
    - step 5 has no mirror under the flat plane, and what is kept on the cut is a slice of the solid, as fine as the
      Resolution menu's choice; the old picture counts the cut by itself, every drawn point"""
import os, sys, math
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import more as M
import warp as WARP
import wish as W
import cslide as C
import bspace as BS
import pickshape as PS
import optshape as OS

S = C.words(HERE)
BS.install()
OLD = BS.load('s7')
PICKS = OLD.PICKS
SS = B.SS
HOPS = OLD.HOPS
HOP_FRAMES = 5                       # a hop is drawn out over this many frames
PARTS = {0: (('still', 1),),
         1: (('square', 7), ('by c', 4), ('round', 2)),
         2: (('near', 5), ('amber', 2), ('fresh', 4), ('labels', 1)),
         3: (('go', 5), ('hops', HOPS * HOP_FRAMES), ('verdict', 1), ('column', 3)),
         4: (('rise', 8), ('top', 1)),
         5: (('cut', 2), ('eye', 8), ('line', 2))}
BOARD = C.Board(PARTS)
SLICE_EYE = 10.0                     # step 5: from this many degrees down only the slice along the cut is there


def pick_now():
    """the pick that is recorded: the page's menu numbers them 1 to 5 (cslide.py's ways)"""
    return PICKS[min(len(PICKS), max(1, int(getattr(W, 'WAY', 1)))) - 1]


def state(i): return {'i': int(i), 'labels': {}}


# ====================================================================================================== the eye
def near(k, t):
    """the view of steps 2 and 3: base's view of slide 3, and where the old slide draws an enlarged round picture the
    same view brought t of the way (0 .. 1) to that enlargement, the place shown in the frame's middle"""
    v = B.view3(k); RP = OLD.context(k)['round']
    if not RP['drawn'] or t <= 0: return v
    about = (RP['about'][0] * SS, RP['about'][1] * SS); mid = (B.SIZE[0] * SS / 2.0, B.SIZE[1] * SS / 2.0)
    return OLD.Enlarged(v, RP['times'] ** t, about, (about[0] + (mid[0] - about[0]) * t, about[1] + (mid[1] - about[1]) * t))


def see(v):
    """the frame's view is recorded: an enlarged view as the view of base that puts every place where it puts it"""
    if not isinstance(v, OLD.Enlarged): return BS.see(v)
    if any(r['kind'] == 'view' for r in W.REC): return
    i = v.inner; mid = ((v.to[0] + v.times * (i.mid[0] * SS - v.about[0])) / SS, (v.to[1] + v.times * (i.mid[1] * SS - v.about[1])) / SS)
    W.rec('view', k=i.k, pxu=float(v.pxu), xc=float(i.xc), yc=float(i.yc), mid=(float(mid[0]), float(mid[1])), el=i.el, pane=None, az=0.0)
    W.REC.insert(0, W.REC.pop())


# ============================================================================= the old slide's hand-drawn pieces, recorded
def _pick_dot(img, v, z, up, r, strong=1.0):
    BS._dot(BS._q(v, z), up, OLD.PICK_COLOUR, r, BS._s(strong), rim=B.INK)


def _ghost_line(img, v, z0, size, strong=1.0): pass


for _name, _new in (('pick_dot', _pick_dot), ('ghost_line', _ghost_line)): setattr(OLD, _name, BS._both(getattr(OLD, _name), _new))


# ====================================================================================================== the labels
# found once for a fractal (and a pick) on the picture as the old slide draws it, with nothing recorded meanwhile
_found = {}


def _ground(img, zv):
    """the plate as an enlarged view shows it, as grey ground on the drawn frame: base's plate cannot be drawn enlarged"""
    Sh = B.shape(zv.k); iy, ix = np.nonzero(Sh['inside'])
    sx, sy = zv.pxy((Sh['x0'] + ix * Sh['step']) + 1j * (Sh['y0'] - iy * Sh['step']))
    x = np.rint(sx / SS).astype(int); y = np.rint(sy / SS).astype(int); ok = (x >= 0) & (x < B.SIZE[0]) & (y >= 0) & (y < B.SIZE[1])
    m = np.zeros((B.SIZE[1], B.SIZE[0]), bool); m[y[ok], x[ok]] = True
    big = np.repeat(np.repeat(m, SS, axis=0), SS, axis=1); a = np.asarray(img).copy(); a[big] = (200, 203, 208, 255)
    img.paste(Image.fromarray(a, 'RGBA'))


@BS.quiet
def labels1(k):
    """step 1: the height the point had, at the pale point; the old top's height, at the moved point"""
    if ('1', k) not in _found:
        cs = OLD.context(k)['count']; v = B.view3(k); img = B.frame(); OLD.reset_picture(img, v, k, cs, None, OLD.reset_state(None), 1.0)
        free = OLD.free_ground(img); p0 = OLD.fin(v.at(cs['z0'], cs['h0'])); p1 = OLD.fin(v.at(cs['z1'], cs['h1'])); out = []
        try:
            L0 = OLD.find_label(free, p0, OLD.LABEL_WAS % cs['h0'], [], [(p1[0], p1[1], B.R_POINT + 3.0)]); out.append(L0)
            out.append(OLD.find_label(free, p1, OLD.LABEL_OLD_TOP % cs['h1'], [L0['box']], [(p0[0], p0[1], B.R_POINT + 3.0)], lines=[OLD.label_line(L0)]))
        except RuntimeError: pass
        _found[('1', k)] = out
    return _found[('1', k)]


def last_reset(pick): return OLD.reset_state(pick, a=1.0, cir=1.0 if pick in ('far', 'side', 'near') else 0.0, t=1.0)


@BS.quiet
def labels2(k, pick):
    """step 2: the picked place's short name at the amber dot, the new point's height at the fresh sphere's top"""
    if ('2', k, pick) not in _found:
        cs = OLD.context(k)['count']; zv = near(k, 1.0); img = B.frame()
        if isinstance(zv, OLD.Enlarged):
            _ground(img, zv); OLD.start_copy(img, zv, k, cs); OLD.after_things(img, zv, k, cs, last_reset(pick))
        else: OLD.reset_picture(img, zv, k, cs, None, last_reset(pick), 1.0)
        try: out = list(OLD.step2_labels(OLD.free_ground(img), zv, cs, pick))
        except RuntimeError: out = []
        _found[('2', k, pick)] = out
    return _found[('2', k, pick)]


@BS.quiet
def labels3(k, pick):
    """step 3: -> (where the hops' numbers stand, the verdict's label, the upright line's label)"""
    NP, Lv, Lc, at = OLD.step3_labels(k, OLD.context(k)['count'], pick); return NP, Lv, Lc


# ====================================================================================================== the counted shape
def high_of(t): return None if t is None else float(t[0])


# ====================================================================================================== one frame
def picture(k, st, labels=True):
    """the shapes of frame st['i'] of fractal k go on wish.REC (while shapes are recorded; nothing is drawn here)"""
    with BS.live(): return _shapes(k, st['i'])


def _shapes(k, i):
    n, part, j, c = BOARD.where(i); t = j / float(c); last = j == c; img = B.frame()
    if not BS.on(): return img
    pick = pick_now(); cs = OLD.context(k)['count']; v = B.view3(k); z0, h0 = cs['z0'], cs['h0']
    fine = W.ZOOM is not None                    # a view is worked out finer (zoom.py): the solids only, and nothing that reads a count
    if n == 0:
        B.plate(img, v); M.sphere(img, v, z0, h0); OLD.round_rim(img, v, k, z0, h0); OLD.point_at(img, v, z0, h0)
    elif n == 1 and part != 'round':
        if part == 'square': sq, mv, copy = B.ease(t), 0.0, min(1.0, j / 3.0)
        else: sq, mv, copy = 1.0, B.ease(t), 1.0
        B.plate(img, v); OLD.start_copy(img, v, k, cs, copy)
        WARP.ball(img, v, z0, h0, sq, mv, M.SEE); OLD.moved_rim(img, v, k, z0, h0, sq, mv)
        zt, ht = WARP.top(k, z0, h0, sq, mv); OLD.point_at(img, v, zt, ht)
    elif n == 1:
        OLD.reset_picture(img, v, k, cs, None, OLD.reset_state(None), 1.0)
        for L in (() if fine else labels1(k)): BS.found(L, t)
    elif n == 2 or part == 'go':
        circled = pick in ('far', 'side', 'near')
        if part == 'near': zv = near(k, B.ease(t)); st = OLD.reset_state(None)
        elif part == 'amber': zv = near(k, 1.0); st = OLD.reset_state(pick, a=t, cir=(0.5 * (j - 1) if circled else 0.0))
        elif part == 'fresh': zv = near(k, 1.0); st = OLD.reset_state(pick, a=1.0, cir=1.0 if circled else 0.0, t=t)
        elif part == 'labels': zv = near(k, 1.0); st = last_reset(pick)
        else: zv = near(k, 1.0 - B.ease(t)); st = last_reset(pick)                  # step 3 begins: the eye goes back
        see(zv); OLD.reset_picture(img, zv, k, cs, None, st, 1.0)
        if part == 'labels' and not fine:
            for L in labels2(k, pick): BS.found(L)
    elif n == 3:
        NP, Lv, Lc = ((), None, None) if fine else labels3(k, pick)
        if part == 'hops':
            done = (j - 1) // HOP_FRAMES; g = ((j - 1) % HOP_FRAMES + 1) / float(HOP_FRAMES)
            if g >= 1.0: BS.hops(OLD, img, v, k, cs, pick, done + 1, NP=NP)
            else: BS.hops(OLD, img, v, k, cs, pick, done, grown=g, NP=NP)
        else:
            BS.hops(OLD, img, v, k, cs, pick, HOPS, verdict=True, col=t if part == 'column' else 0.0, NP=NP)
            if not fine:
                BS.found(Lv)
                if part == 'column' and last: BS.found(Lc)
    elif n == 4:
        v4 = OS.view(k); BS.see(v4)
        OS.put(k, pick, None if part == 'top' else OS.top(k, pick) * t, tag='pick')
        if part == 'top' and not fine: OS.labels(k, pick, v4, high_of(PS.top(pick, k)))
    else:
        r, behind, on_it = BS.cut_rows(k)
        el = PS.EYE * (1.0 - B.ease(t)) if part == 'eye' else PS.EYE if part == 'cut' else 0.0
        v5 = OS.view(k, el); BS.see(v5)
        if part == 'cut' and j == 1: OS.put(k, pick, tag='pick')
        elif el > SLICE_EYE: OS.put(k, pick, only=behind, tag='pick half')
        else: OS.put(k, pick, only=on_it, tag='pick slice')
        if part == 'line' and not fine:
            OS.six_line(k, pick, v5, t)
            if last:
                OS.labels(k, pick, v5, high_of(PS.top_on_cut(pick, k)), only=on_it); OS.six_label(k, pick, v5)
    return img


def lines(k, way):
    """the old slide's lines for fractal k and the menu's choice `way`, with their counted numbers: the page shows
    them in place of the fixed lines (..\\s7\\slide_common.stage_line, from the facts ..\\s7\\frames.py counts)"""
    p = int(way) - 1; pick = PICKS[p]; t = PS.top(pick, k); f = OLD.facts(OLD.context(k)['count'], pick, None if t is None else float(t[0]))
    return {n: OLD.S.stage_line(n, p, f) for n in S.STAGES}


def draw(k, i):
    """this slide has no drawn pictures of its own (the old slide's are ..\\s7\\frames.py's): an empty frame"""
    return B.frame()


ZOOM_BUDGET = OS.ZOOM_BUDGET         # a view worked out finer: from how many places at most (zoom.py)


def prepare(k): B.shape(k); M.edge(k); M.N[k]; OLD.context(k)
