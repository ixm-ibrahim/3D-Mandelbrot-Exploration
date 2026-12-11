# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 3, "bulbs on bulbs". The pictures: frames.py; everything
else a slide of part C needs: cslide.py, one folder up. The bulbs are stood upright in the way the reader picked on
slide 2 (the Way menu, ways.py); the page holds the shapes of each way for the fractals on which the ways differ."""
from ways import WAY_MENU, WAYS, WAY_LINE, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF

NAME = 'bulbs-on-bulbs'
HEADING = 'Not only on top: every bulb carries bulbs of its own, all round'
UNDER = ('The vertical bulbs of slide 1 are not the end. Each of them is a bulb with a spine of its own, and the same is done to it: '
         'the bulbs on its sides are rotated a quarter round that spine. And so on, for the bulbs that gives. '
         'Every bulb is stood upright in the way picked on slide 2; the menu changes it here too.')
STATUS = ('wish', 'A wish, made by the manual approach.', 'The manual approach of slide 1 again: copies of bulbs, rotated up round spines to where we say they go. No formula is run in space.')
STAGE_LINE = {
    0: 'The flat fractal with its vertical bulbs, inflated: the last picture of slide 2, in the way picked there.',
    1: ('1. Closer: a vertical bulb on the middle bulb. It is a bulb like any other, with smaller bulbs on its two sides and a spine: '
        'from the point where it stands to the point opposite.'),
    2: ('2. So the same is done to it: the bulbs on its sides are rotated a quarter round its spine. '
        'They stand out to the front and to the back, and are inflated like the others.'),
    3: '3. The same for every bulb: each bulb of the flat fractal and each bulb that was stood up has a spine, and its side bulbs are rotated round it.',
    4: ('4. The whole fractal that way: bulbs standing on bulbs, all round, and on those again, as far down as one looks. '
        'Drawn here as far as the picture can show: three rounds.'),
}
STAGE_BUTTON = {0: 'Vertical bulbs', 1: '1 Closer', 2: '2 Bulbs of its own', 3: '3 Every bulb', 4: '4 All round'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_LINE = "the bulb's spine"
LABEL_OWN = 'its own bulbs, rotated to the front'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles)
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 4000, 2: 4500, 3: 4000, 4: 6000}      # how long the last frame of each step stays
