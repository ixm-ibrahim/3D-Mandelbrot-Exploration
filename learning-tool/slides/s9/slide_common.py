# -*- coding: utf-8 -*-
"""slide_common.py : what frames.py, make_page.py, make_sheet.py, try_page.py and look_page.py share.

  the slide's fixed words (HEADING, UNDER, LIST_WORD, SECOND_WORD, NOTHING, the lists' groups and entries,
  VIEW_BUTTON, PLAY, the lines' texts, FRACTALS)
  NAME                      the beginning of the results' names: NAME-slide.html, NAME-sheet-<fractal>.png
  OPTIONS                   the twelve options in the lists' order (the keys of the shared scripts, for scripts only)
  ENTRIES                   the twelve entries of a list; GROUPS: the lists' three groups as (the group's words, how many entries)
  VIEWS                     the three views of one shape, in the order of the view buttons (keys for scripts only);
                            the fourth view button shows all twelve shapes
  STAY_MS, FADE_MS          how long an option stays in a play; how long a change of picture takes
  shape_sentences(facts), side_sentences(facts), above_sentence(facts)    the sentences chosen by a shape's facts
  option_line(i, facts)     -> the line under the picture for option number i (0..11) and the counted facts of
                               that option and fractal: the option's name, a colon, what is seen
  side_more(i, facts), above_more(i, facts)   what "From the side" and "From above" add to that line ('' where
                               nothing): one rule for all twelve options
  line_parts(text)          -> (the line's first part with the mark that ends it, the rest)
  first_part(text)          -> the line's first part without that mark: the option's name
  frame_index(i, view)      -> the number of the frame of option i in view number `view` (0, 1, 2); TWELVE: the
                               number of the frame with all twelve shapes
  parse_args(argv)          -> (frames folder, folder for the results, set of flags, dict of options)
  page_script()             -> page_script.js as it goes into the page (its comments left out)
  load_set(folder, k)       -> the frames and facts of fractal k with the full paths of its frames, checked
  font(px, bold), wrap_rich(...), draw_rich(...)   text for the pictures

The frames of a fractal (set_<k>.json, written by frames.py):
  {"size": [w, h], "frames": [37 names: for each option its three views, then all twelve],
   "boxes": [[left, top, right, bottom] for each of the twelve cells of the last frame],
   "keys": [the twelve options' keys in the order the set was made with: a set whose keys are not OPTIONS in their
            order is refused],
   "options": [{"key": the option's key, "top": the shape's highest height (or null: it goes on above the picture),
                "outside", "gaps", "bare": three shares of the counted shape (see shape_sentences),
                "at_cut": the share of the shape's spots kept at the cut-off height,
                "bodies": how many bodies the cut through the middle has, "bulbs": on how many of them the outline
                narrows and widens again,
                "cut_share": of the cut's columns with something kept, the share kept at the cut-off height,
                "cut_top": the cut's own highest kept height (or null: the cut goes on above the picture)},
               ... twelve],
   "from": where the pictures and the facts came from}

An option's number (0..11) is its place in the lists and nothing else: a line, a fact or a picture belongs to an
option's key. The numbers are used for showing and for asking only.

Where the frames are looked for
  <folder>\\<k>\\f_000.png ... and the set in <folder>\\set_<k>.json or, if it is not there, one folder up
  (the real frames: frames\\<k>\\ beside this file and set_<k>.json beside this file).
Where the results go
  beside this file when the frames are the folder frames\\ beside it; for any other frames folder into that folder,
  unless --out names one.
"""
import os, sys, json
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import picks as P
import pairs as Q

DEFAULT_FRAMES = os.path.join(HERE, 'frames')

NAME = 'every-option'
HEADING = 'All the options of part B in one place: twelve ways to follow a point, twelve shapes'
UNDER = 'Choose an option in the list and see the 3D shape it gives. Choose a second one beside it to compare the two.'
LIST_WORD = 'The option:'
SECOND_WORD = 'Beside it:'
NOTHING = 'nothing'
GROUP_CIRCLE = 'The whole circle, never reset (slides 4 to 6)'
GROUP_PICKS = 'The whole circle, a reset after each iteration (slide 7). The new point is:'
GROUP_PAIRS = 'Two points of the circle, a reset after each iteration (slide 8). They are:'
ENTRY_CIRCLE = 'every point of the circle has to stay'
VIEW_BUTTON = ('The shape', 'From the side', 'From above', 'All twelve')
PLAY = 'Play'

