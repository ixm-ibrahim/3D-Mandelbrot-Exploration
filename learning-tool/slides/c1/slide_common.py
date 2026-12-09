# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 1, "a second copy, upright" (what cslide.py and frames.py read).

Everything on this slide is DRAWN BY HAND (wish.py, one folder up): no rule of squaring is used. It shows what the
second wish of slide 1 of part B should come from.
"""
NAME = 'second-copy'
HEADING = 'What we expect: a second copy of the flat fractal, standing upright'
UNDER = ('Bulbs on top of the bodies and underneath are the second wish. This is where they should come from: every body has a line of its own, '
         'and on that line the flat fractal stands a second time, upright. Drawn by hand: no formula is used yet.')
STAGE_LINE = {
    0: 'The flat fractal, seen from above.',
    1: ('1. Every body has a line of its own: it runs through the body from end to end, between the points where the body touches its neighbours. '
        'Shown for the bodies that follow one another end to end, starting from the middle one.'),
    2: ('2. On each line stands an upright surface: flat where the line is straight, bent where the line bends. '
        'Bodies whose lines lie on one straight line share one surface.'),
    3: ('3. On these surfaces a second copy of the flat fractal is expected: each body, with the bulbs on its two sides, rotated a quarter of the way '
        'round its own line. What lay on one side of the line now stands above it, what lay on the other side stands underneath.'),
    4: ('4. The same inflation: the upright copy swells into rounded bodies, just as the flat one does. '
        'Its bulbs are the bulbs on top of the bodies and underneath.'),
}
STAGE_BUTTON = {0: 'Flat', 1: '1 The lines', 2: '2 Upright surfaces', 3: '3 A second copy', 4: '4 The same inflation'}
PLAY = 'Play'
# the labels frames.py writes into the pictures
LABEL_LINE = "a body's own line"                             # step 1, at the middle body's line
LABEL_SURFACE = 'an upright surface on the line'             # step 2, at the middle body's surface
LABEL_COPY = 'the second copy, upright'                      # step 3, at the top of the middle body's copy
LABEL_BULB = 'a bulb on top'                                 # step 4, at the same place
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 3500, 2: 3500, 3: 4500, 4: 5000}      # how long the last frame of each step stays, in milliseconds
