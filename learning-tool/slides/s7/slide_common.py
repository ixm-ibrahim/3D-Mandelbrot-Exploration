# -*- coding: utf-8 -*-
"""slide_common.py : what frames.py, make_page.py, make_gif.py and make_sheet.py share.

  the slide's fixed words (HEADING, UNDER, LIST_WORD, STAGE_BUTTON, the lines' texts, PLAY, FRACTALS)
  NAME                      the beginning of the results' names: NAME-slide.html, NAME-<fractal>.gif, NAME-sheet-<fractal>.png
  STAGES                    the numbers of the six steps; FIXED: the steps that are the same for every pick (0 and 1);
                            BY_PICK: the steps that exist once for each pick (2 to 5)
  PICKS, ENTRIES            the five picks in the list's order (picks.py's keys, for scripts only) and the list's entries
  HOLD_MS                   how long the last frame of each step stays; SLOW_MS: how long a frame of the hops stays
  stage_line(n, p, facts)   -> the line under the picture for step n, pick number p and the counted facts of that pick
  line_parts(text)          -> (the bold beginning of a line with its mark, the rest of the line)
  parse_args(argv)          -> (frames folder, folder for the results, set of flags, dict of options)
  page_script()             -> page_script.js as it goes into the page (its comments left out)
  load_timeline(folder, k)  -> the timeline of fractal k with the full paths of its frames, checked
  schedule(T)               -> [(frame index, step, pick number, milliseconds)] of one whole play: steps 0 to 5 with the
                               first pick, then steps 2 to 5 of each next pick
  font(px, bold), wrap_rich(...), draw_rich(...)   text for the pictures

The timeline of a fractal (timeline_<k>.json, written by frames.py):
  {"size": [w, h], "fps": 12, "frames": [names in play order],
   "stages": [{"n": 0, "first", "last"}, {"n": 1, "first", "last"}],          the steps that are the same for every pick
   "picks": [ {"key": the pick's key (picks.py's; it never goes into a page),  one entry per pick, in the list's order
               "stages": [{"n": 2, "first", "last"}, ... {"n": 5, ...}],
               "facts": {"new": the new point's height, "kept": true / false, "sinks": true / false,
                         "n": iterations until it has flown off (or null), "column": "every" / "inside" / "above",
                         "H": the height up to which a point over the spot is kept (or null), "top": the shape's
                         highest height (or null)} }, ... ],
   "hold_ms": {"0": ..., "5": ...},                                            how long each step's last frame stays
   "slow": {"ms": 450, "frames": [indexes]}}                                   the frames that stay 450 ms (one hop each)
An entry's number (0 to 4: in the page's data, in the list's values, in the frames' order) is the pick's place in the
list's order, picks.PICKS, and nothing else. A timeline whose picks are not PICKS, key for key in that order, is
refused (it was made with another order of the list): the frames are then made anew.

Where the frames are looked for
  <folder>\\<k>\\f_000.png ... and the timeline in <folder>\\timeline_<k>.json or, if it is not there, one folder up
  (the real frames: frames\\<k>\\ beside this file and timeline_<k>.json beside this file).
Where the results go
  beside this file when the frames are the folder frames\\ beside it; for any other frames folder into that folder,
  unless --out names one.
"""
import os, sys, json, re
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import picks as P

DEFAULT_FRAMES = os.path.join(HERE, 'frames')

NAME = 'the-reset'
HEADING = 'A reset after each iteration: which place becomes the new point decides the shape'
UNDER = ('After one iteration the warped sphere is thrown away and a fresh round sphere is put up. Which place of the warped sphere or of its warped circle '
         'becomes the new point is a choice. Choose it in the list under the picture and see the 3D shape it gives.')
LIST_WORD = 'The new point:'
PLAY = 'Play'
STAGE_BUTTON = {0: 'A point', 1: '1 One iteration', 2: '2 The reset', 3: '3 Again and again', 4: '4 The shape', 5: '5 From the side'}

LINE_0 = 'A point in space with its sphere and its circle, as on slide 3.'
LINE_1 = '1. One iteration, as on slide 3: the sphere and its circle move and warp.'
LINE_2_FAR = ('2. The reset: the warped sphere is thrown away. A fresh circle is drawn round the moved spot through the point of the warped circle that lies furthest from that spot. '
              'The fresh sphere stands on it: its top, the new point, is %(new)s high.')
