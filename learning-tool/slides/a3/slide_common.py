# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 3, "squaring a disc". Its pictures are step 3 of the frame page
(frame.html), taken by arec.py; everything else: cslide.py, one folder up."""

NAME = 'squaring-a-disc'
STEP = 3                             # the step of the frame page this slide shows
HEADING = 'Every angle doubled at once: the disc goes twice round, and opposite points meet'
UNDER = 'Squaring doubles the angle of every point at once. Here that is done to a whole painted disc; distances are left out.'
STAGE_LINE = {
    0: 'A painted disc: light to dark, once round. A and B lie opposite each other. The thick line is where the disc is opened.',
    1: '1. Stretched: the disc is opened along the thick line and stretched round until every angle is doubled. It now goes twice round, and A and B lie one over the other.',
    2: '2. Pressed flat: A and B, opposite each other at the start, are now on one point. So are every two opposite points of the disc.',
}
STAGE_BUTTON = {0: 'The disc', 1: '1 Stretched', 2: '2 Pressed flat'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica')]     # k, the button's word, the file's word
VIEW3D = False                       # the pictures are taken from the frame page: there are no shapes of space to rotate
STAGES = (0, 1, 2)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 5000, 2: 5000}      # how long the last frame of each step stays
