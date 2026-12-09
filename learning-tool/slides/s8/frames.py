# -*- coding: utf-8 -*-
"""frames.py [k ...] [--only 0,12,30] [--check] [--procs n] : the frames of the slide "two points in place of the circle"

    python frames.py              all three fractals (0 the Basilica, 1 the Rabbit, 3 Twisted) from nothing
    python frames.py 1            only the Rabbit
    python frames.py 0 --only 0,10,15     only these frames, as a trial: they go into ftrial\\<k>\\ ; no timeline, no sheet
    python frames.py --check      the checks by numbers (see check below); writes nothing but ftrial\\frames_check.txt
    --procs n                     at most n processes draw at the same time (5 unless given)

What it writes, beside this file:
    frames\\<k>\\f_000.png ...     the frames in play order, 960 x 600, white ground
    timeline_<k>.json             the form is written down in slide_common.py
    shapes\\<k>_<entry's key>_solid.png, _side.png, _above.png, shapes\\facts.json    the three shape pictures of every
                                  entry of the list as they were taken over, and the facts of the counted shapes
                                  (both under the entry's key, never under its number in the list)
    looks\\run_<k>.png            every third frame and each step's last frame on one sheet, numbered

The frames, in play order (COUNTS, the same for the three fractals):
    step 0 (1)    the point with its see-through sphere and its circle
    then for each of the six entries of the list, in the list's order:
    step 1 (10)   the two points come in on the circle with their line and what gives it (2 frames); one iteration
                  in two moves (5 frames, 3 frames): the two dots move, each leaving a thin trace; where the point,
                  its sphere, its circle and the two dots were stays as a pale copy
    step 2 (5)    the fresh round sphere comes up on the two moved points (3 frames), the next two points as open
                  dots on their line (1 frame), two labels (1 frame)
    step 3 (10)   one frame in which the reset's picture goes; six hops, one a frame; the verdict at the starting
                  point; the upright line over the starting spot in two frames, with its label
    step 4 (2)    goes over evenly to the picture of the 3D shape
    step 5 (2)    goes over evenly to the picture of the shape cut through the middle
    step 6 (2)    goes over evenly to the picture of the shape seen from above

The three shape pictures and the shapes' facts come from pairshape.py (one folder up) when its report
shapes8\\_built_shapes8.flag is there, and from standin.py beside this file otherwise; which, is printed and kept in
shapes\\facts.json.

Three numbers that the lines' rules need beyond those facts are read from mend\\more_facts.json (one folder up; made
by mend\\more_facts.py, whose head says how each is counted), by fractal and entry's key: how thick the kept
stretches over the starting spot are that lie above the one beginning at the plate, the share of the cut's columns
kept at the cut-off height, and the cut's own highest kept height. `--check` counts them a second time here and
compares. Without that file, or with one made from other shapes' facts than those of now, the script stops.

THE RULE FOR A SECOND, ENLARGED PICTURE OF THE RESET (one rule for the three fractals and the six entries): where
the fresh circle is less than ROUND_UNDER finished points across, it would be shown a second time, enlarged, in a
round picture. The fresh circle is as big as the new point is high, 2 * (the spot's distance from the fractal's
middle) * (the point's height), the same for the six entries of a fractal: fresh_across(k) gives its width on the
picture. It is not under ROUND_UNDER for any of the three fractals, so no round picture is drawn (and none is
written here: the script stops if the rule ever asks for one).
"""
import os, sys, json, time, math, re, hashlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import more as M
import pairs as Q
import slide_common as S

FRAMES = os.path.join(HERE, 'frames'); LOOKS = os.path.join(HERE, 'looks'); TRIAL = os.path.join(HERE, 'ftrial'); SHAPES = os.path.join(HERE, 'shapes')
FLAG = os.path.join(HERE, '..', 'shapes8', '_built_shapes8.flag')
MORE = os.path.join(HERE, '..', 'mend', 'more_facts.json')      # the numbers the lines' rules need beyond the shapes' facts
FACTS8 = os.path.join(HERE, '..', 'shapes8', 'facts8.json')     # the shapes' facts that file was made from
FPS = 12
SS = B.SS
PAIRS = S.PAIRS
HOPS = 6                             # step 3 shows the point after 0 .. HOPS iterations
VIEWS = {4: 'solid', 5: 'side', 6: 'above'}       # the shape picture each of the last three steps goes over to
OF_C = ('cross', 'along')            # the entries whose line is given by the direction of c
AGAIN = ('sides', 'ends')            # the entries whose line is found again from the fractal's middle after each reset

# ---- the labels in the pictures, one constant per text
LABEL_TWO = 'the two points'                     # step 1, at one of the two dots
LABEL_MIDDLE = 'the fractal\'s middle'           # step 1, at the small cross
LABEL_C = 'c'                                    # step 1, at the small diamond
LABEL_NEW = 'the new point: %.2f high'           # step 2, at the fresh sphere's top
LABEL_NEXT = 'the next two points'               # step 2, at one of the two open dots
LABEL_KEPT = 'kept'                              # step 3, the verdict at the starting point
LABEL_DISCARDED = 'discarded'
LABEL_UP_TO = 'kept up to %.2f'                  # step 3, at the upright line
LABEL_UP_TO_3 = 'kept up to %.3f'                # ... where that height and the point's own read alike with two places
LABEL_EVERY = 'kept at every height'
LABEL_ABOVE = 'kept up to %.2f, above the picture'
LABEL_DARK = 'kept at the dark heights'

# ---- how many frames each part of a step takes, in play order
PARTS = {0: (('still', 1),),
         1: (('come', 2), ('square', 5), ('by c', 3)),
         2: (('fresh', 3), ('next', 1), ('labels', 1)),
         3: (('go', 1), ('hops', HOPS), ('verdict', 1), ('column', 2)),
         4: (('solid', 2),),
         5: (('side', 2),),
         6: (('above', 2),)}
COUNTS = {n: sum(c for _, c in PARTS[n]) for n in S.STAGES}
N_FIXED = sum(COUNTS[n] for n in S.FIXED)
N_PAIR = sum(COUNTS[n] for n in S.BY_PAIR)
NFRAMES = N_FIXED + len(PAIRS) * N_PAIR

# ---- how things are drawn (finished points unless said)
WAS = 0.45                           # the pale copy: how much of the sphere is there where it was (times M.SEE)
WAS_RIM = 0.32                       # ... of its circle
WAS_INK = 0.48                       # ... how dark its point, line and spot are (the stills' faint points)
WAS_DOT = 0.45                       # ... how much of the two dots is there where they started
WAS_LINE = 0.50                      # ... and of the dashed line through them
OLD = 0.55                           # step 2: how much of the first two points' thin line and of the traces stays
DOT_COLOUR = (245, 158, 11)          # the two points: strong amber dots, dark rim
DOT_R = 5.5                          # ... their radius
TRACE = (176, 104, 8)                # the thin trace a moving dot leaves
TRACE_WIDE = 1.6
THIN = 1.3                           # the thin line that gives the two points' line (from the fractal's middle)
DASH = (5.0, 4.0)                    # the thin dashed line through the two points and the spot: drawn, free
DASH_WIDE = 1.5
REACH = 1.30                         # ... it runs this many times the circle's size to either side of the spot
BEYOND = 1.45                        # the line from the fractal's middle through the spot ends this far past the spot
CROSS = 5.5                          # the small cross at the fractal's middle: half its width
DIAMOND = 6.5                        # the small diamond at c: half its width
ROUND_UNDER = 40.0                   # a fresh circle less than this across would be shown a second time, enlarged
LINE_GROUND = 4.4                    # the white line under a label's line where it runs over something drawn
HOP_WIDE = 1.7                       # the line that joins the dots
HOP_HEAD = 9.0                       # ... its arrowhead's length
HOP_ROOM = 2.0                       # ... the room it leaves at a dot's rim
HOP_HEAD_AT = 0.60                   # ... and where on the way its arrowhead's tip stands
NUMBER_PX = 20                       # the small numbers at the dots (the labels' letters are 24)
ABOVE = 12                           # a dot nearer than this to the frame's upper edge, or above it, is shown by an arrow
COLUMN_WIDE = 5.0                    # the upright line over the starting spot
COLUMN_N = 1200                      # ... the heights counted for it, from the plate to the frame's upper edge
COLUMN_LABEL_LOW = 40                # ... its label's line starts at least this far under the frame's upper edge
COUNT_TOP, COUNT_N = 50.0, 5001      # "kept at every height": counted up to this height, at this many heights
SINKS = 0.001                        # "sinks onto the flat plane": lower than this after Q.NIT iterations


# ====================================================================================================== the frames
def stage(n, p=0):
    """(first, last) frame of step n; for the steps 1 to 6 of entry number p"""
    if n in S.FIXED:
        a = sum(COUNTS[m] for m in S.FIXED if m < n); return a, a + COUNTS[n] - 1
    a = N_FIXED + p * N_PAIR + sum(COUNTS[m] for m in S.BY_PAIR if m < n); return a, a + COUNTS[n] - 1


def names(): return ['f_%03d.png' % i for i in range(NFRAMES)]


def where(i):
    """frame i -> (step, entry number or None, the part's name, the frame's number inside the part from 0, the part's frames)"""
    if i < N_FIXED: p = None; cands = S.FIXED
    else: p = (i - N_FIXED) // N_PAIR; cands = S.BY_PAIR
    for n in cands:
        a, b = stage(n, p or 0)
        if a <= i <= b:
            j = i - a
            for name, c in PARTS[n]:
                if j < c: return n, p, name, j, c
                j -= c
    raise ValueError('no frame %d' % i)


def slow_frames():
    """the frames that stay S.SLOW_MS: one hop comes in"""
    return [i for i in range(NFRAMES) if where(i)[2] == 'hops']


# ====================================================================================================== the count
def edge_height(k):
    """how high over the fractal's spot the frame's upper edge is"""
    v = B.view3(k); return v.at(B.F[k]['spot'])[1] / (v.u * v.cos)


def fresh_across(k):
    """how many finished points the fresh circle is across on the picture (the same for the six entries)"""
    row = B.F[k]; return 2.0 * (2.0 * abs(complex(row['spot'])) * float(row['height'])) * B.view3(k).pxu


def kept_runs(kp):
    """the unbroken stretches of kept heights in a column: [(index of the lowest, index of the highest)]"""
    ends = np.flatnonzero(np.diff(np.concatenate([[0], np.asarray(kp).astype(np.int8), [0]])))
    return [(int(a), int(b) - 1) for a, b in zip(ends[0::2], ends[1::2])]


_more = {}


