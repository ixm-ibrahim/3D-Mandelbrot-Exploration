# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 8, "the Rabbit's page". Its pictures are step 8 of the frame page
(frame.html), taken by arec.py; everything else: cslide.py, one folder up."""

NAME = 'the-rabbits-page'
STEP = 8                             # the step of the frame page this slide shows
HEADING = 'Rotating alone fails for the Rabbit: its page comes back mirrored'
UNDER = 'Faint: the Rabbit in the flat plane. A page carries the Rabbit round the x-axis.'
STAGE_LINE = {
    0: 'The page: it lies on the faint Rabbit.',
    1: '1. Half a rotation: the page lies in the flat plane again, mirrored across the x-axis. The Basilica is the same on both sides of the x-axis, so its page matched.',
}
STAGE_BUTTON = {0: 'The page', 1: '1 Half a rotation'}
PLAY = 'Play'

FRACTALS = [(1, 'Rabbit', 'rabbit')]     # k, the button's word, the file's word
VIEW3D = False                       # the pictures are taken from the frame page: there are no shapes of space to rotate
STAGES = (0, 1)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 6000}      # how long the last frame of each step stays
