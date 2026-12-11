# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part D's third slide: other ways to fill a bulb's bare skin with bulbs than
slide 2's. The pictures: frames.py; everything else: cslide.py, one folder up.

A wish, as slides 1 and 2 are (the manual approach: ..\\fill.py, whose head tells it in full). Slide 2 sets three
lines of bulbs into the bare triangle again and again, and nothing there makes two lines agree on the bulb at the
place where they cross. The fillings here put one bulb at a place, of one size. They are the choices of the page's
menu: for cslide.py the slide's "ways" (WAYS), numbered as fill.py numbers them. (The bulbs are stood upright by
approach 3 throughout: the menu is not about that.)

Each choice has its own line for every step (STEP_LINES): frames.py gives them to cslide.py (frames.lines), with the
number that is counted for the fractal that shows. The fixed lines of the page (STAGE_LINE) are the first choice's."""
NAME = 'other-ways-to-fill-the-skin'
HEADING = 'Other ways to fill the skin'
UNDER = ("On slide 2 nothing makes two lines agree on the bulb at the place where they cross. "
         "Here every place gets one bulb, of one size. How: choose it in the menu.")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "Copies of the bulb’s own flat side bulbs, stood on its skin by hand. The skin is raised to the lines across the spine alone. The vertical bulbs are made by approach 3 of part C. No formula is run in space.")

TRIANGLE = 'The bare triangle of skin (red). Its corners: the flat bulb and the vertical bulb halfway along the spine, and the body at the end of the spine.'
STEP_LINES = {
    1: {
        0: TRIANGLE,
        1: ('1. The middle bulb: on the flat edge a bulb hangs between the bulb halfway along the spine and the end of the spine. A copy of it stands in the middle of the triangle. '
            'Then the first split: the biggest bulb of each side, the three joined (red).'),
        2: ('2. The second split: each of the four triangles gets a bulb in its middle (the middle one has it already) and is split the same way. '
            'A bulb also stands where a joining line is cut. All are copies of the next smaller bulbs of the flat edge.'),
        3: '3. The third split: sixty-four triangles, and the new bulbs one more size down.',
        4: '4. The result, on all eight triangles of the skin, with a bulb in the middle of each of the sixty-four.',
    },
    2: {
        0: TRIANGLE,
        1: '1. The largest bulb that fits: its foot is the circle that touches all three lines (red). It is %s times as long as the vertical bulb.',
        2: '2. Three gaps are left, and the largest bulb that fits stands in each.',
        3: '3. And again: nine gaps, nine bulbs.',
        4: '4. Once more, on all eight triangles of the skin. The sizes come from fitting alone: nothing of the flat fractal is in them.',
    },
    3: {
        0: TRIANGLE,
        1: ('1. The same circle (red), but the bulb is a copy of the flat bulb that hangs between the bulb halfway along the spine and the end of the spine. '
            'It is %s times as long as the vertical bulb.'),
        2: '2. Three gaps are left: in each a copy of the next smaller bulb of the flat edge.',
        3: '3. And again: nine gaps, nine bulbs, one more size down.',
        4: '4. Once more, on all eight triangles of the skin.',
    },
}
STAGE_LINE = STEP_LINES[1]
STAGE_BUTTON = {0: 'The triangle', 1: '1 Once', 2: '2 Twice', 3: '3 Three times', 4: '4 The result'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
STILL = (0, 1, 2, 3, 4)                      # a press on these buttons shows the step's one frame and plays nothing
HOLD_MS = {0: 3500, 1: 4500, 2: 4500, 3: 4500, 4: 7000}        # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
FINE = ((2, 'High'),)
OPENS_WITH = 'High'                          # most of the bulbs are small: the page opens with the finer solids

# ---- the menu of the fillings
WAY_MENU = 'Filling'
WAYS = ((1, 'Split in four'), (2, 'A bulb in every gap, as large as fits'), (3, 'A bulb in every gap, sized by the flat fractal'))
WAY_FRACTALS = tuple(k for k, word, name in FRACTALS)
WAY_LINE = {
    1: ('Split in four: a bulb in the middle of the triangle, then the biggest bulb of each side joined to the other two. '
        'That gives four triangles, and each is treated the same. Every bulb is a copy of a bulb of the flat edge: '
        'the one that hangs there between the bulbs it stands between here.'),
    2: ('A bulb in every gap, as large as fits: the triangle is a gap between three lines, and the largest bulb that fits stands in it. '
        'That leaves three gaps, and the largest bulb that fits stands in each. Nothing of the flat fractal is in the sizes.'),
    3: ('A bulb in every gap, sized by the flat fractal: the places of the choice before, but every bulb is a copy of a bulb of the flat edge, '
        'the one that hangs there between the bulbs it stands between here.'),
}