def more_facts():
    """mend\\more_facts.json: {fractal's number as text: {entry's key: its numbers}}. Stops when the file is not
    there or was made from other shapes' facts than those of now."""
    if 'facts' not in _more:
        if not os.path.isfile(MORE): raise SystemExit('%s is not there: run python more_facts.py in the folder mend first' % os.path.normpath(MORE))
        with open(MORE, encoding='utf-8') as fh: J = json.load(fh)
        with open(FACTS8, 'rb') as fh: sha = hashlib.sha1(fh.read()).hexdigest()
        if J['made_from']['facts8_sha1'] != sha: raise SystemExit('%s was made from other shapes\' facts than those of now: run python more_facts.py in the folder mend' % os.path.normpath(MORE))
        if J['limits']['r4_heights'] != COLUMN_N: raise SystemExit('%s counts the upright line at %s heights, this script at %d' % (os.path.normpath(MORE), J['limits']['r4_heights'], COLUMN_N))
        _more['facts'] = J['facts']; _more['limits'] = J['limits']
    return _more['facts']


def count(k):
    """what pairs.py gives for the slides' point of fractal k, for each entry of the list: the two points before and
    after one iteration, the new point, the next two points, the point after 0 .. HOPS iterations, whether it is
    kept, and the heights that are kept over its spot.
    'column' says how those heights lie: 'gaps' when, at the COLUMN_N heights from the plate to the picture's upper
    edge, they are not one unbroken stretch from the plate; else 'every' (kept at each of the COUNT_N heights up to
    COUNT_TOP), 'inside' (kept up to H, inside the picture) or 'above' (kept up to H, above the picture's edge).
    'kept_up_to': the upper end of the kept stretch that begins at the plate, as the line and the label say it (H;
    for 'gaps' the finer end from mend\\more_facts.json). 'thickest_above': the thickest kept stretch above that one,
    in finished points of the picture (None when there is none), from the same file."""
    row = B.F[k]; z0, h0, c = complex(row['spot']), float(row['height']), complex(row['c']); edge = edge_height(k)
    out = {'z0': z0, 'h0': h0, 'c': c, 'edge': edge}; more = None if shapes_module()[1] else more_facts()[str(k)]
    for pair in PAIRS:
        d = Q.place(pair, z0, h0, c, z0); zs, hs = Q.path(pair, z0, h0, c, HOPS); ok, what = Q.fate(pair, z0, h0, c)
        nd = complex(Q.line(pair, d['spot'], c, z0)); d['next_line'] = nd
        d['next'] = (d['spot'] + d['height'] * nd, d['spot'] - d['height'] * nd)
        ch, ck = Q.column(pair, z0, c, edge, COLUMN_N); runs = kept_runs(ck); H = None
        if len(runs) != 1 or runs[0][0] != 0:
            col = 'gaps'; H = float(ch[runs[0][1]]) if runs and runs[0][0] == 0 else 0.0
        else:
            lo = hi = None
            if runs[0][1] < COLUMN_N - 1: lo, hi = float(ch[runs[0][1]]), float(ch[runs[0][1] + 1])
            else:
                hh, kp = Q.column(pair, z0, c, COUNT_TOP, COUNT_N)
                if not kp.all():
                    j = int(np.argmin(kp)); lo, hi = max(float(hh[j - 1]), float(ch[-1])), float(hh[j])
                    if hi <= lo: raise SystemExit('%s, entry %d: the coarse count finds a discarded height inside the picture that the fine count does not' % (row['name'], PAIRS.index(pair) + 1))
            if lo is None: col = 'every'
            else:
                for _ in range(40):                                      # the upper end of the unbroken stretch, finer
                    mid = (lo + hi) / 2.0
                    if Q.kept(pair, np.array([z0]), np.array([mid]), c)[0]: lo = mid
                    else: hi = mid
                H = lo; col = 'inside' if H < edge else 'above'
        if col != 'gaps': upto, thick = H, None
        elif more is None: upto, thick = (H if runs and runs[0][0] == 0 else None), None       # the stand-in: nothing counted finer
        else:
            mc = more[pair]['column']
            if len(mc['stretches']) != len(runs): raise SystemExit('%s, %s: %d kept stretches over the spot here, %d in %s' % (row['name'], pair, len(runs), len(mc['stretches']), os.path.normpath(MORE)))
            upto, thick = mc['kept_up_to'], mc['thickest_above']
        out[pair] = {'place': d, 'zs': zs, 'hs': hs, 'kept': bool(ok), 'after': float(what) if ok else None, 'n': None if ok else int(what),
                     'column': col, 'H': H, 'stretches': len(runs), 'col_h': ch, 'col_k': ck, 'kept_up_to': upto, 'thickest_above': thick, 'point': h0, 'edge': edge}
    return out


def shape_facts(F, more=None):
    """what the lines need of the facts of a counted shape (the dict the shapes' module gives for one entry and
    fractal): its highest height (None: it goes on above the picture), the three shares, the share of its spots
    kept at the cut-off height, how many bodies its cut through the middle has and on how many of them a bulb stands
    (the body has a waist); and of that entry's numbers in mend\\more_facts.json (more; None with the stand-in):
    the share of the cut's columns kept at the cut-off height and the cut's own highest kept height (None: the cut
    goes on above the picture)"""
    bodies = list(F.get('bodies') or []); goes_on = F['top'] is None
    return {'top': None if goes_on else float(F['top']), 'outside': float(F['outside']), 'gaps': float(F['gaps']), 'bare': float(F['bare']),
            'at_cut': float(F['at_cut']) if 'at_cut' in F else (1.0 if goes_on else 0.0),
            'bodies': len(bodies), 'bulbs': sum(1 for b in bodies if b.get('waist') is not None),
            'cut_share': 0.0 if more is None else float(more['cut_share_at_cut']), 'cut_top': None if more is None or more['cut_top'] is None else float(more['cut_top'])}


def facts(cs, pair, shape):
    """what the timeline says about an entry: the numbers and the choices of the lines' sentences"""
    q = cs[pair]
    out = {'new': float(q['place']['height']), 'kept': q['kept'], 'sinks': bool(q['kept'] and q['after'] < SINKS), 'n': q['n'], 'column': q['column'], 'H': q['H'],
           'point': q['point'], 'edge': q['edge'], 'kept_up_to': q['kept_up_to'], 'thickest_above': q['thickest_above']}
    out.update(shape); return out


# ====================================================================================================== the shape pictures
def shapes_module():
    """-> (the module that gives the shape pictures and the shapes' facts, True when it is the stand-in)"""
    if os.path.isfile(FLAG):
        import pairshape as PQ
        return PQ, False
    import standin as PQ
    return PQ, True


def prepare_shapes(ks, say=print):
    """takes the three pictures of every entry over into shapes\\ and writes shapes\\facts.json; -> its content"""
    PQ, stand = shapes_module(); os.makedirs(SHAPES, exist_ok=True); path = os.path.join(SHAPES, 'facts.json'); J = {}
    if os.path.isfile(path):
        try:
            with open(path, encoding='utf-8') as fh: J = json.load(fh)
        except Exception: J = {}
    if J.get('standin') != stand: J = {}
    J['standin'] = stand; J.setdefault('facts', {})
    say('the shape pictures of steps 4, 5 and 6 and the shapes\' facts come from %s' % ('the STAND-IN (standin.py): the counted shapes are not there yet' if stand else 'pairshape.py'))
    more = None if stand else more_facts()
    for k in ks:
        t0 = time.time(); J['facts'][str(k)] = {}
        for pair in PAIRS:
            for what in VIEWS.values():
                im = PQ.picture(k, pair, what)
                if isinstance(im, tuple): im = im[0]
                if not isinstance(im, Image.Image): im = Image.fromarray(np.asarray(im))
                im = im.convert('RGB')
                if im.size != B.SIZE: raise SystemExit('the %s picture of %s, fractal %d is %s, not %s' % (what, pair, k, im.size, B.SIZE))
                tmp = os.path.join(SHAPES, '_%d_%s_%s.tmp' % (k, pair, what)); im.save(tmp, format='PNG'); os.replace(tmp, shape_path(k, pair, what))
            J['facts'][str(k)][pair] = shape_facts(PQ.facts(k, pair), None if more is None else more[str(k)][pair])
        say('   %s: %d pictures taken over in %.1f s; the highest places: %s' % (B.F[k]['name'], len(PAIRS) * len(VIEWS), time.time() - t0,
            ', '.join('%s: %s' % (pair, 'goes on' if J['facts'][str(k)][pair]['top'] is None else '%.4f' % J['facts'][str(k)][pair]['top']) for pair in PAIRS)))
    with open(path + '.tmp', 'w', encoding='utf-8') as fh: json.dump(J, fh)
    os.replace(path + '.tmp', path); return J


def shape_path(k, pair, what):
    """where the shape picture of an entry (its key) is kept as it was taken over"""
    return os.path.join(SHAPES, '%d_%s_%s.png' % (k, pair, what))


def shape_picture(k, pair, what):
    return Image.open(shape_path(k, pair, what)).convert('RGB')


# ====================================================================================================== small pieces
def fin(p): return (p[0] / float(SS), p[1] / float(SS))


def point_at(img, v, z, up, ink=1.0, strong=1.0):
    """a point in space as the slides draw it: the dashed line down, its spot, the ringed dot"""
    B.line_down(img, v, z, up, ink=M.LINE_INK * ink, strong=strong, trim=(B.R_POINT, B.R_SPOT))
    B.spot(img, v, z, strong=strong, ink=ink)
    B.point(img, v, z, up, strong=strong, ink=ink)


def round_rim(img, v, k, z, size, strong=1.0):
    """the round circle of the sphere of this size round the flat place z, as a rim, all of it ink"""
    if strong <= 0 or size <= 0: return
    p, _ = M.rim_parts(k, z, size, n=2880); M.rim_line(img, v, p, True, strong)


def hop(img, a, b, head_at=1.0):
    """a thin line from the drawn place a to the drawn place b with a small arrowhead whose tip is at the share
    head_at of the way (1: at b)"""
    ov = B._layer(img); d = ImageDraw.Draw(ov); col = B.INK + (255,)
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    if L < 1e-6: return
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; hd = min(HOP_HEAD * SS, 0.8 * L)
    tip = (a[0] + ux * L * head_at, a[1] + uy * L * head_at)
    d.line([a, b], fill=col, width=int(round(HOP_WIDE * SS)))
    d.polygon([tip, (tip[0] - ux * hd - uy * hd * 0.40, tip[1] - uy * hd + ux * hd * 0.40), (tip[0] - ux * hd + uy * hd * 0.40, tip[1] - uy * hd - ux * hd * 0.40)], fill=col)
    B._put(img, ov, 1.0)


# ====================================================================================================== labels
def text_wide(text, px=24): return B.font(px * SS, False).getlength(text) / float(SS)


