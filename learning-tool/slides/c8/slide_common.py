# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part C's last slide, 10: what the lines of bulbs leave bare (the flat bulbs,
the vertical bulbs and the line across of slide 1), and the wish for surface bulbs that part D takes up. The pictures: frames.py; everything else: cslide.py, one folder up.

The manual approach, as on slide 1, by approach 3 only (what slide 8 settles on; a bulb is rotated round its spine,
here by other angles than a quarter too): the slide has no menu. The third wish is part B's (slide 1 of part B, "3. Surface
bulbs"); the Lathe is part A's (a flat shape rotated round an axis by every angle: rings)."""
NAME = 'the-surface-bulb-wish'
HEADING = "Still missing: small bulbs all over each bulb’s skin"
UNDER = ("The bulbs of part C stand in lines: on each bulb’s sides, on top of it and underneath, and across its middle. "
         "Part B’s third wish asks for more: small bulbs all over each bulb’s skin.")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "Copies of the middle bulb with its side bulbs, rotated round its spine by the angles named (approach 3 of slide 2), and the line across of slide 1 on every bulb. No formula is run in space.")
STAGE_LINE = {
    0: 'The flat fractal with its vertical bulbs, inflated, and the line across on every bulb: what slide 1 expects.',
    1: ('1. Closer: the middle bulb carries bulbs in three lines. On its sides, in the flat plane (xy bulbs). On top and underneath (xz bulbs). Across its middle (yz bulbs). '
        'The skin between the lines is bare: eight triangles.'),
    2: '2. More rows along the spine: the bulb, with its side bulbs, is also rotated an eighth and three eighths round its spine. Eight rows.',
    3: ('3. Sixteen rows: every sixteenth. The rows crowd together at the two ends of the spine, and the bulb itself gets a ridge for each. '
        'With every angle, each bulb is drawn out into a ring round the spine: the Lathe of part A.'),
    4: ("4. The wish: surface bulbs. Small bulbs all over each bulb’s skin, each on its own patch of skin and shaped like the fractal’s own bulbs. "
        'How the bare triangles could be filled is the question of part D.'),
}
STAGE_BUTTON = {0: 'Lines of bulbs', 1: '1 Closer', 2: '2 Eight rows', 3: '3 Sixteen rows', 4: '4 The wish'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4)
FINEST = True                                # the Resolution menu's last choice: the solids of a grid four times as fine (cslide.py, the tiles), the lines across too
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 5000, 2: 4000, 3: 6000, 4: 6000}      # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
# (the finer solids are cslide.py's own: High. While the tool with part C had to fit one place of 256 MiB, this slide had none.)