LINE_CIRCLE = ('The whole circle, never reset: pointed bulbs, %(top)s high at most. Over each spot the shape is as high as the spot is far from the '
               'flat fractal\'s edge.')
LINE_PICK = 'The whole circle, a reset after each iteration; the new point is %(word)s: %(seen)s'
LINE_PAIR = 'Two points of the circle, a reset after each iteration; they are %(word)s: %(seen)s'
LINE_TWELVE = 'All twelve shapes of this fractal, in the list\'s order. The chosen one is framed. Click a shape to choose it.'

# slide 7's lines of its step 4, letter for letter; what follows PICK_LEAD is taken, its first letter made a capital
PICK_LEAD = '4. The 3D shape with this pick: '
LINE_4_TOP = '4. The 3D shape with this pick: the flat fractal pushed straight up, without end (cut off here), as on slide 2.'
LINE_4_PEAK = '4. The 3D shape with this pick: pointed bulbs with sharp creases, about %(top)s high.'
LINE_4_FAR = '4. The 3D shape with this pick: pointed bulbs, %(top)s high at most. Like the shape of slide 6, but lower.'
LINE_4_SIDE = '4. The 3D shape with this pick: rounded bulbs, %(top)s high at most. Fuller than the shape of slide 6.'
LINE_4_NEAR = '4. The 3D shape with this pick: a tall block (cut off here). Its top lies far above the picture.'

# slide 8's sentences of its step 4 (after its first), and what its steps 5 and 6 add, letter for letter; in the
# sentence of the thin wall slide 8 says "(step 6 shows it from above)" where this slide, which has no steps, says
# "(see it from above)"
LINE_4_WHOLE = 'Whole bodies, %(top)s high at most.'
LINE_4_GOES_ON = 'It goes on above the picture (cut off here).'
LINE_4_TIP = 'Only a thin tip of it goes on above the picture (cut off here).'
LINE_4_HIGH = 'It is %(top)s high at most.'
LINE_4_OUTSIDE = 'Parts of it stand over places outside the flat fractal.'
LINE_4_GAPS = 'In places a kept part hangs above a gap.'
LINE_4_BARE = 'Parts of the flat fractal have nothing above them.'
LINE_5_WALL = ' The cut runs through a thin wall of the shape: beside it the shape is much lower (see it from above).'
LINE_5_CUT = ' This cut itself is %(cut)s high at most; elsewhere the shape goes on above the picture.'
LINE_5_BULB = ' Above a body of this cut the outline narrows and widens again: a smaller part stands on top of the body.'
LINE_6_OUTSIDE = ' Colour outside the line: points kept over places outside the flat fractal.'

PICKS = tuple(P.PICKS)                       # the keys of the five picks and of the six pairs, in the lists' order:
PAIRS = tuple(Q.PAIRS)                       # for scripts only, never shown
WHOLE = 'circle'                             # the key of the first option: the whole circle, never reset
OPTIONS = (WHOLE,) + PICKS + PAIRS           # the twelve options, numbered 0 to 11
ENTRIES = [ENTRY_CIRCLE] + [P.WORD[key] for key in PICKS] + [Q.WORD[key] for key in PAIRS]
GROUPS = ((GROUP_CIRCLE, 1), (GROUP_PICKS, len(PICKS)), (GROUP_PAIRS, len(PAIRS)))
LINE_4 = {'far': LINE_4_FAR, 'top': LINE_4_TOP, 'peak': LINE_4_PEAK, 'side': LINE_4_SIDE, 'near': LINE_4_NEAR}      # slide 7's lines, by the pick's key
if set(LINE_4) != set(PICKS): raise SystemExit('slide 7\'s five lines are named for the picks %s, the list holds %s' % (sorted(LINE_4), sorted(PICKS)))
VIEWS = ('solid', 'side', 'above')           # the three views of one shape, as the shared script names them
TWELVE = len(OPTIONS) * len(VIEWS)           # the number of the frame with all twelve shapes
FRAMES = TWELVE + 1                          # 37 frames a fractal

