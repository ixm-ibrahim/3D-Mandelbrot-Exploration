# -*- coding: utf-8 -*-
"""standin.py : stand-in pictures for steps 4 and 5, for trials only, until the counted shapes are there.

The same calls as the module of the counted shapes: solid(k, pick), side(k, pick) give a plain picture of 960 x 600
that says which picture, which pick and which fractal it stands for; top(pick, k) gives the height that was known
before the shapes were counted (or None where the shape is cut off). A slide made with these is not finished.
"""
import os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import picks as P

KNOWN_TOP = {('peak', 0): 0.4304, ('far', 0): 0.4534, ('side', 0): 0.4963,
             ('peak', 1): 0.36, ('far', 1): 0.3245, ('side', 1): 0.3766,
             ('peak', 3): 0.26, ('far', 3): 0.1080, ('side', 3): 0.2221}


def _plain(what, k, pick):
    im = Image.new('RGB', B.SIZE, (255, 255, 255)); d = ImageDraw.Draw(im); W, H = B.SIZE
    d.rectangle((60, 60, W - 60, H - 60), outline=(170, 174, 180), width=3)
    f1 = B.font(34, True); f2 = B.font(26, False)
    rows = [('STAND-IN PICTURE', f1), (what, f2), ('pick %d of 5: %s' % (P.PICKS.index(pick) + 1, P.WORD[pick]), f2), ('fractal: %s' % B.F[k]['name'], f2)]
    y = 190
    for text, f in rows:
        d.text(((W - d.textlength(text, font=f)) / 2.0, y), text, fill=B.INK, font=f); y += 56
    return im


def solid(k, pick): return _plain('for the 3D shape seen from above (step 4)', k, pick)


def side(k, pick): return _plain('for the shape cut through the middle and seen from the side (step 5)', k, pick)


def top(pick, k):
    h = KNOWN_TOP.get((pick, k))
    return None if h is None else (h, 0j)
