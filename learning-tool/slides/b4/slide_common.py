# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part B's slide "every point of the circle has to stay", for its page with the 3D view.
They are the words of ..\\s4\\slide_common.py, read from there (see ..\\bspace.py)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bspace as BS
BS.words_of('s4', globals())
# The old slide's last step is a slider the reader moves ("Slide the height yourself"). The page of cslide.py has no
# slider: its step 3 plays the slider's positions one after the other, from the plane upward. So the step's words
# are other words here (the old ones stay in ..\\s4\\slide_common.py):
STAGE_LINE = dict(STAGE_LINE); STAGE_BUTTON = dict(STAGE_BUTTON); STILL = (0,)
STAGE_LINE[3] = '3. Every height, one after the other: the point is kept as long as its whole circle lies in the flat fractal, up to the height at which the circle touches the edge.'
STAGE_BUTTON[3] = '3 Every height'
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles)
