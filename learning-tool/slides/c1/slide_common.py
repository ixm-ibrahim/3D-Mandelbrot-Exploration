# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 1, "what we expect" (what cslide.py and frames.py read).

Everything on this slide is THE MANUAL APPROACH (wish.py, one folder up): we say where each part goes, and a program
puts it there; no formula is run in space. It shows what the
second wish of slide 1 of part B, vertical bulbs, should come from. The bulbs swell into part B's shape.

The words are those of part B's slide 1: a bulb is a coloured part of the flat fractal, vertical bulbs are the bulbs
on top and underneath. A bulb's spine (a bulb spine) is the tool's word for the line through the bulb's middle, out to
where the bulb ends on either side. Directions out of a bulb's middle, and the points of its edge, are named as for
internal rays: by an angle that is a share of a full circle, from 0 to 1 (0 to 360 degrees). 0 is the bulb's root (the end
where it hangs on; slide 5 says what it is for the middle bulb), 1/2 is the far end: the spine is the bulb's middle
joined to those two points of its edge.
"""
NAME = 'what-we-expect'
HEADING = 'What we expect: vertical bulbs, from each bulb stood upright'
UNDER = ('The flat fractal has bulbs on its sides only. The vertical bulbs of part B\'s second wish should come from the fractal itself: '
         'each bulb, with the smaller bulbs on its sides, stood upright on its spine.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('wish', 'A wish, made by the manual approach.', 'The manual approach: we say ourselves where each part of the 3D shape goes. A program copies each bulb of the flat fractal and rotates the copy up round the bulb\'s spine, for any c. No formula is run in space: this is the shape we want a formula to give, not a shape a formula gave.')
STAGE_LINE = {
    0: 'The flat fractal, from above.',
    1: ('1. Every bulb has a spine: the line from its middle out to where the bulb ends, on both sides. '
        'A direction out of the middle is named as for internal rays, by its share of a full circle from 0 to 1 (0 to 360 degrees): '
        'the spine goes out at 0, to the root where the bulb hangs on, and at 1/2 (180 degrees), to the far end. '
        'Shown for the bulbs that follow the middle one, end to end.'),
    2: '2. On each bulb spine stands an upright surface. It bends where the spine bends.',
    3: ('3. Vertical bulbs: each bulb, with the smaller bulbs on its sides, is rotated a quarter round its spine. '
        'The bulbs of one side now stand on top, those of the other underneath.'),
    4: ('4. The same inflation as in part B, for the flat fractal and for what stands upright. '
        'The bulbs on top and underneath are the vertical bulbs of the second wish. Slide 2 adds a line of bulbs between them and the flat bulbs.'),
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Bulb spines', 2: '2 Upright surfaces', 3: '3 Vertical bulbs', 4: '4 Inflated'}
PLAY = 'Play'
# the labels frames.py writes into the pictures
LABEL_LINE = "a bulb's spine"                                # step 1, at the middle bulb's spine
LABEL_ROOT = '0: the root'                                   # step 1, at the end of that spine where the 2D formula leaves the bulb's edge in place
LABEL_FAR = '1/2: the far end'                               # step 1, at its other end
LABEL_SURFACE = 'an upright surface'                         # step 2, at the middle body's surface
LABEL_COPY = 'the bulb, stood upright'                       # step 3, at the top of the middle bulb as it stands upright
LABEL_BULB = 'a vertical bulb'                               # step 4, at the same place
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles)
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 3500, 2: 3500, 3: 4500, 4: 5000}      # how long the last frame of each step stays, in milliseconds
