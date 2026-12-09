# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 1, "what we expect" (what cslide.py and frames.py read).

Everything on this slide is PLACED BY HAND (wish.py, one folder up): no rule of squaring is used. It shows what the
second wish of slide 1 of part B should come from. The bodies swell into part B's shape.
"""
NAME = 'what-we-expect'
HEADING = 'What we expect: a second copy, standing upright'
UNDER = ('The flat fractal has bulbs on its sides only. Bulbs on top should come from a second copy of it, stood upright on each body. '
         'Placed by hand: nothing here is computed yet.')
STAGE_LINE = {
    0: 'The flat fractal, from above.',
    1: '1. Every body has a line of its own, from one end to the other. Shown for the bodies that follow the middle one, end to end.',
    2: '2. On each line stands an upright surface. It bends where the line bends.',
    3: ('3. The second copy: each body, with the bulbs on its sides, rotated a quarter round its line. '
        'One side now stands on top, the other underneath.'),
    4: '4. The same inflation as in part B, for the flat fractal and for the copy. The bulbs of the copy are the bulbs on top.',
}
STAGE_BUTTON = {0: 'Flat', 1: '1 The lines', 2: '2 Upright surfaces', 3: '3 The second copy', 4: '4 Inflated'}
PLAY = 'Play'
# the labels frames.py writes into the pictures
LABEL_LINE = "a body's line"                                 # step 1, at the middle body's line
LABEL_SURFACE = 'an upright surface'                         # step 2, at the middle body's surface
LABEL_COPY = 'the second copy'                               # step 3, at the top of the middle body's copy
LABEL_BULB = 'a bulb on top'                                 # step 4, at the same place
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 3500, 2: 3500, 3: 4500, 4: 5000}      # how long the last frame of each step stays, in milliseconds
