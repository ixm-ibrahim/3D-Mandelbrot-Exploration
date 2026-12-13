# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 2, "three ways to stand a bulb upright" (what cslide.py and
frames.py read). The folder is cw: the slide was put in after slide 1, and the folders c2 to c6 hold slides 3 to 7.

Everything on this slide is THE MANUAL APPROACH (wish.py, one folder up), as on slide 1. The plain way to stand a
bulb upright is a quarter round its spine. That is the same from both sides only where the two sides of a bulb lie
straight across its spine from each other, and on Twisted they do not. The slide shows what the formula says lies
across from what (partner points, wish._edge_pairs) and three ways to stand a bulb upright (wish.WAYS): the reader
picks one from the Way menu, and the pick goes along to the slides after this one that have that menu. Slide 1 is
drawn in the third way. The last step also lays the line across of slide 1 on every bulb (across.py), by the way
picked."""
import ways as _ways

NAME = 'three-ways-to-stand-a-bulb-upright'
HEADING = 'Standing a bulb upright: three approaches to choose from'
UNDER = ('The plain way to stand a bulb upright is a quarter round its spine (approach 1). On Twisted the upright bulb then leans: the two sides of a bulb do not lie straight across its spine from each other. '
         'Two other approaches take the lean out; slide 1 was drawn with approach 3. Pick one from the menu; the slides after this one follow it. '
         'On the Basilica and the Rabbit the two sides do lie straight across, so the three give the same shape there, or very nearly: that is the check that each is carried out right.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('wish', 'A choice still to be made.', 'Still the manual approach of slide 1: copies of bulbs, rotated up to where we say they go. The three approaches are three versions of it.')
STAGE_LINE = {
    0: 'The flat fractal from above, with the spines of its biggest bulbs.',
    1: ('1. Partner points. The 2D formula gives every point of a bulb’s edge an angle: a share of a full circle from 0 to 1, counted round the edge from the root (0), where the bulb hangs on; the far end is at 1/2. '
        'The points at an angle t and at 1 - t, one on each side, are partners; the biggest side bulbs hang at such points. '
        'The red lines join some partners: on the Basilica and the Rabbit they cross the bulb spine squarely, on Twisted they slant.'),
    2: ('2. Stood upright, by the approach picked. The red lines stand up with the bulbs. '
        'Where they lean, the bulbs on top are not over the bulbs underneath.'),
    3: ('3. From the side: the upright bulbs seen face on. '
        'Where the red lines stand upright, the top is the mirror image of what is underneath, as far as the two sides of the bulb are alike.'),
    4: '4. Inflated as in part B: the flat fractal and what stands upright. Then the line across of slide 1, bulb after bulb, laid by the approach picked.',
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Partner points', 2: '2 Stood upright', 3: '3 From the side', 4: '4 Inflated'}
PLAY = 'Play'
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles).
                                             # (The line across of the last step is not worked out on that grid: its last frame has no such tiles, and shows High.)
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 5000, 2: 4500, 3: 4500, 4: 5000}      # how long the last frame of each step stays, in milliseconds
# the ways of standing a bulb upright the reader picks from (ways.py), and the finer solids the page holds
WAY_MENU, WAYS, WAY_LINE, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF = _ways.WAY_MENU, _ways.WAYS, _ways.WAY_LINE, _ways.WAY_FRACTALS, _ways.WAY_FINE, _ways.WAY_FINE_OF
# of every fractal in way 1: the solids from every second place of the grid and from every place; ways 2 and 3 stop at
# every second place (ways.WAY_FINE): the page holds every fractal three times
