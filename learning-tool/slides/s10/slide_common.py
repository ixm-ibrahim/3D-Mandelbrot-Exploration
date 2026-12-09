# -*- coding: utf-8 -*-
"""slide_common.py : what frames.py, make_page.py and look_page.py share.

The slide shows one flat shape, the Mandelbrot set, grown with each of the twelve options of part B. Nothing plays:
the reader chooses an option in a list (and, if wanted, a second one beside it) and a view. It opens on the whole
circle with a reset on the warped circle's furthest point (FIRST).

  the slide's fixed words (HEADING, UNDER, LIST_WORD, SECOND_WORD, NOTHING, the lists' groups and entries,
  VIEW_BUTTON, the lines' texts)
  NAME                      the beginning of the results' names: NAME-slide.html
  K                         the number the shared scripts keep this shape under (mset.py, one folder up)
  OPTIONS                   the twelve options in the lists' order (the keys of the shared scripts, for scripts only)
  ENTRIES                   the twelve entries of a list; GROUPS: the lists' three groups as (the group's words, how many entries)
  FIRST                     the key of the option the slide opens on
  VIEWS                     the three views of one shape, in the order of the view buttons (keys for scripts only);
                            the fourth view button shows all twelve shapes
  FADE_MS                   how long a change of picture takes
  option_line(i, facts)     -> the line under the picture for option number i (0..11) and the counted facts of that
                               option: the option's name, a colon, what is seen
  more(i, view, facts)      -> what "From the side" and "From above" add to that line ('' where nothing)
  line_parts(text)          -> (the line's first part with the mark that ends it, the rest)
  frame_index(i, view)      -> the number of the frame of option i in view number `view` (0, 1, 2); TWELVE: the
                               number of the frame with all twelve shapes
  parse_args(argv)          -> (frames folder, folder for the results, set of flags, dict of options)
  page_script()             -> page_script.js as it goes into the page (its comments left out)
  load_set(folder)          -> the frames and facts with the full paths of the frames, checked

The frames (set_<K>.json, written by frames.py):
  {"size": [w, h], "frames": [37 names: for each option its three views, then all twelve],
   "boxes": [[left, top, right, bottom] for each of the twelve cells of the last frame],
   "keys": [the twelve options' keys in the order the set was made with: a set whose keys are not OPTIONS in their
            order is refused],
   "options": [{"key": the option's key, "top": the shape's highest height (or null: it goes on above the picture),
                "outside", "gaps", "bare": three shares of the counted shape (see shape_sentences),
                "at_cut": the share of the shape's spots kept at the cut-off height,
                "volume": the kept volume as a multiple of the volume of the shape without a reset,
                "middle": the highest kept height over the middle of the plane,
                "wall": of the x-axis' spots where the set is wider than a few grid rows and something is kept, the
                        share where the shape stands at least twice as high as a few rows beside the axis,
                "bodies": how many bodies the cut through the middle has, "bulbs": on how many of them the outline
                narrows and widens again,
                "cut_top": the cut's own highest kept height (or null: the cut goes on above the picture),
                "same": the key of an earlier option that gives the very same shape here (or null)},
               ... twelve],
   "from": where the pictures and the facts came from}

An option's number (0..11) is its place in the lists and nothing else: a line, a fact or a picture belongs to an
option's key. The numbers are used for showing and for asking only.

Where the frames are looked for
  <folder>\\<K>\\f_000.png ... and the set in <folder>\\set_<K>.json or, if it is not there, one folder up
  (the real frames: frames\\<K>\\ beside this file and set_<K>.json beside this file).
Where the results go
  beside this file when the frames are the folder frames\\ beside it; for any other frames folder into that folder,
  unless --out names one.
"""
import os, sys, json
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import picks as P
import pairs as Q

DEFAULT_FRAMES = os.path.join(HERE, 'frames')

NAME = 'its-own-c'
K = 9                                        # mset.K: frames.py stops when the two differ
SET = 'the Mandelbrot set'                   # the flat shape's name, as the lines say it
HEADING = 'Every point its own c: the Mandelbrot set, with the same twelve options'
UNDER = ('Until now c was one place for a whole fractal. Here every point in space is its own c, spot and height: after each iteration its spot is added as c was, '
         'and its height is added to the new point\'s height. The flat points that stay make the Mandelbrot set. '
         'Choose an option in the list and see the 3D shape it gives. Choose a second one beside it to compare the two.')
