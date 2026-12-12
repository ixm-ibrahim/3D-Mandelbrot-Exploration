# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part D's second slide: what each technique to fill a bare triangle of a
bulb's skin puts on the skin. The pictures: frames.py; everything else: cslide.py, one folder up.

A wish (the manual approach: ..\\mid.py, whose head tells it in full). Part C ends with three lines of bulbs on a
bulb, and the skin between them in bare triangles. Slide 1 (..\\dt) lays out six techniques to fill one; here each
is carried out, under the same menu (..\\techs.py: for cslide.py the slide's "ways", numbered as mid.py numbers
them). Two things are the same for all six: a point gets the bulb that is next to the most of the bulbs its lines go
to, and a line gets the flat edge's stretch between the bulbs at its two ends. (The bulbs are stood upright by
approach 3 throughout: the menu is not about that.) The names of the bulbs (xy, xz, yz; and by degrees): part C's
slide 2 (..\\cy) and skin.py's head.

Every step's line is made for the technique and the fractal that show (frames.lines), from what mid.py counts: which
bulb a point gets, how many of the bulbs it is to be next to it is next to, whether another bulb is as good, and how
many times as large the lines are laid. The words those lines are made of are here (FIRST, VERDICT, SIZES ...). The
fixed lines of the page (STAGE_LINE) say what a step shows for any technique."""
from techs import WAY_MENU, WAYS, WAY_LINE

NAME = 'what-each-technique-gives'
HEADING = 'What each technique gives'
UNDER = ("The six techniques of slide 1, each carried out. Two things are the same for all of them. A point gets the bulb that is next to the most of the bulbs its lines go to. "
         "A line gets the flat edge’s stretch between the bulbs at its two ends, laid as large as it takes to fit. Choose the technique in the menu.")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "Copies of the bulb’s own xy bulbs, stood on its skin by hand. The skin is drawn through the three lines. The vertical bulbs (the xz bulbs) are made by approach 3 of part C. No formula is run in space.")

TRIANGLE = ('A bare triangle of skin (red). Corner 1: the end of the spine, 0 degrees. Corner 2: the xy bulb, 90. Corner 3: the xz bulb, 90. '
            'Halfway along each side stands a 45 bulb, the largest of the side.')
STAGE_LINE = {
    0: TRIANGLE,
    1: '1. The first move: the bulbs of its points, and its lines (red).',
    2: '2. Its lines, filled: each with the flat edge’s stretch between the bulbs at its two ends.',
    3: '3. Again, in every piece the first move leaves.',
    4: '4. The result, on all eight triangles of the skin.',
}
STAGE_BUTTON = {0: 'The triangle', 1: '1 The first move', 2: '2 Its lines', 3: '3 Again', 4: '4 The result'}
PLAY = 'Play'

# ---- what frames.lines makes the steps' lines of: (the words in bold, the rest); %(...)s: what is counted
FIRST = {
    1: ('1. The bulb on 4.', ' It is to be next to the bulbs at the three corners: %(labels)s. %(verdict)s'),
    2: ('1. The bulb in the middle.', ' It is to be next to the largest bulb of each side: %(labels)s. %(verdict)s'),
    3: ('1. The bulb in the middle.', ' It is to be next to the bulbs at the corners and to the largest bulb of each side: %(labels)s. %(verdict)s'),
    4: ('1. No bulb in the middle.', ' Each of the three new lines runs between two 45 bulbs: two of one kind. Halfway on it stands a bulb that is next to both. %(halves)s'),
    5: ('1. Three bulbs in the middle.', ' Each is to be next to the bulbs at two corners. %(groups)s The three are joined to each other by lines between two 45 bulbs. Halfway on each stands a bulb that is next to both. %(halves)s'),
    6: ('1. The first circle.', ' It lies between the three corners: %(labels)s. %(verdict)s It is made %(big)s times as large as on the flat edge: what its distances to the three corners say. Its circle is %(fill)s times as wide as the bulb.'),
}
VERDICT = {
    'one': '%s is next to %s, and no other bulb is: one answer.',
    'several': '%s are next to %s: no single answer. The %s bulb is drawn.',
    'most': 'No bulb is next to %s. %s is next to %s of them, more than any other.',
    'most_several': 'No bulb is next to %s. %s are each next to %s of them: no single answer. The %s bulb is drawn.',
}
HALVES = {
    'one': 'One bulb is: one answer.',
    'several': '%s both are: no single answer. Drawn on each line: the one towards the corner that the line cuts off.',
}
GROUP = 'between %s %s'                      # one kind of point: the bulbs it lies between, the bulb it gets ("a 45 bulb")
GROUPS = {'one': '%s: one answer each.', 'some': '%s. Not every one of them has a single answer.'}
ALL = {2: 'both', 3: 'all three', 4: 'all four', 5: 'all five', 6: 'all six'}
NUM = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six'}
SECOND = ('2. Its lines, filled.', ' Each is the flat edge’s stretch between the bulbs at its two ends, laid as large as it takes to fit: %(sizes)s. %(agree)s')
SIZES = {'few': '%s times as large', 'many': 'from %s to %s times as large'}
AGREE = {'yes': 'The lines agree on the size.', 'nearly': 'The lines nearly agree on the size.', 'no': 'The lines do not agree on the size.'}
AGREE_WITHIN = (1.15, 1.3)                   # the lines agree (nearly agree) when the largest number is at most this many times the smallest
AGAIN = ('3. Again.', ' The same in each of the %(pieces)s. %(count)s')
PIECES = {1: 'three new triangles', 2: 'three new pieces', 3: 'six new triangles', 4: 'four new triangles', 5: 'seven new triangles'}
COUNT = {
    'all': 'Each of the %d new bulbs has one answer.',
    'none': 'None of the %d new bulbs has a single answer: for each, two or more bulbs are as good.',
    'some': 'Of the %d new bulbs %s one answer. For the other %d, two or more bulbs are as good.',
}
HAVE = {1: '1 has', 0: '%d have'
}
RESULT = ('4. The result.', ' The second round’s lines are filled too, %(sizes)s, on all eight triangles of the skin.')
# the circles leave no lines: their steps 2 and 3 are the second and the third round of circles
CIRCLES = {
    2: ('2. Again.', ' Circles leave no lines to fill. The largest circle in each of the three gaps. %(groups)s Their circles are %(fill)s times as wide as the bulbs.'),
    3: ('3. And again.', ' The largest circle in each of the nine gaps. %(groups)s Their circles are %(fill)s times as wide as the bulbs.'),
    4: ('4. The result.', ' On all eight triangles of the skin. %(count)s But the circles stay nearly empty: the bulbs of the flat edge are far too small to touch each other.'),
}
CIRCLE_COUNT = {'all': 'Every circle’s bulb has one answer.', 'some': 'Not every circle’s bulb has a single answer.'}
BIG = {'one': '%s', 'many': '%s to %s'}

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
STILL = (0, 1, 2, 3, 4)                      # a press on these buttons shows the step's one frame and plays nothing
HOLD_MS = {0: 4500, 1: 5000, 2: 5500, 3: 6000, 4: 7000}        # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
FINE = ((2, 'High'),)
OPENS_WITH = 'High'                          # most of the bulbs are small: the page opens with the finer solids
WAY_FRACTALS = tuple(k for k, word, name in FRACTALS)
