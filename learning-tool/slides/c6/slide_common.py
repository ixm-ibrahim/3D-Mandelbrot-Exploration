# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 6, "one rule for every point of space". The pictures:
frames.py; everything else a slide of part C needs: cslide.py, one folder up.

The rule of slide 5, taken for every point: lie.py runs it on a grid of space and measures it against the pieces
slide 2 placed by hand. The numbers of each fractal stand in the pictures (frames.py takes them from lie.numbers)."""

NAME = 'one-rule-for-every-point'
HEADING = 'One rule for every point of space: part B\'s rule, lying down as often as it takes'
UNDER = ('Slides 1 to 5 are one rule now. It is run for every point of a grid of space. '
         'No bulb is placed by hand and no round is counted.')
# what the slide is: its kind ('wish' placed by hand, 'worked' worked out, 'rule' a rule that is not the last word), its first words, the rest
STATUS = ('rule', 'A rule, run for every point.',
          'Nothing is placed by hand. It is not yet a step of squaring in space: the 2D formula is used on the flat plane only, '
          'and where the own lines run and which bulbs hang on a bulb\'s sides is read from the flat fractal.')
STAGE_LINE = {
    0: 'The flat fractal, from above.',
    1: ('1. The rule begins with part B\'s rule: a point is kept if the place under it is at least as far from the flat fractal\'s edge as the point is high. '
        'The points kept that way never lie down: part B\'s shape.'),
    2: ('2. A point that is not kept lies down: it is rotated a quarter round the own line of the bulb under it, and part B\'s rule is asked again. '
        'Kept after lying down once: the vertical bulbs, on every bulb.'),
    3: ('3. Still not kept: it lies down again, round the own line of the bulb that is under it now. '
        'Kept after lying down twice: the bulbs on bulbs of slide 2.'),
    4: ('4. And so on, as often as it takes. No round is counted: a point stops when it is kept or when it cannot lie down any more. '
        'Drawn as far as the picture can show: three times.'),
    5: ('5. The rule was run for every point of a grid of space. The pictures draw the pieces slide 2 placed by hand, which are finer than the grid; '
        'the number says how much of them the rule keeps. Where an own line bends sharply the two differ. '
        'What squaring in space would do instead is still open.'),
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Part B\'s rule', 2: '2 Lying down once', 3: '3 Twice', 4: '4 As often as it takes', 5: '5 Measured'}
PLAY = 'Play'

# the lettering inside the pictures: the numbers are the fractal's own (lie.numbers)
LABEL_SHARE = '%s of the kept points'                        # steps 1 to 4: the share of the kept points that lay down so many times
LABEL_LEAST = 'less than 0.01% of the kept points'           # the same, where the share is smaller than that
LABEL_NONE = 'none on this grid: smaller than its points are apart'       # the same, where no point of the grid lay down so many times
LABEL_GRID = '%s million points of space, %s apart'          # step 5: the grid the rule was run on
LABEL_MEASURED = 'the rule keeps %s of the pieces placed by hand'       # step 5: the share of the places inside those pieces that the rule keeps

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 4500, 2: 5000, 3: 5000, 4: 5500, 5: 7000}      # how long the last frame of each step stays
