# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part D's fourth slide: other ways to fill a bulb's bare skin with bulbs than
slide 3's. The pictures: frames.py; everything else: cslide.py, one folder up.

A wish, as slides 2 and 3 are (the manual approach: ..\\fill.py, whose head tells it in full). Slide 3 sets three
lines of bulbs into the bare triangle again and again, and nothing there makes two lines agree on the bulb at the
place where they cross. The fillings here put one bulb at a place, of one size. They are the choices of the page's
menu: for cslide.py the slide's "ways" (WAYS), numbered as fill.py numbers them. (The bulbs are stood upright by
approach 3 throughout: the menu is not about that.) The names of the bulbs (xy, xz, yz): part C's slide 2 (..\\cy) and
skin.py's head.

Each choice has its own line for every step (STEP_LINES): frames.py gives them to cslide.py (frames.lines), with the
number that is counted for the fractal that shows. The fixed lines of the page (STAGE_LINE) are the first choice's."""
NAME = 'other-ways-to-fill-the-skin'
HEADING = 'Other ways to fill the skin'
UNDER = ("On slide 3 nothing makes two lines agree on the bulb at the place where they cross. "
         "Here every place gets one bulb, of one size. How: choose it in the menu. (Still drawn on an earlier form of part C’s yz line.)")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "Copies of the bulb’s own xy bulbs, stood on its skin by hand. The skin is raised to the lines across the spine alone. The vertical bulbs (the xz bulbs) are made by approach 3 of part C. No formula is run in space.")

TRIANGLE = ('The bare triangle of skin (red). Its corners: the xy bulb and the xz bulb halfway along the spine, and the body at the end of the spine. '
            'The yz bulbs stand on the side between the first two.')
STEP_LINES = {
    1: {
        0: TRIANGLE,
        1: '1. The widest bulb that fits (red: a circle as wide as the bulb, about its root). It is %s times as long as the xz bulb.',
        2: ('2. The next widest that fit. A bulb stands on one point and is widest halfway up, '
            'so a smaller bulb has room under a larger one, close against its side.'),
        3: '3. And again: the widest bulbs that fit in what is left.',
        4: ('4. And so on, down to small bulbs, on all eight triangles of the skin: about %d on a triangle. Hardly any bare skin is left. '
            'The sizes come from fitting alone: nothing of the flat fractal is in them.'),
    },
    2: {
        0: TRIANGLE,
        1: ('1. The middle bulb: on the flat edge an xy bulb hangs between the xy bulb halfway along the spine and the end of the spine. A copy of it stands in the middle of the triangle. '
            'Then the first split: the biggest bulb of each side, the three joined (red).'),
        2: ('2. The second split: each of the four triangles gets a bulb in its middle (the middle one has it already) and is split the same way. '
            'A bulb also stands where a joining line is cut. All are copies of the next smaller xy bulbs of the flat edge.'),
        3: '3. The third split: sixty-four triangles, and the new bulbs one more size down.',
        4: '4. The result, on all eight triangles of the skin, with a bulb in the middle of each of the sixty-four. Most of the skin stays bare.',
    },
    3: {
        0: TRIANGLE,
        1: ('1. The largest circle between the three sides (red). The bulb on it is a copy of the xy bulb that hangs between the xy bulb halfway along the spine and the end of the spine. '
            'It is %s times as long as the xz bulb.'),
        2: '2. Three gaps are left: in each a copy of the next smaller xy bulb of the flat edge.',
        3: '3. And again: nine gaps, nine bulbs, one more size down.',
        4: '4. Once more, on all eight triangles of the skin. The bulbs are far narrower than their circles: most of the skin stays bare.',
    },
}
STAGE_LINE = dict(STEP_LINES[1])              # the page's fixed lines: the first choice's, without the numbers counted for a fractal
STAGE_LINE[1] = '1. The widest bulb that fits (red: a circle as wide as the bulb, about its root).'
STAGE_LINE[4] = ('4. And so on, down to small bulbs, on all eight triangles of the skin. Hardly any bare skin is left. '
                 'The sizes come from fitting alone: nothing of the flat fractal is in them.')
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
WAYS = ((1, 'Filling the space'), (2, 'Split in four, sized by the flat fractal'), (3, 'A bulb in every gap, sized by the flat fractal'))
WAY_FRACTALS = tuple(k for k, word, name in FRACTALS)
WAY_LINE = {
    1: ('Filling the space: the widest bulb that fits stands in the triangle, then the widest that fits in what is left, again and again. '
        'A bulb stands on one point and is widest halfway up, so smaller bulbs have room under larger ones, and hardly any bare skin is left. '
        'Nothing of the flat fractal is in the sizes: the first bulb comes out larger than the xz bulb.'),
    2: ('Split in four, sized by the flat fractal: a bulb in the middle of the triangle, then the biggest bulb of each side joined to the other two. '
        'That gives four triangles, and each is treated the same. Every bulb is a copy of an xy bulb of the flat edge: '
        'the one that hangs there between the bulbs it stands between here.'),
    3: ('A bulb in every gap, sized by the flat fractal: the largest circle between the three sides, then the largest in each of the three gaps it leaves, and so on. '
        'Every bulb is a copy of an xy bulb of the flat edge: the one that hangs there between the bulbs it stands between here.'),
}
