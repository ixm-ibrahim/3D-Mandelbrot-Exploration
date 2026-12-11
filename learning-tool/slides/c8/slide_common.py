# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's last slide, 10: what the vertical bulbs leave bare, and the wish for
surface bulbs that the later parts take up. The pictures: frames.py; everything else: cslide.py, one folder up.

The manual approach, as on slide 1, by approach 3 only (what slide 8 settles on; a bulb is rotated round its spine,
here by other angles than a quarter too): the slide has no menu. The third wish is part B's (slide 1 of part B, "3. Surface
bulbs"); the Lathe is part A's (a flat shape rotated round an axis by every angle: rings)."""
NAME = 'the-surface-bulb-wish'
HEADING = "Still missing: small bulbs all over each bulb's skin"
UNDER = ("The vertical bulbs stand in rows: on top of each bulb and underneath it. "
         "Part B's third wish asks for more: small bulbs all over each bulb's skin.")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "Copies of the middle bulb with its side bulbs, rotated round its spine by the angles named (approach 3 of slide 2). No formula is run in space.")
STAGE_LINE = {
    0: 'The flat fractal with its vertical bulbs, inflated, as slide 1 ends.',
    1: ('1. Closer: the middle bulb carries bulbs in four rows. Two lie in the flat plane, on its sides. Two stand upright, on top and underneath. '
        'The skin between the rows is bare.'),
    2: '2. Eight rows: the bulb, with its side bulbs, is also rotated an eighth and three eighths round its spine.',
    3: ('3. Sixteen rows: every sixteenth. The rows crowd together at the two ends of the spine, and the bulb itself gets a ridge for each. '
        'With every angle, each bulb is drawn out into a ring round the spine: the Lathe of part A.'),
    4: ("4. The wish: surface bulbs. Small bulbs all over each bulb's skin, each on its own patch of skin and shaped like the fractal's own bulbs. "
        'What could give them is the question of the parts that follow.'),
}
STAGE_BUTTON = {0: 'Vertical bulbs', 1: '1 Closer', 2: '2 Eight rows', 3: '3 Sixteen rows', 4: '4 The wish'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
STILL = (0, 2, 3)                            # a press on these buttons shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 5000, 2: 4000, 3: 6000, 4: 6000}      # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
FINE = ()                                    # the tool with part C stands a few MiB under what it may hold (..\..\check.py): no finer solids here
