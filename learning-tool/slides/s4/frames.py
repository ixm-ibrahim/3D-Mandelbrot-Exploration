# -*- coding: utf-8 -*-
"""frames.py [k ...] [--only 0,12,30] [--check] [--procs n] : the frames of the slide "which points are in the 3D shape"

    python frames.py              all three fractals (0 the Basilica, 1 the Rabbit, 3 Twisted) from nothing
    python frames.py 1            only the Rabbit
    python frames.py 0 --only 0,12,30     only these frames, as a trial: they go into ftrial\\<k>\\ ; no timeline, no sheet
    python frames.py --check      the checks by numbers (see check below); writes nothing but ftrial\\frames_check.txt
    python frames.py 0 --torn --only 87,93    trial frames with the sphere of step 2 carried through all five
                                  iterations instead of going faint over the first (see SPHERE_2)
    --procs n                     at most n processes draw at the same time (5 unless given)

What it writes, beside this file:
    frames\\<k>\\f_000.png ...     the frames in play order, 960 x 600, white ground
    timeline_<k>.json             size, frames a second, the frames' names, the steps, how long each step's last frame
                                  stays, and the slider: which frames are its positions and where it comes to rest
    looks\\run_<k>.png            every third frame and each step's last frame on one sheet, numbered

Every frame is built out of the pieces of base.py and more.py (one folder up) and of carry.py (beside this file: the
rim and the see-through sphere carried through the iterations). The view is M.view(k) in every frame and the drawn
height gauge shows the point's height in every frame.

The four steps (the numbers of frames are COUNTS, the same for the three fractals):
    0  one frame: the low point with its see-through sphere and its circle
    1  the circle's rim is iterated five times and the see-through sphere rides on it; a faint copy of the rim, the
       point, the spot and the dashed line stay; a label counts the iterations; then "kept" comes in at the point,
       the moved rim goes and the rim at the start is whole again
    2  the point rises to the higher point; "stays" and "flies off" come in at the rim; the rim is iterated five
       times, every bit keeping the colour it started with; then the point gets its red rim and "discarded"
    3  the slider: one frame for each of its positions 0..30, the point at that height with "kept" or "discarded"

How an iteration is played. The first iteration is played in the two moves of the slide before (the square move in
7 frames, the move by c in 4), unless the rim of the low or of the high circle winds round the fractal's middle: the
square move would tear such a rim open, so for that fractal the first iteration is one straight glide of 11 frames,
for both heights (first_as_glide says which fractals). The four iterations that follow are straight glides of 6
frames each, slow at both ends: every place goes straight from where it is to where the iteration puts it.

The picture's right end. The plate fades out towards the right end of its window, and the strip beyond that end
belongs to the height gauge. A rim on its way and the sphere that rides on it are drawn there the way the plate is:
weaker over the fading end by the plate's own measure, and not at all beyond it (plate_ramp, put_fading).
"""
import os, sys, json, time, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import more as M
import carry as C

FRAMES = os.path.join(HERE, 'frames'); LOOKS = os.path.join(HERE, 'looks'); TRIAL = os.path.join(HERE, 'ftrial')
FPS = 12
HOLD_MS = {"0": 2000, "1": 3000, "2": 3000, "3": 5000}
SS = B.SS

ITERATIONS = ('it2', 'it3', 'it4', 'it5')
FIRST = (('first a', 7), ('first b', 4))                 # the first iteration: the square move, the move by c (or one glide over both)
LATER = tuple((nm, 6) for nm in ITERATIONS)
# how many frames each part of a step takes, in play order
PARTS = {
    0: (('still', 1),),
    1: FIRST + LATER + (('kept', 3), ('back', 4)),
    2: (('rise', 12), ('labels', 4)) + FIRST + LATER + (('discarded', 5),),
    3: tuple(('position %d' % j, 1) for j in range(M.STEPS + 1)),
}
COUNTS = tuple(sum(c for _, c in PARTS[n]) for n in (0, 1, 2, 3))
NFRAMES = sum(COUNTS)
STAGES = []
_i = 0
for _n, _c in enumerate(COUNTS):
    STAGES.append((_n, _i, _i + _c - 1)); _i += _c
