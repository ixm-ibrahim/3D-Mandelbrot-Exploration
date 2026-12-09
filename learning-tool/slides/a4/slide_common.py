# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 4, "one iteration". Its picture is drawn live by the engine of the frame page
(frame.html), which the slide's page carries: alive.py; everything else: cslide.py, one folder up."""

NAME = 'one-iteration'
LIVE = True                          # the picture is the engine's, drawn live: it can be rotated by hand and drawn finer
STEP = 'a_iter'                      # the step of the engine this slide shows (its id in frame.html)
FPS = 24                             # frames a second: the engine draws each frame when it is due
HEADING = 'One iteration: square the point, then move it by c'
UNDER = 'c is a fixed point, the diamond. To move a point by c, go as far and in the same direction as the arrow from the middle to c. The 2D formula: new point = point × point + c, usually written z → z × z + c, with z for the point.'
STAGE_LINE = {
    0: 'A point and c: the arrow from the middle to c is the move by c.',
    1: '1. Square the point: its angle is doubled and its distance multiplied by itself.',
    2: '2. Move it by c: as far and in the same direction as the arrow. That is one iteration. Faint: where the point was, at the start and after squaring.',
}
STAGE_BUTTON = {0: 'The point and c', 1: '1 Square', 2: '2 Move by c'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit')]     # k, the button's word, the file's word
STAGES = (0, 1, 2)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 3500, 2: 5000}      # how long the last frame of each step stays
