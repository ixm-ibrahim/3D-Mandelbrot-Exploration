# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part B's slide "A reset after each iteration", for its page with the 3D view.

The heading, the buttons, the list's word and its entries are the words of ..\\s7\\slide_common.py, read from there.
The old slide has a line of its own for every step of every pick, with numbers counted for the fractal that shows
(how high the new point is, after how many iterations it has flown off, up to which height a point is kept, how high
the shape is). The page shows exactly those lines: frames.py gives them to cslide.py for every fractal and every pick
(frames.lines), and the fixed lines here stand only where one of them is missing.
The five picks are the choices of the page's menu: for cslide.py they are the slide's "ways" (WAYS), numbered 1 to 5
in the order of picks.PICKS."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bspace as BS
OLD = BS.words_of('s7', globals(), names=('NAME', 'HEADING', 'STAGE_BUTTON', 'PLAY', 'FRACTALS', 'STAGES', 'HOLD_MS'))

UNDER = ('After one iteration the warped sphere is thrown away and a fresh round sphere is put up. Which place of the warped sphere or of its warped circle '
         'becomes the new point is a choice. Choose it in the menu and see the 3D shape it gives.')
PICKS = OLD.PICKS                            # picks.py's keys, in the menu's order: for scripts only, never shown
STILL = (0,)
CUSTOM = False                               # the shapes of the steps 4 and 5 are counted for minutes (..\\pickshape.py): not for a fractal of the reader's own
FINE = ((2, 'High'),)                        # five picks for each fractal: the finest solids would make the page too big

LINE_2 = '2. The reset: the warped sphere is thrown away and a fresh round sphere is put up.'
LINE_4 = '4. The 3D shape with this pick.'
STAGE_LINE = {0: OLD.LINE_0, 1: OLD.LINE_1, 2: LINE_2, 3: OLD.LINE_3_A, 4: LINE_4, 5: OLD.LINE_5}

# ---- the menu of the five picks
WAY_MENU = OLD.LIST_WORD
WAYS = tuple((p + 1, word) for p, word in enumerate(OLD.ENTRIES))
WAY_FRACTALS = tuple(k for k, word, name in FRACTALS)