FIRST_FRAMES = sum(c for _, c in FIRST)

COPY = 0.32                 # the faint copy of the rim left where it started
RIM_PLACES = 40000          # how many places of the rim are carried (the rim stretches on its way)
LONGEST = 30                # a bit of the higher point's rim that has been pulled longer than this many points is left out
SPHERE_2 = 'fade'           # the sphere of step 2: 'fade' it rides on the rim, goes faint and is gone by the end of the
                            # first iteration; 'torn' it is carried through all five over the flat points that have not
                            # flown off, a torn piece not drawn (it grows over the whole frame: python frames.py 0 --torn --only 87,93)
COUNT_TEXTS = ['after 1 iteration'] + ['after %d iterations' % n for n in range(2, C.ITER + 1)]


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


def first_as_glide(k):
    """True when the rim of the low or of the high circle winds round the fractal's middle (the middle lies inside
    the circle): the square move would tear that rim open, so the first iteration is played as one straight glide"""
    z0 = B.F[k]['spot']; return any(abs(z0) <= M.N[k][h] for h in ('low', 'high'))


def moving(k, part, t):
    """a frame inside the iterations -> (the moment for carry.py, how many iterations are done when it shows, how
    many frames of the first iteration are done (None after it))"""
    if part in ('first a', 'first b'):
        j = t * FIRST[0][1] if part == 'first a' else FIRST[0][1] + t * FIRST[1][1]; done = 1 if j >= FIRST_FRAMES - 1e-9 else 0
        if first_as_glide(k): return ('glide', 0, B.ease(j / FIRST_FRAMES)), done, j
        return (('moves', B.ease(t), 0.0) if part == 'first a' else ('moves', 1.0, B.ease(t))), done, j
    n = ITERATIONS.index(part) + 1
    return ('glide', n, B.ease(t)), (n + 1 if t >= 1 - 1e-9 else n), None


AFTER_ALL = ('glide', C.ITER, 0.0)


def state(k, i):
    """what frame i shows: how high the point stands and how much of every piece is there"""
    n, part, t = where(i); N = M.N[k]
    s = {'h': N['low'], 'whole': 1.0, 'copy': 0.0, 'mom': None, 'mover': 0.0, 'ball': 1.0, 'count': None,
         'verdict': 0.0, 'red': 0.0, 'stays': 0.0, 'flies': 0.0}
    # 'whole': the see-through sphere and the rim where the point stands.  'copy': the faint copy of the rim left there.
    # 'mom': the moment of the moved rim and the carried sphere, 'mover': how much of them is there, 'ball': how much
    # of the carried sphere beside that.  'count': (iterations done, how much of the counting label is there).
    # 'verdict', 'stays', 'flies': the labels.  'red': the point's red rim.
    if n == 0: return s
    if n == 3:
        s['h'] = M.slider_height(k, i - STAGES[3][1]); s['verdict'] = 1.0; s['red'] = 0.0 if M.is_kept(k, B.F[k]['spot'], s['h']) else 1.0
        return s
    if n == 2:
        s['h'] = N['high']
        if part == 'rise':
            s['h'] = N['low'] + (N['high'] - N['low']) * B.ease(t); s['verdict'] = max(0.0, 1.0 - t * 12 / 3.0); return s
        if part == 'labels':
            s['stays'] = s['flies'] = t; return s
        s['stays'] = s['flies'] = 1.0
    if part in ('kept', 'back', 'discarded'):
        s['mom'] = AFTER_ALL; s['mover'] = 1.0; s['copy'] = COPY; s['whole'] = 0.0; s['count'] = (C.ITER, 1.0)
        if part == 'kept': s['verdict'] = t
        elif part == 'discarded': s['verdict'] = t; s['red'] = t
        else: s['verdict'] = 1.0; s['mover'] = 1.0 - t; s['whole'] = t; s['copy'] = COPY + (1.0 - COPY) * t; s['count'] = (C.ITER, 1.0 - t)
        if n == 2 and SPHERE_2 == 'fade': s['ball'] = 0.0
        return s
    s['mom'], done, j = moving(k, part, t); s['mover'] = 1.0; s['whole'] = 0.0
    s['copy'] = COPY * min(1.0, j / 3.0) if j is not None else COPY
    if done >= 1: s['count'] = (done, 1.0)
    elif j is not None and j >= FIRST_FRAMES - 1 - 1e-9: s['count'] = (1, 0.5)          # the label comes in as the rim arrives
    if n == 2 and SPHERE_2 == 'fade': s['ball'] = max(0.0, 1.0 - j / float(FIRST_FRAMES)) if j is not None else 0.0
    return s