LIST_WORD = 'The option:'
SECOND_WORD = 'Beside it:'
NOTHING = 'nothing'
# the lists are slide 9's, word for word (frames.py --check holds them against slide 9's own words)
GROUP_CIRCLE = 'The whole circle, never reset (slides 4 to 6)'
GROUP_PICKS = 'The whole circle, a reset after each iteration (slide 7). The new point is:'
GROUP_PAIRS = 'Two points of the circle, a reset after each iteration (slide 8). They are:'
ENTRY_CIRCLE = 'every point of the circle has to stay'
VIEW_BUTTON = ('The shape', 'From the side', 'From above', 'All twelve')

LINE_CIRCLE = 'The whole circle, never reset: %(seen)s'
LINE_PICK = 'The whole circle, a reset after each iteration; the new point is %(word)s: %(seen)s'
LINE_PAIR = 'Two points of the circle, a reset after each iteration; they are %(word)s: %(seen)s'
LINE_TWELVE = 'All twelve shapes, in the list\'s order. The chosen one is framed. Click a shape to choose it.'

# what is seen, for the whole circle and the five picks: one sentence each, with the counted height where it has one.
# frames.py --check holds what each of them claims against the counted shape.
SEEN_CIRCLE = ('Every point of the circle is its own c, and all of them have to stay. So over each spot the shape is as high as the spot is far from the edge of '
               'the Mandelbrot set: pointed bulbs, %(top)s high at most.')
SEEN_FAR = 'Pointed bulbs, %(top)s high at most. Like the shape without a reset, but lower.'
SEEN_TOP = 'The Mandelbrot set pushed straight up, without end (cut off here), as on slide 2.'
SEEN_PEAK = 'Pointed bulbs with sharp creases, about %(top)s high.'
SEEN_SIDE = 'Rounded bulbs, %(top)s high at most. Fuller than with the furthest point.'
SEEN_NEAR = 'A tall block, hollow over the middle of the big bulb. Along the rim it goes on above the picture (cut off here).'

# what is seen, for the six pairs: slide 8's sentences, chosen by the counted shape's facts, with this shape's name
SEEN_WHOLE = 'Whole bodies, %(top)s high at most.'
SEEN_GOES_ON = 'It goes on above the picture (cut off here).'
SEEN_TIP = 'Only a thin tip of it goes on above the picture (cut off here).'
SEEN_HIGH = 'It is %(top)s high at most.'
SEEN_OUTSIDE = 'Parts of it stand over places outside the Mandelbrot set.'
SEEN_GAPS = 'In places a kept part hangs above a gap.'
SEEN_BARE = 'Parts of the Mandelbrot set have nothing above them.'
# for every option, by its facts: a thin wall on the x-axis, and a shape that an earlier option gives too
SEEN_WALL = 'Along the x-axis stands a thin wall, much higher than the shape beside it.'
SEEN_SAME = 'Here c is the point\'s own spot, so this is the same shape as with %(word)s.'
SIDE_WALL = ' This cut runs along the thin wall: beside it the shape is much lower (see it from above).'
SIDE_CUT = ' This cut itself is %(cut)s high at most; elsewhere the shape goes on above the picture.'
SIDE_BULB = ' Above a body of this cut the outline narrows and widens again: a smaller part stands on top of the body.'
ABOVE_OUTSIDE = ' Colour outside the line: points kept over places outside the Mandelbrot set.'

