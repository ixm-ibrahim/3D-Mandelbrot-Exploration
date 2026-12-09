# -*- coding: utf-8 -*-
"""frames.py [k ...] [--only 0,12,30] [--check] [--steps] [--procs n] : the frames of the slide "the two ends"

    python frames.py              all three fractals (0 the Basilica, 1 the Rabbit, 3 Twisted) from nothing
    python frames.py 1            only the Rabbit
    python frames.py 0 --only 0,12,30     only these frames, as a trial: they go into ftrial\\<k>\\ ; no timeline, no sheet
    python frames.py --check      draws each step's last frame a second time, piece by piece, and says how far the two
                                  differ (they must not differ at all); says at which frame the point's verdict changes
                                  and whether that is the first frame with red on the circle's rim; says where every
                                  label stands and whether its words have white ground inside the frame; writes nothing
    python frames.py --steps      reads the frames that are there and says how much changes from each frame to the
                                  next (ftrial\\steps.txt): a pair that stands out among its neighbours would be a jump

What it writes, beside this file:
    frames\\<k>\\f_000.png ...     the frames in play order, 960 x 600, white ground
    timeline_<k>.json             size, frames a second, the frames' names, the steps, how long each step's last frame stays
    looks\\run_<k>.png            every third frame and each step's last frame on one sheet, numbered

Every frame is built out of the pieces of more.py and base.py (both one folder up). The view is more.py's view of
one point with the height gauge at the right, the same in every frame. A frame is written under another name and put
in its place in one move; the timeline of a fractal is written when all its frames are there.

The four steps (the numbers of frames are COUNTS, the same for the three fractals):
    0  one frame: the low point (kept) with its see-through sphere, its circle and the word "kept"
    1  the point slides down to the flat plane, slow at both ends: sphere and circle shrink to the spot alone, the
       gauge's knob goes to the bottom; then a thin line comes in round the whole flat fractal, with its label
    2  that line and its label go while the point starts to rise; it rises to the gauge's upper end, slow at both
       ends: the circle grows over the edge and goes red there, and at the first frame with red the word at the point
       changes from "kept" to "discarded"; then the labels "stays" and "flies off" come in at the rim
    3  the point, its sphere, circle, labels and the gauge go, and the flat fractal gets a thin line round it: it is
       the kept part at height 0, lying on the plate, which has gone faint under it. Then the kept part rises as a
       sheet in even steps to just under the biggest height at which anything is kept, shrinking in from its edge;
       at each of five heights a copy of it stays. Then the label at the top sheet.
"""
import os, sys, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
from PIL import Image
import base as B
import more as M
import slide_common as S

FRAMES = os.path.join(HERE, 'frames'); LOOKS = os.path.join(HERE, 'looks'); TRIAL = os.path.join(HERE, 'ftrial')
FPS = 12
HOLD_MS = {"0": 2000, "1": 3000, "2": 3000, "3": 5000}

# how many frames each part of a step takes, in play order
PARTS = {
    0: (('still', 1),),
    1: (('down', 14), ('line round', 8)),
    2: (('up', 24), ('labels', 4)),
    3: (('go', 6), ('rise', 36), ('label', 4)),
}
COUNTS = tuple(sum(c for _, c in PARTS[n]) for n in (0, 1, 2, 3))
NFRAMES = sum(COUNTS)
STAGES = []
_i = 0
for _n, _c in enumerate(COUNTS):
    STAGES.append((_n, _i, _i + _c - 1)); _i += _c

LINE_GOES = 4               # step 2: the line round the flat fractal and its label are gone after this many frames of the rise
RISE_STEPS = PARTS[3][1][1] + 1     # step 3: the rising sheet's height is peak * j / RISE_STEPS in frame j of the rise (the step after the last would be the peak)


def names(): return ['f_%03d.png' % i for i in range(NFRAMES)]


def where(i):
    """frame i -> (step, the part's name, the number of the frame within its part from 1, how many frames the part has)"""
    for n, a, b in STAGES:
        if a <= i <= b:
            j = i - a
            for name, c in PARTS[n]:
                if j < c: return n, name, j + 1, c
                j -= c
    raise ValueError('no frame %d' % i)


