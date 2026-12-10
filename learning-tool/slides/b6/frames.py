# -*- coding: utf-8 -*-
"""frames.py : part B's slide "The result: the 3D shape" in the form of cslide.py, for its page with the 3D view

    python ..\\cslide.py b6            the shapes of every frame, the finer solids, and the page the-3d-shape-slide.html
    python ..\\cslide.py b6 --look     the same, and the page is looked at in a headless browser

The steps 0, 1 and 2 of ..\\s6\\frames.py, frame for frame (its parts, its eye, its levels), as shapes of space
(..\\bspace.py); the old slide draws them with a renderer of its own (shape3d.py) that has no shapes to record.
    0  the plate and the kept part at five heights, as five sheets
    1  the shape grows from the plate upward: cut off level at a height that rises evenly to the biggest edge
       distance, each sheet gone when the level has passed it. Last frame: the whole shape standing on the plate
    2  the front half is taken away (in the old slide the one picture goes over into the other; here the half is
       gone from the middle of that part on); the eye comes down from 38 degrees to 0; what stands behind the cut
       goes as the eye comes near 0, a thin slice along the cut stays; the half under the flat plane comes in;
       then the flat plane as a thin line through the cut, and its label
The old slide's step 3 (see-through: the haze round the shape, with a switch) is not here: the 3D view has no
see-through surface other than a sphere, so the haze cannot be shown as a shape of space."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import more as M
import wish as W
import cslide as C
import bspace as BS

S = C.words(HERE)
BS.install()
OLD = BS.load('s6')
D = OLD.D
PARTS = {n: OLD.PARTS[n] for n in S.STAGES}
BOARD = C.Board(PARTS)
PLANE_FROM = 40; PLANE_TO = (18, 74)          # the label of the flat plane: where its line starts and ends (finished points; the old slide's place)


def state(i): return {'i': int(i), 'labels': {}}


def picture(k, st, labels=True):
    """the shapes of frame st['i'] of fractal k go on wish.REC (while shapes are recorded; nothing is drawn here)"""
    n_, part, t = OLD.where(st['i']); n = M.N[k]; img = B.frame()
    el = OLD.eye_at(t) if part == 'eye' else 0.0 if part in ('under', 'plane') else D.EYE
    v = D.view(k, el)
    with BS.live(): return _shapes(k, n_, part, t, n, el, v, img)


def _shapes(k, n_, part, t, n, el, v, img):
    BS.see(v)
    if not BS.on(): return img
    if n_ == 0 or part == 'foot':
        B.plate(img, v)
        for f in n['five']: M.sheet(img, v, k, f)
    elif part == 'rise':
        L = None if t >= 1.0 else OLD.level_at(k, t); BS.put(BS.cap_mesh(k, L))
        for f in n['five']:
            if L is not None and f > L: M.sheet(img, v, k, f)
    else:
        r, behind, on_it = BS.cut_rows(k)
        if part == 'cut' and t < 0.5: BS.put(BS.cap_mesh(k))
        elif part == 'cut' or (part == 'eye' and OLD.back_strength(el) >= 0.5): BS.put(BS.cap_mesh(k, only=behind, tag=('half',)))
        else: BS.put(BS.cap_mesh(k, lower=t if part == 'under' else 1.0 if part == 'plane' else 0.0, only=on_it, tag=('slice',)))
        if part == 'plane':
            x0 = v.xc + (D.PLANE_MARGIN - v.mid[0]) / v.pxu; x1 = v.xc + (B.SIZE[0] - D.PLANE_MARGIN - v.mid[0]) / v.pxu; y = B.shape(k)['y0'] - r * B.shape(k)['step']
            W.rec('line', q=np.array([complex(x0, y), complex(x1, y)]), h=0.0, colour=B.INK, width=float(D.PLANE_LINE), strong=float(t), dash=False)
            fx = PLANE_FROM * B.SS; fy = v.mid[1] * B.SS
            B.label(img, (fx, fy), (fx + PLANE_TO[0] * B.SS, fy + PLANE_TO[1] * B.SS), OLD.LABEL_PLANE, 'l', t)
    return img


def draw(k, i): return OLD.draw(k, i)


def prepare(k): B.shape(k); M.edge(k); M.N[k]
