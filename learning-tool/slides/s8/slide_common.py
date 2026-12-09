# -*- coding: utf-8 -*-
"""slide_common.py : what frames.py, make_page.py, make_gif.py and make_sheet.py share.

  the slide's fixed words (HEADING, UNDER, LIST_WORD, STAGE_BUTTON, the lines' texts, PLAY, FRACTALS)
  NAME                      the beginning of the results' names: NAME-slide.html, NAME-<fractal>.gif, NAME-sheet-<fractal>.png
  STAGES                    the numbers of the seven steps; FIXED: the step that is the same for every entry of the
                            list (0); BY_PAIR: the steps that exist once for each entry (1 to 6)
  PAIRS, ENTRIES            the six entries in the list's order (pairs.py's keys, for scripts only) and the list's words
  HOLD_MS                   how long the last frame of each step stays; SLOW_MS: how long a frame of the hops stays
  GIF_ENTRIES               how many entries of the list an animated picture plays (the first three)
  stage_line(n, p, facts)   -> the line under the picture for step n, entry number p and the counted facts of that entry
  column_sentence(facts)    step 3's last sentence, chosen by the kept heights over the starting spot
  shape_sentences(facts), side_sentences(facts), above_sentence(facts)    the sentences chosen by the shape's facts
  places(H, point), kept_height(H, point)    with how many places a kept height is written, and the height so written
  line_parts(text)          -> (the bold beginning of a line with its mark, the rest of the line)
  parse_args(argv)          -> (frames folder, folder for the results, set of flags, dict of options)
  page_script()             -> page_script.js as it goes into the page (its comments left out)
  load_timeline(folder, k)  -> the timeline of fractal k with the full paths of its frames, checked
  schedule(T, entries)      -> [(frame index, step, entry number, milliseconds)] of one play: step 0, then the steps
                               1 to 6 of the first entry, then the steps 1 to 6 of each next entry (all of them, or
                               the first `entries`)
  font(px, bold), wrap_rich(...), draw_rich(...)   text for the pictures

The timeline of a fractal (timeline_<k>.json, written by frames.py):
  {"size": [w, h], "fps": 12, "frames": [names in play order],
   "stages": [{"n": 0, "first", "last"}],                                     the step that is the same for every entry
   "pairs": [ {"key": the entry's key (pairs.py's; a timeline whose keys are not PAIRS in their order is refused),
               "stages": [{"n": 1, "first", "last"}, ... {"n": 6, ...}],      one for each entry, in the list's order
               "facts": {"new": the new point's height, "kept": true / false, "sinks": true / false,
                         "n": iterations until it has flown off (or null),
                         "column": "every" / "inside" / "above" / "gaps", "H": the height up to which a point over
                         the spot is kept without a break (or null),
                         "point": the slides' point's own height, "edge": the height of the picture's upper edge
                         over the spot, "kept_up_to": the upper end of the kept stretch that begins at the plate
                         (or null), "thickest_above": the thickest kept stretch above that one, in finished points
                         of the picture (or null: there is none),
                         "top": the shape's highest height (or null: it goes on above the picture),
                         "outside", "gaps", "bare": three shares of the counted shape (see shape_sentences),
                         "at_cut": the share of the shape's spots kept at the cut-off height,
                         "bodies": how many bodies the cut through the middle has, "bulbs": on how many of them
                         the outline narrows and widens again,
                         "cut_share": of the cut's columns with something kept, the share kept at the cut-off
                         height, "cut_top": the cut's own highest kept height (or null: the cut goes on above
                         the picture)} }, ... ],
   "hold_ms": {"0": ..., "6": ...},                                            how long each step's last frame stays
   "slow": {"ms": 450, "frames": [indexes]}}                                   the frames that stay 450 ms (one hop each)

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
import pairs as Q

DEFAULT_FRAMES = os.path.join(HERE, 'frames')

NAME = 'two-points'
HEADING = 'Two points in place of the circle: the line they lie on decides the shape'
UNDER = ('Only two points of the circle are followed, opposite each other. After each iteration a fresh round sphere is put on the two moved points. '
         'Two points fix that sphere, but which two points of the fresh circle are followed next is a choice. '
         'Choose it in the list under the picture and see the 3D shape it gives.')
LIST_WORD = 'The two points:'
PLAY = 'Play'
STAGE_BUTTON = {0: 'A point', 1: '1 Two points', 2: '2 The reset', 3: '3 Again and again', 4: '4 The shape', 5: '5 From the side', 6: '6 From above'}

LINE_0 = 'A point in space with its sphere and its circle, as on slide 3.'
LINE_1_SIDES = ('1. Only two points of the circle are followed: the two side points. They lie half way between the point of the circle furthest from the '
                'fractal\'s middle and the point nearest to it. One iteration moves both.')
LINE_1_ENDS = '1. Only two points of the circle are followed: the point furthest from the fractal\'s middle and the point nearest to it. One iteration moves both.'
LINE_1_CROSS = ('1. Only two points of the circle are followed: the two on the line across the direction of c. The diamond is c: the place where the '
                'fractal\'s middle goes at the first iteration. One iteration moves both.')
LINE_1_ALONG = ('1. Only two points of the circle are followed: the two on the line along the direction of c. The diamond is c: the place where the '
                'fractal\'s middle goes at the first iteration. One iteration moves both.')
LINE_2_A = ('2. The reset: a fresh round sphere is put on the two moved points, its middle half way between them, its circle through both. '
            'Two points fix it: nothing is picked. Its top, the new point, is %(new)s high.')
LINE_2_B_AGAIN = 'The next two points (open dots) are found on the fresh circle the same way as the first two.'
LINE_2_B_START = 'The next two points (open dots) lie on the fresh circle on the same line as at the start.'
LINE_2_B_SAME = 'The next two points (open dots) lie on the fresh circle on the same line again.'
LINE_3_A = '3. Again and again, a reset after each iteration: the point hops from bulb to bulb. The first six hops are shown.'
LINE_3_B_SINKS = 'In the end it sinks onto the flat plane: it is kept.'
LINE_3_B_KEPT = 'It neither sinks onto the flat plane nor flies off: it is kept.'
LINE_3_B_OFF = 'In the end it gets higher and higher: after %(n)d iterations it has flown off. It is discarded.'
LINE_3_C_EVERY = 'Over this spot a point is kept at every height (the dark line): the height decides nothing.'
LINE_3_C_INSIDE = 'Over this spot a point is kept up to %(H)s high (the dark line) and discarded above it (red): the height decides.'
LINE_3_C_UNDER = 'Over this spot a point is kept up to %(H)s high (the dark line), just under this point, and discarded above it (red): the height decides.'
LINE_3_C_OVER = 'Over this spot a point is kept up to %(H)s high (the dark line), just above this point, and discarded above it (red): the height decides.'
LINE_3_C_HAIR = 'Over this spot a point is kept up to %(H)s high (the dark line) and discarded above it (red), but for a few hair-thin heights further up.'
LINE_3_C_ABOVE = 'Over this spot a point is kept up to %(H)s high, above the picture.'
LINE_3_C_FAR_ABOVE = 'Over this spot a point is kept up to %(H)s high, far above the picture.'
LINE_3_C_GAPS = 'Over this spot a point is kept at the dark heights and discarded at the red ones.'
LINE_4_A = '4. The 3D shape with these two points.'
LINE_4_WHOLE = 'Whole bodies, %(top)s high at most.'
LINE_4_GOES_ON = 'It goes on above the picture (cut off here).'
LINE_4_TIP = 'Only a thin tip of it goes on above the picture (cut off here).'
LINE_4_TOP = 'It is %(top)s high at most.'
LINE_4_OUTSIDE = 'Parts of it stand over places outside the flat fractal.'
LINE_4_GAPS = 'In places a kept part hangs above a gap.'
LINE_4_BARE = 'Parts of the flat fractal have nothing above them.'
LINE_5 = ('5. Cut through the middle, from left to right, and seen from the side. Filled: kept. The blue line is the shape of slide 6, '
          'where the whole circle is followed and nothing is reset.')
LINE_5_WALL = ' The cut runs through a thin wall of the shape: beside it the shape is much lower (step 6 shows it from above).'
LINE_5_CUT = ' This cut itself is %(cut)s high at most; elsewhere the shape goes on above the picture.'
LINE_5_BULB = ' Above a body of this cut the outline narrows and widens again: a smaller part stands on top of the body.'
LINE_6 = '6. Seen from above: the darker, the higher. The thin line is the flat fractal\'s edge.'
LINE_6_OUTSIDE = ' Colour outside the line: points kept over places outside the flat fractal.'

PAIRS = tuple(Q.PAIRS)                       # pairs.py's keys, in the list's order: for scripts only, never shown
ENTRIES = [Q.WORD[key] for key in PAIRS]     # the list's entries
LINE_1 = {'sides': LINE_1_SIDES, 'ends': LINE_1_ENDS, 'sides0': LINE_1_SIDES, 'ends0': LINE_1_ENDS, 'cross': LINE_1_CROSS, 'along': LINE_1_ALONG}      # by key
LINE_2_B = {'sides': LINE_2_B_AGAIN, 'ends': LINE_2_B_AGAIN, 'sides0': LINE_2_B_START, 'ends0': LINE_2_B_START, 'cross': LINE_2_B_SAME, 'along': LINE_2_B_SAME}
assert set(LINE_1) == set(LINE_2_B) == set(PAIRS)

OUTSIDE_LEAST = 0.01                         # the share of the shape's spots outside the flat fractal from which the lines speak of it
GAPS_LEAST = 0.05                            # ... of its spots whose kept heights are not one unbroken stretch from the plate
BARE_LEAST = 0.10                            # ... of the flat fractal's spots with nothing kept above them
TIP_UNDER = 0.001                            # a shape that goes on above the picture over less than this share of its spots: only a thin tip goes on
WALL_CUT_LEAST = 0.25                        # a thin wall on the cut's line: of the cut's columns with something kept, at least this share is kept at the cut-off height ...
WALL_SHAPE_UNDER = 0.02                      # ... while of the whole shape's spots less than this share is
HAIR_UNDER = 1.0                             # a kept stretch thinner than this many finished points of the picture cannot be seen as a stretch
FAR_ABOVE = 2.0                              # "far above the picture": at least this many times the height of the picture's upper edge

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4, 5, 6)
FIXED = (0,)                                 # the step that is the same for every entry of the list
BY_PAIR = (1, 2, 3, 4, 5, 6)                 # the steps that exist once for each entry
HOLD_MS = {0: 1500, 1: 2500, 2: 3000, 3: 3000, 4: 2500, 5: 3000, 6: 3000}      # how long the last frame of each step stays
SLOW_MS = 450                                # how long a frame stays in which one hop comes in
GIF_ENTRIES = 3                              # an animated picture plays the first three entries of the list
MARKS = '.,:;!?'
INK = (31, 35, 40)
PAPER = (255, 255, 255)

assert set(STAGE_BUTTON) == set(HOLD_MS) == set(STAGES) and len(PAIRS) == len(ENTRIES) == 6


def two(x):
    """a counted number as the lines and the labels say it: rounded to two places"""
    return '%.2f' % float(x)


def places(H, point):
    """with how many places a kept height is written: two; three where it and the slides' point's own height read
    alike with two (a point 0.18 high that is discarded beside "kept up to 0.18" reads against itself)"""
    return 3 if two(H) == two(point) else 2


def kept_height(H, point):
    """the height up to which a point over the spot is kept, as the line and the label say it"""
    return '%.*f' % (places(H, point), float(H))


def hair(facts):
    """the kept heights over the spot are several stretches, and every stretch above the one that begins at the plate
    is thinner than one finished point of the picture: the picture shows one dark stretch only"""
    return facts['column'] == 'gaps' and facts['kept_up_to'] is not None and facts['thickest_above'] is not None and float(facts['thickest_above']) < HAIR_UNDER


def column_sentence(facts):
    """step 3's last sentence: how the kept heights over the starting spot lie ('column'), up to which height a point
    is kept ('H'; 'kept_up_to' where the heights are several stretches), the slides' point's own height ('point')
    and the height of the picture's upper edge over the spot ('edge')"""
    col = facts['column']
    if col == 'every': return LINE_3_C_EVERY
    if col == 'above': return (LINE_3_C_FAR_ABOVE if float(facts['H']) >= FAR_ABOVE * float(facts['edge']) else LINE_3_C_ABOVE) % {'H': two(facts['H'])}
    if col == 'gaps' and not hair(facts): return LINE_3_C_GAPS
    H = float(facts['H'] if col == 'inside' else facts['kept_up_to']); point = float(facts['point']); alike = places(H, point) == 3
    if alike and H == point: raise SystemExit('a point is kept up to exactly the point\'s own height %r: no words for that' % H)
    if col == 'gaps':
        if alike: raise SystemExit('hair-thin kept heights above a kept height that reads like the point\'s own (%s): no words for that' % two(H))
        return LINE_3_C_HAIR % {'H': kept_height(H, point)}
    return (LINE_3_C_INSIDE if not alike else LINE_3_C_UNDER if H < point else LINE_3_C_OVER) % {'H': kept_height(H, point)}