def state(i):
    """what frame i shows, the same for every fractal:
    'point': (which number of M.N, the share of it) the point's height; 'labels': {name: strength} the labels of the
    point's picture; 'line': how much of the line round the flat fractal and of its label is there;
    or 'cross': the share of the way from the last picture of step 2 to the kept part lying on the faint plate;
    or 'rising': the rising sheet's height as a share of the peak (None: it is gone), 'label': the top sheet's label."""
    n, part, j, c = where(i); t = j / float(c)
    if n == 0: return {'point': ('low', 1.0), 'labels': {'verdict': 1.0}, 'line': 0.0}
    if n == 1:
        if part == 'down': return {'point': ('low', 1.0 - B.ease(t)), 'labels': {'verdict': 1.0}, 'line': 0.0}
        return {'point': ('low', 0.0), 'labels': {'verdict': 1.0}, 'line': t}
    if n == 2:
        if part == 'up': return {'point': ('top', B.ease(t)), 'labels': {'verdict': 1.0}, 'line': max(0.0, 1.0 - j / float(LINE_GOES))}
        return {'point': ('top', 1.0), 'labels': {'verdict': 1.0, 'stays': t, 'flies': t}, 'line': 0.0}
    if part == 'go': return {'cross': t}
    if part == 'rise': return {'rising': j / float(RISE_STEPS), 'label': 0.0}
    return {'rising': None, 'label': t}


# ------------------------------------------------------------------------------------------------- the two pictures
def point_frame(k, h, labels, line=0.0, line_label=True):
    """the picture of the point at height h over the fractal's spot (the pieces of M.point_picture in its order), with
    the thin line round the whole flat fractal lying on the plate under it and that line's label, both at the
    strength `line`. labels: {name: strength} of 'verdict', 'stays', 'flies'."""
    img = B.frame(); v = M.view(k)
    B.plate(img, v)
    M.outline(img, v, k, line)
    M.point_parts(img, v, k, h)
    for name, strong in labels.items(): M.named(img, v, k, h, name, strong)
    if line > 0 and line_label:
        L = own_label(k, 'flat'); B.label(img, L['frm'], L['to'], L['text'], L['side'], line)
    M.gauge(img, k, h)
    return img


def stack_frame(k, rising, label=0.0):
    """the kept parts lifted to their heights over the faint plate, lowest first: the copies left at those of the five
    heights that the rising sheet has passed, then the rising sheet itself (rising: its height in units; None: it is
    gone and all five copies are there). label: how much of the top sheet's label is there."""
    img = B.frame(); v = M.view(k); n = M.N[k]
    M.faint_plate(img, v)
    for f in n['five']:
        if rising is None or f <= rising: M.sheet(img, v, k, f)
    if rising is not None: M.sheet(img, v, k, rising)
    if label > 0:
        L = own_label(k, 'last'); B.label(img, L['frm'], L['to'], L['text'], L['side'], label)
    return img


_own = {}


def own_label(k, name):
    """where one of the slide's own two labels stands: found once, by more.py's rule for every label (the shortest
    line of at least 36 points to a place where the words have white ground), on the picture in which the things it
    names and must keep clear of are whole.
    'flat': its line starts on the line round the flat fractal, where a circle a little bigger than the biggest that
            fits leaves the flat fractal (the edge of the middle bulb nearest to its widest place); the point lies on
            its spot, its word "kept" and the gauge are there.
    'last': its line starts on the top sheet, straight above the widest place; all five sheets are there."""
    key = (k, name)
    if key not in _own:
        v = M.view(k); n = M.N[k]
        if name == 'flat':
            img = point_frame(k, 0.0, {'verdict': 1.0}, 1.0, line_label=False)
            z, stays = M.rim_parts(k, n['peak_at'], n['peak'] + 2 * B.shape(k)['step'])
            L = M.white_place(img, v.pts(z[~stays]), S.LABEL_FLAT, taken=[M.label_place(k, v, 0.0, 'verdict')])
        else:
            L = M.white_place(stack_frame(k, None), v.at(n['peak_at'], n['five'][-1]), S.LABEL_LAST, gauge=False)
        if L is None: raise SystemExit('fractal %d: no white ground for the label %r' % (k, name))
        _own[key] = L
    return _own[key]


