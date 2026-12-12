# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part D's first slide: the techniques to fill a bare triangle of a bulb's
skin. The pictures: frames.py; everything else: cslide.py, one folder up.

A wish, as part C's slides 1 and 2 are (the manual approach: ..\\mid.py, whose head tells each technique in full). Part C
ends with three lines of bulbs on a bulb (its slide 11), and the skin between them in bare triangles. A line is filled by the flat edge itself; for a triangle
nothing is given. The slide lays out six techniques, each one move that is made again on every piece it leaves, as
red lines and points on the bare skin: nothing is put on the skin here. What each of them puts on it: slide 2
(..\\dm), under the same menu. The technique is the choice of the page's menu (..\\techs.py): for cslide.py the
slide's "ways" (WAYS), numbered as mid.py numbers them.

Each technique has its own line for every step (STEP_LINES): frames.py gives them to cslide.py (frames.lines). The
fixed lines of the page (STAGE_LINE) are the first technique's."""
from techs import WAY_MENU, WAYS, WAY_LINE

NAME = 'techniques-to-fill-a-triangle'
HEADING = 'Techniques to fill a triangle'
UNDER = ("Part C ends with three lines of bulbs on a bulb: on its sides, over its spine and across its middle. The skin between them lies in bare triangles. "
         "A line is filled by the flat edge itself. "
         "For a triangle nothing is given. Here are six techniques: each is one move, made again on every piece it leaves. "
         "Choose one in the menu. Slide 2 shows what each of them puts on the skin.")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "Lines and points drawn by hand on a skin through the three lines of bulbs. Nothing is put on the skin yet. The vertical bulbs (the xz bulbs) are made by approach 3 of part C. No formula is run in space.")

TRIANGLE = ('A bare triangle of skin (red). Corner 1: the end of the spine, 0 degrees. Corner 2: the xy bulb, 90. Corner 3: the xz bulb, 90. '
            'Halfway along each side stands a 45 bulb, the largest of the side. A line fills itself so: between two bulbs that are next to each other stands the largest bulb between them, and so on.')
STEP_LINES = {
    1: {
        0: TRIANGLE,
        1: '1. A bulb in the middle (4), joined to the three corners. Three triangles are left.',
        2: '2. Again: a bulb in the middle of each of the three, joined to its corners. Nine triangles.',
        3: '3. And again: 27 triangles. The three sides of the first triangle are never cut, so the pieces along them grow long and thin.',
    },
    2: {
        0: TRIANGLE,
        1: '1. A bulb in the middle, joined to the 45 bulb of each side. Three pieces are left, each with four sides.',
        2: '2. Again: the middle of each piece, joined to the largest bulb of each of its four sides. Twelve pieces.',
        3: '3. And again: 48 pieces. Every side is cut in two at each round.',
    },
    3: {
        0: TRIANGLE,
        1: '1. A bulb in the middle, joined to the three corners and to the 45 bulb of each side. Six triangles are left.',
        2: '2. Again in each of the six: 36 triangles.',
        3: '3. And again: 216 triangles. Every side is cut in two at each round, and so is every corner.',
    },
    4: {
        0: TRIANGLE,
        1: '1. No bulb in the middle: the 45 bulbs of the three sides are joined to each other. Four triangles are left.',
        2: '2. Again in each of the four: the largest bulbs of its sides, joined to each other. 16 triangles.',
        3: '3. And again: 64 triangles, all of about one size.',
    },
    5: {
        0: TRIANGLE,
        1: ('1. Three bulbs in the middle (4, 5, 6). Each lies between two corners and is joined to both, and the three are joined to each other. '
            'Seven triangles are left.'),
        2: '2. Again in each of the seven: 49 triangles.',
        3: '3. And again: 343 triangles.',
    },
    6: {
        0: TRIANGLE,
        1: '1. The largest circle that fits between the three sides. A bulb stands on its middle.',
        2: '2. Again: the largest circle in each of the three gaps the first one leaves.',
        3: '3. And again: the largest circle in each of the nine gaps.',
    },
}
STAGE_LINE = dict(STEP_LINES[1])             # the page's fixed lines: the first technique's
STAGE_BUTTON = {0: 'The triangle', 1: '1 The move', 2: '2 Again', 3: '3 And again'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3)
STILL = (0, 1, 2, 3)                         # a press on these buttons shows the step's one frame and plays nothing
HOLD_MS = {0: 4500, 1: 5000, 2: 5000, 3: 6000}       # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
FINE = ((2, 'High'),)
OPENS_WITH = 'High'                          # most of the bulbs are small: the page opens with the finer solids
WAY_FRACTALS = tuple(k for k, word, name in FRACTALS)
