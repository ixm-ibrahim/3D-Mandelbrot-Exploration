# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part B's slide "A reset after each iteration", for its page with the 3D view.

The heading, the buttons, the list's word and its entries are the words of ..\\s7\\slide_common.py, read from there.
The old slide has a line of its own for every step of every pick, with numbers counted for the fractal that shows
(how high the new point is, after how many iterations it has flown off, up to which height a point is kept, how high
the shape is). A page of cslide.py has one fixed line for each step, and for a slide with a menu one line for each of
its choices. So here
    the steps' lines say what every pick has in common,
    the line of the pick (WAY_LINE) says which place becomes the new point and what shape that gives: the old
        slide's sentences for the steps 2 and 4 of that pick, without their numbers,
    and the numbers stand in the picture's labels, where the old slide has them too.
The five picks are the choices of the page's menu: for cslide.py they are the slide's "ways" (WAYS), numbered 1 to 5
in the order of picks.PICKS."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bspace as BS
OLD = BS.words_of('s7', globals(), names=('NAME', 'HEADING', 'STAGE_BUTTON', 'PLAY', 'FRACTALS', 'STAGES', 'HOLD_MS'))

UNDER = ('After one iteration the warped sphere is thrown away and a fresh round sphere is put up. Which place of the warped sphere or of its warped circle '
         'becomes the new point is a choice. Choose it in the menu and see the 3D shape it gives.')
PICKS = OLD.PICKS                            # picks.py's keys, in the menu's order: for scripts only, never shown
STILL = (0,)
CUSTOM = False                               # the shapes of the steps 4 and 5 are counted for minutes (..\\pickshape.py): not for a fractal of the reader's own
FINE = ((2, 'High'),)                        # five picks for each fractal: the finest solids would make the page too big

LINE_2 = ('2. The reset: the warped sphere is thrown away and a fresh round sphere is put up. The line below says which place becomes its top, '
          'the new point. The label says how high it is.')
LINE_3 = ('3. Again and again, a reset after each iteration: the point hops from bulb to bulb. The first six hops are shown, each with its height. '
          'The label at the starting point says whether the point is kept in the end. Over the starting spot the upright line is dark at the heights '
          'where a point is kept and red where it is discarded.')
LINE_4 = '4. The 3D shape with this pick: every point in space that is kept. The line below says what it looks like.'
LINE_5 = '5. Cut through the middle, from left to right, and seen from the side. The blue line is the shape of slide 6, where nothing is reset.'
STAGE_LINE = {0: OLD.LINE_0, 1: OLD.LINE_1, 2: LINE_2, 3: LINE_3, 4: LINE_4, 5: LINE_5}

# ---- the menu of the five picks
WAY_MENU = OLD.LIST_WORD
WAYS = tuple((p + 1, word) for p, word in enumerate(OLD.ENTRIES))
PICK_FAR = ('The warped circle\'s furthest point: a fresh circle is drawn round the moved spot through the point of the warped circle that lies furthest '
            'from that spot, and the fresh sphere stands on it. The shape it gives: pointed bulbs, like the shape of slide 6, but lower.')
PICK_TOP = ('The old top: the fresh round sphere stands where the old top has ended up. The shape it gives: the flat fractal pushed straight up, '
            'without end (cut off here), as on slide 2.')
PICK_PEAK = ('The warped sphere\'s highest place: the fresh round sphere\'s top is put where the warped sphere is highest. The warped sphere is lopsided, '
             'so that is not exactly where the old top is. The shape it gives: pointed bulbs with sharp creases.')
PICK_SIDE = ('A point at the side: a fresh circle is drawn round the moved spot through a point between the furthest and the nearest: before the '
             'iteration it stood a quarter of the way round the circle from the furthest. Its twin (the faint dot) gives the same circle. '
             'The shape it gives: rounded bulbs, fuller than the shape of slide 6.')
PICK_NEAR = ('The warped circle\'s nearest point: a fresh circle is drawn round the moved spot through the point of the warped circle that lies nearest '
             'to that spot, and the fresh sphere stands on it. The shape it gives: a tall block (cut off here). Its top lies far above the picture.')
PICK_LINE = {'far': PICK_FAR, 'top': PICK_TOP, 'peak': PICK_PEAK, 'side': PICK_SIDE, 'near': PICK_NEAR}       # by key
assert set(PICK_LINE) == set(PICKS)
WAY_LINE = {p + 1: PICK_LINE[key] for p, key in enumerate(PICKS)}
WAY_SAME = 'The new point: every pick gives the same shape here.'      # for a fractal on which the picks do not differ: there is none
WAY_FRACTALS = tuple(k for k, word, name in FRACTALS)
