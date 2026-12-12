# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's slide 9, the mix: an inflation of part B with an approach to the
vertical bulbs of slide 3, each picked from a menu of its own. The pictures: frames.py; everything else: cslide.py,
one folder up.

The first menu is the one of slides 3 to 8 (ways.py): how a bulb is stood upright. The second menu (cslide.py: WAY2)
holds inflations of part B, under part B's words for them (..\\s9\\slide_common.py: the list's groups and entries).
Of part B's twelve options five are offered (OPTIONS): those whose counted shape is one body with a top over the flat
fractal on each of the three fractals, less one. Left out: the old top and the nearest point (their shape goes up
without end); the four pairs sides0, ends0, cross, along (on one fractal or another their shape is no body that
stands on the flat fractal: parts of it hang over gaps or reach the height the count stops at, and a bulb cut from it
falls apart); and the warped sphere's highest place (peak), whose bulbs look like those of the whole circle: the
tool with part C may hold 256 MiB (..\..\check.py), and every inflation here takes about 5 of them."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from ways import WAY_MENU, WAYS, WAY_LINE, WAY_FRACTALS
import bspace as BS
OLD = BS.load('s9', 'slide_common')

NAME = 'mix-inflations-and-vertical-bulbs'
HEADING = 'Mix them: each inflation of part B with each approach to the vertical bulbs'
UNDER = ('Two choices were made on the way here: how the flat fractal is inflated (part B) and how a bulb is stood upright (slide 3). '
         'Neither depends on the other. Pick one of each from the two menus.')
# what the slide settles: the slides and the parts after this one stand bulbs upright by approach 3 only (no menu for it)
CONCLUSION = ('Approach 3 comes out best: with every inflation it is the only one that stands every bulb upright on all three fractals. '
              'From here on, vertical bulbs are made by approach 3.')
UNDER = UNDER + ' ' + CONCLUSION
STATUS = ('wish', 'A wish, made by the manual approach.',
          'As on slides 2 and 4: copies of bulbs, rotated up round bulb spines, and the middle bulb laid across itself, each inflated like the bulb it is a copy of. Only the flat fractal\'s own inflation comes from a formula run in space.')
STAGE_LINE = {
    0: 'The flat fractal with the inflation picked: its 3D shape from part B.',
    1: '1. Vertical bulbs: each bulb, with the smaller bulbs on its sides, is stood upright on its spine and inflated the same.',
    2: '2. The line across, as on slide 2: between each flat bulb and the vertical bulb over it (the yz bulbs). Drawn on the middle bulb.',
    3: '3. Bulbs on bulbs: the same for every bulb that was stood up, and for the bulbs that gives. Three rounds are drawn.',
}
# the line of step 2 where the approach picked has no yz line (frames.lines; ..\\skin.py: yz_way)
NO_LINE = '2. No line across here: with approach 1 the upright bulbs lean on Twisted, and the bulb on top does not stand over the bulb underneath. Pick approach 2 or 3.'
STAGE_BUTTON = {0: 'Inflated', 1: '1 Vertical bulbs', 2: '2 The line across', 3: '3 Bulbs on bulbs'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3)
STILL = (0, 1, 2, 3)                            # every step is one picture
HOLD_MS = {0: 2500, 1: 3000, 2: 3500, 3: 4000}
CUSTOM = False                               # part B's options are counted for minutes (..\\pickshape.py, ..\\pairshape.py): not for a fractal of the reader's own
FINE = ()                                    # fifteen pairs of choices for each fractal: finer solids would make the page too big

# ---- the second menu: the inflation
OPTIONS = ('circle', 'far', 'side', 'sides', 'ends')           # the keys of the inflations offered (pairshape.OPTIONS), in the menu's order: for scripts only, never shown
WAY2_MENU = 'Inflation'
WAY2 = tuple((i + 1, OLD.ENTRIES[OLD.OPTIONS.index(o)]) for i, o in enumerate(OPTIONS))
# the groups are part B's, said from here: with the part's name, and without the numbers of its slides
WAY2_GROUPS = (('Part B: the whole circle, never reset', 1),
               ('Part B: the whole circle, a reset after each iteration. The new point is:', 2),
               ('Part B: two points of the circle, a reset after each iteration. They are:', 2))
