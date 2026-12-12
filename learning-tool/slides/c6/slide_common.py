# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 8, "one test for every point of space". The pictures:
frames.py; everything else a slide of part C needs: cslide.py, one folder up.

The test of slide 7, taken for every point (lie.py runs it). The steps show what it keeps, sorted by how often a
point lay down first. Nothing is measured against the manual approach on the slide: the test is the standard, the
manual approach of slides 1 to 4 was the first sketch of it."""

from ways import WAY_MENU, WAYS, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF, LIE_LINE as WAY_LINE        # the Way menu of slide 3: the test follows the way picked
NAME = 'one-test-for-every-point'
HEADING = 'One test for every point of space: does it belong to the 3D shape?'
UNDER = ('The test of slide 7, run for every point of space. (1) Part B\'s sphere test: a point is kept if the place under it is inside the flat fractal '
         'and at least as far from the edge as the point is high. (2) If not, the point lies down round the spine of the bulb under it, and (1) is asked again.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('test', 'A test for every point of space, not yet a formula.',
          'A fixed procedure for any point, but not one formula repeated in space: it looks up every bulb\'s spine and which bulbs hang on which, worked out beforehand from the flat fractal.')
STAGE_LINE = {
    0: 'The flat fractal. The steps show the points the test keeps, sorted by how often they lay down first.',
    1: '1. Never lying down: kept by part B\'s sphere test at once. Together they are part B\'s shape.',
    2: '2. After lying down once: the vertical bulbs, on every bulb. The picture plays it backwards: they rise.',
    3: '3. After lying down twice: the bulbs on bulbs of slide 4.',
    4: '4. And so on, with no count set: a point stops when the sphere test keeps it, or when no bulb is under it. Drawn here: up to three times.',
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Part B\'s sphere test', 2: '2 Lying down once', 3: '3 Twice', 4: '4 As often as it takes'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles)
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4500, 2: 5000, 3: 5000, 4: 6000}      # how long the last frame of each step stays
