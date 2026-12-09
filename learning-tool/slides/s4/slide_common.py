# -*- coding: utf-8 -*-
"""slide_common.py : what make_page.py, make_gif.py and make_sheet.py share.

  the slide's fixed words (HEADING, UNDER, STAGE_LINE, STAGE_SHORT, STAGE_BUTTON, SLIDER_WORD, PLAY, FRACTALS)
  NAME                      the beginning of the results' names: NAME-slide.html, NAME-<fractal>.gif, NAME-sheet.png
  STAGES                    the numbers of the four parts: 0 the opening picture, 1 and 2 the two steps that play,
                            3 the slider's part (its frames are the slider's positions, in their order)
  STILL                     the parts whose button shows one frame and plays nothing (part 0, and the slider's part:
                            its button shows the frame of the slider's present position)
  SLIDER_PART               the number of the slider's part
  RUN_MS                    how long each position stays when the slider moves by itself (six positions a second)
  HOLD_MS                   how long the last frame of each part stays when a timeline does not say it
  first_words(line)         -> the line's beginning up to its first mark (the bold beginning, without the mark)
  line_parts(n)             -> (the bold beginning of part n's line with its mark, the rest of the line)
  parse_args(argv)          -> (frames folder, folder for the results, set of flags, dict of options)
  page_script()             -> page_script.js as it goes into the page (its comments left out)
  load_timeline(folder, k)  -> the timeline of fractal k with the full paths of its frames, checked
  slider_run(T)             -> the positions the slider goes through by itself: 0 up to the highest, back down to its rest
  schedule(T)               -> [(frame index, part, milliseconds)] of one play: parts 0 to 2 with their holds, then
                               the slider's run, and the hold of part 3 on the position it rests at
  rest_frame(T)             -> the index of the frame of the position the slider rests at
  font(px, bold), wrap_rich(...), draw_rich(...)   text for the pictures

Where the frames are looked for
  <folder>\\<k>\\f_000.png ... and the timeline in <folder>\\timeline_<k>.json or, if it is not there, one folder up
  (the real frames: frames\\<k>\\ beside this file and timeline_<k>.json beside this file).
Where the results go
  beside this file when the frames are the folder frames\\ beside it; for any other frames folder into that folder,
  unless --out names one. So a run on stand-in frames never overwrites the results made from the real frames.
The size of the frames is the timeline's; nothing here takes a size for granted.
"""
import os, sys, json, re
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_FRAMES = os.path.join(HERE, 'frames')

NAME = 'stay-or-fly-off'
HEADING = 'Which points are in the 3D shape: every point of the circle has to stay'
UNDER = 'Iterate again and again, as for the flat fractal. A point of the circle that starts in the flat fractal stays for ever; one that starts outside flies off. If any flies off, the point in space is discarded: it is not in the 3D shape.'
STAGE_LINE = {
    0: 'A point in space with its sphere and its circle, as on the slide before.',
    1: '1. A low point: iterate its circle again and again. Every point of the circle starts in the flat fractal, so every one stays, however often we iterate. The point is kept: it is in the 3D shape.',
    2: '2. A higher point: its circle is bigger, and part of it starts outside the flat fractal (red). Those points fly off, the nearer to the edge the later. If any point flies off, the point is discarded.',
    3: '3. Slide the height yourself: the point is kept as long as its whole circle lies in the flat fractal, up to the height at which the circle touches the edge.',
}
STAGE_BUTTON = {0: 'A point', 1: '1 All stay', 2: '2 Some fly off', 3: '3 Your height'}
SLIDER_WORD = 'height of the point'
PLAY = 'Play'
FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3)
SLIDER_PART = 3                              # the part whose frames are the slider's positions
STILL = (0, SLIDER_PART)                     # a press on such a button shows one frame and plays nothing
RUN_MS = 1000.0 / 6.0                        # the slider moving by itself: six positions a second
HOLD_MS = {0: 2000, 1: 3000, 2: 3000, 3: 5000}     # how long the last frame of each part stays, in milliseconds
MARKS = '.,:;!?'


def first_words(line):
    """the line's beginning up to its first mark, the mark left out: '1. Drop the point straight down'.
    The step's number with its full stop ('1. ') at the very beginning is passed over: its stop is not the mark meant."""
    m = re.match(r'\d+\. ', line); i = m.end() if m else 0
    while i < len(line) and line[i] not in MARKS: i += 1
    if i >= len(line): raise SystemExit('no mark in the line %r' % line)
    return line[:i]


