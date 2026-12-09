# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 4, "a point for each side, and a sphere on the upright
surface". The pictures: frames.py; everything else a slide of part C needs: cslide.py, one folder up.

Nothing on this slide is drawn by hand: a point of an upright surface is rotated down round its body's line onto
one flat point, and the 2D formula decides whether that one stays; the swelling is part B's rule of slide 4 (the
whole circle has to stay), with the upright surface in the flat plane's place."""

NAME = 'sphere-on-the-surface'
HEADING = 'A point for each side, and part B\'s sphere on the upright surface'
UNDER = ('Two points treated alike gave a bulb on top to the Basilica alone (slide 3). So each side of a body\'s line gets a point of its own, '
         'and the upright surface takes the flat plane\'s part: a point beside it gets a sphere with its middle on the surface. '
         'The 2D formula still decides what stays.')
STAGE_LINE = {
    0: 'What the two points of slide 3 kept of the upright surfaces.',
    1: ('1. One flat point in place of two: a point of the surface above the line is rotated a quarter of the way round the line to one side only, '
        'a point underneath to the other side. It is kept if that one flat point stays.'),
    2: ('2. Every point of the surfaces decided that way: the whole second copy of slide 1 stands on them, on all three fractals. '
        'It is thin still, as the flat fractal is.'),
    3: ('3. The same inflation, part B\'s way: a point beside an upright surface gets a sphere. Its middle is the point of the surface nearest to it, '
        'and the sphere meets the surface in a circle, as the sphere of part B meets the flat plane.'),
    4: ('4. Every point of that circle has its flat point: rotated down round the line, the circle lies on the flat plane. '
        'Now the rule of slide 4 of part B: the point is kept if every point of the circle stays, and that is so while the whole circle lies in the flat fractal.'),
    5: ('5. The 3D shape that gives: part B\'s shape of slide 6, and the same shape standing on every upright surface. '
        'Each of these bodies now carries the bulbs of its second copy on top and underneath, swollen by the rule that swells the bodies: '
        'every place reaches as far out of its surface as its flat point is from the edge.'),
}
STAGE_BUTTON = {0: 'Two points', 1: '1 One point for each side', 2: '2 The whole copy', 3: '3 A sphere on the surface', 4: '4 Its circle, laid flat', 5: '5 The 3D shape'}
PLAY = 'Play'
# On the Basilica the two points of slide 3 kept the whole second copy already, so the picture that step 2 ends on is
# the picture of step 0 again. The look at the built page (cslide.py --look) holds the slide to this, and to no other pair.
SAME_END = {0: ((0, 2),)}

# the lettering inside the pictures
LABEL_FLAT = 'its one flat point'                           # step 1, at the flat point the point is rotated to
LABEL_MIDDLE = 'its middle: on the surface'                 # step 3, at the sphere's middle
LABEL_KEPT = 'the whole circle stays: kept'                 # step 4, at the circle on the flat plane

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4500, 2: 5000, 3: 5000, 4: 6000, 5: 7000}      # how long the last frame of each step stays
