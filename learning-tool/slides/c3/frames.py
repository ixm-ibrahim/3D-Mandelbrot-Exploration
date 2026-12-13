# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 4, "where a bulb's lines come from". Run by cslide.py (one folder up):

    python ..\\cslide.py c3               the whole slide          python ..\\cslide.py c3 --only 0,20,44    a first look

Nothing is placed by hand: the own lines are those of lines.py (the middle bulb's own line, and every other one
found from it by steps back through the 2D formula). What the slide says of them is measured here before a frame is
drawn (prepare):
  - z*z + c lays every line of the steps 1 to LEVELS onto a line of the step before, to within FIT;
  - the straight stretch from the middle bulb's root to its middle, taken back through the formula once round the
    bulbs of the cycle, comes back onto itself (it moves by less than SAME), bent by a hair (by less than NEAR), or
    wound round the middle (it moves by more and is longer after every round); where it settles, it settles on the
    line of lines.py to within SETTLED;
  - the middle bulb's arm (own.py: the line u = 0 of the bulb's own coordinates, from the root of the one 90 bulb
    through the middle to the root of the other), taken through the formula once round the cycle, lies on the far
    half of the spine to within ARM_FIT, and the lines to the 45 bulbs (the own angles 1/8, 3/8, 5/8, 7/8) on the
    arm: one round of the formula squares the bulb's own coordinate, so it doubles those angles. Not where the
    stretch winds round the middle (Twisted: the formula does not square the own coordinate there); the arm and
    the lines to the 45 bulbs are then read from the bulb's shape, as own.py has them.

A line that is taken back is drawn on its way: each of its places z starts at z*z + c, the place of the line it
comes from, and moves straight to z. Two lines leave every line, one for each of the two bulbs the formula lays
onto that line's bulb. The stretch of step 2 goes the same way, from bulb to bulb of the cycle, until it is in the
middle bulb again.

The seven steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal from straight above
    1  the root comes in with its label, then the middle with its label
    2  the labels go; the straight stretch grows from the root to the middle; it is taken back once round the cycle,
       and once more (the place it left stays faintly in sight); the label that says where it came back
    3  the label goes; where the stretch settles it becomes the line (else it goes, and the line of lines.py grows
       from the root to the middle); the line's mirror image through the middle grows; the line's label
    4  that label goes; the arm (red): each of its places starts where one round of the formula lays it, on the far
       half of the spine, and moves straight to where it is (where the stretch winds round the middle the arm
       grows from the middle instead); its label; then the four lines to the 45 bulbs leave the arm the same way
    5  that label and the lines to the 45 bulbs go; the two lines of the first step back leave the middle bulb's
       line and move to their bulbs, and the two arms of those bulbs leave the middle bulb's arm; the label at one
       of the lines
    6  the label goes; the lines of every further step back, one step after the other
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import more as M
import lines as L
import wish as W
import cslide as C
import custom
import skin
import own as OW

S = C.words(HERE)
LEVELS = 9                           # steps back that are shown (lines.py goes this far)
EACH = 5                             # frames for each step back of step 3
ROUNDS = 2                           # how often the stretch of step 2 is taken back round the cycle in the pictures
PARTS = {
    0: (('still', 1),),
    1: (('root', 6), ('mid', 6)),
    2: (('go', 3), ('stretch', 6), ('round', 14), ('again', 10), ('label', 3)),
    3: (('go', 3), ('settle', 8), ('mirror', 8), ('label', 3)),
    4: (('go', 3), ('arm', 12), ('label', 3), ('more', 10)),
    5: (('go', 3), ('back', 16), ('label', 3)),
    6: (('go', 3), ('levels', EACH * (LEVELS - 1)), ('hold', 2)),
}
BOARD = C.Board(PARTS)
UP = W.PLATE / 2.0 + 0.002           # the lines lie just above the plate
FIT = 0.004                          # how far the formula may lay a place of a line from the line of the step before
SAME = 1e-6                          # a stretch that moves by less than this in a round has come back onto itself
NEAR = 0.01                          # one that moves by less than this has come back bent by a hair
SETTLED = 0.004                      # where the stretch settles, it lies this near the line of lines.py after SETTLE_ROUNDS rounds
SETTLE_ROUNDS = 8
ARM_FIT = 0.008                      # how far one round of the formula may lay a place of the arm from the far half of the spine (and of a line to a 45 bulb from the arm)
ARM_PTS = 60                         # places of each half of the arm
GHOST = 0.32                         # how strong the place a stretch has left is drawn
ON_WAY = W.WALL                      # the colour of a line on its way
VERSION = 'c3 3'
_kept = {}


