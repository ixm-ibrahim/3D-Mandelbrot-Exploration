# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part B's slide "Every point its own c", for its page with the 3D view.

The heading, the list's word, its groups and its twelve entries, the three views' buttons are the words of
..\\s10\\slide_common.py, read from there; Play is slide 9's word (the old slide plays nothing). The line under the
picture is the old slide's too: one for every option and view, chosen by the counted shape's facts (frames.lines
gives them to cslide.py, the fixed lines here stand only where one of them is missing).
The twelve options are the choices of the page's menu: for cslide.py they are the slide's "ways" (WAYS), numbered 1 to
12 in the order of pairshape.OPTIONS. The three views are the slide's steps. There is one flat shape, so the page has
no fractal buttons.
What the old slide has and this page has not: the second list ("Beside it", two shapes side by side), the view "All
twelve", and its opening on the second option (the menu opens on its first)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bspace as BS
OLD = BS.load('s10', 'slide_common')

NAME = OLD.NAME
K = OLD.K
HEADING = OLD.HEADING
UNDER = ('Until now c was one place for a whole fractal. Here every point in space is its own c, spot and height: after each iteration its spot is added as c was, '
         'and its height is added to the new point\'s height. The flat points that stay make the Mandelbrot set. '
         'Choose an option in the menu and see the 3D shape it gives.')
FRACTALS = [(K, 'Mandelbrot set', 'mandelbrot')]
OPTIONS = OLD.OPTIONS                        # the options' keys, in the menu's order: for scripts only, never shown
STAGES = (0, 1, 2)
STAGE_BUTTON = {n: OLD.VIEW_BUTTON[n] for n in STAGES}
PLAY = 'Play'
STILL = (0,)
AUTOPLAY = False                             # the reader chooses what is shown: the page rests on the shape until Play or a view is pressed
HOLD_MS = {0: 2500, 1: 3500, 2: 3500}
CUSTOM = False
FINE = ((2, 'High'),)

STAGE_LINE = {0: 'The shape: the 3D shape of the option chosen.',
              1: 'From the side: cut through the middle, from left to right, and seen from the side.',
              2: 'From above: the shape seen from straight above.'}
ABOVE_OUTSIDE = ' Grey: what is kept over places outside the Mandelbrot set.'    # in place of the old slide's sentence about the picture from above

# ---- the menu of the twelve options
WAY_MENU = OLD.LIST_WORD
WAYS = tuple((i + 1, word) for i, word in enumerate(OLD.ENTRIES))
WAY_GROUPS = OLD.GROUPS
WAY_FRACTALS = (K,)
