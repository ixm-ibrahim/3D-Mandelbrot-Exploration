# -*- coding: utf-8 -*-
"""frames.py [k ...] [--only 0,12,30] [--check] [--procs n] [--fresh] : the frames of the slide "The result: the 3D shape"

    python frames.py              all three fractals (0 the Basilica, 1 the Rabbit, 3 Twisted) from nothing
    python frames.py 1            only the Rabbit
    python frames.py 0 --only 0,12,30     only these frames, as a trial: they go into ftrial\\<k>\\ ; no timeline, no sheet
    python frames.py --check      the checks by numbers (see check below); writes nothing but what it prints
    python frames.py --fresh      the haze is worked out anew even when it is kept in ..\\cache\\
    --procs n                     how many processes draw at a time (5 unless given)

What it writes, beside this file:
    frames\\<k>\\f_000.png ...     the frames in play order, 960 x 600, white ground
    timeline_<k>.json             size, frames a second, the frames' names, the steps, how long each step's last frame
                                  stays, and the two frames of the see-through switch
    looks\\run_<k>.png            every third frame and each step's last frame on one sheet, numbered

Every frame is built out of the pieces of base.py and more.py (one folder up) and of shape3d.py beside this file (the
solid, the cut, the haze). The haze of a fractal is worked out once (about a minute and a half) and kept in
..\\cache\\haze6_<k>.npz. A frame is written under another name and put in its place in one move; the timeline of a
fractal is written when all its frames are there.

The four steps (the numbers of frames are COUNTS, the same for the three fractals):
    0  one frame: the faint plate and the kept part at five heights, as five sheets
    1  the plate comes back from faint to the solid's own foot (the solid cut off at height 0: the plate's colours
       with the solid's darker line round the outline); then the shape grows from the plate upward: the solid cut
       off level at a height that rises evenly to the biggest edge distance, each sheet gone when the level has
       passed it. Last frame: the whole solid above the plate
    2  the front half is taken away and the cut face shows; the eye comes down from 38 degrees to 0 (what stands
       behind the cut face goes as the eye comes near 0, so at 0 the picture is the flat cut); the half under the
       flat plane comes in; then the flat plane as a thin line through the cut, and its label
    3  the picture goes over to the whole solid seen from 38 degrees; the haze comes in evenly; then the two labels
The switch of the page shows two frames: off = the last frame of step 1, on = the last frame of step 3.
"""
import os, sys, json, time, math
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import more as M
import shape3d as D

FRAMES = os.path.join(HERE, 'frames'); LOOKS = os.path.join(HERE, 'looks'); TRIAL = os.path.join(HERE, 'ftrial')
FPS = 12
HOLD_MS = {"0": 2000, "1": 3000, "2": 3000, "3": 5000}
SS = B.SS

# how many frames each part of a step takes, in play order
PARTS = {
    0: (('still', 1),),
    1: (('foot', 4), ('rise', 30)),
    2: (('cut', 8), ('eye', 20), ('under', 8), ('plane', 4)),
    3: (('back', 12), ('haze', 14), ('labels', 4)),
}
COUNTS = tuple(sum(c for _, c in PARTS[n]) for n in (0, 1, 2, 3))
NFRAMES = sum(COUNTS)
STAGES = []
_i = 0
for _n, _c in enumerate(COUNTS):
    STAGES.append((_n, _i, _i + _c - 1)); _i += _c
SWITCH = {"off": STAGES[1][2], "on": STAGES[3][2]}       # the whole solid without the haze, and with it

EL_BACK = 12.0              # what stands behind the cut face is all there while the eye is this many degrees up or more, and gone at 0
LABEL_PLANE = 'the flat plane'
LABEL_SOLID = 'solid: the whole circle stays'
LABEL_HAZE = 'see-through: part of the circle stays'
PLANE_FROM = 40             # the label of the flat plane starts on its line this far from the frame's left edge (finished points) ...
PLANE_TO = (18, 74)         # ... and its line ends this far to the right and below (the still's place)
SOLID_AT = (0.35, 0.5, 0.2, 0.65)       # the solid's label starts on the biggest bulb's front face where the edge distance is this share of the peak (the first that is seen)
HAZE_SEEN = (0.25, 0.50)    # the haze's label starts where the haze hides this much of what is behind it
NEAR_WHITE = 244            # the words of the haze's label may stand where the frame is at least this light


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


# ----------------------------------------------------------------------- what a process works out once per fractal
_P = {}