OUTSIDE_LEAST = 0.01                         # the share of the shape's spots outside the flat fractal from which the lines speak of it
GAPS_LEAST = 0.05                            # ... of its spots whose kept heights are not one unbroken stretch from the plate
BARE_LEAST = 0.10                            # ... of the flat fractal's spots with nothing kept above them
TIP_UNDER = 0.001                            # a shape that goes on above the picture over less than this share of its spots: only a thin tip goes on
WALL_CUT_LEAST = 0.25                        # a thin wall on the cut's line: of the cut's columns with something kept, at least this share is kept at the cut-off height ...
WALL_SHAPE_UNDER = 0.02                      # ... while of the whole shape's spots less than this share is

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAY_MS = 2500                               # in a play every option stays this long
FADE_MS = 250                                # a change of picture goes over evenly in this time
INK = (31, 35, 40)
PAPER = (255, 255, 255)

assert len(OPTIONS) == len(ENTRIES) == 12 == sum(n for _, n in GROUPS) and len(VIEW_BUTTON) == len(VIEWS) + 1
assert all(LINE_4[key].startswith(PICK_LEAD) for key in PICKS)


def two(x):
    """a counted number as the lines say it: rounded to two places"""
    return '%.2f' % float(x)


def shape_sentences(facts):
    """slide 8's sentences for the shape of two points, chosen by the counted shape's facts ('top': its highest
    height, or None when it goes on above the picture; 'outside', 'gaps', 'bare': three shares; 'at_cut': the share
    of its spots kept at the cut-off height)"""
    top = facts['top']; out_, gaps, bare = float(facts['outside']), float(facts['gaps']), float(facts['bare'])
    if top is not None and out_ < OUTSIDE_LEAST and gaps < GAPS_LEAST and bare < BARE_LEAST: return [LINE_4_WHOLE % {'top': two(top)}]
    if top is not None: out = [LINE_4_HIGH % {'top': two(top)}]
    else: out = [LINE_4_TIP if float(facts['at_cut']) < TIP_UNDER else LINE_4_GOES_ON]
    if out_ >= OUTSIDE_LEAST: out.append(LINE_4_OUTSIDE)
    if gaps >= GAPS_LEAST: out.append(LINE_4_GAPS)
    if bare >= BARE_LEAST: out.append(LINE_4_BARE)
    return out


def wall(facts):
    """the cut through the middle runs through a thin wall of the shape: much of the cut is kept at the cut-off
    height, next to nothing of the whole shape is"""
    return float(facts['cut_share']) >= WALL_CUT_LEAST and float(facts['at_cut']) < WALL_SHAPE_UNDER


def cut_lower(facts):
    """the shape goes on above the picture, the cut through the middle does not: the picture from the side is
    lettered with the cut's own height"""
    return facts['top'] is None and facts['cut_top'] is not None


def side_sentences(facts):
    """what the picture from the side adds to a line, in this order: the thin wall, the cut lower than the shape, a
    body with a waist ('' when none of them applies)"""
    out = ''
    if wall(facts): out += LINE_5_WALL
    if cut_lower(facts): out += LINE_5_CUT % {'cut': two(facts['cut_top'])}
    if int(facts['bulbs']) > 0: out += LINE_5_BULB
    return out


def above_sentence(facts):
    """what the picture from above adds to a line, where points are kept over places outside the flat fractal"""
    return LINE_6_OUTSIDE if float(facts['outside']) >= OUTSIDE_LEAST else ''


def pick_seen(key, facts):
    """slide 7's line of step 4 for a pick after its lead, its first letter made a capital"""
    text = LINE_4[key]
    if '%(top)s' in text:
        if facts.get('top') is None: raise SystemExit('the line of option %d needs the height of the shape\'s highest place' % (OPTIONS.index(key) + 1))
        text = text % {'top': two(facts['top'])}
    text = text[len(PICK_LEAD):]
    return text[0].upper() + text[1:]


def option_line(i, facts):
    """the line under the picture for option number i (0..11); facts: what the count gave for that option and the
    fractal shown (the set's "options"[i])"""
    key = OPTIONS[i]
    if key == WHOLE:
        if facts.get('top') is None: raise SystemExit('the line of option 1 needs the height of the shape\'s highest place')
        return LINE_CIRCLE % {'top': two(facts['top'])}
    if key in PICKS: return LINE_PICK % {'word': P.WORD[key], 'seen': pick_seen(key, facts)}
    return LINE_PAIR % {'word': Q.WORD[key], 'seen': ' '.join(shape_sentences(facts))}