def data(k):
    """the lines of fractal k as the slide draws them: 'c'; 'root', 'mid' (places of the plate as it is drawn);
    'arm' and 'rest' (the middle body's line from the root to the middle, and from the middle on); 'by' {step back:
    [(the places of the line, where each of them comes from)]}; 'fit' (the farthest the formula lays a place of a
    line from the line of the step before)"""
    if k in _kept: return _kept[k]
    T = L.lines(k); c = B.F[k]['c']; rot = B._rot(k); by = {}; worst = 0.0
    for ln in T['lines']: by.setdefault(int(ln['level']), []).append(np.asarray(ln['z'], complex))
    z0 = by[0][0]; root = complex(T['roots'][0])
    if abs(z0[-1] - root) < abs(z0[0] - root): z0 = z0[::-1]
    mid = int(np.argmin(np.abs(z0)))                                         # the line passes through 0, the middle of the body
    out = {}
    for lv in range(1, LEVELS + 1):
        before = np.concatenate(by.get(lv - 1, [np.zeros(0, complex)])); rows = []
        for z in by.get(lv, []):
            w = z * z + c
            if len(before):
                d = np.abs(w[:, None] - before[None, :]).min(axis=1); worst = max(worst, float(d.max()))
            rows.append((z * rot, w * rot))
        out[lv] = rows
    D = {'c': c, 'root': root * rot, 'mid': complex(z0[mid]) * rot, 'arm': z0[:mid + 1] * rot, 'rest': z0[mid:] * rot, 'by': out, 'fit': worst,
         'counts': [len(by.get(lv, [])) for lv in range(LEVELS + 1)]}
    _kept[k] = D; return D


def cross(k):
    """the middle bulb's arm and what comes from it, as the slide draws them -> None (the bulb has no 90 bulbs), or
    'arm': [(the places of one half, from the middle to the root of a 90 bulb; where one round of the formula lays
    each of them)], two of them; 'more': the same for the four lines to the 45 bulbs; 'back': [(the places of the
    arm of a bulb of the first step back; where the formula lays each of them: on the middle bulb's arm)], two;
    'fit', 'fit_more': the farthest one round lays a place of the arm from the far half of the spine of lines.py,
    and a place of a line to a 45 bulb from the arm"""
    if ('cross', k) in _kept: return _kept[('cross', k)]
    G = W.geo(k); Ch = OW.chart(G, G['mid']); D = None
    if Ch is not None:
        c = B.F[k]['c']; rot = B._rot(k); p = L.cycle(c)['p']; rho = np.linspace(0.0, 1.0, ARM_PTS)

        def round_of(z):
            q = np.asarray(z, complex) / rot
            for _ in range(p): q = q * q + c
            return q * rot
        arm = [OW.arm(Ch, side, rho) for side in (1, -1)]; more = [OW.place(Ch, rho, np.full(ARM_PTS, t)) for t in (0.125, 0.375, 0.625, 0.875)]
        whole = np.concatenate([arm[1][::-1], arm[0][1:]]) / rot; back = []            # from the root of the one 90 bulb through the middle to the other
        for sign in (1.0, -1.0):
            z = np.sqrt(whole - c) * sign
            for i in range(1, len(z)):                                                 # the same root of the two all along the line
                if abs(z[i] + z[i - 1]) < abs(z[i] - z[i - 1]): z[i] = -z[i]
            back.append((z * rot, whole * rot))
        D = {'arm': [(z, round_of(z)) for z in arm], 'more': [(z, round_of(z)) for z in more], 'back': back}
        D['fit'] = max(_far(w, data(k)['rest']) for z, w in D['arm']); D['fit_more'] = max(_far(w, np.concatenate(arm)) for z, w in D['more'])
    _kept[('cross', k)] = D; return D