def shape_sentences(facts):
    """the sentences of step 4 after its first, chosen by the counted shape's facts ('top': its highest height, or
    None when it goes on above the picture; 'outside', 'gaps', 'bare': three shares; 'at_cut': the share of its
    spots kept at the cut-off height)"""
    top = facts['top']; out_, gaps, bare = float(facts['outside']), float(facts['gaps']), float(facts['bare'])
    if top is not None and out_ < OUTSIDE_LEAST and gaps < GAPS_LEAST and bare < BARE_LEAST: return [LINE_4_WHOLE % {'top': two(top)}]
    if top is not None: out = [LINE_4_TOP % {'top': two(top)}]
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
    """what step 5's line gets after its fixed part, in this order: the thin wall, the cut lower than the shape, a
    body with a waist ('' when none of them applies)"""
    out = ''
    if wall(facts): out += LINE_5_WALL
    if cut_lower(facts): out += LINE_5_CUT % {'cut': two(facts['cut_top'])}
    if int(facts['bulbs']) > 0: out += LINE_5_BULB
    return out


def above_sentence(facts):
    """step 6's second sentence, where points are kept over places outside the flat fractal"""
    return LINE_6_OUTSIDE if float(facts['outside']) >= OUTSIDE_LEAST else ''


def stage_line(n, p, facts):
    """the line under the picture for step n with entry number p (0..5); facts: what the count gave for that entry
    and the fractal shown (the timeline's "facts"). Step 0 has one line for every entry."""
    if n == 0: return LINE_0
    key = PAIRS[p]
    if n == 1: return LINE_1[key]
    if n == 2: return LINE_2_A % {'new': two(facts['new'])} + ' ' + LINE_2_B[key]
    if n == 4: return ' '.join([LINE_4_A] + shape_sentences(facts))
    if n == 5: return LINE_5 + side_sentences(facts)
    if n == 6: return LINE_6 + above_sentence(facts)
    if facts['kept']: b = LINE_3_B_SINKS if facts['sinks'] else LINE_3_B_KEPT
    else: b = LINE_3_B_OFF % {'n': int(facts['n'])}
    return ' '.join((LINE_3_A, b, column_sentence(facts)))


