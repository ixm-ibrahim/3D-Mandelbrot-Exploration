# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 4, "bulbs on bulbs". The pictures: frames.py; everything
else a slide of part C needs: cslide.py, one folder up. The slide does to a vertical bulb what slides 2 and 3 did to
the bulbs of the flat fractal: its side bulbs are rotated a quarter about its spine (its xz bulbs), and its line
across is laid about its arm and its upright (its yz bulbs); then the same for every bulb. The bulbs are stood
upright in the way the reader picked on slide 2 (the menu, ways.py); the page holds the shapes of each way.
The first picture is slide 3's last: the lines across on the bulbs of the flat fractal (across.py)."""
from ways import WAY_MENU, WAYS, WAY_LINE, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF

NAME = 'bulbs-on-bulbs'
HEADING = 'Not only on top: every bulb carries bulbs of its own, all round'
UNDER = ('The vertical bulbs of slide 2 and the lines across of slide 3 are not the end. Each vertical bulb is a bulb with three lines of its own, and both are done to it: '
         'its side bulbs are rotated a quarter about its spine, and its line across is laid about its arm and its upright. And so on, for the bulbs that gives. '
         'Every bulb is stood upright by the approach picked on slide 2; the menu changes it here too.')
STATUS = ('wish', 'A wish, made by the manual approach.', 'The manual approach of slide 1 again: copies of bulbs, rotated a quarter about a line of their bulb to where we say they go. No formula is run in space.')
STAGE_LINE = {
    0: 'The flat fractal with its vertical bulbs and its lines across, inflated: the last picture of slide 3.',
    1: ('1. Closer, without the lines across: a vertical bulb on the middle bulb. It is a bulb like any other, with smaller bulbs on its two sides and three lines of its own. '
        'Its spine runs from the point where it stands to the point opposite.'),
    2: ('2. Slide 2’s operation on it (its xz bulbs): the bulbs on its sides are rotated a quarter about its spine. '
        'They stand out to the front and to the back, and are inflated like the others.'),
    3: ('3. Slide 3’s operation on it (its yz bulbs): its own line across. A quarter about its arm, then a quarter about its upright (red), '
        'from the side bulbs that kept their place to the ones that were rotated.'),
    4: ('4. The same for every bulb. Each bulb of the flat fractal and each bulb that was stood up has its own three lines: '
        'so it gets its own vertical bulbs and its own line across.'),
    5: ('5. The whole fractal that way: bulbs standing on bulbs, all round, and on those again, as far down as one looks. '
        'Drawn here as far as the picture can show: three rounds of vertical bulbs, and the line across on the biggest bulbs.'),
}
STAGE_BUTTON = {0: 'With lines across', 1: '1 Closer', 2: '2 Its xz bulbs', 3: '3 Its yz bulbs', 4: '4 Every bulb', 5: '5 All round'}
PLAY = 'Play'

# the lettering inside the pictures
LABEL_LINE = 'the bulb’s spine'
LABEL_OWN = 'its own bulbs, rotated to the front'
LABEL_ACROSS = 'its own line across'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles).
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 4000, 2: 4500, 3: 6000, 4: 4000, 5: 6000}      # how long the last frame of each step stays
