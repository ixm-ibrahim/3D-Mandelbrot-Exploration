# -*- coding: utf-8 -*-
"""ways.py : the fixed words of the ways to stand a bulb upright (wish.WAYS), for the slides of part C on which the
reader picks one: the slide that shows the ways (cw) and the slides after it that draw bulbs stood upright by the manual approach.
A slide's slide_common.py takes them from here (WAY_MENU, WAYS, WAY_LINE, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF; cslide.py reads
them; the slides that tell the test for a point, 5 to 7, take LIE_LINE as their WAY_LINE). The ways are picked from a menu:
WAY_MENU is the word before it, WAYS has the word of each choice.

Every way is worked out for every fractal. On the Basilica and the Rabbit partner points lie straight across the
bulb spine: ways 1 and 2 give the same shape there, or very nearly (on the Basilica to a third of a grid step, on the
Rabbit a place stands about a hundredth of its bulb's length apart from the one way to the other), which is the
check that each is carried out right (slide 2 says so under its heading). Way 3 has their outline and their side
bulbs there, and moves the places inside a bulb onto the straight upright lines of its arms (arms.py): the arms are
a little bent in the flat bulb, so a place goes up to a twentieth of the bulb's length along the spine. On Twisted
the ways are far apart (a fifteenth of a bulb's length between ways 1 and 2, at most a quarter).

Partner points are the tool's word for two points of a bulb's edge, one on each side of its spine, that the 2D
formula counts alike from the end where the bulb hangs on (wish._edge_pairs): the points at the angles t and 1 - t
of the edge, counted as a share of a full circle from the root."""

WAY_MENU = 'Vertical bulbs'                                  # the word before the menu: what its choice changes
# the way (wish.WAYS), the word of its choice in the menu. On the slides a way is called an approach ("Way" by itself
# says nothing of what it is a way of): the menu is named after what it changes, its lines begin "Approach 1."
WAYS = ((1, '1: rotated'), (2, '2: slid, rotated'), (3, '3: slid, rotated, straightened'))
WAY_LINE = {
    1: ('Approach 1. Each bulb is rotated a quarter round its spine, as on slide 1. '
        'Where partner points lie slanted across the spine, the upright bulb leans.'),
    2: ('Approach 2. Each side bulb is first slid along the spine, until partner points stand one over the other. '
        'The side bulbs keep their slant, and the arms between partners stay bent.'),
    3: ('Approach 3. As approach 2, and straightened: every arm stands up as one straight upright line, and each side bulb is rotated in the upright surface until it stands upright too.'),
}
# the same for the slides that tell the test for a point (5 to 7), where a point lies down: the approach's standing in reverse
LIE_LINE = {
    1: 'Approach 1. A point lies down by a quarter circle round the bulb spine.',
    2: 'Approach 2. With the quarter circle the point is slid back along the spine, by as much as standing upright slid its place (slide 2).',
    3: 'Approach 3. As approach 2, and the straightening is taken back too: of the arms, and of each side bulb in the upright surface.',
}
WAY_FRACTALS = (0, 1, 3)             # the fractals a page holds the shapes of each way for: all of them
WAY_FINE = ((2, 'High'),)            # the finer solids a page holds for ways 2 and 3 (the choices of the Resolution menu beyond them show these)
# ... and for a fractal named here no more than its row: {fractal: row}. None is named: a part whose shapes are more
# than one place may hold (256 MiB, check.py adds it up) goes to two places (build.py --slides), and nothing is left
# out for room. ({1: ()} here would keep the Rabbit's ways 2 and 3 at Standard, about 9 MiB less. The Basilica's
# three ways are the same bytes nearly everywhere, so its other ways cost next to nothing: see cslide.pared.)
WAY_FINE_OF = {}
