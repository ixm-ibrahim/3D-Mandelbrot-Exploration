# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 7, "the Lathe". Its pictures are step 7 of the frame page
(frame.html), taken by arec.py; everything else: cslide.py, one folder up."""

NAME = 'the-lathe'
STEP = 7                             # the step of the frame page this slide shows
HEADING = 'The Lathe: each point is squared on its own page, then moved by c'
UNDER = "The Basilica's c is on the x-axis, which lies in every page. So the move by c keeps a point on its page, and every page shows the Basilica."
STAGE_LINE = {
    0: 'One page: the Basilica in the flat plane, with c and the move by c.',
    1: '1. More pages: 36 of them are drawn, 5° apart, round the x-axis.',
}
STAGE_BUTTON = {0: 'One page', 1: '1 36 pages'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica')]     # k, the button's word, the file's word
VIEW3D = False                       # the pictures are taken from the frame page: there are no shapes of space to rotate
STAGES = (0, 1)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 5000}      # how long the last frame of each step stays
