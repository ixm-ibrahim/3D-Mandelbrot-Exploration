# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part D's second slide: how the skin between the line of slide 1 and the bulbs
that are there already (the flat bulbs, the vertical bulbs) is filled. The pictures: frames.py; everything else:
cslide.py, one folder up.

A wish, as slide 1 is one (the manual approach: ..\\skin.py, whose head tells it in full). Every pair of flat bulbs
has its two vertical bulbs, so every pair gets the line of slide 1; then the skin itself is raised to the lines. The
slide has no menu; the bulbs are stood upright by approach 3 throughout."""
NAME = 'filling-the-skin-between-the-lines'
HEADING = 'Filling the skin between the lines'
UNDER = ("One line leaves the skin bare on either side of it. "
         "Every pair of flat bulbs has its vertical bulbs, so every pair gets a line. Then the skin is raised to the lines.")
STATUS = ('wish', 'A wish, made by the manual approach.',
          "Copies of the bulb, with the bulbs on its edge, set across the bulb by hand, and the skin raised to them. The vertical bulbs are made by approach 3 of part C. No formula is run in space.")
STAGE_LINE = {
    0: 'Where slide 1 ended: one line (red), across the middle of the bulb. On either side of it the skin is bare.',
    1: '1. A line for every pair of flat bulbs: the same copy of the bulb, made smaller, fitted between the pair and its two vertical bulbs.',
    2: "2. The skin is raised to the lines. Every cut across the spine now has the bulb's own shape, and bulbs hang all along it.",
}
STAGE_BUTTON = {0: 'One line', 1: '1 Every line', 2: '2 The skin'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2)
STILL = (0, 1)                               # a press on these buttons shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 5000, 2: 7000}        # how long the last frame of each step stays
CUSTOM = False                               # (not tried for a fractal of the reader's own)
FINE = ((2, 'High'),)
