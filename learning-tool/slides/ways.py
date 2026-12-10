# -*- coding: utf-8 -*-
"""ways.py : the fixed words of the ways to stand a bulb upright (wish.WAYS), for the slides of part C on which the
reader picks one: the slide that shows the ways (cw) and the slides after it that draw bulbs stood upright by hand.
A slide's slide_common.py takes them from here (WAY_MENU, WAYS, WAY_LINE, WAY_SAME, WAY_FRACTALS, WAY_FINE; cslide.py
reads them). The ways are picked from a menu: WAY_MENU is the word before it, WAYS has the word of each choice.

Partner points are the tool's word for two points of a bulb's edge, one on each side of its own line, that the 2D
formula counts alike from the end where the bulb hangs on (wish._edge_pairs)."""

WAY_MENU = 'Way'                                             # the word before the menu
# the way (wish.WAYS), the word of its choice in the menu
WAYS = ((1, '1: rotated'), (2, '2: slid, rotated'), (3, '3: slid, rotated, straightened'))
WAY_LINE = {
    1: ('Way 1. As on slide 1: each bulb is rotated a quarter round its own line, so every point goes up over the nearest point of that line. '
        'Partner points that lie slanted across the line end up over different points of it: the upright bulb leans.'),
    2: ('Way 2. Each side bulb is first slid along the own line: to the middle between the point under it and the point under its partner, and to the mean of their two heights. '
        'Partner points then stand one over the other. The side bulbs keep their slant.'),
    3: ('Way 3. As way 2, and each side bulb is also rotated in the upright surface, until the line from where it hangs to the partner point stands upright.'),
}
# the line in their place for a fractal on which the three ways give the same shape, or so nearly that the page holds
# one shape for the three: on the Basilica they agree to a third of a grid step, on the Rabbit a place stands about a
# hundredth of its bulb's length apart from way to way (at most a twenty-fifth), on Twisted a fifteenth (at most a quarter)
WAY_SAME = ('The three ways give the same shape here, or very nearly: on the Rabbit a place moves by about a hundredth of its bulb\'s length from way to way, on the Basilica not at all. '
            'The picture shows way 1. On this fractal partner points lie straight across the own line; on Twisted they lie aslant.')
WAY_FRACTALS = (3,)                  # the fractals on which the ways differ: a page holds the shapes of each way for these only
WAY_FINE = ((2, 'High'),)            # the finer solids a page holds for ways 2 and 3 (the choices of the Resolution menu beyond them show these)
