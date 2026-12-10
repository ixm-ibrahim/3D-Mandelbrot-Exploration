# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part B's slide "All the options of part B in one place", for its page with the 3D view.

The heading, the fractals' buttons, the list's word, its groups and its twelve entries, the three views' buttons and
Play are the words of ..\\s9\\slide_common.py, read from there. The line under the picture is the old slide's too: one
for every option, fractal and view, chosen by the counted shape's facts (frames.lines gives them to cslide.py, the
fixed lines here stand only where one of them is missing).
The twelve options are the choices of the page's menu: for cslide.py they are the slide's "ways" (WAYS), numbered 1 to
12 in the order of pairshape.OPTIONS. The three views are the slide's steps.
What the old slide has and this page has not: the second list ("Beside it", two shapes side by side) and the view
"All twelve"."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bspace as BS
OLD = BS.load('s9', 'slide_common')

NAME = OLD.NAME
HEADING = OLD.HEADING
UNDER = 'Choose an option in the menu and see the 3D shape it gives.'
FRACTALS = OLD.FRACTALS
OPTIONS = OLD.OPTIONS                        # the options' keys, in the menu's order: for scripts only, never shown
STAGES = (0, 1, 2)
STAGE_BUTTON = {n: OLD.VIEW_BUTTON[n] for n in STAGES}
PLAY = OLD.PLAY
STILL = (0,)
AUTOPLAY = False                             # the reader chooses what is shown: the page rests on the shape until Play or a view is pressed
HOLD_MS = {0: 2500, 1: 3500, 2: 3500}
CUSTOM = False                               # the shapes are counted for minutes (..\\pickshape.py, ..\\pairshape.py): not for a fractal of the reader's own
FINE = ()                                    # twelve options for each fractal: finer solids would make the page too big

STAGE_LINE = {0: 'The shape: the 3D shape of the option chosen.',
              1: 'From the side: cut through the middle, from left to right, and seen from the side.',
              2: 'From above: the shape seen from straight above.'}
ABOVE_OUTSIDE = ' Grey: what is kept over places outside the flat fractal.'      # in place of the old slide's sentence about the picture from above

# ---- the menu of the twelve options
WAY_MENU = OLD.LIST_WORD
WAYS = tuple((i + 1, word) for i, word in enumerate(OLD.ENTRIES))
WAY_GROUPS = OLD.GROUPS
WAY_FRACTALS = tuple(k for k, word, name in FRACTALS)