_ends = {}


def cross_ends(k):
    """the two finished pictures the first part of step 3 goes between: the last picture of step 2, and the kept part
    at height 0 (the whole flat fractal with its thin line) lying on the faint plate"""
    if k not in _ends:
        _ends[k] = (B.finish(point_frame(k, M.N[k]['top'], {'verdict': 1.0, 'stays': 1.0, 'flies': 1.0})), B.finish(stack_frame(k, 0.0)))
    return _ends[k]


def height_of(k, i):
    """the point's height in frame i (None when the frame shows no point)"""
    s = state(i)
    return M.N[k][s['point'][0]] * s['point'][1] if 'point' in s else None


def draw(k, i):
    """frame i of fractal k as a finished picture"""
    s = state(i); n = M.N[k]
    if 'point' in s: return B.finish(point_frame(k, height_of(k, i), s['labels'], s['line']))
    if 'cross' in s:
        a, b = cross_ends(k); return Image.blend(a, b, s['cross'])
    return B.finish(stack_frame(k, None if s['rising'] is None else n['peak'] * s['rising'], s['label']))


def save(im, folder, k, i):
    d = os.path.join(folder, str(k)); os.makedirs(d, exist_ok=True)
    tmp = os.path.join(d, '_f_%03d.tmp' % i); im.save(tmp, format='PNG'); os.replace(tmp, os.path.join(d, 'f_%03d.png' % i))


def do_frames(job):
    k, which, folder = job; t0 = time.time()
    for i in which: save(draw(k, i), folder, k, i)
    return k, len(which), time.time() - t0


def write_timeline(k):
    t = {"size": list(B.SIZE), "fps": FPS, "frames": names(), "stages": [{"n": n, "first": a, "last": b} for n, a, b in STAGES], "hold_ms": dict(HOLD_MS)}
    p = os.path.join(HERE, 'timeline_%d.json' % k)
    with open(p + '.tmp', 'w', encoding='utf-8') as fh: json.dump(t, fh)
    os.replace(p + '.tmp', p); return p