def _far(a, b):
    """the farthest a place of the curve a lies from the curve b"""
    return float(np.abs(np.asarray(a)[:, None] - np.asarray(b)[None, :]).min(axis=1).max())


def stretch(k):
    """the first try of step 2, for fractal k: the straight stretch from the middle bulb's root to its middle, taken
    back through the formula round the bulbs of the cycle, as lines.formula_arm does it. ->
    'rounds': [the stretch in the middle bulb before any round, after one, after two, ...] (SETTLE_ROUNDS + 1 of them);
    'hops':   for each of the first ROUNDS rounds, [(the stretch where it leaves, the same places where they come to)]:
              from the middle bulb to the bulb the formula lays onto it, and on, until it is in the middle bulb again;
    'moves':  how far each round moves the stretch;  'long': how long it is after each;  'kind': 'same', 'near' or 'else' (see SAME and NEAR);
    'off':    how far the stretch lies from the line of lines.py after the last round.   (All places as they are drawn.)"""
    if ('stretch', k) in _kept: return _kept[('stretch', k)]
    c = B.F[k]['c']; rot = B._rot(k); cyc = L.cycle(c); r = L.root(c, cyc); p = cyc['p']; m = cyc['m']; roots = [r]
    for j in range(1, p): roots.append(L._f(roots[-1], c))
    arms = [np.linspace(roots[j], m[j], L.PTS) for j in range(p)]; rounds = [arms[0]]; hops = []
    for rnd in range(SETTLE_ROUNDS):
        # a round is p steps back, one for each bulb of the cycle. All p stretches are taken back at each step (as
        # lines.formula_arm does), and the one that began in the middle bulb is followed: it is in the bulb before, then
        # in the one before that, and after p steps in the middle bulb again.
        row = []
        for step in range(p):
            new = []; raw = []
            for j in range(p):
                w = L.back(arms[(j + 1) % p], c, roots[j], 0); raw.append(w)
                new.append(L.resample(np.concatenate([w[:-3], [m[j]]]), L.PTS))
            at = (p - 1 - step) % p                                    # the bulb the followed stretch has come to
            row.append((arms[(at + 1) % p] * rot, raw[at] * rot))
            arms = new
        rounds.append(arms[0])
        if rnd < ROUNDS: hops.append(row)
    z0 = None
    for ln in L.lines(k)['lines']:
        if int(ln['level']) == 0: z0 = np.asarray(ln['z'], complex)
    moves = [_far(rounds[i + 1], rounds[i]) for i in range(len(rounds) - 1)]
    kind = 'same' if max(moves[:ROUNDS]) < SAME else ('near' if max(moves[:ROUNDS]) < NEAR else 'else')
    D = {'rounds': [a * rot for a in rounds], 'hops': hops, 'moves': moves, 'long': [L.length(a) for a in rounds], 'kind': kind, 'off': _far(rounds[-1], z0), 'p': p}
    _kept[('stretch', k)] = D; return D


