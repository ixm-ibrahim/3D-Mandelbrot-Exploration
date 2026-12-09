# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 8, "what the Lathe gives". Its picture is drawn live by the engine of the frame page
(frame.html), which the slide's page carries: alive.py; everything else: cslide.py, one folder up."""

NAME = 'what-the-lathe-gives'
LIVE = True                          # the picture is the engine's, drawn live: it can be rotated by hand and drawn finer
STEP = 'a_rings'                     # the step of the engine this slide shows (its id in frame.html)
FPS = 24                             # frames a second: the engine draws each frame when it is due
HEADING = 'What the Lathe gives: rings and bands, where bulbs were wanted'
UNDER = 'For the Basilica every bulb off the x-axis shows as a ring round the x-axis. For the Rabbit there are bands, with no bulb to be made out: its c is off the x-axis, so the move by c takes points off their pages.'
STAGE_LINE = {
    0: 'The solid the Lathe gives. For the Basilica one ring is marked: the ring of the two bulbs above and below the middle bulb.',
    1: '1. The slice along the flat plane: the top half is taken off, and the slice is the 2D fractal.',
}
STAGE_BUTTON = {0: 'The solid', 1: '1 The slice'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit')]     # k, the button's word, the file's word
STAGES = (0, 1)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 3500, 1: 5000}      # how long the last frame of each step stays
