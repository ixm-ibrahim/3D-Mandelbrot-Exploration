# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 2, "bulbs on bulbs". The pictures: frames.py; everything
else a slide of part C needs: cslide.py, one folder up."""

NAME = 'bulbs-on-bulbs'
HEADING = 'Not only on top: every bulb carries bulbs of its own, all round'
UNDER = ('The second copy is not the end. Each of its bulbs is a body with a line of its own, and gets a copy round that line too, '
         'and so does every bulb of that copy. Drawn by hand: no formula is used yet.')
STAGE_LINE = {
    0: 'The flat fractal with its second copy, swollen, as on the slide before.',
    1: ('1. Closer: a bulb on top of the middle body. It is a body like any other, with bulbs on its two sides and a line of its own: '
        'from the point where it stands to the point opposite.'),
    2: ('2. So it gets a second copy of its own: its bulbs, rotated a quarter of the way round its own line. '
        'They stand out to the front and to the back, and swell as the others did.'),
    3: '3. The same for every body: each bulb of the flat fractal and each bulb of a copy has a line of its own and carries a copy round it.',
    4: ('4. The whole fractal that way: not swollen bulbs alone, but bulbs standing on bulbs, all round each body, and on those again, as far down as one looks. '
        'Drawn here as far as the picture can show: three rounds.'),
}
STAGE_BUTTON = {0: 'The second copy', 1: '1 Closer', 2: '2 A copy of its own', 3: '3 Every body', 4: '4 All round'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_LINE = "the bulb's own line"
LABEL_OWN = 'its own bulbs, rotated to the front'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 4000, 2: 4500, 3: 4000, 4: 6000}      # how long the last frame of each step stays
