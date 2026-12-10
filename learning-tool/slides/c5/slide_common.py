# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 6, "which own line". The pictures: frames.py; everything
else a slide of part C needs: cslide.py, one folder up.

Slide 5's rule was told which bulb's own line a point takes. On this slide the point finds it: the own line of the
bulb under it (lie.py runs that; frames.py follows two points with it and stops if they do not go the way the
lines below say). The solids are the pieces of slides 1 and 3, swollen as part B's rule swells them.

The words say what each thing is where it is first used: part B's rule, an own line, lying down (the reader of
this slide may not have the other slides in mind)."""

NAME = 'which-own-line'
HEADING = 'Which own line a point takes: the one of the bulb straight under it'
UNDER = ('Part B\'s rule keeps a point of space (it belongs to the 3D shape) if the place straight under it is inside the flat fractal '
         'and at least as far from the fractal\'s edge as the point is high. '
         'A bulb\'s own line runs through its middle from one end to the other; slide 1 made the bulb\'s vertical bulbs by rotating a copy of it, with all that hangs on it, a quarter circle up round that line. '
         'To lie down is the same quarter circle back down: the point\'s height becomes its distance beside the line, and its distance beside the line becomes its height. '
         'Slide 5 had to be told which bulb\'s own line a point takes. Here the point finds it.')
# what the slide is: its kind ('wish' placed by hand, 'worked' worked out, 'rule' a rule that is not the last word), its first words, the rest
STATUS = ('rule', 'A rule, not yet the final method.',
          'The point finds its own line itself. Two things are still worked out beforehand from the flat fractal: '
          'the own line of every bulb (slide 4 shows how the 2D formula gives it) and which smaller bulbs hang on which bulb. Bulbs stand upright here as in way 1 of slide 2.')
STAGE_LINE = {
    0: 'The 3D shape of slide 5: the flat fractal with its vertical bulbs. There each point was told which own line to take.',
    1: ('1. A point of a vertical bulb. Part B\'s rule does not keep it: it is higher above the plane than the place under it is far from the fractal\'s edge. '
        'The dashed line goes straight down from it. The bulb of the flat fractal it meets there is the middle bulb, so the point takes the middle bulb\'s own line (blue).'),
    2: ('2. The point lies down: a quarter circle round that own line (dashed blue). Its height has become its distance beside the line. '
        'So now it is low over the bulb that hangs on the middle bulb there, the bulb whose copy the vertical bulb was. Part B\'s rule is asked again, and keeps it.'),
    3: ('3. A point of a bulb on a bulb (slide 3): of a small bulb on the side of the vertical bulb. Straight under it is the middle bulb again, so it goes a quarter circle round the same own line. '
        'Then the picture splits in two. Left, where the point was: the vertical bulb, with the small bulb on its side. '
        'Right, where it is now: the same bulb lying in the flat fractal, with the small bulb standing on it. There the point is still too high for part B\'s rule.'),
    4: ('4. So it lies down again. Right picture: straight under the point is now the bulb that lies there, so that bulb\'s own line (blue) is the one it takes. '
        'A quarter circle round it brings the point close to the flat plane, where part B\'s rule keeps it. '
        'Left picture: both quarter circles and both own lines together. Neither line was told.'),
    5: ('5. Every point of space does the same: straight down to the bulb under it, a quarter circle round that bulb\'s own line, part B\'s rule again, as often as it takes. '
        'Each time the bulb is a smaller one that hangs on the bulb before, and a point that part B\'s rule keeps stops. Slide 7 runs this for every point.'),
}
STAGE_BUTTON = {0: 'Vertical bulbs', 1: '1 The bulb under it', 2: '2 It lies down', 3: '3 A bulb on a bulb', 4: '4 Once more', 5: '5 Every point'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_UNDER = 'the own line of the bulb under it'            # step 1, at the middle bulb's own line under the point
LABEL_KEPT = "part B's rule keeps it here"                   # step 2, at the place where the point lies in the end
LABEL_WAS = 'where it was'                                   # step 3, in the left picture: the place the point left
LABEL_NOW = 'where it is now'                                # step 3, in the right picture: the place it lies at after the quarter circle
LABEL_NEXT = 'the own line under it now'                     # step 4, at the own line of the bulb that was stood upright
LABEL_KEPT_AGAIN = 'kept here'                               # step 4, the same for the second point: short, so that it stands beside its place

OPENS_WITH = 'Highest'                       # steps 3 and 4 end close to a bulb on a bulb: the page opens with the finest solids
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 5000, 2: 5500, 3: 7500, 4: 7500, 5: 6000}      # how long the last frame of each step stays
