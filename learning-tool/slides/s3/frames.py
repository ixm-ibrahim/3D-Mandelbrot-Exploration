# -*- coding: utf-8 -*-
"""frames.py [k ...] [--only 0,12,30] [--check] [--procs n] : the frames of the slide "the point gets a sphere"

    python frames.py              all three fractals (0 the Basilica, 1 the Rabbit, 3 Twisted) from nothing
    python frames.py 1            only the Rabbit
    python frames.py 0 --only 0,12,30     only these frames, as a trial: they go into ftrial\\<k>\\ ; no timeline, no sheet
    python frames.py --check      draws each step's last frame and the matching whole picture of base.py and says
                                  how far they differ (they must not differ at all); writes nothing

What it writes, beside this file:
    frames\\<k>\\f_000.png ...     the frames in play order, 960 x 600, white ground
    timeline_<k>.json             size, frames a second, the frames' names, the steps, how long each step's last frame stays
    looks\\run_<k>.png            every third frame and each step's last frame on one sheet, numbered

Every frame is built out of the pieces of base.py and, for the sphere on its way, of warp.py (both one folder up)
and nothing else. A frame is written under another name and put in its place in one move; the timeline of a fractal
is written when all its frames are there.

The four steps (the numbers of frames are COUNTS, the same for the three fractals):
    0  one frame: the flat fractal from straight above, the circle on it
    1  from above: the circle makes one iteration in two moves (square, then move by c), a faint copy staying where it
       started; then the arrow grows and the copy comes back to full strength; then the two labels
    2  the moved circle and the arrow fade away; the eye comes down to the lowered place while the circle fades out
       and the spot appears; the point rises out of the spot, the sphere and its circle growing with it; then the labels
    3  the sphere goes faint, the point, the line and the spot go, the circle is painted again; it makes one iteration
       on the tilted plate and the faint sphere is carried along and warped with it (nothing of the sphere stays
       behind; the faint copy of the circle does); then the arrow; then the label
"""
import os, sys, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import warp as W

FRAMES = os.path.join(HERE, 'frames'); LOOKS = os.path.join(HERE, 'looks'); TRIAL = os.path.join(HERE, 'ftrial')
FPS = 12
HOLD_MS = {"0": 2000, "1": 3000, "2": 3000, "3": 5000}

# how many frames each part of a step takes, in play order
PARTS = {
    0: (('still', 1),),
    1: (('square', 14), ('by c', 11), ('arrow', 5), ('labels', 4)),
    2: (('fade', 4), ('eye', 12), ('rise', 14), ('labels', 4)),
    3: (('faint', 5), ('square', 13), ('by c', 9), ('arrow', 4), ('labels', 3)),
}
COUNTS = tuple(sum(c for _, c in PARTS[n]) for n in (0, 1, 2, 3))
NFRAMES = sum(COUNTS)
STAGES = []
_i = 0
for _n, _c in enumerate(COUNTS):
    STAGES.append((_n, _i, _i + _c - 1)); _i += _c

COPY = 0.32                 # the faint copy left where the circle started, as base.py draws it for the still
BALL_FAINT = 0.36           # the see-through sphere that is carried along with its circle


def names(): return ['f_%03d.png' % i for i in range(NFRAMES)]


def where(i):
    """frame i -> (step, the part's name, the share of that part that is done: above 0, 1 in the part's last frame)"""
    for n, a, b in STAGES:
        if a <= i <= b:
            j = i - a
            for name, c in PARTS[n]:
                if j < c: return n, name, (j + 1.0) / c
                j -= c
    raise ValueError('no frame %d' % i)


def even(t, soft=0.15):
    """an even rise from 0 to 1 that starts and stops softly: the speed grows over the first share `soft`, stays the
    same, and falls over the last share"""
    t = min(1.0, max(0.0, t)); v = 1.0 / (1.0 - soft)
    if t < soft: return v * t * t / (2 * soft)
    if t > 1 - soft: return 1.0 - v * (1 - t) ** 2 / (2 * soft)
    return v * (t - soft / 2)


