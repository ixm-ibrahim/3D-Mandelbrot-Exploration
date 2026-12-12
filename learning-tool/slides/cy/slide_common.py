# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 2: the seam between a flat bulb and its vertical bulb, and
the one rule that fills it. The pictures: frames.py; everything else: cslide.py, one folder up. (The folder is
cy: the slide was put in after slide 1, and the folders cw, c2 to c7, c9 and c8 hold slides 3 to 11.)

The second half of slide 1's wish, and the rule both halves come from: a bulb has three lines through its middle,
its spine, its arm and its upright, and what stands beside one of them in the flat picture stands the same way all
round it (..\\across.py tells it in full and places it, on every bulb; the vertical bulbs are ..\\wish.py's, by
approach 3, which slide 9 settles on). The bulbs of a bulb's edge are named by degrees here: 0 at an end of the
spine, 90 over (under) its middle, 45 halfway. The slide has no menu. Slide 8 runs the same rule as a test for
every point of space (..\\lie.py). The skin between the lines is part D's. The names of the bulbs that the tool
goes on with (xy, xz, yz: NAMES, said under the last step but one) are told in full in skin.py's head."""
NAME = 'line-between-flat-and-vertical-bulbs'
HEADING = 'What we expect, too: a line of bulbs between a flat bulb and its vertical bulb'
UNDER = ("Slide 1 leaves a bare, straight seam between a flat bulb and the vertical bulb over it. "
         "One rule gives slide 1’s vertical bulbs and fills the seam: what stands beside a line through a bulb’s middle stands the same way all round that line.")
NAMES = ("Names from here on. A bulb has three directions of its own: x along its spine, y across the spine on the plate, z up. "
         "Where the spine bends, they bend with it. The flat bulbs are the xy bulbs, the vertical bulbs the xz bulbs, "
         "and the bulbs of the new line, round the bulb, the yz bulbs.")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "One rule, set by hand on every bulb: a quarter about each of a bulb’s three lines. The vertical bulbs are stood upright by approach 3 (slide 3). Slide 8 runs the same rule as a test for every point of space.")
STAGE_LINE = {
    0: 'The seam (red): straight from the vertical bulb (an xz bulb) down to the flat bulb (an xy bulb), with nothing on it.',
    1: ('1. A bulb has three lines through its middle (red): its spine, to the bulbs at its two ends (its 0 bulbs); its arm, to the bulbs over and under its middle (its 90 bulbs); '
        'and its upright. Slide 1 rotated the whole flat page a quarter about the spine.'),
    2: ('2. The same about the other two lines. A quarter about the arm: the flat edge round the xy bulb goes up and down. '
        'A quarter about the upright: the same edge round the xz bulb goes to either side. Each goes only as far as the 45 bulb, where the two meet: 90, 45, 90. '
        '(Any further, and a 0 bulb would land where a 90 bulb stands.) ' + NAMES),
    3: '3. Every bulb has its three lines, so every bulb gets its line across. Nothing is fitted to a bulb.',
}
STAGE_BUTTON = {0: 'The seam', 1: '1 Three lines', 2: '2 A quarter about each', 3: '3 Every bulb'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3)
STILL = ()                                   # (a press on a button of these would show the step's one frame and play nothing)
HOLD_MS = {0: 4000, 1: 5500, 2: 7000, 3: 6000}        # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
FINE = ((2, 'High'),)
