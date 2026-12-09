# -*- coding: utf-8 -*-
"""frames.py [k] [--only 0,12,30] : the frames of the slide "drop the point straight down", built from base.py's pieces.

    python frames.py               all three fractals from nothing: frames\\<k>\\f_000.png ..., timeline_<k>.json,
                                   looks\\run_<k>.png (k = 0 the Basilica, 1 the Rabbit, 3 Twisted)
    python frames.py 1             one fractal only
    python frames.py 0 --only 0,12,30     only these frames, as a trial, into ftrial\\<k>\\ (no timeline, no sheet)

The eye stands 38 degrees above the plate in every frame (base.view2). Four steps; what plays in each stands in
PHASES below, one entry per move with its number of frames. The last frame of steps 1 to 3 is the matching picture
of the still (base.s2_picture); the run compares them and prints the greatest difference it finds.
A frame is written under another name and put in its place in one move. The timeline of a fractal is written only
when all its frames are there.
"""
import os, sys, json, time, glob
import multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B

FRAMES = os.path.join(HERE, 'frames'); TRIAL = os.path.join(HERE, 'ftrial'); LOOKS = os.path.join(HERE, 'looks')
FPS = 12
HOLD_MS = {"0": 2000, "1": 3000, "2": 3000, "3": 5000}      # how long each step's last frame stays

# What plays in each step, in order: (move, number of frames). A move runs from 0 to 1 over its frames; its last
# frame shows it finished. The same numbers for the three fractals.
PHASES = {
    0: (('still', 1),),
    # the dashed line grows down from the point; the spot appears where it lands; the second point rises out of the
    # first to the higher place; the labels of the higher point and of the spot come
    1: (('line', 9), ('spot', 3), ('rise', 10), ('labels', 4)),
    # points and line go faint (the labels of step 1 go with them); the spot makes the square move, then the move
    # by c; the arrow grows from start to end; the two labels come
    2: (('faint', 3), ('square', 12), ('slide', 12), ('arrow', 4), ('labels', 3)),
    # everything on the plate fades away; the plate rises into the solid; the strokes above it appear
    3: (('away', 4), ('up', 20), ('strokes', 6)),
}
COUNTS = {n: sum(c for _, c in PHASES[n]) for n in PHASES}
STAGES = []
_at = 0
for _n in sorted(PHASES):
    STAGES.append((_n, _at, _at + COUNTS[_n] - 1)); _at += COUNTS[_n]
NFRAMES = _at
FAINT = 0.48                         # how dark the points and the line are once they have gone faint (the still's)
LEFT = 0.4                           # how dark the dot is that the spot leaves where it started, while the spot is on its way


def where(i):
    """frame i -> (its step, {move: how far it has got, 0 to 1})"""
    for n, a, b in STAGES:
        if a <= i <= b:
            j = i - a; p = {}
            for name, c in PHASES[n]:
                p[name] = min(1.0, max(0.0, (j + 1.0) / c)); j -= c
            return n, p
    raise ValueError('no frame %d' % i)


def even(t, a=0.2):
    """an even rise that is slow at both ends: the speed climbs over the first share a, stays the same, and falls
    over the last share a (0 -> 0, 1 -> 1)"""
    t = min(1.0, max(0.0, float(t))); top = 1.0 / (1.0 - a)
    if t < a: return top * t * t / (2 * a)
    if t > 1 - a: return 1.0 - top * (1 - t) * (1 - t) / (2 * a)
    return top * (t - a / 2.0)


def names(): return ['f_%03d.png' % i for i in range(NFRAMES)]


def after_the_move(img, v, k, strong):
    """everything that lies on the plate at the end of step 2 (the still's picture 2 without its plate)"""
    row = B.F[k]; z0, h, h2 = row['spot'], row['height'], row['higher']
    B.line_down(img, v, z0, h2, ink=FAINT, strong=strong)
    B.point(img, v, z0, h, ink=FAINT, strong=strong); B.point(img, v, z0, h2, ink=FAINT, strong=strong)
    a, b = B.arrow_ends(k, 'spot'); B.arrow(img, v, a, b, strong=strong)
    B.spot(img, v, z0, strong=strong); B.spot(img, v, B.moved(k, z0), strong=strong)
    for name in B.STILL_LABELS[(2, 2)]: B.named(img, v, name, strong=strong)


