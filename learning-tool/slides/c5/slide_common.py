# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 5, "the same step again, round each bulb's own line". The
pictures: frames.py (slide 2's story, with the shapes of slide 4's rule); everything else a slide of part C needs:
cslide.py, one folder up.

No shape on this slide is rounded or pressed into place by hand: every copy is the copy of slide 4 (a quarter rotation
round a body's line, swollen by part B's rule), taken round the line of a body of a copy as well. What is read off the
flat fractal is what slide 4 reads off it: the bodies' lines and which body a place belongs to."""

NAME = 'again-round-each-line'
HEADING = 'The same step again, round each bulb\'s own line: bulbs on bulbs'
UNDER = ('A bulb of the second copy is a body like any other, with a line of its own and bulbs on its two sides. '
         'So the step of slide 4 is taken again, round that line: a point is rotated down round one line after the other until it lies on the flat plane, '
         'and there the 2D formula decides. These are the bulbs on bulbs of slide 2, in the shapes the rule gives.')
STAGE_LINE = {
    0: 'The 3D shape of slide 4: part B\'s shape, and the same shape standing on every upright surface.',
    1: ('1. Closer: a bulb on top of the middle body. It has bulbs on its two sides and a line of its own: '
        'from the point where it stands to the point opposite.'),
    2: ('2. The step of slide 4 round that line: what hangs on the bulb\'s two sides is rotated a quarter of the way round it, to the front and to the back, '
        'and swells by the same rule. A point there is rotated down twice: round the bulb\'s line, then round the body\'s line.'),
    3: '3. The same for every body of the flat fractal and of every copy: each has a line of its own and carries a copy round it.',
    4: ('4. The whole fractal that way: bulbs standing on bulbs, all round each body, and on those again. '
        'Three rounds are drawn; every round is the same step.'),
}
STAGE_BUTTON = {0: 'The 3D shape', 1: '1 Closer', 2: '2 The step again', 3: '3 Every body', 4: '4 All round'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_LINE = "the bulb's own line"
LABEL_OWN = 'its own bulbs, rotated to the front'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4000, 2: 5500, 3: 4000, 4: 6000}      # how long the last frame of each step stays