# ------------------------------------------------------------------------------------------- the rim on its way
_rims = {}


def rim_orbit(k, which):
    """the rim of the low or of the high circle carried through the iterations: -> (carry's Orbit, which places stay)"""
    if (k, which) not in _rims:
        z, stays = M.rim_parts(k, B.F[k]['spot'], M.N[k][which], n=RIM_PLACES); _rims[(k, which)] = (C.Orbit(k, z), stays)
    return _rims[(k, which)]


def rim_now(k, which, mom):
    """-> (where the rim's places are at the moment, not a number for one that has flown off; which places stay)"""
    O, stays = rim_orbit(k, which); w, _, there = O.at(mom, about=B.F[k]['spot'])
    return np.where(there, w, np.nan), stays


# ------------------------------------------------------------------------------------------ the counting label
def count_label(img, frm, mid, text, strong=1.0):
    """a label in base's lettering whose words stand at one place while the thing they name moves: the thin grey
    line runs from the drawn place frm to the words, the words' ground has its middle at the drawn place mid"""
    if strong <= 0: return
    fnt = B.font(24 * SS, False); ov = B._layer(img); d = ImageDraw.Draw(ov)
    tw = max(d.textlength(t, font=fnt) for t in COUNT_TEXTS); x = mid[0] - tw / 2.0
    d.line([tuple(frm), tuple(mid)], fill=B.GREY + (255,), width=int(1.4 * SS))
    d.rectangle((x - 4 * SS, mid[1] - fnt.size * 0.62, x + tw + 4 * SS, mid[1] + fnt.size * 0.62), fill=B.WHITE + (255,))
    d.text((x, mid[1] - fnt.size * 0.66), text, fill=B.INK + (255,), font=fnt)
    B._put(img, ov, strong)


def text_wide(text):
    """how wide a label's words are, finished points"""
    return B.font(24 * SS, False).getlength(text) / float(SS)


def words_box(L):
    """the ground of the words of a label of more.py (what M.label_place gives): (x0, y0, x1, y1) in finished
    points, as base's label draws it; None for no label"""
    if L is None: return None
    x, y = L['to'][0] / float(SS), L['to'][1] / float(SS); tw = text_wide(L['text'])
    return (x + 2, y - 15, x + 10 + tw, y + 15) if L['side'] == 'l' else (x - 10 - tw, y - 15, x - 2, y + 15)


def _moving_frames():
    """(step, the moment) of every frame in which a rim is on its way or has arrived"""
    out = []
    for n in (1, 2):
        for part, c in PARTS[n]:
            if part in ('first a', 'first b') or part in ITERATIONS: out += [(n, (part, (j + 1.0) / c)) for j in range(c)]
    return out


_count_places = {}


