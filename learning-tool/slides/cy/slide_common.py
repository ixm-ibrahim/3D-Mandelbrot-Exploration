# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 2: the seam between a flat bulb and its vertical bulb, and
the line we expect in its place. The pictures: frames.py; everything else: cslide.py, one folder up. (The folder is
cy: the slide was put in after slide 1, and the folders cw, c2 to c7, c9 and c8 hold slides 3 to 11.)

The second half of slide 1's wish: everything is put where we say it goes (the manual approach: ..\\skin.py sets a
copy of a bulb, with the bulbs on its edge, across the bulb; the vertical bulbs are ..\\wish.py's, by approach 3,
which slide 9 settles on. Slide 1 rotates them, approach 1: on Twisted its upright bulbs lean, and a leaning bulb
has no cut across it for the line to lie in: skin.yz_way). The bulbs of a bulb's edge are named by degrees here: 0
at an end of the spine, 90 over (under) its middle, 45 halfway. The slide has no menu. The skin on either side of the
line is part D's. The names of the bulbs that the tool goes on with (xy, xz, yz: NAMES, said under the last step) are
told in full in skin.py's head."""
NAME = 'line-between-flat-and-vertical-bulbs'
HEADING = 'What we expect, too: a line of bulbs between a flat bulb and its vertical bulb'
UNDER = ("Slide 1 leaves a bare, straight seam between a flat bulb and the vertical bulb over it. "
         "The flat fractal has nothing like it. The wish: its edge goes there, with the bulbs that hang on it.")
NAMES = ("Names from here on. A bulb has three directions of its own: x along its spine, y across the spine on the plate, z up. "
         "Where the spine bends, they bend with it. The flat bulbs are the xy bulbs, the vertical bulbs the xz bulbs, "
         "and the bulbs of the new line, round the bulb, the yz bulbs.")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "A copy of the bulb, with the bulbs on its edge, set across the bulb by hand. The vertical bulbs are stood upright by approach 3, which takes the lean out of them on Twisted (slide 3). No formula is run in space.")
STAGE_LINE = {
    0: 'The seam (red): straight from the vertical bulb (an xz bulb) down to the flat bulb (an xy bulb), with nothing on it.',
    1: ('1. Count the bulbs on a bulb’s edge by degrees: 0 at the end of the spine, 90 over its middle. The seam joins two 90 bulbs, the xz bulb and the xy bulb, '
        'so a 45 bulb belongs halfway. Red: the flat edge from the 90 bulb to the 45 bulb. It bends all the way, and bulbs hang all along it.'),
    2: ('2. The wish: that stretch in place of the seam, twice. The bulb, with those bulbs on its edge, is stood upright and rotated a quarter of the way round: '
        'the stretch runs from the xz bulb down to the 45 bulb. Its second copy is flipped over and runs from the xy bulb up to the same 45 bulb: 90, 45, 90. '
        'Near the xy bulb the line is shaped as the flat bulb is (on Twisted it bends with it); near the xz bulb, as the bulb stood upright is, square to the spine. '
        + NAMES),
}
STAGE_BUTTON = {0: 'The seam', 1: '1 The edge', 2: '2 The line'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2)
STILL = ()                                   # (a press on a button of these would show the step's one frame and play nothing)
HOLD_MS = {0: 4000, 1: 5500, 2: 7000}        # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
FINE = ((2, 'High'),)