def first_words(line):
    """the line's beginning up to its first mark, the mark left out: '2. The reset'. The step's number with its full
    stop ('2. ') at the very beginning is passed over: its stop is not the mark meant."""
    m = re.match(r'\d+\. ', line); i = m.end() if m else 0
    while i < len(line) and line[i] not in MARKS: i += 1
    if i >= len(line): raise SystemExit('no mark in the line %r' % line)
    return line[:i]


def line_parts(line):
    """a line as (its first words with the mark that ends them, the rest): '2. The reset:' + ' a fresh round sphere ...'"""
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
    if [s['n'] for s in stages] != list(FIXED): raise SystemExit('%s: the steps for every entry must be %s; found %s' % (path, FIXED, [s['n'] for s in stages]))
    pairs = []
    if len(J['pairs']) != len(PAIRS): raise SystemExit('%s: %d entries, %d expected' % (path, len(J['pairs']), len(PAIRS)))
    keys = [q.get('key') for q in J['pairs']]
    if keys != list(PAIRS): raise SystemExit('%s was made with another order of the list (its entries: %s; the list now: %s): make the frames anew' % (path, keys, list(PAIRS)))
    for q in J['pairs']:
        st = parts(q['stages'])
        if [s['n'] for s in st] != list(BY_PAIR): raise SystemExit('%s: the steps of an entry must be %s; found %s' % (path, BY_PAIR, [s['n'] for s in st]))
        pairs.append({'key': q['key'], 'stages': st, 'facts': dict(q['facts'])})
    at = 0
    for s in stages + [s for q in pairs for s in q['stages']]:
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
    T = {'k': k, 'file': path, 'size': size, 'fps': fps, 'names': names, 'paths': paths, 'stages': stages, 'pairs': pairs, 'hold': hold, 'slow': slow}
    T['lines'] = {n: [stage_line(n, p, pairs[p]['facts']) for p in range(len(PAIRS))] for n in STAGES}      # [step][entry number]
    return T


def stage_of(T, n, p):
    """the frames of step n for entry number p: {'n', 'first', 'last'}"""
    if n in FIXED: return T['stages'][FIXED.index(n)]
    return T['pairs'][p]['stages'][BY_PAIR.index(n)]


def stay(T, n, i, last):
    """how long frame i of step n stays in a play: the step's hold on its last frame, 450 ms where a hop comes in, else one beat"""
    if i == last: return float(T['hold'][n])
    if i in T['slow']['frames']: return float(T['slow']['ms'])
    return 1000.0 / T['fps']


def schedule(T, entries=None):
    """one play: step 0, the steps 1 to 6 of the first entry, then the steps 1 to 6 of each next entry (of all of
    them, or of the first `entries`) -> [(frame, step, entry number, ms)]"""
    out = []
    for p in range(len(PAIRS) if entries is None else int(entries)):
        for n in (STAGES if p == 0 else BY_PAIR):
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
