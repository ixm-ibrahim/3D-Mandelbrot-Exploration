# -*- coding: utf-8 -*-
"""frames.py [k ...] [--only 0,3,12] [--check] : the frames of the slide "Part B gives bodies. Bulbs on top, the next wish, are part C's"

    python frames.py              all three fractals (0 the Basilica, 1 the Rabbit, 3 Twisted) from nothing
    python frames.py 1            only the Rabbit
    python frames.py 0 --only 0,3,12      only these frames, as a trial: they go into ftrial\\<k>\\ ; no timeline, no sheet
    python frames.py --check      the checks by numbers (see check below); writes nothing but what it prints

What it writes, beside this file:
    frames\\<k>\\f_000.png ... f_015.png    the frames in play order, 960 x 600, white ground
    timeline_<k>.json                       size, frames a second, the frames' names, the steps, how long each step's last
                                            frame stays, and what step 4 says and shows for the fractal ("facts")
    looks\\run_<k>.png                      the sixteen frames on one sheet, numbered

This slide draws no shape itself. Its pictures are
    the frames of slide 1 (the three wishes): ..\\s1\\frames\\<k>\\f_018.png, f_040.png, f_062.png
    pairshape's finished pictures (one folder up): PQ.picture(k, option, view), PQ.twelve(k, 'solid')
and what it adds is the lettering above them (base's lettering) and, in step 4, the labels slide_common's rule gives
(step4: "a bulb on a body" at each bulb of 20 points or more where the widest bulb of the cut is 40 points wide or
more; one label "small pieces above the body" where it is less; none where no body has a waist). The facts the words
and the labels go by are those slide_common.py reads (..\\shapes8\\facts8.json), each option's by its key.

The six steps (a step's picture comes in evenly over FADE = 3 frames from the picture before; 12 frames a second):
    0  one frame: the three wishes of slide 1 side by side, lettered "1. Inflation", "2. Vertical bulbs",
       "3. Surface bulbs". The three frames are cut by ONE box (the box of everything that is not white ground in the
       three together, CUT_ROOM points of white round it) and made smaller by ONE factor: the largest at which the
       box is as wide as a third of the frame less the gaps (GAP at both edges and between the pictures).
    1  left the 3D shape of the whole circle, never reset (pairshape's solid, without its label), right the first wish;
       each at half size, each in its half of the frame, lettered above.
    2  pairshape's twelve small solids, as they are.
    3  left the cut of the whole circle's shape (pairshape's picture from the side, without its labels), right the
       second wish; each at half size, lettered above.
    4  pairshape's finished picture from the side of the pair step 4's line names (the first pair of the list with a
       body with a waist; the last pair of the list when no pair of the fractal has one), full size, as it is; with
       the labels of slide_common.step4: each label's line begins at the waist of its body (the fact 'waist_at'),
       its words stand on white ground (more.py's rule for a label: the shortest line, a stretch that runs over
       drawn places counted more, so the line comes to the waist over white ground and lies neither on what stands
       above the waist nor on another label's line).
    5  the second wish at full size, lettered "the next wish: vertical bulbs".
One rule places every picture that is lettered above (steps 0, 1, 3, 5): the middle of what is drawn in it stands
MID_Y points down the frame; the lettering's middle line stands LETTER_UP points above the top of what is drawn (of
the higher of the pictures that stand side by side), centred over its picture's place.
"""
import os, sys, json, time, math
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import more as M
import pairs as Q
import picks as P
import pickshape as PS
import pairshape as PQ
import slide_common as S

FRAMES = os.path.join(HERE, 'frames'); LOOKS = os.path.join(HERE, 'looks'); TRIAL = os.path.join(HERE, 'ftrial')
SLIDE1 = os.path.normpath(os.path.join(HERE, '..', 's1', 'frames'))
WISH = {1: 'f_018.png', 2: 'f_040.png', 3: 'f_062.png'}      # slide 1's frames at the end of its wishes 1, 2, 3
FPS = 12
FADE = 3                    # a step's picture comes in over this many frames
SS = B.SS
FW, FH = B.SIZE
PAPER_FROM = 250            # a point whose darkest of red, green, blue is at least this is white ground
GAP = 16                    # step 0: white between the three wishes and at the frame's two edges
CUT_ROOM = 6                # step 0: white kept round the box the three wishes are cut by
MID_Y = 320                 # the middle of what is drawn in a lettered picture stands this far down the frame
LETTER_UP = 34              # the lettering's middle line stands this far above the top of what is drawn
LETTER_HALF = 15            # half the height of a row of lettering (as base's labels count it)
EDGE = M.LABEL_EDGE         # lettering stays this far from the frame's edges
LINE_ROOM = 3               # step 4: a label's line keeps this far from what the picture draws ...
LINE_FREE = 8               # ... but for its first points: it begins on the waist
LINE_WEIGHT = 3.0           # ... and a stretch of the line that does not counts this many times M.THROUGH more
LINE_ON_MOST = 0.05         # the check: past its first points, at most this share of a label's line lies on drawn places
LINE_NEVER = 1.0e6          # ... and a line that runs through the words of one of the picture's own labels counts so much more that it is never taken

COUNTS = (1,) + (FADE,) * 5
NFRAMES = sum(COUNTS)
STAGES = []
_i = 0
for _n, _c in enumerate(COUNTS):
    STAGES.append((_n, _i, _i + _c - 1)); _i += _c


def names(): return ['f_%03d.png' % i for i in range(NFRAMES)]