def state(i):
    """what frame i shows: how high the eye is and how much of every piece is there"""
    n, part, t = where(i)
    s = {'el': 90.0, 'start': 1.0, 'mover': None, 'arrow': None, 'ball': None, 'carried': None, 'ring': 0.0, 'dots': 0.0, 'spot': 0.0, 'size': 0.0, 'labels': {}}
    # 'start': the painted circle where it starts.  'mover': (sq, mv, strong) the circle on its way.
    # 'arrow': (grown, strong).  'ball': (strong, under) the sphere where it stands.  'carried': (sq, mv, strong) the
    # sphere on its way with the circle.  'ring', 'dots': the sphere's circle; its line and point.
    # 'size': the point's height as a share of its full height (the sphere's size with it).
    if n == 0: return s
    if n == 1:
        if part == 'square': s['mover'] = (B.ease(t), 0.0, 1.0); s['start'] = COPY * min(1.0, t * 14 / 3.0)
        elif part == 'by c': s['mover'] = (1.0, B.ease(t), 1.0); s['start'] = COPY
        else:
            s['mover'] = (1.0, 1.0, 1.0)
            g = B.ease(t) if part == 'arrow' else 1.0
            s['arrow'] = (g, 1.0); s['start'] = COPY + (1.0 - COPY) * g
            if part == 'labels': s['labels'] = {nm: t for nm in B.STILL_LABELS[(3, 1)]}
        return s
    if n == 2:
        if part == 'fade':
            s['mover'] = (1.0, 1.0, 1.0 - t); s['arrow'] = (1.0, 1.0 - t)
            s['labels'] = {nm: max(0.0, 1.0 - 2 * t) for nm in B.STILL_LABELS[(3, 1)]}
        elif part == 'eye':
            s['el'] = 90.0 + (B.EYE_LOW - 90.0) * B.ease(t)
            s['start'] = 1.0 - B.ease((t - 0.3) / 0.7)             # the circle lies on the plate while the eye starts down, then goes
            s['spot'] = B.ease((t - 0.55) / 0.45)                  # its middle, the spot, is there when the eye has arrived
        else:
            s['el'] = B.EYE_LOW; s['start'] = 0.0; s['spot'] = 1.0
            s['size'] = even(t) if part == 'rise' else 1.0
            s['ball'] = (1.0, 1.0); s['ring'] = 1.0; s['dots'] = 1.0
            if part == 'labels': s['labels'] = {nm: t for nm in B.STILL_LABELS[(3, 2)]}
        return s
    s['el'] = B.EYE_LOW; s['ball'] = (BALL_FAINT, 0.0); s['size'] = 1.0
    if part == 'faint':
        s['ball'] = (1.0 + (BALL_FAINT - 1.0) * t, 1.0 - t); s['ring'] = 1.0 - t; s['dots'] = 1.0 - t; s['spot'] = 1.0 - t
        s['start'] = t                                             # the sphere's circle becomes the painted circle again
        s['labels'] = {nm: max(0.0, 1.0 - 2.5 * t) for nm in B.STILL_LABELS[(3, 2)]}
    elif part == 'square': s['mover'] = (B.ease(t), 0.0, 1.0); s['start'] = COPY * min(1.0, t * 13 / 3.0)
    elif part == 'by c': s['mover'] = (1.0, B.ease(t), 1.0); s['start'] = COPY
    else:
        s['mover'] = (1.0, 1.0, 1.0); s['start'] = COPY
        s['arrow'] = (B.ease(t) if part == 'arrow' else 1.0, 1.0)
        if part == 'labels': s['labels'] = {nm: t for nm in B.STILL_LABELS[(3, 3)]}
    if s['mover']:                                                 # from the move's first frame on the sphere rides on the circle
        s['ball'] = None; s['carried'] = (s['mover'][0], s['mover'][1], BALL_FAINT)
    return s


