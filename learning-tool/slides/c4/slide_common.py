# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 5, "where the vertical bulbs come from". The pictures:
frames.py; everything else a slide of part C needs: cslide.py, one folder up.

What the test of this slide is told: each body's line (slide 4 finds them), and which places of the flat fractal
belong to a body. Everything else is worked out: a point of an upright surface is rotated down round its body's
line onto one flat point, and the 2D formula decides whether that one stays; the swelling is part B's sphere test of slide 4
(the whole circle has to stay), with the upright surface in the flat plane's place."""

from ways import WAY_MENU, WAYS, WAY_FRACTALS, WAY_FINE_OF, LIE_LINE as WAY_LINE        # the Way menu of slide 2: the test follows the way picked
NAME = 'where-the-vertical-bulbs-come-from'
HEADING = 'Where the vertical bulbs come from: a point laid down round a bulb spine'
UNDER = ('With a bulb\'s spine given, its vertical bulbs need not come from the manual approach of slide 1 (copies of bulbs, rotated up). A single point of space can be tested instead: '
         'the point is laid down round the spine onto the flat plane, and there the 2D formula decides whether it belongs to the 3D shape. Laying down is standing upright in reverse, in the way picked on slide 2; the menu changes it here too.')
STATUS = ('test', 'A test for one point of space, not yet a formula for space.',
          'The test says of a single point whether it belongs to the 3D shape. It has to be told which bulb\'s spine to take, and those are the ones slide 4 finds. Part B\'s sphere needed no telling. Slide 6 lets the point find its bulb spine itself.')
STAGE_LINE = {
    0: 'The bulb spines and the upright surfaces of slide 1.',
    1: '1. A point on an upright surface. Laid down round the bulb spine under it, it lies on the flat plane: that is its flat point.',
    2: ('2. The 2D formula decides: the point is kept if its flat point stays. '
        'For every point of the surfaces, this gives the bulbs that the manual approach of slide 1 stood upright as copies, still thin.'),
    3: ('3. Thickness, as in part B: a point beside a surface gets a sphere with its middle on the surface. '
        'The sphere meets the surface in a circle.'),
    4: '4. Laid down the same way, the sphere\'s middle is at its flat point and the circle round it on the flat plane. The point is kept if the whole circle stays, as in part B.',
    5: ('5. The 3D shape this gives: part B\'s shape, and the same shape standing on every upright surface. '
        'These vertical bulbs do not come from the manual approach: no bulb was copied or rotated up, each point was tested by itself.'),
    6: '6. Once more, round the spine of each vertical bulb: the bulbs on bulbs of slide 3. Three rounds are drawn.',
}
STAGE_BUTTON = {0: 'Spines and surfaces', 1: '1 The flat point', 2: '2 The formula decides', 3: '3 A sphere', 4: '4 Its circle, laid flat',
                5: '5 The 3D shape', 6: '6 Once more'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_FLAT = 'its flat point'                               # step 1, at the flat point the point is rotated to
LABEL_MIDDLE = 'its middle: on the surface'                 # step 3, at the sphere's middle
LABEL_KEPT = 'the whole circle stays: kept'                 # step 4, at the circle on the flat plane

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles)
STAGES = (0, 1, 2, 3, 4, 5, 6)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4500, 2: 5000, 3: 5000, 4: 6000, 5: 6000, 6: 6000}      # how long the last frame of each step stays
# Every frame of this slide holds the whole swollen shape, and the page holds every fractal three times (once for each
# way): way 1 has the solids from every second place of the grid and from every place, ways 2 and 3 from every second
# place (a tool may hold 256 MiB in all; part C stands in a tool of its own)