def count_place(k):
    """where the words of the counting label stand for fractal k, in every frame of steps 1 and 2: -> (x, y), the
    middle of their ground in DRAWN points. One rule for the three fractals: the words stand on white ground by the
    rule of more.py's labels (white for M.LABEL_ROOM points around, inside the frame, clear of the gauge), clear of
    everything that is drawn in steps 1 and 2 except what flies off (the plate, the point's picture at the higher
    point, the words "kept" / "discarded", "stays", "flies off", every place the staying rim and its sphere pass
    over), and among such places the one whose longest line to the ten places the rim arrives at (five iterations,
    the low and the higher point) is shortest."""
    if k in _count_places: return _count_places[k]
    v = M.view(k); z0 = B.F[k]['spot']; N = M.N[k]; img = B.frame(); B.plate(img, v); M.point_parts(img, v, k, N['high'])
    d = ImageDraw.Draw(img); arrive = []
    for n, (part, t) in _moving_frames():
        which = 'low' if n == 1 else 'high'; mom, done, j = moving(k, part, t); w, stays = rim_now(k, which, mom)
        w = np.where(stays, w, np.nan)[::20]; ok = np.isfinite(w)
        if ok.any():
            for p in v.pts(w[ok]): d.ellipse((p[0] - 5 * SS, p[1] - 5 * SS, p[0] + 5 * SS, p[1] + 5 * SS), fill=B.INK + (255,))
            if t >= 1 - 1e-9 and (part == 'first b' or part in ITERATIONS): arrive.append(np.array(v.pts(w[ok])).mean(axis=0) / SS)
        if n == 1 or SPHERE_2 == 'torn' or j is not None:
            for q in C.outline_of(v, k, z0, N[which], mom, only=(lambda p: B.is_inside(k, p)) if n == 2 else None): d.polygon(q, fill=B.BALL + (255,))
    busy = (np.asarray(B.finish(img)) < 250).any(axis=2); busy[:, M.GAUGE_LEFT - M.GAUGE_ROOM + M.LABEL_ROOM:] = True
    for name in ('verdict', 'stays', 'flies'):
        bx = words_box(M.label_place(k, v, N['high'], name))
        if bx is not None: busy[max(0, int(bx[1])):int(bx[3]) + 1, max(0, int(bx[0])):int(bx[2]) + 1] = True
    free = ~ndi.binary_dilation(busy, structure=ndi.generate_binary_structure(2, 2), iterations=M.LABEL_ROOM)
    H, W = free.shape; tw = max(text_wide(t) for t in COUNT_TEXTS); hx = int(math.ceil(tw / 2.0)) + 4; hy = 15
    I = np.zeros((H + 1, W + 1), np.int32); I[1:, 1:] = (~free).cumsum(0).cumsum(1)
    xs = np.arange(M.LABEL_EDGE + hx, W - M.LABEL_EDGE - hx, M.LABEL_STEP); ys = np.arange(M.LABEL_EDGE + hy, H - M.LABEL_EDGE - hy, M.LABEL_STEP)
    taken = I[np.ix_(ys + hy + 1, xs + hx + 1)] - I[np.ix_(ys - hy, xs + hx + 1)] - I[np.ix_(ys + hy + 1, xs - hx)] + I[np.ix_(ys - hy, xs - hx)]
    A = np.array(arrive); cx, cy = np.meshgrid(xs.astype(float), ys.astype(float))
    far = np.max(np.hypot(cx[..., None] - A[:, 0], cy[..., None] - A[:, 1]), axis=2); far[taken > 0] = np.inf
    jy, jx = np.unravel_index(int(np.argmin(far)), far.shape)
    if not np.isfinite(far[jy, jx]): raise SystemExit('no white ground for the counting label of fractal %d' % k)
    _count_places[k] = (float(xs[jx]) * SS, float(ys[jy]) * SS, float(far[jy, jx]))
    return _count_places[k]


# ------------------------------------------------------------------------------------- the picture's fading end
_ramps = {}