def draw(k, i):
    """frame i of fractal k as a finished picture"""
    s = state(i); row = B.F[k]; z0, h = row['spot'], row['height']; v = B.view3(k, s['el']); img = B.frame()
    size = h * s['size']
    B.plate(img, v)
    if s['ball'] and size > 0: B.ball(img, v, z0, size, s['ball'][0], s['ball'][1])
    B.circle(img, v, z0, h, strong=s['start'])
    if s['carried']: W.ball(img, v, z0, h, s['carried'][0], s['carried'][1], s['carried'][2])
    if size > 0:
        B.ring(img, v, z0, size, s['ring'])
        B.line_down(img, v, z0, size, light=True, trim=(B.R_POINT, B.R_SPOT), strong=s['dots'])
    if s['mover']:
        sq, mv, strong = s['mover']; B.circle(img, v, z0, h, sq, mv, strong)
    if s['arrow']:
        a, b = B.arrow_ends(k, 'circle'); B.arrow(img, v, a, b, strong=s['arrow'][1], grown=s['arrow'][0])
    if size > 0: B.point(img, v, z0, size, s['dots'])      # under the spot's dot while it is low: the point rises out of the spot
    B.spot(img, v, z0, s['spot'])
    for nm, strong in s['labels'].items(): B.named(img, v, nm, strong)
    return B.finish(img)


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
    from PIL import Image, ImageDraw
    ends = {b: n for n, a, b in STAGES}; pick = sorted(set(list(range(0, NFRAMES, 3)) + list(ends))); ncol = 4; w, h = B.SIZE[0] // 2, B.SIZE[1] // 2; bar = 16
    nrow = (len(pick) + ncol - 1) // ncol; sh = Image.new('RGB', (ncol * w, nrow * (h + bar)), (255, 255, 255)); dr = ImageDraw.Draw(sh)
    for a, i in enumerate(pick):
        im = Image.open(os.path.join(FRAMES, str(k), 'f_%03d.png' % i)).convert('RGB').reduce(2); x = (a % ncol) * w; y = (a // ncol) * (h + bar)
        n, part, t = where(i)
        sh.paste(im, (x, y + bar)); dr.text((x + 4, y + 2), '%s  frame %d  step %d (%s)%s' % (B.F[k]['name'], i, n, part, ', its last frame' if i in ends else ''), fill=(40, 40, 40))
        dr.rectangle((x, y + bar, x + w - 1, y + bar + h - 1), outline=(200, 203, 208))
    os.makedirs(LOOKS, exist_ok=True); p = os.path.join(LOOKS, 'run_%d.png' % k); tmp = p + '.tmp'; sh.save(tmp, format='PNG'); os.replace(tmp, p); return p


def last_of_3(img, k):
    """what the last frame of step 3 is made up of: the still's last picture with its sphere carried along, so that it
    sits on the moved circle (plate, the faint copy of the circle, the carried sphere, the moved circle, arrow, label)"""
    v = B.view3(k); z0, h = B.F[k]['spot'], B.F[k]['height']
    B.plate(img, v); B.circle(img, v, z0, h, strong=COPY); W.ball(img, v, z0, h, 1.0, 1.0, BALL_FAINT); B.circle(img, v, z0, h, 1, 1)
    a, b = B.arrow_ends(k, 'circle'); B.arrow(img, v, a, b)
    for nm in B.STILL_LABELS[(3, 3)]: B.named(img, v, nm)
    return img


def check(ks):
    """each step's last frame beside the whole picture it must be: for steps 0 to 2 the one base.py draws, for step 3
    its own make-up (last_of_3): the largest difference of any colour value, which must be 0. Then, for the join
    where the sphere begins to ride (it must not jump): the frame before the move as it is, with base's faint sphere,
    beside the same frame with the carried sphere at the moment before the move."""
    import numpy as np
    worst = 0
    for k in ks:
        for n, a, b in STAGES:
            mine = np.asarray(draw(k, b), int); img = B.frame()
            if n == 0:
                v = B.view3(k, 90.0); B.plate(img, v); B.circle(img, v, B.F[k]['spot'], B.F[k]['height'])
            elif n == 3: last_of_3(img, k)
            else: B.s3_picture(img, B.view3(k, 90.0 if n == 1 else B.EYE_LOW), n)
            d = np.abs(mine - np.asarray(B.finish(img), int)); worst = max(worst, int(d.max()))
            print('%s  step %d, frame %d: largest difference %d, places that differ %d' % (B.F[k]['name'], n, b, d.max(), int((d.max(axis=2) > 0).sum())), flush=True)
        i = STAGES[3][1] + PARTS[3][0][1] - 1                          # the last frame before the move
        v = B.view3(k); z0, h = B.F[k]['spot'], B.F[k]['height']; img = B.frame()
        B.plate(img, v); W.ball(img, v, z0, h, 0.0, 0.0, BALL_FAINT); B.circle(img, v, z0, h)
        d = np.abs(np.asarray(draw(k, i), int) - np.asarray(B.finish(img), int))
        print('%s  step 3, frame %d (the last before the move), the faint sphere of base.py against the carried sphere not yet moved: largest difference %d of 255, places that differ by more than 2: %d'
              % (B.F[k]['name'], i, d.max(), int((d.max(axis=2) > 2).sum())), flush=True)
    return worst


def main(argv):
    ks = [int(a) for a in argv if a.lstrip('-').isdigit() and not a.startswith('-')] or list(B.K_ALL)
    for k in ks:
        if k not in B.K_ALL: raise SystemExit('fractals are %s' % (B.K_ALL,))
    print('frames of %d x %d, %d a second; frames per step %s, %d in all; steps %s; hold %s'
          % (B.SIZE[0], B.SIZE[1], FPS, COUNTS, NFRAMES, ['%d: %d to %d' % st for st in STAGES], HOLD_MS), flush=True)
    for n in (1, 2, 3): print('   step %d: %s' % (n, ', '.join('%s %d' % p for p in PARTS[n])), flush=True)
    if '--check' in argv: return 0 if check(ks) == 0 else 1
    only = None
    if '--only' in argv: only = sorted(set(int(x) for x in argv[argv.index('--only') + 1].split(',') if x.strip() != ''))
    procs = int(argv[argv.index('--procs') + 1]) if '--procs' in argv else 2 * len(ks)
    which = only if only is not None else list(range(NFRAMES)); folder = TRIAL if only is not None else FRAMES
    per = max(1, procs // len(ks)); jobs = [(k, which[c::per], folder) for k in ks for c in range(per) if which[c::per]]
    t0 = time.time()
    if len(jobs) == 1: done = [do_frames(jobs[0])]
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
