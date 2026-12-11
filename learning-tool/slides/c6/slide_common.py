# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 7, "one test for every point of space". The pictures:
frames.py; everything else a slide of part C needs: cslide.py, one folder up.

The test of slide 6, taken for every point: lie.py runs it on a grid of space and measures it against the shape
of the manual approach (slide 3). The numbers of each fractal stand in the pictures (frames.py takes them from lie.numbers)."""

from ways import WAY_MENU, WAYS, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF, LIE_LINE as WAY_LINE        # the Way menu of slide 2: the test follows the way picked
NAME = 'one-test-for-every-point'
HEADING = 'One test for every point of space: does it belong to the 3D shape?'
UNDER = ('Slides 1 to 3 are the manual approach: copies of bulbs, rotated up to where we say they go. This slide copies and rotates nothing. It takes a single point of space and answers, by the same three steps for every point, whether that point belongs to the shape. '
         'A point of space is a place z of the flat plane together with a height h above or below it. '
         '(1) Part B\'s sphere test: if z is inside the flat fractal and at least as far from the fractal\'s edge as the point is high, the point is kept: it belongs to the 3D shape. '
         '(2) If not, the point lies down. It takes the spine of the bulb that z is in (the line through the middle of that bulb, from one end to the other, '
         'round which slide 1 rotated the bulb\'s copy up) and lies down round it. In numbers, for way 1 (a quarter circle): a point that is s along that spine, a beside it and h high '
         'goes to s along, h beside and -a high; for a bulb whose copy rose from the other side, to s along, -h beside and a high. '
         '(3) Then (1) is asked again for the point where it is now. Bulbs stand upright, and points lie down, in the way picked on slide 2; the menu changes it here too.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('test', 'A test, run for every point of space. Not yet a formula for space.',
          'What there is: a fixed procedure that decides for any point of space, and for any c, whether the point belongs to the 3D shape. It gives back the shape of the manual approach (slides 1 to 3); step 5 says how closely. '
          'What there is not yet: one formula that is repeated on the point in space, as squaring and adding c is on the flat plane. The 2D formula is used on the flat plane only, '
          'and the test looks up two things that are worked out beforehand from the flat fractal: the spine of every bulb (slide 4 shows how the 2D formula gives it) and which smaller bulbs hang on which bulb; for ways 2 and 3 also each bulb\'s partner points (slide 2).')
STAGE_LINE = {
    0: 'The flat fractal. Every point of space is put to the test above; the steps show the points it keeps, sorted by how often they lay down first.',
    1: ('1. Kept by (1) at once, never lying down: every point whose place z is inside the flat fractal and at least as far from its edge as the point is high. '
        'Together they are part B\'s shape: over every place as high, and under it as deep, as that place is far from the edge.'),
    2: ('2. Kept after lying down once: the points that (1) does not keep where they are, but does keep after they lie down round the spine of the bulb under them. '
        'They are the vertical bulbs, on every bulb. The picture shows lying down the other way round: each bulb\'s copy rises from the flat fractal to where those points are.'),
    3: ('3. Kept after lying down twice: after the first time (1) still does not keep them, so they lie down again, '
        'round the spine of the bulb that is under them then. They are the bulbs on bulbs of slide 3.'),
    4: ('4. And so on, with no count set. A point stops when (1) keeps it. It is not part of the shape if it cannot lie down: '
        'no bulb is under it, or it is beyond the ends of that bulb\'s spine, or the place it would come down on is not part of that bulb or of what hangs on it, '
        'or the spine would be the one it has just gone round. Drawn here: up to three times.'),
    5: ('5. Measured: the test was run for every point of a grid of space. The picture draws the shape of the manual approach (slide 3), which is finer than the grid; '
        'the number says what share of the places inside it the test keeps. Where the two differ in way 1, a bulb spine is bent there. '
        'The likely reason: the manual approach rotated a small bulb up as a stiff piece, round the straight line that touches the spine where the small bulb hangs, '
        'while the test in way 1 looks straight down from the point for the spine, and beside a bend finds another place of it. '
        'Ways 2 and 3 take each side bulb back as the stiff piece it was stood up as; on Twisted they keep more of the manual approach\'s shape than way 1. '
        'What one formula, repeated in space, would give instead is still open.'),
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Part B\'s sphere test', 2: '2 Lying down once', 3: '3 Twice', 4: '4 As often as it takes', 5: '5 Measured'}
PLAY = 'Play'

# the lettering inside the pictures: the numbers are the fractal's own (lie.numbers)
LABEL_SHARE = '%s of the kept points'                        # steps 1 to 4: the share of the kept points that lay down so many times
LABEL_LEAST = 'less than 0.01% of the kept points'           # the same, where the share is smaller than that
LABEL_NONE = 'none on this grid: smaller than its points are apart'       # the same, where no point of the grid lay down so many times
LABEL_GRID = '%s million points of space, %s apart'          # step 5: the grid the test was run on
LABEL_MEASURED = 'the test keeps %s of the manual approach\'s shape'       # step 5: the share of the places inside the pieces of slide 3 that the test keeps

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles)
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 5500, 2: 6500, 3: 5500, 4: 7000, 5: 9000}      # how long the last frame of each step stays