def where(i):
    """frame i -> (step, the share of the step's fade that is done: above 0, 1 in the step's last frame)"""
    for n, a, b in STAGES:
        if a <= i <= b: return n, (i - a + 1.0) / (b - a + 1)
    raise ValueError('no frame %d' % i)


# ------------------------------------------------------------------------------------------------------ the pieces
def wish(k, n):
    """slide 1's frame at the end of its wish n (1, 2, 3) for fractal k, as it is (RGB)"""
    p = os.path.join(SLIDE1, str(k), WISH[n])
    if not os.path.isfile(p): raise SystemExit('a frame of slide 1 is not there: %s' % p)
    with Image.open(p) as im: return im.convert('RGB')


def drawn_box(im):
    """the box of everything in the picture that is not white ground: (left, top, right, bottom), right and bottom one past"""
    a = np.asarray(im).min(axis=2) < PAPER_FROM; ys = np.flatnonzero(a.any(axis=1)); xs = np.flatnonzero(a.any(axis=0))
    if not len(ys): raise SystemExit('a picture is all white')
    return int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1


def letter(layer, text, cx, cy):
    """a row of base's lettering on the see-through layer (drawn at twice the size), centred on (cx, cy) in finished
    points -> the box of its words in finished points (left, top, right, bottom), as base's labels count it"""
    fnt = B.font(24 * SS, False); dr = ImageDraw.Draw(layer); tw = dr.textlength(text, font=fnt)
    dr.text((cx * SS - tw / 2.0, cy * SS - fnt.size * 0.66), text, fill=B.INK + (255,), font=fnt)
    return (cx - tw / (2.0 * SS), cy - LETTER_HALF, cx + tw / (2.0 * SS), cy + LETTER_HALF)


def layer(): return Image.new('RGBA', (FW * SS, FH * SS), (255, 255, 255, 0))


def lay(pic, lyr):
    """the see-through layer (twice the size) made smaller and laid over the finished picture"""
    out = pic.convert('RGBA'); out.alpha_composite(lyr.resize((FW, FH), Image.LANCZOS)); return out.convert('RGB')


def paste(canvas, im, x, y):
    """im with its upper left at (x, y) of the canvas; what sticks out of the canvas is left out"""
    canvas.paste(im, (int(x), int(y)))


_P = {}


def kit(k):
    if k not in _P: _P[k] = {}
    return _P[k]


def facts4(k):
    """what step 4 says and shows for fractal k (slide_common's rule on the facts slide_common reads)"""
    return S.step4(S.FACTS[k])


def shown_pair(k):
    """the key of the pair whose cut step 4 shows (for scripts only)"""
    return facts4(k)['key']


def pic0(k):
    """step 0: the three wishes side by side -> (the picture, what was put where)"""
    ims = [wish(k, n) for n in (1, 2, 3)]; boxes = [drawn_box(im) for im in ims]; W0, H0 = ims[0].size
    U = (max(0, min(b[0] for b in boxes) - CUT_ROOM), max(0, min(b[1] for b in boxes) - CUT_ROOM), min(W0, max(b[2] for b in boxes) + CUT_ROOM), min(H0, max(b[3] for b in boxes) + CUT_ROOM))
    uw, uh = U[2] - U[0], U[3] - U[1]; cell = (FW - 4 * GAP) / 3.0
    f = min(1.0, cell / uw, (FH - 2 * (LETTER_UP + LETTER_HALF + EDGE)) / float(uh))
    w, h = int(round(uw * f)), int(round(uh * f)); top = min(b[1] for b in boxes); bot = max(b[3] for b in boxes)
    y0 = int(round(MID_Y - ((top + bot) / 2.0 - U[1]) * f)); out = Image.new('RGB', (FW, FH), B.WHITE); lyr = layer(); info = {'box': U, 'factor': f, 'cells': [], 'letters': []}
    cy = y0 + (top - U[1]) * f - LETTER_UP
    for j, im in enumerate(ims):
        x0 = int(round(GAP + j * (cell + GAP) + (cell - w) / 2.0))
        paste(out, im.crop(U).resize((w, h), Image.LANCZOS), x0, y0); info['cells'].append((x0, y0, x0 + w, y0 + h))
        info['letters'].append((S.LETTER_WISHES[j], letter(lyr, S.LETTER_WISHES[j], x0 + w / 2.0, cy)))
    info['before'] = out.copy()
    return lay(out, lyr), info