STAGE_SHORT = {n: first_words(STAGE_LINE[n]) for n in STAGES}     # the bold beginning of each line
INK = (31, 35, 40)
PAPER = (255, 255, 255)

assert set(STAGE_LINE) == set(STAGE_SHORT) == set(STAGE_BUTTON) == set(HOLD_MS) == set(STAGES)
for _n in STAGES:                           # the short form is the line's own beginning: checked, not assumed
    assert STAGE_LINE[_n].startswith(STAGE_SHORT[_n]), _n


def line_parts(n):
    """the part's line as (its first words with the mark that ends them, the rest): '3. What happens:' + ' the flat fractal, ...'"""
    full = STAGE_LINE[n]; cut = len(STAGE_SHORT[n]) + 1
    return full[:cut], full[cut:]


def parse_args(argv, valued=('--out', '--only', '--quality', '--format', '--budget', '--cell', '--dither'), known=None):
    """valued: the switches that take a value. known: the switches without a value that the script knows; with it
    given, any other switch stops the script (a slip in a switch must not be taken for "no switch")."""
    flags = set(); opts = {}; pos = []; i = 0
    while i < len(argv):
        a = argv[i]
        if a in valued:
            if i + 1 >= len(argv): raise SystemExit('%s needs a value' % a)
            opts[a] = argv[i + 1]; i += 2; continue
        if a.startswith('--'):
            if known is not None and a not in known:
                raise SystemExit('unknown switch %s (known here: %s)' % (a, ', '.join(sorted(set(valued) | set(known))) or 'none'))
            flags.add(a)
        else: pos.append(a)
        i += 1
    frames = os.path.abspath(pos[0]) if pos else DEFAULT_FRAMES
    same = os.path.normcase(os.path.normpath(frames)) == os.path.normcase(os.path.normpath(DEFAULT_FRAMES))
    out = os.path.abspath(opts['--out']) if '--out' in opts else (HERE if same else frames)
    os.makedirs(out, exist_ok=True)
    return frames, out, flags, opts


def load_timeline(frames_dir, k):
    cands = [os.path.join(frames_dir, 'timeline_%d.json' % k), os.path.join(os.path.dirname(os.path.normpath(frames_dir)), 'timeline_%d.json' % k)]
    path = next((p for p in cands if os.path.isfile(p)), None)
    if path is None: raise SystemExit('no timeline_%d.json in %s nor in the folder above it' % (k, frames_dir))
    with open(path, encoding='utf-8') as fh: J = json.load(fh)
    names = list(J['frames'])
    if not names: raise SystemExit('%s lists no frames' % path)
    paths = [os.path.join(frames_dir, str(k), n) for n in names]
    gone = [p for p in paths if not os.path.isfile(p)]
    if gone: raise SystemExit('%d of %d frames of fractal %d are not there, the first: %s' % (len(gone), len(paths), k, gone[0]))
    stages = sorted(({'n': int(s['n']), 'first': int(s['first']), 'last': int(s['last'])} for s in J['stages']), key=lambda s: s['n'])
    if [s['n'] for s in stages] != list(STAGES):
        raise SystemExit('%s: the parts must be %s; found %s' % (path, ', '.join(str(n) for n in STAGES), [s['n'] for s in stages]))
    at = 0
    for s in stages:
        if s['first'] != at or s['last'] < s['first'] or s['last'] >= len(names):
            raise SystemExit('%s: part %d runs from %d to %d; expected it to begin at %d and end before %d' % (path, s['n'], s['first'], s['last'], at, len(names)))
        at = s['last'] + 1
    if at != len(names): raise SystemExit('%s: %d frames listed, the parts cover %d' % (path, len(names), at))
    hold = {int(a): int(b) for a, b in (J.get('hold_ms') or {}).items()}
    for n in STAGES: hold.setdefault(n, HOLD_MS[n])
    fps = float(J.get('fps', 12))
    if not (1 <= fps <= 60): raise SystemExit('%s: fps %s' % (path, fps))
    size = tuple(int(v) for v in J.get('size', Image.open(paths[0]).size))
    if 'slider' not in J: raise SystemExit('%s says nothing about the slider' % path)
    sl = {key: int(J['slider'][key]) for key in ('first', 'count', 'rest')}; sp = stages[SLIDER_PART]
    if sl['first'] != sp['first'] or sl['count'] != sp['last'] - sp['first'] + 1 or not (0 <= sl['rest'] < sl['count']):
        raise SystemExit('%s: the slider (%r) does not fit part %d, which runs from %d to %d' % (path, sl, SLIDER_PART, sp['first'], sp['last']))
    return {'k': k, 'file': path, 'size': size, 'fps': fps, 'names': names, 'paths': paths, 'stages': stages, 'hold': hold, 'slider': sl}


