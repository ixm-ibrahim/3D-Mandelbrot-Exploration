# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 6, "the Lathe". Its picture is drawn live by the engine of the frame page
(frame.html), which the slide's page carries: alive.py; everything else: cslide.py, one folder up."""

NAME = 'the-lathe'
LIVE = True                          # the picture is the engine's, drawn live: it can be rotated by hand and drawn finer
STEP = 'a_page'                      # the step of the engine this slide shows (its id in frame.html)
FPS = 24                             # frames a second: the engine draws each frame when it is due
HEADING = 'The simplest way into 3D, the Lathe: rotate the 2D fractal round the x-axis'
UNDER = 'The page carries the Basilica. It starts in the flat plane and rotates round the x-axis.'
STAGE_LINE = {
    0: 'The page: it lies in the flat plane. Three points of space are marked, each at the end of a dashed line from the x-axis.',
    1: '1. Half a rotation: the page passes through every point of space. Each of the three points is filled while the page passes through it.',
    2: "2. The Lathe: each point of space is squared on its own page, then moved by c. The Basilica's c is on the x-axis, which lies in every page. So the move by c keeps a point on its page, and every page shows the Basilica. 36 of the pages are drawn, 5° apart.",
}
STAGE_BUTTON = {0: 'The page', 1: '1 Half a rotation', 2: '2 36 pages'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica')]     # k, the button's word, the file's word
STAGES = (0, 1, 2)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2500, 1: 4000, 2: 6000}      # how long the last frame of each step stays
