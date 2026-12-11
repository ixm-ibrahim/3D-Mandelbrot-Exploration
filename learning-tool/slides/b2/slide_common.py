# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part B's slide "drop the point straight down", for its page with the 3D view.
They are the words of ..\\s2\\slide_common.py, read from there (see ..\\bspace.py)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bspace as BS
BS.words_of('s2', globals())
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles)
