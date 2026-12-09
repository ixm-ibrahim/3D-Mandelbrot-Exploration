# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 9, "the inflation wish". Its picture is drawn live by the engine of the frame page
(frame.html), which the slide's page carries: alive.py; everything else: cslide.py, one folder up."""

NAME = 'the-inflation-wish'
LIVE = True                          # the picture is the engine's, drawn live: it can be rotated by hand and drawn finer
STEP = 'a_wish'                      # the step of the engine this slide shows (its id in frame.html)
FPS = 24                             # frames a second: the engine draws each frame when it is due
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
STAGES = (0, 1, 2)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4500, 2: 5000}      # how long the last frame of each step stays