def side_by_side(left, right, text_l, text_r):
    """steps 1 and 3: two pictures at half size, each in its half of the frame, lettered above -> (picture, what was put where)"""
    out = Image.new('RGB', (FW, FH), B.WHITE); lyr = layer(); info = {'cells': [], 'letters': [], 'drawn': []}; tops = []; small = []
    for j, im in enumerate((left, right)):
        s = im.resize((im.size[0] // 2, im.size[1] // 2), Image.LANCZOS); b = drawn_box(s); y0 = int(round(MID_Y - (b[1] + b[3]) / 2.0)); x0 = j * (FW // 2)
        small.append((s, x0, y0)); tops.append(y0 + b[1]); info['cells'].append((x0, y0, x0 + s.size[0], y0 + s.size[1])); info['drawn'].append((x0 + b[0], y0 + b[1], x0 + b[2], y0 + b[3]))
    for s, x0, y0 in small: paste(out, s, x0, y0)
    cy = min(tops) - LETTER_UP
    for j, text in enumerate((text_l, text_r)): info['letters'].append((text, letter(lyr, text, FW / 4.0 + j * FW / 2.0, cy)))
    info['before'] = out.copy()
    return lay(out, lyr), info


def pic1(k):
    return side_by_side(PQ.picture(k, 'circle', 'solid', plain=True), wish(k, 1), S.LETTER_B, S.LETTER_FIRST)


def pic2(k):
    im, boxes = PQ.twelve(k, 'solid'); return im.convert('RGB'), {'boxes': boxes}


def pic3(k):
    return side_by_side(PQ.picture(k, 'circle', 'side', plain=True), wish(k, 2), S.LETTER_CUT, S.LETTER_SECOND)


def own_labels(k, pair):
    """the boxes of the words of the labels pairshape's finished picture from the side has already (finished points)"""
    nt = PQ.note(k, pair, 'side') or {}
    return [tuple(L['box']) for L in nt.get('labels', []) if isinstance(L, dict) and 'box' in L]


def near_drawn(k, pair):
    """where the finished picture from the side draws something (the shape, its lines, its own labels with their
    lines) or comes within LINE_ROOM points of it: [down, across], finished points"""
    drawn = (np.asarray(PQ.picture(k, pair, 'side').convert('RGB')) < PAPER_FROM).any(axis=2)
    return ndi.binary_dilation(drawn, structure=np.ones((3, 3), bool), iterations=LINE_ROOM)


def over_drawn(near, frm, to):
    """the share of a label's line from frm to to (finished points) that runs over drawn places or within LINE_ROOM
    points of them, the first LINE_FREE points from frm left out (the line begins ON the waist)"""
    n = max(2, int(math.hypot(to[0] - frm[0], to[1] - frm[1]))); t = np.linspace(0.0, 1.0, n + 1)
    px = frm[0] + t * (to[0] - frm[0]); py = frm[1] + t * (to[1] - frm[1]); far = np.hypot(px - frm[0], py - frm[1]) > LINE_FREE
    if not far.any(): return 0.0
    hit = near[np.clip(np.rint(py).astype(int), 0, FH - 1), np.clip(np.rint(px).astype(int), 0, FW - 1)]
    return float(hit[far].mean())


def words_room(k, pair):
    """the boxes of the words of the picture's own labels, each with M.LABEL_ROOM points of white round it: where no
    line of this slide's labels may run (a line through another label's words reads as part of that label)"""
    return [(bx[0] - M.LABEL_ROOM, bx[1] - M.LABEL_ROOM, bx[2] + M.LABEL_ROOM, bx[3] + M.LABEL_ROOM) for bx in own_labels(k, pair)]


def runs_through(frm, ex, ey, box):
    """does the straight line from frm to (ex, ey) run through the box (left, top, right, bottom)? ex, ey: one line's
    end or arrays of many; looked at point by point along the line (every point of its length at least)"""
    ex = np.atleast_1d(np.asarray(ex, np.float32)); ey = np.atleast_1d(np.asarray(ey, np.float32)); fx, fy = np.float32(frm[0]), np.float32(frm[1])
    n = int(math.ceil(float(np.hypot(ex - fx, ey - fy).max()))) + 2; t = np.linspace(0.0, 1.0, n, dtype=np.float32)[None, :]
    X = fx + t * (ex[:, None] - fx); hit = (X >= box[0]) & (X <= box[2]); del X
    Y = fy + t * (ey[:, None] - fy); hit &= (Y >= box[1]) & (Y <= box[3])
    return hit.any(axis=1)


def free_ground(k, pair):
    """where the words of one of this slide's labels may stand in the finished picture from the side ([down, across],
    finished points): white ground with M.LABEL_ROOM points round it, and on no row of one of the picture's own
    labels (two labels on one row read as one row of words)"""
    im = PQ.picture(k, pair, 'side'); big = im.resize((FW * SS, FH * SS), Image.NEAREST).convert('RGBA'); dr = ImageDraw.Draw(big)
    for bx in own_labels(k, pair): dr.rectangle((0, (bx[1] - M.LABEL_ROOM) * SS, FW * SS, (bx[3] + M.LABEL_ROOM) * SS), fill=B.INK + (255,))
    busy = (np.asarray(B.finish(big)) < 250).any(axis=2)
    return ~ndi.binary_dilation(busy, structure=ndi.generate_binary_structure(2, 2), iterations=M.LABEL_ROOM)


def line_ends(k, pair, text, waist, taken=()):
    """every place more.py's rule tries as the end of the line of a label with these words whose line begins at the
    waist: the words have white ground there (free_ground), stand on the side away from the line, lie on none of the
    boxes `taken`, the line is at least M.LINE_LEAST long and runs through the words of none of the picture's own
    labels -> [(across, down)]. (For the check: is there a place whose line keeps off the drawn places?)"""
    xs, ys, ok_l, ok_r = M._boxes(free_ground(k, pair), M._text_wide(text), taken); rooms = words_room(k, pair)
    cx, cy = np.meshgrid(xs.astype(np.float64), ys.astype(np.float64)); ok = np.where(cx > waist[0], ok_l, ok_r) & (np.hypot(cx - waist[0], cy - waist[1]) >= M.LINE_LEAST)
    ex, ey = cx[ok], cy[ok]
    if not len(ex): return []
    never = np.zeros(len(ex), bool)
    for bx in rooms: never |= runs_through(waist, ex, ey, bx)
    return [(float(a), float(b)) for a, b in zip(ex[~never], ey[~never])]


def _line_to_box(frm, to, box):
    """how near the straight line from frm to `to` comes to the box (0 when it runs through it), looked at every half point"""
    n = int(math.ceil(math.hypot(to[0] - frm[0], to[1] - frm[1]) * 2.0)) + 2; t = np.linspace(0.0, 1.0, n)
    X = frm[0] + t * (to[0] - frm[0]); Y = frm[1] + t * (to[1] - frm[1])
    dx = np.maximum(np.maximum(box[0] - X, X - box[2]), 0.0); dy = np.maximum(np.maximum(box[1] - Y, Y - box[3]), 0.0)
    return float(np.hypot(dx, dy).min())


def bulb_labels(k):
    """step 4: the labels slide_common.step4 gives for the shown cut (their words and the waist each one's line begins
    at), placed: a label's words stand on white ground of the finished picture that is not on the rows of one of the
    picture's own labels (found once per fractal). more.py's rule for a label: the shortest line, where a stretch
    of the line that runs over something the picture draws (or within LINE_ROOM points of it) counts M.THROUGH times
    more: the line comes to the waist from the side, over white ground, and does not lie on what stands above the
    waist, on the neck it points at, or on another label's line. A line that would run through the words of one of
    the picture's own labels (words_room) is never taken. One way for every label, whatever its words."""
    p = kit(k)
    if 'labels4' not in p:
        f4 = facts4(k); out = []
        if f4['labels']:
            pair = shown_pair(k); near = near_drawn(k, pair); rooms = words_room(k, pair); free = free_ground(k, pair)
            for text, (x, y) in f4['labels']:
                tw = M._text_wide(text)
                def through(px, py, x=x, y=y):
                    hit = near[np.clip(np.rint(py).astype(int), 0, FH - 1), np.clip(np.rint(px).astype(int), 0, FW - 1)]
                    cost = (hit & (np.hypot(px - x, py - y) > LINE_FREE)) * LINE_WEIGHT
                    ex, ey = px[:, -1], py[:, -1]; never = np.zeros(len(ex), bool)          # the last place looked at along a line is the line's end
                    for bx in rooms: never |= runs_through((x, y), ex, ey, bx)
                    return np.where(never[:, None], LINE_NEVER, cost)
                got = M._search(free, tw, [(float(x), float(y))], [PS._box(o) for o in out], through)
                if got is None: raise SystemExit('fractal %d: the label "%s" found no white ground' % (k, text))
                a, to, side = got
                if any(runs_through((x, y), to[0], to[1], bx)[0] for bx in rooms):
                    raise SystemExit('fractal %d: the label "%s" found no line that keeps off the words of the picture\'s own labels' % (k, text))
                L = {'text': text, 'frm': (float(x) * SS, float(y) * SS), 'to': (to[0] * SS, to[1] * SS), 'side': side, 'anchor': a, 'waist': (float(x), float(y))}
                L['over'] = over_drawn(near, (float(x), float(y)), to); out.append(L)
        p['labels4'] = out
    return p['labels4']


def pic4(k):
    """pairshape's finished picture from the side with this slide's labels. A label's line is laid on as it is (no
    white ground under the line: it runs over white ground, and nothing the picture draws is wiped out by it)."""
    pair = shown_pair(k); im = PQ.picture(k, pair, 'side').convert('RGB'); labels = bulb_labels(k); lyr = layer()
    for L in labels: B.label(lyr, L['frm'], L['to'], L['text'], L['side'])
    return (lay(im, lyr) if labels else im), {'labels': labels, 'before': im}


def pic5(k):
    im = wish(k, 2); b = drawn_box(im); y0 = int(round(MID_Y - (b[1] + b[3]) / 2.0)); out = Image.new('RGB', (FW, FH), B.WHITE); paste(out, im, 0, y0); lyr = layer()
    info = {'cells': [(0, y0, im.size[0], y0 + im.size[1])], 'drawn': [(b[0], y0 + b[1], b[2], y0 + b[3])], 'before': out.copy()}
    info['letters'] = [(S.LETTER_NEXT, letter(lyr, S.LETTER_NEXT, FW / 2.0, y0 + b[1] - LETTER_UP))]
    return lay(out, lyr), info


PICS = (pic0, pic1, pic2, pic3, pic4, pic5)


def picture(k, n):
    """the picture of step n for fractal k (the step's last frame) and what was put where"""
    p = kit(k)
    if ('pic', n) not in p: p[('pic', n)] = PICS[n](k)
    return p[('pic', n)]


def draw(k, i):
    """frame i of fractal k as a finished picture"""
    n, t = where(i)
    if n == 0 or t >= 1.0: return picture(k, n)[0]
    a = np.asarray(picture(k, n - 1)[0], np.float32); b = np.asarray(picture(k, n)[0], np.float32)
    return Image.fromarray(np.clip(np.rint(a * (1 - t) + b * t), 0, 255).astype(np.uint8), 'RGB')


def save(im, folder, k, i):
    d = os.path.join(folder, str(k)); os.makedirs(d, exist_ok=True)
    tmp = os.path.join(d, '_f_%03d.tmp' % i); im.save(tmp, format='PNG'); os.replace(tmp, os.path.join(d, 'f_%03d.png' % i))


def write_timeline(k):
    t = {"size": [FW, FH], "fps": FPS, "frames": names(), "stages": [{"n": n, "first": a, "last": b} for n, a, b in STAGES],
         "hold_ms": {str(n): S.HOLD_MS[n] for n in S.STAGES}, "facts": facts4(k)}
    p = os.path.join(HERE, 'timeline_%d.json' % k)
    with open(p + '.tmp', 'w', encoding='utf-8') as fh: json.dump(t, fh)
    os.replace(p + '.tmp', p); return p


def run_sheet(k):
    """the sixteen frames in order on one sheet, numbered"""
    ncol = 4; w, h = FW // 2, FH // 2; bar = 16; nrow = (NFRAMES + ncol - 1) // ncol
    sh = Image.new('RGB', (ncol * w, nrow * (h + bar)), (255, 255, 255)); dr = ImageDraw.Draw(sh); ends = {b: n for n, a, b in STAGES}
    for i in range(NFRAMES):
        im = Image.open(os.path.join(FRAMES, str(k), 'f_%03d.png' % i)).convert('RGB').reduce(2); x = (i % ncol) * w; y = (i // ncol) * (h + bar); n, t = where(i)
        sh.paste(im, (x, y + bar)); dr.text((x + 4, y + 2), '%s  frame %d  step %d%s' % (B.F[k]['name'], i, n, ', its last frame' if i in ends else ''), fill=(40, 40, 40))
        dr.rectangle((x, y + bar, x + w - 1, y + bar + h - 1), outline=(200, 203, 208))
    os.makedirs(LOOKS, exist_ok=True); p = os.path.join(LOOKS, 'run_%d.png' % k); tmp = p + '.tmp'; sh.save(tmp, format='PNG'); os.replace(tmp, p); return p


# ---------------------------------------------------------------------------------------------- the checks by numbers
def is_white(im, box, room=0):
    """is the picture white ground in the box (finished points), with `room` points round it, and the box inside the frame?"""
    x0, y0, x1, y1 = box
    if x0 < EDGE or y0 < EDGE or x1 > FW - EDGE or y1 > FH - EDGE: return False
    a = np.asarray(im)[max(0, int(math.floor(y0)) - room):int(math.ceil(y1)) + room + 1, max(0, int(math.floor(x0)) - room):int(math.ceil(x1)) + room + 1]
    return bool((a >= PAPER_FROM).all())


def check(ks):
    """the checks by numbers; gives the number of faults"""
    faults = 0
    def say(ok, text):
        nonlocal faults
        if not ok: faults += 1
        print('   %s  %s' % ('holds' if ok else 'FAILS', text), flush=True)
    print('==== the words against the facts', flush=True)
    for line in S.FOUND['lines']: print('          ' + line, flush=True)
    F = S.FACTS; wa = lambda b: b.get('waist') is not None; wr = lambda b: b.get('as_written') is not None      # worked out here once more, both ways of reading the rule
    whole = ('circle',) + tuple(P.PICKS); twelve = tuple(PQ.OPTIONS)                                                # the options by key, from the shared scripts themselves
    def any_body(f, opts): return any(f(b) for k in F for o in opts for b in F[k][o]['bodies'])
    def every_body(f): return any(F[k][o]['bodies'] and all(f(b) for b in F[k][o]['bodies']) for k in F for o in twelve)
    say(tuple(S.OPTIONS) == twelve and tuple(S.TWO_POINTS) == tuple(Q.PAIRS) and tuple(S.WHOLE_CIRCLE) == whole,
        'the twelve options are the shared script\'s, key for key and in its order: %s' % ', '.join(twelve))
    want_3 = S.stands_of(not any_body(wa, whole), not any_body(wr, whole), any_body(wa, whole), any_body(wr, whole))
    want_u = S.stands_of(not every_body(wa), not every_body(wr), any_body(wa, twelve), any_body(wr, twelve))
    say(S.UNDER == (S.UNDER_ELSE if want_u == 'other' else S.UNDER_GIVEN) and S.LINE_3 == (S.LINE_3_ELSE if want_3 == 'other' else S.LINE_3_GIVEN),
        'the text under the heading and step 3\'s line are the ones the tests (a) and (b) leave standing by the one rule (the given sentence if it holds whichever way the rule of the waist is read; else the other one if that holds both ways; else the given one): %s (%s); %s (%s)'
        % ('under the heading as given' if S.UNDER == S.UNDER_GIVEN else 'under the heading the other sentence', want_u, 'step 3 as given' if S.LINE_3 == S.LINE_3_GIVEN else 'step 3 the other sentence', want_3))
    say(not S.FOUND['c_missing'], 'each of step 2\'s four words is, by the numbers, the word of at least one of the twelve shapes of each fractal' + (': MISSING %s' % S.FOUND['c_missing'] if S.FOUND['c_missing'] else ''))
    keys = ('top', 'outside', 'gaps', 'bare', 'volume', 'at_cut')
    for k in ks:
        name = B.F[k]['name']; print('==== %d %s' % (k, name), flush=True)
        # 1. the facts the words go by are pairshape's own, counted now
        bad = []
        for o in twelve:
            live = PQ.facts(k, o); kept = S.FACTS[k][o]
            if any(live[key] != kept[key] for key in keys) or [(b['waist'], b['bulb_top'], b.get('bulb_points'), b['top'], b['goes_on'], b.get('waist_at')) for b in live['bodies']] \
                    != [(b['waist'], b['bulb_top'], b.get('bulb_points'), b['top'], b['goes_on'], b.get('waist_at')) for b in kept['bodies']]: bad.append(o)
        say(not bad, 'the facts of the twelve options as slide_common reads them, each by its key, are pairshape\'s own, worked out now (top, outside, gaps, bare, volume, the share at the cut-off, every body\'s top, whether it goes on, its waist, its bulb\'s top and width in points, the waist\'s place)' + (': DIFFER for %s' % bad if bad else ''))
        # 2. step 4's pair, sentence and labels by the rule of the plan of the slide, worked out here once more from pairshape's own facts
        first = next((pair for pair in Q.PAIRS if any(b['waist'] is not None for b in PQ.facts(k, pair)['bodies'])), None)
        f4 = facts4(k); line = S.stage_line(4, f4); pair = first if first is not None else Q.PAIRS[-1]
        wb = [b for b in PQ.facts(k, pair)['bodies'] if b['waist'] is not None]; want_labels = []; hs = PS.cut_heights(k)
        if first is None:
            want = '4. With two points and this fractal no bulb stands on a body in any of the six shapes. Here, with %s, the outline stays close to the shape of slide 6.' % Q.WORD[pair]
            say(f4['key'] == pair and f4['kind'] == 'none' and line == want and not f4['labels'],
                'no pair of this fractal has a body with a waist: the last pair of the list is shown ("%s"), step 4\'s line is the one for that, no label' % Q.WORD[pair])
        else:
            wide = [float(b['bulb_points']) for b in wb]; big = wb[wide.index(max(wide))]; top = float(big['bulb_top'])
            reaches = bool(big['goes_on']) and round(float(hs[-1]), 4) == round(top, 4)     # the cut's own highest height: is the widest bulb kept there?
            if max(wide) >= 40.0:
                want = ('4. With two points a bulb can stand on a body. Here, with %s: above the big bodies of this cut the outline narrows and widens again into a bulb. ' % Q.WORD[pair]
                        + ('The largest goes on above the picture.' if reaches else 'The largest is %.2f high at its top.' % top))
                want_labels = [('a bulb on a body', b) for b in wb if float(b['bulb_points']) >= 20.0]; kind = 'bulb'
            else:
                want = ('4. With two points something can stand on a body. Here, with %s: above the top of the big body stand small pieces, joined to it by a hair at most. '
                        'A first sign, not yet a bulb.' % Q.WORD[pair])
                want_labels = [('small pieces above the body', big)]; kind = 'pieces'
            say(f4['key'] == pair and f4['kind'] == kind and line == want and f4['at_cut'] == reaches,
                'the first pair in the list\'s order with a body with a waist is "%s" (number %d of the list): what stands above a waist on its cut is %s points wide; the widest, %.1f points, is %s, so the line speaks of %s; its top is %.4f, the cut\'s highest height %.4f (cut-off %.5f): %s; that pair\'s cut is shown'
                % (Q.WORD[pair], Q.PAIRS.index(pair) + 1, ' and '.join('%.1f' % v for v in wide), max(wide), '40 points or more' if max(wide) >= 40.0 else 'under 40 points',
                   'a bulb' if kind == 'bulb' else 'small pieces', top, float(hs[-1]), PQ.CUT[k], 'it goes on above the picture' if reaches else 'it ends inside the picture'))
        print('          step 4\'s line: %s' % line, flush=True)
        # 3. the labels of step 4
        im4, i4 = picture(k, 4); labels = i4['labels']
        say([L['text'] for L in labels] == [t for t, b in want_labels] and [t for t, at in f4['labels']] == [t for t, b in want_labels],
            'step 4: %d label%s%s, as the rule gives (a bulb of 20 points or more where the widest is 40 or more: "a bulb on a body"; the widest one where it is less: "small pieces above the body"; no waist: none)'
            % (len(labels), '' if len(labels) == 1 else 's', (': ' + ', '.join('"%s"' % L['text'] for L in labels)) if labels else ''))
        others = own_labels(k, shown_pair(k))
        for j, L in enumerate(labels[:len(want_labels)]):
            body = want_labels[j][1]; d = math.hypot(L['frm'][0] / SS - body['waist_at'][0], L['frm'][1] / SS - body['waist_at'][1]); bx = PS._box(L)
            apart = all(bx[3] + 2 < o[1] or o[3] + 2 < bx[1] for o in others) and all(bx[2] + 2 < o[0] or o[2] + 2 < bx[0] or bx[3] + 2 < o[1] or o[3] + 2 < bx[1] for o in [PS._box(o) for o in labels[:j]])
            say(d <= 1.0 and is_white(i4['before'], bx) and apart, 'step 4, label %d: its line begins %.2f points from the waist\'s place (%.1f, %.1f; the waist is %.3f high, its bulb\'s top %.3f) and runs %.0f points to (%.0f, %.0f); the words %.0f..%.0f across, %.0f..%.0f down, inside the frame, on white ground, on no row of the picture\'s own labels and on no other label'
                % (j + 1, d, body['waist_at'][0], body['waist_at'][1], body['waist'], body['bulb_top'], math.hypot(L['to'][0] - L['frm'][0], L['to'][1] - L['frm'][1]) / SS, L['to'][0] / SS, L['to'][1] / SS, bx[0], bx[2], bx[1], bx[3]))
            fr = (L['frm'][0] / SS, L['frm'][1] / SS); to = (L['to'][0] / SS, L['to'][1] / SS); drawn = (np.asarray(i4['before']) < PAPER_FROM).any(axis=2)
            on = over_drawn(drawn, fr, to); up = over_drawn(drawn, fr, (fr[0], max(EDGE, bx[1] - 60.0)))
            if on <= LINE_ON_MOST:
                say(True, 'step 4, label %d: its line comes to the waist over white ground: past its first %d points, %.3f of it lies on something the picture draws (at most %.2f; a line straight up from this waist would lie on drawn places for %.3f of its length)'
                    % (j + 1, LINE_FREE, on, LINE_ON_MOST, up))
            else:                                                     # is there a place for these words whose line keeps off the drawn places? Every place the rule tries is looked at
                ends = line_ends(k, shown_pair(k), L['text'], fr, [PS._box(o) for o in labels[:j]]); shares = [over_drawn(drawn, fr, e) for e in ends]; clean = sum(1 for s in shares if s <= LINE_ON_MOST)
                say(clean == 0, 'step 4, label %d: past its first %d points %.3f of its line lies on something the picture draws (more than %.2f): it runs over what stands above its waist. No place for these words lets a line come to the waist over white ground: of the %d places where the words have white ground and the line keeps off the other labels\' words, %d have a line with at most %.2f on drawn places (the least of all: %.3f)'
                    % (j + 1, LINE_FREE, on, LINE_ON_MOST, len(ends), clean, LINE_ON_MOST, min(shares) if shares else float('nan')))
            rooms = words_room(k, shown_pair(k)); nearest = min([_line_to_box(fr, to, bx) for bx in rooms] or [float('inf')])
            say(not any(runs_through(fr, to[0], to[1], bx)[0] for bx in rooms),
                'step 4, label %d: its line runs through the words of none of the picture\'s %d own labels (%d points of white kept round their words; the line comes no nearer than %.0f points to that white)'
                % (j + 1, len(rooms), M.LABEL_ROOM, nearest))
        if labels:
            d = np.abs(np.asarray(im4, int) - np.asarray(i4['before'], int)).max(axis=2); far = np.ones(d.shape, bool)
            for L in labels:
                bx = PS._box(L); xs = sorted((L['frm'][0] / SS, L['to'][0] / SS)); ys = sorted((L['frm'][1] / SS, L['to'][1] / SS))
                far[max(0, int(bx[1]) - 4):int(bx[3]) + 5, max(0, int(bx[0]) - 6):int(bx[2]) + 7] = False; far[max(0, int(ys[0]) - 4):int(ys[1]) + 5, max(0, int(xs[0]) - 4):int(xs[1]) + 5] = False
            say(int(d[far].max()) == 0, 'step 4: away from the label%s the picture is pairshape\'s finished picture from the side, point for point' % ('' if len(labels) == 1 else 's'))
        else:
            say(np.array_equal(np.asarray(im4), np.asarray(PQ.picture(k, shown_pair(k), 'side').convert('RGB'))), 'step 4: the picture is pairshape\'s finished picture from the side, point for point (no label)')
        # 4. step 2 is pairshape's twelve
        say(np.array_equal(np.asarray(picture(k, 2)[0]), np.asarray(PQ.twelve(k, 'solid')[0].convert('RGB'))), 'step 2: the picture is pairshape\'s twelve small solids, point for point')
        # 5. the lettered pictures: sizes, places, lettering
        im0, i0 = picture(k, 0); cells = i0['cells']; f = i0['factor']; U = i0['box']; whole = True
        for n in (1, 2, 3):
            b = drawn_box(wish(k, n)); whole &= U[0] <= b[0] and U[1] <= b[1] and U[2] >= b[2] and U[3] >= b[3]
        say(whole and all(c[0] >= GAP - 1 and c[2] <= FW - GAP + 1 and c[1] >= 0 and c[3] <= FH for c in cells) and all(cells[j][2] + GAP - 1 <= cells[j + 1][0] for j in (0, 1)),
            'step 0: the three wishes are cut by one box (%d..%d across, %d..%d down of slide 1\'s frame: nothing that is drawn is cut away) and made smaller by one factor, %.4f; each is %d x %d, they stand %d points apart, inside the frame'
            % (U[0], U[2], U[1], U[3], f, cells[0][2] - cells[0][0], cells[0][3] - cells[0][1], cells[1][0] - cells[0][2]))
        for n, half in ((1, True), (3, True), (5, False)):
            imn, inf = picture(k, n); ok = True; parts = []
            for c, d_ in zip(inf['cells'], inf['drawn']):
                want_w = FW // 2 if half else FW; ok &= (c[2] - c[0]) == want_w and d_[1] >= 0 and d_[3] <= FH and d_[0] >= 0 and d_[2] <= FW and abs((d_[1] + d_[3]) / 2.0 - MID_Y) <= 1.0
                parts.append('%d wide, what is drawn in it %d..%d across and %d..%d down' % (c[2] - c[0], d_[0], d_[2], d_[1], d_[3]))
            say(ok, 'step %d: %s; the middle of what is drawn stands %d points down, nothing of it is outside the frame' % (n, '; '.join(parts), MID_Y))
        for n in (0, 1, 3, 5):
            imn, inf = picture(k, n); boxes = [b for t, b in inf['letters']]
            ok = all(is_white(inf['before'], b, 2) for b in boxes) and all(boxes[j][2] + 8 <= boxes[j + 1][0] for j in range(len(boxes) - 1))
            say(ok, 'step %d: the lettering %s: inside the frame, on white ground, none touching another' % (n, '; '.join('"%s" %.0f..%.0f across, %.0f..%.0f down' % (t, b[0], b[2], b[1], b[3]) for t, b in inf['letters'])))
        # 6. the frames: a step's last frame is its picture, the frames between go over evenly
        worst = 0.0; ends_ok = True
        for n, a, b in STAGES:
            ends_ok &= np.array_equal(np.asarray(draw(k, b)), np.asarray(picture(k, n)[0]))
            if n == 0: continue
            pa = np.asarray(picture(k, n - 1)[0], float); pb = np.asarray(picture(k, n)[0], float)
            for i in range(a, b):
                t = where(i)[1]; worst = max(worst, float(np.abs(np.asarray(draw(k, i), float) - (pa * (1 - t) + pb * t)).max()))
        say(ends_ok and worst <= 0.5 + 1e-6, 'the %d frames: each step\'s last frame is the step\'s picture; the %d frames before it are the picture before and the new one mixed evenly (a third, two thirds; furthest off %.2f of 255)' % (NFRAMES, FADE - 1, worst))
        d = os.path.join(FRAMES, str(k))
        if os.path.isdir(d) and all(os.path.isfile(os.path.join(d, nm)) for nm in names()):
            same = all(np.array_equal(np.asarray(Image.open(os.path.join(d, nm)).convert('RGB')), np.asarray(draw(k, i))) for i, nm in enumerate(names()))
            say(same, 'the %d frames kept in frames\\%d\\ are these frames, point for point' % (NFRAMES, k))
            gp = os.path.join(HERE, '%s-%s.gif' % (S.NAME, dict((kk, word) for kk, nm, word in S.FRACTALS)[k]))
            if os.path.isfile(gp):                                  # the animated picture as it is kept: where is the fractal's name, and does it lie on anything?
                import make_gif as G
                size = G.pic_size((FW, FH)); small = [np.asarray(S.open_frame(os.path.join(d, nm), size)) for nm in names()]; place = G.name_place(small, name)
                bx = [b for x, y, b in G.name_boxes(name, size[0], size[1])[3] if (x, y) == (place[0], place[1])][0]; T = S.load_timeline(FRAMES, k); top_h = G.layout(T)['top'].size[1]
                g = Image.open(gp); seen = []; on_drawn = []
                for i in range(NFRAMES):
                    g.seek(i); box = np.asarray(g.convert('RGB'))[top_h + bx[1]:top_h + bx[3], bx[0]:bx[2]].min(axis=2); own = small[i][bx[1]:bx[3], bx[0]:bx[2]].min(axis=2)
                    has = int(((box < 200) & (own >= 250)).sum()) >= 20          # dark points where the frame itself is white ground: the name's ink
                    seen.append(has); on_drawn.append(has and not bool((own >= 250).all()))
                say(seen == list(place[3]) and not any(on_drawn) and sum(seen) > NFRAMES // 2,
                    'the animated picture as kept: the fractal\'s name stands at (%d, %d) of %d x %d in %d of its %d frames%s; in each of them its corner is white ground in the frame itself, so the name lies on nothing a frame draws and nothing is wiped out for it'
                    % (place[0], place[1], size[0], size[1], sum(seen), NFRAMES, '' if all(seen) else ' (not in the frames %s, which draw into that corner)' % ', '.join(str(i) for i in range(NFRAMES) if not seen[i])))
            tp = os.path.join(HERE, 'timeline_%d.json' % k)
            if os.path.isfile(tp):
                with open(tp, encoding='utf-8') as fh: J = json.load(fh)
                say(J.get('facts') == facts4(k) and J.get('frames') == names() and J.get('hold_ms') == {str(n): S.HOLD_MS[n] for n in S.STAGES} and J.get('fps') == FPS,
                    'the kept timeline holds these frames, %d a second, the stays %s ms, and what step 4 says' % (FPS, ', '.join(str(S.HOLD_MS[n]) for n in S.STAGES)))
    return faults


def main(argv):
    pos = []; i = 0
    while i < len(argv):                                             # the fractals: the numbers that are not a switch's value
        if argv[i] in ('--only',): i += 2; continue
        if not argv[i].startswith('-'): pos.append(int(argv[i]))
        elif argv[i] not in ('--check',): raise SystemExit('unknown switch %s (known here: --only, --check)' % argv[i])
        i += 1
    ks = pos or list(B.K_ALL)
    for k in ks:
        if k not in B.K_ALL: raise SystemExit('fractals are %s' % (B.K_ALL,))
    print('frames of %d x %d, %d a second; frames per step %s, %d in all; steps %s; the last frame of a step stays %s ms'
          % (FW, FH, FPS, COUNTS, NFRAMES, ['%d: %d to %d' % st for st in STAGES], ', '.join(str(S.HOLD_MS[n]) for n in S.STAGES)), flush=True)
    if '--check' in argv: return 0 if check(ks) == 0 else 1
    only = None
    if '--only' in argv: only = sorted(set(int(x) for x in argv[argv.index('--only') + 1].split(',') if x.strip() != ''))
    which = only if only is not None else list(range(NFRAMES)); folder = TRIAL if only is not None else FRAMES; t0 = time.time()
    for k in ks:
        t1 = time.time()
        for i in which: save(draw(k, i), folder, k, i)
        f4 = facts4(k)
        print('%s: %d frames in %s (%.1f s); step 4 shows the pair %s%s' % (B.F[k]['name'], len(which), os.path.join(folder, str(k)), time.time() - t1, S.opt_told(f4['key']),
              ': no pair has a body with a waist' if f4['kind'] == 'none' else ': the widest bulb of its cut is %.1f points wide (%s), %s'
              % (f4['widest'], 'a bulb' if f4['kind'] == 'bulb' else 'small pieces', ', '.join('label "%s" to (%.0f, %.0f)' % (L['text'], L['to'][0] / SS, L['to'][1] / SS) for L in bulb_labels(k)))), flush=True)
    if only is None:
        for k in ks:
            d = os.path.join(FRAMES, str(k)); keep = set(names())
            for nm in os.listdir(d):                                # nothing of an older run stays behind
                if nm not in keep: os.remove(os.path.join(d, nm))
            if not all(os.path.isfile(os.path.join(d, nm)) for nm in keep): raise SystemExit('frames of fractal %d are missing' % k)
            print('   ' + write_timeline(k), flush=True); print('   ' + run_sheet(k), flush=True)
    print('done in %.0f s' % (time.time() - t0), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
