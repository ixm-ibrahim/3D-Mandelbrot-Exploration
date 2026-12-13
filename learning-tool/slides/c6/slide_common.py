# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 7, "one test for every point of space". The pictures:
frames.py; everything else a slide of part C needs: cslide.py, one folder up.

The test of slide 6 with the rule of slide 1 (a quarter about each of a bulb's three lines), taken for every point
(lie.py runs it). The steps show what it keeps, sorted by the quarters a point took first. Nothing is measured
against the manual approach on the slide: the test is the standard, the manual approach of slides 1 to 3 was the
first sketch of it.

TWO MENUS. The first is the one of slides 2 to 6 (ways.py): how a bulb is stood upright. The second (cslide.py:
WAY2) is the inflation of part B that the test's first question asks about, under part B's words for it
(..\\s9\\slide_common.py: the list's groups and entries). Neither choice depends on the other, so the page holds
the shapes of every pair. Of part B's twelve options six are offered (OPTIONS): those whose counted shape is one
body with a top over the flat fractal on each of the three fractals. Left out: the old top and the
nearest point (their shape goes up without end); and the four pairs sides0, ends0, cross, along (on one fractal or
another their shape is no body that stands on the flat fractal: parts of it hang over gaps or reach the height the
count stops at, and a bulb cut from it falls apart). Every pair plays (a step's bulbs rise, the middle bulb's line
is rotated in), and every pair has the finer solids in the tool: as tiles (..\\cslide.py c6 --tiles 1 --way N for
each pair). The page by itself holds finer solids for the first inflation only.
(While the tool with part C had to fit one place of 256 MiB, the warped sphere's highest place was left out, only
the first inflation played and the other pairs had the Standard solids alone. Part C now goes to two places:
..\\..\\build.py --slides.)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from ways import WAY_MENU, WAYS, WAY_FRACTALS, WAY_FINE, WAY_FINE_OF, LIE_LINE as WAY_LINE        # the menu of slide 2: the test follows the approach picked
import bspace as BS
OLD = BS.load('s9', 'slide_common')

NAME = 'one-test-for-every-point'
HEADING = 'One test for every point of space: does it belong to the 3D shape?'
# what the slide settles: the slides and the parts after this one stand bulbs upright by approach 3 only (no menu for it)
CONCLUSION = ('Approach 3 comes out best: with every inflation it is the only one that stands every bulb upright on all three fractals. '
              'From here on, vertical bulbs are made by approach 3.')
UNDER = ('The rule of slide 1, run for every point of space. (1) Part B’s test: is the point inside the flat fractal’s inflation? '
         '(2) If not, the point is rotated a quarter about one of the three lines of the bulb under it (its spine, its arm, its upright), and (1) is asked again. '
         'The two menus do not depend on each other: how a bulb is stood upright (slide 2), and which inflation of part B (1) asks about. ' + CONCLUSION)
# what the slide is: its kind ('wish' the manual approach, 'worked' worked out from the 2D formula, 'test' a test for one point of space), its first words, the rest
STATUS = ('test', 'A test for every point of space, not yet a formula.',
          'A fixed procedure for any point, but not one formula repeated in space: it looks up every bulb’s three lines and which bulbs hang on which. Those are the 2D formula’s own count of a bulb, read from the flat fractal first.')
STAGE_LINE = {
    0: 'The flat fractal. The steps show the points the test keeps, sorted by the quarters they took first.',
    1: '1. No quarter: kept by part B’s test at once. Together they are part B’s shape.',
    2: '2. A quarter about a spine: the vertical bulbs, on every bulb.',
    3: '3. A quarter about an arm or an upright: the line across, on every bulb (slide 1). The next quarter is about a bulb that hangs there, never the same bulb again: only what hangs on a bulb is carried round with it.',
    4: '4. One more quarter, about a line of the next bulb: the bulbs on bulbs of slide 3, and the lines across of the upright bulbs.',
    5: '5. And so on, with no count set: a point stops when part B’s test keeps it, or when no line is left to try. Drawn here: up to three quarters about spines.',
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Part B’s test', 2: '2 About a spine', 3: '3 About an arm or an upright', 4: '4 Once more', 5: '5 As often as it takes'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles). Only the first inflation has them (pairs 1 to 3,
                                             # cslide.py c6 K --tiles 4 --way N): the others stand on shapes counted on the pictures' grid (..\\pairshape.py), and no count of a finer grid is made;
                                             # the view greys the choice for a pair without them
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4500, 2: 5000, 3: 5500, 4: 5000, 5: 6000}      # how long the last frame of each step stays
CUSTOM = False                               # part B's options are counted for minutes (..\\pickshape.py, ..\\pairshape.py): not for a fractal of the reader's own

# ---- the second menu: the inflation
OPTIONS = ('circle', 'far', 'side', 'peak', 'sides', 'ends')   # the keys of the inflations offered (pairshape.OPTIONS), in the menu's order: for scripts only, never shown
WAY2_MENU = 'Inflation'
WAY2 = tuple((i + 1, OLD.ENTRIES[OLD.OPTIONS.index(o)]) for i, o in enumerate(OPTIONS))
# the groups are part B's, said from here: with the part's name, and without the numbers of its slides
WAY2_GROUPS = (('Part B: the whole circle, never reset', 1),
               ('Part B: the whole circle, a reset after each iteration. The new point is:', 3),
               ('Part B: two points of the circle, a reset after each iteration. They are:', 2))
