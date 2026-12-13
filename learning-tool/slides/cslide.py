# -*- coding: utf-8 -*-
"""cslide.py : what the slides of parts A and C share. A slide is a folder beside this file (c1, c2, ...; a1, a2, ...)
with

    slide_common.py     the slide's fixed words: NAME, HEADING, UNDER, STAGE_LINE, STAGE_BUTTON, PLAY, FRACTALS,
                        STAGES, STILL, HOLD_MS (and the labels its frames.py writes into the pictures; and SAME_END,
                        if two steps of a fractal end on the same picture: {fractal: ((step, step), ...)}; STATUS,
                        if the slide says under its heading what it is; VIEW3D = False, if its picture is not made
                        of shapes of space: then the page holds a picture of every frame; OPENS_WITH, the choice of
                        the Resolution menu the page opens with, if not the first; WAYS, if the reader picks on it
                        how a bulb is stood upright: ((1, the button's word), (2, ...), ...), with WAY_LINE {way: the
                        line that says what it does}, WAY_SAME (the line in their place for a fractal that is not
                        among WAY_FRACTALS) and WAY_FRACTALS (the fractals the page holds the shapes of each way
                        for: pared against the first way's, see pared); WAY_FINE: the finer solids kept for the
                        other ways, if fewer than FINE (or {way: those of that way}), WAY_FINE_OF: {a fractal: no
                        more than these in its other ways}; FINEST = True, if the Resolution menu has the choice of
                        the solids of a grid four times as fine (the tiles, --tiles 4). The menu can hold other choices than ways of standing a bulb upright (the
                        five picks of part B's slide 7): WAY_MENU is its word; such a slide may leave WAY_LINE and
                        WAY_SAME out, and has no line for its choices then; WAY_GROUPS = ((a group's words, how
                        many choices), ...) sets the menu's choices in groups; WAY2 = ((1, the choice's word), ...) with
                        WAY2_MENU (and WAY2_GROUPS, WAY2_LINE as for the first menu): a second menu beside the first,
                        whose choice does not depend on the first's. The page holds the shapes of every pair: see
                        pair_ways (finer solids only for the pairs of the second menu's first choice); AUTOPLAY = False: the page rests on its
                        first picture until the reader plays it); COLOURS in frames.py: the colours
                        its solids' colour numbers mean, where they are more than base's (optshape.COLOURS)
    frames.py           the slide's pictures: PARTS (how many frames each part of each step takes) and
                        draw(k, i) -> frame i of fractal k (RGBA at drawn size, as base.frame() gives it);
                        and, for a slide whose lines hold counted numbers, lines(k, way) -> {step: its line for
                        fractal k and the menu's choice `way`}: the page shows them in place of the fixed lines

and everything else is here, the same for every slide:

    python cslide.py c1                  the whole slide from nothing: timelines, the shapes of every frame, the finer
                                         solids, the page, its check
    python cslide.py c1 --page           what is kept in the slide's folder stays: only the page is made anew
    python cslide.py c1 --fine           only the finer solids anew, and the page
    python cslide.py c1 --pictures       and every frame drawn as a picture, with the run sheets (to look at the drawing)
    python cslide.py c1 --look           and one look at the built page in a headless browser (looks\\page_<width>_*.png)
    python cslide.py c1 --only 0,12,30   only these frames as pictures, as a first look: they go into <slide>\\ftrial\\<k>\\
    python cslide.py c1 1                only the Rabbit (0 the Basilica, 1 the Rabbit, 3 Twisted); no page
    python cslide.py c1 --procs 3        at most this many processes at a time (4 unless given)
    python cslide.py c2 --way 2          a slide with WAYS: the shapes of its other ways of standing a bulb upright
                                         (wish.WAYS), one way at a run, for the fractals of its WAY_FRACTALS; no page.
                                         The page is made after them, by a run without --way (or with --page)
    python cslide.py c1 --tiles 1        the tiles of the slide's finer solids for the tool (..\\build.py), from every
                                         place of the grid; --tiles 4: from every place of a grid four times as fine
                                         (4 to 11 GB a fractal with its lines across: one at a time). With --way N: of that way. No page
    python cslide.py c8 --sides          the box of each side of every tile of the slide's finest solids, for solids
                                         cut before these were kept (tiles\\<name>.sides.json; --tiles 4 keeps them itself)

What it writes into the slide's folder:
    timeline_<k>.json             size, frames a second, the frames' names, the steps, how long each step's last frame stays
    shapes_<k>.json               the shapes of every frame: frames.picture() is run with wish.REC set, which records
                                  what is drawn in place of drawing it
    fine_<k>_<n>.json             the solids of the frames the steps end on, from every n-th place of the grid (FINE)
    shapes_<k>w<way>.json, fine_<k>w<way>_<n>.json      the same for another way of standing a bulb upright (--way)
    tiles_<k>_g<G>.json, tiles_<k>w<way>_g<G>.json      (--tiles G) which solids show at the frames the steps end on, by the
                                  names their tiles are kept under in tiles\\ beside this file (a solid lies there once,
                                  whichever slides show it): <name>.json its tiles' rows, <name>.bin their bytes,
                                  <name>.sides.json (finest grid) the box of each side of each tile
    <NAME>-slide.html             the page: one file with everything inside it, in the form of part B's slides
  and with --pictures (or for a slide with VIEW3D = False):
    frames\\<k>\\f_000.png ...     the frames in play order, 960 x 600, white ground
    looks\\run_<k>.png            every third frame and each step's last frame on one sheet, numbered
    looks\\steps_<k>.txt          how much changes from each frame to the next (a pair that stands out would be a jump)

The page: a heading, a line under it, the fractal buttons and the picture's own buttons, the picture, one line of
words for each step, a button for each step and Play. Its script is cslide_script.js beside this file: Play goes on
from the step that shows and pauses when pressed again, and the button of the step that plays fills from left to
right. The picture is drawn by cslide_view.js: the shapes of the frame that shows, in space, to be rotated, moved and
zoomed by hand, also while the slide plays (WebGL 2; without it the page says so). Its Resolution menu picks the
solids that show when the slide rests at the end of a step: Standard (every third place of the grid, as the slide
plays), High (every place) and, on a slide with FINEST, Highest (every place of a grid four times as fine: in the
tool, where the tiles lie beside the pages; a page by itself shows High for it). Nothing in the page points outside it, and the words on
it are the slide's fixed words and no others: both are checked when the page is made.
A slide with VIEW3D = False holds a picture of every frame in place of the shapes:
    python cslide.py a1 --budget 20      its page may be this many MB (unless given: BUDGET_MB of the slide's
                                         slide_common.py, or 13)
"""
import os, sys, io, json, re, time, base64, html, zlib, importlib.util
from html.parser import HTMLParser
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
FPS = 12
QUALITIES = (90, 86, 82, 78, 74, 70, 66, 62, 58, 54, 50)
BUDGET_MB = 13.0
MARKS = '.,:;!?'
# what a slide is, said under its heading (STATUS of its slide_common.py): a wish built from pieces, worked out from
# the 2D formula, or a test for one point of space (which is not yet a formula for space)
STATUS_KINDS = ('wish', 'worked', 'test')
PAUSE = 'Pause'                      # the play button's word while something plays
# the words of the 3D view: its button, the three buttons that are there while it is on, the line in the picture, and
# the line in its place where the browser cannot show it
ZOOM_OUT, ZOOM_IN, RESET3D, RESOLUTION = 'Zoom out', 'Zoom in', 'Reset view', 'Resolution'
HINT3D = 'Click a surface to zoom in on it. Drag to rotate. Shift and drag to move.'
# a view that is sharpened (cslide_view.js, zoom.py): the button, and what the line in the picture says while the part
# in view is worked out, when it shows (@N@: how many times as fine its grid is), and when it could not be worked out
SHARPEN = 'Sharpen this view'
SHARP_BUSY = 'Working out this view'
SHARP_DONE = 'Only this part is worked out, from a grid @N@ times as fine. Reset view shows the whole fractal again.'
SHARP_FAIL = 'This view could not be worked out finer.'
SHARP_NOT = ()                       # the fractals that are not worked out finer: none (the shape where every point is its own c says itself where it is: mset.inside_at)
SHARP_B = ('b2', 'b3', 'b4', 'b5', 'b6', 'b7', 'b8', 'b9', 'b10')   # part B's slides whose solids all have a fine form (bspace.mesh; the options' shapes of slides 7 to 10: optshape.fresh)
NONE3D = 'The picture cannot be shown: this browser has no WebGL 2.'
# A fractal of the reader's own (custom.py): a slide whose steps hold for every fractal offers it beside its fractals.
# The page holds no shapes for it: the tool the page stands in works them out (custom_page.py, in the reader's browser).
CUSTOM_NAME, CUSTOM_GO, CUSTOM_X, CUSTOM_Y = 'Custom', 'Work out', 'x', 'y'
CUSTOM_PREVIEW = 'The flat fractal of this c'
CUSTOM_BAR = 'How far the working out has come'
CUSTOM_C = (0.3795, 0.3349)          # the c the row opens with
CUSTOM_BOX = (-2.0, 0.6, -1.2, 1.2)  # c stays in this box: x from, to, y from, to
CUSTOM_LIVE = (160, 400)             # the coarse shape the page makes at once: places across the fractal while a slider moves, and at rest
# what the row says of the coarse shape (the page's script puts the one that holds where the row's words have @):
# on a slide of part B, on a slide of part C, and on a slide of part C when no bulb was found to stand upright
CUSTOM_COARSE = ('The picture shows it at once, coarsely: the flat fractal of this c, as high over each place and as deep under it '
                 'as the place is far from the fractal\'s edge (the 3D shape of part B). Drag a slider and it follows.',
                 'The picture shows it at once, coarsely: the flat fractal of this c, inflated as in part B, with its bulbs stood upright '
                 'about their spines as slide 1 does it. This quick picture always rotates them (approach 1), whatever the menu says. Drag a slider and it follows; '
                 'where the count of bulbs that the fractal goes round changes, the colours and the bulbs that stand change with it.',
                 'The picture shows it at once, coarsely: the flat fractal of this c, inflated as in part B. The bulbs\' spines were not found '
                 'for this c here, so nothing stands upright in this picture. Drag a slider and it follows.')
CUSTOM_WORDS = {                     # what the row says (in the page's data: the script shows the one that holds)
    'idle': 'A fractal of your own: set c = x + y i. @ Work out makes this slide\'s own steps for it, here in your browser: '
            'that takes from a few seconds to about two minutes a slide.',
    'alone': 'A fractal of your own: set c = x + y i. @ The steps of this slide are not worked out for it here: that takes Python, which this page does not have.',
    'coarse': list(CUSTOM_COARSE),
    'working': 'Working it out:',
    'done': 'Worked out for @.',
    'dust': 'With this c the fractal falls to dust and has no bulbs. Pick a c whose small picture has a dark inside.'}
PROCS = 4


# ============================================================================================ a slide's words, its storyboard
_mods = {}


def _module(folder, name):
    """the file <folder>\\<name>.py as a module of its own (two slides both have a slide_common.py and a frames.py)"""
    folder = os.path.abspath(folder); key = (folder, name)
    if key not in _mods:
        spec = importlib.util.spec_from_file_location('%s_%s' % (os.path.basename(folder), name), os.path.join(folder, name + '.py'))
        mod = importlib.util.module_from_spec(spec); sys.modules[spec.name] = mod; _mods[key] = mod; spec.loader.exec_module(mod)
    return _mods[key]


def variant(folder, name, as_name, **settings):
    """the file <folder>\\<name>.py read a second time, as a module of its own called as_name, with some of its
    settings changed: for a slide that shows another slide's pictures in another way. What the file works out when
    it is read (its PARTS, its BOARD) is as in the other slide; the settings count for everything worked out later."""
    key = (os.path.abspath(folder), name, as_name)
    if key not in _mods:
        spec = importlib.util.spec_from_file_location(as_name, os.path.join(folder, name + '.py'))
        mod = importlib.util.module_from_spec(spec); sys.modules[spec.name] = mod; spec.loader.exec_module(mod)
        for a, b in settings.items():
            if not hasattr(mod, a): raise SystemExit('%s.py has no setting %s' % (name, a))
            setattr(mod, a, b)
        _mods[key] = mod
    return _mods[key]