def words_box(to, side, tw):
    """the box of a label's words (finished points) for its line's end and side, as base's label draws them"""
    return (to[0] + 2, to[1] - 15, to[0] + 10 + tw, to[1] + 15) if side == 'l' else (to[0] - 10 - tw, to[1] - 15, to[0] - 2, to[1] + 15)


def free_ground(img, extra=()):
    """where a label's words may stand in the frame as it is drawn so far (finished points, [down, across]): white
    there and for M.LABEL_ROOM points around (more.py's rule). extra: boxes that count as drawn."""
    busy = (np.asarray(B.finish(img) if img.mode == 'RGBA' else img) < 250).any(axis=2)
    for x0, y0, x1, y1 in extra: busy[max(0, int(y0)):int(math.ceil(y1)) + 1, max(0, int(x0)):int(math.ceil(x1)) + 1] = True
    return ~ndi.binary_dilation(busy, structure=ndi.generate_binary_structure(2, 2), iterations=M.LABEL_ROOM)


def _crossing(p, q, a, b):
    """do the stretches p-q and a-b cross?"""
    def side(u, w, x): return (w[0] - u[0]) * (x[1] - u[1]) - (w[1] - u[1]) * (x[0] - u[0])
    return side(p, q, a) * side(p, q, b) < 0 and side(a, b, p) * side(a, b, q) < 0


def label_line(L):
    """the line of a found label as a stretch in finished points, from the place it belongs to"""
    return (fin(L['frm']), fin(L['to']))


def _seg_dist(p, q, c):
    """how far the place c lies from the stretch p-q"""
    vx, vy = q[0] - p[0], q[1] - p[1]; L2 = vx * vx + vy * vy
    t = 0.0 if L2 <= 0 else min(1.0, max(0.0, ((c[0] - p[0]) * vx + (c[1] - p[1]) * vy) / L2))
    return math.hypot(c[0] - (p[0] + t * vx), c[1] - (p[1] + t * vy))


def find_label(free, at, text, taken=(), clear=(), r=B.R_POINT, least=M.LINE_LEAST, far=640.0, lines=(), passes=(), steep=True, avoid=(), onward=()):
    """a label for the place `at` (finished points) by more.py's rule: the shortest line of at least `least` points,
    in any direction, to a place where the words have white ground, inside the frame, and do not touch the words in
    `taken` (boxes); the line passes no dot of `clear` ((x, y, radius)), no words of `taken`, no box of `passes`
    (the small numbers) and crosses no line of `lines` (the lines of the labels found before). r: the line starts
    this far from `at` (a dot's rim). steep=False: no line nearer than 30 degrees to upright (a label at the upright
    line: its line would run along that line and its white ground would hide it). avoid: marks ((x, y, radius))
    that no part of the line, from its start on, may come nearer to than their radius (a spot); a mark with a
    direction ((x, y, radius, (dx, dy)): a place on a dashed line) counts only against a line that runs within 30
    degrees of that direction (a label's line may cross a dashed line, it may not run along it). onward: directions
    ((dx, dy), any length) the line may not run within 30 degrees of (a label that starts at a dot where another
    label's line ends: straight on, the two lines would read as one line through the dot, joining the two labels).
    -> {'text', 'frm', 'to', 'side', 'box'} with frm and to in DRAWN points"""
    Hh, Ww = free.shape; tw = text_wide(text); best = None; E = M.LABEL_EDGE; room = M.LABEL_ROOM
    I = np.zeros((Hh + 1, Ww + 1), np.int32); I[1:, 1:] = (~free).cumsum(0).cumsum(1); shut = list(taken) + list(passes)
    for deg in range(0, 360, 3):
        a = math.radians(deg); ux, uy = math.cos(a), -math.sin(a); side = 'l' if ux >= 0 else 'r'; frm = (at[0] + ux * r, at[1] + uy * r)
        if not steep and abs(ux) < 0.4999: continue
        if any(ux * d[0] + uy * d[1] > 0.8659 * math.hypot(d[0], d[1]) for d in onward): continue
        if any(b[0] - 2 < at[0] + ux * s < b[2] + 2 and b[1] - 2 < at[1] + uy * s < b[3] + 2 for b in shut for s in np.arange(r, least, 2.0)): continue
        for dist in np.arange(least, far, 2.0):
            if best is not None and dist >= best[0]: break
            to = (at[0] + ux * dist, at[1] + uy * dist)
            if to[0] < 0 or to[0] > Ww or to[1] < 0 or to[1] > Hh: break
            if any(math.hypot(to[0] - cx, to[1] - cy) < cr for cx, cy, cr in clear): break
            if any(_seg_dist(frm, to, (m[0], m[1])) < m[2] and (len(m) < 4 or abs(ux * m[3][0] + uy * m[3][1]) > 0.866) for m in avoid): break
            if any(b[0] - 2 < to[0] < b[2] + 2 and b[1] - 2 < to[1] < b[3] + 2 for b in shut): break
            if any(_crossing(frm, to, p, q) for p, q in lines): break
            x0, y0, x1, y1 = words_box(to, side, tw)
            if x0 < E or y0 < E or x1 > Ww - E or y1 > Hh - E: continue
            ix0, iy0, ix1, iy1 = int(x0), int(y0), int(math.ceil(x1)) + 1, int(math.ceil(y1)) + 1
            if I[iy1, ix1] - I[iy0, ix1] - I[iy1, ix0] + I[iy0, ix0]: continue
            if any(x0 < b[2] + room and b[0] < x1 + room and y0 < b[3] + room and b[1] < y1 + room for b in taken): continue
            if any(x0 - 2 < m[0] < x1 + 2 and y0 - 2 < m[1] < y1 + 2 for p, q in lines for m in [(p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * s) for s in np.linspace(0.0, 1.0, 25)]): continue
            best = (dist, {'text': text, 'frm': ((at[0] + ux * r) * SS, (at[1] + uy * r) * SS), 'to': (to[0] * SS, to[1] * SS), 'side': side, 'box': (x0, y0, x1, y1)})
            break
    if best is None: raise RuntimeError('no white ground for the label %r' % text)
    return best[1]


def put_label(img, L, ground=0.0, colour=B.INK, strong=1.0):
    """base's label, its words in `colour`. ground: a white line this many finished points wide is laid under the
    label's thin grey line first (it begins 1.5 points after the line's start, clear of a dot's rim), so that the
    line can be followed where it runs over something drawn; on white ground it changes nothing"""
    if strong <= 0: return
    fnt = B.font(24 * SS, False); ov = B._layer(img); d = ImageDraw.Draw(ov); (ax, ay), (bx, by) = L['frm'], L['to']
    n = math.hypot(bx - ax, by - ay)
    if ground > 0 and n > 3 * SS:
        ux, uy = (bx - ax) / n, (by - ay) / n
        d.line([(ax + ux * 1.5 * SS, ay + uy * 1.5 * SS), (bx, by)], fill=B.WHITE + (255,), width=int(round(ground * SS)))
    d.line([(ax, ay), (bx, by)], fill=B.GREY + (255,), width=int(1.4 * SS))
    tw = d.textlength(L['text'], font=fnt); x = bx + 6 * SS if L['side'] == 'l' else bx - 6 * SS - tw
    d.rectangle((x - 4 * SS, by - fnt.size * 0.62, x + tw + 4 * SS, by + fnt.size * 0.62), fill=B.WHITE + (255,))
    d.text((x, by - fnt.size * 0.66), L['text'], fill=tuple(colour) + (255,), font=fnt)
    B._put(img, ov, strong)


# ====================================================================================================== the two points
def dot(img, v, z, strong=1.0, open_=False):
    """one of the two points, on the plate at the flat place z: a strong amber dot with a dark rim; open_: an open
    dot (white, with an amber ring)"""
    if strong <= 0: return
    x, y = v.at(z); r = DOT_R * SS; ov = B._layer(img); d = ImageDraw.Draw(ov)
    if open_:
        d.ellipse((x - r, y - r, x + r, y + r), fill=B.INK + (255,)); r1 = r - 1.0 * SS; r2 = r - 3.6 * SS
        d.ellipse((x - r1, y - r1, x + r1, y + r1), fill=DOT_COLOUR + (255,)); d.ellipse((x - r2, y - r2, x + r2, y + r2), fill=B.WHITE + (255,))
    else: d.ellipse((x - r, y - r, x + r, y + r), fill=DOT_COLOUR + (255,), outline=B.INK + (255,), width=int(2.0 * SS))
    B._put(img, ov, strong)


def flat_line(img, v, a, b, strong=1.0, wide=THIN, dash=None, ink=1.0):
    """a thin line on the plate from the flat place a to the flat place b; dash: (drawn, free) in finished points,
    counted from a"""
    if strong <= 0: return
    (ax, ay), (bx, by) = v.at(a), v.at(b); L = math.hypot(bx - ax, by - ay)
    if L < 1e-6: return
    ov = B._layer(img); d = ImageDraw.Draw(ov); col = B.faint(B.INK, ink) + (255,); w = max(1, int(round(wide * SS)))
    if dash is None: d.line([(ax, ay), (bx, by)], fill=col, width=w)
    else:
        on, off = dash[0] * SS, dash[1] * SS; ux, uy = (bx - ax) / L, (by - ay) / L; t = 0.0
        while t < L:
            e = min(t + on, L); d.line([(ax + ux * t, ay + uy * t), (ax + ux * e, ay + uy * e)], fill=col, width=w); t += on + off
    B._put(img, ov, strong)


def middle_mark(img, v, strong=1.0):
    """the fractal's middle: a small cross on the plate"""
    if strong <= 0: return
    x, y = v.at(0j); s = CROSS * SS; ov = B._layer(img); d = ImageDraw.Draw(ov)
    for w, col in ((4.8, B.WHITE), (2.2, B.INK)):
        d.line([(x - s, y - s), (x + s, y + s)], fill=col + (255,), width=int(round(w * SS))); d.line([(x - s, y + s), (x + s, y - s)], fill=col + (255,), width=int(round(w * SS)))
    B._put(img, ov, strong)


def c_mark(img, v, c, strong=1.0):
    """c: a small diamond on the plate"""
    if strong <= 0: return
    x, y = v.at(c); ov = B._layer(img); d = ImageDraw.Draw(ov)
    for s, col in ((DIAMOND + 1.6, B.WHITE), (DIAMOND, B.INK)):
        s *= SS; d.polygon([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], fill=col + (255,))
    B._put(img, ov, strong)


def gives_line(img, v, cs, pair, z, h, strong=1.0):
    """what gives the two points' line at the spot z of a sphere h big: for the entries of c the thin line from the
    fractal's middle to c; for the others the thin line from the fractal's middle through the spot to a little
    beyond the circle"""
    if pair in OF_C: flat_line(img, v, 0j, cs['c'], strong)
    else: flat_line(img, v, 0j, z + BEYOND * h * (z / abs(z)), strong)