def side_more(i, facts):
    """what "From the side" adds to the line of option i: the rules of slide 8's step 5, the same for all twelve
    options (by the counted facts they add nothing to the whole circle and the five picks; frames.py --check holds
    that against slide 7's page, whose line of the cut adds nothing either)"""
    return side_sentences(facts)


def above_more(i, facts):
    """what "From above" adds to the line of option i: the rule of slide 8's step 6, the same for all twelve options"""
    return above_sentence(facts)


def more(i, view, facts):
    """what view number `view` (0 the shape, 1 from the side, 2 from above) adds to the line of option i"""
    return side_more(i, facts) if view == 1 else (above_more(i, facts) if view == 2 else '')


def line_parts(line):
    """a line as (its first part with the mark that ends it, the rest). The first part ends at the line's first colon
    (the option's name); a line without a colon is parted at its first full stop."""
    cut = line.find(':')
    if cut < 0: cut = line.find('.')
    if cut < 0: raise SystemExit('no colon and no full stop in the line %r' % line)
    return line[:cut + 1], line[cut + 1:]


def first_part(line):
    """the line's first part without the mark that ends it: the option's name"""
    return line_parts(line)[0][:-1]


def frame_index(i, view):
    """the number of the frame of option i (0..11) in view number `view` (0, 1, 2)"""
    return i * len(VIEWS) + view


def parse_args(argv, valued=('--out', '--only', '--quality', '--format', '--budget', '--cell'), known=None):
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


def load_set(frames_dir, k):
    """the frames and facts of fractal k: {'k', 'file', 'size', 'names', 'paths', 'boxes', 'options' (the facts),
    'from', 'lines' [option] (the line of each option), 'more' [option][view] (what each view adds)}"""
    cands = [os.path.join(frames_dir, 'set_%d.json' % k), os.path.join(os.path.dirname(os.path.normpath(frames_dir)), 'set_%d.json' % k)]
    path = next((p for p in cands if os.path.isfile(p)), None)
    if path is None: raise SystemExit('no set_%d.json in %s nor in the folder above it' % (k, frames_dir))
    with open(path, encoding='utf-8') as fh: J = json.load(fh)
    names = list(J['frames'])
    if len(names) != FRAMES: raise SystemExit('%s lists %d frames, %d expected' % (path, len(names), FRAMES))
    paths = [os.path.join(frames_dir, str(k), n) for n in names]
    gone = [p for p in paths if not os.path.isfile(p)]
    if gone: raise SystemExit('%d of %d frames of fractal %d are not there, the first: %s' % (len(gone), len(paths), k, gone[0]))
    size = tuple(int(v) for v in J.get('size', Image.open(paths[0]).size))
    boxes = [[int(round(v)) for v in b] for b in J['boxes']]
    if len(boxes) != len(OPTIONS) or any(len(b) != 4 or not (0 <= b[0] < b[2] <= size[0] and 0 <= b[1] < b[3] <= size[1]) for b in boxes):
        raise SystemExit('%s: the boxes of the twelve cells are not twelve boxes inside the picture' % path)
    facts = [dict(f) for f in J['options']]
    if len(facts) != len(OPTIONS): raise SystemExit('%s: facts for %d options, %d expected' % (path, len(facts), len(OPTIONS)))
    keys = list(J.get('keys') or [])
    if keys != list(OPTIONS) or [f.get('key') for f in facts] != list(OPTIONS):
        raise SystemExit('%s was made with another order of the lists (its options: %s; the lists now: %s): make the frames anew' % (path, keys or 'not named', list(OPTIONS)))
    T = {'k': k, 'file': path, 'size': size, 'names': names, 'paths': paths, 'boxes': boxes, 'options': facts, 'from': J.get('from', '')}
    T['lines'] = [option_line(i, facts[i]) for i in range(len(OPTIONS))]
    T['more'] = [[more(i, v, facts[i]) for v in range(len(VIEWS))] for i in range(len(OPTIONS))]
    return T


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