def draw(k, i):
    """frame i of fractal k, at twice the size"""
    n, p = where(i); row = B.F[k]; z0, h, h2, cut = row['spot'], row['height'], row['higher'], row['cut']
    v = B.view2(k); img = B.frame()
    if n == 0:
        B.plate(img, v); B.point(img, v, z0, h); B.named(img, v, 's2.point')
    elif n == 1:
        B.plate(img, v)
        B.spot(img, v, z0, strong=p['spot'])
        up = h + (h2 - h) * B.ease(p['rise'])
        if p['line'] < 1:            # the line's lower end sets out from the rim of the point's dot, so its first frames show
            under = h - B.R_POINT / (v.pxu * v.cos)
            B.line_down(img, v, z0, h, under * (1 - B.ease(p['line'])))
        else: B.line_down(img, v, z0, up)
        B.point(img, v, z0, h)
        if p['rise'] > 0: B.point(img, v, z0, up)
        B.named(img, v, 's2.point')
        B.named(img, v, 's2.higher', strong=p['labels']); B.named(img, v, 's2.under', strong=p['labels'])
    elif n == 2:
        fa = p['faint']; ink = FAINT if fa >= 1 else 1.0 + (FAINT - 1.0) * fa
        B.plate(img, v)
        B.line_down(img, v, z0, h2, ink=ink)
        B.point(img, v, z0, h, ink=ink); B.point(img, v, z0, h2, ink=ink)
        for name in B.STILL_LABELS[(2, 1)]: B.named(img, v, name, strong=1.0 - fa)
        a, b = B.arrow_ends(k, 'spot'); B.arrow(img, v, a, b, grown=B.ease(p['arrow']))
        if p['square'] <= 0: B.spot(img, v, z0)
        else:
            # the dot left at the start is faint while the spot is on its way and dark again as the arrow grows out of it
            B.spot(img, v, z0, ink=1.0 if p['arrow'] >= 1 else LEFT + (1.0 - LEFT) * p['arrow'])
            B.spot(img, v, B.moved(k, z0, sq=B.ease(p['square']), mv=B.ease(p['slide'])))
        for name in B.STILL_LABELS[(2, 2)]: B.named(img, v, name, strong=p['labels'])
    else:
        t = even(p['up'])
        if t <= 0:
            B.plate(img, v); after_the_move(img, v, k, 1.0 - p['away'])
        else:
            B.plate(img, v, strong=max(0.0, 1.0 - t / 0.3))      # the plate's dark rim goes while the walls grow
            B.solid(img, v, cut * t)
        B.strokes(img, v, strong=p['strokes'])
    return img


def work(job):
    """one process: the frames `which` of fractal k into the folder out"""
    k, which, out = job; t0 = time.time(); os.makedirs(out, exist_ok=True)
    for i in which:
        B.finish(draw(k, i), os.path.join(out, 'f_%03d.png' % i))
    return k, len(which), time.time() - t0


def all_there(k): return all(os.path.isfile(os.path.join(FRAMES, str(k), nm)) for nm in names())


def write_timeline(k):
    t = {"size": list(B.SIZE), "fps": FPS, "frames": names(), "stages": [{"n": n, "first": a, "last": b} for n, a, b in STAGES], "hold_ms": dict(HOLD_MS)}
    p = os.path.join(HERE, 'timeline_%d.json' % k)
    with open(p + '.tmp', 'w', encoding='utf-8') as fh: json.dump(t, fh)
    os.replace(p + '.tmp', p); return p