def marks(img, v, cs, pair, strong=1.0):
    middle_mark(img, v, strong)
    if pair in OF_C: c_mark(img, v, cs['c'], strong)


def mark_place(v, cs, pair):
    """where the lettered mark of an entry stands (finished points) and its lettering: the small diamond at c for
    the entries of c, the small cross at the fractal's middle for the others"""
    return (fin(v.at(cs['c'])), LABEL_C, DIAMOND) if pair in OF_C else (fin(v.at(0j)), LABEL_MIDDLE, CROSS)


def moved_places(k, cs, pair, sq, mv):
    """where the two points are at the moment (sq, mv) of the iteration, in slide 3's two moves"""
    return tuple(complex(B.moved(k, a, sq, mv, about=cs['z0'])) for a in cs[pair]['place']['before'])


def trace(img, v, k, cs, pair, sq, mv, strong=1.0):
    """the thin traces the two points have left from where they started to where they are at the moment (sq, mv)"""
    if strong <= 0 or (sq <= 0 and mv <= 0): return
    ov = B._layer(img); d = ImageDraw.Draw(ov)
    for a in cs[pair]['place']['before']:
        pts = [B.moved(k, a, float(x), 0.0, about=cs['z0']) for x in np.linspace(0.0, sq, max(2, int(round(80 * sq)) + 1))]
        if mv > 0: pts.append(B.moved(k, a, 1.0, mv, about=cs['z0']))
        d.line(v.pts(np.array(pts)), fill=TRACE + (255,), width=int(round(TRACE_WIDE * SS)), joint='curve')
    B._put(img, ov, strong)


def start_things(img, v, k, cs, pair, a=1.0, copy=0.0):
    """the point with its sphere and its circle, the two points as dots on the circle and the dashed line through
    them and the spot. a: how much of the dots and their line is there (they come in); copy: 0 as they stand,
    1 as the pale copy that stays where they were"""
    z0, h0 = cs['z0'], cs['h0']; d = cs[pair]['place']; ln = d['line']
    def pale(x): return 1.0 + (x - 1.0) * copy
    M.sphere(img, v, z0, h0, pale(WAS)); round_rim(img, v, k, z0, h0, pale(WAS_RIM))
    flat_line(img, v, z0 - REACH * h0 * ln, z0 + REACH * h0 * ln, a * pale(WAS_LINE), wide=DASH_WIDE, dash=DASH)
    point_at(img, v, z0, h0, ink=pale(WAS_INK))
    for z in d['before']: dot(img, v, z, a * pale(WAS_DOT))


def step1_picture(img, v, k, cs, pair, a=1.0, sq=0.0, mv=0.0, copy=0.0, info=None):
    """the picture of step 1 without its labels: the plate, what gives the line (the thin line and its mark), the
    start (start_things), the traces and the two moving dots at the moment (sq, mv) of the iteration"""
    z0, h0 = cs['z0'], cs['h0']
    B.plate(img, v); gives_line(img, v, cs, pair, z0, h0, a); marks(img, v, cs, pair, a)
    start_things(img, v, k, cs, pair, a, copy)
    trace(img, v, k, cs, pair, sq, mv)
    now = moved_places(k, cs, pair, sq, mv)
    if sq > 0 or mv > 0:
        for z in now: dot(img, v, z)
    if info is not None: info['dots'] = [fin(v.at(z)) for z in now]


def step2_picture(img, v, k, cs, pair, t=1.0, nx=0.0, info=None):
    """the picture of step 2 without its labels: step 1's last picture going pale (the thin line, the traces), the
    fresh round sphere on the two moved points (t: how much of it is there), and the next two points as open dots
    on their dashed line (nx), with the thin line from the fractal's middle where they are found again from it"""
    z0, h0 = cs['z0'], cs['h0']; d = cs[pair]['place']; zn, hn = d['spot'], d['height']; nd = d['next_line']
    B.plate(img, v); gives_line(img, v, cs, pair, z0, h0, 1.0 + (OLD - 1.0) * t)
    if pair in AGAIN: gives_line(img, v, cs, pair, zn, hn, nx)
    marks(img, v, cs, pair)
    start_things(img, v, k, cs, pair, 1.0, 1.0)
    trace(img, v, k, cs, pair, 1.0, 1.0, 1.0 + (OLD - 1.0) * t)
    M.sphere(img, v, zn, hn, t); round_rim(img, v, k, zn, hn, t)
    flat_line(img, v, zn - REACH * hn * nd, zn + REACH * hn * nd, nx, wide=DASH_WIDE, dash=DASH)
    B.line_down(img, v, zn, hn, strong=t, ink=M.LINE_INK, trim=(B.R_POINT, B.R_SPOT)); B.spot(img, v, zn, strong=t)
    for z in d['after']: dot(img, v, z)
    for z in d['next']: dot(img, v, z, nx, open_=True)
    B.point(img, v, zn, hn, strong=t)
    if info is not None:
        info['dots'] = [fin(v.at(z)) for z in d['after']]; info['open'] = [fin(v.at(z)) for z in d['next']]
        info['fresh'] = {'middle': zn, 'height': hn, 'through': [abs(z - zn) for z in d['after']], 'next': [abs(z - zn) for z in d['next']]}


_step12 = {}


def step1_labels(k, cs, pair):
    """the two labels of step 1, found once on the picture that holds everything the step ever shows (the start as
    it stands, the traces, the moved dots), so that they keep their places through the step: `the two points` at
    that one of the two dots which gives the shorter line, and the mark's lettering"""
    if (1, k, pair) in _step12: return _step12[(1, k, pair)]
    v = B.view3(k); img = B.frame(); info = {}; step1_picture(img, v, k, cs, pair, 1.0, 1.0, 1.0, 0.0, info); free = free_ground(img)
    d = cs[pair]['place']; start = [fin(v.at(z)) for z in d['before']]; top = fin(v.at(cs['z0'], cs['h0'])); at, text, mr = mark_place(v, cs, pair)
    discs = [(x, y, DOT_R + 3.0) for x, y in start + info['dots']] + [(top[0], top[1], B.R_POINT + 3.0), (at[0], at[1], mr + 3.0)]
    def but(p): return [c for c in discs if math.hypot(c[0] - p[0], c[1] - p[1]) > 1.0]
    found = []
    for s in start:
        try: found.append(find_label(free, s, LABEL_TWO, [], but(s), r=DOT_R + 0.5))
        except RuntimeError: pass
    if not found: raise RuntimeError('no white ground for the label %r' % LABEL_TWO)
    Lt = min(found, key=lambda L: math.hypot(L['to'][0] - L['frm'][0], L['to'][1] - L['frm'][1]))
    Lm = find_label(free, at, text, [Lt['box']], but(at), r=mr + 1.5, lines=[label_line(Lt)])
    _step12[(1, k, pair)] = (Lt, Lm); return _step12[(1, k, pair)]


def step2_labels(k, cs, pair):
    """the two labels of step 2's last frame, found on that frame: the new point's height at the fresh sphere's top,
    and `the next two points` at that one of the two open dots which gives the shorter line. No line runs over the
    spot under the new point or along its dashed line"""
    if (2, k, pair) in _step12: return _step12[(2, k, pair)]
    v = B.view3(k); img = B.frame(); info = {}; step2_picture(img, v, k, cs, pair, 1.0, 1.0, info); free = free_ground(img)
    d = cs[pair]['place']; zn, hn = d['spot'], d['height']; top = fin(v.at(zn, hn)); s = fin(v.at(zn))
    avoid = [(s[0], s[1], B.R_SPOT + 3.0)]; L = math.hypot(top[0] - s[0], top[1] - s[1])
    if L > 1e-6:
        way = ((top[0] - s[0]) / L, (top[1] - s[1]) / L)
        for a in np.linspace(0.0, 1.0, max(2, int(L / 4.0)) + 1)[1:-1]: avoid.append((s[0] + (top[0] - s[0]) * a, s[1] + (top[1] - s[1]) * a, 3.5, way))
    discs = [(x, y, DOT_R + 3.0) for x, y in info['dots'] + info['open']] + [(top[0], top[1], B.R_POINT + 3.0)]
    def but(p): return [c for c in discs if math.hypot(c[0] - p[0], c[1] - p[1]) > 1.0]
    Ln = find_label(free, top, LABEL_NEW % hn, [], but(top), r=B.R_POINT + 0.5, avoid=avoid)
    found = []
    for o in info['open']:
        try: found.append(find_label(free, o, LABEL_NEXT, [Ln['box']], but(o), r=DOT_R + 0.5, lines=[label_line(Ln)], avoid=avoid))
        except RuntimeError: pass
    if not found: raise RuntimeError('no white ground for the label %r' % LABEL_NEXT)
    Lx = min(found, key=lambda L: math.hypot(L['to'][0] - L['frm'][0], L['to'][1] - L['frm'][1]))
    _step12[(2, k, pair)] = (Ln, Lx); return _step12[(2, k, pair)]


# ====================================================================================================== what is drawn
def number_places(v, zs, hs, strip_x):
    """where the small numbers stand, for all the dots at once (so that none hops when the next dot comes in). One
    rule: beside its dot, at the first of the places right, left, upper right, upper left, lower right, lower left,
    above, below (then the same farther off, with a thin line) where its white ground touches no dot, no spot, no
    other number and not the upright line's strip, and crosses as few dashed lines and joining lines as can be.
    -> [{'text', 'box', 'at', 'line'}] in finished points"""
    Wd, Hd = B.SIZE; dots = [fin(v.at(z, h)) for z, h in zip(zs, hs)]; spots = [fin(v.at(z)) for z in zs]
    shown = [(x, max(y, ABOVE + 16.0)) for x, y in dots]                  # a dot above the frame: its arrow at the upper edge
    discs = [(x, y, B.R_POINT + 2.0) for x, y in shown] + [(x, y, B.R_SPOT + 1.5) for x, y in spots]
    f = B.font(NUMBER_PX * SS, False); out = []; boxes = []
    def hits_disc(b, c): return math.hypot(c[0] - min(max(c[0], b[0]), b[2]), c[1] - min(max(c[1], b[1]), b[3])) < c[2]
    def crosses(b, p, q):
        tt = np.linspace(0.0, 1.0, 40); x = p[0] + (q[0] - p[0]) * tt; y = p[1] + (q[1] - p[1]) * tt
        return bool(((x > b[0]) & (x < b[2]) & (y > b[1]) & (y < b[3])).any())
    for i, (x, y) in enumerate(shown):
        text = S.two(hs[i]); bw = f.getlength(text) / SS + 8.0; bh = NUMBER_PX + 5.0; best = None; order = 0
        for ring, gap in enumerate((4.0, 24.0, 44.0)):
            g = B.R_POINT + gap
            for sx, sy in ((1, 0), (-1, 0), (1, -1), (-1, -1), (1, 1), (-1, 1), (0, -1), (0, 1)):
                if sx and sy: cx, cy = x + sx * (0.72 * g + bw / 2.0), y + sy * (0.72 * g + bh / 2.0)
                else: cx, cy = x + sx * (g + bw / 2.0), y + sy * (g + bh / 2.0)
                b = (cx - bw / 2.0, cy - bh / 2.0, cx + bw / 2.0, cy + bh / 2.0); cost = 6.0 * ring + 0.1 * order; order += 1
                if b[0] < 4 or b[1] < 4 or b[2] > Wd - 4 or b[3] > Hd - 4: cost += 1000.0
                cost += 100.0 * sum(hits_disc(b, c) for c in discs)
                cost += 100.0 * sum(b[0] < o[2] + 2 and o[0] < b[2] + 2 and b[1] < o[3] + 2 and o[1] < b[3] + 2 for o in boxes)
                if b[0] < strip_x + COLUMN_WIDE / 2.0 + 3 and b[2] > strip_x - COLUMN_WIDE / 2.0 - 3 and b[1] < spots[0][1]: cost += 100.0
                cost += 3.0 * sum(crosses(b, shown[j], spots[j]) for j in range(len(shown)))
                cost += 2.0 * sum(crosses(b, shown[j], shown[j + 1]) for j in range(len(shown) - 1))
                if best is None or cost < best[0]: best = (cost, b, ring)
        boxes.append(best[1]); out.append({'text': text, 'box': best[1], 'at': (x, y), 'line': best[2] > 0})
    return out