def stage_of(T, i):
    for s in T['stages']:
        if s['first'] <= i <= s['last']: return s['n']
    raise ValueError(i)


def slider_run(T):
    """the positions the slider goes through when it moves by itself: from 0 up to the highest and back down to the
    position it rests at"""
    sl = T['slider']; return list(range(sl['count'])) + list(range(sl['count'] - 2, sl['rest'] - 1, -1))


def rest_frame(T):
    """the index of the frame of the position the slider rests at"""
    return T['slider']['first'] + T['slider']['rest']


def schedule(T):
    """one play: the parts before the slider's, every frame for one beat of the fps and the last frame of a part for
    its hold; then the slider's run, every position for RUN_MS (two beats at 12 frames a second), and the position
    it rests at for the hold of the slider's part"""
    beat = 1000.0 / T['fps']; out = []
    for s in T['stages']:
        if s['n'] == SLIDER_PART: continue
        for i in range(s['first'], s['last'] + 1):
            out.append((i, s['n'], float(T['hold'][s['n']]) if i == s['last'] else beat))
    run = slider_run(T)
    for a, j in enumerate(run):
        out.append((T['slider']['first'] + j, SLIDER_PART, float(T['hold'][SLIDER_PART]) if a == len(run) - 1 else RUN_MS))
    return out


def open_frame(path, size=None):
    im = Image.open(path).convert('RGB')
    if size is not None and im.size != tuple(size): im = im.resize(tuple(size), Image.LANCZOS)
    return im


_FONTS = {False: ('segoeui.ttf', 'arial.ttf', 'DejaVuSans.ttf', 'LiberationSans-Regular.ttf'),
          True: ('segoeuib.ttf', 'arialbd.ttf', 'DejaVuSans-Bold.ttf', 'LiberationSans-Bold.ttf')}
_cache = {}


def font(px, bold=False):
    key = (int(px), bool(bold))
    if key not in _cache:
        f = None
        for name in _FONTS[bool(bold)]:
            try: f = ImageFont.truetype(name, int(px)); break
            except Exception: pass
        if f is None:
            try: f = ImageFont.load_default(int(px))
            except Exception: f = ImageFont.load_default()
        _cache[key] = f
    return _cache[key]


def wrap_rich(parts, width):
    """parts: [(text, font)] that follow each other on a line. Broken at spaces so that no line is wider than width.
    Gives the lines, each a list of (word, font, x) with x from the line's left end."""
    words = []
    for text, f in parts:
        for w in text.split(' '):
            if w != '': words.append((w, f))
    lines = []; cur = []; x = 0.0
    for w, f in words:
        gap = f.getlength(' ') if cur else 0.0; wl = f.getlength(w)
        if cur and x + gap + wl > width:
            lines.append(cur); cur = []; x = 0.0; gap = 0.0
        cur.append((w, f, x + gap)); x = x + gap + wl
    if cur: lines.append(cur)
    return lines


def line_width(line):
    w, f, x = line[-1]; return x + f.getlength(w)


def draw_rich(dr, lines, x, y, line_h, ink=INK, centre_in=None):
    """draws the lines of wrap_rich from (x, y) down, line_h apart; with centre_in = a width every line is centred in it"""
    for j, line in enumerate(lines):
        off = (centre_in - line_width(line)) / 2.0 if centre_in is not None else 0.0
        for w, f, wx in line:
            dr.text((x + off + wx, y + j * line_h), w, fill=ink, font=f)


def mb(path):
    return os.path.getsize(path) / (1024.0 * 1024.0)


def page_script():
    """page_script.js as it goes into the page: without its comments (the page holds no sentence but the slide's own
    words, also in its source). A comment begins at // outside a string and ends with its line; a line that was
    only a comment is left out."""
    with open(os.path.join(HERE, 'page_script.js'), encoding='utf-8') as fh: src = fh.read()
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
            elif c == '/' and line[i + 1:i + 2] == '*': raise SystemExit('page_script.js: a /* comment */ is not provided for (line: %s)' % line.strip())
            i += 1
        if cut is not None:
            line = line[:cut].rstrip()
            if not line: continue
        out.append(line)
    return '\n'.join(out).strip()