def run_sheet(k):
    """every third frame in order and each step's last frame, numbered, on one sheet"""
    from PIL import Image, ImageDraw
    ends = {b: n for n, a, b in STAGES}; pick = sorted(set(list(range(0, NFRAMES, 3)) + list(ends)))
    ncol = 4; w, h = B.SIZE[0] // 2, B.SIZE[1] // 2; bar = 18; fnt = B.font(13)
    nrow = (len(pick) + ncol - 1) // ncol; sh = Image.new('RGB', (ncol * w, nrow * (h + bar)), (255, 255, 255)); dr = ImageDraw.Draw(sh)
    for a, i in enumerate(pick):
        im = Image.open(os.path.join(FRAMES, str(k), 'f_%03d.png' % i)).convert('RGB').reduce(2); x = (a % ncol) * w; y = (a // ncol) * (h + bar)
        sh.paste(im, (x, y + bar)); dr.rectangle((x, y + bar, x + w - 1, y + bar + h - 1), outline=(205, 208, 212))
        dr.text((x + 4, y + 1), '%s  frame %d  step %d%s' % (B.F[k]['name'], i, where(i)[0], ', its last frame' if i in ends else ''), fill=(40, 40, 40), font=fnt)
    os.makedirs(LOOKS, exist_ok=True); p = os.path.join(LOOKS, 'run_%d.png' % k); sh.save(p + '.part', 'PNG'); os.replace(p + '.part', p); return p


def against_the_still(k):
    """for steps 1 to 3: the greatest difference between the step's last frame and base's picture of the still"""
    import numpy as np
    from PIL import Image
    out = []
    for n, a, b in STAGES:
        if n == 0: continue
        mine = np.asarray(Image.open(os.path.join(FRAMES, str(k), 'f_%03d.png' % b)).convert('RGB'), dtype=np.int16)
        still = np.asarray(B.finish(B.s2_picture(B.frame(), B.view2(k), n)), dtype=np.int16)
        out.append((n, int(np.abs(mine - still).max())))
    return out


def main(argv):
    ks = [int(a) for a in argv if a.isdigit()] or list(B.K_ALL)
    for k in ks:
        if k not in B.K_ALL: raise SystemExit('no fractal %d (there are %s)' % (k, ', '.join(str(x) for x in B.K_ALL)))
    only = None
    if '--only' in argv:
        only = sorted(set(int(s) for s in argv[argv.index('--only') + 1].split(',')))
        ks = [int(a) for a in argv[:argv.index('--only')] if a.isdigit()] or list(B.K_ALL)
        if any(i < 0 or i >= NFRAMES for i in only): raise SystemExit('frames are numbered 0 to %d' % (NFRAMES - 1))
    print('%d frames of %d x %d, %d a second; steps: %s; each step\'s last frame stays %s ms' % (
        NFRAMES, B.SIZE[0], B.SIZE[1], FPS, ', '.join('%d: frames %d to %d (%d)' % (n, a, b, b - a + 1) for n, a, b in STAGES),
        ' / '.join(str(HOLD_MS[str(n)]) for n, _, _ in STAGES)), flush=True)
    for n in sorted(PHASES): print('  step %d: %s' % (n, ', '.join('%s %d' % (nm, c) for nm, c in PHASES[n])), flush=True)
    t0 = time.time(); jobs = []
    if only is not None:
        jobs = [(k, only, os.path.join(TRIAL, str(k))) for k in ks]
    else:
        for k in ks:                 # from nothing: what an earlier run left is taken away first
            d = os.path.join(FRAMES, str(k)); os.makedirs(d, exist_ok=True)
            for p in glob.glob(os.path.join(d, 'f_*.png*')) + glob.glob(os.path.join(HERE, 'timeline_%d.json*' % k)): os.remove(p)
            allf = list(range(NFRAMES)); parts = 2 if len(ks) > 1 else 6
            jobs += [(k, allf[j::parts], d) for j in range(parts)]
    with mp.Pool(min(len(jobs), max(1, (os.cpu_count() or 2) - 2))) as pool:
        for k, c, sec in pool.imap_unordered(work, jobs):
            print('  fractal %d: %d frames in %.0f s' % (k, c, sec), flush=True)
    if only is not None:
        print('trial frames %s of fractal %s in %s (%.0f s)' % (only, ks, TRIAL, time.time() - t0)); return 0
    bad = 0
    for k in ks:
        if not all_there(k): print('fractal %d: NOT all frames are there; no timeline written' % k); bad = 1; continue
        tl = write_timeline(k); sheet = run_sheet(k)
        diff = against_the_still(k)
        print('%s: %d frames in %s, %s, %s' % (B.F[k]['name'], NFRAMES, os.path.join(FRAMES, str(k)), tl, sheet))
        print('  each step\'s last frame against the still\'s picture, greatest difference of a colour value (0 to 255): %s' % ', '.join('step %d: %d' % d for d in diff), flush=True)
        if any(d for _, d in diff): bad = 1
    print('done in %.0f s' % (time.time() - t0)); return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