def put_number(img, N):
    """one small number on its white ground; a thin line to its dot when it stands farther off"""
    ov = B._layer(img); d = ImageDraw.Draw(ov); b = N['box']; f = B.font(NUMBER_PX * SS, False)
    cx, cy = (b[0] + b[2]) / 2.0, (b[1] + b[3]) / 2.0
    if N['line']:
        x, y = N['at']; L = math.hypot(cx - x, cy - y); ux, uy = (cx - x) / L, (cy - y) / L
        d.line([((x + ux * (B.R_POINT + 1)) * SS, (y + uy * (B.R_POINT + 1)) * SS), (cx * SS, cy * SS)], fill=B.GREY + (255,), width=int(1.4 * SS))
    d.rounded_rectangle((b[0] * SS, b[1] * SS, b[2] * SS, b[3] * SS), radius=3 * SS, fill=B.WHITE + (255,))
    tw = d.textlength(N['text'], font=f); d.text((cx * SS - tw / 2.0, cy * SS - f.size * 0.66), N['text'], fill=B.INK + (255,), font=f)
    B._put(img, ov, 1.0)


def column_line(img, v, cs, pair, strong=1.0):
    """the upright line over the starting spot, from the plate to the frame's upper edge: ink at the heights where
    a point started there is kept, red where it is discarded, height by height as pairs.py counts them"""
    if strong <= 0: return
    q = cs[pair]; x, y0 = v.at(cs['z0']); w = COLUMN_WIDE * SS / 2.0; ys = y0 - q['col_h'] * v.u * v.cos; kp = q['col_k']
    ov = B._layer(img); d = ImageDraw.Draw(ov)
    ends = np.flatnonzero(np.diff(np.concatenate([[2], kp.astype(np.int8), [2]])))        # where a stretch of one kind begins
    for a, b in zip(ends[:-1], ends[1:]):
        lo = y0 if a == 0 else (ys[a - 1] + ys[a]) / 2.0; hi = 0.0 if b == len(kp) else (ys[b - 1] + ys[b]) / 2.0
        d.rectangle((x - w, hi, x + w, lo), fill=(B.INK if kp[a] else M.RED) + (255,))
    B._put(img, ov, strong)


def column_label_text(q):
    """the upright line's label. Where the kept heights are several stretches but the picture shows one dark stretch
    only (S.hair: every stretch above it is thinner than one finished point), the label is that of one stretch, with
    the height the line says. A kept height that reads like the point's own with two places is written with three."""
    if q['column'] == 'every': return LABEL_EVERY
    if q['column'] == 'above': return LABEL_ABOVE % q['H']
    if q['column'] == 'gaps' and not S.hair(q): return LABEL_DARK
    return (LABEL_UP_TO_3 if S.places(q['kept_up_to'], q['point']) == 3 else LABEL_UP_TO) % q['kept_up_to']


def hops_picture(img, v, k, cs, pair, upto, verdict=False, column=0.0, NP=None, info=None):
    """the main picture of step 3: the point after 0 .. upto iterations, each a ringed dot on its dashed line down
    to its spot, joined in order by a thin line with a small arrowhead, at each dot its height. verdict: the
    starting point's rim is red when the point is discarded. column: how much of the upright line is there."""
    q = cs[pair]; zs, hs = q['zs'], q['hs']; B.plate(img, v)
    if NP is None: NP = number_places(v, zs, hs, fin(v.at(cs['z0']))[0])
    column_line(img, v, cs, pair, column)
    dots = [fin(v.at(z, h)) for z, h in zip(zs, hs)]; room = B.R_POINT + HOP_ROOM
    for i in range(upto):                                            # the joining line, under the dots
        a, b = dots[i], dots[i + 1]; L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L <= 2 * room + 3: continue
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        hop(img, ((a[0] + ux * room) * SS, (a[1] + uy * room) * SS), ((b[0] - ux * room) * SS, (b[1] - uy * room) * SS), HOP_HEAD_AT)
    for i in range(upto + 1): B.spot(img, v, zs[i])
    for i in range(upto + 1): B.line_down(img, v, zs[i], hs[i], ink=M.LINE_INK, trim=(B.R_POINT, B.R_SPOT))
    for i in range(upto + 1):
        if dots[i][1] < ABOVE:                                       # above the frame: a small arrow at the upper edge
            x = dots[i][0] * SS; ov = B._layer(img)
            ImageDraw.Draw(ov).polygon([(x, 3 * SS), (x - 7 * SS, 16 * SS), (x + 7 * SS, 16 * SS)], fill=B.INK + (255,)); B._put(img, ov, 1.0)
        elif i == 0: M.point_dot(img, v, zs[0], hs[0], kept=not (verdict and not q['kept']))
        else: B.point(img, v, zs[i], hs[i])
    for i in range(upto + 1): put_number(img, NP[i])
    if info is not None:
        info['dots'] = dots[:upto + 1]; info['numbers'] = [N['text'] for N in NP[:upto + 1]]; info['number_boxes'] = [N['box'] for N in NP[:upto + 1]]
    return NP


_step3 = {}


def step3_labels(k, cs, pair):
    """the two labels of step 3, found once on the picture with all the hops and the upright line: the verdict at
    the starting point, and the upright line's label (its line starts at the upper end of the dark stretch that
    begins at the plate, or near the frame's upper edge when that stretch goes on above the picture)"""
    if (k, pair) in _step3: return _step3[(k, pair)]
    v = B.view3(k); q = cs[pair]; img = B.frame(); NP = hops_picture(img, v, k, cs, pair, HOPS, verdict=True, column=1.0)
    nb = [N['box'] for N in NP]; free = free_ground(img, nb); dots = [fin(v.at(z, h)) for z, h in zip(q['zs'], q['hs'])]
    clear = [(x, y, B.R_POINT + 3.0) for x, y in dots[1:]]
    Lv = find_label(free, dots[0], LABEL_KEPT if q['kept'] else LABEL_DISCARDED, [], clear, r=B.R_POINT + 0.5, passes=nb, steep=False)
    x0, y0 = fin(v.at(cs['z0'])); yH = y0 - (q['H'] if q['column'] in ('inside', 'gaps') else cs['edge']) * v.pxu * v.cos
    at = (x0, max(yH, float(COLUMN_LABEL_LOW)))
    va, vb = label_line(Lv)                                          # where the dark stretch ends at the starting point's dot, this label's line starts at that dot
    onward = [(va[0] - vb[0], va[1] - vb[1])] if math.hypot(at[0] - dots[0][0], at[1] - dots[0][1]) < B.R_POINT + 3.0 else []
    Lc = find_label(free, at, column_label_text(q), [Lv['box']], [(x, y, B.R_POINT + 3.0) for x, y in dots], r=COLUMN_WIDE / 2.0 + 0.5, lines=[label_line(Lv)], passes=nb, steep=False, onward=onward)
    _step3[(k, pair)] = (NP, Lv, Lc, at); return _step3[(k, pair)]


# ====================================================================================================== one frame
CTX = {}                             # what every process needs: the count, per fractal
_last = {}                           # frames that other frames are made from: (k, i) -> picture


def context(k):
    if k not in CTX:
        if fresh_across(k) < ROUND_UNDER:
            raise SystemExit('%s: the fresh circle is %.1f points across, under %g: the rule asks for a second, enlarged picture, which is not written' % (B.F[k]['name'], fresh_across(k), ROUND_UNDER))
        CTX[k] = {'count': count(k)}
    return CTX[k]


def draw(k, i, info=None):
    """frame i of fractal k as a finished picture. info: a dict that is filled with what was drawn where (for the checks)"""
    n, p, part, j, c = where(i); pair = None if p is None else PAIRS[p]
    if (k, i) in _last and info is None: return _last[(k, i)]
    cs = context(k)['count']; v = B.view3(k); z0, h0 = cs['z0'], cs['h0']
    if n >= 4:                                                       # goes over evenly to a shape picture
        a = draw(k, stage(n - 1, p)[1]); b = shape_picture(k, pair, VIEWS[n]); t = (j + 1.0) / c
        return b if t >= 1 else Image.blend(a, b, t)
    img = B.frame()
    if n == 0:
        B.plate(img, v); M.sphere(img, v, z0, h0); round_rim(img, v, k, z0, h0); point_at(img, v, z0, h0)
    elif n == 1:
        if part == 'come': a, sq, mv, copy = (j + 1.0) / c, 0.0, 0.0, 0.0
        elif part == 'square': a, sq, mv, copy = 1.0, B.ease((j + 1.0) / c), 0.0, min(1.0, (j + 1.0) / 3.0)
        else: a, sq, mv, copy = 1.0, 1.0, B.ease((j + 1.0) / c), 1.0
        step1_picture(img, v, k, cs, pair, a, sq, mv, copy, info)
        Lt, Lm = step1_labels(k, cs, pair)
        put_label(img, Lt, LINE_GROUND, strong=a); put_label(img, Lm, LINE_GROUND, strong=a)
        if info is not None: info['labels'] = [Lt, Lm]
    elif n == 2:
        if part == 'fresh': t, nx = (j + 1.0) / c, 0.0
        else: t, nx = 1.0, 1.0
        step2_picture(img, v, k, cs, pair, t, nx, info)
        if part == 'labels':
            Ln, Lx = step2_labels(k, cs, pair)
            put_label(img, Ln, LINE_GROUND); put_label(img, Lx, LINE_GROUND)
            if info is not None: info['labels'] = [Ln, Lx]
    else:                                                            # step 3
        q = cs[pair]
        if part == 'go':
            hops_picture(img, v, k, cs, pair, 0, info=info)
            out = Image.blend(draw(k, stage(2, p)[1]), B.finish(img), 0.5); return out
        NP, Lv, Lc, at = step3_labels(k, cs, pair)
        upto = j + 1 if part == 'hops' else HOPS; judged = part in ('verdict', 'column')
        hops_picture(img, v, k, cs, pair, upto, verdict=judged, column=((j + 1.0) / c if part == 'column' else 0.0), NP=NP, info=info)
        if judged: put_label(img, Lv, LINE_GROUND, B.INK if q['kept'] else M.RED)
        if part == 'column' and j == c - 1: put_label(img, Lc, LINE_GROUND)
        if info is not None and judged: info['labels'] = [Lv] + ([Lc] if part == 'column' and j == c - 1 else []); info['column_at'] = at
    out = B.finish(img)
    if info is None and p is not None and i in (stage(2, p)[1], stage(3, p)[1]):
        if len(_last) > 6: _last.pop(next(iter(_last)))
        _last[(k, i)] = out
    return out