def plate_ramp(v):
    """for every drawn column of the frame: how much of the plate is there (1 in the picture, going to 0 over the
    plate's fading end as base.py fades it, 0 beyond the window's end, where the height gauge stands)"""
    key = (v.k, v.mid)
    if key not in _ramps:
        X0, X1, Y0, Y1 = B.F[v.k]['window']; fades = B.F[v.k]['fades']
        x = v.xc + (np.arange(B.SIZE[0] * SS) + 0.5 - v.mid[0] * SS) / v.u; r = np.ones(len(x))
        if 'r' in fades: r *= np.clip((X1 - x) / fades['r'], 0, 1)
        if 'l' in fades: r *= np.clip((x - X0) / fades['l'], 0, 1)
        _ramps[key] = r.astype(np.float32)
    return _ramps[key]


def put_fading(img, lay, v):
    """lays the layer over the frame the way the plate lies there: weaker over the plate's fading end, nothing beyond it"""
    r = plate_ramp(v)
    if (r < 1).any(): lay.putalpha(Image.fromarray(np.rint(np.asarray(lay.getchannel('A'), np.float32) * r[None, :]).astype(np.uint8)))
    img.alpha_composite(lay)


# ------------------------------------------------------------------------------------------------- one frame
def draw(k, i):
    """frame i of fractal k as a finished picture"""
    s = state(k, i); n = where(i)[0]; v = M.view(k); z0 = B.F[k]['spot']; h = s['h']; img = B.frame()
    which = 'low' if n <= 1 else 'high'
    B.plate(img, v)
    M.sphere(img, v, z0, h, s['whole'])
    M.rim(img, v, z0, h, max(s['whole'], s['copy']))
    if s['mom'] is not None and s['mover'] > 0:
        lay = B._layer(img); C.ball(lay, v, k, z0, h, s['mom'], M.SEE * s['mover'] * s['ball']); put_fading(img, lay, v)
        w, stays = rim_now(k, which, s['mom'])
        lay = B._layer(img); M.rim_line(lay, v, w, stays, s['mover'], longest=LONGEST if which == 'high' else None); put_fading(img, lay, v)
    B.line_down(img, v, z0, h, ink=M.LINE_INK, trim=(B.R_POINT, B.R_SPOT))
    B.spot(img, v, z0)
    if s['red'] < 1: M.point_dot(img, v, z0, h, kept=True)
    M.point_dot(img, v, z0, h, kept=False, strong=s['red'])
    for name in ('verdict', 'stays', 'flies'): M.named(img, v, k, h, name, s[name])
    if s['count'] is not None and s['count'][1] > 0:
        mx, my, _ = count_place(k); w, stays = rim_now(k, which, s['mom']); w = w[stays & np.isfinite(w)]
        if len(w):
            x, y = v.xy(w); j = int(np.argmin(np.hypot(x - mx, y - my)))
            count_label(img, (float(x[j]), float(y[j])), (mx, my), COUNT_TEXTS[s['count'][0] - 1], s['count'][1])
    M.gauge(img, k, h)
    return B.finish(img)


def save(im, folder, k, i):
    d = os.path.join(folder, str(k)); os.makedirs(d, exist_ok=True)
    tmp = os.path.join(d, '_f_%03d.tmp' % i); im.save(tmp, format='PNG'); os.replace(tmp, os.path.join(d, 'f_%03d.png' % i))


def do_frames(job):
    k, which, folder, place = job; t0 = time.time(); _count_places[k] = place
    for i in which: save(draw(k, i), folder, k, i)
    return k, len(which), time.time() - t0


def write_timeline(k):
    t = {"size": list(B.SIZE), "fps": FPS, "frames": names(), "stages": [{"n": n, "first": a, "last": b} for n, a, b in STAGES], "hold_ms": dict(HOLD_MS),
         "slider": {"first": STAGES[3][1], "count": COUNTS[3], "rest": int(M.N[k]['last'])}}
    p = os.path.join(HERE, 'timeline_%d.json' % k)
    with open(p + '.tmp', 'w', encoding='utf-8') as fh: json.dump(t, fh)
    os.replace(p + '.tmp', p); return p