PICKS = tuple(P.PICKS)                       # the keys of the five picks and of the six pairs, in the lists' order:
PAIRS = tuple(Q.PAIRS)                       # for scripts only, never shown
WHOLE = 'circle'                             # the key of the first option: the whole circle, never reset
OPTIONS = (WHOLE,) + PICKS + PAIRS           # the twelve options, numbered 0 to 11
FIRST = 'far'                                # the slide opens on this option: the whole circle, a reset on its furthest point
ENTRIES = [ENTRY_CIRCLE] + [P.WORD[key] for key in PICKS] + [Q.WORD[key] for key in PAIRS]
GROUPS = ((GROUP_CIRCLE, 1), (GROUP_PICKS, len(PICKS)), (GROUP_PAIRS, len(PAIRS)))
SEEN = {'far': SEEN_FAR, 'top': SEEN_TOP, 'peak': SEEN_PEAK, 'side': SEEN_SIDE, 'near': SEEN_NEAR}        # by the pick's key
if set(SEEN) != set(PICKS): raise SystemExit('the five sentences are named for the picks %s, the list holds %s' % (sorted(SEEN), sorted(PICKS)))
VIEWS = ('solid', 'side', 'above')           # the three views of one shape, as the shared script names them
TWELVE = len(OPTIONS) * len(VIEWS)           # the number of the frame with all twelve shapes
FRAMES = TWELVE + 1                          # 37 frames

OUTSIDE_LEAST = 0.01                         # the share of the shape's spots outside the flat shape from which the lines speak of it
GAPS_LEAST = 0.05                            # ... of its spots whose kept heights are not one unbroken stretch from the plate
BARE_LEAST = 0.10                            # ... of the flat shape's spots with nothing kept above them
TIP_UNDER = 0.001                            # a shape that goes on above the picture over less than this share of its spots: only a thin tip goes on
WALL_LEAST = 0.25                            # a thin wall on the x-axis: at least this share of the axis' spots stands twice as high as the shape beside it
WALL_ROWS = 3                                # ... "beside": this many rows of the grid off the axis, on either side (the higher of the two counts)

FADE_MS = 250                                # a change of picture goes over evenly in this time
INK = (31, 35, 40)
PAPER = (255, 255, 255)

assert len(OPTIONS) == len(ENTRIES) == 12 == sum(n for _, n in GROUPS) and len(VIEW_BUTTON) == len(VIEWS) + 1 and FIRST in OPTIONS


def two(x):
    """a counted number as the lines say it: rounded to two places"""
    return '%.2f' % float(x)


def wall(facts):
    """a thin wall stands on the x-axis: there the shape is at least twice as high as a few rows beside it"""
    return float(facts['wall']) >= WALL_LEAST


def cut_lower(facts):
    """the shape goes on above the picture, the cut through the middle does not: the picture from the side is
    lettered with the cut's own height"""
    return facts['top'] is None and facts['cut_top'] is not None


def pair_sentences(facts):
    """slide 8's sentences for the shape of two points, chosen by the counted shape's facts ('top': its highest
    height, or None when it goes on above the picture; 'outside', 'gaps', 'bare': three shares; 'at_cut': the share
    of its spots kept at the cut-off height)"""
    top = facts['top']; out_, gaps, bare = float(facts['outside']), float(facts['gaps']), float(facts['bare'])
    if top is not None and out_ < OUTSIDE_LEAST and gaps < GAPS_LEAST and bare < BARE_LEAST: return [SEEN_WHOLE % {'top': two(top)}]
    if top is not None: out = [SEEN_HIGH % {'top': two(top)}]
    else: out = [SEEN_TIP if float(facts['at_cut']) < TIP_UNDER else SEEN_GOES_ON]
    if out_ >= OUTSIDE_LEAST: out.append(SEEN_OUTSIDE)
    if gaps >= GAPS_LEAST: out.append(SEEN_GAPS)
    if bare >= BARE_LEAST: out.append(SEEN_BARE)
    return out


def seen(i, facts):
    """what is seen of option number i, as sentences"""
    key = OPTIONS[i]
    if key in PAIRS: out = pair_sentences(facts)
    else:
        text = SEEN_CIRCLE if key == WHOLE else SEEN[key]
        if '%(top)s' in text:
            if facts.get('top') is None: raise SystemExit('the line of option %d needs the height of the shape\'s highest place' % (i + 1))
            text = text % {'top': two(facts['top'])}
        out = [text]
    if wall(facts): out.append(SEEN_WALL)
    if facts.get('same'):
        other = facts['same']
        if other not in OPTIONS or OPTIONS.index(other) >= i: raise SystemExit('option %d is said to give the shape of %r, which is no earlier option' % (i + 1, other))
        out.append(SEEN_SAME % {'word': ENTRIES[OPTIONS.index(other)]})
    return out