def kit(k):
    if k not in _P: _P[k] = {'G': D.ground(k), 'v': D.view(k), 'n': M.N[k]}
    return _P[k]


def arr(img): return np.asarray(img.convert('RGB'), np.float32)


def pic(a): return Image.fromarray(np.clip(np.rint(a), 0, 255).astype(np.uint8), 'RGB').convert('RGBA')


def whole(k):
    """the whole solid above the plate seen from the lowered eye, standing on the plate: the last frame of step 1,
    the frame the haze is laid over, and the switch's "off" (as drawn, numbers 0..255)"""
    p = kit(k)
    if 'whole' not in p:
        img = B.frame(); B.plate(img, p['v']); p['surf'] = D.surface(p['G'], D.EYE); D.lay(img, p['G'], p['surf']); p['whole'] = arr(img)
    return p['whole']


def cut38(k):
    """the front half taken away, seen from the lowered eye: what stands behind the cut, and the cut face"""
    p = kit(k)
    if 'cut38' not in p:
        img = B.frame(); D.lay(img, p['G'], D.surface(p['G'], D.EYE, behind_cut=True)); D.cut_face(img, p['G'], D.EYE); p['cut38'] = arr(img)
    return p['cut38']


def words_box(L):
    """the box of a label's words in finished points (x0, y0, x1, y1), as base's label draws them"""
    tw = B.font(24 * SS, False).getlength(L['text']) / float(SS); x, y = L['to'][0] / float(SS), L['to'][1] / float(SS)
    return (x + 2, y - 15, x + 10 + tw, y + 15) if L['side'] == 'l' else (x - 10 - tw, y - 15, x - 2, y + 15)


def ground_is_white(img, L, least=250, room=M.LABEL_ROOM):
    """do the label's words stand inside the frame on ground at least `least` light, with `room` points round them?"""
    x0, y0, x1, y1 = words_box(L); W, H = B.SIZE
    if x0 < M.LABEL_EDGE or y0 < M.LABEL_EDGE or x1 > W - M.LABEL_EDGE or y1 > H - M.LABEL_EDGE: return False
    a = np.asarray(B.finish(img))[max(0, int(y0) - room):int(math.ceil(y1)) + room + 1, max(0, int(x0) - room):int(math.ceil(x1)) + room + 1]
    return bool((a >= least).all())


def plane_label(k):
    """where the label "the flat plane" stands: at the still's place (from the plane's line near its left end to
    the right and below); if the ground is not white there for a fractal, on the nearest white ground instead"""
    p = kit(k)
    if 'plane_label' not in p:
        G = p['G']; y = D.plane_y(G, 0.0); img = B.frame(); D.cut_face(img, G, 0.0, 1.0, 1.0); D.plane_line(img, G)
        L = {'text': LABEL_PLANE, 'frm': (PLANE_FROM * SS, y + 2 * SS), 'to': ((PLANE_FROM + PLANE_TO[0]) * SS, y + PLANE_TO[1] * SS), 'side': 'l', 'how': 'the still\'s place'}
        if not ground_is_white(img, L):
            L = M.white_place(img, [(PLANE_FROM * SS, y)], LABEL_PLANE, gauge=False); L['how'] = 'the nearest white ground'
        p['plane_label'] = L
    return p['plane_label']


def side(k, lower=1.0, plane=1.0):
    """the cut seen from the side (the eye at 0 degrees): the half above the plate, `lower` of the half under it,
    `plane` of the flat plane's line and of its label"""
    p = kit(k); img = B.frame(); D.cut_face(img, p['G'], 0.0, 1.0, lower)
    if plane > 0:
        D.plane_line(img, p['G'], plane); L = plane_label(k); B.label(img, L['frm'], L['to'], L['text'], L['side'], plane)
    return img


def side_last(k):
    p = kit(k)
    if 'side' not in p: p['side'] = arr(side(k))
    return p['side']


def hazed(k, strong=1.0):
    """the whole solid with `strong` of the haze laid over it (as drawn, numbers 0..255)"""
    p = kit(k)
    if 'haze' not in p: p['haze'] = D.haze(k)
    T, A = p['haze']; return D.with_haze(whole(k), T, A, strong)


