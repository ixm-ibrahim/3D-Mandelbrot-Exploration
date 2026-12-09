# -*- coding: utf-8 -*-
"""slide_common.py : the fixed words of part A's slide 1, "the 2D fractal and its bulbs". Its picture is drawn live by the engine of the frame page
(frame.html), which the slide's page carries: alive.py; everything else: cslide.py, one folder up."""

NAME = 'the-2d-fractal-and-its-bulbs'
LIVE = True                          # the picture is the engine's, drawn live: it can be rotated by hand and drawn finer
STEP = 'a_fractal'                   # the step of the engine this slide shows (its id in frame.html)
FPS = 24                             # frames a second: the engine draws each frame when it is due
HEADING = 'Each coloured part inside this 2D fractal is a bulb'
UNDER = 'Part A shows the one formula that makes this picture, and the simplest way to take it into 3D. It ends with the inflation wish: every bulb blown up into a solid bulb.'
STAGE_LINE = {
    0: 'The bulbs: a bulb is whatever shape the inside of the fractal makes, and two bulbs that touch never have the same colour. The dot marks the middle of the fractal; the bulb round it is the middle bulb. c, the diamond, is a fixed point. Basilica and Rabbit are two 2D fractals: for each, c lies in another place.',
}
STAGE_BUTTON = {0: 'The bulbs'}
PLAY = 'Play'

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit')]     # k, the button's word, the file's word
STAGES = (0,)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
HOLD_MS = {0: 2000}      # how long the last frame of each step stays
