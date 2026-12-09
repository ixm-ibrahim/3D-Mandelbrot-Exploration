# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 7, "the Rabbit's page". Its picture is drawn live by the engine of the frame page
(frame.html), which the slide's page carries: alive.py; everything else: cslide.py, one folder up."""

NAME = 'the-rabbits-page'
LIVE = True                          # the picture is the engine's, drawn live: it can be rotated by hand and drawn finer
STEP = 'a_rabbit'                    # the step of the engine this slide shows (its id in frame.html)
FPS = 24                             # frames a second: the engine draws each frame when it is due
HEADING = 'Rotating alone fails for the Rabbit: its page comes back mirrored'
UNDER = 'Faint: the Rabbit in the flat plane. A page carries the Rabbit round the x-axis.'
STAGE_LINE = {
    0: 'The page: it lies on the faint Rabbit.',
    1: '1. Half a rotation: the page lies in the flat plane again, mirrored across the x-axis. The Basilica is the same on both sides of the x-axis, so its page matched.',
    2: '2. 36 pages: drawn 5° apart, as for the Basilica. They do not close up: one page further the Rabbit would lie on the first page, mirrored. And these pages are not what the Lathe gives for the Rabbit: the next slide shows that.',
}
STAGE_BUTTON = {0: 'The page', 1: '1 Half a rotation', 2: '2 36 pages'}
PLAY = 'Play'

FRACTALS = [(1, 'Rabbit', 'rabbit')]     # k, the button's word, the file's word
STAGES = (0, 1, 2)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 6000, 2: 6000}      # how long the last frame of each step stays
