# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part D's second slide: which bulb stands in the middle of a bare triangle of
a bulb's skin. The pictures: frames.py; everything else: cslide.py, one folder up.

A wish, as slide 1 is (the manual approach: ..\\mid.py, whose head tells it in full). Slide 1's line leaves the skin
in triangles between three lines of bulbs. Whatever bulb stands in the middle of one, the lines from the corners to
it are to be stretches of the flat edge, as slide 1's line is. The bulb is the choice of the page's menu: for
cslide.py the slide's "ways" (WAYS), numbered as mid.py numbers them. (The bulbs are stood upright by approach 3
throughout: the menu is not about that.) The names of the bulbs (xy, xz, yz; and by degrees): slide 1 (..\\d1) and
skin.py's head.

Each choice has its own line for every step (STEP_LINES): frames.py gives them to cslide.py (frames.lines), with the
numbers that are counted for the fractal that shows, and step 2's line ends as those numbers say (AGREE). The fixed
lines of the page (STAGE_LINE) are the first choice's."""
NAME = 'the-bulb-in-the-middle'
HEADING = 'The bulb in the middle'
UNDER = ("Slide 1 leaves the skin in triangles, each between three lines of bulbs. Which bulb stands in the middle of one? "
         "Whichever it is, the lines from the corners to it must be stretches of the flat edge, as slide 1’s line is. Choose the bulb in the menu.")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "Copies of the bulb’s own xy bulbs, stood on its skin by hand. The skin is drawn through the three lines. The vertical bulbs (the xz bulbs) are made by approach 3 of part C. No formula is run in space.")

TRIANGLE = ('A bare triangle of skin (red). Corner 1: the end of the spine, 0 degrees. Corner 2: the xy bulb, 90. Corner 3: the xz bulb, 90. '
            'Halfway along each side stands a 45 bulb. The larger dot is 4, the middle.')
STEP_LINES = {
    1: {
        0: TRIANGLE,
        1: ('1. On 4: a 45 bulb. On the flat edge it is next to the 0 end and next to the 90 bulb. '
            'So every line from a corner (red) joins two bulbs that are next to each other, as slide 1’s line does.'),
        2: ('2. The lines, filled: from 1 the flat edge’s stretch from 0 to 45, from 2 and from 3 its stretch from 90 to 45. '
            'To fit, they are laid %s, %s and %s times as large. %s'),
        3: ('3. Again, in the three new triangles. Between 2, 3 and 4 a 67.5 bulb is next to all three corners. '
            'In the other two no bulb is: a 22.5 bulb (shown) is next to 0 and 45, a 67.5 bulb to 90 and 45. There this approach has no single answer.'),
        4: '4. Those lines filled too, on all eight triangles of the skin.',
    },
    2: {
        0: TRIANGLE,
        1: ('1. On 4: a 22.5 bulb. It is next to the 0 end, not to the 90 bulbs: '
            'the lines from 2 and 3 are the flat edge’s stretch from 90 to 22.5, and a 45 bulb hangs on that.'),
        2: ('2. The lines, filled. On the lines from 2 and 3 stand 45 bulbs, larger than the bulb on 4. '
            'The stretches are laid %s, %s and %s times as large. %s'),
        3: '3. Again, in the three new triangles: in each a 45 bulb is next to all three corners.',
        4: '4. Those lines filled too, on all eight triangles of the skin.',
    },
    3: {
        0: TRIANGLE,
        1: ('1. On 4: a 67.5 bulb. It is next to the 90 bulbs, not to the 0 end: '
            'the line from 1 is the flat edge’s stretch from 0 to 67.5, and a 45 bulb hangs on that.'),
        2: ('2. The lines, filled. On the line from 1 stands a 45 bulb, larger than the bulb on 4. '
            'The stretches are laid %s, %s and %s times as large. %s'),
        3: '3. Again, in the three new triangles: a 45 bulb in the two at corner 1, a 78.75 bulb between 2, 3 and 4. Each is next to all three corners.',
        4: '4. Those lines filled too, on all eight triangles of the skin.',
    },
}
STAGE_LINE = dict(STEP_LINES[1])              # the page's fixed lines: the first choice's, without the numbers counted for a fractal
STAGE_LINE[2] = ('2. The lines, filled: from 1 the flat edge’s stretch from 0 to 45, from 2 and from 3 its stretch from 90 to 45. '
                 'Each is laid as many times as large as it takes to fit.')
# how step 2's line ends, by what is counted for the fractal that shows (frames.lines; mid.fit): the three numbers
# agree on 4 / they do not, but would at another place of the triangle (%s: where) / they agree nowhere
AGREE = {
    'here': 'The three lines agree on the size of the bulb on 4.',
    'lopsided': 'On this fractal the triangle is lopsided, and the three lines agree less well.',
    'elsewhere': 'The lines do not agree on the size of the bulb on 4. They would agree %s: that is where this bulb fits, not on 4.',
    'nowhere': 'The lines do not agree on the size of the bulb on 4, and no place of the triangle makes them agree.',
}
WHERE = {'near': 'nearer corner 1', 'far': 'nearer the yz line', 'by': 'a little off the middle'}
AGREE_WITHIN = 1.15                          # the three numbers agree when the largest is at most this many times the smallest
STAGE_BUTTON = {0: 'The triangle', 1: '1 The bulb on 4', 2: '2 The lines', 3: '3 Again', 4: '4 The result'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
STILL = (0, 1, 2, 3, 4)                      # a press on these buttons shows the step's one frame and plays nothing
HOLD_MS = {0: 4500, 1: 5000, 2: 5500, 3: 6000, 4: 7000}        # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
FINE = ((2, 'High'),)
OPENS_WITH = 'High'                          # most of the bulbs are small: the page opens with the finer solids

# ---- the menu of the answers
WAY_MENU = 'Bulb on 4'
WAYS = ((1, 'A 45 bulb'), (2, 'A 22.5 bulb'), (3, 'A 67.5 bulb'))
WAY_FRACTALS = tuple(k for k, word, name in FRACTALS)
WAY_LINE = {
    1: ('A 45 bulb on 4: it is next to all three corners. Each line from a corner is a stretch of the flat edge between two bulbs that are next to each other, '
        'and nothing on a line is larger than the bulb at its end. Any two of the lines together are one of the triangle’s sides again.'),
    2: ('Nearer the end of the spine: a 22.5 bulb on 4, next to corner 1 alone. The lines from 2 and 3 are the stretch from 90 to 22.5, '
        'which has a 45 bulb on it: larger than the bulb on 4.'),
    3: ('Nearer the 90 bulbs: a 67.5 bulb on 4, next to corners 2 and 3. The line from 1 is the stretch from 0 to 67.5, '
        'which has a 45 bulb on it: larger than the bulb on 4.'),
}