LINE_2_TOP = '2. The reset: a fresh round sphere stands where the old top has ended up: its top, the new point, is %(new)s high.'
LINE_2_PEAK = '2. The reset: the fresh round sphere\'s top is put where the warped sphere is highest. The warped sphere is lopsided, so that is not exactly where the old top is. The new point is %(new)s high.'
LINE_2_SIDE = ('2. The reset: a fresh circle is drawn round the moved spot through a point between the furthest and the nearest: before the iteration it stood '
               'a quarter of the way round the circle from the furthest. Its twin (the faint dot) gives the same circle. The new point is %(new)s high.')
LINE_2_NEAR = ('2. The reset: a fresh circle is drawn round the moved spot through the point of the warped circle that lies nearest to that spot. '
               'The fresh sphere stands on it: its top, the new point, is %(new)s high.')
LINE_3_A = '3. Again and again, a reset after each iteration: the point hops from bulb to bulb. The first six hops are shown.'
LINE_3_B_SINKS = 'In the end it sinks onto the flat plane: it is kept.'
LINE_3_B_KEPT = 'It neither sinks onto the flat plane nor flies off: it is kept.'
LINE_3_B_OFF = 'In the end it gets higher and higher: after %(n)d iterations it has flown off. It is discarded.'
LINE_3_C_EVERY = 'Over this spot a point is kept at every height (the dark line): the height decides nothing.'
LINE_3_C_INSIDE = 'Over this spot a point is kept up to %(H)s high (the dark line) and discarded above it (red): the height decides.'
LINE_3_C_ABOVE = 'Over this spot a point is kept up to %(H)s high, far above the picture.'
LINE_4_FAR = '4. The 3D shape with this pick: pointed bulbs, %(top)s high at most. Like the shape of slide 6, but lower.'
LINE_4_TOP = '4. The 3D shape with this pick: the flat fractal pushed straight up, without end (cut off here), as on slide 2.'
LINE_4_PEAK = '4. The 3D shape with this pick: pointed bulbs with sharp creases, about %(top)s high.'
LINE_4_SIDE = '4. The 3D shape with this pick: rounded bulbs, %(top)s high at most. Fuller than the shape of slide 6.'
LINE_4_NEAR = '4. The 3D shape with this pick: a tall block (cut off here). Its top lies far above the picture.'
LINE_5 = '5. Cut through the middle, from left to right, and seen from the side. Filled: kept. The blue line is the shape of slide 6, where nothing is reset.'

PICKS = tuple(P.PICKS)                       # picks.py's keys, in the list's order: for scripts only, never shown
ENTRIES = [P.WORD[key] for key in PICKS]     # the list's entries
# each pick's own lines, by its key: the list's order can change without a line landing on another pick
LINE_2 = {'far': LINE_2_FAR, 'top': LINE_2_TOP, 'peak': LINE_2_PEAK, 'side': LINE_2_SIDE, 'near': LINE_2_NEAR}
LINE_4 = {'far': LINE_4_FAR, 'top': LINE_4_TOP, 'peak': LINE_4_PEAK, 'side': LINE_4_SIDE, 'near': LINE_4_NEAR}
assert set(LINE_2) == set(LINE_4) == set(PICKS)

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4, 5)
FIXED = (0, 1)                               # the steps that are the same for every pick
BY_PICK = (2, 3, 4, 5)                       # the steps that exist once for each pick
HOLD_MS = {0: 1500, 1: 2500, 2: 3000, 3: 3000, 4: 2500, 5: 3500}      # how long the last frame of each step stays
SLOW_MS = 450                                # how long a frame stays in which one hop comes in
MARKS = '.,:;!?'
INK = (31, 35, 40)
PAPER = (255, 255, 255)

assert set(STAGE_BUTTON) == set(HOLD_MS) == set(STAGES) and len(PICKS) == len(ENTRIES) == 5


def two(x):
    """a counted number as the lines and the labels say it: rounded to two places"""
    return '%.2f' % float(x)


def stage_line(n, p, facts):
    """the line under the picture for step n with pick number p (0..4); facts: what the count gave for that pick and
    the fractal shown (the timeline's "facts"). Steps 0, 1 and 5 have one line for every pick."""
    if n == 0: return LINE_0
    if n == 1: return LINE_1
    if n == 5: return LINE_5
    key = PICKS[p]
    if n == 2: return LINE_2[key] % {'new': two(facts['new'])}
    if n == 4:
        if '%(top)s' not in LINE_4[key]: return LINE_4[key]
        if facts.get('top') is None: raise SystemExit('step 4 of pick %d needs the height of the shape\'s highest place' % (p + 1))
        return LINE_4[key] % {'top': two(facts['top'])}
    if facts['kept']: b = LINE_3_B_SINKS if facts['sinks'] else LINE_3_B_KEPT
    else: b = LINE_3_B_OFF % {'n': int(facts['n'])}
    if facts['column'] == 'every': c = LINE_3_C_EVERY
    elif facts['column'] == 'inside': c = LINE_3_C_INSIDE % {'H': two(facts['H'])}
    else: c = LINE_3_C_ABOVE % {'H': two(facts['H'])}
    return ' '.join((LINE_3_A, b, c))


