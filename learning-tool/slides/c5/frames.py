# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 5, "the same step again, round each bulb's own line". Run by cslide.py:

    python ..\\cslide.py c5               the whole slide          python ..\\cslide.py c5 --only 0,16,45    a first look

The story is slide 2's, frame for frame (c2\\frames.py: the storyboard, the bulb the picture goes close to, the
three rounds), but nothing is rounded by hand: every solid is swollen by the rule of slide 4 (as far out of its
surface as its flat point is from the edge of the flat fractal; wish.Scene.swell_to(1)). So the file of slide 2 is
read a second time with that setting, the words of this slide and a name of its own for the labels' places.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cslide as C

S = C.words(HERE)
F = C.variant(os.path.join(HERE, '..', 'c2'), 'frames', 'c5_frames_of_c2', S=S, POINTED=1.0, TAG='c5')
PARTS = F.PARTS; BOARD = F.BOARD; draw = F.draw; prepare = F.prepare