def run_sheet(k):
    """every third frame in order and each step's last frame, numbered, on one sheet"""
    ends = {b: n for n, a, b in STAGES}; pick = sorted(set(list(range(0, NFRAMES, 3)) + list(ends))); ncol = 4; w, h = B.SIZE[0] // 2, B.SIZE[1] // 2; bar = 16
    nrow = (len(pick) + ncol - 1) // ncol; sh = Image.new('RGB', (ncol * w, nrow * (h + bar)), (255, 255, 255)); dr = ImageDraw.Draw(sh)
    for a, i in enumerate(pick):
        im = Image.open(os.path.join(FRAMES, str(k), 'f_%03d.png' % i)).convert('RGB').reduce(2); x = (a % ncol) * w; y = (a // ncol) * (h + bar)
        n, part, t = where(i)
        sh.paste(im, (x, y + bar)); dr.text((x + 4, y + 2), '%s  frame %d  step %d (%s)%s' % (B.F[k]['name'], i, n, part, ', its last frame' if i in ends else ''), fill=(40, 40, 40))
        dr.rectangle((x, y + bar, x + w - 1, y + bar + h - 1), outline=(200, 203, 208))
    os.makedirs(LOOKS, exist_ok=True); p = os.path.join(LOOKS, 'run_%d.png' % k); tmp = p + '.tmp'; sh.save(tmp, format='PNG'); os.replace(tmp, p); return p


# ------------------------------------------------------------------------------------------------- the checks
def check(ks, say):
    """1. does a rim wind round the fractal's middle (then the first iteration is a straight glide)? and how far
          apart neighbouring places of each rim are at their farthest during the first iteration (a tear would show)
       2. the frames that must be a whole picture of more.py are that picture: step 0, the last frame of step 1, the
          end of the rise and of the rim labels of step 2, every slider position (largest difference, must be 0)
       3. every slider position's verdict against the edge distance of the spot
       4. the low circle's rim after each of the five iterations: every place of it lies in the flat fractal
       5. the higher circle's rim: how much of it is still in the picture after each iteration
       6. the join where the sphere begins to ride: the frame before the move as it is, beside the same frame with
          the carried sphere not yet moved (largest difference of a colour value)
       7. between neighbouring slider positions nothing changes outside the point's own picture and the gauge"""
    worst = 0
    for k in ks:
        N = M.N[k]; z0 = B.F[k]['spot']; v = M.view(k); name = B.F[k]['name']
        say('==== %d %s: the spot is %.4f from the fractal\'s middle; low %.4f, high %.4f; a rim winds round the middle: %s -> the first iteration is played %s'
            % (k, name, abs(z0), N['low'], N['high'], 'yes (the high one)' if first_as_glide(k) and abs(z0) > N['low'] else ('yes' if first_as_glide(k) else 'no'),
               'as one straight glide of %d frames' % FIRST_FRAMES if first_as_glide(k) else 'in the two moves (%d and %d frames)' % (FIRST[0][1], FIRST[1][1])))
        for which in ('low', 'high'):
            O, stays = rim_orbit(k, which); z = O.w[0]; rounds = float(np.sum(np.angle(np.roll(z, -1) / z))) / (2 * math.pi); gaps = []
            for part, c in FIRST:
                for j in range(c):
                    w, _ = rim_now(k, which, moving(k, part, (j + 1.0) / c)[0]); x, y = v.xy(w); g = np.hypot(np.diff(np.append(x, x[0])), np.diff(np.append(y, y[0]))) / SS
                    gaps.append(float(np.nanmax(g)))
            say('   %s circle: its rim goes round the fractal\'s middle %.0f times; during the first iteration as it is played, neighbouring places of the %d are at most %.2f points apart'
                % (which, abs(rounds), len(z), max(gaps)))
        whole = [(STAGES[0][1], N['low'], ()), (STAGES[1][2], N['low'], ('verdict',)), (STAGES[2][1] + 15, N['high'], ('stays', 'flies'))]
        whole += [(STAGES[3][1] + j, M.slider_height(k, j), ('verdict',)) for j in range(COUNTS[3])]
        big = 0
        for i, h, labels in whole:
            img = B.frame(); M.point_picture(img, v, k, h, labels=labels, judged=(i != STAGES[2][1] + 15))
            dd = int(np.abs(np.asarray(draw(k, i), int) - np.asarray(B.finish(img), int)).max()); big = max(big, dd)
        worst = max(worst, big)
        say('   %d frames against the whole picture of more.py they must be (step 0, the last of step 1, the higher point with its rim labels, the %d slider positions): largest difference %d' % (len(whole), COUNTS[3], big))
        verdicts = ''.join('K' if state(k, STAGES[3][1] + j)['red'] == 0 else '-' for j in range(COUNTS[3]))
        by_edge = ''.join('K' if M.slider_height(k, j) <= N['E'] else '-' for j in range(COUNTS[3]))
        say('   slider: red rim and "discarded" at the positions %s; by the edge distance %s; the same: %s; the highest kept position %d, the timeline\'s rest %d'
            % (verdicts, by_edge, verdicts == by_edge, verdicts.rfind('K'), N['last']))
        if verdicts != by_edge or verdicts.rfind('K') != N['last']: worst = max(worst, 999)
        O, stays = rim_orbit(k, 'low'); ins = [bool(B.is_inside(k, O.w[n]).all()) for n in range(C.ITER + 1)]
        wide = []
        for n in range(C.ITER + 1):
            x, y = v.xy(O.w[n]); wide.append('%.0f x %.0f' % ((x.max() - x.min()) / SS, (y.max() - y.min()) / SS))
        say('   low circle: all of its rim in the flat fractal after 0..%d iterations: %s; its rim\'s box in the picture (points): %s' % (C.ITER, ins, ' | '.join(wide)))
        if not all(ins): worst = max(worst, 999)
        O, stays = rim_orbit(k, 'high'); left = []
        for n in range(C.ITER + 1):
            x, y = v.xy(np.where(O.gone[n], np.nan, O.w[n])); inpic = np.isfinite(x) & (x >= 0) & (x <= B.SIZE[0] * SS) & (y >= 0) & (y <= B.SIZE[1] * SS)
            left.append('%.1f / %.1f' % (100.0 * (inpic & stays).mean(), 100.0 * (inpic & ~stays).mean()))
        say('   high circle: %.1f %% of its rim stays; in the picture after 0..%d iterations (%% of the rim, dark / red): %s; dark places that have flown off: %d'
            % (100.0 * stays.mean(), C.ITER, ' | '.join(left), int((O.gone[C.ITER] & stays).sum())))
        for n, tag in ((1, 'low'), (2, 'high')):
            i = STAGES[n][1] + (0 if n == 1 else 16) - 1                    # the last frame before the move
            img = B.frame(); B.plate(img, v); C.ball(img, v, k, z0, N[tag], ('glide', 0, 0.0), M.SEE); M.rim(img, v, z0, N[tag])
            B.line_down(img, v, z0, N[tag], ink=M.LINE_INK, trim=(B.R_POINT, B.R_SPOT)); B.spot(img, v, z0); M.point_dot(img, v, z0, N[tag])
            if n == 2:
                for nm in ('stays', 'flies'): M.named(img, v, k, N[tag], nm)
            M.gauge(img, k, N[tag])
            dd = np.abs(np.asarray(draw(k, i), int) - np.asarray(B.finish(img), int))
            say('   step %d, frame %d (the last before the move), more.py\'s sphere against the carried sphere not yet moved: largest difference %d of 255, places that differ by more than 2: %d, by more than 8: %d'
                % (n, i, dd.max(), int((dd.max(axis=2) > 2).sum()), int((dd.max(axis=2) > 8).sum())))
        x, y = v.at(z0); x /= SS; y /= SS; R = N['top'] * v.pxu; bx = words_box(M.label_place(k, v, N['top'], 'verdict'))
        box = [min(x - R, bx[0]) - 8, min(y - R, bx[1]) - 8, max(x + R, bx[2]) + 8, max(y + R * v.sin, bx[3]) + 8]
        out = 0; prev = None
        for j in range(COUNTS[3]):
            a = np.asarray(draw(k, STAGES[3][1] + j), int)
            if prev is not None:
                ch = (np.abs(a - prev).max(axis=2) > 0); ch[int(box[1]):int(box[3]) + 1, int(box[0]):int(box[2]) + 1] = False; ch[:, M.GAUGE_LEFT:] = False; out = max(out, int(ch.sum()))
            prev = a
        say('   slider: between neighbouring positions, places that change outside the box of the point\'s picture (%d..%d across, %d..%d down) and outside the gauge: at most %d'
            % (box[0], box[2], box[1], box[3], out))
        if out: worst = max(worst, 999)
        mx, my, far = count_place(k)
        say('   the counting label: the middle of its words at (%.0f, %.0f); its longest line to a place the rim arrives at is %.0f points' % (mx / SS, my / SS, far))
    return worst


def main(argv):
    ks = [int(a) for j, a in enumerate(argv) if a.isdigit() and (j == 0 or argv[j - 1] not in ('--only', '--procs'))] or list(B.K_ALL)
    for a in argv:
        if a.startswith('--') and a not in ('--only', '--procs', '--check', '--torn'): raise SystemExit('unknown switch %s (known here: --only, --procs, --check, --torn)' % a)
    if '--torn' in argv:                                            # a trial only: the sphere of step 2 carried through all five iterations
        global SPHERE_2
        if '--only' not in argv: raise SystemExit('--torn is for trial frames: give --only')
        SPHERE_2 = 'torn'
    for k in ks:
        if k not in B.K_ALL: raise SystemExit('fractals are %s' % (B.K_ALL,))
    print('frames of %d x %d, %d a second; frames per step %s, %d in all; steps %s; hold %s; the sphere of step 2: %s'
          % (B.SIZE[0], B.SIZE[1], FPS, COUNTS, NFRAMES, ['%d: %d to %d' % st for st in STAGES], HOLD_MS, SPHERE_2), flush=True)
    for n in (1, 2): print('   step %d: %s' % (n, ', '.join('%s %d' % p for p in PARTS[n])), flush=True)
    if '--check' in argv:
        lines = []
        def say(s):
            print(s, flush=True); lines.append(s)
        worst = check(ks, say); os.makedirs(TRIAL, exist_ok=True)
        if ks == list(B.K_ALL):
            with open(os.path.join(TRIAL, 'frames_check.txt'), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
        return 0 if worst == 0 else 1
    only = None
    if '--only' in argv: only = sorted(set(int(x) for x in argv[argv.index('--only') + 1].split(',') if x.strip() != ''))
    procs = 1 if '--torn' in argv else (int(argv[argv.index('--procs') + 1]) if '--procs' in argv else 5)
    which = only if only is not None else list(range(NFRAMES)); folder = TRIAL if only is not None else FRAMES
    t0 = time.time(); places = {k: count_place(k) for k in ks}
    for k in ks: print('%s: the counting label\'s words have their middle at (%.0f, %.0f)' % (B.F[k]['name'], places[k][0] / SS, places[k][1] / SS), flush=True)
    per = max(1, min(len(which), (2 * procs) // len(ks))); jobs = [(k, which[c::per], folder, places[k]) for c in range(per) for k in ks if which[c::per]]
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
