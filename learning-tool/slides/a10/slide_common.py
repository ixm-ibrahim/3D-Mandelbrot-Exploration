# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 10, "the inflation wish". Its pictures are step 10 of the frame page
(frame.html), taken by arec.py; everything else: cslide.py, one folder up."""

NAME = 'the-inflation-wish'
STEP = 10                             # the step of the frame page this slide shows
HEADING = 'The inflation wish: every bulb blown up into a solid bulb'
UNDER = 'Part B goes on from here: a formula that inflates, where the Lathe gave rings.'
STATUS = ('wish', 'A wish.', 'This solid is drawn by hand, not made by a formula.')
STAGE_LINE = {
    0: 'The 2D fractal: with a little air in it.',
    1: '1. Air blown in: each bulb swells into a solid bulb.',
    2: '2. The slice along the flat plane: it is the 2D fractal.',
}
STAGE_BUTTON = {0: 'Flat', 1: '1 Blown up', 2: '2 The slice'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit')]     # k, the button's word, the file's word
VIEW3D = False                       # the pictures are taken from the frame page: there are no shapes of space to rotate
STAGES = (0, 1, 2)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4500, 2: 5000}      # how long the last frame of each step stays
