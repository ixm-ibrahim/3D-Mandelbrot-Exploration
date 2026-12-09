# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 5, "which own line". The pictures: frames.py; everything
else a slide of part C needs: cslide.py, one folder up.

Slide 4's rule was told which bulb's own line a point takes. On this slide the point finds it: the own line of the
bulb under it (lie.py runs that; frames.py follows two points with it and stops if they do not go the way the
lines below say). The solids are the pieces of slides 1 and 2, swollen as part B's rule swells them."""

NAME = 'which-own-line'
HEADING = 'Which own line: the one of the bulb under the point'
UNDER = ('Slide 4\'s rule had to be told which bulb\'s own line a point takes. It need not be told: a point of space takes the own line of the bulb under it. '
         'A point of a bulb on a bulb finds two own lines that way, one after the other.')
# what the slide is: its kind ('wish' placed by hand, 'worked' worked out, 'rule' a rule that is not the last word), its first words, the rest
STATUS = ('rule', 'A rule, not yet the final method.',
          'The point finds its own line itself. Still read from the flat fractal: where each own line runs (slide 3 finds them) and which smaller bulbs hang on a bulb\'s sides.')
STAGE_LINE = {
    0: 'The 3D shape of slide 4: the flat fractal with its vertical bulbs. There each point was told which own line to take.',
    1: ('1. A point of a vertical bulb, not kept by part B\'s rule: too high above the plane. Straight under it lies a bulb of the flat fractal: the middle bulb. '
        'That bulb\'s own line is the one the point takes.'),
    2: ('2. Rotated a quarter round that own line, the point lies down. Now it is close to the flat plane, over the bulb that slide 1 stood upright, '
        'and part B\'s rule keeps it there. So the point is kept.'),
    3: ('3. A point of a bulb on a bulb (slide 2). Under it lies the middle bulb again. Rotated a quarter round that own line, it is still too high for part B\'s rule: '
        'it is now a point of a vertical bulb on the bulb that was stood upright.'),
    4: ('4. So once more. Under it now lies that bulb, with its own line. Rotated a quarter round it, the point is close to the flat plane, and part B\'s rule keeps it. '
        'Two own lines, found one after the other, neither told.'),
    5: ('5. Every point of space does the same: the own line of the bulb under it, as often as it takes. '
        'Each time that bulb hangs on a side of the bulb before, so it ends by itself. Slide 6 runs this for every point.'),
}
STAGE_BUTTON = {0: 'Vertical bulbs', 1: '1 The bulb under it', 2: '2 It lies down', 3: '3 A bulb on a bulb', 4: '4 Once more', 5: '5 Every point'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_UNDER = 'the own line of the bulb under it'            # step 1, at the middle bulb's own line under the point
LABEL_KEPT = "part B's rule keeps it here"                   # step 2, at the place where the point lies in the end
LABEL_KEPT_AGAIN = 'kept here'                               # step 4, the same for the second point: short, so that it stands beside its place
LABEL_NEXT = 'the own line under it now'                     # step 4, at the own line of the bulb that was stood upright

OPENS_WITH = 'Highest'                       # steps 3 and 4 end close to a bulb on a bulb: the page opens with the finest solids
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 4500, 2: 5000, 3: 5500, 4: 5500, 5: 6000}      # how long the last frame of each step stays
