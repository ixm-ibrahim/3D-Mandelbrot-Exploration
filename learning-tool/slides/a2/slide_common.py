# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 2, "squaring a point". Its picture is drawn live by the engine of the frame page
(frame.html), which the slide's page carries: alive.py; everything else: cslide.py, one folder up."""

NAME = 'squaring-a-point'
LIVE = True                          # the picture is the engine's, drawn live: it can be rotated by hand and drawn finer
STEP = 'a_square'                    # the step of the engine this slide shows (its id in frame.html)
FPS = 24                             # frames a second: the engine draws each frame when it is due
HEADING = 'Squaring a point doubles its angle and squares its distance from the middle'
UNDER = 'The 2D fractal is made by squaring points. To square a point means: double its angle, counted from the x-axis, and multiply its distance from the middle by itself.'
STAGE_LINE = {
    0: 'A point: at 35° from the x-axis, at the distance 0.90 from the middle.',
    1: '1. Squared: its angle is doubled, 35° × 2 = 70°, and its distance is multiplied by itself, 0.90 × 0.90 = 0.81. Faint: where the point started.',
}
STAGE_BUTTON = {0: 'The point', 1: '1 Squared'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica')]     # k, the button's word, the file's word
STAGES = (0, 1)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000, 1: 5000}      # how long the last frame of each step stays