def save(im, folder, k, i):
    d = os.path.join(folder, str(k)); os.makedirs(d, exist_ok=True)
    tmp = os.path.join(d, '_f_%03d.tmp' % i); im.save(tmp, format='PNG'); os.replace(tmp, os.path.join(d, 'f_%03d.png' % i))


def do_frames(job):
    k, which, folder, ctx = job; t0 = time.time(); CTX[k] = ctx
    for i in which: save(draw(k, i), folder, k, i)
    return k, len(which), time.time() - t0


def write_timeline(k, shapes):
    cs = context(k)['count']
    t = {"size": list(B.SIZE), "fps": FPS, "frames": names(),
         "stages": [{"n": n, "first": stage(n)[0], "last": stage(n)[1]} for n in S.FIXED],
         "pairs": [{"key": pair, "stages": [{"n": n, "first": stage(n, p)[0], "last": stage(n, p)[1]} for n in S.BY_PAIR],
                    "facts": facts(cs, pair, shapes[str(k)][pair])} for p, pair in enumerate(PAIRS)],
         "hold_ms": {str(n): S.HOLD_MS[n] for n in S.STAGES}, "slow": {"ms": S.SLOW_MS, "frames": slow_frames()}}
    path = os.path.join(HERE, 'timeline_%d.json' % k)
    with open(path + '.tmp', 'w', encoding='utf-8') as fh: json.dump(t, fh)
    os.replace(path + '.tmp', path); return path


