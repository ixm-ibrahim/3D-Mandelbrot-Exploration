# -*- coding: utf-8 -*-
"""slide_common.py : what frames.py, make_page.py, make_gif.py and make_sheet.py share.

    python slide_common.py      the three tests of the words against the facts, printed and kept in looks\\words_test.txt

  the slide's fixed words (HEADING, UNDER, STAGE_BUTTON, the lines' texts, the lettering in the pictures, PLAY, FRACTALS)
  NAME                      the beginning of the results' names: NAME-slide.html, NAME-<fractal>.gif, NAME-sheet.png
  STAGES                    the numbers of the six steps: 0 the opening picture, 1 to 5 the five steps
  STILL                     the steps whose button shows one frame and plays nothing (step 0 alone)
  BY_FRACTAL                the steps whose line differs from fractal to fractal (step 4 alone)
  HOLD_MS                   how long the last frame of each step stays
  OPTIONS                   the keys of the twelve options in the order of the lists: 'circle', the five picks, the six pairs
  read_facts()              -> the facts of the twelve options for each fractal, as ..\\shapes8\\facts8.json holds them,
                            kept under each option's KEY (the file's 'options' says which number is which key)
  tests(F)                  -> what the three tests (a), (b), (c) of the words against the facts find
  step4(F[k])               -> what step 4 says and shows for a fractal (the timeline's "facts")
  stage_line(n, facts)      -> the line under the picture for step n and those facts
  line_parts(text)          -> (the bold beginning of a line with its mark, the rest of the line)
  parse_args(argv)          -> (frames folder, folder for the results, set of flags, dict of options)
  page_script()             -> page_script.js as it goes into the page (its comments left out)
  load_timeline(folder, k)  -> the timeline of fractal k with the full paths of its frames and its six lines, checked
  schedule(T)               -> [(frame index, step, milliseconds)] of one play from step 0 to the end of step 5
  font(px, bold), wrap_rich(...), draw_rich(...)   text for the pictures

The words against the facts, FIRST (the plan of the slide asks for it before the words are taken as they stand):
  (a) does any option of the whole circle (never reset, and the five picks) have a body with a waist on its cut, for any fractal?
      Then step 3's second sentence is wrong and LINE_3_ELSE takes the place of LINE_3_GIVEN.
  (b) is there an option and a fractal where every body of the cut has a waist? Then the second sentence under the
      heading is wrong and UNDER_ELSE takes the place of UNDER_GIVEN.
  (c) step 2's four words (rounded, pointed, a block, in pieces): is each seen in at least one of the twelve shapes of
      each fractal? By numbers: word_of below, one rule for every option and fractal. (And by eye: the report.)
The tests run when this file is read; UNDER and LINE_3 are the texts they leave standing. The rule of the waist can
be read two ways: as the plan of the slide writes it (a body's 'as_written' in pairshape's facts: no test of size or joining, so
it also marks specks, hairlines and crumbs that float) and with the three additions of the shape maker (a body's
'waist': only what is joined to its body and more than a speck wide). Step 4's line and its labels say what stands
on a body, so they go by 'waist'. For the two sentences that have another one beside them (under the heading, step 3)
ONE rule decides, the same for both (stands_of): the given sentence is written when it holds whichever way the rule is
read; if it does not and the other sentence holds both ways, the other one is written; if neither holds both ways the
given one stays, and that is said. (So: under the heading the other sentence, since by the rule as the plan of the slide writes
it every body of the Basilica's cut carries a bulb with three of the six pairs, the smallest of them a small one, and
"only here and there" is true either way. Step 3 as given: what the rule as written marks with the whole circle are
hairlines of 1 to 3 points on Twisted, which the other sentence would call bulbs.)

Step 4 (step4 below; one rule for every pair and fractal). The pair whose cut is shown is the first pair in the
list's order that has a body with a waist; if no pair has one, the last pair of the list. The line is chosen by the
widest of what stands above a waist on that cut ('bulb_points': its width in finished points of the side picture):
  BULB_FROM points or more   'bulb'     LINE_4_BULB, then LINE_4_ON where the top of that widest bulb is the cut-off
                                        height (at_cut below), else LINE_4_TOP with its top to two places;
                                        the label LABEL_BULB at each bulb of LABEL_FROM points or more
  less                       'pieces'   LINE_4_PIECES; ONE label LABEL_PIECES, at that widest one
  no body with a waist       'none'     LINE_4_NONE; no label
A label's line ends at the waist of its body (the fact 'waist_at').

The timeline of a fractal (timeline_<k>.json, written by frames.py):
  {"size": [w, h], "fps": 12, "frames": [names in play order], "stages": [{"n": 0, "first", "last"}, ... {"n": 5, ...}],
   "hold_ms": {"0": ..., "5": ...},
   "facts": {"key": the key of the pair whose cut step 4 shows (for scripts only: never on a page or a picture),
             "shown": that pair's number 1..6 in the list (its place: for telling, never for comparing),
             "word": that pair's entry of the list, "kind": 'bulb', 'pieces' or 'none' (see above),
             "widest": the width in points of the widest bulb of that cut (null: none), "top": the top of that widest
             bulb (null: none), "at_cut": is that top the cut-off height (null: none),
             "labels": [[the label's words, [across, down] of the waist its line ends at], ...]}}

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
import picks as P

DEFAULT_FRAMES = os.path.join(HERE, 'frames')
FACTS_FILE = os.path.join(HERE, '..', 'shapes8', 'facts8.json')

NAME = 'on-to-part-c'
HEADING = 'Part B gives bodies. Bulbs on top, the next wish, are part C\'s'
UNDER_GIVEN = 'Following a point\'s circle grows the flat fractal into a solid, in twelve ways. In none of them does a bulb stand on every body, as the second wish asks.'
UNDER_ELSE = 'Following a point\'s circle grows the flat fractal into a solid, in twelve ways. Bulbs on top of the bodies, the second wish, appear only here and there.'
PLAY = 'Play'
STAGE_BUTTON = {0: 'What we want', 1: '1 What part B gives', 2: '2 With the choices', 3: '3 What is missing', 4: '4 A first sign', 5: '5 Part C'}

LINE_0 = 'What we want, from slide 1: the flat fractal grown into a solid, in three wishes.'
LINE_1 = ('1. Part B: a point in space gets a sphere, and its circle is followed. What is kept is a solid with one body for each bulb, the same above and below. '
          'Beside it the first wish: its bodies are rounded, these are pointed.')
LINE_2 = '2. A reset after each iteration, and what it keeps, changes the bodies: rounded, pointed, a block, in pieces. Slide 9 shows all twelve.'
LINE_3_GIVEN = '3. The second wish: smaller bulbs on top of the bodies and underneath. With the whole circle nothing ever stands on a body.'
LINE_3_ELSE = '3. The second wish: smaller bulbs on top of the bodies and underneath. With the whole circle a bulb stands on a body only here and there.'
LINE_4_BULB = ('4. With two points a bulb can stand on a body. Here, with %(word)s: above the big bodies of this cut the outline narrows and widens again '
               'into a bulb.')
LINE_4_ON = 'The largest goes on above the picture.'               # after LINE_4_BULB where the top of the widest bulb is the cut-off height
LINE_4_TOP = 'The largest is %(top)s high at its top.'             # after LINE_4_BULB where that top lies inside the picture
LINE_4_PIECES = ('4. With two points something can stand on a body. Here, with %(word)s: above the top of the big body stand small pieces, joined to it '
                 'by a hair at most. A first sign, not yet a bulb.')
LINE_4_NONE = ('4. With two points and this fractal no bulb stands on a body in any of the six shapes. Here, with %(word)s, the outline stays close to '
               'the shape of slide 6.')
LINE_5 = '5. Part C takes up the second wish: where a bulb on top of a body comes from, and how to get one on every body.'

# the lettering inside the pictures
LETTER_WISHES = ('1. Inflation', '2. Vertical bulbs', '3. Surface bulbs')      # step 0, above the three wishes
LETTER_B = 'part B: the whole circle, never reset'                             # step 1, above the left picture
LETTER_FIRST = 'the first wish'                                                # step 1, above the right picture
LETTER_CUT = 'part B, cut through the middle'                                  # step 3, above the left picture
LETTER_SECOND = 'the second wish'                                              # step 3, above the right picture
LABEL_BULB = 'a bulb on a body'                                                # step 4, its line ends at the waist
LABEL_PIECES = 'small pieces above the body'                                   # step 4 where the widest bulb is under BULB_FROM points; its line ends at the waist too
LETTER_NEXT = 'the next wish: vertical bulbs'                                  # step 5, above the picture

WORDS_2 = ('rounded', 'pointed', 'a block', 'in pieces')                       # step 2's four words, as LINE_2 has them

FRACTALS = [(0, 'Basilica', 'basilica'), (1, 'Rabbit', 'rabbit'), (3, 'Twisted', 'twisted')]     # k, the button's word, the file's word
STAGES = (0, 1, 2, 3, 4, 5)
STILL = (0,)                                 # a press on this button shows the step's one frame and plays nothing
BY_FRACTAL = (4,)                            # the steps whose line differs from fractal to fractal
HOLD_MS = {0: 2500, 1: 2500, 2: 2500, 3: 2500, 4: 2500, 5: 4000}      # how long the last frame of each step stays
MARKS = '.,:;!?'
INK = (31, 35, 40)
PAPER = (255, 255, 255)

NEVER_RESET = 'circle'                       # the key of the whole circle, never reset: the shape of slides 4 to 6
WHOLE_CIRCLE = (NEVER_RESET,) + tuple(P.PICKS)      # the options that follow the whole circle: never reset, and the five picks (keys)
TWO_POINTS = tuple(Q.PAIRS)                  # the six pairs, in the list's order (keys)
OPTIONS = WHOLE_CIRCLE + TWO_POINTS          # the twelve options in the order of the lists (the shared script's OPTIONS)
PIECES_FROM = 0.05                           # 'gaps' from which a shape is in pieces (slide 8's line about a part hanging above a gap begins there)
BLOCK_FROM = 0.5                             # a shape that goes on is a block when more than this share of its spots stand up to the cut-off
ROUND_FROM = 1.25                            # see word_of: half way from a cone (1) to a dome with a parabola's outline (1.5)
BULB_FROM = 40.0                             # step 4: the widest bulb of the shown cut is this many finished points wide or more: the line speaks of a bulb
LABEL_FROM = 20.0                            # step 4, where the line speaks of a bulb: a bulb this wide or wider gets the label LABEL_BULB

assert set(STAGE_BUTTON) == set(HOLD_MS) == set(STAGES) and len(TWO_POINTS) == 6 and len(set(OPTIONS)) == 12
for _w in WORDS_2: assert _w in LINE_2, _w


def opt_told(option):
    """an option for the reports' lines (never for a page): its key, with its number in the list's order beside it"""
    return '%s (number %d)' % (option, OPTIONS.index(option))


def two(x):
    """a counted number as the lines say it: rounded to two places"""
    return '%.2f' % float(x)


# ---------------------------------------------------------------------------------------------- the facts, the tests
def read_facts(path=FACTS_FILE):
    """-> {k: {the option's key: its facts}} as pairshape wrote them (pairshape.facts, for every option and fractal).
    The file keeps the facts under each option's number and says in 'options' which key each number is: an option's
    facts are found by its KEY. A file without 'options', or of other options than this slide's twelve, is refused."""
    if not os.path.isfile(path): raise SystemExit('the facts of the shapes are not there: %s (python pairshape.py, one folder up, writes them)' % path)
    with open(path, encoding='utf-8') as fh: J = json.load(fh)
    keys = J.get('options')
    if not isinstance(keys, list) or sorted(keys) != sorted(OPTIONS):
        raise SystemExit('%s does not say which option each of its numbers is, or names other options than %s (python pairshape.py, one folder up, writes it anew)' % (path, ', '.join(OPTIONS)))
    return {k: {key: J['facts'][str(k)][str(keys.index(key))] for key in OPTIONS} for k, name, word in FRACTALS}


def with_bulb(f):
    """the bodies of an option's cut on which something stands: those with a waist"""
    return [b for b in f['bodies'] if b.get('waist') is not None]


def at_cut(b):
    """is the top of what stands above the body's waist the cut-off height? The body is kept at the cut's highest
    height (the fact 'goes_on') and what stands above its waist reaches the body's highest kept height ('bulb_top' is
    the body's 'top'): that bulb goes on above the picture, its top is not seen"""
    return bool(b['goes_on']) and float(b['bulb_top']) >= float(b['top'])


def step4(Fk):
    """what step 4 says and shows for a fractal with the facts Fk of its twelve options (by key). One rule for every
    pair and fractal: shown is the first pair in the list's order that has a body with a waist, or the last pair of
    the list if none has one; the line and the labels go by the widest bulb of that cut (see the head)."""
    shown = next((pair for pair in TWO_POINTS if with_bulb(Fk[pair])), TWO_POINTS[-1])
    w = with_bulb(Fk[shown])
    out = {'key': shown, 'shown': TWO_POINTS.index(shown) + 1, 'word': Q.WORD[shown], 'kind': 'none', 'widest': None, 'top': None, 'at_cut': None, 'labels': []}
    if w:
        big = max(w, key=lambda b: float(b['bulb_points']))                  # the widest (of equally wide ones the first along the cut)
        out.update({'widest': float(big['bulb_points']), 'top': float(big['bulb_top']), 'at_cut': at_cut(big)})
        if out['widest'] >= BULB_FROM:
            out['kind'] = 'bulb'; out['labels'] = [[LABEL_BULB, [float(v) for v in b['waist_at']]] for b in w if float(b['bulb_points']) >= LABEL_FROM]
        else:
            out['kind'] = 'pieces'; out['labels'] = [[LABEL_PIECES, [float(v) for v in big['waist_at']]]]
    return out


def fullness(f, f0):
    """how full a shape with a top is: its volume as a multiple of the volume the pointed shape of slides 4 to 6 (the
    whole circle, never reset: facts f0) would have if it were stretched to the same highest height. That shape
    itself: 1. A cone made into a dome with a parabola's outline: 1.5."""
    return float(f['volume']) / (float(f['top']) / float(f0['top']))


def word_of(f, f0):
    """which of step 2's four words the numbers give a shape (one rule for every option and fractal), or None:
      'in pieces'   over a twentieth or more of its spots the kept heights are not one unbroken stretch from the plate
      'a block'     it goes on above the picture, and over more than half of its spots it stands up to the cut-off
      'rounded'     it has a top and is at least ROUND_FROM times as full as the pointed shape of the same height
      'pointed'     it has a top and is less full than that
      None          it goes on above the picture over less than half of its spots, and is not in pieces"""
    if f['gaps'] >= PIECES_FROM: return 'in pieces'
    if f['top'] is None: return 'a block' if f['at_cut'] > BLOCK_FROM else None
    return 'rounded' if fullness(f, f0) >= ROUND_FROM else 'pointed'


def tests(F):
    """the three tests of the words against the facts F (read_facts; every option by its key). -> a dict:
      'a'  [(k, option)] : the options of the whole circle that have a body with a waist  (empty: LINE_3_GIVEN stands)
      'b'  [(k, option)] : the options where every body of the cut has a waist            (empty: UNDER_GIVEN stands)
      'c'  {k: {word: [options]}} by word_of;  'c_missing' [(k, word)] : words no shape of the fractal has
      'a_written', 'b_written' : the same two with the rule of the waist as the plan of the slide wrote it (a body's 'as_written')
      'lines' : all of it as text (an option as its key, its number in the list's order beside it)"""
    name = {k: n for k, n, w in FRACTALS}; lines = []
    def waist(b): return b.get('waist') is not None
    def written(b): return b.get('as_written') is not None
    a = [(k, o) for k in F for o in WHOLE_CIRCLE if any(waist(b) for b in F[k][o]['bodies'])]
    aw = [(k, o) for k in F for o in WHOLE_CIRCLE if any(written(b) for b in F[k][o]['bodies'])]
    b_ = [(k, o) for k in F for o in OPTIONS if F[k][o]['bodies'] and all(waist(b) for b in F[k][o]['bodies'])]
    bw = [(k, o) for k in F for o in OPTIONS if F[k][o]['bodies'] and all(written(b) for b in F[k][o]['bodies'])]
    some = [(k, o) for k in F for o in OPTIONS if any(waist(b) for b in F[k][o]['bodies'])]              # a bulb on some body, anywhere among the twelve
    some_w = [(k, o) for k in F for o in OPTIONS if any(written(b) for b in F[k][o]['bodies'])]
    c = {k: {w: [o for o in OPTIONS if word_of(F[k][o], F[k][NEVER_RESET]) == w] for w in WORDS_2} for k in F}
    missing = [(k, w) for k in F for w in WORDS_2 if not c[k][w]]

    def told(pairs_): return ', '.join('%s %s' % (name[k], opt_told(o)) for k, o in pairs_) or 'none'
    def points(k, o): return ' / '.join(('%.1f' % b['as_written']['bulb_points']) if written(b) else '-' for b in F[k][o]['bodies'])
    # which sentence stands: (does the given one hold with the additions, as written; does the other one, likewise)
    st_a = stands_of(not a, not aw, bool(a), bool(aw)); st_b = stands_of(not b_, not bw, bool(some), bool(some_w))
    said = {'given': 'stands as given: it holds whichever way the rule of the waist is read', 'other': 'does NOT hold both ways and the other sentence does: the other sentence is written',
            'given, not both ways': 'stands as given, though it holds only with the shape maker\'s additions: the other sentence does not hold both ways either'}
    lines.append('The twelve options by key, in the order of the lists (number 0 to 11; the small pictures show 1 to 12): %s.' % ', '.join(OPTIONS))
    lines.append('(a) a body with a waist on the cut of an option of the whole circle (%s): %s.' % (', '.join(WHOLE_CIRCLE), told(a)))
    lines.append('    By the rule as the plan of the slide wrote it (no test of size or joining): %s.' % (', '.join('%s %s (what it marks is %s points wide)' % (name[k], opt_told(o), points(k, o)) for k, o in aw) or 'none'))
    lines.append('    Step 3\'s second sentence %s.' % said[st_a])
    lines.append('(b) every body of the cut has a waist: %s.' % told(b_))
    lines.append('    By the rule as the plan of the slide wrote it: %s.' % (', '.join('%s %s (%s points wide)' % (name[k], opt_told(o), points(k, o)) for k, o in bw) or 'none'))
    lines.append('    A waist on some body, anywhere among the twelve: with the additions %d of the 36, as written %d.' % (len(some), len(some_w)))
    lines.append('    The second sentence under the heading %s.' % said[st_b])
    lines.append('    Bodies with a waist, by fractal and pair: ' + '; '.join('%s %s: %d of %d' % (name[k], opt_told(o), len(with_bulb(F[k][o])), len(F[k][o]['bodies']))
                                                                        for k in F for o in OPTIONS if with_bulb(F[k][o])) + '.')
    lines.append('(c) step 2\'s four words by the numbers of the shapes (one rule for every option and fractal):')
    for k in F:
        lines.append('    %-8s  ' % name[k] + ';  '.join('%s: %s' % (w, ', '.join(c[k][w]) or 'NONE') for w in WORDS_2)
                     + ';  no word: %s' % (', '.join(o for o in OPTIONS if word_of(F[k][o], F[k][NEVER_RESET]) is None) or 'none'))
        lines.append('              how full the shapes with a top are (the pointed shape of slides 4 to 6: 1; rounded from %.2f): ' % ROUND_FROM
                     + ', '.join('%s: %.2f' % (o, fullness(F[k][o], F[k][NEVER_RESET])) for o in OPTIONS if F[k][o]['top'] is not None and F[k][o]['gaps'] < PIECES_FROM))
    lines.append('    %s' % ('Each of the four words is the word of at least one shape of each fractal.' if not missing
                             else 'NOT the word of any shape: ' + ', '.join('%s: %s' % (name[k], w) for k, w in missing)))
    return {'a': a, 'b': b_, 'c': c, 'c_missing': missing, 'a_written': aw, 'b_written': bw, 'some': some, 'some_written': some_w,
            'stands_a': st_a, 'stands_b': st_b, 'lines': lines}


def stands_of(given_added, given_written, other_added, other_written):
    """which of two sentences is written, by ONE rule for step 3's line and for the text under the heading. Each
    argument: does the sentence hold when the rule of the waist is read with the shape maker's additions / as the
    plan of the slide writes it. -> 'given' (the given sentence holds both ways), 'other' (it does not, the other one does),
    'given, not both ways' (neither holds both ways: the given one stays, and that is said)"""
    if given_added and given_written: return 'given'
    if other_added and other_written: return 'other'
    return 'given, not both ways'


FACTS = read_facts()
FOUND = tests(FACTS)
UNDER = UNDER_ELSE if FOUND['stands_b'] == 'other' else UNDER_GIVEN          # the texts the tests leave standing
LINE_3 = LINE_3_ELSE if FOUND['stands_a'] == 'other' else LINE_3_GIVEN


def stage_line(n, facts):
    """the line under the picture for step n; facts: what step 4 says for the fractal shown (the timeline's "facts")"""
    if n == 0: return LINE_0
    if n == 1: return LINE_1
    if n == 2: return LINE_2
    if n == 3: return LINE_3
    if n == 5: return LINE_5
    kind = facts['kind']; said = {'word': facts['word']}
    if kind == 'none': return LINE_4_NONE % said
    if kind == 'pieces': return LINE_4_PIECES % said
    if kind != 'bulb': raise SystemExit('step 4: no line for the kind %r' % (kind,))
    return LINE_4_BULB % said + ' ' + (LINE_4_ON if facts['at_cut'] else LINE_4_TOP % {'top': two(facts['top'])})


def first_words(line):
    """the line's beginning up to its first mark, the mark left out: '1. Part B'. The step's number with its full
    stop ('1. ') at the very beginning is passed over: its stop is not the mark meant."""
    m = re.match(r'\d+\. ', line); i = m.end() if m else 0
    while i < len(line) and line[i] not in MARKS: i += 1
    if i >= len(line): raise SystemExit('no mark in the line %r' % line)
    return line[:i]


def line_parts(line):
    """a line as (its first words with the mark that ends them, the rest): '1. Part B:' + ' a point in space ...'"""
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
    stages = sorted(({'n': int(s['n']), 'first': int(s['first']), 'last': int(s['last'])} for s in J['stages']), key=lambda s: s['n'])
    if [s['n'] for s in stages] != list(STAGES):
        raise SystemExit('%s: the steps must be %s; found %s' % (path, ', '.join(str(n) for n in STAGES), [s['n'] for s in stages]))
    at = 0
    for s in stages:
        if s['first'] != at or s['last'] < s['first'] or s['last'] >= len(names):
            raise SystemExit('%s: step %d runs from %d to %d; expected it to begin at %d and end before %d' % (path, s['n'], s['first'], s['last'], at, len(names)))
        at = s['last'] + 1
    if at != len(names): raise SystemExit('%s: %d frames listed, the steps cover %d' % (path, len(names), at))
    hold = {int(a): int(b) for a, b in (J.get('hold_ms') or {}).items()}
    for n in STAGES: hold.setdefault(n, HOLD_MS[n])
    fps = float(J.get('fps', 12))
    if not (1 <= fps <= 60): raise SystemExit('%s: fps %s' % (path, fps))
    size = tuple(int(v) for v in J.get('size', Image.open(paths[0]).size))
    facts = J.get('facts')
    if not isinstance(facts, dict) or any(key not in facts for key in ('key', 'shown', 'word', 'kind', 'widest', 'top', 'at_cut', 'labels')):
        raise SystemExit('%s: "facts" (what step 4 says and shows) is missing or of an older build: make the frames anew (python frames.py)' % path)
    if facts['key'] not in TWO_POINTS or facts['word'] != Q.WORD[facts['key']]: raise SystemExit('%s: step 4\'s pair is not one of the list\'s six, or its words are not the list\'s' % path)
    T = {'k': k, 'file': path, 'size': size, 'fps': fps, 'names': names, 'paths': paths, 'stages': stages, 'hold': hold, 'facts': dict(facts)}
    T['lines'] = {n: stage_line(n, T['facts']) for n in STAGES}
    return T


def stage_of(T, i):
    for s in T['stages']:
        if s['first'] <= i <= s['last']: return s['n']
    raise ValueError(i)


def schedule(T):
    """one play from step 0 to the end of step 5: every frame for one beat of the fps, the last frame of a step for its hold"""
    beat = 1000.0 / T['fps']; out = []
    for s in T['stages']:
        for i in range(s['first'], s['last'] + 1):
            out.append((i, s['n'], float(T['hold'][s['n']]) if i == s['last'] else beat))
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


if __name__ == '__main__':
    out = ['The words against the facts (the facts of the twelve options for each fractal: shapes8\\facts8.json, one folder up)'] + FOUND['lines']
    out.append('The text under the heading: %s' % ('as given' if UNDER == UNDER_GIVEN else 'the other sentence'))
    out.append('Step 3\'s line: %s' % ('as given' if LINE_3 == LINE_3_GIVEN else 'the other sentence'))
    name = {k: n for k, n, w in FRACTALS}
    out.append('Step 4 (shown: the first pair in the list\'s order with a body with a waist, the last pair if none has one; the line by the widest bulb of that cut: '
               '%g points or more a bulb, less small pieces; a label "%s" from %g points):' % (BULB_FROM, LABEL_BULB, LABEL_FROM))
    for k in FACTS:
        f4 = step4(FACTS[k])
        out.append('Step 4, %s: shown %s; %s; %s' % (name[k], opt_told(f4['key']),
                   'no body with a waist' if f4['kind'] == 'none' else 'bodies with a waist: %s; the widest %.1f points, its top %.4f, %s'
                   % (', '.join('%.1f points wide (top %.4f)' % (b['bulb_points'], b['bulb_top']) for b in with_bulb(FACTS[k][f4['key']])), f4['widest'], f4['top'],
                      'the cut-off height' if f4['at_cut'] else 'inside the picture'),
                   'labels: %s' % (', '.join('"%s" at (%.1f, %.1f)' % (t, x, y) for t, (x, y) in f4['labels']) or 'none')))
        out.append('    %s' % stage_line(4, f4))
    print('\n'.join(out))
    os.makedirs(os.path.join(HERE, 'looks'), exist_ok=True)
    with open(os.path.join(HERE, 'looks', 'words_test.txt'), 'w', encoding='utf-8') as fh: fh.write('\n'.join(out) + '\n')
    sys.exit(0)
