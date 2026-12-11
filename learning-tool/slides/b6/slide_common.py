# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part B's slide "The result: the 3D shape", for its page with the 3D view.
They are the words of ..\\s6\\slide_common.py, read from there (see ..\\bspace.py), without the old slide's last
step (see-through: a haze round the shape), which the 3D view has no shape for."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bspace as BS
BS.words_of('s6', globals())
STAGES = (0, 1, 2)
STAGE_LINE = {n: STAGE_LINE[n] for n in STAGES}; STAGE_BUTTON = {n: STAGE_BUTTON[n] for n in STAGES}; HOLD_MS = {n: HOLD_MS[n] for n in STAGES}
HOLD_MS[2] = 5000
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles)