def state(i):
    """what frame i shows: how strong the root's and the middle's dots are; the stretch of step 2 ('try': None, or
    (which round, how far through it 0..1, how far grown, how strong)); how far the arm and its mirror image have
    grown and how strong the arm is (here the arm is the spine's half from the root to the middle); how far the
    lines of each step back have come (back: {step back: 0..1}); the bulb's arm of step 4 ('cross': how far it has
    come), the lines to the 45 bulbs ('more': how far they have come, 'more_strong'); the labels"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'root': 0.0, 'mid': 0.0, 'try': None, 'arm': 0.0, 'arm_strong': 1.0, 'rest': 0.0, 'back': {}, 'cross': 0.0, 'more': 0.0, 'more_strong': 1.0, 'labels': {}}
    if n == 0: return st
    st.update(root=1.0, mid=1.0)
    if n == 1:
        if name == 'root': st.update(root=t, mid=0.0); st['labels'] = {'root': t}
        else: st.update(mid=t); st['labels'] = {'root': 1.0, 'middle': t}
        return st
    if n == 2:
        if name == 'go': st['labels'] = {'root': 1.0 - t, 'middle': 1.0 - t}
        elif name == 'stretch': st['try'] = (0, 0.0, C.ease(t), 1.0)
        elif name == 'round': st['try'] = (0, t, 1.0, 1.0)
        elif name == 'again': st['try'] = (1, t, 1.0, 1.0)
        else: st['try'] = (ROUNDS - 1, 1.0, 1.0, 1.0); st['labels'] = {'try': t}
        return st
    if n == 3 and name in ('go', 'settle'):
        # the stretch as the second round left it; where it settles it becomes the line, else it goes and the line grows
        if name == 'go': st['try'] = (ROUNDS - 1, 1.0, 1.0, 1.0); st['labels'] = {'try': 1.0 - t}
        else: st['try'] = (ROUNDS - 1, 1.0, 1.0, max(0.0, 1.0 - 2.0 * t)); st.update(arm=C.ease(t), arm_strong=min(1.0, 2.0 * t))
        return st
    st.update(arm=1.0, rest=1.0)
    if n == 3:
        if name == 'mirror': st.update(rest=C.ease(t))
        else: st['labels'] = {'line': t}
    elif n == 4:
        if name == 'go': st['labels'] = {'line': 1.0 - t}
        elif name == 'arm': st.update(cross=C.ease(t))
        else:
            st.update(cross=1.0, more=C.ease(t) if name == 'more' else 0.0); st['labels'] = {'cross': t if name == 'label' else 1.0}
    elif n == 5:
        st.update(cross=1.0)
        if name == 'go': st.update(more=1.0, more_strong=1.0 - t); st['labels'] = {'cross': 1.0 - t}
        else:
            st['back'] = {1: C.ease(t) if name == 'back' else 1.0}
            if name == 'label': st['labels'] = {'back': t}
    else:
        st.update(cross=1.0); st['back'] = {1: 1.0}
        if name == 'go': st['labels'] = {'back': 1.0 - t}
        elif name == 'levels':
            lv = 2 + (j - 1) // EACH; f = ((j - 1) % EACH + 1) / float(EACH)
            for a in range(2, lv): st['back'][a] = 1.0
            st['back'][lv] = C.ease(f)
        else:
            for a in range(2, LEVELS + 1): st['back'][a] = 1.0
    return st


def on_way(k, rnd, t):
    """the stretch of step 2 in round rnd (from 0), the share t of the round done: -> (its places, the places it left)"""
    T = stretch(k); row = T['hops'][rnd]; x = min(max(t, 0.0), 1.0) * len(row)
    if t >= 1.0: return T['rounds'][rnd + 1], T['rounds'][rnd]         # the round is done: the stretch with its far end on the middle again
    h = min(len(row) - 1, int(x)); f = C.ease(x - h); frm, to = row[h]
    return frm + (to - frm) * f, T['rounds'][rnd]


_scene = {}


def ground(k):
    """the flat fractal from straight above, drawn once for each process: (the view, the scene, the picture)"""
    if k not in _scene:
        v = W.View(k, 90.0); Sc = W.Scene(k, v); Sc.flat(0.0); img = B.frame(); img.alpha_composite(Sc.image()); _scene[k] = (v, Sc, img)
    return _scene[k]


def part(z, f):
    """the first share f of the places z (at least two of them)"""
    return z[:max(2, int(round(1 + f * (len(z) - 1))))]


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    D = data(k)
    if W.REC is not None: v = W.View(k, 90.0); Sc = W.Scene(k, v); Sc.flat(0.0); img = B.frame()      # the shapes are recorded for the 3D view: nothing is drawn
    else: v, Sc, base = ground(k); img = base.copy()
    for lv in sorted(st['back']):
        f = st['back'][lv]; wide = 2.2 if lv <= 2 else (1.8 if lv <= 4 else 1.4)
        for z, w in D['by'][lv]:
            if f >= 1: Sc.curve(img, z, UP, W.LINE, wide, 1.0, slack=W.PLATE)
            elif f > 0: Sc.curve(img, w + (z - w) * f, UP, ON_WAY, wide, 1.0, slack=W.PLATE)
    if st['try'] is not None and st['try'][3] > 0:
        rnd, t, grown, strong = st['try']; z, left = on_way(k, rnd, t)
        if t > 0: Sc.curve(img, left, UP, ON_WAY, 2.0, GHOST * strong, slack=W.PLATE)
        Sc.curve(img, part(z, grown), UP, ON_WAY, 2.6, strong, slack=W.PLATE)
    if st['arm'] > 0:
        settles = stretch(k)['kind'] != 'else'                         # where the stretch settles it is the line already: it only changes its colour
        Sc.curve(img, D['arm'] if settles else part(D['arm'], st['arm']), UP, W.LINE, 2.6, st['arm_strong'] if settles else 1.0, slack=W.PLATE)
    if st['rest'] > 0: Sc.curve(img, part(D['rest'], st['rest']), UP, W.LINE, 2.6, 1.0, slack=W.PLATE)
    X = cross(k) if st['cross'] > 0 else None
    if X is not None:
        wound = stretch(k)['kind'] == 'else'                           # where the stretch winds round the middle the formula does not lay the arm onto the spine: it grows from the middle
        for name, f, wide, strong in (('more', st['more'], 1.6, st['more_strong']), ('arm', st['cross'], 2.6, 1.0)):
            for z, w in X[name] if f > 0 and strong > 0 else ():
                if f >= 1: Sc.curve(img, z, UP, skin.RED, wide, strong, slack=W.PLATE)
                elif wound: Sc.curve(img, part(z, f), UP, skin.RED, wide, strong, slack=W.PLATE)
                else: Sc.curve(img, w + (z - w) * f, UP, ON_WAY, wide, strong, slack=W.PLATE)
        f = st['back'].get(1, 0.0)
        for z, w in X['back'] if f > 0 else ():
            if f >= 1: Sc.curve(img, z, UP, skin.RED, 2.2, 1.0, slack=W.PLATE)
            else: Sc.curve(img, w + (z - w) * f, UP, ON_WAY, 2.2, 1.0, slack=W.PLATE)
    if st['root'] > 0: Sc.dot(img, D['root'], UP, W.LINE, 4.2, st['root'], slack=W.PLATE)
    if st['mid'] > 0: Sc.dot(img, D['mid'], UP, W.LINE, 3.4, st['mid'], slack=W.PLATE)
    if st['rest'] >= 1: Sc.dot(img, D['rest'][-1], UP, W.LINE, 4.2, 1.0, slack=W.PLATE)
    if labels:
        for name, strong in st['labels'].items():
            Lb = label(k, name); B.label(img, Lb['frm'], Lb['to'], Lb['text'], Lb['side'], strong)
    return img


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
def texts(k):
    """the words of fractal k's labels: what the label of step 2 and of step 3 says is decided by what is measured"""
    kind = stretch(k)['kind']
    return {'root': S.LABEL_ROOT, 'middle': S.LABEL_MIDDLE, 'try': {'same': S.LABEL_SAME, 'near': S.LABEL_NEAR, 'else': S.LABEL_ELSE}[kind],
            'line': S.LABEL_SHAPE if kind == 'else' else S.LABEL_LINE, 'cross': S.LABEL_ARM_SHAPE if kind == 'else' else S.LABEL_ARM, 'back': S.LABEL_BACK}


