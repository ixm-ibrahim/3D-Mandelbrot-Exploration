# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part D's first slide: the seam between a flat bulb and its vertical bulb, and
the line we expect in its place. The pictures: frames.py; everything else: cslide.py, one folder up.

A wish, as part C's first slide is one: everything is put where we say it goes (the manual approach: ..\\skin.py sets
a copy of a bulb, with the bulbs on its edge, across the bulb; the vertical bulbs are ..\\wish.py's, by approach 3,
which part C's slide 8 settles on). The slide has no menu. The skin on either side of the line is the next slide's
(..\\d2)."""
NAME = 'line-between-flat-and-vertical-bulbs'
HEADING = 'The seam between a flat bulb and its vertical bulb'
UNDER = ("Part C left a bare, straight seam between a flat bulb and the vertical bulb over it. "
         "The flat fractal has nothing like it. The wish: its edge goes there, with the bulbs that hang on it.")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "A copy of the bulb, with the bulbs on its edge, set across the bulb by hand. The vertical bulbs are made by approach 3 of part C. No formula is run in space.")
STAGE_LINE = {
    0: 'The seam (red): straight from the vertical bulb down to the flat bulb, with nothing on it.',
    1: '1. The edge of the flat fractal, from the same bulb to the end of the spine (red): it bends all the way, and bulbs hang all along it.',
    2: ('2. The wish: that edge in place of the seam. The bulb, with the bulbs on its edge, is stood upright, rotated a quarter of the way round, '
        'and fitted between the two flat bulbs and the two vertical bulbs.'),
}
STAGE_BUTTON = {0: 'The seam', 1: '1 The edge', 2: '2 The line'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2)
STILL = ()                                   # (a press on a button of these would show the step's one frame and play nothing)
HOLD_MS = {0: 4000, 1: 4500, 2: 7000}        # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
FINE = ((2, 'High'),)
