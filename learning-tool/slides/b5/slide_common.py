# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part B's slide "The two ends", for its page with the 3D view.
They are the words of ..\\s5\\slide_common.py, read from there (see ..\\bspace.py)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bspace as BS
BS.words_of('s5', globals())