def _find(k):
    """every label's place, found once on the frame in which what it names is whole"""
    v, Sc, base = ground(k); D = data(k); out = {}; TEXT = texts(k)

    def at(q): return v.ppts(np.array([q]), UP)[0]

    def box(Lb): return {'text': Lb['text'], 'frm': list(Lb['frm']), 'to': list(Lb['to']), 'side': Lb['side']}
    for name, step, where in (('root', 1, 'mid'), ('middle', 1, 'mid'), ('try', 2, 'again'), ('line', 3, 'mirror'), ('cross', 4, 'more'), ('back', 5, 'back')):
        img = picture(k, state(BOARD.last_of(step, where)), labels=False); taken = ()
        if name == 'root': anchors = [at(D['root'])]
        elif name == 'middle': anchors = [at(D['mid'])]; taken = (out['root'],)        # the two labels of step 1 stand together
        elif name == 'try': z = stretch(k)['rounds'][ROUNDS]; anchors = [at(z[int(f * (len(z) - 1))]) for f in (0.5, 0.35, 0.65)]
        elif name == 'line': anchors = [at(D['rest'][int(f * (len(D['rest']) - 1))]) for f in (0.5, 0.35, 0.65)]
        elif name == 'cross': X = cross(k); anchors = [at(D['mid'])] if X is None else [at(X['arm'][i][0][int(f * (ARM_PTS - 1))]) for i, f in ((0, 0.6), (1, 0.6), (0, 0.8))]
        else: anchors = [at(z[int(f * (len(z) - 1))]) for z, w in D['by'][1] for f in (0.5, 0.3, 0.7)]
        Lb = custom.label(k, M.white_place(img, anchors, TEXT[name], taken=taken, gauge=False), anchors, TEXT[name])
        out[name] = box(Lb)
    return out