def run_sheet(k):
    """every third frame in order and each step's last frame, numbered, on one sheet"""
    from PIL import ImageDraw
    ends = {b: n for n, a, b in STAGES}; pick = sorted(set(list(range(0, NFRAMES, 3)) + list(ends))); ncol = 4; w, h = B.SIZE[0] // 2, B.SIZE[1] // 2; bar = 16
    nrow = (len(pick) + ncol - 1) // ncol; sh = Image.new('RGB', (ncol * w, nrow * (h + bar)), (255, 255, 255)); dr = ImageDraw.Draw(sh)
    for a, i in enumerate(pick):
        im = Image.open(os.path.join(FRAMES, str(k), 'f_%03d.png' % i)).convert('RGB').reduce(2); x = (a % ncol) * w; y = (a // ncol) * (h + bar)
        n, part, j, c = where(i)
        sh.paste(im, (x, y + bar)); dr.text((x + 4, y + 2), '%s  frame %d  step %d (%s %d of %d)%s' % (B.F[k]['name'], i, n, part, j, c, ', its last frame' if i in ends else ''), fill=(40, 40, 40))
        dr.rectangle((x, y + bar, x + w - 1, y + bar + h - 1), outline=(200, 203, 208))
    os.makedirs(LOOKS, exist_ok=True); p = os.path.join(LOOKS, 'run_%d.png' % k); tmp = p + '.tmp'; sh.save(tmp, format='PNG'); os.replace(tmp, p); return p


# --------------------------------------------------------------------------------------------------------- the checks
def last_of(k, n):
    """what the last frame of step n is made up of, written out piece by piece (not by the way of draw)"""
    img = B.frame(); v = M.view(k); N = M.N[k]; z0 = B.F[k]['spot']
    if n == 0: M.point_picture(img, v, k, N['low'], labels=('verdict',))
    elif n == 1:
        B.plate(img, v); M.outline(img, v, k); B.spot(img, v, z0); M.point_dot(img, v, z0, 0.0); M.named(img, v, k, 0.0, 'verdict')
        L = own_label(k, 'flat'); B.label(img, L['frm'], L['to'], L['text'], L['side']); M.gauge(img, k, 0.0)
    elif n == 2: M.point_picture(img, v, k, N['top'], labels=('verdict', 'stays', 'flies'))
    else:
        M.faint_plate(img, v)
        for f in N['five']: M.sheet(img, v, k, f)
        L = own_label(k, 'last'); B.label(img, L['frm'], L['to'], L['text'], L['side'])
    return B.finish(img)


def words_box(L):
    """the box of a label's words in finished points (x0, y0, x1, y1), as more.py reckons it"""
    return M._box(M._fin(L['to']), L['side'], M._text_wide(L['text']))


def check(ks):
    worst = 0; bad = 0
    for k in ks:
        name = B.F[k]['name']; N = M.N[k]; v = M.view(k); z0 = B.F[k]['spot']
        # ---- each step's last frame against its make-up
        for n, a, b in STAGES:
            d = np.abs(np.asarray(draw(k, b), int) - np.asarray(last_of(k, n), int)); worst = max(worst, int(d.max()))
            print('%s  step %d, frame %d: largest difference to its make-up %d, places that differ %d' % (name, n, b, d.max(), int((d.max(axis=2) > 0).sum())), flush=True)
        # ---- the joins: the last frame of the part before against the first of the next, where nothing may jump
        a, b = cross_ends(k)
        d = np.abs(np.asarray(draw(k, STAGES[2][2]), int) - np.asarray(a, int)).max()
        print('%s  step 3 starts from the last frame of step 2: largest difference %d' % (name, d), flush=True); worst = max(worst, int(d))
        # ---- the verdict against the rim, frame by frame
        heights = [(i, height_of(k, i)) for i in range(NFRAMES) if height_of(k, i) is not None]; changes = []; before = None
        for i, h in heights:
            word = M.label_place(k, v, h, 'verdict')['text']; whole = M.share(k, z0, h) >= 1.0
            if (word == M.TEXTS['kept']) != whole or whole != (h <= N['E'] + 0.2 * B.shape(k)['step']): bad += 1; print('%s  frame %d: the word %r does not fit the rim (share that stays %.4f, height %.5f, edge distance %.5f)' % (name, i, word, M.share(k, z0, h), h, N['E']))
            if before is not None and word != before[1]: changes.append((before[0], i, h))
            before = (i, word)
        for i0, i1, h in changes:
            h0 = dict(heights)[i0]
            print('%s  the word at the point changes once the rim has red: frame %d (height %.5f = %.3f E, all of the rim stays) "kept", frame %d (height %.5f = %.3f E, %.2f %% of the rim red) "discarded"'
                  % (name, i0, h0, h0 / N['E'], i1, h, h / N['E'], 100 * (1 - M.share(k, z0, h))), flush=True)
        if len(changes) != 1: bad += 1; print('%s  the word at the point changes %d times, once expected' % (name, len(changes)))
        # ---- every label: inside the frame, its words on white ground, clear of the gauge
        frames_of = {'verdict at low': (0, M.label_place(k, v, N['low'], 'verdict')), 'verdict at 0': (STAGES[1][2], M.label_place(k, v, 0.0, 'verdict')),
                     'verdict at top': (STAGES[2][2], M.label_place(k, v, N['top'], 'verdict')), 'stays': (STAGES[2][2], M.label_place(k, v, N['top'], 'stays')),
                     'flies': (STAGES[2][2], M.label_place(k, v, N['top'], 'flies')), 'flat': (STAGES[1][2], own_label(k, 'flat')), 'last': (STAGES[3][2], own_label(k, 'last'))}
        for what, (i, L) in frames_of.items():
            if L is None: bad += 1; print('%s  the label %s has no place' % (name, what)); continue
            x0, y0, x1, y1 = words_box(L); gauge_there = i <= STAGES[2][2]
            # the picture of that frame without any label: the words' box must be white there
            s = state(i)
            bare = B.finish(point_frame(k, height_of(k, i), {}, s['line'], line_label=False)) if 'point' in s else B.finish(stack_frame(k, None))
            box = np.asarray(bare)[int(y0):int(np.ceil(y1)) + 1, int(x0):int(np.ceil(x1)) + 1]
            inside = x0 >= M.LABEL_EDGE and y0 >= M.LABEL_EDGE and x1 <= B.SIZE[0] - M.LABEL_EDGE and y1 <= B.SIZE[1] - M.LABEL_EDGE
            clear = (not gauge_there) or x1 <= M.GAUGE_LEFT - M.GAUGE_ROOM
            white = bool((box >= 250).all()); ln = float(np.hypot(L['to'][0] - L['frm'][0], L['to'][1] - L['frm'][1])) / B.SS
            if not (inside and clear and white): bad += 1
            print('%s  label %-14s "%s": words %.0f..%.0f across, %.0f..%.0f down, line %.0f long from (%.0f, %.0f); inside the frame %s, white ground %s, clear of the gauge %s'
                  % (name, what, L['text'], x0, x1, y0, y1, ln, L['frm'][0] / B.SS, L['frm'][1] / B.SS, inside, white, clear if gauge_there else '(no gauge in that frame)'), flush=True)
        # ---- the two own labels: does the line start on the thing it names?
        L = own_label(k, 'flat'); tile = M._tile(k, v.el, None); x = int(round(v.corner()[0])); y = int(round(v.mid[1] * B.SS - tile[1].shape[0] / 2.0))
        fx, fy = int(round(L['frm'][0])) - x, int(round(L['frm'][1])) - y; r = 4
        near = tile[1][max(0, fy - r):fy + r + 1, max(0, fx - r):fx + r + 1]
        on = bool((near > 0).any()); bad += 0 if on else 1
        print('%s  the line of "%s" starts within %d drawn points of the line round the flat fractal: %s' % (name, L['text'], r, on), flush=True)
        L = own_label(k, 'last'); top = N['five'][-1]; tile = M._tile(k, v.el, top)
        y = int(round(v.mid[1] * B.SS - tile[0].shape[0] / 2.0)) - int(round(top * v.u * v.cos)); fx, fy = int(round(L['frm'][0])) - x, int(round(L['frm'][1])) - y
        on = bool(tile[0][fy, fx] > 127); bad += 0 if on else 1
        cols = np.flatnonzero((tile[0] > 127).any(axis=0)); rows = np.flatnonzero((tile[0] > 127).any(axis=1))
        print('%s  the line of "%s" starts on the top sheet: %s (the sheet is %.0f points wide and %.0f high on the picture, lifted %.0f points)'
              % (name, L['text'], on, (cols[-1] - cols[0] + 1) / B.SS, (rows[-1] - rows[0] + 1) / B.SS, top * v.pxu * v.cos), flush=True)
        # ---- the rising sheet
        hs = [N['peak'] * j / float(RISE_STEPS) for j in range(1, PARTS[3][1][1] + 1)]
        C = B._crop(k); D = M.edge(k)[C['iy0']:C['iy0'] + C['PH'], C['ix0']:C['ix0'] + C['PW']]
        area = [int((D >= h).sum()) for h in hs]; drawn = [M._tile(k, v.el, h) is not None for h in hs[-4:]]
        first = [next(j + 1 for j, h in enumerate(hs) if h >= f) for f in N['five']]
        print('%s  the rising sheet: %d heights from %.5f to %.5f (%.3f of the peak %.5f), %.2f points higher each frame; the five copies are first there in the frames %s of the rise, the sheet then %s points above them; what is kept shrinks from %d to %d grid places; drawn in the last four frames: %s'
              % (name, len(hs), hs[0], hs[-1], hs[-1] / N['peak'], N['peak'], (hs[1] - hs[0]) * v.pxu * v.cos, first,
                 ' '.join('%.1f' % ((hs[j - 1] - f) * v.pxu * v.cos) for j, f in zip(first, N['five'])), area[0], area[-1], drawn), flush=True)
        if any(a1 > a0 for a0, a1 in zip(area, area[1:])): bad += 1; print('%s  the kept part grows somewhere on the way up' % name)
    print('largest difference %d; faults %d' % (worst, bad), flush=True)
    return worst, bad


def steps(ks):
    """how much changes from each frame to the next, read from the frames that are there: the number of places of the
    picture whose colour changes by more than 24 of 255, and the largest ratio of that number to the mean of its two
    neighbours within a part (a jump would stand out)"""
    os.makedirs(TRIAL, exist_ok=True); lines = []
    def say(s):
        print(s, flush=True); lines.append(s)
    for k in ks:
        ims = [np.asarray(Image.open(os.path.join(FRAMES, str(k), nm)).convert('RGB'), np.int16) for nm in names()]
        ch = [int((np.abs(ims[i + 1] - ims[i]).max(axis=2) > 24).sum()) for i in range(NFRAMES - 1)]
        say('%s: places that change by more than 24 of 255 from frame i to i + 1' % B.F[k]['name'])
        for n, a, b in STAGES:
            j = a
            for part, c in PARTS[n]:
                first = max(0, j - 1); row = ch[first:j + c - 1]
                say('   step %d %-10s frames %2d to %2d (from frame %d on): %s' % (n, part, j, j + c - 1, first, ' '.join(str(x) for x in row)))
                j += c
        worst = (0.0, None)
        for i in range(1, len(ch) - 1):
            if where(i)[:2] == where(i + 1)[:2] == where(i + 2)[:2] == where(i - 1)[:2]:
                m = (ch[i - 1] + ch[i + 1]) / 2.0
                if m > 200 and ch[i] / m > worst[0]: worst = (ch[i] / m, i)
        say('   the pair that stands out most among its two neighbours inside a part: frames %s and the next, %.2f times their mean' % (worst[1], worst[0]))
    with open(os.path.join(TRIAL, 'steps.txt'), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
    return 0


def main(argv):
    valued = ('--only', '--procs'); ks = []
    for j, a in enumerate(argv):                                   # a number is a fractal unless it is the value of a switch
        if a.isdigit() and not (j > 0 and argv[j - 1] in valued): ks.append(int(a))
        elif a.startswith('--') and a not in valued + ('--check', '--steps'): raise SystemExit('unknown switch %s' % a)
    ks = ks or list(B.K_ALL)
    for k in ks:
        if k not in B.K_ALL: raise SystemExit('fractals are %s' % (B.K_ALL,))
    print('frames of %d x %d, %d a second; frames per step %s, %d in all; steps %s; hold %s'
          % (B.SIZE[0], B.SIZE[1], FPS, COUNTS, NFRAMES, ['%d: %d to %d' % st for st in STAGES], HOLD_MS), flush=True)
    for n in (1, 2, 3): print('   step %d: %s' % (n, ', '.join('%s %d' % p for p in PARTS[n])), flush=True)
    if '--check' in argv:
        worst, bad = check(ks); return 0 if worst == 0 and bad == 0 else 1
    if '--steps' in argv: return steps(ks)
    only = None
    if '--only' in argv: only = sorted(set(int(x) for x in argv[argv.index('--only') + 1].split(',') if x.strip() != ''))
    procs = int(argv[argv.index('--procs') + 1]) if '--procs' in argv else 5
    which = only if only is not None else list(range(NFRAMES)); folder = TRIAL if only is not None else FRAMES
    per = 1 if len(which) < 12 else max(1, procs)                  # each fractal's frames in `per` shares, so that every process has work to the end
    jobs = [(k, which[c::per], folder) for c in range(per) for k in ks if which[c::per]]
    t0 = time.time()
    if len(jobs) == 1 or procs <= 1: done = [do_frames(j) for j in jobs]
    else:
        import multiprocessing as mp
        with mp.Pool(min(len(jobs), procs)) as pool: done = pool.map(do_frames, jobs, chunksize=1)
    for k in ks:
        print('%s: %d frames in %s (%.0f s of drawing)' % (B.F[k]['name'], sum(c for kk, c, _ in done if kk == k), os.path.join(folder, str(k)), sum(s for kk, _, s in done if kk == k)), flush=True)
    if only is None:
        for k in ks:
            d = os.path.join(FRAMES, str(k)); keep = set(names())
            for nm in os.listdir(d):                                # nothing of an older, longer run stays behind
                if nm not in keep: os.remove(os.path.join(d, nm))
            if not all(os.path.isfile(os.path.join(d, nm)) for nm in keep): raise SystemExit('frames of fractal %d are missing' % k)
            print('   ' + write_timeline(k), flush=True); print('   ' + run_sheet(k), flush=True)
    print('done in %.0f s' % (time.time() - t0), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
