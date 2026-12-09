# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 4, "where the second copy comes from". The pictures:
frames.py; everything else a slide of part C needs: cslide.py, one folder up.

What is told to the rule of this slide: each body's line (slide 3 finds them), and which places of the flat fractal
belong to a body. Everything else is worked out: a point of an upright surface is rotated down round its body's
line onto one flat point, and the 2D formula decides whether that one stays; the swelling is part B's rule of slide 4
(the whole circle has to stay), with the upright surface in the flat plane's place."""

NAME = 'where-the-vertical-bulbs-come-from'
HEADING = 'Where the vertical bulbs come from: a rule round each own line'
UNDER = ('With a bulb\'s own line given, its vertical bulbs need no placing by hand: a point is rotated down round the own line onto the flat plane, '
         'and there the 2D formula decides.')
STATUS = ('rule', 'A rule, not yet the final method.',
          'It has to be told which bulb\'s own line to take, and those lines are the ones slide 3 finds. Part B\'s sphere needed no telling. That is still open.')
STAGE_LINE = {
    0: 'The own lines and the upright surfaces of slide 1.',
    1: '1. A point on an upright surface. Rotated a quarter round the own line under it, it lies on the flat plane: that is its flat point.',
    2: ('2. The 2D formula decides: the point is kept if its flat point stays. '
        'For every point of the surfaces, this gives what slide 1 stood upright by hand, still thin.'),
    3: ('3. Thickness, as in part B: a point beside a surface gets a sphere with its middle on the surface. '
        'The sphere meets the surface in a circle.'),
    4: '4. Rotated down round the own line, the circle lies on the flat plane. The point is kept if the whole circle stays, as in part B.',
    5: ('5. The 3D shape this gives: part B\'s shape, and the same shape standing on every upright surface. '
        'The vertical bulbs are no longer placed by hand.'),
    6: '6. Once more, round the own line of each vertical bulb: the bulbs on bulbs of slide 2. Three rounds are drawn.',
}
STAGE_BUTTON = {0: 'Own lines and surfaces', 1: '1 The flat point', 2: '2 The formula decides', 3: '3 A sphere', 4: '4 Its circle, laid flat',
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
BUDGET_MB = 17.0                             # the page without the shapes of its 3D view may be this many MB: the longest slide
