# -*- coding: utf-8 -*-
"""standin.py : stand-in pictures and made-up facts for steps 4, 5 and 6, for trials only, until the counted shapes
are there.

The same calls as the module of the counted shapes: picture(k, option, view) gives a plain picture of 960 x 600
that says which view, which entry of the list and which fractal it stands for; facts(k, option) gives MADE-UP facts
of the right form (chosen so that every sentence of the steps 4, 5 and 6 comes up somewhere). A slide made with
these is not finished.
"""
import os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import pairs as Q

WHAT = {'solid': 'for the 3D shape (step 4)', 'side': 'for the shape cut through the middle and seen from the side (step 5)',
        'above': 'for the shape seen from above (step 6)'}
# made up: (top, outside, gaps, bare, bodies, bodies with a bulb on them) for each entry of the list by its key, the three fractals alike
MADE_UP = {'sides': (None, 0.14, 0.41, 0.02, 5, 3), 'ends': (None, 0.00, 0.01, 0.08, 1, 0), 'sides0': (None, 0.04, 0.11, 0.05, 5, 5),
           'ends0': (None, 0.14, 0.24, 0.03, 1, 0), 'cross': (0.76, 0.00, 0.03, 0.07, 5, 1), 'along': (0.41, 0.01, 0.02, 0.23, 3, 0)}
assert set(MADE_UP) == set(Q.PAIRS)


def picture(k, option, view):
    p = Q.PAIRS.index(option)
    im = Image.new('RGB', B.SIZE, (255, 255, 255)); d = ImageDraw.Draw(im); W, H = B.SIZE
    d.rectangle((60, 60, W - 60, H - 60), outline=(170, 174, 180), width=3)
    f1 = B.font(34, True); f2 = B.font(26, False)
    rows = [('STAND-IN PICTURE', f1), (WHAT[view], f2), ('entry %d of 6: %s' % (p + 1, Q.WORD[option]), f2), ('fractal: %s' % B.F[k]['name'], f2)]
    y = 190
    for text, f in rows:
        d.text(((W - d.textlength(text, font=f)) / 2.0, y), text, fill=B.INK, font=f); y += 56
    return im


def facts(k, option):
    top, outside, gaps, bare, m, n = MADE_UP[option]
    bodies = [{'ends': (-1.0 + i, -0.5 + i), 'top': 0.3, 'waist': 0.2 if i < n else None, 'bulb_top': 0.3 if i < n else None} for i in range(m)]
    return {'top': top, 'outside': outside, 'gaps': gaps, 'bare': bare, 'volume': 1.0, 'bodies': bodies}
