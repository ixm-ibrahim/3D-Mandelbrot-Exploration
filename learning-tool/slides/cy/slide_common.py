# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 3, "the line across": the yz bulbs, for which there is one
approach. The pictures: frames.py; everything else: cslide.py, one folder up. (The folder is cy: the slide stands
between slide 2, the folder cw, and slide 4, the folder c2.)

Everything on this slide is THE MANUAL APPROACH (wish.py and across.py, one folder up). Slide 2 stood the bulbs
upright (the xz bulbs), by the approach the reader picked there; this slide starts from its last picture and lays
the line across on the bulbs of the flat fractal: the stretch of a bulb's edge from its 45 bulb to its 90 bulb,
copied twice (frames.py's head tells how; across.py's head tells the rule in full). The line joins a flat bulb to
the vertical bulb the approach gave, so the menu of slide 2 is here too and changes where the line ends; how the
line is laid is the same in each.
The bulbs of a bulb's edge are named by degrees: 0 at an end of the spine, 90 at an end of the arm, 45 halfway.
Slide 4 lays the line on a vertical bulb too."""
import ways as _ways

NAME = 'the-line-across'
HEADING = 'The line across (yz bulbs): one approach, the bulbs from 45 to 90, copied twice'
UNDER = ('Slide 2 leaves a bare, straight seam between a flat bulb and the vertical bulb over it. '
         'It is filled with bulbs the flat fractal has already: the stretch of a bulb’s edge from its 45 bulb to its 90 bulb, copied twice. '
         'For the line across there is one approach. The menu is slide 2’s: it changes where the vertical bulbs stand, and the line across follows them.')
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('wish', 'A wish, made by the manual approach.',
          'Still the manual approach of slide 1: two copies of a bulb’s edge from its 45 bulb to its 90 bulb, one from the flat bulb and one from its upright copy. No formula is run in space.')
STAGE_LINE = {
    0: 'The flat fractal with its vertical bulbs, inflated: the last picture of slide 2.',
    1: ('1. Closer to the middle bulb. The seam (red): straight from a vertical bulb (an xz bulb) down to the flat bulb beside it (an xy bulb), with nothing on it.'),
    2: ('2. From 45 to 90. Red, on the flat edge: the stretch from the 45 bulb to the 90 bulb, with the bulbs that hang on it. '
        'Its copy is rotated a quarter about the arm (the thin red line): the 90 end stays, the 45 end stands halfway up to the vertical bulb. '
        'The other three stretches next to the two 90 bulbs go the same way, up or down.'),
    3: ('3. The second copy. The vertical bulb is a 90 bulb of the bulb’s upright copy, whose edge has the same stretch from 45 to 90 (red). '
        'Its copy is rotated a quarter about the upright (the thin red line), down to the side. '
        'The two copies meet in the 45 bulb: 90, 45, 90. Where their 45 ends do not fall on one place (Twisted), each gives way by half.'),
    4: ('4. Every bulb of the flat fractal gets its line across the same way, the largest first. Nothing is fitted to a bulb. '
        'The vertical bulbs get theirs on the next slide.'),
}
STAGE_BUTTON = {0: 'Vertical bulbs', 1: '1 The seam', 2: '2 From 45 to 90', 3: '3 The second copy', 4: '4 Every flat bulb'}
PLAY = 'Play'
# the labels frames.py writes into the pictures
LABEL_SEAM = 'the seam'                                      # step 1, at the seam, halfway up
LABEL_90 = 'the 90 bulb'                                     # step 2, at the flat 90 bulb the marked stretch of edge ends at
LABEL_45 = 'the 45 bulb'                                     # step 2, at the flat 45 bulb it begins at
LABEL_HALF = 'the 45 bulb of the line'                       # step 3, where the two copies meet
LABEL_ACROSS = 'the line across'                             # step 4, at the middle bulb's line across
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles), the lines across too
STAGES = (0, 1, 2, 3, 4)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 4500, 2: 6000, 3: 6000, 4: 6000}      # how long the last frame of each step stays, in milliseconds
# the ways of standing a bulb upright the reader picks from (ways.py), and the finer solids the page holds
WAY_MENU, WAYS, WAY_LINE, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF = _ways.WAY_MENU, _ways.WAYS, _ways.WAY_LINE, _ways.WAY_FRACTALS, _ways.WAY_FINE, _ways.WAY_FINE_OF