def run_sheet(k):
    """every third frame in order and each step's last frame, numbered, on one sheet"""
    ends = set(stage(n)[1] for n in S.FIXED) | set(stage(n, p)[1] for n in S.BY_PAIR for p in range(len(PAIRS)))
    shown = sorted(set(list(range(0, NFRAMES, 3))) | ends); ncol = 6; w, h = B.SIZE[0] // 3, B.SIZE[1] // 3; bar = 16
    nrow = (len(shown) + ncol - 1) // ncol; sh = Image.new('RGB', (ncol * w, nrow * (h + bar)), (255, 255, 255)); dr = ImageDraw.Draw(sh)
    for a, i in enumerate(shown):
        im = Image.open(os.path.join(FRAMES, str(k), 'f_%03d.png' % i)).convert('RGB').reduce(3); x = (a % ncol) * w; y = (a // ncol) * (h + bar)
        n, p, part, j, c = where(i)
        sh.paste(im, (x, y + bar)); dr.text((x + 4, y + 2), '%s %d: step %d%s (%s)%s' % (B.F[k]['name'], i, n, '' if p is None else ', entry %d' % (p + 1), part, ', last' if i in ends else ''), fill=(40, 40, 40))
        dr.rectangle((x, y + bar, x + w - 1, y + bar + h - 1), outline=(200, 203, 208))
    os.makedirs(LOOKS, exist_ok=True); path = os.path.join(LOOKS, 'run_%d.png' % k); tmp = path + '.tmp'; sh.save(tmp, format='PNG'); os.replace(tmp, path); return path


# ====================================================================================================== the checks
def _amber_at(a, near, reach):
    """where a dot of the two points' amber stands on the picture a, read off its amber points within `reach` points
    of the place `near`: the middle of the smallest circle that holds them all (looked for every quarter of a
    point). A dot drawn over a part of it does not move that middle, as it would move the plain middle of the
    amber points. -> (x, y) or None when there are too few amber points"""
    H, Wd = a.shape[:2]; r = int(math.ceil(reach)) + 1; x0, y0 = int(round(near[0])), int(round(near[1]))
    xa, xb, ya, yb = max(0, x0 - r), min(Wd, x0 + r + 1), max(0, y0 - r), min(H, y0 + r + 1)
    sub = a[ya:yb, xa:xb].astype(int); m = (np.abs(sub[..., 0] - DOT_COLOUR[0]) < 28) & (np.abs(sub[..., 1] - DOT_COLOUR[1]) < 28) & (np.abs(sub[..., 2] - DOT_COLOUR[2]) < 40)
    yy, xx = np.nonzero(m); px = xa + xx + 0.5; py = ya + yy + 0.5; inside = np.hypot(px - near[0], py - near[1]) <= reach; px, py = px[inside], py[inside]
    if px.size < 8: return None
    g = np.arange(-4.0, 4.01, 0.25); cx = px.mean() + g[None, :, None]; cy = py.mean() + g[:, None, None]
    far = np.hypot(px[None, None, :] - cx, py[None, None, :] - cy).max(axis=2); j, i = np.unravel_index(int(np.argmin(far)), far.shape)
    return (px.mean() + g[i], py.mean() + g[j])


def _dots_off(a, want, others):
    """for each place of `want` (finished points): how far the amber dot read off the picture a stands from it.
    others: the places of everything else drawn as a dot. A dot that another dot lies on (their middles nearer than
    two radii and two points) cannot be read cleanly: it is marked. -> [(points off or None, marked)]"""
    out = []
    for i, w in enumerate(want):
        near = [o for j, o in enumerate(list(want) + list(others)) if j != i and math.hypot(o[0] - w[0], o[1] - w[1]) < 2 * DOT_R + 2.0]
        got = _amber_at(a, w, DOT_R + 2.0); out.append((None if got is None else math.hypot(got[0] - w[0], got[1] - w[1]), bool(near)))
    return out


def expected_lines(fc):
    """step 3's last sentence and the lines of the steps 4, 5 and 6 worked out a second time from an entry's facts,
    sentence by sentence as the rules for choosing them say, with the rules' limits written out here
    (slide_common's own working and its limits are not used). -> {3: the last sentence, 4, 5, 6: the lines,
    'label': the upright line's label}"""
    top, o, g, b = fc['top'], fc['outside'], fc['gaps'], fc['bare']
    if top is not None and o < 0.01 and g < 0.05 and b < 0.10: s4 = [S.LINE_4_WHOLE % {'top': '%.2f' % top}]
    else:
        if top is not None: s4 = [S.LINE_4_TOP % {'top': '%.2f' % top}]
        else: s4 = [S.LINE_4_TIP if fc['at_cut'] < 0.001 else S.LINE_4_GOES_ON]             # only a needle reaches the cut-off
        if o >= 0.01: s4.append(S.LINE_4_OUTSIDE)
        if g >= 0.05: s4.append(S.LINE_4_GAPS)
        if b >= 0.10: s4.append(S.LINE_4_BARE)
    s5 = S.LINE_5                                                                             # the thin wall, the cut lower than the shape, a body with a waist: in this order
    if fc['cut_share'] >= 0.25 and fc['at_cut'] < 0.02: s5 += S.LINE_5_WALL
    if top is None and fc['cut_top'] is not None: s5 += S.LINE_5_CUT % {'cut': '%.2f' % fc['cut_top']}
    if fc['bulbs'] > 0: s5 += S.LINE_5_BULB
    col = fc['column']; one_seen = col == 'gaps' and fc['kept_up_to'] is not None and fc['thickest_above'] is not None and fc['thickest_above'] < 1.0
    if col == 'every': s3 = S.LINE_3_C_EVERY; label = LABEL_EVERY
    elif col == 'above':
        s3 = (S.LINE_3_C_FAR_ABOVE if fc['H'] >= 2.0 * fc['edge'] else S.LINE_3_C_ABOVE) % {'H': '%.2f' % fc['H']}; label = LABEL_ABOVE % fc['H']
    elif col == 'gaps' and not one_seen: s3 = S.LINE_3_C_GAPS; label = LABEL_DARK
    else:
        H = fc['H'] if col == 'inside' else fc['kept_up_to']; alike = ('%.2f' % H) == ('%.2f' % fc['point']); text = ('%.3f' if alike else '%.2f') % H
        if col == 'gaps': s3 = S.LINE_3_C_HAIR % {'H': text}
        elif not alike: s3 = S.LINE_3_C_INSIDE % {'H': text}
        else: s3 = (S.LINE_3_C_UNDER if H < fc['point'] else S.LINE_3_C_OVER) % {'H': text}
        label = 'kept up to ' + text
    return {3: s3, 4: ' '.join([S.LINE_4_A] + s4), 5: s5, 6: S.LINE_6 + (S.LINE_6_OUTSIDE if o >= 0.01 else ''), 'label': label}


def second_count(k, pair, PQ, cs):
    """the numbers of mend\\more_facts.json counted a second time here, from what this script and pairshape hold:
      the kept stretches over the starting spot (this script's own 1200 heights; each stretch's two ends by halving)
        -> 'kept_up_to', 'thickest_above' (finished points), 'stretches'
      the cut through the middle straight from pairshape's count (PQ.count(pair, k)['cut'])
        -> 'cut_share' (of its columns with something kept, the share kept at its highest height), 'cut_top' (its
           highest kept height; None when it is kept at its highest height somewhere)
      the picture from the side's own label (PQ.note) -> 'cut_label'"""
    q = cs[pair]; z0, c = cs['z0'], cs['c']; ch, ck = q['col_h'], q['col_k']; runs = kept_runs(ck); v = B.view3(k); per = v.pxu * v.cos

    def end(kept_h, off_h):
        lo, hi = float(kept_h), float(off_h)
        for _ in range(40):
            mid = (lo + hi) / 2.0
            if Q.kept(pair, np.array([z0]), np.array([mid]), c)[0]: lo = mid
            else: hi = mid
        return lo
    thick = []; upto = None
    for j, (a, b) in enumerate(runs):
        e0 = 0.0 if a == 0 else end(ch[a], ch[a - 1]); e1 = cs['edge'] if b == len(ch) - 1 else end(ch[b], ch[b + 1])
        if j == 0 and a == 0 and b < len(ch) - 1: upto = e1
        if j > 0: thick.append((e1 - e0) * per)
    at_plate = bool(runs) and runs[0][0] == 0
    C = PQ.count(pair, k); K = np.unpackbits(C['cut'], axis=1)[:, :int(C['cut_n'])].astype(bool); on = K[:, -1]; some = K.any(axis=1)
    texts = [L['text'] for L in PQ.note(k, pair, 'side')['labels'] if isinstance(L, dict)]
    return {'stretches': len(runs), 'kept_up_to': upto, 'thickest_above': max(thick) if at_plate and thick else None,
            'cut_share': float(on.sum()) / float(some.sum()) if some.any() else 0.0, 'cut_top': None if on.any() or not C['cut_best'][0] else float(C['cut_best'][1]),
            'cut_label': [t for t in texts if t.endswith(' high') or t == PQ.TEXT_CUT_OFF]}


def check(ks, say, shapes):
    """for the 18 pairs of fractal and entry:
       1. step 1's two dots stand within one finished point of Q.place's 'before' (the frame in which they have come
          in) and, at the end, 'after' (the step's last frame): read off the frames, the middle of their amber points
       2. step 2: the fresh sphere's middle and height are Q.step's; its circle passes within one point of both moved
          dots; the open dots stand on the fresh circle on Q.line's line (drawn there, and read off the frame)
       3. step 3's seven places and heights are Q.path's (the dots drawn, and each dot's middle is white on the
          frame), its verdict Q.fate's, its upright line Q.column's (read off the frame, row by row)
       4. every number in a line or a label is the counted one rounded to two places (a kept height that would read
          like the point's own height with two places: to three, and the line says on which side the point stands)
       5. step 3's last sentence, the upright line's label and the sentences chosen for the lines of the steps 4, 5
          and 6 follow the rules (expected_lines: worked out a second time, the limits written out there)
       6. the numbers taken from mend\\more_facts.json are counted a second time here (second_count) and agree; the
          height in step 5's line is the one the picture from the side is lettered with"""
    worst = 0; PQ, stand = shapes_module()
    for k in ks:
        row = B.F[k]; z0, h0, c = complex(row['spot']), float(row['height']), complex(row['c']); v = B.view3(k); cs = context(k)['count']
        say('==== %d %s: the point %.2f high over (%.2f, %.2f); the frame\'s upper edge is %.4f high over the spot; the fresh circle is %.1f points across' % (
            k, row['name'], h0, z0.real, z0.imag, cs['edge'], fresh_across(k)))
        top0 = fin(v.at(z0, h0))
        for p, pair in enumerate(PAIRS):
            q = cs[pair]; bad = []; D = Q.place(pair, z0, h0, c, z0); sp, sh = Q.step(pair, z0, h0, c, z0); sp, sh = complex(sp), float(sh)
            if abs(sp - q['place']['spot']) > 1e-12 or abs(sh - q['place']['height']) > 1e-12: bad.append('the new point is not Q.step\'s')
            # ---- step 1
            before = [fin(v.at(z)) for z in D['before']]; after = [fin(v.at(z)) for z in D['after']]
            i0 = stage(1, p)[0] + PARTS[1][0][1] - 1; info0 = {}; f0 = np.asarray(draw(k, i0, info0)); info1 = {}; f1 = np.asarray(draw(k, stage(1, p)[1], info1))
            off0 = _dots_off(f0, before, [top0]); off1 = _dots_off(f1, after, before + [top0])
            for name, offs in (('before the iteration', off0), ('after the iteration', off1)):
                for off, marked in offs:
                    if off is None and not marked: bad.append('step 1: a dot %s was not found on the frame' % name)
                    elif off is not None and off > 1.0 and not marked: bad.append('step 1: a dot %s stands %.2f points off' % (name, off))
            if max(math.hypot(a_[0] - b_[0], a_[1] - b_[1]) for a_, b_ in zip(info1['dots'], after)) > 1e-6: bad.append('step 1: the moved dots were drawn at another place than Q.place\'s')
            if max(math.hypot(a_[0] - b_[0], a_[1] - b_[1]) for a_, b_ in zip(info0['dots'], before)) > 1e-6: bad.append('step 1: the dots were drawn at another place than Q.place\'s')
            want1 = [LABEL_TWO, LABEL_C if pair in OF_C else LABEL_MIDDLE]; texts1 = [L['text'] for L in info1['labels']]
            if texts1 != want1: bad.append('step 1\'s labels are %r' % texts1)
            # ---- step 2
            info2 = {}; f2 = np.asarray(draw(k, stage(2, p)[1], info2)); fr = info2['fresh']; nd = complex(Q.line(pair, sp, c, z0)); nxt = [sp + sh * nd, sp - sh * nd]
            if abs(fr['middle'] - sp) > 1e-12 or abs(fr['height'] - sh) > 1e-12: bad.append('step 2: the fresh sphere is not Q.step\'s')
            miss = max(abs(t - sh) for t in fr['through']) * v.pxu; miss_open = max(abs(t - sh) for t in fr['next']) * v.pxu
            if miss > 1.0: bad.append('step 2: the fresh circle passes %.2f points from a moved dot' % miss)
            opens = [fin(v.at(z)) for z in nxt]; top2 = fin(v.at(sp, sh))
            if max(math.hypot(a_[0] - b_[0], a_[1] - b_[1]) for a_, b_ in zip(info2['open'], opens)) > 1e-6 or miss_open > 1e-6: bad.append('step 2: the open dots do not stand on the fresh circle on Q.line\'s line')
            off2 = _dots_off(f2, after, opens + [top2]); off3 = _dots_off(f2, opens, after + [top2])
            for name, offs in (('moved dot', off2), ('open dot', off3)):
                for off, marked in offs:
                    if off is None and not marked: bad.append('step 2: a %s was not found on the frame' % name)
                    elif off is not None and off > 1.0 and not marked: bad.append('step 2: a %s stands %.2f points off' % (name, off))
            want2 = [LABEL_NEW % sh, LABEL_NEXT]; texts2 = [L['text'] for L in info2['labels']]
            if texts2 != want2: bad.append('step 2\'s labels are %r' % texts2)
            # ---- step 3
            zs, hs = Q.path(pair, z0, h0, c, HOPS); okf, what = Q.fate(pair, z0, h0, c)
            info3 = {}; f3 = np.asarray(draw(k, stage(3, p)[1], info3)); hopsf = {}; af = np.asarray(draw(k, stage(3, p)[0] + HOPS, hopsf))
            dots = [fin(v.at(z, h)) for z, h in zip(zs, hs)]
            if len(hopsf['dots']) != HOPS + 1 or max(math.hypot(a_[0] - b_[0], a_[1] - b_[1]) for a_, b_ in zip(hopsf['dots'], dots)) > 1e-6: bad.append('step 3\'s dots are not Q.path\'s')
            if hopsf['numbers'] != [S.two(h) for h in hs]: bad.append('step 3\'s numbers are %r' % hopsf['numbers'])
            white = 0
            for x, y in dots:
                if 0 <= int(y) < B.SIZE[1] and 0 <= int(x) < B.SIZE[0] and af[int(y), int(x)].min() > 235: white += 1
            verdict = info3['labels'][0]['text']
            if verdict != (LABEL_KEPT if okf else LABEL_DISCARDED): bad.append('the verdict is %r' % verdict)
            # the upright line, read off the frame: every row from the upper edge down to the starting point's dot
            # (the rows that a number's or a label's white ground covers are passed over; a row may differ where the
            # line changes its colour, and where a joining line or a label's thin line crosses it)
            x0, y0 = fin(v.at(z0)); yd = fin(v.at(z0, h0))[1]; col = f3[:, int(x0)].astype(int); wrong = 0; rows = 0; hh, kp = Q.column(pair, z0, c, cs['edge'], 4 * B.SIZE[1])
            covered = [b for b in hopsf['number_boxes']] + [L['box'] for L in info3['labels']]
            for y in range(1, int(yd - B.R_POINT - 3)):
                if any(b[0] - 3 <= x0 <= b[2] + 3 and b[1] - 3 <= y + 0.5 <= b[3] + 3 for b in covered): continue
                hgt = (y0 - (y + 0.5)) / (v.pxu * v.cos); kept_here = bool(kp[min(len(kp) - 1, int(round(hgt / cs['edge'] * (len(kp) - 1))))])
                is_dark = col[y, 0] < 110 and col[y, 1] < 110; is_red = col[y, 0] > 150 and col[y, 1] < 120 and col[y, 2] < 120
                rows += 1
                if (kept_here and not is_dark) or (not kept_here and not is_red): wrong += 1
            allowed = 6 + 3 * max(0, q['stretches'] - 1)                # two rows may differ at every change of colour
            if wrong > allowed: bad.append('the upright line differs from Q.column in %d of %d rows (%d allowed)' % (wrong, rows, allowed))
            runs = kept_runs(Q.column(pair, z0, c, cs['edge'], COLUMN_N)[1]); one = len(runs) == 1 and runs[0][0] == 0
            if (q['column'] == 'gaps') != (not one): bad.append('the kept heights over the spot: %d stretches, but the line says %r' % (len(runs), q['column']))
            if q['column'] in ('inside', 'above'):
                if not Q.kept(pair, np.array([z0]), np.array([q['H']]), c)[0] or Q.kept(pair, np.array([z0]), np.array([q['H'] + 1e-6]), c)[0]: bad.append('H %.6f is not the upper end of a kept stretch' % q['H'])
                if (q['H'] < cs['edge']) != (q['column'] == 'inside'): bad.append('H %.4f and the picture\'s edge %.4f do not fit %r' % (q['H'], cs['edge'], q['column']))
            if q['column'] == 'every' and not Q.column(pair, z0, c, COUNT_TOP, COUNT_N)[1].all(): bad.append('not kept at every height')
            # ---- the numbers in the lines, and the sentences chosen by the shapes' facts
            mf = None if stand else more_facts()[str(k)][pair]
            sf = shape_facts(PQ.facts(k, pair), mf)
            if sf != shapes[str(k)][pair]: bad.append('the shape\'s facts are not those taken over (%r, taken over %r)' % (sf, shapes[str(k)][pair]))
            fc = facts(cs, pair, sf); lines = {n: S.stage_line(n, p, fc) for n in S.BY_PAIR}
            # the numbers of mend\more_facts.json, counted a second time here, and that file's own answers to the rules
            sc = None; second = 'not counted a second time (the stand-in)'
            if not stand:
                sc = second_count(k, pair, PQ, cs); lim = _more['limits']; mc = mf['column']
                if (lim['r8_cut_share_at_cut_at_least'], lim['r8_at_cut_under'], lim['r4_points_under']) != (S.WALL_CUT_LEAST, S.WALL_SHAPE_UNDER, S.HAIR_UNDER):
                    bad.append('the limits of mend\\more_facts.json are not this slide\'s: %r' % (lim,))
                def off(a, b, tol): return (a is None) != (b is None) or (a is not None and abs(float(a) - float(b)) > tol)
                if sc['stretches'] != len(mc['stretches']): bad.append('%d kept stretches over the spot counted here, %d in more_facts.json' % (sc['stretches'], len(mc['stretches'])))
                if q['column'] == 'gaps' and off(sc['kept_up_to'], fc['kept_up_to'], 2e-6): bad.append('kept up to %r counted here, %r in more_facts.json' % (sc['kept_up_to'], fc['kept_up_to']))
                if q['column'] == 'gaps' and off(sc['thickest_above'], fc['thickest_above'], 2e-4): bad.append('the thickest stretch above: %r points counted here, %r in more_facts.json' % (sc['thickest_above'], fc['thickest_above']))
                if q['column'] != 'gaps' and (mc['thickest_above'] is not None or mc['hair'] is not None): bad.append('one unbroken stretch here, but more_facts.json has stretches above it')
                if off(sc['cut_share'], fc['cut_share'], 2e-6): bad.append('the cut\'s share kept at the cut-off height: %r counted here, %r in more_facts.json' % (sc['cut_share'], fc['cut_share']))
                if off(sc['cut_top'], fc['cut_top'], 6e-5): bad.append('the cut\'s highest kept height: %r counted here, %r in more_facts.json' % (sc['cut_top'], fc['cut_top']))
                want_label = [PQ.TEXT_CUT_OFF] if fc['cut_top'] is None else [PQ.TEXT_HIGH % fc['cut_top']]
                if sc['cut_label'] != want_label: bad.append('the picture from the side is lettered %r; by the cut\'s height it should be %r' % (sc['cut_label'], want_label))
                if bool(mf['r8']) != S.wall(fc) or bool(mf['r7']) != S.cut_lower(fc) or bool(mc['hair']) != S.hair(fc):
                    bad.append('more_facts.json answers the rules otherwise than this slide: thin wall %r / %r, the cut lower than the shape %r / %r, hair-thin %r / %r' % (
                        mf['r8'], S.wall(fc), mf['r7'], S.cut_lower(fc), mc['hair'], S.hair(fc)))
                second = 'stretches %d, kept up to %s, thickest above %s points; the cut: share at the cut-off %.4f, highest %s, lettered %s' % (
                    sc['stretches'], '-' if sc['kept_up_to'] is None else '%.4f' % sc['kept_up_to'], '-' if sc['thickest_above'] is None else '%.3f' % sc['thickest_above'],
                    sc['cut_share'], '-' if sc['cut_top'] is None else '%.4f' % sc['cut_top'], ' | '.join(sc['cut_label']))
            ex = expected_lines(fc)
            if info3['labels'][1]['text'] != ex['label']: bad.append('the upright line\'s label is %r, the rules give %r' % (info3['labels'][1]['text'], ex['label']))
            h_said = re.findall(r'kept up to (\d+\.\d+)', ex[3])
            want_nums = {2: [S.two(sh)], 3: ([] if okf else [str(what)]) + h_said,
                         4: [] if sf['top'] is None else [S.two(sf['top'])], 5: [S.two(sf['cut_top'])] if sf['top'] is None and sf['cut_top'] is not None else [], 6: [], 1: []}
            for n in S.BY_PAIR:
                got_nums = re.findall(r'\d+\.\d+|(?<=after )\d+(?= iterations)', lines[n][2:])
                if got_nums != want_nums[n]: bad.append('the numbers of step %d\'s line are %r, counted %r' % (n, got_nums, want_nums[n]))
            if h_said:                                                  # the height the line says is the counted one, and it does not read like the point's own
                Hc = q['H'] if q['column'] in ('inside', 'above') else (sc['kept_up_to'] if sc else q['kept_up_to'])
                if abs(float(h_said[0]) - Hc) > 0.5 * 10 ** -len(h_said[0].split('.')[1]) + 1e-9: bad.append('step 3\'s line says kept up to %s, counted %.6f' % (h_said[0], Hc))
                if q['column'] != 'above' and h_said[0] == S.two(h0): bad.append('step 3\'s line says kept up to %s beside a point %s high' % (h_said[0], S.two(h0)))
                if ('just under this point' in lines[3]) != (S.two(Hc) == S.two(h0) and Hc < h0) or ('just above this point' in lines[3]) != (S.two(Hc) == S.two(h0) and Hc > h0):
                    bad.append('step 3\'s line and the side on which the point stands do not agree')
            if ('far above the picture' in lines[3]) != (q['column'] == 'above' and q['H'] >= 2.0 * cs['edge']): bad.append('step 3\'s line says "far above the picture" where the height is not twice the picture\'s edge, or the other way round')
            if ('it is kept.' in lines[3]) != bool(okf) or ('It is discarded.' in lines[3]) == bool(okf): bad.append('step 3\'s line and the verdict do not agree')
            if not lines[3].endswith(' ' + ex[3]): bad.append('step 3\'s last sentence is not the one the rules give: %r' % lines[3])
            for n in (4, 5, 6):
                if lines[n] != ex[n]: bad.append('step %d\'s line is not the one the rules give: %r' % (n, lines[n]))
            worst = max(worst, 999 if bad else 0)

            def offs_text(offs): return ', '.join(('not read' if o is None else '%.2f' % o) + (' (another dot lies on it)' if mk else '') for o, mk in offs)
            say('   entry %d (%s): new height %.5f over (%.4f, %.4f)' % (p + 1, Q.WORD[pair], sh, sp.real, sp.imag))
            say('        step 1: the two dots stand off by (points) %s before and %s after the iteration' % (offs_text(off0), offs_text(off1)))
            say('        step 2: the fresh circle passes %.4f points from the moved dots; the moved dots off by %s, the open dots by %s' % (miss, offs_text(off2), offs_text(off3)))
            say('        step 3: heights %s; %s; kept over the spot: %s; the upright line read off the frame differs in %d of %d rows; %d of %d dots\' middles are white on the frame'
                % (' '.join(S.two(h) for h in hs), ('kept (%.1e high after %d)' % (what, Q.NIT)) if okf else 'flies off after %d' % what,
                   {'every': 'at every height up to %g' % COUNT_TOP, 'gaps': '%d stretches inside the picture, the lowest up to %.4f' % (q['stretches'], q['H'] or 0.0)}.get(
                       q['column'], 'up to %.4f (%s the picture)' % (q['H'] or 0.0, 'inside' if q['column'] == 'inside' else 'above')), wrong, rows, white, len(dots)))
            say('        labels: %s | %s | %s' % (' | '.join(texts1), ' | '.join(texts2), ' | '.join(L['text'] for L in info3['labels'])))
            say('        the shape: %s' % json.dumps(sf))
            say('        counted a second time: %s' % second)
            for n in S.BY_PAIR: say('        line %d: %s' % (n, lines[n]))
            say('        -> %s' % ('all as counted' if not bad else 'FAULTS: ' + '; '.join(bad)))
    return worst


def main(argv):
    ks = [int(a) for j, a in enumerate(argv) if a.isdigit() and (j == 0 or argv[j - 1] not in ('--only', '--procs'))] or list(B.K_ALL)
    for a in argv:
        if a.startswith('--') and a not in ('--only', '--procs', '--check'): raise SystemExit('unknown switch %s (known here: --only, --procs, --check)' % a)
    for k in ks:
        if k not in B.K_ALL: raise SystemExit('fractals are %s' % (B.K_ALL,))
    print('frames of %d x %d, %d a second; frames per step %s; %d for every entry and %d for each of the %d entries of the list, %d in all; hold %s; a hop stays %d ms'
          % (B.SIZE[0], B.SIZE[1], FPS, [COUNTS[n] for n in S.STAGES], N_FIXED, N_PAIR, len(PAIRS), NFRAMES, S.HOLD_MS, S.SLOW_MS), flush=True)
    for n in S.STAGES: print('   step %d: %s' % (n, ', '.join('%s %d' % q for q in PARTS[n])), flush=True)
    t0 = time.time(); J = prepare_shapes(ks)
    for k in ks:
        context(k)
        print('%s: the fresh circle is %.1f points across (a second, enlarged picture only under %g): none is drawn' % (B.F[k]['name'], fresh_across(k), ROUND_UNDER), flush=True)
    if '--check' in argv:
        lines = []
        def say(s):
            print(s, flush=True); lines.append(s)
        worst = check(ks, say, J['facts']); os.makedirs(TRIAL, exist_ok=True)
        say('the checks by numbers: %s' % ('all hold' if worst == 0 else 'FAULTS, see above'))
        if ks == list(B.K_ALL):
            with open(os.path.join(TRIAL, 'frames_check.txt'), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
        return 0 if worst == 0 else 1
    only = None
    if '--only' in argv: only = sorted(set(int(x) for x in argv[argv.index('--only') + 1].split(',') if x.strip() != ''))
    procs = int(argv[argv.index('--procs') + 1]) if '--procs' in argv else 5
    which = only if only is not None else list(range(NFRAMES)); folder = TRIAL if only is not None else FRAMES
    per = max(1, min(len(which), (2 * procs) // len(ks))); jobs = [(k, which[q::per], folder, CTX[k]) for q in range(per) for k in ks if which[q::per]]
    if len(jobs) == 1 or procs <= 1: done = [do_frames(j) for j in jobs]
    else:
        import multiprocessing as mp
        with mp.Pool(min(len(jobs), procs)) as pool: done = pool.map(do_frames, jobs, chunksize=1)
    for k in ks:
        print('%s: %d frames in %s (%.0f s of drawing)' % (B.F[k]['name'], sum(n for kk, n, _ in done if kk == k), os.path.join(folder, str(k)), sum(s for kk, _, s in done if kk == k)), flush=True)
    if only is None:
        for k in ks:
            d = os.path.join(FRAMES, str(k)); keep = set(names())
            for nm in os.listdir(d):                                # nothing of an older, longer run stays behind
                if nm not in keep: os.remove(os.path.join(d, nm))
            if not all(os.path.isfile(os.path.join(d, nm)) for nm in keep): raise SystemExit('frames of fractal %d are missing' % k)
            print('   ' + write_timeline(k, J['facts']), flush=True); print('   ' + run_sheet(k), flush=True)
    print('done in %.0f s' % (time.time() - t0), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
