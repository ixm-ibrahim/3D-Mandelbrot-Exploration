# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 5, "where the vertical bulbs come from". The pictures:
frames.py; everything else a slide of part C needs: cslide.py, one folder up.

What is told to the rule of this slide: each body's line (slide 4 finds them), and which places of the flat fractal
belong to a body. Everything else is worked out: a point of an upright surface is rotated down round its body's
line onto one flat point, and the 2D formula decides whether that one stays; the swelling is part B's rule of slide 4
(the whole circle has to stay), with the upright surface in the flat plane's place."""

from ways import WAY_MENU, WAYS, WAY_FRACTALS, WAY_FINE_OF, LIE_LINE as WAY_LINE        # the Way menu of slide 2: the rule follows the way picked
NAME = 'where-the-vertical-bulbs-come-from'
HEADING = 'Where the vertical bulbs come from: a rule round each bulb spine'
UNDER = ('With a bulb\'s spine given, its vertical bulbs need no placing by hand: a point is laid down round the spine onto the flat plane, '
         'and there the 2D formula decides. Laying down is standing upright in reverse, in the way picked on slide 2; the menu changes it here too.')
STATUS = ('rule', 'A rule, not yet the final method.',
          'It has to be told which bulb\'s spine to take, and those are the ones slide 4 finds. Part B\'s sphere needed no telling. Slide 6 lets the point find its bulb spine itself.')
STAGE_LINE = {
    0: 'The bulb spines and the upright surfaces of slide 1.',
    1: '1. A point on an upright surface. Laid down round the bulb spine under it, it lies on the flat plane: that is its flat point.',
    2: ('2. The 2D formula decides: the point is kept if its flat point stays. '
        'For every point of the surfaces, this gives the bulbs that were stood upright by hand, still thin.'),
    3: ('3. Thickness, as in part B: a point beside a surface gets a sphere with its middle on the surface. '
        'The sphere meets the surface in a circle.'),
    4: '4. Laid down the same way, the sphere\'s middle is at its flat point and the circle round it on the flat plane. The point is kept if the whole circle stays, as in part B.',
    5: ('5. The 3D shape this gives: part B\'s shape, and the same shape standing on every upright surface. '
        'The vertical bulbs are no longer placed by hand.'),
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
STAGES = (0, 1, 2, 3, 4, 5, 6)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4500, 2: 5000, 3: 5000, 4: 6000, 5: 6000, 6: 6000}      # how long the last frame of each step stays
# Every frame of this slide holds the whole swollen shape, and the page holds every fractal three times (once for each
# way): the solids from every second place of the grid and no finer ones, and of the other ways those of way 3 only
# (way 2 shows Standard): a version of the tool may hold 256 MiB in all
FINE = ((2, 'High'),)
WAY_FINE = {2: (), 3: ((2, 'High'),)}