def haze_labels(k):
    """where the two labels of the last picture stand, found once on the whole solid with all of its haze.
    "solid: ...": its line starts on the front face of the biggest bulb, straight in front of the highest place,
    where the edge distance has fallen to a share of the peak; the words on the nearest white ground.
    "see-through: ...": its line starts in the haze beside or above the solid, where the haze hides between a quarter
    and a half of what is behind it; of all such places the one from which ground that is all but white (and wide
    enough for the words) is nearest; the words stand there."""
    p = kit(k)
    if 'haze_labels' in p: return p['haze_labels']
    G, v, n = p['G'], p['v'], p['n']; full = hazed(k); img = pic(full); T = p['haze'][0]
    high = D.full(p['surf']['high'], G, np.float32(-1.0)); back = v.on_plate(math.pi / 2)
    t = np.arange(0.0, 2.5 * n['peak'], G.step); zs = n['peak_at'] - t * back; e = M.edge_at(k, zs); L1 = None
    for f in SOLID_AT:
        j = int(np.argmax(e <= f * n['peak'])); x, y = v.at(zs[j], e[j]); xi, yi = int(round(x)), int(round(y))
        if not (0 <= xi < D.FW and 0 <= yi < D.FH) or abs(float(high[yi, xi]) - e[j]) > 6 * G.step: continue     # hidden behind a nearer part
        L1 = M.white_place(img, [(x, y)], LABEL_SOLID, gauge=False)
        if L1 is not None: break
    # the haze's label: line and words above the solid (or beside it), never in front of it
    seen = high >= 0; sky = np.where(seen.any(axis=0), np.argmax(seen, axis=0), D.FH)     # the solid's upper outline in every column of the frame
    hide = 1 - T; fin = SS * 6; ys, xs = np.mgrid[fin // 2:D.FH:fin, fin // 2:D.FW:fin]
    ok = (hide[ys, xs] >= HAZE_SEEN[0]) & (hide[ys, xs] <= HAZE_SEEN[1]) & (ys < sky[xs] - 4 * SS) & (ys > D.TOP_FADE * SS)
    ok &= (G.ramp[G.col0 + xs] >= 1.0) & (xs > 30 * SS) & (xs < D.FW - 30 * SS)
    anchors = np.stack([xs[ok], ys[ok]], axis=1).astype(float)
    if len(anchors) > 400: anchors = anchors[::int(math.ceil(len(anchors) / 400.0))]
    light = 255 - (255 - full) * ((255 - 250) / float(255 - NEAR_WHITE))            # ground of NEAR_WHITE and lighter counts as white
    light[np.arange(D.FH)[:, None] >= sky[None, :]] = 0.0                           # no words on the solid or under it
    L2 = M.white_place(pic(light), anchors, LABEL_HAZE, taken=[L1], gauge=False) if len(anchors) else None
    p['haze_labels'] = (L1, L2); return p['haze_labels']


def back_strength(el):
    """how much of what stands behind the cut face is there for a height of the eye"""
    return min(1.0, max(0.0, el / EL_BACK))


def eye_at(t):
    """the eye on its way down, slow at both ends: degrees above the plate for the share t of the way"""
    el = D.EYE * (1.0 - B.ease(t)); return 0.0 if el < 1e-6 else el


def level_at(k, t):
    """the level the growing solid is cut off at, for the share t of the rise"""
    return M.N[k]['peak'] * t


def draw(k, i):
    """frame i of fractal k as a finished picture"""
    n_, part, t = where(i); p = kit(k); G, v, n = p['G'], p['v'], p['n']
    if n_ == 0 or part == 'foot':
        back = t if part == 'foot' else 0.0                        # how far the plate has come back from faint
        img = B.frame(); B.plate(img, v, M.FAINT_PLATE + (1 - M.FAINT_PLATE) * back)
        if back > 0:                                               # ... to the solid's own foot: the solid cut off at height 0,
            if 'foot' not in p: p['foot'] = D.surface(G, D.EYE, cap=0.0)       # the plate's colours with the solid's darker line round the outline
            D.lay(img, G, p['foot'], back)
        for f in n['five']: M.sheet(img, v, k, f)
        return B.finish(img)
    if part == 'rise':
        if t >= 1.0: return B.finish(pic(whole(k)))
        L = level_at(k, t); img = B.frame(); B.plate(img, v)
        D.lay(img, G, D.surface(G, D.EYE, cap=L)); M.sheet(img, v, k, L, under=False)       # the solid up to the level, its flat upper side
        for f in n['five']:
            if f > L: M.sheet(img, v, k, f)                                              # the sheets the level has not reached
        return B.finish(img)
    if part == 'cut': return B.finish(pic(whole(k) * (1 - t) + cut38(k) * t))
    if part == 'eye':
        el = eye_at(t); img = B.frame(); s = back_strength(el)
        if s > 0: D.lay(img, G, D.surface(G, el, behind_cut=True), s)
        D.cut_face(img, G, el); return B.finish(img)
    if part == 'under': return B.finish(side(k, lower=t, plane=0.0))
    if part == 'plane': return B.finish(side(k, lower=1.0, plane=t))
    if part == 'back': return B.finish(pic(side_last(k) * (1 - t) + whole(k) * t))
    if part == 'haze': return B.finish(pic(hazed(k, t)))
    img = pic(hazed(k, 1.0))
    for L in haze_labels(k):
        if L is not None: B.label(img, L['frm'], L['to'], L['text'], L['side'], t)
    return B.finish(img)


def save(im, folder, k, i):
    d = os.path.join(folder, str(k)); os.makedirs(d, exist_ok=True)
    tmp = os.path.join(d, '_f_%03d.tmp' % i); im.save(tmp, format='PNG'); os.replace(tmp, os.path.join(d, 'f_%03d.png' % i))


def do_frames(job):
    k, which, folder = job; t0 = time.time()
    for i in which: save(draw(k, i), folder, k, i)
    return k, len(which), time.time() - t0


def do_haze(job):
    k, fresh = job; t0 = time.time(); kept = (not fresh) and D.haze_is_kept(k)
    D.haze(k, fresh=fresh)
    return k, kept, time.time() - t0, os.path.getsize(D.haze_path(k))


def write_timeline(k):
    t = {"size": list(B.SIZE), "fps": FPS, "frames": names(), "stages": [{"n": n, "first": a, "last": b} for n, a, b in STAGES], "hold_ms": dict(HOLD_MS),
         "switch": dict(SWITCH)}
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
        n, part, t = where(i)
        sh.paste(im, (x, y + bar)); dr.text((x + 4, y + 2), '%s  frame %d  step %d (%s)%s' % (B.F[k]['name'], i, n, part, ', its last frame' if i in ends else ''), fill=(40, 40, 40))
        dr.rectangle((x, y + bar, x + w - 1, y + bar + h - 1), outline=(200, 203, 208))
    os.makedirs(LOOKS, exist_ok=True); p = os.path.join(LOOKS, 'run_%d.png' % k); tmp = p + '.tmp'; sh.save(tmp, format='PNG'); os.replace(tmp, p); return p


def check(ks):
    """the checks by numbers; gives the number of faults"""
    faults = 0
    def say(ok, text):
        nonlocal faults
        if not ok: faults += 1
        print('   %s  %s' % ('holds' if ok else 'FAILS', text), flush=True)
    for k in ks:
        p = kit(k); G, v, n = p['G'], p['v'], p['n']; name = B.F[k]['name']; print('==== %d %s' % (k, name), flush=True)
        cols = list(range(40, G.PW, 97)); yy = np.arange(D.FH)[:, None]
        def crossings(a): return int(np.abs(np.diff(a.astype(np.int8), axis=0)).sum())     # how often the columns cross an outline
        # 1. the whole solid, found fast, against the rule itself
        s = D.surface(G, D.EYE); row, height = D.sure_way(G, D.EYE, cols)
        differ = int(((row >= 0) != s['seen'][:, cols]).sum()); both = (row >= 0) & s['seen'][:, cols]; cross = crossings(row >= 0)
        dh = float(np.abs(height - s['high'][:, cols])[both].max()) if both.any() else 0.0
        say(differ <= cross and dh <= 3 * G.step, 'the whole solid seen from %.0f degrees, in %d columns of the frame: found fast and by the rule itself, the places where the solid is seen differ in %d of %d (the columns cross an outline %d times: less than one place for each); the height of the seen place differs by at most %.5f (one grid place is %.5f)'
            % (D.EYE, len(cols), differ, int((row >= 0).sum()), cross, dh, G.step))
        say(abs(float(s['high'].max()) - n['peak']) <= 2 * G.step, 'the highest place that is seen stands %.5f high; the biggest edge distance is %.5f' % (float(s['high'].max()), n['peak']))
        # 2. the front half away, the eye half way down
        el = 20.0; s2 = D.surface(G, el, behind_cut=True); row, _ = D.sure_way(G, el, cols, behind_cut=True)
        g = D.Geo(G, el); yp = D.plane_y(G, el); hp = G.d[G.row_mid, G.c0:G.c1][cols] * g.ucos
        face = (yy + 0.5 <= yp) & (yy + 0.5 >= yp - hp[None, :]) & (hp[None, :] > 0.5)
        differ = int(((row >= 0) != (s2['seen'][:, cols] | face)).sum()); cross = crossings(row >= 0)
        say(differ <= cross, 'the front half taken away, the eye at %.0f degrees: the cut face and what stands behind it, found fast and by the rule itself, differ in %d of %d places (an outline is crossed %d times)' % (el, differ, int((row >= 0).sum()), cross))
        # 3. the eye at 0: the rule gives the flat cut wherever the cut face is; what it sees behind the cut face is let go
        row, _ = D.sure_way(G, 0.0, cols, behind_cut=True, both=True)
        yp = D.plane_y(G, 0.0); hp = G.d[G.row_mid, G.c0:G.c1][cols] * G.u
        face = (np.abs(yy + 0.5 - yp) <= hp[None, :]) & (hp[None, :] > 0); cross = crossings(face)
        img = B.frame(); D.cut_face(img, G, 0.0, 1.0, 1.0); drawn = (np.asarray(img.convert('RGB'))[:, [G.xp + c for c in cols]].min(axis=2) < 250)
        allrow, _ = D.sure_way(G, 0.0, list(range(0, G.PW, 4)), behind_cut=True, both=True)
        differ = int(((row == 0) != face).sum()); bare = int((face & ~drawn).sum())
        say(differ <= cross // 2, 'the eye at 0 degrees, both halves: where the rule sees the cut itself is where the height is not more than the edge distance on the cut (%d places, differing in %d; the cut\'s outline is crossed %d times)' % (int(face.sum()), differ, cross))
        say(bare <= cross // 2, 'the drawn cut face covers these places (not covered: %d, at its outline); it is %.1f finished points high at its highest' % (bare, float(G.d[G.row_mid, G.c0:G.c1].max()) * B.F[k]['pxu']))
        print('          at 0 degrees the rule also sees parts that stand behind the cut and rise above its edge: %.1f %% as many places as the cut itself; the slide lets them go as the eye comes down (below %.0f degrees)'
              % (100.0 * float((allrow > 0).sum()) / max(1, int((allrow == 0).sum())), EL_BACK), flush=True)
        # 4. the solid of step 1's last frame, of step 3 and of the switch's two frames
        a = np.asarray(draw(k, SWITCH['off']), int); b_ = np.asarray(draw(k, STAGES[3][1] + PARTS[3][0][1] - 1), int)
        say(int(np.abs(a - b_).max()) == 0, 'the last frame of step 1 (the switch\'s "off", frame %d) and the frame the haze comes in over (frame %d): largest difference %d' % (SWITCH['off'], STAGES[3][1] + PARTS[3][0][1] - 1, int(np.abs(a - b_).max())))
        on = np.asarray(draw(k, SWITCH['on']), int); hide = 1 - np.asarray(Image.fromarray(p['haze'][0]).resize(B.SIZE, Image.BOX)); free = (hide < 0.002)
        for L in haze_labels(k):
            if L is None: continue
            x0, y0, x1, y1 = words_box(L); free[max(0, int(y0) - 4):int(y1) + 5, max(0, int(x0) - 4):int(x1) + 5] = False
            lx = sorted((L['frm'][0] / SS, L['to'][0] / SS)); ly = sorted((L['frm'][1] / SS, L['to'][1] / SS)); free[max(0, int(ly[0]) - 3):int(ly[1]) + 4, max(0, int(lx[0]) - 3):int(lx[1]) + 4] = False
        d = np.abs(on - a).max(axis=2)
        say(int(d[free].max()) <= 1, 'the switch\'s "on" (frame %d) against "off": where the haze hides nothing and no label stands (%d places) the largest difference is %d' % (SWITCH['on'], int(free.sum()), int(d[free].max())))
        # 5. the level and the five sheets
        gone = []
        for f in n['five']: gone.append(next(j for j in range(1, PARTS[1][1][1] + 1) if level_at(k, j / float(PARTS[1][1][1])) >= f))
        say(gone == sorted(gone) and gone[-1] <= PARTS[1][1][1], 'the five sheets are gone from the frames %s of the rise on (frames %s of the play); the level then stands at most %.1f finished points above the sheet\'s place'
            % (gone, [STAGES[1][1] + PARTS[1][0][1] + j - 1 for j in gone], max((level_at(k, j / float(PARTS[1][1][1])) - f) for j, f in zip(gone, n['five'])) * v.pxu * v.cos))
        # 6. the labels
        for L, least in ((plane_label(k), 250),) + tuple(zip(haze_labels(k), (250, NEAR_WHITE))):
            if L is None: say(False, 'a label found no place'); continue
            x0, y0, x1, y1 = words_box(L)
            ground = side(k, 1.0, 0.0) if L['text'] == LABEL_PLANE else pic(hazed(k))
            if L['text'] == LABEL_PLANE: D.plane_line(ground, G)
            say(ground_is_white(ground, L, least, 0), '"%s": line from (%.0f, %.0f) to (%.0f, %.0f), %.0f long, words %.0f..%.0f across, %.0f..%.0f down; inside the frame, on ground at least %d light%s'
                % (L['text'], L['frm'][0] / SS, L['frm'][1] / SS, L['to'][0] / SS, L['to'][1] / SS, math.hypot(L['to'][0] - L['frm'][0], L['to'][1] - L['frm'][1]) / SS, x0, x1, y0, y1, least, ' (%s)' % L['how'] if 'how' in L else ''))
        # 7. the share by the ring against the share counted along the circle
        sh = D.Shares(G, 1.6 * n['top']); z0 = B.F[k]['spot']; ax, ay = M.grid_place(k, z0); C = B._crop(k)
        r = int(round(float(ay))) + (G.r0 - C['iy0']); c = int(round(float(ax))) + (G.c0 - C['ix0']); worst = 0.0; parts = []
        for h in (n['low'], n['high'], n['top'], 1.5 * n['top']):
            a_, b_ = float(sh.at(h)[r, c]), M.share(k, z0, h); worst = max(worst, abs(a_ - b_)); parts.append('%.4f: %.4f and %.4f' % (h, a_, b_))
        say(worst <= 0.01, 'the share at the fractal\'s spot by the ring and counted along the circle, at the heights ' + '; '.join(parts))
    return faults


def main(argv):
    pos = []; i = 0
    while i < len(argv):                                             # the fractals: the numbers that are not a switch's value
        if argv[i] in ('--only', '--procs'): i += 2; continue
        if not argv[i].startswith('-'): pos.append(int(argv[i]))
        i += 1
    ks = pos or list(B.K_ALL)
    for k in ks:
        if k not in B.K_ALL: raise SystemExit('fractals are %s' % (B.K_ALL,))
    print('frames of %d x %d, %d a second; frames per step %s, %d in all; steps %s; hold %s; the switch: off frame %d, on frame %d'
          % (B.SIZE[0], B.SIZE[1], FPS, COUNTS, NFRAMES, ['%d: %d to %d' % st for st in STAGES], HOLD_MS, SWITCH['off'], SWITCH['on']), flush=True)
    for n in (1, 2, 3): print('   step %d: %s' % (n, ', '.join('%s %d' % p for p in PARTS[n])), flush=True)
    only = None
    if '--only' in argv: only = sorted(set(int(x) for x in argv[argv.index('--only') + 1].split(',') if x.strip() != ''))
    procs = int(argv[argv.index('--procs') + 1]) if '--procs' in argv else 5
    import multiprocessing as mp
    t0 = time.time(); jobs = [(k, '--fresh' in argv) for k in ks]                # the haze first, each fractal in a process of its own
    if len(jobs) == 1: done = [do_haze(jobs[0])]
    else:
        with mp.Pool(min(len(jobs), procs)) as pool: done = pool.map(do_haze, jobs, chunksize=1)
    for k, kept, s, size in done:
        print('%s: the haze %s (%.0f s); kept in %s, %.1f MB' % (B.F[k]['name'], 'was kept and fits' if kept else 'worked out', s, D.haze_path(k), size / 1048576.0), flush=True)
    t_haze = time.time() - t0
    if '--check' in argv: return 0 if check(ks) == 0 else 1
    which = only if only is not None else list(range(NFRAMES)); folder = TRIAL if only is not None else FRAMES
    per = max(1, int(math.ceil(procs / float(len(ks))))); jobs = [(k, which[c::per], folder) for c in range(per) for k in ks if which[c::per]]
    t1 = time.time()
    if len(jobs) == 1: done = [do_frames(jobs[0])]
    else:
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
    print('done in %.0f s (the haze %.0f s, the frames %.0f s)' % (time.time() - t0, t_haze, time.time() - t1), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
