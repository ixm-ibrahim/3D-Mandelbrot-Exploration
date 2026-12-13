# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 10: the Mandelbrot set (the shape of part B's last slide, where
every point is its own c) with vertical bulbs and the line across, for an inflation of part B picked from a menu. The pictures:
frames.py; everything else: cslide.py, one folder up.

The menu is slide 9's second one (..\\c7\\slide_common.py: the same five inflations, under the same words); for
cslide.py its choices are the slide's "ways" (WAYS), as on part B's slide of this shape (..\\b10). There is no menu
for how a bulb is stood upright: slide 9 settles on approach 3, and on this shape the three approaches give the same
bulbs (the two sides of each bulb lie straight across its spine: a bulb is slid by a fortieth of its length at most,
and rotated by less than a degree; python ..\\mlines.py and the head of frames.py). There is one flat shape, so the
page has no fractal buttons."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bspace as BS
import mset as MS                            # (base's table of fractals gets the row of this shape)
OLD = BS.load('s9', 'slide_common')

NAME = 'mandelbrot-set-with-vertical-bulbs'
K = MS.K
HEADING = 'The same for the Mandelbrot set: vertical bulbs, the line across, and bulbs on bulbs'
UNDER = ('Part B ended on the Mandelbrot set, inflated. Its bulbs have spines too: from the point where a bulb hangs on, through its middle, to the point opposite. '
         'So the wish is the same. Pick an inflation from the menu.')
STATUS = ('wish', 'A wish, made by the manual approach.',
          'As on slide 9, by approach 3: copies of bulbs, rotated up round bulb spines, and the bulbs of the line across, each inflated like the bulb it is a copy of. '
          'On this shape the three approaches of slide 3 give the same bulbs.')
STAGE_LINE = {
    0: 'The Mandelbrot set with the inflation picked: its 3D shape from part B.',
    1: '1. Vertical bulbs: each bulb along the x-axis, with the smaller bulbs on its sides, is stood upright on its spine and inflated the same.',
    2: ('2. The line across, by the rule of slide 2 (the yz bulbs): the round bulb and the heart are laid across themselves. The heart’s 90 bulbs hang over its cusp, '
        'so its arm bends forward to them. In front of the cusp the heart has no spine to stand over, and its line is pressed thin there.'),
    3: '3. Bulbs on bulbs: the same for every bulb that was stood up, and for the bulbs that gives. Three rounds are drawn.',
}
STAGE_BUTTON = {0: 'Inflated', 1: '1 Vertical bulbs', 2: '2 The line across', 3: '3 Bulbs on bulbs'}
PLAY = 'Play'

FRACTALS = [(K, 'Mandelbrot set', 'mandelbrot')]
STAGES = (0, 1, 2, 3)
STILL = (0, 1, 2, 3)                            # every step is one picture
HOLD_MS = {0: 2500, 1: 3000, 2: 4500, 3: 4000}
CUSTOM = False
FINE = ((2, 'High'),)                        # one flat shape, on a coarser grid than the three fractals': the finer solid is small

# ---- the menu: the inflation
OPTIONS = ('circle', 'far', 'side', 'sides', 'ends')           # the keys of the inflations offered (pairshape.OPTIONS), in the menu's order: for scripts only, never shown
WAY_MENU = 'Inflation'
WAYS = tuple((i + 1, OLD.ENTRIES[OLD.OPTIONS.index(o)]) for i, o in enumerate(OPTIONS))
WAY_GROUPS = (('Part B: the whole circle, never reset', 1),
              ('Part B: the whole circle, a reset after each iteration. The new point is:', 2),
              ('Part B: two points of the circle, a reset after each iteration. They are:', 2))
WAY_FRACTALS = (K,)
