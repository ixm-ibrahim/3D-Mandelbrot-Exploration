# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 1, "what we expect" (what cslide.py and frames.py read).

Everything on this slide is PLACED BY HAND (wish.py, one folder up): no rule of squaring is used. It shows what the
second wish of slide 1 of part B, vertical bulbs, should come from. The bulbs swell into part B's shape.

The words are those of part B's slide 1: a bulb is a coloured part of the flat fractal, vertical bulbs are the bulbs
on top and underneath. A bulb's own line is the tool's word for the line through its middle from one end to the other.
"""
NAME = 'what-we-expect'
HEADING = 'What we expect: vertical bulbs, from each bulb stood upright'
UNDER = ('The flat fractal has bulbs on its sides only. The vertical bulbs of part B\'s second wish should come from the fractal itself: '
         'each bulb, with the smaller bulbs on its sides, stood upright on its own line.')
# what the slide is: its kind ('wish' placed by hand, 'worked' worked out, 'rule' a rule that is not the last word), its first words, the rest
STATUS = ('wish', 'A wish.', 'Everything on this slide is placed by hand. Nothing is computed yet.')
STAGE_LINE = {
    0: 'The flat fractal, from above.',
    1: '1. Every bulb has its own line, from one end to the other. Shown for the bulbs that follow the middle one, end to end.',
    2: '2. On each own line stands an upright surface. It bends where the line bends.',
    3: ('3. Vertical bulbs: each bulb, with the smaller bulbs on its sides, is rotated a quarter round its own line. '
        'The bulbs of one side now stand on top, those of the other underneath.'),
    4: ('4. The same inflation as in part B, for the flat fractal and for what stands upright. '
        'The bulbs on top and underneath are the vertical bulbs of the second wish.'),
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Own lines', 2: '2 Upright surfaces', 3: '3 Vertical bulbs', 4: '4 Inflated'}
PLAY = 'Play'
# the labels frames.py writes into the pictures
LABEL_LINE = "a bulb's own line"                             # step 1, at the middle bulb's own line
LABEL_SURFACE = 'an upright surface'                         # step 2, at the middle body's surface
LABEL_COPY = 'the bulb, stood upright'                       # step 3, at the top of the middle bulb as it stands upright
LABEL_BULB = 'a vertical bulb'                               # step 4, at the same place
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 3500, 2: 3500, 3: 4500, 4: 5000}      # how long the last frame of each step stays, in milliseconds
