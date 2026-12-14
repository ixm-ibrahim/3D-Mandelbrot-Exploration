# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 3, "the line across": the yz bulbs, for which there is one
approach. The pictures: frames.py; everything else: cslide.py, one folder up. (The folder is cy: the slide stands
between slide 2, the folder cw, and slide 4, the folder c2.)

Everything on this slide is THE MANUAL APPROACH (wish.py and across.py, one folder up). Slide 2 stood the bulbs
upright (the xz bulbs), by the approach the reader picked there; this slide starts from its last picture and lays
the line across on the bulbs of the flat fractal: a quarter about a bulb's arm and a quarter about its upright
(across.py's head tells the rule in full). The line joins a flat bulb to the vertical bulb the approach gave, so
the menu of slide 2 is here too and changes where the line ends; how the line is laid is the same in each.
The bulbs of a bulb's edge are named by degrees: 0 at an end of the spine, 90 at an end of the arm, 45 halfway.
Slide 4 lays the line on a vertical bulb too."""
import ways as _ways

NAME = 'the-line-across'
HEADING = 'The line across (yz bulbs): one approach, a quarter about the arm and about the upright'
UNDER = ('Slide 2 leaves a bare, straight seam between a flat bulb and the vertical bulb over it. '
         'The rule that stood the bulbs upright fills it: what stands beside a line through a bulb’s middle stands the same way all round that line. '
         'For the line across there is one approach. The menu is slide 2’s: it changes where the vertical bulbs stand, and the line across follows them.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('wish', 'A wish, made by the manual approach.',
          'Still the manual approach of slide 1: copies of a bulb’s flat edge, rotated a quarter about the bulb’s arm and about its upright. No formula is run in space.')
STAGE_LINE = {
    0: 'The flat fractal with its vertical bulbs, inflated: the last picture of slide 2.',
    1: ('1. Closer to the middle bulb. The seam (red): straight from a vertical bulb (an xz bulb) down to the flat bulb beside it (an xy bulb), with nothing on it.'),
    2: ('2. The bulb’s three lines (red): its spine, its arm, its upright. Slide 2 rotated the flat page a quarter about the spine. '
        'Now a quarter about the arm: the flat edge next to each 90 bulb goes up and down, as far as the 45 bulb.'),
    3: ('3. A quarter about the upright: the same edge, next to each vertical bulb, goes to either side, as far as the 45 bulb. '
        'The two meet there: 90, 45, 90. (Any further, and a 0 bulb would land where a 90 bulb stands.)'),
    4: ('4. Every bulb of the flat fractal has its three lines, so every one gets its line across, the largest first. Nothing is fitted to a bulb. '
        'The vertical bulbs have three lines of their own too: the next slide.'),
}
STAGE_BUTTON = {0: 'Vertical bulbs', 1: '1 The seam', 2: '2 About the arm', 3: '3 About the upright', 4: '4 Every flat bulb'}
PLAY = 'Play'
# the labels frames.py writes into the pictures
LABEL_SEAM = 'the seam'                                      # step 1, at the seam, halfway up
LABEL_HALF = 'a 45 bulb'                                     # step 3, where the two halves of a quarter meet
LABEL_ACROSS = 'the line across'                             # step 4, at the middle bulb's line across
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles), the lines across too
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 4500, 2: 6000, 3: 6000, 4: 6000}      # how long the last frame of each step stays, in milliseconds
# the ways of standing a bulb upright the reader picks from (ways.py), and the finer solids the page holds
WAY_MENU, WAYS, WAY_LINE, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF = _ways.WAY_MENU, _ways.WAYS, _ways.WAY_LINE, _ways.WAY_FRACTALS, _ways.WAY_FINE, _ways.WAY_FINE_OF
