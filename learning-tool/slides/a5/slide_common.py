# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 5, "repeat the iteration". Its pictures are step 5 of the frame page
(frame.html), taken by arec.py; everything else: cslide.py, one folder up."""

NAME = 'repeat-the-iteration'
STEP = 5                             # the step of the frame page this slide shows
HEADING = 'Repeat the iteration: the starting places whose points stay are the 2D fractal'
UNDER = 'Every place of the picture is the starting place of a point. Grey: the starting places whose points have not flown off, far outside the picture. One starting place is marked, with the path of its point; the numbers count its iterations.'
STAGE_LINE = {
    0: 'Before the first iteration: no point has flown off yet.',
    1: '1. Seven iterations: one after another. A starting place loses its grey when its point flies off.',
    2: '2. Sixty iterations: what is left is the 2D fractal, shown in its bulb colours.',
}
STAGE_BUTTON = {0: 'Start', 1: '1 Seven iterations', 2: '2 Sixty iterations'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit')]     # k, the button's word, the file's word
VIEW3D = False                       # the pictures are taken from the frame page: there are no shapes of space to rotate
STAGES = (0, 1, 2)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4000, 2: 6000}      # how long the last frame of each step stays