def option_line(i, facts):
    """the line under the picture for option number i (0..11); facts: what the count gave for that option (the set's
    "options"[i])"""
    key = OPTIONS[i]; text = ' '.join(seen(i, facts))
    if key == WHOLE: return LINE_CIRCLE % {'seen': text}
    if key in PICKS: return LINE_PICK % {'word': P.WORD[key], 'seen': text}
    return LINE_PAIR % {'word': Q.WORD[key], 'seen': text}


def side_more(i, facts):
    """what "From the side" adds to the line of option i, in this order: the thin wall, the cut lower than the shape,
    a body with a waist ('' when none of them applies). One rule for all twelve options."""
    out = ''
    if wall(facts): out += SIDE_WALL
    if cut_lower(facts): out += SIDE_CUT % {'cut': two(facts['cut_top'])}
    if int(facts['bulbs']) > 0: out += SIDE_BULB
    return out


def above_more(i, facts):
    """what "From above" adds to the line of option i, where points are kept over places outside the flat shape"""
    return ABOVE_OUTSIDE if float(facts['outside']) >= OUTSIDE_LEAST else ''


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


def frame_index(i, view):
    """the number of the frame of option i (0..11) in view number `view` (0, 1, 2)"""
    return i * len(VIEWS) + view


def parse_args(argv, valued=('--out', '--quality', '--format', '--budget'), known=None):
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


def load_set(frames_dir=DEFAULT_FRAMES):
    """the frames and facts: {'k', 'file', 'size', 'names', 'paths', 'boxes', 'options' (the facts), 'from',
    'lines' [option] (the line of each option), 'more' [option][view] (what each view adds)}"""
    cands = [os.path.join(frames_dir, 'set_%d.json' % K), os.path.join(os.path.dirname(os.path.normpath(frames_dir)), 'set_%d.json' % K)]
    path = next((p for p in cands if os.path.isfile(p)), None)
    if path is None: raise SystemExit('no set_%d.json in %s nor in the folder above it: run python frames.py first' % (K, frames_dir))
    with open(path, encoding='utf-8') as fh: J = json.load(fh)
    names = list(J['frames'])
    if len(names) != FRAMES: raise SystemExit('%s lists %d frames, %d expected' % (path, len(names), FRAMES))
    paths = [os.path.join(frames_dir, str(K), n) for n in names]
    gone = [p for p in paths if not os.path.isfile(p)]
    if gone: raise SystemExit('%d of %d frames are not there, the first: %s' % (len(gone), len(paths), gone[0]))
    size = tuple(int(v) for v in J.get('size', Image.open(paths[0]).size))
    boxes = [[int(round(v)) for v in b] for b in J['boxes']]
    if len(boxes) != len(OPTIONS) or any(len(b) != 4 or not (0 <= b[0] < b[2] <= size[0] and 0 <= b[1] < b[3] <= size[1]) for b in boxes):
        raise SystemExit('%s: the boxes of the twelve cells are not twelve boxes inside the picture' % path)
    facts = [dict(f) for f in J['options']]
    if len(facts) != len(OPTIONS): raise SystemExit('%s: facts for %d options, %d expected' % (path, len(facts), len(OPTIONS)))
    keys = list(J.get('keys') or [])
    if keys != list(OPTIONS) or [f.get('key') for f in facts] != list(OPTIONS):
        raise SystemExit('%s was made with another order of the lists (its options: %s; the lists now: %s): make the frames anew' % (path, keys or 'not named', list(OPTIONS)))
    T = {'k': K, 'file': path, 'size': size, 'names': names, 'paths': paths, 'boxes': boxes, 'options': facts, 'from': J.get('from', '')}
    T['lines'] = [option_line(i, facts[i]) for i in range(len(OPTIONS))]
    T['more'] = [[more(i, v, facts[i]) for v in range(len(VIEWS))] for i in range(len(OPTIONS))]
    return T


def open_frame(path, size=None):
    im = Image.open(path).convert('RGB')
    if size is not None and im.size != tuple(size): im = im.resize(tuple(size), Image.LANCZOS)
    return im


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
