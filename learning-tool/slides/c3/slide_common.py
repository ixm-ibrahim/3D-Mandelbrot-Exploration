# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 3, "where the lines come from". The pictures: frames.py;
everything else a slide of part C needs: cslide.py, one folder up.

Nothing on this slide is placed by hand. The lines are the lines of lines.py: the middle body's line, and every
other line found from it by steps back through the 2D formula (z*z + c lays the line of a body onto the line of
the body it lands on; frames.py measures that for every line it draws)."""

NAME = 'where-the-lines-come-from'
HEADING = 'Where the lines come from: the 2D formula'
UNDER = ('The lines of slide 1 need not be placed by hand. The 2D formula lays every body onto another body, and its line onto that body\'s line. '
         'So one line gives all the others.')
STAGE_LINE = {
    0: 'The flat fractal, from above.',
    1: ('1. The middle body. The formula leaves one point of its edge where it is: the root. '
        'The body\'s line runs from the root through the middle to the point opposite.'),
    2: ('2. One step back. The formula lays two other bodies onto the middle body, and their lines onto its line. '
        'So its line, taken back through the formula, gives theirs.'),
    3: '3. Every step back. Each new line gives the lines of the two bodies the formula lays onto its body. So every body gets its line.',
}
STAGE_BUTTON = {0: 'Flat', 1: '1 The middle body', 2: '2 One step back', 3: '3 Every step back'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_ROOT = 'the root'                                    # step 1, at the middle body's root
LABEL_LINE = "the middle body's line"                      # step 1, at the line
LABEL_BACK = 'one step back'                               # step 2, at one of the two new lines

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 4500, 2: 5000, 3: 6000}      # how long the last frame of each step stays
