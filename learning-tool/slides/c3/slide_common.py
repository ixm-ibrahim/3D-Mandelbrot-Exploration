# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 3, "two points across the body's own line". The pictures:
frames.py; everything else a slide of part C needs: cslide.py, one folder up.

What the lines say about the three fractals is counted, not assumed: rules.py runs the rule, and frames.py refuses
to draw (facts_hold) when a count no longer fits a line."""

NAME = 'two-points-across'
HEADING = 'Where a bulb on top comes from: two points across the body\'s own line'
UNDER = ('Part B followed two points of a point\'s circle (slide 8). Put them on the line across the body\'s own line: then a point of the upright surface '
         'stands for two flat points, itself rotated a quarter of the way round the line to either side. '
         'The 2D formula moves those, and so it decides which points of the surface are kept. From here on nothing is drawn by hand.')
STAGE_LINE = {
    0: 'The lines and the upright surfaces of slide 1. Which points of a surface are kept?',
    1: ('1. A point of the upright surface on the middle body\'s line, with its sphere and its circle as in part B. '
        'Two points of the circle are followed, as on slide 8 of part B: here the two on the line across the body\'s own line.'),
    2: ('2. They are the point itself, rotated a quarter of the way round the body\'s line: once to one side, once to the other. '
        'So every point of the surface has its two flat points, and the 2D formula can move them.'),
    3: ('3. Every point of the surfaces followed that way, with the reset of slide 8 after each iteration. What is kept is drawn solid. '
        'On the Basilica the flat fractal itself stands on its line, with a bulb on top of every body. On the Rabbit only the bodies stand, on Twisted not even the whole bodies.'),
    4: ('4. Why: seen from above, one iteration moves the two flat points (arrows), and the reset puts the fresh sphere half way between them. '
        'The Basilica\'s lines lie on one straight line, and c lies on it too: two points that mirror each other across it are moved to two that mirror each other again, '
        'and half way between them is on the line, in the flat fractal. The Rabbit and Twisted have no such line: half way lies outside the flat fractal, '
        'and the point has flown off after 10 iterations on the Rabbit, 20 on Twisted.'),
    5: ('5. The whole 3D shape with these two points: every body rises to a ridge like a roof. On the Basilica a bulb stands on top of each body and underneath; '
        'on the Rabbit and on Twisted none. So a bulb on top comes from a quarter rotation round the body\'s line. '
        'Two points treated alike give it only to a fractal that is the same on both sides of its lines.'),
}
STAGE_BUTTON = {0: 'The surfaces', 1: '1 Two points', 2: '2 A quarter rotation', 3: '3 What is kept', 4: '4 Why', 5: '5 The 3D shape'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_POINT = 'a point of the surface'
LABEL_ROTATED = 'the point, rotated'
LABEL_IN = 'half way: on the line again'
LABEL_OUT = 'half way: outside the fractal'

# what the lines above say about the fractals, for facts_hold (frames.py): of the places of the second copy's BULBS,
# the share that stands with two points
WHOLE_COPY = (0,)                            # the fractals whose second copy stands whole: at least WHOLE_LEAST of its bulbs
BODIES_ONLY = (1, 3)                         # the fractals of which only the bodies stand: at most NONE_MOST of its bulbs
WHOLE_LEAST = 0.98
NONE_MOST = 0.05
FLOWN = {1: 10, 3: 20}                       # after how many iterations the point followed has flown off (step 4's line)

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4500, 2: 4500, 3: 6000, 4: 6500, 5: 7000}      # how long the last frame of each step stays
