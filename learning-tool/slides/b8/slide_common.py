# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part B's slide "Two points in place of the circle", for its page with the 3D view.

The heading, the buttons, the list's word and its entries are the words of ..\\s8\\slide_common.py, read from there.
The old slide has a line of its own for every step of every entry, with numbers counted for the fractal that shows
(how high the new point is, after how many iterations it has flown off, up to which height a point is kept, how high
the shape is). The page shows exactly those lines: frames.py gives them to cslide.py for every fractal and every entry
(frames.lines), and the fixed lines here stand only where one of them is missing. Step 6's line alone is new: the 3D
view from above is not a picture that is darker where the shape is higher (LINE_6, ABOVE_OUTSIDE).
The six entries are the choices of the page's menu: for cslide.py they are the slide's "ways" (WAYS), numbered 1 to 6
in the order of pairs.PAIRS."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bspace as BS
OLD = BS.words_of('s8', globals(), names=('NAME', 'HEADING', 'STAGE_BUTTON', 'PLAY', 'FRACTALS', 'STAGES', 'HOLD_MS'))

UNDER = ('Only two points of the circle are followed, opposite each other. After each iteration a fresh round sphere is put on the two moved points. '
         'Two points fix that sphere, but which two points of the fresh circle are followed next is a choice. '
         'Choose it in the menu and see the 3D shape it gives.')
PAIRS = OLD.PAIRS                            # pairs.py's keys, in the menu's order: for scripts only, never shown
STILL = (0,)
CUSTOM = False                               # the shapes of the steps 4 to 6 are counted for minutes (..\\pairshape.py): not for a fractal of the reader's own
FINE = ()                                    # six entries for each fractal, each of several solids: with finer solids the page is 35 MB

LINE_1 = '1. Only two points of the circle are followed. One iteration moves both.'
LINE_2 = '2. The reset: a fresh round sphere is put on the two moved points, its middle half way between them, its circle through both.'
LINE_6 = '6. Seen from above: the shape from straight above.'
ABOVE_OUTSIDE = ' Grey: what is kept over places outside the flat fractal.'      # in place of the old slide's sentence about the picture from above
STAGE_LINE = {0: OLD.LINE_0, 1: LINE_1, 2: LINE_2, 3: OLD.LINE_3_A, 4: OLD.LINE_4_A, 5: OLD.LINE_5, 6: LINE_6}

# ---- the menu of the six entries
WAY_MENU = OLD.LIST_WORD
WAYS = tuple((p + 1, word) for p, word in enumerate(OLD.ENTRIES))
WAY_FRACTALS = tuple(k for k, word, name in FRACTALS)