def words(folder):
    """the slide's fixed words (its slide_common.py), checked: every step has its line, its button and its hold"""
    S = _module(folder, 'slide_common')
    for need in ('NAME', 'HEADING', 'UNDER', 'STAGE_LINE', 'STAGE_BUTTON', 'PLAY', 'FRACTALS', 'STAGES', 'STILL', 'HOLD_MS'):
        if not hasattr(S, need): raise SystemExit('%s: slide_common.py has no %s' % (folder, need))
    if not hasattr(S, 'STATUS'): S.STATUS = None                         # a slide need not say what it is
    if not hasattr(S, 'LIVE'): S.LIVE = False                            # True: a slide of part A, its picture is drawn live by the frame page's engine (alive.py)
    if not hasattr(S, 'VIEW3D'): S.VIEW3D = not S.LIVE                   # False: its pictures are not made of shapes of space, the page has no 3D view
    if S.LIVE and (S.VIEW3D or not hasattr(S, 'STEP')): raise SystemExit('%s: a slide with LIVE has VIEW3D = False and STEP, the step of the engine it shows' % folder)
    if not hasattr(S, 'AUTOPLAY'): S.AUTOPLAY = True                     # False: the page rests on its first picture until the reader plays it
    if not hasattr(S, 'WAYS'): S.WAYS = None                             # a slide on which the reader picks how a bulb is stood upright has them
    # a slide whose steps hold for every fractal offers one of the reader's own (CUSTOM = False in its slide_common.py: it does not)
    if not hasattr(S, 'CUSTOM'): S.CUSTOM = bool(S.VIEW3D and len(S.FRACTALS) > 1)
    if S.CUSTOM and not S.VIEW3D: raise SystemExit('%s: a slide with CUSTOM has VIEW3D' % folder)
    S.FOLDER = os.path.basename(os.path.normpath(folder))       # the slide's name among the slides: c1, cw, b2 ...
    # A slide whose solids are bulbs stood upright (wish.py: parts C and D), or part B's own with a fine form (SHARP_B),
    # can have the part of them that is in view
    # worked out finer (zoom.py): the fractals it can be asked for (SHARPEN = False in its slide_common.py: none).
    # The button shows only where the tool the page stands in has Python.
    if not hasattr(S, 'SHARPEN'): S.SHARPEN = bool(S.VIEW3D and (S.FOLDER[:1] in ('c', 'd') or S.FOLDER in SHARP_B))
    S.SHARP_K = [k for k, name, word in S.FRACTALS if k not in SHARP_NOT] + ([custom_k()] if S.CUSTOM else []) if S.SHARPEN else []
    if S.WAYS:
        if not getattr(S, 'WAY_LINE', None): S.WAY_LINE = None            # a menu whose choices have no line of their own
        for need in ('WAY_MENU', 'WAY_FRACTALS'):
            if not hasattr(S, need): raise SystemExit('%s: slide_common.py has WAYS but no %s' % (folder, need))
        # WAY_SAME is needed only where a fractal of the slide is not among WAY_FRACTALS (the ways give it one shape)
        rests = [k for k, name, word in S.FRACTALS if k not in S.WAY_FRACTALS]
        if not (S.WAY_LINE and rests): S.WAY_SAME = None
        elif not getattr(S, 'WAY_SAME', None): raise SystemExit('%s: the ways give %s one shape, and slide_common.py has no WAY_SAME' % (folder, rests))
        if S.WAYS[0][0] != 1 or (S.WAY_LINE and set(S.WAY_LINE) != {w for w, word in S.WAYS}) or not S.VIEW3D: raise SystemExit('%s: WAYS begin with way 1, each has its WAY_LINE, and the slide has VIEW3D' % folder)
        if S.WAY_LINE:
            for w, word in S.WAYS: first_words(S.WAY_LINE[w])
            if S.WAY_SAME: first_words(S.WAY_SAME)
    if not hasattr(S, 'WAY2'): S.WAY2 = None                             # a second menu beside the menu of ways
    if S.WAY2:
        if not S.WAYS or not hasattr(S, 'WAY2_MENU'): raise SystemExit('%s: WAY2 goes with WAYS and WAY2_MENU' % folder)
        if [n for n, word in S.WAY2] != list(range(1, len(S.WAY2) + 1)) or [w for w, word in S.WAYS] != list(range(1, len(S.WAYS) + 1)):
            raise SystemExit('%s: with WAY2, the choices of both menus are numbered 1, 2, ...' % folder)
        if set(S.WAY_FRACTALS) != {k for k, name, word in S.FRACTALS}: raise SystemExit('%s: with WAY2, WAY_FRACTALS are all the fractals' % folder)
        if not getattr(S, 'WAY2_LINE', None): S.WAY2_LINE = None
        elif set(S.WAY2_LINE) != {n for n, word in S.WAY2}: raise SystemExit('%s: WAY2_LINE has a line for each choice of WAY2' % folder)
        else:
            for n, word in S.WAY2: first_words(S.WAY2_LINE[n])
    if S.STATUS is not None and (len(S.STATUS) != 3 or S.STATUS[0] not in STATUS_KINDS): raise SystemExit('%s: STATUS is (one of %s, its first words, the rest)' % (folder, ', '.join(STATUS_KINDS)))
    if not (set(S.STAGE_LINE) == set(S.STAGE_BUTTON) == set(S.HOLD_MS) == set(S.STAGES)) or tuple(S.STAGES) != tuple(range(len(S.STAGES))):
        raise SystemExit('%s: the steps of STAGE_LINE, STAGE_BUTTON and HOLD_MS are not the steps 0, 1, ... of STAGES' % folder)
    for n in S.STAGES: first_words(S.STAGE_LINE[n])
    return S


def first_words(line):
    """the line's beginning up to its first mark, the mark left out: '1. Drop the point straight down'.
    The step's number with its full stop ('1. ') at the very beginning is passed over: its stop is not the mark meant."""
    m = re.match(r'\d+\. ', line); i = m.end() if m else 0
    while i < len(line) and line[i] not in MARKS: i += 1
    if i >= len(line): raise SystemExit('no mark in the line %r' % line)
    return line[:i]


def line_parts(S, n):
    """the step's line as (its first words with the mark that ends them, the rest): the first words are set in bold"""
    full = S.STAGE_LINE[n]; cut = len(first_words(full)) + 1
    return full[:cut], full[cut:]


class Board:
    """A storyboard: PARTS = {step: ((name of a part, how many frames), ...)} in play order.
        counts        frames of each step            n            frames in all
        stages        [(step, first frame, last frame)]
        where(i)      -> (step, the part's name, the frame's number within the part from 1, the part's count)
        share(i)      -> how far the part has come at frame i: 1/count ... 1 (a part of one frame: 1)"""
    def __init__(self, parts):
        self.parts = parts; self.steps = tuple(sorted(parts))
        self.counts = tuple(sum(c for _, c in parts[n]) for n in self.steps); self.n = sum(self.counts)
        self.stages = []; at = 0
        for n, c in zip(self.steps, self.counts): self.stages.append((n, at, at + c - 1)); at += c

    def where(self, i):
        for n, first, last in self.stages:
            if first <= i <= last:
                j = i - first
                for name, c in self.parts[n]:
                    if j < c: return n, name, j + 1, c
                    j -= c
        raise ValueError(i)

    def share(self, i):
        n, name, j, c = self.where(i); return j / float(c)

    def last_of(self, step, name=None):
        """the number of the last frame of a step, or of one of its parts"""
        n0, first, last = self.stages[self.steps.index(step)]
        if name is None: return last
        at = first
        for nm, c in self.parts[step]:
            at += c
            if nm == name: return at - 1
        raise KeyError(name)

    def names(self): return ['f_%03d.png' % i for i in range(self.n)]


def kept_labels(tag, k, sig, find):
    """the places of a slide's labels for fractal k, found once by find() (-> a dict that json can hold) and kept in
    cache\\<tag>_labels_<k>.json, so that every process draws them at the same place. sig: what they depend on."""
    import base as B
    path = os.path.join(B.CACHE, '%s_labels_%d.json' % (tag, k)); J = None
    if os.path.isfile(path):
        with open(path, encoding='utf-8') as fh: J = json.load(fh)
        if J.get('sig') != sig: J = None
    if J is None:
        J = {'sig': sig, 'labels': find()}; os.makedirs(B.CACHE, exist_ok=True); tmp = path + '.%d.part' % os.getpid()
        with open(tmp, 'w', encoding='utf-8') as fh: json.dump(J, fh, indent=1)
        os.replace(tmp, path)
    return J['labels']


def ease(t):
    """slow at both ends: 0 -> 0, 1 -> 1"""
    t = min(1.0, max(0.0, float(t))); return t * t * (3.0 - 2.0 * t)


# ================================================================================================================ the frames
def _in_way(way, folder=None):
    """from here on this process stands bulbs upright in this way (wish.WAY). On a slide with a second menu `way` is
    the number of a pair (pair_ways): wish.WAY is the first menu's choice, wish.WAY2 the second's (1 on every other slide)"""
    import wish as W
    S = words(folder) if folder is not None else None; n = len(S.WAYS) if S is not None and getattr(S, 'WAY2', None) else 0
    W.WAY = (int(way) - 1) % n + 1 if n else int(way); W.WAY2 = (int(way) - 1) // n + 1 if n else 1


def pair_ways(S):
    """the numbers the shapes of a slide with ways are kept under: its ways, or, on a slide with a second menu, one
    for every pair of a choice of each: (the second menu's choice - 1) * the number of ways + the way. 1 is the page's
    opening pair (the first of each); another's shapes are those of <k>w<number>"""
    if not S.WAYS: return [1]
    if not getattr(S, 'WAY2', None): return [w for w, word in S.WAYS]
    return list(range(1, len(S.WAYS) * len(S.WAY2) + 1))


def pair_under(S, n):
    """the pair whose shapes those of pair n are pared against (None: none): on a slide with a second menu the pair
    of the same second choice in the first way; else the first way"""
    if not getattr(S, 'WAY2', None): return 1 if n != 1 else None
    first = (int(n) - 1) // len(S.WAYS) * len(S.WAYS) + 1
    return first if first != n else None


def way_tag(way): return '' if int(way) == 1 else 'w%d' % int(way)


def _draw_job(job):
    folder, k, which, out, way = job; _in_way(way, folder); F = _module(folder, 'frames'); import base as B
    t0 = time.time(); os.makedirs(os.path.join(out, str(k)), exist_ok=True)
    for i in which:
        im = B.finish(F.draw(k, i)); path = os.path.join(out, str(k), 'f_%03d.png' % i); tmp = path + '.part'
        im.save(tmp, 'PNG'); os.replace(tmp, path)
    return k, len(which), time.time() - t0


def write_timeline(folder, k, board, hold):
    import base as B
    J = {'size': list(B.SIZE), 'fps': FPS, 'frames': board.names(), 'stages': [{'n': n, 'first': a, 'last': b} for n, a, b in board.stages],
         'hold_ms': {str(n): int(hold[n]) for n in board.steps}}
    path = os.path.join(folder, 'timeline_%d.json' % k)
    with open(path, 'w', encoding='utf-8', newline='\n') as fh: json.dump(J, fh, indent=1)
    return 'timeline_%d.json: %d frames, steps %s' % (k, board.n, ', '.join('%d: %d to %d' % s for s in board.stages))