_labels = {}


def label(k, name):
    if k not in _labels:
        _labels[k] = C.kept_labels('c3', k, '%s|%s|%r|%r' % (VERSION, W._sig(k), sorted(texts(k).items()), sorted(PARTS.items())), lambda: _find(k))
    return _labels[k][name]


def prepare(k):
    """before the frames are drawn by several processes: the lines are measured against what the slide says of them,
    and the labels' places are found"""
    D = data(k)
    if D['fit'] > FIT: raise SystemExit('fractal %d: the formula lays a line %.4f beside the line of the step before (more than %.4f)' % (k, D['fit'], FIT))
    if D['counts'][0] != 1 or D['counts'][1] != 2: raise SystemExit('fractal %d: %d lines at the first step back, 2 expected' % (k, D['counts'][1]))
    print('   %s: lines by step back %s; the formula lays every one onto a line of the step before, to within %.4f' % (B.F[k]['name'], D['counts'], D['fit']), flush=True)
    T = stretch(k)
    if T['kind'] != 'else' and T['off'] > SETTLED:
        raise SystemExit('fractal %d: the stretch settles %.4f beside the line of lines.py (more than %.4f)' % (k, T['off'], SETTLED))
    if T['kind'] == 'else' and not all(b > a for a, b in zip(T['long'], T['long'][1:])):
        raise SystemExit('fractal %d: the stretch is not longer after every round (%s), so "wound round the middle, more with every round" is not what happens'
                         % (k, ', '.join('%.3f' % x for x in T['long'])))
    print('   %s: the straight stretch, taken back round the %d bulbs of the cycle, moves by %s; "%s"; after %d rounds %.4f beside the line of lines.py'
          % (B.F[k]['name'], T['p'], ', '.join('%.4f' % mv for mv in T['moves'][:4]), texts(k)['try'], SETTLE_ROUNDS, T['off']), flush=True)
    X = cross(k)
    if X is not None and T['kind'] != 'else':
        if max(X['fit'], X['fit_more']) > ARM_FIT:
            raise SystemExit('fractal %d: one round of the formula lays the arm %.4f beside the far half of the spine, a line to a 45 bulb %.4f beside the arm (more than %.4f)' % (k, X['fit'], X['fit_more'], ARM_FIT))
        print('   %s: one round of the formula lays the arm onto the far half of the spine to within %.4f, the lines to the 45 bulbs onto the arm to within %.4f' % (B.F[k]['name'], X['fit'], X['fit_more']), flush=True)
    [label(k, name) for name in texts(k)]
