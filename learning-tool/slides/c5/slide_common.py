# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 6, "which bulb, which line". The pictures: frames.py;
everything else a slide of part C needs: cslide.py, one folder up.

Slide 5's test was told which bulb and which of its three lines a point takes. On this slide the point finds them:
the bulb under it, and of that bulb's lines the one round which it comes down kept (lie.py runs that; frames.py
follows three points with it and stops if they do not go the way the lines below say). The solids are the pieces
of slides 1 and 3, swollen as part B's sphere test swells them.

The words say what each thing is where it is first used: part B's sphere test, a bulb spine, lying down (the reader of
this slide may not have the other slides in mind)."""

from ways import WAY_MENU, WAYS, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF, LIE_LINE as WAY_LINE        # the Way menu of slide 2: the test follows the way picked
NAME = 'which-bulb-spine'
HEADING = 'Which bulb, which line: the bulb straight under the point, and one of its three lines'
UNDER = ('Slide 5 was told which bulb and which line a point takes. Here the point finds them: the bulb straight under it, and one of that bulb’s three lines. '
         'It lies down round that line, and part B’s sphere test is asked again.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('test', 'A test for one point of space, not yet a formula.',
          'It looks up two things worked out beforehand from the flat fractal: every bulb’s three lines (slide 4) and which bulbs hang on which.')
STAGE_LINE = {
    0: 'The 3D shape of slide 5: the flat fractal with its vertical bulbs.',
    1: ('1. A point of a vertical bulb. Part B’s sphere test does not keep it: it is too high. '
        'Straight under it (dashed) is the middle bulb, so it takes that bulb’s spine (blue).'),
    2: '2. It lies down round that spine: its height now lies to the side. Now it is low over a side bulb, and the sphere test keeps it.',
    3: '3. A point of a bulb on a bulb. It lies down round the same spine. Left: where it was. Right: where it is now, still too high.',
    4: '4. So it lies down again, round the spine of the bulb now under it (right). Then the sphere test keeps it. Left: both ways down. Neither spine was told.',
    5: ('5. A point of the line across. The middle bulb is under it again, but round that bulb’s spine it does not come down kept. '
        'Round the bulb’s arm (red) it comes down low over the flat fractal, and the sphere test keeps it.'),
    6: ('6. Every point the same: straight down to the bulb under it, down round one of that bulb’s three lines, the sphere test again, as often as it takes. '
        'The spines give the vertical bulbs, the arms and the uprights the lines across.'),
}
STAGE_BUTTON = {0: 'Vertical bulbs', 1: '1 The bulb under it', 2: '2 It lies down', 3: '3 A bulb on a bulb', 4: '4 Once more', 5: '5 Round the arm', 6: '6 Every point'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_UNDER = 'the spine of the bulb under it'               # step 1, at the middle bulb's spine under the point
LABEL_KEPT = 'part B’s sphere test keeps it'                 # step 2, at the place where the point lies in the end
LABEL_WAS = 'where it was'                                   # step 3, in the left picture: the place the point left
LABEL_NOW = 'where it is now'                                # step 3, in the right picture: the place it lies at after the quarter circle
LABEL_NEXT = 'the spine under it now'                        # step 4, at the spine of the bulb that was stood upright
LABEL_KEPT_AGAIN = 'kept here'                               # step 4, the same for the second point: short, so that it stands beside its place
LABEL_ARM = 'the arm of the bulb under it'                   # step 5, at the middle bulb's arm
LABEL_KEPT_ARM = 'kept here'                                 # step 5, at the place where the third point lies in the end

OPENS_WITH = 'Highest'                       # steps 3 and 4 end close to a bulb on a bulb: the page opens with the finest solids
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles).
                                             # (The line across is not worked out on that grid: the last pictures of steps 5 and 6 have no such tiles, and show High.)
STAGES = (0, 1, 2, 3, 4, 5, 6)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 5000, 2: 5500, 3: 7500, 4: 7500, 5: 6500, 6: 6000}      # how long the last frame of each step stays
