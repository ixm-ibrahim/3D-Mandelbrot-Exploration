# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 6, "a page round the x-axis". Its pictures are step 6 of the frame page
(frame.html), taken by arec.py; everything else: cslide.py, one folder up."""

NAME = 'a-page-round-the-x-axis'
STEP = 6                             # the step of the frame page this slide shows
HEADING = 'The simplest way into 3D: rotate the 2D fractal round the x-axis'
UNDER = 'The page carries the Basilica. It starts in the flat plane and rotates round the x-axis.'
STAGE_LINE = {
    0: 'The page: it lies in the flat plane. Three points of space are marked, each at the end of a dashed line from the x-axis.',
    1: '1. Half a rotation: the page passes through every point of space. Each of the three points is filled while the page passes through it.',
}
STAGE_BUTTON = {0: 'The page', 1: '1 Half a rotation'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica')]     # k, the button's word, the file's word
VIEW3D = False                       # the pictures are taken from the frame page: there are no shapes of space to rotate
STAGES = (0, 1)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 5000}      # how long the last frame of each step stays