def first_words(line):
    """the line's beginning up to its first mark, the mark left out: '2. The reset'. The step's number with its full
    stop ('2. ') at the very beginning is passed over: its stop is not the mark meant."""
    m = re.match(r'\d+\. ', line); i = m.end() if m else 0
    while i < len(line) and line[i] not in MARKS: i += 1
    if i >= len(line): raise SystemExit('no mark in the line %r' % line)
    return line[:i]


def line_parts(line):
    """a line as (its first words with the mark that ends them, the rest): '2. The reset:' + ' the warped sphere ...'"""
    cut = len(first_words(line)) + 1
    return line[:cut], line[cut:]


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

    def parts(lst): return sorted(({'n': int(s['n']), 'first': int(s['first']), 'last': int(s['last'])} for s in lst), key=lambda s: s['n'])
    stages = parts(J['stages'])
    if [s['n'] for s in stages] != list(FIXED): raise SystemExit('%s: the steps for every pick must be %s; found %s' % (path, FIXED, [s['n'] for s in stages]))
    picks = []
    if len(J['picks']) != len(PICKS): raise SystemExit('%s: %d picks, %d expected' % (path, len(J['picks']), len(PICKS)))
    keys = [q.get('key') for q in J['picks']]
    if keys != list(PICKS):
        raise SystemExit('%s: its picks are %s, the list\'s order is %s: this timeline and its frames were made with another order of the list (or before a timeline '
                         'named its picks); make the frames anew' % (path, keys, list(PICKS)))
    for q in J['picks']:
        st = parts(q['stages'])
        if [s['n'] for s in st] != list(BY_PICK): raise SystemExit('%s: the steps of a pick must be %s; found %s' % (path, BY_PICK, [s['n'] for s in st]))
        picks.append({'key': q['key'], 'stages': st, 'facts': dict(q['facts'])})
    at = 0
    for s in stages + [s for q in picks for s in q['stages']]:
        if s['first'] != at or s['last'] < s['first'] or s['last'] >= len(names):
            raise SystemExit('%s: step %d runs from %d to %d; expected it to begin at %d and end before %d' % (path, s['n'], s['first'], s['last'], at, len(names)))
        at = s['last'] + 1
    if at != len(names): raise SystemExit('%s: %d frames listed, the steps cover %d' % (path, len(names), at))
    hold = {int(a): int(b) for a, b in (J.get('hold_ms') or {}).items()}
    for n in STAGES: hold.setdefault(n, HOLD_MS[n])
    fps = float(J.get('fps', 12))
    if not (1 <= fps <= 60): raise SystemExit('%s: fps %s' % (path, fps))
    size = tuple(int(v) for v in J.get('size', Image.open(paths[0]).size))
    slow = J.get('slow') or {'ms': SLOW_MS, 'frames': []}
    slow = {'ms': int(slow['ms']), 'frames': sorted(int(i) for i in slow['frames'])}
    if any(not (0 <= i < len(names)) for i in slow['frames']): raise SystemExit('%s: a slow frame is not one of the frames' % path)
    T = {'k': k, 'file': path, 'size': size, 'fps': fps, 'names': names, 'paths': paths, 'stages': stages, 'picks': picks, 'hold': hold, 'slow': slow}
    T['lines'] = {n: [stage_line(n, PICKS.index(q['key']), q['facts']) for q in picks] for n in STAGES}      # [step][pick number]: each pick's line with its own facts
    return T


def stage_of(T, n, p):
    """the frames of step n for pick number p: {'n', 'first', 'last'}"""
    if n in FIXED: return T['stages'][FIXED.index(n)]
    return T['picks'][p]['stages'][BY_PICK.index(n)]


def stay(T, n, i, last):
    """how long frame i of step n stays in a play: the step's hold on its last frame, 450 ms where a hop comes in, else one beat"""
    if i == last: return float(T['hold'][n])
    if i in T['slow']['frames']: return float(T['slow']['ms'])
    return 1000.0 / T['fps']


def schedule(T):
    """one whole play: steps 0 to 5 with the first pick, then steps 2 to 5 of each next pick -> [(frame, step, pick number, ms)]"""
    out = []
    for p in range(len(PICKS)):
        for n in (STAGES if p == 0 else BY_PICK):
            s = stage_of(T, n, p)
            for i in range(s['first'], s['last'] + 1): out.append((i, n, p, stay(T, n, i, s['last'])))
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
