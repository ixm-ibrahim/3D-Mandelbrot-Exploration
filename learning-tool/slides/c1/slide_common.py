# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 1, "what we expect" (what cslide.py and frames.py read).

Everything on this slide is THE MANUAL APPROACH (wish.py and across.py, one folder up): we say where each part goes,
and a program puts it there; no formula is run in space. It shows what the second wish of slide 1 of part B,
vertical bulbs, should come from, and the line of bulbs that goes with them: one rule, a quarter about each of a
bulb's three lines (across.py's head tells it in full). The bulbs swell into part B's shape.

The words are those of part B's slide 1: a bulb is a coloured part of the flat fractal, vertical bulbs are the bulbs
on top and underneath. A bulb's THREE LINES go through its middle: its spine (a bulb spine: out to where the bulb
ends on either side, the root where it hangs on and the far end), its arm (to the bulbs over and under its middle)
and its upright. The bulbs of a bulb's edge are named by degrees: 0 at an end of the spine, 90 at an end of the arm,
45 halfway. A bulb has three directions of its own, x along its spine, y along its arm, z up: the flat bulbs are
the xy bulbs, the vertical bulbs the xz bulbs, the bulbs of the line across the yz bulbs (skin.py's head).
(Slide 2, the folder cw, tells the three approaches to the vertical bulbs; slide 3, the folder cy, how the line
across is laid; the folders c2 to c6, c9 and c8 hold slides 4 to 10.)
"""
NAME = 'what-we-expect'
HEADING = 'What we expect: vertical bulbs and a line of bulbs across, from each bulb’s three lines'
UNDER = ('The flat fractal has bulbs on its sides only. The vertical bulbs of part B’s second wish should come from the fractal itself, '
         'by one rule: what stands beside a line through a bulb’s middle stands the same way all round that line.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('wish', 'A wish, made by the manual approach.',
          'We say ourselves where each part of the 3D shape goes: a program copies each bulb of the flat fractal and rotates the copy a quarter about each of the bulb’s three lines. '
          'No formula is run in space: this is the shape we want a formula to give, not a shape a formula gave. '
          'The vertical bulbs are stood upright by approach 3 (slide 2); slide 3 tells how the line across is laid. Slide 8 runs the same rule as a test for every point of space.')
NAMES = ('Names from here on: x runs along a bulb’s spine, y along its arm, z up. '
         'The flat bulbs are the xy bulbs, the vertical bulbs the xz bulbs, the bulbs of the line across the yz bulbs.')
STAGE_LINE = {
    0: 'The flat fractal, from above.',
    1: ('1. Every bulb has three lines through its middle: its spine, from the root where the bulb hangs on to the far end (blue, on the bulbs that follow the middle one, end to end); '
        'its arm, to the bulbs over and under its middle; and its upright (red, on the middle bulb). '
        'A bulb on the edge is named by degrees: a 0 bulb at an end of the spine, a 90 bulb at an end of the arm, a 45 bulb halfway.'),
    2: '2. On each bulb spine stands an upright surface. It bends where the spine bends.',
    3: ('3. Vertical bulbs (xz bulbs): each bulb, with the smaller bulbs on its sides, is rotated a quarter about its spine. '
        'The bulbs of one side now stand on top, those of the other underneath.'),
    4: ('4. The line across (yz bulbs): the same about the other two lines. A quarter about the arm: the flat edge round a 90 bulb goes up and down. '
        'A quarter about the upright: the same edge round the vertical bulb goes to either side. Each goes as far as the 45 bulb, where the two meet: 90, 45, 90. ' + NAMES),
    5: ('5. Every bulb has its three lines, so every bulb gets its line across. Then the same inflation as in part B, for the flat fractal and for all that was stood up.'),
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Three lines', 2: '2 Upright surfaces', 3: '3 Vertical bulbs', 4: '4 The line across', 5: '5 Every bulb, inflated'}
PLAY = 'Play'
# the labels frames.py writes into the pictures
LABEL_LINE = 'a bulb’s spine'                                # step 1, at the middle bulb's spine
LABEL_ARM = 'its arm'                                        # step 1, at the middle bulb's arm
LABEL_UPRIGHT = 'its upright'                                # step 1, at the middle bulb's upright
LABEL_SURFACE = 'an upright surface'                         # step 2, at the middle body's surface
LABEL_COPY = 'the bulb, stood upright'                       # step 3, at the top of the middle bulb as it stands upright
LABEL_BULB = 'a vertical bulb'                               # step 5, at the same place
LABEL_ACROSS = 'the line across'                             # step 5, at the middle bulb's line across, halfway up
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINE = ((2, 'High'),)                        # the Resolution menu's second choice (the tool's build shows the tiles of every place in its stead: cslide.py --tiles 1)
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles), the lines across too
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 5000, 2: 3500, 3: 4500, 4: 7000, 5: 6000}      # how long the last frame of each step stays, in milliseconds
