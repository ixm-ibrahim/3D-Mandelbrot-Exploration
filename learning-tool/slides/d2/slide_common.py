# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part D's third slide: how the skin between the yz line and the bulbs
that are there already (the flat bulbs, the vertical bulbs) is filled. The pictures: frames.py; everything else:
cslide.py, one folder up.

A wish, as part C's slides 1 to 4 are (the manual approach: ..\\skin.py, whose head tells it in full). After part C three lines
of bulbs bound each eighth of the bulb's skin, a bare triangle: the flat edge, the line the vertical bulbs stand on,
and the yz line. Each of the three is set into the triangle again and again, smaller towards the corner
across from it; then the skin itself is raised to them. The slide has no menu; the bulbs are stood upright by
approach 3 throughout.

(Slides 1 and 2, ..\\dt and ..\\dm, ask how a triangle is filled from its middle; this slide and the next fill it without
asking. Both still stand on the yz line as it was first made, the flat edge from 0 to 90: UNDER says so.)"""
NAME = 'filling-the-skin-between-the-lines'
HEADING = 'Filling the skin between the lines'
UNDER = ("Another filling, which does not ask for the middle bulb: each of the triangle’s three lines is set into it again and again, "
         "smaller towards the corner across from it. Then the skin is raised to them. (Still drawn on an earlier form of part C’s yz line.)")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "Copies of the bulb, with the bulbs on its edge, set into the bulb by hand in three directions, and the skin raised to them. The vertical bulbs (the xz bulbs) are made by approach 3 of part C. No formula is run in space.")
STAGE_LINE = {
    0: 'Where part C ended: a bare triangle of skin (red), between the flat edge (xy bulbs), the line over the spine (xz bulbs), and the yz line (yz bulbs).',
    1: '1. The line of the yz bulbs, again: across the spine, for every pair of xy bulbs. The copies get smaller towards the end of the spine.',
    2: '2. The line of the xz bulbs, again: along the spine, moved to either side. The copies get smaller towards the xy bulb.',
    3: '3. The line of the xy bulbs, again: level with the plate, lifted and lowered. The copies get smaller towards the xz bulb.',
    4: '4. All three at once, and the skin is raised to them. Bulbs now hang along lines in three directions.',
}
STAGE_BUTTON = {0: 'The triangle', 1: '1 Across', 2: '2 Along', 3: '3 Level', 4: '4 The skin'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
STILL = (0, 1, 2, 3)                         # a press on these buttons shows the step's one frame and plays nothing
HOLD_MS = {0: 3500, 1: 4500, 2: 4500, 3: 4500, 4: 7000}        # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
FINE = ((2, 'High'),)
