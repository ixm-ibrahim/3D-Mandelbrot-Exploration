# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 2, "three ways to stand a bulb upright" (what cslide.py and
frames.py read): the vertical bulbs (xz bulbs) and nothing else. The folder is cw: the slide was put in after slide 1.
The line across (yz bulbs), for which there is one approach, is slide 3's (the folder cy), and the folders c2 to c6
hold slides 4 to 8.

Everything on this slide is THE MANUAL APPROACH (wish.py, one folder up), as on slide 1. The plain way to stand a
bulb upright is a quarter round its spine. That is the same from both sides only where the two sides of a bulb lie
straight across its spine from each other, and on Twisted they do not. The slide shows what the formula says lies
across from what (partner points, wish._edge_pairs), joins the partners by the bulb's arms through them (arms.py:
the bulb's own straight lines, of which slide 5's arm through the two 90 bulbs is one; on Twisted they cross the
spine at a slant), and shows three ways to stand a bulb upright (wish.WAYS): the reader
picks one from the Way menu, and the pick goes along to the slides after this one that have that menu. Slide 1 is
drawn in the third way: the one that stands every arm up as a straight upright line (wish.py: WAY 3)."""
import ways as _ways

NAME = 'three-ways-to-stand-a-bulb-upright'
HEADING = 'The vertical bulbs (xz bulbs): three approaches to standing a bulb upright'
UNDER = ('The plain way to stand a bulb upright is a quarter round its spine (approach 1). On Twisted the upright bulb then leans: the two sides of a bulb do not lie straight across its spine from each other. '
         'Approach 2 takes the lean out; approach 3 also straightens the arms, and slide 1 was drawn with it. Pick one from the menu; the slides after this one follow it. '
         'On the Basilica and the Rabbit the two sides do lie straight across: approaches 1 and 2 give the same shape there, and approach 3 only straightens the arms, which are a little bent.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('wish', 'A choice still to be made.', 'Still the manual approach of slide 1: copies of bulbs, rotated up to where we say they go. The three approaches are three versions of it.')
STAGE_LINE = {
    0: 'The flat fractal from above, with the spines of its biggest bulbs.',
    1: ('1. Partner points and arms. The 2D formula gives every point of a bulb’s edge an angle: a share of a full circle from 0 to 1, counted round the edge from the root (0), where the bulb hangs on; the far end is at 1/2. '
        'The points at an angle t and at 1 - t, one on each side, are partners; the biggest side bulbs hang at such points. '
        'The red lines are arms: each joins two partners across the spine, the way the bulb’s arm joins its two 90 bulbs (slide 5 finds that one from the formula). '
        'On the Basilica and the Rabbit the arms cross the spine at a right angle; on Twisted they cross it at a slant, as its arm does.'),
    2: ('2. Stood upright, by the approach picked. The arms stand up with the bulbs: leaning in approach 1, bent in approach 2, each one straight upright line in approach 3. '
        'Where an arm leans, the bulbs on top are not over the bulbs underneath.'),
    3: ('3. From the side: the upright bulbs seen face on. '
        'Where the two ends of an arm stand one over the other, the top is the mirror image of what is underneath, as far as the two sides of the bulb are alike.'),
    4: '4. Inflated as in part B: the flat fractal and what stands upright, by the approach picked. The line across is the next slide’s.',
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Partners and arms', 2: '2 Stood upright', 3: '3 From the side', 4: '4 Inflated'}
PLAY = 'Play'
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles).
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 5000, 2: 4500, 3: 4500, 4: 5000}      # how long the last frame of each step stays, in milliseconds
# the ways of standing a bulb upright the reader picks from (ways.py), and the finer solids the page holds
WAY_MENU, WAYS, WAY_LINE, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF = _ways.WAY_MENU, _ways.WAYS, _ways.WAY_LINE, _ways.WAY_FRACTALS, _ways.WAY_FINE, _ways.WAY_FINE_OF
# of every fractal in way 1: the solids from every second place of the grid and from every place; ways 2 and 3 stop at
# every second place (ways.WAY_FINE): the page holds every fractal three times
