# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 8, "one test for every point of space". The pictures:
frames.py; everything else a slide of part C needs: cslide.py, one folder up.

The test of slide 7 with the rule of slide 2 (a quarter about each of a bulb's three lines), taken for every point
(lie.py runs it). The steps show what it keeps, sorted by the quarters a point took first. Nothing is measured against the manual approach on the slide: the test is the standard, the
manual approach of slides 1 to 4 was the first sketch of it."""

from ways import WAY_MENU, WAYS, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF, LIE_LINE as WAY_LINE        # the Way menu of slide 3: the test follows the way picked
NAME = 'one-test-for-every-point'
HEADING = 'One test for every point of space: does it belong to the 3D shape?'
UNDER = ('The rule of slide 2, run for every point of space. (1) Part B\'s sphere test: a point is kept if the place under it is inside the flat fractal '
         'and at least as far from the edge as the point is high. (2) If not, the point is rotated a quarter about one of the three lines of the bulb under it '
         '(its spine, its arm, its upright), and (1) is asked again.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('test', 'A test for every point of space, not yet a formula.',
          'A fixed procedure for any point, but not one formula repeated in space: it looks up every bulb\'s three lines and which bulbs hang on which. Those are the 2D formula\'s own count of a bulb, read from the flat fractal first.')
STAGE_LINE = {
    0: 'The flat fractal. The steps show the points the test keeps, sorted by the quarters they took first.',
    1: '1. No quarter: kept by part B\'s sphere test at once. Together they are part B\'s shape.',
    2: '2. A quarter about a spine: the vertical bulbs, on every bulb. The picture plays it backwards: they rise.',
    3: '3. A quarter about an arm or an upright: the line across, on every bulb (slide 2). The next quarter is about a bulb that hangs there, never the same bulb again: only what hangs on a bulb is carried round with it.',
    4: '4. One more quarter, about a line of the next bulb: the bulbs on bulbs of slide 4, and the lines across of the upright bulbs.',
    5: '5. And so on, with no count set: a point stops when the sphere test keeps it, or when no line is left to try. Drawn here: up to three quarters about spines.',
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Part B\'s sphere test', 2: '2 About a spine', 3: '3 About an arm or an upright', 4: '4 Once more', 5: '5 As often as it takes'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = False                               # no solids of a grid four times as fine: with a line across on every bulb they are more than the tool has room for
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4500, 2: 5000, 3: 5500, 4: 5000, 5: 6000}      # how long the last frame of each step stays
