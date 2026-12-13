# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 4, "where a bulb's lines come from". The pictures: frames.py;
everything else a slide of part C needs: cslide.py, one folder up.

Nothing on this slide is chosen by us. The bulb spines are the lines of lines.py: the middle bulb's spine (the
straight stretch from its root to its middle, taken back through the 2D formula until it no longer changes; for
Twisted, where the stretch winds round the middle instead, read from the bulb's shape), and every other spine found from it by steps back
through the formula (z*z + c lays the spine of a bulb onto the spine of the bulb it lands on; frames.py
measures both before it draws a frame). The arm is the line u = 0 of the bulb's own coordinates (own.py): one round
of the formula lays it onto the far half of the spine (measured too), but for Twisted.

The standard words, given once on this slide: on the Basilica and the Rabbit a bulb spine is the bulb's two internal
rays of angle 0 and 1/2, joined at the bulb's middle, and its arm the internal rays of angle 1/4 and 3/4. On Twisted
internal rays in that sense do not exist (its cycle rotates with every round), and the spine joins the same two
points of the edge through the middle."""

NAME = 'where-the-bulb-spines-come-from'
HEADING = 'Where a bulb’s lines come from: the 2D formula'
UNDER = ('A bulb’s lines are not chosen by hand. The 2D formula lays every bulb onto another bulb, and its lines onto that bulb’s lines: '
         'so the middle bulb’s spine gives all the others. The arm comes from the spine by the formula too.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('worked', 'Worked out from the 2D formula.', 'One exception: for Twisted the middle bulb’s spine and arm are read from the bulb’s shape (steps 3 and 4).')
STAGE_LINE = {
    0: 'The flat fractal, from above.',
    1: '1. The middle bulb. The formula leaves one point of its edge in place: the root. The spine has to join the root and the middle.',
    2: '2. A first try: the straight stretch from the root to the middle, taken back through the formula once round the cycle. A spine has to come back onto itself.',
    3: ('3. Its spine: what the stretch settles on when it is taken back again and again, and its mirror image through the middle (known as the internal rays of angle 0 and 1/2). '
        'On Twisted the stretch winds round the middle instead: there the spine is read from the bulb’s shape.'),
    4: ('4. Its arm. One round of the formula doubles the angles inside a bulb. So the far half of the spine, taken back once round the cycle, gives two lines from the middle: '
        'the arm (the internal rays of angle 1/4 and 3/4). Taken back again, the arm gives the lines to the 45 bulbs. '
        'The upright stands on spine and arm at the middle. On Twisted the arm is read from the bulb’s shape.'),
    5: '5. One step back. The formula lays two other bulbs onto the middle bulb: so its spine, taken back, gives theirs, and its arm their arms.',
    6: '6. Every step back. Each new spine gives two more: so every bulb gets its spine, and its arm the same way (drawn on the first three bulbs only).',
}
STAGE_BUTTON = {0: 'Flat', 1: '1 The middle bulb', 2: '2 A first try', 3: '3 Its spine', 4: '4 Its arm', 5: '5 One step back', 6: '6 Every step back'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_ROOT = 'the root'                                    # step 1, at the middle bulb's root
LABEL_MIDDLE = 'the middle'                                # step 1, at the middle
# step 2, at the stretch when it has been taken back: what frames.py measures decides which of the three is written
LABEL_SAME = 'it comes back onto itself'                   # the stretch does not move at all (the Basilica)
LABEL_NEAR = 'it comes back bent by a hair'                # it moves by less than NEAR of frames.py (the Rabbit)
LABEL_ELSE = 'it comes back wound round the middle'        # it moves by more than that and is longer after every round (Twisted)
LABEL_LINE = 'the middle bulb’s spine'                     # step 3, at the line
LABEL_SHAPE = 'read from the bulb’s shape'                 # step 3 instead, where the stretch winds round the middle
LABEL_ARM = 'its arm'                                      # step 4, at the arm
LABEL_ARM_SHAPE = 'its arm, read from the bulb’s shape'    # step 4 instead, where the stretch winds round the middle
LABEL_BACK = 'one step back'                               # step 5, at one of the two new lines

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles)
STAGES = (0, 1, 2, 3, 4, 5, 6)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 4000, 2: 5000, 3: 5500, 4: 7000, 5: 5000, 6: 6000}      # how long the last frame of each step stays
