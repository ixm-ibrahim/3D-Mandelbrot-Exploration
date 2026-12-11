# -*- coding: utf-8 -*-
"""ways.py : the fixed words of the ways to stand a bulb upright (wish.WAYS), for the slides of part C on which the
reader picks one: the slide that shows the ways (cw) and the slides after it that draw bulbs stood upright by the manual approach.
A slide's slide_common.py takes them from here (WAY_MENU, WAYS, WAY_LINE, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF; cslide.py reads
them; the slides that tell the test for a point, 5 to 7, take LIE_LINE as their WAY_LINE). The ways are picked from a menu:
WAY_MENU is the word before it, WAYS has the word of each choice.

Every way is worked out for every fractal, also where the ways must agree. On the Basilica and the Rabbit partner
points lie straight across the bulb spine, so the three ways give the same shape there, or very nearly: on the
Basilica they agree to a third of a grid step, on the Rabbit a place stands about a hundredth of its bulb's length
apart from way to way (at most a twenty-fifth), on Twisted a fifteenth (at most a quarter). That the page shows the
same shape three times there is the check that each way is carried out right (slide 2 says so under its heading).

Partner points are the tool's word for two points of a bulb's edge, one on each side of its spine, that the 2D
formula counts alike from the end where the bulb hangs on (wish._edge_pairs): the points at the angles t and 1 - t
of the edge, counted as a share of a full circle from the root."""

WAY_MENU = 'Way'                                             # the word before the menu
# the way (wish.WAYS), the word of its choice in the menu
WAYS = ((1, '1: rotated'), (2, '2: slid, rotated'), (3, '3: slid, rotated, straightened'))
WAY_LINE = {
    1: ('Way 1. As on slide 1: each bulb is rotated a quarter round its spine, so every point goes up over the nearest point of the spine. '
        'Partner points that lie slanted across the spine end up over different points of it: the upright bulb leans.'),
    2: ('Way 2. Each side bulb is first slid along the spine: to the middle between the point under it and the point under its partner, and to the mean of their two heights. '
        'Partner points then stand one over the other. The side bulbs keep their slant.'),
    3: ('Way 3. As way 2, and each side bulb is also rotated in the upright surface, until the line from where it hangs to the partner point stands upright.'),
}
# the same for the slides that tell the test for a point (5 to 7), where a point lies down: the way's standing in reverse
LIE_LINE = {
    1: ('Way 1. A point lies down by a quarter circle round the bulb spine, and nothing more: what stands over a point of the spine comes down beside that point.'),
    2: ('Way 2. Standing a bulb upright also slid each side bulb along the spine (slide 2). Lying down takes that back: '
        'with the quarter circle the point is slid back along the spine, by as much as the way slid its place. '
        'For that the test needs each bulb\'s partner points as well, and it takes a side bulb back as the stiff piece it was stood up as.'),
    3: ('Way 3. As way 2, and the rotation of each side bulb in the upright surface is taken back as well.'),
}
WAY_FRACTALS = (0, 1, 3)             # the fractals a page holds the shapes of each way for: all of them
WAY_FINE = ((2, 'High'),)            # the finer solids a page holds for ways 2 and 3 (the choices of the Resolution menu beyond them show these)
# ... and for a fractal named here no more than its row: {fractal: row}. None is named now. A version of the tool may
# hold 256 MiB in all (check.py adds it up), and with every way of every fractal it stands a few MiB under that:
# {1: ()} here keeps the Rabbit's ways 2 and 3 at Standard and frees about 9 MiB. (The Basilica's three ways are
# the same bytes nearly everywhere, so its other ways cost next to nothing: see cslide.pared.)
WAY_FINE_OF = {}