def run_sheet(folder, k, board, every=3):
    """every third frame and each step's last frame of fractal k on one sheet, numbered: looks\\run_<k>.png"""
    lasts = {b for _, a, b in board.stages}; which = sorted(set(range(0, board.n, every)) | lasts)
    cw, ch = 320, 200; cols = 6; rows = (len(which) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * cw, rows * ch), (255, 255, 255)); d = ImageDraw.Draw(sheet); f = font(15, True)
    for j, i in enumerate(which):
        im = Image.open(os.path.join(folder, 'frames', str(k), 'f_%03d.png' % i)).convert('RGB').resize((cw, ch), Image.LANCZOS)
        x, y = (j % cols) * cw, (j // cols) * ch; sheet.paste(im, (x, y))
        n, name, jj, c = board.where(i)
        d.text((x + 5, y + 3), '%d  step %d %s%s' % (i, n, name, '  (last)' if i in lasts else ''), fill=(170, 30, 30) if i in lasts else (60, 60, 60), font=f)
    os.makedirs(os.path.join(folder, 'looks'), exist_ok=True); path = os.path.join(folder, 'looks', 'run_%d.png' % k); sheet.save(path)
    return 'looks\\run_%d.png: %d frames on %d x %d' % (k, len(which), sheet.size[0], sheet.size[1])


def step_sizes(folder, k, board):
    """how much changes from each frame to the next (the mean difference of the two, 0..255), written to
    looks\\steps_<k>.txt; -> the line that says which pairs stand out among their neighbours within a part"""
    prev = None; out = []; lines = []
    for i in range(board.n):
        a = np.asarray(Image.open(os.path.join(folder, 'frames', str(k), 'f_%03d.png' % i)).convert('L'), np.float32)
        if prev is not None: out.append(float(np.abs(a - prev).mean()))
        prev = a
    stand = []
    for i, dval in enumerate(out):
        n0, nm0, _, _ = board.where(i); n1, nm1, _, _ = board.where(i + 1)
        near = [out[j] for j in range(max(0, i - 3), min(len(out), i + 4)) if j != i and board.where(j)[:2] == (n0, nm0) and board.where(j + 1)[:2] == (n0, nm0)]
        mark = ''
        if (n0, nm0) == (n1, nm1) and near and dval > 3.0 * max(near) and dval > 0.5: mark = '   <-- stands out'; stand.append(i + 1)
        lines.append('%3d -> %3d  step %d %-12s %7.3f%s' % (i, i + 1, n1, nm1, dval, mark))
    with open(os.path.join(folder, 'looks', 'steps_%d.txt' % k), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
    return 'looks\\steps_%d.txt: the biggest change between two frames %.2f; %s' % (k, max(out) if out else 0.0, 'no frame stands out among its neighbours' if not stand else 'STANDING OUT: frames %s' % stand)


def make_frames(folder, ks, only=None, procs=PROCS, way=1):
    import base as B
    _in_way(way, folder); F = _module(folder, 'frames'); S = words(folder); board = F.BOARD
    if tuple(board.steps) != tuple(S.STAGES): raise SystemExit('%s: frames.py has the steps %s, slide_common.py %s' % (folder, board.steps, tuple(S.STAGES)))
    which = sorted(only) if only is not None else list(range(board.n)); out = os.path.join(folder, ('ftrial' if only is not None else 'frames') + way_tag(way))
    print('frames of %d x %d, %d a second; frames per step %s, %d in all' % (B.SIZE[0], B.SIZE[1], FPS, board.counts, board.n), flush=True)
    for n in board.steps: print('   step %d: %s' % (n, ', '.join('%s %d' % p for p in board.parts[n])), flush=True)
    if hasattr(F, 'prepare'):
        for k in ks: F.prepare(k)                                      # what every process would otherwise work out for itself
    per = 1 if len(which) < 8 else max(1, procs)
    jobs = [(folder, k, which[c::per], out, way) for c in range(per) for k in ks if which[c::per]]
    t0 = time.time()
    if len(jobs) == 1 or procs <= 1: done = [_draw_job(j) for j in jobs]
    else:
        import multiprocessing as mp
        with mp.Pool(min(len(jobs), procs)) as pool: done = pool.map(_draw_job, jobs, chunksize=1)
    for k in ks:
        print('%s: %d frames in %s (%.0f s of drawing)' % (B.F[k]['name'], sum(c for kk, c, _ in done if kk == k), os.path.join(out, str(k)), sum(s for kk, _, s in done if kk == k)), flush=True)
    if only is None:
        for k in ks:
            d = os.path.join(out, str(k)); keep = set(board.names())
            for nm in os.listdir(d):                                    # nothing of an older, longer run stays behind
                if nm not in keep: os.remove(os.path.join(d, nm))
            if not all(os.path.isfile(os.path.join(d, nm)) for nm in keep): raise SystemExit('frames of fractal %d are missing' % k)
            print('   ' + write_timeline(folder, k, board, S.HOLD_MS), flush=True); print('   ' + run_sheet(folder, k, board), flush=True)
            print('   ' + step_sizes(folder, k, board), flush=True)
    print('frames done in %.0f s' % (time.time() - t0), flush=True)


def _shapes_job(job):
    folder, k, only_fine, fine, way = job; _in_way(way, folder); F = _module(folder, 'frames'); S = words(folder)
    if hasattr(F, 'prepare'): F.prepare(k)
    if not only_fine:
        if way == 1: print('   ' + write_timeline(folder, k, F.BOARD, S.HOLD_MS), flush=True)
        kept_shapes(folder, k, anew=True, way=way)
    for stride, word in fine: kept_fine(folder, k, stride, anew=True, way=way)
    return k


def way_fine(S, way=1, k=None):
    """the finer solids a slide keeps for a way: FINE, and for another way than the first WAY_FINE if the slide has it
    (one row of them for every other way, or {way: its row} where a page has room for the finer solids of some ways only).
    On a slide with a second menu `way` is the number of a pair (pair_ways): the pairs of the second menu's first
    choice are the ways of a slide without one, the other pairs have no finer solids.
    k: of this fractal; a fractal that the slide's WAY_FINE_OF names keeps, in another way, no more than its row there"""
    fine = tuple(getattr(S, 'FINE', FINE)); other = getattr(S, 'WAY_FINE', WAY_FINE if fine else ())
    if int(way) == 1: return fine
    if getattr(S, 'WAY2', None) and int(way) > len(S.WAYS): return ()         # a slide with a second menu: finer solids only with that menu's first choice
    row = tuple(other.get(int(way), ())) if isinstance(other, dict) else tuple(other); of = getattr(S, 'WAY_FINE_OF', None) or {}
    if k is not None and int(k) in of: row = tuple(r for r in row if tuple(r) in [tuple(x) for x in of[int(k)]])
    return row


def make_shapes(folder, ks, only_fine=False, procs=PROCS, way=1):
    """what the page of a slide whose picture is its shapes in space is made from: the timeline, the shapes of every
    frame and the finer solids of each fractal, kept in the slide's folder. No picture is drawn for it.
    way: the way bulbs are stood upright in (wish.WAYS); another way than the first has files of its own."""
    _in_way(way, folder); F = _module(folder, 'frames'); S = words(folder); t0 = time.time()
    if tuple(F.BOARD.steps) != tuple(S.STAGES): raise SystemExit('%s: frames.py has the steps %s, slide_common.py %s' % (folder, F.BOARD.steps, tuple(S.STAGES)))
    jobs = [(folder, k, only_fine, way_fine(S, way, k), way) for k in ks]
    if len(jobs) == 1 or procs <= 1: [_shapes_job(j) for j in jobs]
    else:
        # (not multiprocessing's Pool: when one of its processes is ended from outside, for lack of memory, it waits for ever;
        # this one stops the run. A slide whose processes take more than the machine holds: --procs 1, or one fractal at a time)
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(min(len(jobs), procs)) as pool: list(pool.map(_shapes_job, jobs))
    print('shapes done in %.0f s' % (time.time() - t0), flush=True)


def load_timeline(S, folder, k, pictures=True):
    path = os.path.join(folder, 'timeline_%d.json' % k)
    if not os.path.isfile(path): raise SystemExit('no timeline_%d.json in %s' % (k, folder))
    with open(path, encoding='utf-8') as fh: J = json.load(fh)
    names = list(J['frames']); paths = [os.path.join(folder, 'frames', str(k), n) for n in names]
    gone = [p for p in paths if not os.path.isfile(p)] if pictures else []
    if not names or gone: raise SystemExit('%d of %d frames of fractal %d are not there' % (len(gone), len(paths), k))
    stages = sorted(({'n': int(s['n']), 'first': int(s['first']), 'last': int(s['last'])} for s in J['stages']), key=lambda s: s['n'])
    if [s['n'] for s in stages] != list(S.STAGES): raise SystemExit('%s: the steps must be %s' % (path, list(S.STAGES)))
    at = 0
    for s in stages:
        if s['first'] != at or s['last'] < s['first'] or s['last'] >= len(names): raise SystemExit('%s: step %d runs from %d to %d' % (path, s['n'], s['first'], s['last']))
        at = s['last'] + 1
    if at != len(names): raise SystemExit('%s: %d frames listed, the steps cover %d' % (path, len(names), at))
    hold = {int(a): int(b) for a, b in (J.get('hold_ms') or {}).items()}
    for n in S.STAGES: hold.setdefault(n, S.HOLD_MS[n])
    return {'k': k, 'size': tuple(int(v) for v in J['size']), 'fps': float(J.get('fps', FPS)), 'names': names, 'paths': paths, 'stages': stages, 'hold': hold}


# ===================================================================================== the shapes of space, for the 3D view
# Every picture is drawn a second time with nothing drawn: wish.py puts on a list what it is asked to draw, as shapes
# of space (wish.REC). A page holds them for its 3D view, packed: per fractal one block of bytes (deflated, base64).
# The block begins with the length of its table (4 bytes, low byte first) and the table (JSON): which shapes each
# frame has, and where in the rest of the block each shape's numbers are.
#   a number of space is kept as a whole number from 0 to 65535: (the number + SHIFT3) * SCALE3
#   a solid: the grid places it has a place of space for (one bit each); for its upper and its lower side the x, the
#     y and the height of those places (of each first the low bytes, then the high bytes, each number as the
#     difference to the one before), and which patches there are (one bit each); the colour number of every patch
#   a line, the foot of an upright surface, the rim of a patch: its places as x, y, height (2 bytes each)
#   a label: its words, where its line begins and ends in the finished picture, the side its words stand on. The 3D
#     view writes it while its eye is the picture's own
#   a frame: [its view, its set of shapes], and a third number when the picture is split into two views side by side
#     (wish.View's pane): the view of the second one. Both show the same shapes.
# A piece that moves is another solid in every frame. Of those only a few are kept, the key solids: every solid of a
# frame is given as a blend of key solids, {'t': 'm', 'r': its run, 'k': [key solids], 'w': [how much of each]}.
SCALE3, SHIFT3 = 13000.0, 2.5
LINE_MOST = 64                       # a line of the 3D view has at most this many places
BLEND_TOL = 0.003                    # no place of a solid is further than this (units of space) from the blend that stands for it
BLEND_KEYS = 4                       # a blend is made of at most this many key solids
BLEND_PROBE = 4000                   # a blend is fitted on this many places of the solid


def _whole(a): return np.clip(np.round((np.asarray(a, np.float64) + SHIFT3) * SCALE3), 0, 65535).astype(np.uint16)


ON_FRAME = None                      # told how far the frames have come while shapes() and pack_fine() run: f(frames done, of how many)


def shapes(folder, k):
    """what every picture of fractal k is made of: [[shapes of space] for each frame, in play order] (see wish.REC),
    and with them the labels the frame shows, as the picture has them (places of the finished picture)"""
    import wish as W
    import base as B
    F = _module(folder, 'frames'); out = []
    for i in range(F.BOARD.n):
        if ON_FRAME: ON_FRAME(i, F.BOARD.n)
        st = F.state(i); W.REC = []
        try: F.picture(k, st, labels=False)
        finally: got, W.REC = W.REC, None
        for name, strong in sorted((st.get('labels') or {}).items()):
            if strong > 0 and hasattr(F, 'label'):
                L = F.label(k, name)
                got.append({'kind': 'label', 'text': L['text'], 'frm': [v / float(B.SS) for v in L['frm']], 'to': [v / float(B.SS) for v in L['to']], 'side': L['side'], 'strong': float(strong)})
        out.append(got)
    return out


def _same_patches(a, b):
    return (a['need'].shape == b['need'].shape and np.array_equal(a['need'], b['need']) and np.array_equal(a['numq'], b['numq'])
            and all(np.array_equal(x[3], y[3]) for x, y in zip(a['sides'], b['sides'])))


def _fit(solids, run, r):
    """one run of solids -> {key: (r, [key solids], [weights])}. Key solids are added, beginning with the first and
    the last of the run, until every other solid is within BLEND_TOL of the blend of the BLEND_KEYS key solids
    nearest to it in the run that comes closest to it (least squares on BLEND_PROBE places; the weights add up to 1)."""
    m0 = solids[run[0]]; need = m0['need']; nv = int(need.sum()); n = len(run)
    pick = np.random.default_rng(1).choice(nv, size=min(nv, BLEND_PROBE), replace=False)
    V = np.stack([np.concatenate([A[need][pick] for X, Y, T, ok in solids[key]['sides'] for A in (X, Y, T)]).astype(np.float64) for key in run])
    keys = sorted(set((0, n - 1)))

    def fit(j):
        if j in keys: return [j], [1.0], 0.0
        near = sorted(sorted(keys, key=lambda q: (abs(q - j), q))[:BLEND_KEYS]); d = V[j] - V[near[0]]
        if len(near) == 1: return near, [1.0], float(np.abs(d).max())
        Kd = (V[near[1:]] - V[near[0]]).T; w = np.round(np.linalg.lstsq(Kd, d, rcond=None)[0], 4)
        return near, [round(1.0 - float(w.sum()), 4)] + [float(x) for x in w], float(np.abs(d - Kd @ w).max())

    while True:
        got = [fit(j) for j in range(n)]; worst = max(range(n), key=lambda j: got[j][2])
        if got[worst][2] <= BLEND_TOL or len(keys) >= n: break
        keys = sorted(keys + [worst])
    return {run[j]: (r, [run[q] for q in got[j][0]], got[j][1]) for j in range(n)}


def blends(frames):
    """the solids of all frames and how the 3D view gets each -> ({key: solid}, {key: (run, [key solids], [weights])}).
    The solids of one piece (one family, standing up or swelling) that follow one another with the same places and
    the same patches are a run."""
    solids = {}; tracks = {}; how = {}; r = 0
    for got in frames:
        for it in got:
            if it['kind'] != 'solid' or it['key'] in solids: continue
            solids[it['key']] = it; tracks.setdefault((it['key'][1], it['key'][5]), []).append(it['key'])
    for keys in tracks.values():
        cur = []
        for key in keys + [None]:
            if cur and (key is None or not _same_patches(solids[cur[-1]], solids[key])): how.update(_fit(solids, cur, r)); r += 1; cur = []
            if key is not None: cur.append(key)
    return solids, how


class _Pack:
    """the bytes of a block and where each piece lies in it: what is the same is kept once"""
    def __init__(self): self.chunks = []; self.size = 0; self.seen = {}

    def put(self, b):
        b = bytes(b)
        if b not in self.seen: self.seen[b] = self.size; self.chunks.append(b); self.size += len(b)
        return self.seen[b]

    def mesh(self, m):
        """a solid (see wish.Scene._mesh) -> its entry in a table's list of meshes"""
        need = m['need']; nr, nc = need.shape; E = {'nr': int(nr), 'nc': int(nc), 'nv': int(need.sum()), 'need': self.put(np.packbits(need.ravel())), 'sides': []}
        for X, Y, T, ok in m['sides']:
            planes = []
            for A in (X, Y, T):
                v = _whole(A[need]).astype(np.int64); d = (np.diff(v, prepend=0) % 65536).astype(np.uint16)
                planes.append((d & 255).astype(np.uint8).tobytes()); planes.append((d >> 8).astype(np.uint8).tobytes())
            E['sides'].append({'at': self.put(b''.join(planes)), 'ok': self.put(np.packbits(ok.ravel())), 'nq': int(ok.sum())})
        E['col'] = self.put(m['numq'].ravel().astype(np.uint8))
        return E

    def block(self, table):
        """-> base64 of the deflated block: the length of the table, the table, the bytes"""
        import zlib
        head = json.dumps(table, separators=(',', ':')).encode('utf-8')
        return base64.b64encode(zlib.compress(len(head).to_bytes(4, 'little') + head + b''.join(self.chunks), 9)).decode('ascii')


def pack_shapes(folder, k):
    """-> (the table, the packer with the bytes) for the 3D view of fractal k"""
    import base as B
    F = _module(folder, 'frames'); frames = shapes(folder, k); solids, how = blends(frames)
    PK = _Pack(); put = PK.put; meshes = {}; once = {}
    table = {'scale': SCALE3, 'shift': SHIFT3, 'colours': [list(c) for c in getattr(F, 'COLOURS', B.COLOURS)], 'meshes': [], 'views': [], 'items': [], 'sets': [], 'frames': [],
             'steps': {str(n): int(last) for n, first, last in F.BOARD.stages}}

    def one(name, thing):
        """the number of a thing in the table's list `name`: what is the same is kept once"""
        s = name + json.dumps(thing, separators=(',', ':'), sort_keys=True)
        if s not in once: once[s] = len(table[name]); table[name].append(thing)
        return once[s]

    def places(q, h):
        q = np.asarray(q, complex).ravel(); h = np.broadcast_to(np.asarray(h, float), q.shape)
        if len(q) > LINE_MOST: i = np.unique(np.round(np.linspace(0, len(q) - 1, LINE_MOST)).astype(int)); q, h = q[i], h[i]
        return [put(np.stack([_whole(q.real), _whole(q.imag), _whole(h)], axis=1).astype('<u2').tobytes()), int(len(q))]

    def mesh(key):
        if key not in meshes: table['meshes'].append(PK.mesh(solids[key])); meshes[key] = len(table['meshes']) - 1
        return meshes[key]

    for i, got in enumerate(frames):
        view = None; view2 = None; items = []
        for it in got:
            kind = it['kind']
            if kind == 'view':
                vw = {'pxu': round(it['pxu'], 3), 'xc': round(it['xc'], 5), 'yc': round(it['yc'], 5), 'mid': [round(v, 2) for v in it['mid']], 'el': round(float(it['el']), 3)}
                if it.get('pane'): vw['pane'] = [round(float(x), 2) for x in it['pane']]
                if it.get('az'): vw['az'] = round(float(it['az']), 3)                # the eye stands round to the side (wish.View)
                # a picture split into two views side by side: the first view with a pane, and the next with another pane
                if view is None: view = vw
                elif view2 is None and 'pane' in view and 'pane' in vw and vw['pane'] != view['pane']: view2 = vw
                continue
            if kind == 'solid': r, keys, ws = how[it['key']]; item = {'t': 'm', 'r': r, 'k': [mesh(q) for q in keys], 'w': ws}
            elif kind == 'line':
                item = {'t': 'l', 'p': places(it['q'], it['h']), 'c': list(it['colour']), 'w': it['width'], 'a': round(it['strong'], 3), 'd': 1 if it.get('dash') else 0}
            elif kind == 'fill': item = {'t': 'f', 'p': places(it['q'], it['h']), 'c': list(it['colour']), 'w': it['width'], 'a': round(it['strong'], 3)}
            elif kind == 'wall': item = {'t': 'w', 'p': places(it['q'], 0.0), 'lo': round(it['lo'], 5), 'hi': round(it['hi'], 5), 'a': round(it['strong'], 3)}
            elif kind == 'dot':
                item = {'t': 'd', 'p': [round(it['q'].real, 5), round(it['q'].imag, 5), round(it['h'], 5)], 'c': list(it['colour']), 'r': it['radius'], 'a': round(it['strong'], 3),
                        'rim': list(it['rim']) if it.get('rim') else None}
            elif kind == 'label': item = {'t': 'n', 'x': it['text'], 'f': [round(v, 1) for v in it['frm']], 'o': [round(v, 1) for v in it['to']], 's': it['side'], 'a': round(it['strong'], 3)}
            elif kind == 'ball': item = {'t': 'b', 'p': [round(it['q'].real, 5), round(it['q'].imag, 5), round(it['h'], 5)], 'c': list(it['colour']), 'r': round(it['r'], 5), 'a': round(it['strong'], 3)}
            else: raise SystemExit('a shape of the kind %r is not provided for' % kind)
            if kind in ('line', 'dot') and it.get('through'): item['g'] = 1          # seen through the solids (wish.rec)
            items.append(one('items', item))
        if view is None: raise SystemExit('frame %d of fractal %d: no view among its shapes' % (i, k))
        table['frames'].append([one('views', view), one('sets', items)] + ([one('views', view2)] if view2 else []))
    return table, PK


# The finer solids. The 3D view's own solids take every third place of the grid the pictures were drawn from (wish.
# MESH_STRIDE). For the frame a step ends on (where the slide rests) a page also holds the solids from every place
# of that grid: the reader picks them with the page's Resolution menu, and the 3D view shows them whenever such a
# frame shows. FINE: (every so many-th place, its word in the menu), the coarsest first.
# WAY_FINE: the same for another way of standing a bulb upright than the first: from every second place.
# A slide with FINEST = True has one more choice in its menu, FINEST_WORD: the solids of a grid four times as fine.
# They are far more than a page can hold; in the tool they lie in files beside the pages (see the tiles of the
# finer solids), and a page by itself shows its finest solids for that choice.
FINE = ((1, 'High'),)
WAY_FINE = ((2, 'High'),)
STANDARD = 'Standard'


def pack_fine(folder, k, stride):
    """-> (the table, the packer) of the solids of fractal k at the frames its steps end on, from every `stride`-th
    place of the grid: {'scale', 'shift', 'colours', 'meshes', 'at': {frame: [its meshes]}}"""
    import wish as W
    import base as B
    F = _module(folder, 'frames'); PK = _Pack(); meshes = {}
    table = {'scale': SCALE3, 'shift': SHIFT3, 'colours': [list(c) for c in getattr(F, 'COLOURS', B.COLOURS)], 'meshes': [], 'at': {}}; was = W.MESH_STRIDE
    try:
        W.MESH_STRIDE = int(stride)
        ends = sorted({int(last) for n, first, last in F.BOARD.stages})
        for done, last in enumerate(ends):
            if ON_FRAME: ON_FRAME(done, len(ends))
            W.REC = []
            try: F.picture(k, F.state(last), labels=False)
            finally: got, W.REC = W.REC, None
            ids = []
            for it in got:
                if it['kind'] != 'solid': continue
                if it['key'] not in meshes: table['meshes'].append(PK.mesh(it)); meshes[it['key']] = len(table['meshes']) - 1
                ids.append(meshes[it['key']])
            table['at'][str(last)] = ids
    finally:
        W.MESH_STRIDE = was
    return table, PK


def shapes_table(block64):
    """the table at the head of a packed block (base64 of the deflated bytes)"""
    import zlib
    raw = zlib.decompress(base64.b64decode(block64)); n = int.from_bytes(raw[:4], 'little')
    return json.loads(raw[4:4 + n].decode('utf-8'))


def _pieces(table, data):
    """the pieces of a block's bytes, as its table names them: ([(what holds the place of a piece, the key it holds it
    under)], {place: the piece's bytes}). Every piece is named by the table, so one ends where the next begins."""
    refs = []
    for m in table.get('meshes', ()):
        refs.append((m, 'need')); refs.append((m, 'col'))
        for side in m['sides']: refs.append((side, 'at')); refs.append((side, 'ok'))
    for it in table.get('items', ()):
        if it.get('t') in ('l', 'f', 'w'): refs.append((it['p'], 0))
    cuts = sorted({h[key] for h, key in refs}) + [len(data)]
    return refs, {a: data[a:b] for a, b in zip(cuts, cuts[1:])}


def pared(block64, under64):
    """a packed block without the pieces that the block under64 holds byte for byte (the shapes of another way of
    standing a bulb upright, against those of the first way: what does not stand upright is the same in both).
    Its table says so with 'under', the number of bytes the other block has: a place below that number lies in the
    other block's bytes, a place from it on in the block's own. The 3D view lays the two one after the other."""
    import zlib

    def parts(b64):
        raw = zlib.decompress(base64.b64decode(b64)); n = int.from_bytes(raw[:4], 'little')
        return json.loads(raw[4:4 + n].decode('utf-8')), raw[4 + n:]

    T0, D0 = parts(under64); T, D = parts(block64)
    if 'under' in T0 or 'under' in T: raise SystemExit('a block that is pared already')
    have = {}
    for at, piece in sorted(_pieces(T0, D0)[1].items()): have.setdefault(piece, at)
    refs, pieces = _pieces(T, D); new = {}; own = []; size = 0
    for at in sorted(pieces):
        piece = pieces[at]
        if piece in have: new[at] = have[piece]
        else: new[at] = len(D0) + size; own.append(piece); size += len(piece)
    for h, key in refs: h[key] = new[h[key]]
    T['under'] = len(D0)
    head = json.dumps(T, separators=(',', ':')).encode('utf-8')
    return base64.b64encode(zlib.compress(len(head).to_bytes(4, 'little') + head + b''.join(own), 9)).decode('ascii')


def unpared(block64, under64):
    """a pared block whole again (the reverse of pared, for the check of a page): -> (its table, its bytes), the
    places of the table counting in those bytes"""
    import zlib
    raw0 = zlib.decompress(base64.b64decode(under64)); n0 = int.from_bytes(raw0[:4], 'little')
    raw = zlib.decompress(base64.b64decode(block64)); n = int.from_bytes(raw[:4], 'little'); T = json.loads(raw[4:4 + n].decode('utf-8'))
    if T.get('under') != len(raw0) - 4 - n0: raise SystemExit('a pared block does not fit the block it is pared against')
    return T, raw0[4 + n0:] + raw[4 + n:]


def kept_shapes(folder, k, anew=False, way=1):
    """the shapes of fractal k for the page's 3D view, {'block'}: kept in the slide's folder as shapes_<k>.json beside
    its timelines, and made anew with the frames. way: of another way than the first, shapes_<k>w<way>.json; those
    are only made by a run with --way, in which every bulb is stood upright in that way."""
    name = 'shapes_%d%s.json' % (k, way_tag(way)); path = os.path.join(folder, name)
    if not anew and os.path.isfile(path):
        with open(path, encoding='utf-8') as fh: J = json.load(fh)
        if 'table' not in J: return J                                   # (a file of the older kind, with its table beside the block, is made anew)
    if not anew and way != 1: raise SystemExit('no %s in %s: run cslide.py on the slide with --way %d first' % (name, folder, way))
    t0 = time.time(); table, PK = pack_shapes(folder, k)
    J = {'block': PK.block(table)}
    with open(path + '.part', 'w', encoding='utf-8', newline='\n') as fh: json.dump(J, fh, separators=(',', ':'))
    os.replace(path + '.part', path)
    print('   %s: %d frames, %d key solids with %d places, %.2f MB (%.0f s)' % (
        name, len(table['frames']), len(table['meshes']), sum(m['nv'] * len(m['sides']) for m in table['meshes']), os.path.getsize(path) / 1048576.0, time.time() - t0), flush=True)
    return J


def kept_fine(folder, k, stride, anew=False, way=1):
    """the finer solids of fractal k (see FINE), {'block'}: kept as fine_<k>_<stride>.json, made anew with the shapes
    (of another way than the first: fine_<k>w<way>_<stride>.json, see kept_shapes)"""
    name = 'fine_%d%s_%d.json' % (k, way_tag(way), stride); path = os.path.join(folder, name)
    if not anew and os.path.isfile(path):
        with open(path, encoding='utf-8') as fh: return json.load(fh)
    if not anew and way != 1: raise SystemExit('no %s in %s: run cslide.py on the slide with --way %d first' % (name, folder, way))
    t0 = time.time(); table, PK = pack_fine(folder, k, stride)
    J = {'block': PK.block(table)}
    with open(path + '.part', 'w', encoding='utf-8', newline='\n') as fh: json.dump(J, fh, separators=(',', ':'))
    os.replace(path + '.part', path)
    print('   %s: %d frames, %d solids with %d places, %.2f MB (%.0f s)' % (
        name, len(table['at']), len(table['meshes']), sum(m['nv'] * len(m['sides']) for m in table['meshes']), os.path.getsize(path) / 1048576.0, time.time() - t0), flush=True)
    return J


# ================================================================================================ the tiles of the finer solids
# In the tool (..\build.py) the finer solids do not lie in the pages. They are cut into tiles, and the tiles lie in
# files beside the pages: a tile lies there once, however many slides, frames and ways show it, and the 3D view reads
# the files of the tiles it shows (cslide_view.js). There are two kinds, TILE_GRIDS:
#   grid 1  every place of the grid the pictures were drawn from: the menu's High, in place of the page's own
#           finer solids (FINE). The 3D view shows all the tiles of the frame.
#   grid 4  every place of a grid four times as fine (base.GRID; nothing else is ever worked out on it): the menu's
#           Highest (FINEST). A whole shape of it is more than a card holds, so the 3D view shows the tiles of the
#           part of the shape the reader looks at, once the reader has come near enough for that part to be few.
# A tile takes TILE patches of a solid each way, and with them a ring of one more patch all round, which is not
# drawn: it is there so that a place on the tile's edge faces the same way in both tiles that share it.
#   its bytes, deflated: which grid places it has a place of space for (one bit each); which patches there are on the
#     upper side (one bit each), and on the lower side unless they are the same; the colour number of every patch; then
#     for the upper side and for the lower side the x, the y and the height of its places as in a page's block (the
#     low bytes, then the high bytes, each number the difference to the one before). A number of space is
#     (the whole number / the tile's scale) + the tile's least x, y or height, which is itself whole steps of the
#     scale: so a place that two tiles share is the same in both.
#     The lower side is left out where it is the upper side with the heights turned over ('mirror': what lies flat),
#     and its heights where they are the upper side's (what stands upright)
#   what is known of it beside its bytes (tile_row): its measures, its scale, the box of space it lies in
# A solid's tiles are kept in tiles/<a name made from their bytes>.bin, with .json beside it: its tiles' rows, and for
# a solid of the finest grid .sides.json: the box of each side of each tile by itself (tile_sides).
# A slide keeps tiles_<k>_g<grid>.json: {'grid', 'at': {a frame its steps end on: [its solids' names]}}.
TILE = 253
TILE_GRIDS = ((1, 1.0), (4, 2.0))    # (the grid, how many times as fine its whole numbers of space are as SCALE3)
FINEST_WORD = 'Highest'              # the menu's word for the tiles of the finest grid (a slide with FINEST = True)
TILES = os.path.join(HERE, 'tiles')
TILE_MIRROR, TILE_SAME_OK, TILE_SAME_T = 1, 2, 4


def tiles_of(m, fine):
    """a solid (see wish.Scene._mesh) cut into tiles -> [(the tile's row, its bytes deflated)]
    a row: [rows of grid places, columns, ring (1 above, 2 left, 4 below, 8 right), places, flags, scale,
            least x, y, height, most x, y, height, patches on the upper side, on the lower side, bytes]"""
    need = m['need']; nr, nc = need.shape; (X0, Y0, T0, ok0), (X1, Y1, T1, ok1) = m['sides']; numq = m['numq']; out = []
    for r0 in range(0, nr - 1, TILE):
        for c0 in range(0, nc - 1, TILE):
            r1 = min(r0 + TILE, nr - 1); c1 = min(c0 + TILE, nc - 1)
            if not (ok0[r0:r1, c0:c1].any() or ok1[r0:r1, c0:c1].any()): continue
            R0, R1, C0, C1 = max(r0 - 1, 0), min(r1 + 1, nr - 1), max(c0 - 1, 0), min(c1 + 1, nc - 1)
            q0 = ok0[R0:R1, C0:C1]; q1 = ok1[R0:R1, C0:C1]; qa = q0 | q1; nd = np.zeros((R1 - R0 + 1, C1 - C0 + 1), bool)
            nd[:-1, :-1] |= qa; nd[:-1, 1:] |= qa; nd[1:, :-1] |= qa; nd[1:, 1:] |= qa
            sl = (slice(R0, R1 + 1), slice(C0, C1 + 1)); S = [[A[sl][nd].astype(np.float64) for A in side] for side in ((X0, Y0, T0), (X1, Y1, T1))]
            flags = 0
            if np.array_equal(q0, q1):
                flags |= TILE_SAME_OK
                if np.array_equal(S[0][0], S[1][0]) and np.array_equal(S[0][1], S[1][1]) and np.array_equal(S[0][2], -S[1][2]): flags |= TILE_MIRROR
            sides = (0,) if flags & TILE_MIRROR else (0, 1)
            least = [min(S[s][i].min() for s in sides) for i in range(3)]; hi = [float(np.ceil(max(S[s][i].max() for s in sides) * 1e5) / 1e5) for i in range(3)]
            sc = float(np.floor(min(fine * SCALE3, 65534.0 / max(1e-9, max(h - l for h, l in zip(hi, least))))))
            # a tile's numbers count from a place of its scale's own lattice (whole steps of 1 / scale from 0): so a place
            # that two tiles share is the same place of space in both, to the last bit, and no gap shows between them
            first = [float(np.floor(l * sc)) for l in least]; lo = [f / sc for f in first]
            Wn = [[np.clip(np.round(S[s][i] * sc) - first[i], 0, 65535).astype(np.int64) for i in range(3)] for s in sides]
            if len(sides) == 2 and np.array_equal(Wn[0][2], Wn[1][2]): flags |= TILE_SAME_T
            parts = [np.packbits(nd.ravel()).tobytes(), np.packbits(q0.ravel()).tobytes()]
            if not flags & TILE_SAME_OK: parts.append(np.packbits(q1.ravel()).tobytes())
            parts.append(numq[R0:R1, C0:C1].ravel().astype(np.uint8).tobytes())
            for s in sides:
                for i in range(3):
                    if s == 1 and i == 2 and flags & TILE_SAME_T: continue
                    d = (np.diff(Wn[s][i], prepend=0) % 65536).astype(np.uint16)
                    parts.append((d & 255).astype(np.uint8).tobytes()); parts.append((d >> 8).astype(np.uint8).tobytes())
            blob = zlib.compress(b''.join(parts), 9); ring = (1 if R0 < r0 else 0) | (2 if C0 < c0 else 0) | (4 if R1 > r1 else 0) | (8 if C1 > c1 else 0)
            # (the patches that are drawn: the tile's own, not the ring's)
            own = (slice(r0 - R0, r1 - R0), slice(c0 - C0, c1 - C0))
            row = [int(nd.shape[0]), int(nd.shape[1]), ring, int(nd.sum()), flags, sc] + lo + hi + [int(q0[own].sum()), int(q1[own].sum()), len(blob)]
            out.append(((r0 // (4 * TILE), c0 // (4 * TILE), r0, c0), row, blob))
    out.sort(key=lambda e: e[0])            # (tiles that lie near one another follow one another: sixteen to a square)
    return [(row, blob) for at, row, blob in out]


def tile_places(row):
    """how many places of space the card holds for a tile"""
    return row[3] * (1 if row[4] & TILE_MIRROR else 2)


def tile_sides(row, blob):
    """the box of space each of a tile's two sides lies in by itself, read back from the tile's bytes ->
    [least x, y, height, most x, y, height] of the upper side, then the same of the lower side.
    A tile's own box (its row) holds both sides: of a thick solid it reaches from one skin to the other, so it shows
    in far more views than either skin does. The 3D view asks for the tiles of the finest grid by what is in view,
    and where solids lie in one another the tiles' own boxes never get few enough (build.py, SIDED)."""
    nr, nc, ring, nv, flags, sc = row[:6]; raw = np.frombuffer(zlib.decompress(blob), np.uint8); nq = (nr - 1) * (nc - 1)
    at = ((nr * nc + 7) >> 3) + ((nq + 7) >> 3) * (1 if flags & TILE_SAME_OK else 2) + nq
    first = [int(round(row[6 + i] * sc)) for i in range(3)]; out = []; up = None
    for s in ((0,) if flags & TILE_MIRROR else (0, 1)):
        box = [0.0] * 6
        for i in range(3):
            if s == 1 and i == 2 and flags & TILE_SAME_T: box[2], box[5] = up[2], up[5]; continue
            W = np.cumsum(raw[at:at + nv].astype(np.int64) + 256 * raw[at + nv:at + 2 * nv].astype(np.int64)) & 65535; at += 2 * nv
            box[i] = float(np.floor((int(W.min()) + first[i]) / sc * 1e5) / 1e5); box[i + 3] = float(np.ceil((int(W.max()) + first[i]) / sc * 1e5) / 1e5)
        if s == 0: up = box
        out += box
    assert at == len(raw), 'a tile that is not whole'
    if flags & TILE_MIRROR: out += [up[0], up[1], -up[5], up[3], up[4], -up[2]]
    return out


def keep_sides(name):
    """the boxes of the sides of a kept solid's tiles (tile_sides), kept beside its rows: tiles/<name>.sides.json"""
    path = os.path.join(TILES, name)
    if os.path.isfile(path + '.sides.json'): return False
    with open(path + '.json', encoding='utf-8') as fh: rows = json.load(fh)
    with open(path + '.bin', 'rb') as fh: data = fh.read()
    at = 0; out = []
    for row in rows: out.append(tile_sides(row, data[at:at + row[-1]])); at += row[-1]
    assert at == len(data), name
    tag = '.%d.part' % os.getpid()
    with open(path + '.sides.json' + tag, 'w', encoding='utf-8', newline='\n') as fh: json.dump(out, fh, separators=(',', ':'))
    os.replace(path + '.sides.json' + tag, path + '.sides.json')
    return True


def make_sides(folder):
    """the sides' boxes of every solid of the finest grid that the slide's lists of tiles name (cslide.py --sides)"""
    import glob
    grid = TILE_GRIDS[-1][0]; names = set(); new = 0
    for path in sorted(glob.glob(os.path.join(folder, 'tiles_*_g%d.json' % grid))):
        with open(path, encoding='utf-8') as fh: L = json.load(fh)
        for got in L['at'].values(): names.update(got)
    for name in sorted(names): new += 1 if keep_sides(name) else 0
    print('   %s: the sides of %d solids of grid %d (%d of them new)' % (os.path.basename(folder), len(names), grid, new), flush=True)


def keep_solid(m, fine):
    """a solid's tiles into the folder of tiles -> the solid's name there (made from its tiles' bytes)"""
    import hashlib
    got = tiles_of(m, fine); h = hashlib.sha1()
    for row, blob in got: h.update(json.dumps(row).encode('ascii')); h.update(blob)
    name = h.hexdigest()[:20]; path = os.path.join(TILES, name)
    if not (os.path.isfile(path + '.json') and os.path.isfile(path + '.bin')):
        os.makedirs(TILES, exist_ok=True); tag = '.%d.part' % os.getpid()
        with open(path + '.bin' + tag, 'wb') as fh: fh.write(b''.join(blob for row, blob in got))
        os.replace(path + '.bin' + tag, path + '.bin')
        with open(path + '.json' + tag, 'w', encoding='utf-8', newline='\n') as fh: json.dump([row for row, blob in got], fh, separators=(',', ':'))
        os.replace(path + '.json' + tag, path + '.json')
    if fine == TILE_GRIDS[-1][1]: keep_sides(name)
    return name, len(got), sum(tile_places(row) for row, blob in got), sum(len(blob) for row, blob in got)


def tiles_name(k, way=1, grid=1): return 'tiles_%d%s_g%d.json' % (k, way_tag(way), grid)


def make_tiles(job):
    """the tiles of fractal k's finer solids at the frames its steps end on, from every place of the grid this run
    works on (base.GRID: cslide.py --tiles). A solid is cut and kept as soon as it is made, and then let go."""
    import wish as W
    import base as B
    folder, k, way = job; _in_way(way, folder); F = _module(folder, 'frames'); fine = dict(TILE_GRIDS)[B.GRID]; t0 = time.time()
    # (a slide's prepare() is not run: it finds where the labels of the pictures go, and no picture is made here)
    named = {}; at = {}; count = [0, 0, 0]; was = W.MESH_STRIDE

    class Sink(list):
        def append(self, it):
            if it.get('kind') != 'solid': return list.append(self, it)
            if it['key'] not in named:
                named[it['key']], n, places, size = keep_solid(it, fine); count[0] += n; count[1] += places; count[2] += size
            self.names.append(named[it['key']])

    try:
        W.MESH_STRIDE = 1
        for last in sorted({int(last) for n, first, last in F.BOARD.stages}):
            W.REC = Sink(); W.REC.names = []
            try: F.picture(k, F.state(last), labels=False)
            finally: got, W.REC = W.REC, None
            at[str(last)] = got.names
    finally:
        W.MESH_STRIDE = was
    path = os.path.join(folder, tiles_name(k, way, B.GRID))
    with open(path + '.part', 'w', encoding='utf-8', newline='\n') as fh: json.dump({'grid': B.GRID, 'at': at}, fh, separators=(',', ':'))
    os.replace(path + '.part', path)
    print('   %s: %d frames, %d solids in %d tiles with %d places, %.2f MB (%.0f s)' % (
        os.path.basename(path), len(at), len(named), count[0], count[1], count[2] / 1048576.0, time.time() - t0), flush=True)
    return k


def _tiles_job(job):
    """make_tiles for one of several processes: a slide's program that stops (SystemExit) would end its process and
    leave the others waiting for its answer for ever; what it said comes back instead"""
    try: make_tiles(job); return None
    except SystemExit as e: return '%s, fractal %d: %s' % (os.path.basename(job[0]), job[1], e)


# ================================================================================================================== the page
PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>@HEADING@</title>
<style>
:root { color-scheme: light; }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; background: #ffffff; color: #1f2328; font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 16px; line-height: 1.45; }
main { max-width: 994px; margin: 0 auto; padding: 16px 16px 22px; }
h1 { margin: 0 0 6px; font-size: 1.55rem; line-height: 1.25; font-weight: 700; }
.under { margin: 0 0 10px; color: #3a424b; }
.status { margin: 0 0 14px; padding: 5px 10px; border-left: 4px solid #8a929b; border-radius: 0 6px 6px 0; background: #f3f5f7; color: #3a424b; font-size: 0.9375rem; }
.status.wish { border-left-color: #b7791f; }
.status.worked { border-left-color: #14694e; }
.status.test { border-left-color: #2f6fb0; }
.row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; min-width: 0; max-width: 100%; }
button, select { font: inherit; min-height: 44px; margin: 0; padding: 8px 16px; border: 1px solid #b9bec5; border-radius: 8px; background: #ffffff; color: #1f2328; cursor: pointer; -webkit-tap-highlight-color: transparent; touch-action: manipulation; }
select { padding: 8px 10px; min-width: 0; max-width: 100%; text-overflow: ellipsis; }
.pick { display: inline-flex; align-items: center; gap: 8px; color: #3a424b; min-width: 0; max-width: 100%; }
.row > button + .pick, .row > .pick + .pick { margin-left: 8px; padding-left: 16px; border-left: 1px solid #b9bec5; }
.row > .pick + button, .row > button + button.play { margin-left: 16px; }
button[aria-pressed="true"] { background: #1f2328; border-color: #1f2328; color: #ffffff; }
button.play { background: #14694e; border-color: #14694e; color: #ffffff; font-weight: 600; }
button[disabled], select[disabled] { opacity: 0.45; cursor: default; }
@media (hover: hover) {
  button:hover { background: #f1f3f5; }
  button[aria-pressed="true"]:hover { background: #1f2328; }
  button.play:hover { background: #0f5540; }
}
button:active { transform: translateY(1px); }
button:focus-visible, select:focus-visible { outline: 3px solid #1d9e75; outline-offset: 2px; }
.picture { position: relative; max-width: 962px; margin: 12px 0 10px; border: 1px solid #e2e4e7; border-radius: 10px; overflow: hidden; background: #ffffff; line-height: 0; }
.picture.space { aspect-ratio: @W@ / @H@; }
.picture img { display: block; width: 100%; height: auto; }
.picture canvas { position: absolute; left: 0; top: 0; width: 100%; height: 100%; }
.picture.space canvas { touch-action: none; cursor: grab; }
.picture p { position: absolute; left: 10px; bottom: 8px; margin: 0; padding: 2px 7px; border-radius: 6px; background: rgba(255, 255, 255, 0.85); color: #4a535d; font-size: 0.8125rem; line-height: 1.35; pointer-events: none; }
.picture p.none, .picture p.wait { left: 0; right: 0; bottom: auto; top: 45%; text-align: center; background: none; font-size: 1rem; }
.picture p.wait { top: 38%; padding: 0 12%; }
.picture p.fine { bottom: auto; top: 8px; right: 10px; left: auto; max-width: 70%; }
.picture p:empty { display: none; }
[hidden] { display: none !important; }
.top { display: flex; flex-wrap: wrap; gap: 8px 28px; justify-content: space-between; }
.lines { margin: 0 0 12px; }
.lines p { margin: 0; font-size: 1.0625rem; display: none; }
.lines p.on { display: block; }
#waylines p { font-size: 0.9375rem; color: #3a424b; }
.custom { display: flex; flex-wrap: wrap; gap: 8px 14px; align-items: center; max-width: 962px; margin: 10px 0 0; padding: 8px 10px; border: 1px solid #e2e4e7; border-radius: 10px; background: #f8f9fa; }
.custom canvas { flex: 0 0 auto; width: 140px; height: 100px; border: 1px solid #d0d4d9; border-radius: 6px; background: #ffffff; }
.custom .cset { display: flex; flex: 1 1 300px; flex-wrap: wrap; gap: 8px 14px; align-items: center; }
.custom input { font: inherit; margin: 0; }
.custom input[type="range"] { width: 170px; }
.custom input[type="number"] { width: 6.4em; min-height: 36px; padding: 4px 6px; border: 1px solid #b9bec5; border-radius: 8px; background: #ffffff; color: #1f2328; }
.custom p { flex: 1 1 100%; margin: 0; font-size: 0.9375rem; color: #3a424b; }
.custom #cbar { flex: 1 1 100%; height: 10px; border-radius: 5px; background: #e2e5e9; overflow: hidden; }
.custom #cbar[hidden] { display: none; }
.custom #cbar i { display: block; width: 0; height: 100%; border-radius: 5px; background: #1a906a; transition: width 0.25s linear; }
@media (max-width: 480px) {
  main { padding: 12px 12px 18px; }
  h1 { font-size: 1.3rem; }
  button { padding: 8px 12px; }
}
</style>
</head>
<body>
<main>
<h1>@HEADING@</h1>
<p class="under">@UNDER@</p>
@STATUS@<div class="top">
<div class="row" id="fractals"@ONE_FRACTAL@>
@FRACTAL_BUTTONS@
</div>
@WAY_ROW@@VIEW_ROW@</div>
@CUSTOM_ROW@@PICTURE@
<div class="lines" id="lines">
@LINES@
</div>
@WAY_LINES@<div class="row" id="stages"@ONE_STEP@>
@STAGE_BUTTONS@
</div>
</main>
<script>
var SLIDE_DATA = @DATA@;
</script>
@SOURCE@<script>
@SCRIPT@
</script>
</body>
</html>
"""
# the picture of a slide of pictures: the first one as an image (it shows before the script runs), the frames on a canvas
PICTURES = """<div class="picture">
<img src="@FIRST@" width="@W@" height="@H@" alt="">
<canvas id="pic" width="@W@" height="@H@" role="img" aria-labelledby="lines"></canvas>
</div>"""
# the picture of a slide whose picture is its shapes in space (cslide_view.js draws it)
SPACE = """<div class="picture space">
<canvas id="pic3d" role="img" aria-labelledby="lines"></canvas>
<p id="note3d" hidden>@HINT@</p>@SHARP@
<p id="none3d" class="none" hidden>@NONE@</p>
<p id="cwait" class="wait" hidden></p>
</div>"""
# the row of a fractal of the reader's own: the flat fractal of its c, small; x and y, each on a slider and as a number;
# the button that has the slide worked out for it; what the row says (the script writes it)
CUSTOM_ROW = """<div class="custom" id="custom" hidden>
<canvas id="cprev" width="140" height="100" role="img" aria-label="@PREVIEW@"></canvas>
<div class="cset">
<label class="pick">@X@ <input type="range" id="cx" min="@X0@" max="@X1@" step="0.001" value="@CX@"> <input type="number" id="cxn" min="@X0@" max="@X1@" step="0.001" value="@CX@"></label>
<label class="pick">@Y@ <input type="range" id="cy" min="@Y0@" max="@Y1@" step="0.001" value="@CY@"> <input type="number" id="cyn" min="@Y0@" max="@Y1@" step="0.001" value="@CY@"></label>
<button type="button" id="cgo">@GO@</button>
</div>
<div id="cbar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-label="@BAR@" hidden><i></i></div>
<p id="cnote"></p>
</div>
"""


def custom_k():
    import custom
    return custom.K


def custom_row():
    row = CUSTOM_ROW
    for key, val in (('@PREVIEW@', html.escape(CUSTOM_PREVIEW)), ('@X@', html.escape(CUSTOM_X)), ('@Y@', html.escape(CUSTOM_Y)), ('@GO@', html.escape(CUSTOM_GO)), ('@BAR@', html.escape(CUSTOM_BAR)),
                     ('@X0@', '%g' % CUSTOM_BOX[0]), ('@X1@', '%g' % CUSTOM_BOX[1]), ('@Y0@', '%g' % CUSTOM_BOX[2]), ('@Y1@', '%g' % CUSTOM_BOX[3]),
                     ('@CX@', '%g' % CUSTOM_C[0]), ('@CY@', '%g' % CUSTOM_C[1])):
        row = row.replace(key, val)
    return row


def custom_data(S):
    """what the page's script needs of the reader's own fractal (SLIDE_DATA.custom)"""
    import custom
    # stood: the coarse shape of a slide of part C also holds the bulbs stood upright (cslide_script.js, cStood)
    return {'k': str(custom_k()), 'slide': S.FOLDER, 'x': CUSTOM_C[0], 'y': CUSTOM_C[1], 'box': list(CUSTOM_BOX), 'words': CUSTOM_WORDS,
            'live': list(CUSTOM_LIVE), 'stood': S.FOLDER.startswith('c'), 'colours': [list(c) for c in custom.colours(64)]}


def view_row(levels, chosen=None, sharp=None):
    """the buttons of a picture in space: nearer, further, the slide's own eye again, and which solids it shows.
    levels: the words of the Resolution menu; chosen: the one the page opens with (the first unless given: a slide
    whose steps end close to small bulbs names a finer one as OPENS_WITH in its slide_common.py); sharp: (the slide's
    folder, the fractals) of a slide whose view can be sharpened"""
    out = ['<button type="button" id="%s">%s</button>' % (i, html.escape(w)) for i, w in (('v3dout', ZOOM_OUT), ('v3din', ZOOM_IN), ('v3dreset', RESET3D))]
    if sharp: out.append('<button type="button" id="v3dfine" data-slide="%s" data-k="%s" hidden>%s</button>' % (html.escape(sharp[0]), ' '.join(str(k) for k in sharp[1]), html.escape(SHARPEN)))
    if chosen is not None and chosen not in levels: raise SystemExit('OPENS_WITH is %r, the Resolution menu has %s' % (chosen, ', '.join(levels)))
    if len(levels) > 1:
        # (data-finest: which of the choices is the finest grid's tiles; the view greys it for a shape that has none)
        out.append('<label class="pick">%s <select id="v3dres"%s>%s</select></label>' % (
            html.escape(RESOLUTION), ' data-finest="%d"' % (len(levels) - 1) if levels[-1] == FINEST_WORD else '',
            ''.join('<option%s>%s</option>' % (' selected' if w == chosen else '', html.escape(w)) for w in levels)))
    return '<div class="row" id="views">\n%s\n</div>\n' % '\n'.join(out)


def page_html(S, D, picture, views='', source=''):
    """the page of a slide. D: its SLIDE_DATA; picture: what stands in the picture's place; views: the row of the
    picture's own buttons; source: the scripts that come before the slide's own (what draws a picture in space)"""
    one_fractal = len(S.FRACTALS) == 1; one_step = len(S.STAGES) == 1    # a row with nothing to choose from is not shown
    fb = '\n'.join('<button type="button" data-k="%d" aria-pressed="%s"%s>%s</button>' % (k, 'true' if i == 0 else 'false', ' hidden' if one_fractal else '', html.escape(name))
                   for i, (k, name, word) in enumerate(S.FRACTALS))
    # the reader's own fractal: its button shows once the tool the page stands in says it can work it out
    if S.CUSTOM: fb += '\n<button type="button" data-k="%d" aria-pressed="false" hidden>%s</button>' % (custom_k(), html.escape(CUSTOM_NAME))
    ln = '\n'.join('<p data-n="%d"%s><b>%s</b>%s</p>' % (n, ' class="on"' if n == 0 else '', html.escape(line_parts(S, n)[0]), html.escape(line_parts(S, n)[1]))
                   for n in S.STAGES)
    sb = '\n'.join('<button type="button" data-n="%d" aria-pressed="%s"%s>%s</button>' % (n, 'true' if n == 0 else 'false', ' hidden' if one_step else '', html.escape(S.STAGE_BUTTON[n]))
                   for n in S.STAGES)
    sb += '\n<button type="button" id="play" class="play" data-pause="%s"%s>%s</button>' % (html.escape(PAUSE), ' hidden' if one_step else '', html.escape(S.PLAY))
    way_row = way_lines = ''
    if S.WAYS:
        # the ways of standing a bulb upright: a menu with a choice each, and under the step's line the line of the
        # way picked (data-w 0: the line for a fractal on which the ways give the same)
        choices = ['<option value="%d"%s>%s</option>' % (w, ' selected' if w == 1 else '', html.escape(word)) for w, word in S.WAYS]
        if getattr(S, 'WAY_GROUPS', None):
            # the menu's choices in groups, each under its own words: WAY_GROUPS = ((the group's words, how many choices), ...)
            if sum(n for g, n in S.WAY_GROUPS) != len(choices): raise SystemExit('%s: WAY_GROUPS hold other than the %d choices of WAYS' % (S.FOLDER, len(choices)))
            at = 0; grouped = []
            for g, n in S.WAY_GROUPS: grouped.append('<optgroup label="%s">%s</optgroup>' % (html.escape(g, quote=True), ''.join(choices[at:at + n]))); at += n
            choices = grouped
        second = ''
        if S.WAY2:
            # the second menu, beside the first in the same row; its line stands over the line of the way picked
            ch2 = ['<option value="%d"%s>%s</option>' % (n, ' selected' if n == 1 else '', html.escape(word)) for n, word in S.WAY2]
            if getattr(S, 'WAY2_GROUPS', None):
                if sum(n for g, n in S.WAY2_GROUPS) != len(ch2): raise SystemExit('%s: WAY2_GROUPS hold other than the %d choices of WAY2' % (S.FOLDER, len(ch2)))
                at = 0; grouped = []
                for g, n in S.WAY2_GROUPS: grouped.append('<optgroup label="%s">%s</optgroup>' % (html.escape(g, quote=True), ''.join(ch2[at:at + n]))); at += n
                ch2 = grouped
            second = '\n<label class="pick">%s <select id="way2pick">%s</select></label>' % (html.escape(S.WAY2_MENU), ''.join(ch2))
        way_row = '<div class="row" id="ways">\n<label class="pick">%s <select id="waypick">%s</select></label>%s\n</div>\n' % (html.escape(S.WAY_MENU), ''.join(choices), second)
        both = [(w, S.WAY_LINE[w]) for w, word in S.WAYS] + ([(0, S.WAY_SAME)] if S.WAY_SAME else []) if S.WAY_LINE else []

        def lines_of(ident, mark, rows): return '<div class="lines" id="%s">\n%s\n</div>\n' % (ident, '\n'.join(
            '<p %s="%d"%s><b>%s</b>%s</p>' % (mark, w, ' class="on"' if w == 1 else '', html.escape(first_words(t) + t[len(first_words(t))]), html.escape(t[len(first_words(t)) + 1:])) for w, t in rows))
        if S.WAY2 and S.WAY2_LINE: way_lines += lines_of('way2lines', 'data-w2', [(n, S.WAY2_LINE[n]) for n, word in S.WAY2])
        if both: way_lines += lines_of('waylines', 'data-w', both)
    data = json.dumps(D, separators=(',', ':')).replace('</', '<\\/'); page = PAGE
    for key, val in (('@PICTURE@', picture), ('@HEADING@', html.escape(S.HEADING)), ('@UNDER@', html.escape(S.UNDER)),
                     ('@STATUS@', '<p class="status %s"><b>%s</b> %s</p>\n' % (S.STATUS[0], html.escape(S.STATUS[1]), html.escape(S.STATUS[2])) if S.STATUS else ''),
                     ('@ONE_FRACTAL@', ' hidden' if one_fractal else ''), ('@ONE_STEP@', ' hidden' if one_step else ''), ('@VIEW_ROW@', views),
                     ('@WAY_ROW@', way_row), ('@WAY_LINES@', way_lines), ('@CUSTOM_ROW@', custom_row() if S.CUSTOM else ''),
                     ('@FRACTAL_BUTTONS@', fb), ('@LINES@', ln), ('@STAGE_BUTTONS@', sb), ('@W@', str(D['size'][0])), ('@H@', str(D['size'][1])),
                     ('@SOURCE@', source), ('@SCRIPT@', page_script()), ('@DATA@', data)):
        page = page.replace(key, val)
    return page


def page_script(name='cslide_script.js'):
    """cslide_script.js (or cslide_view.js, the 3D view) as it goes into the page: without its comments (the page
    holds no sentence but the slide's own words, also in its source). A comment begins at // outside a string and
    ends with its line."""
    with open(os.path.join(HERE, name), encoding='utf-8') as fh: src = fh.read()
    out = []
    for line in src.splitlines():
        cut = None; quote = None; i = 0
        while i < len(line):
            c = line[i]
            if quote:
                if c == '\\': i += 1
                elif c == quote: quote = None
            elif c in '\'"': quote = c
            elif c == '/' and line[i + 1:i + 2] == '/': cut = i; break
            elif c == '/' and line[i + 1:i + 2] == '*': raise SystemExit('%s: a /* comment */ is not provided for (line: %s)' % (name, line.strip()))
            i += 1
        if cut is not None:
            line = line[:cut].rstrip()
            if not line: continue
        out.append(line)
    return '\n'.join(out).strip()


def _encode(im, fmt, q):
    buf = io.BytesIO()
    if fmt == 'webp': im.save(buf, 'WEBP', quality=int(q), method=6)
    else: im.save(buf, 'JPEG', quality=int(q), optimize=True)
    return buf.getvalue()


class _Words(HTMLParser):
    """the text a reader can meet on the page: everything outside <script> and <style>"""
    def __init__(self):
        HTMLParser.__init__(self); self.skip = 0; self.words = []; self.links = []
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1
        for a, v in attrs:
            if a in ('src', 'href', 'action', 'srcset', 'poster', 'data') and v is not None: self.links.append((tag, a, v[:40]))
            if a in ('alt', 'title', 'aria-label', 'placeholder') and v: self.words.append(v)
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1
    def handle_data(self, data):
        if not self.skip and data.strip(): self.words.append(data)


def _alive():
    import alive
    return alive


def levels(S):
    """the words of the slide's Resolution menu"""
    if S.LIVE: return [word for word, q, d in _alive().LEVELS]
    return [STANDARD] + [word for stride, word in getattr(S, 'FINE', FINE)] + ([FINEST_WORD] if getattr(S, 'FINEST', False) else [])


def expected_words(S):
    """every word a reader meets, in the page's order: the title, the heading, the line under it, the fractal buttons,
    the picture's own buttons and words, the steps' lines, the steps' buttons, Play"""
    w = [S.HEADING, S.HEADING, S.UNDER] + (list(S.STATUS[1:]) if S.STATUS else []) + [name for k, name, word in S.FRACTALS]
    if S.CUSTOM: w += [CUSTOM_NAME]
    if S.WAYS: w += [S.WAY_MENU] + [word for way, word in S.WAYS]
    if S.WAY2: w += [S.WAY2_MENU] + [word for n, word in S.WAY2]
    if S.VIEW3D: w += [ZOOM_OUT, ZOOM_IN, RESET3D] + ([SHARPEN] if S.SHARP_K else []) + ([RESOLUTION] + levels(S) if len(levels(S)) > 1 else [])
    if S.CUSTOM: w += [CUSTOM_PREVIEW, CUSTOM_X, CUSTOM_Y, CUSTOM_GO, CUSTOM_BAR]
    if S.VIEW3D: w += [HINT3D, NONE3D]
    if S.LIVE: w += [ZOOM_OUT, ZOOM_IN, RESET3D, RESOLUTION] + levels(S) + [_alive().HINT]
    if getattr(S, 'PICTURE_WORDS', None): w += list(S.PICTURE_WORDS)
    ways = [S.WAY_LINE[way] for way, word in S.WAYS] + ([S.WAY_SAME] if S.WAY_SAME else []) if S.WAYS and S.WAY_LINE else []
    if S.WAY2 and S.WAY2_LINE: ways = [S.WAY2_LINE[n] for n, word in S.WAY2] + ways
    return ' '.join(w + [S.STAGE_LINE[n] for n in S.STAGES] + ways + [S.STAGE_BUTTON[n] for n in S.STAGES] + [S.PLAY])


READS = 'window.fetch(name)'
BAD = ('http:', 'https:', 'ftp:', 'file:', 'url(', '@import', '@font-face', 'localStorage', 'sessionStorage', 'indexedDB', 'document.cookie', 'fetch(',
       'XMLHttpRequest', 'WebSocket', 'sendBeacon', 'EventSource', 'importScripts', 'window.open', '<link', '<iframe', '<object', '<embed', 'eval(')


def check_page(S, path, size, counts, mime):
    """what can be checked without a browser; gives a list of faults (empty when all holds)"""
    faults = []
    with open(path, encoding='utf-8') as fh: text = fh.read()
    p = _Words(); p.feed(text)
    got = re.sub(r'\s+', ' ', ' '.join(s.strip() for s in p.words)).strip()
    if got != expected_words(S): faults.append('the words on the page are not the fixed words: %r' % got[:700])
    for tag, a, v in p.links:
        if not v.startswith('data:image/'): faults.append('<%s %s> points outside: %s' % (tag, a, v))
    m = re.search(r'var SLIDE_DATA = (\{.*?\});\n</script>', text, re.S)
    if not m: faults.append('the frames were not found in the file'); return faults
    D = json.loads(m.group(1).replace('<\\/', '</')); rest = text[:m.start(1)] + text[m.end(1):]
    if S.LIVE:
        A = _alive(); block = '<script id="live-engine">\n%s\n</script>\n' % A.engine()
        if rest.count(block) != 1: faults.append("the page's engine is not the frame page's engine for part A (alive.py)"); return faults
        rest = rest.replace(block, '')
        ml = re.search(r'var SLIDE_LIVE = (\{.*?\});\n', rest)
        if not ml: faults.append('what each frame is set to was not found in the file'); return faults
        L = json.loads(ml.group(1)); rest = rest[:ml.start(1)] + rest[ml.end(1):]
        if sorted(L['set']) != sorted(D['order']): faults.append('there are settings for %s, the slide is of %s' % (sorted(L['set']), sorted(D['order'])))
        if len(L['levels']) != len(levels(S)): faults.append('%d levels, the menu has %d' % (len(L['levels']), len(levels(S))))
        for k in L['set']:
            if len(L['set'][k]) != counts[k] or D['set'][k].get('count') != counts[k]: faults.append('fractal %s: settings of %d frames, the storyboard has %d' % (k, len(L['set'][k]), counts[k]))
            if any(not (0 <= r[0] < len(L['steps'])) for r in L['set'][k]): faults.append('fractal %s: a frame names a step that is not there' % k)
        if page_script('alive.js') not in rest: faults.append("the page's other script is not alive.js without its comments")
    if S.VIEW3D:
        m3 = re.search(r'var SLIDE_SHAPES = (\{.*?\});\n</script>', rest, re.S)
        if not m3: faults.append('the shapes of the picture were not found in the file'); return faults
        D3 = json.loads(m3.group(1)); rest = rest[:m3.start(1)] + rest[m3.end(1):]
        # a slide with ways holds, for the fractals of its WAY_FRACTALS, the shapes of every other way too, as <k>w<way>
        other = {'%dw%d' % (k, w): str(k) for k in S.WAY_FRACTALS for w in pair_ways(S)[1:]} if S.WAYS else {}
        if sorted(D3) != sorted(list(D['order']) + list(other)): faults.append('there are shapes for %s, the slide is of %s' % (sorted(D3), sorted(list(D['order']) + list(other))))
        if S.WAYS and (D.get('ways') != [w for w, word in S.WAYS]): faults.append('the ways are %r in the file' % (D.get('ways'),))
        if (D.get('ways2') or None) != ([n for n, word in S.WAY2] if S.WAY2 else None): faults.append("the second menu's choices are %r in the file" % (D.get('ways2'),))
        if (D.get('custom') or None) != (custom_data(S) if S.CUSTOM else None): faults.append("the reader's own fractal is %r in the file" % (D.get('custom'),))
        if S.CUSTOM and str(custom_k()) in list(D['order']) + list(D3): faults.append("the page holds shapes under the number of the reader's own fractal")
        for k3 in D3:
            k = other.get(k3, k3); blocks = [D3[k3]['block']] + [f['block'] for f in D3[k3].get('fine', [])]
            if any(re.fullmatch(r'[A-Za-z0-9+/]+=*', b) is None for b in blocks): faults.append('fractal %s: something other than base64 in the shapes' % k3); continue
            T3 = shapes_table(blocks[0]); ends = sorted(str(v) for v in set(T3['steps'].values()))
            if sorted(T3['steps']) != sorted(str(n) for n in S.STAGES): faults.append('fractal %s: the shapes have the steps %s' % (k3, sorted(T3['steps'])))
            if k not in counts or len(T3['frames']) != counts[k] or D['set'][k].get('count') != counts[k]: faults.append('fractal %s: the shapes are of %d frames, the timeline of %s' % (k3, len(T3['frames']), counts.get(k))); continue
            most = 1 + len(getattr(S, 'FINE', FINE)) if k3 == k else 1 + len(way_fine(S, int(str(k3).split('w')[1]), int(k)))
            if len(blocks) != most: faults.append('fractal %s: %d kinds of solids, %d expected' % (k3, len(blocks), most))
            for b in blocks[1:]:
                if sorted(shapes_table(b)['at']) != ends: faults.append('fractal %s: finer solids for the frames %s, the steps end on %s' % (k, sorted(shapes_table(b)['at']), ends))
            if k3 != k:
                # the shapes of another way are pared against the first way's (pared): whole again, every piece of
                # them has to be the piece of the shapes kept in the slide's folder
                w = int(str(k3).split('w')[1]); folder = os.path.dirname(path); mine = getattr(S, 'FINE', FINE)
                lows = [D3[k]['block']] + [D3[k]['fine'][i]['block'] if i < len(mine) and i < len(D3[k].get('fine', [])) and mine[i][0] == n else None for i, (n, word) in enumerate(way_fine(S, w, int(k)))]
                kept = [kept_shapes(folder, int(k), way=w)['block']] + [kept_fine(folder, int(k), n, way=w)['block'] for n, word in way_fine(S, w, int(k))]
                # (on a slide with a second menu: against the pair of the same second choice in the first way, which is held whole)
                u = pair_under(S, w); low_id = None if u is None else '%s%s' % (k, way_tag(u))
                if S.WAY2 and w > len(S.WAYS): lows = [D3[low_id]['block'] if low_id in D3 else None]
                if D3[k3].get('under') != (low_id if S.WAY2 else k): faults.append('fractal %s: its shapes do not say which shapes they are pared against' % k3)
                for b, low, whole in zip(blocks, lows, kept):
                    if 'under' not in shapes_table(b):
                        if b != whole: faults.append('fractal %s: shapes that are not pared and not the kept ones' % k3)
                        continue
                    if low is None: faults.append('fractal %s: shapes pared against nothing' % k3); continue
                    T1, D1 = unpared(b, low); raw = zlib.decompress(base64.b64decode(whole)); n = int.from_bytes(raw[:4], 'little')
                    T2 = json.loads(raw[4:4 + n].decode('utf-8')); refs2, P2 = _pieces(T2, raw[4 + n:]); refs1 = _pieces(T1, D1)[0]
                    if len(refs1) != len(refs2) or any(D1[h1[k1]:h1[k1] + len(P2[h2[k2]])] != P2[h2[k2]] for (h1, k1), (h2, k2) in zip(refs1, refs2)):
                        faults.append('fractal %s: pared shapes that are not the kept ones when made whole' % k3)
    # the one thing a page reads: a file beside it that it names itself (cslide_view.js, read: the tool's build puts
    # the shapes of the other ways and the tiles of the finer solids there). Once, in the viewer, and nothing else
    reads = rest.replace(READS, '', 1) if S.VIEW3D else rest
    for bad in BAD:
        if bad in reads: faults.append('found %r in the page outside the frames' % bad)
    if re.search(r'\blab\b', rest, re.I): faults.append('the word "lab" is in the page')
    bare = re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', rest)             # the first picture is written into the page itself
    if '<!--' in bare or '/*' in bare or '//' in bare: faults.append('a comment is in the page (its source holds a sentence that is not one of the fixed words)')
    if '\\' in bare: faults.append('a backslash is in the page outside the frames (a path of a machine?)')
    if page_script() not in rest: faults.append("the page's script is not cslide_script.js without its comments")
    if S.VIEW3D and page_script('cslide_view.js') not in rest: faults.append("the page's other script is not cslide_view.js without its comments")
    if D.get('still') != list(S.STILL): faults.append('the buttons that show one frame are %r in the file, %r expected' % (D.get('still'), list(S.STILL)))
    for k in D['order']:
        if [s['n'] for s in D['set'][k]['stages']] != list(S.STAGES) or len(D['set'][k]['hold']) != len(S.STAGES):
            faults.append('fractal %s: the steps or their holds are not the ones expected' % k)
        if S.VIEW3D or S.LIVE: continue
        fr = D['set'][k]['frames']
        if any(re.fullmatch(r'[A-Za-z0-9+/]+=*', b) is None for b in fr): faults.append('something other than base64 among the frames')
        if len(fr) != counts[k]: faults.append('fractal %s: %d frames in the file, %d in the timeline' % (k, len(fr), counts[k]))
        for i, b in enumerate(fr):
            try:
                im = Image.open(io.BytesIO(base64.b64decode(b))); im.load()
                if im.size != tuple(size): faults.append('fractal %s frame %d is %s' % (k, i, im.size))
                if Image.MIME.get(im.format) != mime: faults.append('fractal %s frame %d is %s' % (k, i, im.format))
            except Exception as e:
                faults.append('fractal %s frame %d does not open: %s' % (k, i, e))
    return faults


def make_space_page(folder):
    """<NAME>-slide.html of a slide whose picture is its shapes in space: from its timelines, its shapes and its
    finer solids (all kept in its folder). -> 0, or 1 when the page has faults"""
    S = words(folder); TL = [load_timeline(S, folder, k, pictures=False) for k, name, word in S.FRACTALS]; size = TL[0]['size']
    fine = getattr(S, 'FINE', FINE)
    D = {'order': [str(T['k']) for T in TL], 'size': list(size), 'still': list(S.STILL),
         'set': {str(T['k']): {'fps': T['fps'], 'stages': T['stages'], 'hold': [T['hold'][n] for n in S.STAGES], 'count': len(T['names'])} for T in TL}}
    every = {str(k): dict(kept_shapes(folder, k), fine=[kept_fine(folder, k, stride) for stride, word in fine]) for k, name, word in S.FRACTALS}
    if S.CUSTOM: D['custom'] = custom_data(S)
    if not S.AUTOPLAY: D['rest'] = 1
    if S.WAYS:
        D['ways'] = [w for w, word in S.WAYS]
        if S.WAY2: D['ways2'] = [n for n, word in S.WAY2]
        for k in S.WAY_FRACTALS:
            for w in pair_ways(S)[1:]:
                if S.WAY2 and w > len(S.WAYS):
                    # a slide with a second menu: a pair's shapes are pared against those of the same second choice in
                    # the first way, which are held whole, and have no finer solids. (The pairs of the second menu's
                    # first choice are held as the ways of a slide without one: below.)
                    u = pair_under(S, w); mine = kept_shapes(folder, k, way=w)['block']
                    every['%dw%d' % (k, w)] = {'block': mine, 'fine': []} if u is None else {'block': pared(mine, kept_shapes(folder, k, way=u)['block']), 'under': '%d%s' % (k, way_tag(u)), 'fine': []}
                    continue
                # (pared against the first way's shapes of the same fractal: what is the same in both is held once)
                # (its finer solids against the first way's of the same choice of the Resolution menu, if those are from the same places)
                low = every[str(k)]; lows = [f['block'] if i < len(fine) and fine[i][0] == stride else None for i, (stride, word2) in enumerate(way_fine(S, w, k)) for f in low['fine'][i:i + 1]]
                mine = [kept_fine(folder, k, stride, way=w)['block'] for stride, word2 in way_fine(S, w, k)]; lows += [None] * (len(mine) - len(lows))
                every['%dw%d' % (k, w)] = {'block': pared(kept_shapes(folder, k, way=w)['block'], low['block']), 'under': str(k),
                                           'fine': [{'block': pared(b, under) if under else b} for b, under in zip(mine, lows)]}
    F = _module(folder, 'frames')
    if hasattr(F, 'lines'):
        # lines of the slide's own for a fractal and a choice of its menu, each as (its first words with their mark, the rest)
        # (a line that frames.lines gives as a pair is parted as given)
        D['lines'] = {}
        for k, name, word in S.FRACTALS:
            for w in [1] + (pair_ways(S)[1:] if S.WAYS and k in S.WAY_FRACTALS else []):
                own = {str(n): (list(t) if isinstance(t, (tuple, list)) else [t[:len(first_words(t)) + 1], t[len(first_words(t)) + 1:]]) for n, t in (F.lines(k, w) or {}).items()}
                if own: D['lines']['%d%s' % (k, way_tag(w))] = own
    shapes3 = json.dumps(every, separators=(',', ':'))
    source = '<script>\nvar SLIDE_SHAPES = %s;\n</script>\n<script>\n%s\n</script>\n' % (shapes3, page_script('cslide_view.js'))
    sharp_line = '\n<p id="fine3d" class="fine" role="status" data-busy="%s" data-done="%s" data-fail="%s" hidden></p>' % tuple(html.escape(t, quote=True) for t in (SHARP_BUSY, SHARP_DONE, SHARP_FAIL)) if S.SHARP_K else ''
    page = page_html(S, D, SPACE.replace('@HINT@', html.escape(HINT3D)).replace('@NONE@', html.escape(NONE3D)).replace('@SHARP@', sharp_line),
                     view_row(levels(S), getattr(S, 'OPENS_WITH', None), (S.FOLDER, S.SHARP_K) if S.SHARP_K else None), source)
    path = os.path.join(folder, S.NAME + '-slide.html')
    with open(path, 'w', encoding='utf-8', newline='\n') as fh: fh.write(page)
    faults = check_page(S, path, size, {str(T['k']): len(T['names']) for T in TL}, None)
    print(S.NAME + '-slide.html  %.2f MB: the shapes of %d frames (%s), the solids as %s' % (
        os.path.getsize(path) / 1048576.0, sum(len(T['names']) for T in TL), ', '.join('%s %d' % (name, len(T['names'])) for (k, name, word), T in zip(S.FRACTALS, TL)),
        ', '.join(levels(S))), flush=True)
    if faults:
        print('FAULTS in the page:'); [print('  ' + f) for f in faults]; return 1
    print('checked: the fixed words and no others; nothing points outside; the shapes are of every frame, the finer solids of every step\'s end', flush=True)
    return 0


def make_live_page(folder):
    """<NAME>-slide.html of a slide of part A: the frame page's engine draws its picture live (alive.py). Nothing is
    drawn or kept for it: the page is made from the slide's words and its storyboard. -> 0, or 1 when the page has faults"""
    A = _alive(); S = words(folder); F = _module(folder, 'frames'); board = F.BOARD
    if tuple(board.steps) != tuple(S.STAGES): raise SystemExit('%s: frames.py has the steps %s, slide_common.py %s' % (folder, board.steps, tuple(S.STAGES)))
    stages = [{'n': n, 'first': a, 'last': b} for n, a, b in board.stages]
    D = {'order': [str(k) for k, name, word in S.FRACTALS], 'size': list(A.SIZE), 'still': list(S.STILL),
         'set': {str(k): {'fps': getattr(S, 'FPS', FPS), 'stages': stages, 'hold': [int(S.HOLD_MS[n]) for n in S.STAGES], 'count': board.n} for k, name, word in S.FRACTALS}}
    source = A.source(S, F) + '<script>\n%s\n</script>\n' % page_script('alive.js')
    page = page_html(S, D, A.picture(), view_row(levels(S)), source)
    path = os.path.join(folder, S.NAME + '-slide.html')
    with open(path, 'w', encoding='utf-8', newline='\n') as fh: fh.write(page)
    faults = check_page(S, path, A.SIZE, {str(k): board.n for k, name, word in S.FRACTALS}, None)
    print(S.NAME + '-slide.html  %.2f MB: drawn live by the engine of the frame page, %d frames (%s), at %s' % (
        os.path.getsize(path) / 1048576.0, board.n * len(S.FRACTALS), ', '.join(name for k, name, word in S.FRACTALS), ', '.join(levels(S))), flush=True)
    if faults:
        print('FAULTS in the page:'); [print('  ' + f) for f in faults]; return 1
    print('checked: the fixed words and no others; nothing points outside; the engine is the frame page\'s; every frame has its setting', flush=True)
    return 0


def make_page(folder, budget_mb=BUDGET_MB, quality=None):
    """<NAME>-slide.html in the slide's folder, from its frames and timelines. Without a quality the highest is taken
    that keeps the file under the budget, judged on every fourth frame first. -> 0, or 1 when the page has faults"""
    S = words(folder)
    if S.LIVE: return make_live_page(folder)
    if S.VIEW3D: return make_space_page(folder)
    fmt = 'webp'; mime = 'image/webp'; budget = float(budget_mb) * 1024 * 1024
    TL = [load_timeline(S, folder, k) for k, name, word in S.FRACTALS]; size = TL[0]['size']
    ims = [[Image.open(p).convert('RGB') for p in T['paths']] for T in TL]; total = sum(len(a) for a in ims)

    def build(q):
        D = {'order': [str(T['k']) for T in TL], 'size': list(size), 'still': list(S.STILL), 'set': {}}
        for T, a in zip(TL, ims):
            D['set'][str(T['k'])] = {'mime': mime, 'fps': T['fps'], 'stages': T['stages'], 'hold': [T['hold'][n] for n in S.STAGES],
                                     'frames': [base64.b64encode(_encode(im, fmt, q)).decode('ascii') for im in a]}
        first = 'data:%s;base64,%s' % (mime, D['set'][D['order'][0]]['frames'][TL[0]['stages'][0]['last']])
        return page_html(S, D, PICTURES.replace('@FIRST@', first))

    if quality is not None: tries = [int(quality)]
    else:
        sample = [im for a in ims for im in a[::4]]; fixed = 60000; start = len(QUALITIES) - 1
        for j, q in enumerate(QUALITIES):
            est = sum(len(_encode(im, fmt, q)) for im in sample) * (total / float(len(sample))) * 4 / 3.0 + fixed
            if est <= 0.96 * budget: start = j; break
        tries = list(QUALITIES[start:])
    path = os.path.join(folder, S.NAME + '-slide.html'); q_used = None
    for q in tries:
        page = build(q); raw = page.encode('utf-8'); q_used = q
        if len(raw) <= budget or q == tries[-1]: break
    with open(path, 'w', encoding='utf-8', newline='\n') as fh: fh.write(page)
    faults = check_page(S, path, size, {str(T['k']): len(T['paths']) for T in TL}, mime)
    print(S.NAME + '-slide.html  %.2f MB;  %d frames of %d x %d as WebP at quality %d  (%s)' % (
        os.path.getsize(path) / 1048576.0, total, size[0], size[1], q_used, ', '.join('%s %d' % (name, len(T['paths'])) for (k, name, word), T in zip(S.FRACTALS, TL))), flush=True)
    if os.path.getsize(path) > budget: print('OVER the aim of %.1f MB' % budget_mb, flush=True)
    if faults:
        print('FAULTS in the page:'); [print('  ' + f) for f in faults]; return 1
    print('checked: the fixed words and no others; nothing points outside; every frame inside opens at %d x %d' % (size[0], size[1]), flush=True)
    return 0


# ============================================================================================== one look in a headless browser
STATE = """
var on = document.querySelectorAll('#lines p.on'), sb = document.querySelectorAll('#stages button[aria-pressed="true"]'),
    fb = document.querySelectorAll('#fractals button[aria-pressed="true"]'), c = document.getElementById('pic') || document.getElementById('pic3d') || document.getElementById('yb'), sum = 0, d, i;
try { d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (i = 0; i < d.length; i += 61) { sum = (sum * 31 + d[i]) % 1000000007; } } catch (e) { sum = -1; }
return JSON.stringify({ lines: on.length, n: on.length ? on[0].getAttribute('data-n') : null,
  button: sb.length === 1 ? sb[0].getAttribute('data-n') : '?' + sb.length, fractal: fb.length === 1 ? fb[0].getAttribute('data-k') : '?' + fb.length, picture: sum });
"""
FITS = """
var w = document.documentElement.clientWidth, worst = 0, what = '', els = document.querySelectorAll('h1, p.under, button, canvas, .picture, #lines p, main'), i, b;
for (i = 0; i < els.length; i++) { b = els[i].getBoundingClientRect(); if (b.width > 0 && b.right > worst) { worst = b.right; what = els[i].tagName + ' ' + (els[i].innerText || '').slice(0, 30); }
  if (b.width > 0 && b.left < 0) { worst = 99999; what = 'left of the screen: ' + els[i].tagName; } }
var bs = document.querySelectorAll('button'), over = 0, j, a, c;
for (i = 0; i < bs.length; i++) { a = bs[i].getBoundingClientRect(); if (bs[i].scrollWidth > bs[i].clientWidth + 1) { over++; }
  for (j = i + 1; j < bs.length; j++) { c = bs[j].getBoundingClientRect(); if (a.left < c.right - 1 && c.left < a.right - 1 && a.top < c.bottom - 1 && c.top < a.bottom - 1) { over++; } } }
var ln = document.getElementById('lines').getBoundingClientRect(), st = document.getElementById('stages').getBoundingClientRect();
return JSON.stringify({ screen: w, page: document.documentElement.scrollWidth, furthest_right: Math.round(worst), by: what, buttons_on_each_other_or_cut: over,
  lines_end_above_buttons: ln.bottom <= st.top + 1, page_high: document.documentElement.scrollHeight });
"""


def look(folder, sizes=((1100, 1000), (380, 800))):
    """Opens the slide's built page (and no other address) in a headless browser with the project's own helper
    (tools\\shot.py, read and not changed). Lets the opening play run to its end, then presses every fractal button
    and every step button, and photographs the page on the way. -> True when everything holds"""
    sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
    import shot
    S = words(folder); page_path = os.path.join(folder, S.NAME + '-slide.html'); looks = os.path.join(folder, 'looks'); os.makedirs(looks, exist_ok=True)
    TL = {k: load_timeline(S, folder, k, pictures=not S.VIEW3D) for k, name, word in S.FRACTALS}; good = True
    def play_ms(T): return sum((s['last'] - s['first']) * 1000.0 / T['fps'] + T['hold'][s['n']] for s in T['stages'])
    last = S.STAGES[-1]
    for w, h in sizes:
        lines = []
        def say(s):
            print(s, flush=True); lines.append(s)
        def state(page): return json.loads(page.js(STATE))
        def press(page, sel): page.js("document.querySelector(%s).click(); return 1;" % json.dumps(sel))
        say('the page at %d x %d' % (w, h)); t0 = time.time(); ok = []
        with shot.open_page(shot.file_url(os.path.abspath(page_path)), size=(w, h), theme='light') as page:
            page.wait("document.readyState === 'complete'", timeout=90)
            fit = json.loads(page.js(FITS)); say('  ' + json.dumps(fit))
            began = page.wait("(function () { var c = document.getElementById('pic') || document.getElementById('pic3d') || document.getElementById('yb'), d = c.getContext('2d').getImageData(c.width >> 1, c.height >> 1, 1, 1).data; return d[3] > 0; }())", timeout=90)
            say('  the first frame is drawn %.1f s after the page was opened%s' % (time.time() - t0, '' if began else ' (NOT SEEN within 90 s)'))
            k0 = S.FRACTALS[0][0]; s0 = state(page); page.shot(os.path.join(looks, 'page_%d_open.png' % w))
            ok.append(('at the opening the line and the button of step 0 show, the first fractal button is the pressed one', s0['n'] == '0' and s0['button'] == '0' and s0['fractal'] == str(k0)))
            seen = [s0]; t_end = time.time() + play_ms(TL[k0]) / 1000.0 + 2.0
            while time.time() < t_end:
                time.sleep(0.5); s = state(page)
                if s['n'] != seen[-1]['n']: seen.append(s)
            ok.append(('the opening play goes by itself through every step, in order (%s)' % ' '.join(s['n'] for s in seen), [s['n'] for s in seen] == [str(n) for n in S.STAGES]))
            e0 = state(page); time.sleep(2.5); e1 = state(page)
            ok.append(('it stays on the end of the last step and does not begin anew', e0['n'] == str(last) and e1['n'] == str(last) and e0['picture'] == e1['picture']))
            page.shot(os.path.join(looks, 'page_%d_end_%d.png' % (w, k0)))
            pics = {}
            for k, name, word in S.FRACTALS:
                b4 = state(page); press(page, '#fractals button[data-k="%d"]' % k); time.sleep(1.2); s = state(page)
                ok.append(('the button %s shows that fractal on the step that showed (%s)' % (name, b4['n']), s['fractal'] == str(k) and s['n'] == b4['n']))
                for n in S.STAGES:
                    press(page, '#stages button[data-n="%d"]' % n)
                    T = TL[k]; st = T['stages'][n]; time.sleep(0.6 if n in S.STILL else (st['last'] - st['first']) / T['fps'] + 1.0)
                    s = state(page); pics[(k, n)] = s
                    ok.append(('%s, the button of step %d: its line, its button, one line' % (name, n), s['n'] == str(n) and s['button'] == str(n) and s['fractal'] == str(k) and s['lines'] == 1))
                    page.shot(os.path.join(looks, 'page_%d_%s_step%d.png' % (w, word, n)))
            # a slide may say that two steps of a fractal end on the same picture (SAME_END in its slide_common.py):
            # then exactly those have to, and no others
            said = {(k, min(a, b), max(a, b)) for k, pairs in getattr(S, 'SAME_END', {}).items() for a, b in pairs}; keys = sorted(pics)
            seen = {(x[0], x[1], y[1]) if x[0] == y[0] else (x, y) for i, x in enumerate(keys) for y in keys[i + 1:] if pics[x]['picture'] == pics[y]['picture']}
            ok.append(('every step of every fractal ends on another picture' + ('' if not said else ', but for those the slide says end alike (%s)'
                       % ', '.join('fractal %d: steps %d and %d' % t for t in sorted(said)))
                       + ('' if seen == said else ' [alike: %s]' % ', '.join(str(t) for t in sorted(seen, key=str))), seen == said))
            press(page, '#play'); time.sleep(0.5); p0 = state(page)
            ok.append(('Play at the very end begins anew at step 0', p0['n'] == '0'))
            if len(S.STAGES) > 2:
                # Play after a step: on with the next one; a press while it plays is a pause, the next press goes on
                def word(): return page.js("return document.getElementById('play').textContent;")
                def bar(): return page.js("var b = document.querySelector('#stages button[data-p]'); return b ? b.getAttribute('data-n') + ' ' + b.getAttribute('data-p') : '';")
                T = TL[S.FRACTALS[-1][0]]; n1 = S.STAGES[1]; st = T['stages'][n1]
                press(page, '#stages button[data-n="%d"]' % n1); time.sleep((st['last'] - st['first']) / T['fps'] + 1.0); r0 = state(page); w0 = word()
                press(page, '#play'); time.sleep(0.7); r1 = state(page); w1 = word(); b1 = bar()
                ok.append(('Play after step %d goes on with step %d, and the button says %s' % (n1, S.STAGES[2], PAUSE), r0['n'] == str(n1) and r1['n'] == str(S.STAGES[2]) and w0 == S.PLAY and w1 == PAUSE))
                ok.append(('the button of the step that plays says how far it is (%s)' % b1, b1.startswith('%d ' % S.STAGES[2]) and 0.0 < float(b1.split()[1]) < 1.0))
                press(page, '#play'); time.sleep(0.3); a = state(page); time.sleep(1.0); b = state(page); w2 = word(); b2 = bar()
                ok.append(('a press while it plays is a pause', a['picture'] == b['picture'] and a['n'] == b['n'] and w2 == S.PLAY))
                press(page, '#play'); time.sleep(1.2); c = state(page)
                # (a short step is over by then and the slide rests on its last picture for a while: the picture is the same, the step's bar has gone on)
                ok.append(('and the next press goes on from there', (c['picture'] != b['picture'] or bar() != b2) and word() == PAUSE))
                press(page, '#play')
            fit2 = json.loads(page.js(FITS)); problems = list(page.problems)
        ok.append(('nothing reaches beyond the screen\'s width (%d): the page is %d wide; no button lies on another or cuts its word; the lines end above the step buttons' % (fit['screen'], fit['page']),
                   all(f['page'] <= f['screen'] and f['furthest_right'] <= f['screen'] and f['buttons_on_each_other_or_cut'] == 0 and f['lines_end_above_buttons'] for f in (fit, fit2))))
        ok.append(('the browser logged no problem', not problems))
        for what, g in ok: say('  %s  %s' % ('holds' if g else 'FAILS', what))
        for p in problems: say('  PROBLEM: %s' % p)
        say('  %d hold, %d fail; took %.0f s' % (sum(1 for _, g in ok if g), sum(1 for _, g in ok if not g), time.time() - t0))
        with open(os.path.join(looks, 'page_look_%d.txt' % w), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
        good = good and all(g for _, g in ok)
    return good


# ====================================================================================================== text for the pictures
_FONTS = {False: ('segoeui.ttf', 'arial.ttf', 'DejaVuSans.ttf', 'LiberationSans-Regular.ttf'),
          True: ('segoeuib.ttf', 'arialbd.ttf', 'DejaVuSans-Bold.ttf', 'LiberationSans-Bold.ttf')}
_fcache = {}


def font(px, bold=False):
    key = (int(px), bool(bold))
    if key not in _fcache:
        f = None
        for name in _FONTS[bool(bold)]:
            try: f = ImageFont.truetype(name, int(px)); break
            except Exception: pass
        if f is None:
            try: f = ImageFont.load_default(int(px))
            except Exception: f = ImageFont.load_default()
        _fcache[key] = f
    return _fcache[key]


# ==================================================================================================================== the run
def main(argv):
    valued = ('--only', '--procs', '--budget', '--quality', '--way', '--tiles'); known = ('--keep-frames', '--look', '--page', '--shapes', '--pictures', '--fine', '--sides')
    pos = []; opts = {}; flags = set(); i = 0
    while i < len(argv):
        a = argv[i]
        if a in valued:
            if i + 1 >= len(argv): raise SystemExit('%s needs a value' % a)
            opts[a] = argv[i + 1]; i += 2; continue
        if a.startswith('--'):
            if a not in known: raise SystemExit('unknown switch %s (known here: %s)' % (a, ', '.join(valued + known)))
            flags.add(a)
        else: pos.append(a)
        i += 1
    if not pos: raise SystemExit(__doc__)
    folder = os.path.join(HERE, pos[0]) if not os.path.isabs(pos[0]) else pos[0]
    if not os.path.isfile(os.path.join(folder, 'frames.py')): raise SystemExit('no slide in %s' % folder)
    if '--sides' in flags: make_sides(folder); return 0
    if '--tiles' in opts:
        # the tiles of the finer solids, from the grid named (TILE_GRIDS): said before anything of the fractals is read
        if int(opts['--tiles']) not in dict(TILE_GRIDS): raise SystemExit('--tiles: the grids are %s' % ', '.join(str(g) for g, fine in TILE_GRIDS))
        os.environ['SLIDES_GRID'] = str(int(opts['--tiles']))
    import base as B
    ks = [int(a) for a in pos[1:]]; t0 = time.time(); S = words(folder)
    for k in ks:
        if k not in B.K_ALL: raise SystemExit('fractals are %s' % (B.K_ALL,))
    procs = int(opts.get('--procs', PROCS))
    only = sorted(set(int(x) for x in opts['--only'].split(',') if x.strip() != '')) if '--only' in opts else None
    every = ks or [k for k, name, word in S.FRACTALS]; way = int(opts.get('--way', 1))
    if way != 1:
        # another way of standing a bulb upright: only its shapes, for the fractals on which the ways differ
        if not S.WAYS or way not in pair_ways(S): raise SystemExit('%s has no way %d' % (pos[0], way))
        every = [k for k in every if k in S.WAY_FRACTALS]
    if '--tiles' in opts:
        if not S.VIEW3D or S.LIVE: raise SystemExit('%s has no solids to cut into tiles' % pos[0])
        jobs = [(folder, k, way) for k in every]
        if len(jobs) == 1 or procs <= 1: [make_tiles(j) for j in jobs]
        else:
            # (not multiprocessing's Pool: when one of its processes is ended from outside, for lack of memory, it waits for ever)
            from concurrent.futures import ProcessPoolExecutor
            with ProcessPoolExecutor(min(len(jobs), procs)) as pool: said = [s for s in pool.map(_tiles_job, jobs) if s]
            if said: raise SystemExit('\n'.join(said))
        print('everything took %d min %02d s' % (int(time.time() - t0) // 60, int(time.time() - t0) % 60), flush=True)
        return 0
    if '--keep-frames' in flags or '--page' in flags or S.LIVE: pass
    elif not S.VIEW3D: make_frames(folder, every, only, procs)
    else:
        # a slide whose picture is its shapes in space: no picture is drawn, unless asked for (to look at the drawing code's own pictures)
        if '--pictures' in flags or only is not None: make_frames(folder, every, only, procs, way)
        if only is None: make_shapes(folder, every, '--fine' in flags, procs, way)
    bad = 0
    if only is None and not ks and way == 1:
        bad = make_page(folder, float(opts.get('--budget', getattr(S, 'BUDGET_MB', BUDGET_MB))), int(opts['--quality']) if '--quality' in opts else None)
        if '--look' in flags and not bad: bad = 0 if look(folder) else 1
    print('everything took %d min %02d s' % (int(time.time() - t0) // 60, int(time.time() - t0) % 60), flush=True)
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
