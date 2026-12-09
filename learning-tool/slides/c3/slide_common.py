# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 3, "where the own lines come from". The pictures: frames.py;
everything else a slide of part C needs: cslide.py, one folder up.

Nothing on this slide is placed by hand. The own lines are the lines of lines.py: the middle bulb's own line (the
straight stretch from its root to its middle, taken back through the 2D formula until it no longer changes; for
Twisted, where the stretch winds round the middle instead, read from the bulb's shape), and every other own line found from it by steps back
through the formula (z*z + c lays the own line of a bulb onto the own line of the bulb it lands on; frames.py
measures both before it draws a frame)."""

NAME = 'where-the-own-lines-come-from'
HEADING = 'Where the own lines come from: the 2D formula'
UNDER = ('The own lines of slide 1 need not be placed by hand. The 2D formula lays every bulb onto another bulb, and its own line onto that bulb\'s own line. '
         'So the middle bulb\'s own line gives all the others, and that one is found from the formula too.')
# what the slide is: its kind ('wish' placed by hand, 'worked' worked out, 'rule' a rule that is not the last word), its first words, the rest
STATUS = ('worked', 'Worked out.', 'Nothing on this slide is placed by hand. One exception: for Twisted the middle bulb\'s own line is read from the bulb\'s shape (step 3).')
STAGE_LINE = {
    0: 'The flat fractal, from above.',
    1: ('1. The middle bulb. The formula leaves one point of its edge where it is: the root. '
        'The middle bulb\'s own line has to join the root and the middle.'),
    2: ('2. A first try: the straight stretch from the root to the middle. Each of its points is taken back through the formula, once round the bulbs of the cycle. '
        'An own line has to come back onto itself.'),
    3: ('3. The middle bulb\'s own line: what the stretch settles on when it is taken back again and again, and its mirror image through the middle. '
        'For Twisted the stretch winds round the middle, more with every round, and gives no line through it: there the line is read from the bulb\'s shape.'),
    4: ('4. One step back. The formula lays two other bulbs onto the middle bulb, and their own lines onto its own line. '
        'So its own line, taken back through the formula, gives theirs.'),
    5: '5. Every step back. Each new own line gives the own lines of the two bulbs the formula lays onto its bulb. So every bulb gets its own line.',
}
STAGE_BUTTON = {0: 'Flat', 1: '1 The middle bulb', 2: '2 A first try', 3: '3 Its own line', 4: '4 One step back', 5: '5 Every step back'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_ROOT = 'the root'                                    # step 1, at the middle bulb's root
LABEL_MIDDLE = 'the middle'                                # step 1, at the middle
# step 2, at the stretch when it has been taken back: what frames.py measures decides which of the three is written
LABEL_SAME = 'it comes back onto itself'                   # the stretch does not move at all (the Basilica)
LABEL_NEAR = 'it comes back bent by a hair'                # it moves by less than NEAR of frames.py (the Rabbit)
LABEL_ELSE = 'it comes back wound round the middle'        # it moves by more than that and is longer after every round (Twisted)
LABEL_LINE = "the middle bulb's own line"                  # step 3, at the line
LABEL_SHAPE = "read from the bulb's shape"                 # step 3 instead, where the stretch winds round the middle
LABEL_BACK = 'one step back'                               # step 4, at one of the two new lines

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 4000, 2: 5000, 3: 5500, 4: 5000, 5: 6000}      # how long the last frame of each step stays
BUDGET_MB = 15.5                             # the page without the shapes of its 3D view may be this many MB: six steps, 138 frames for each fractal
