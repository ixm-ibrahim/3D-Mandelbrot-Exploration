# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 5, "where a bulb's lines come from". Run by cslide.py (one folder up):

    python ..\\cslide.py c3               the whole slide          python ..\\cslide.py c3 --only 0,20,44    a first look

Nothing is placed by hand: the spines are those of lines.py (the middle bulb's spine, and every other one found
from it by steps back through the 2D formula), and the arms are found here the same way. What the slide says of them
is measured before a frame is drawn (prepare):
  - z*z + c lays every spine of the steps 1 to LEVELS onto a spine of the step before, to within FIT;
  - the straight stretch from the middle bulb's root to its middle, taken back through the formula once round the
    bulbs of the cycle, comes back onto itself (it moves by less than SAME), bent by a hair (by less than NEAR), or
    wound round the middle (it moves by more and is longer after every round); where it settles, it settles on the
    line of lines.py to within SETTLED;
  - the middle bulb's arm lies on own.py's line u = 0 (the bulb's own coordinates, which across.py lays the line
    across by) to within ARM_FIT, and the lines to the 45 bulbs on own.py's lines of the angles 1/8, 3/8, 5/8, 7/8:
    where one round of the formula brings the middle back to itself (the Basilica, the Rabbit). Where it does not
    (Twisted), the arm lies to within ARM_FIT on the ways straight up the warmth from its two ends to the middle
    (lines.warm_way: how the spine was read from the bulb's shape; measured from NECK_OFF off the edge), and how
    far own.py's line lies from it is said.

THE ARM. One round of the formula (as many iterations as the cycle has bulbs) lays the middle bulb onto itself twice
over, and takes the middle to one point of it, v: the middle itself where the cycle's own point is the middle (the
Basilica, the Rabbit), a point beside it else (Twisted). A line from a point q of the edge to v, taken back once
round the cycle (lines.round_back: a step back for each bulb of the cycle), gives two lines that meet at the
middle, and their other ends are the two points of the edge that one round takes to q. So

    the line from the far end to v,     taken back once round the cycle, is the ARM (its ends: the roots of the 90 bulbs)
    the lines from the arm's ends to v, taken back the same way,         are the lines to the 45 bulbs

and the line from the root to v, taken back, is the spine itself. On the Basilica and the Rabbit the line from the
far end to v is the far half of the spine, and the lines from the arm's ends to v are the arm's two halves: nothing
but the formula. On Twisted the lines to v are read from the bulb's shape as its spine was: the ways straight up
the warmth when the bulb is warmed at v (lines.warm_way). The arm of every other bulb is the middle bulb's arm taken
back through the formula, step by step, as the spines are.

A line that is taken back is drawn on its way: each of its places z starts at z*z + c, the place of the line it
comes from, and moves straight to z. Two lines leave every line, one for each of the two bulbs the formula lays
onto that line's bulb. The stretch of step 2 and the lines of step 4 go the same way from bulb to bulb of the
cycle, until they are in the middle bulb again.

The seven steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal from straight above
    1  the root comes in with its label, then the middle with its label
    2  the labels go; the straight stretch grows from the root to the middle; it is taken back once round the cycle,
       and once more (the place it left stays faintly in sight); the label that says where it came back
    3  the label goes; where the stretch settles it becomes the line (else it goes, and the line of lines.py grows
       from the root to the middle); the line's mirror image through the middle grows; the line's label
    4  that label goes; the point v (a small dot) and the line from the far end to it; the line is taken back once
       round the cycle and comes into the middle bulb as the two halves of the arm (red); its label; then the lines
       from the arm's two ends to v are taken back the same way: the four lines to the 45 bulbs
    5  that label, the dot and the lines to the 45 bulbs go; the two spines of the first step back leave the middle
       bulb's spine and move to their bulbs, and the two arms of those bulbs leave the middle bulb's arm; the label
       at one of the spines
    6  the label goes; the spines and the arms of every further step back, one step after the other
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
    4: (('go', 3), ('from', 5), ('arm', 16), ('label', 3), ('more', 14)),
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
ARM_FIT = 0.008                      # how far a place of the arm (of a line to a 45 bulb) may lie from the line it is measured against
ARM_PTS = 60                         # places of each half of the arm
ARM_FINE = 480                       # ... and of the line it is taken back from, before the places are picked
ARM_STEP = 0.005                     # the arm of a bulb of a step back has its places about this far apart (units), and no fewer than ARM_LEAST
ARM_LEAST = 9
ARM_ON = 0.006                       # the arm of a bulb of a step back crosses that bulb's spine: its middle lies this near the spine
NECK_OFF = 0.02                      # a way straight up the warmth is not measured this near the edge: the bulb's neck there is thinner than the grid can tell
BACK_TO = 1e-4                       # one round of the formula brings the middle back to itself: to within this
GHOST = 0.32                         # how strong the place a stretch has left is drawn
ON_WAY = W.WALL                      # the colour of a line on its way
VERSION = 'c3 4'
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


def _picked(stages, n):
    """of the places of the lines of round_back, n that lie evenly apart along the lines it ends on (the same places
    of every line, so the formula still takes each to the same place of the line before)"""
    z = stages[-1][0]; d = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(z)))])
    idx = np.unique(np.searchsorted(d, np.linspace(0.0, d[-1], n)).clip(0, len(z) - 1)); idx[0] = 0; idx[-1] = len(z) - 1
    return [[ln[idx] for ln in st] for st in stages]


def cross(k):
    """the middle bulb's arm and what comes from it (see THE ARM in the head of this file), as the slide draws them
    -> None (the bulb has no 90 bulbs, or its arm is not found), or
    'to':    where one round of the formula takes the middle;  'back_to': is that the middle itself
    'arm':   the line from the far end to that place, taken back once round the cycle (lines.round_back: [[the line],
             [one step back], ..., [the two halves of the arm, each from the root of a 90 bulb to the middle]])
    'more':  the same for the lines from the arm's two ends to that place: two of them, each ending on two lines to 45 bulbs
    'by':    {step back: [(the places of a bulb's arm, where the formula lays each of them: on the arm of a bulb of the step before)]}
    'fit', 'fit_more': how far the arm and the lines to the 45 bulbs lie from what they are measured against (the
             head of this file says against what); 'own': how far own.py's line u = 0 lies from the arm"""
    if ('cross', k) in _kept: return _kept[('cross', k)]
    D = None
    try:
        G = W.geo(k); Ch = OW.chart(G, G['mid'])
        if Ch is not None: D = _cross(k, Ch)
    except Exception:
        if k != custom.K: raise              # a fractal of the reader's own whose arm is not found goes without it
    _kept[('cross', k)] = D; return D


def _cross(k, Ch):
    c = B.F[k]['c']; rot = B._rot(k); cyc = L.cycle(c); p = cyc['p']; T = L.lines(k); v = L._f_times(0j, c, p); back_to = abs(v) < BACK_TO
    z0 = next(np.asarray(ln['z'], complex) for ln in T['lines'] if int(ln['level']) == 0); r = complex(T['roots'][0])
    if abs(z0[-1] - r) < abs(z0[0] - r): z0 = z0[::-1]                               # from the root through the middle to the far end
    far = z0[int(np.argmin(np.abs(z0))):][::-1]                                      # the far half of the spine, from the far end to the middle:
    far = np.concatenate([far[((far * np.conj(far[0])).real > 0) & (np.abs(far) > ARM_STEP)], [0j]])       # its last place is the middle itself, and none lies past it
    lam = L.resample(far if back_to else L.warm_way(c, far[0], v), ARM_FINE)
    arm = _picked(L.round_back(c, cyc, lam), ARM_PTS); halves = arm[-1]
    more = [_picked(L.round_back(c, cyc, L.resample(h if back_to else L.warm_way(c, h[0], v), ARM_FINE)), ARM_PTS) for h in halves]
    rho = np.linspace(0.0, 1.0, 200); own = [OW.arm(Ch, side, rho) / rot for side in (1, -1)]
    D = {'to': v * rot, 'back_to': back_to, 'own': max(min(_far(o, h) for h in halves) for o in own)}
    if back_to:
        own45 = [OW.place(Ch, rho, np.full(len(rho), t)) / rot for t in (0.125, 0.375, 0.625, 0.875)]
        D['fit'] = max(min(_far(h, o) for o in own) for h in halves); D['fit_more'] = max(min(_far(z, o) for o in own45) for st in more for z in st[-1])
    elif k != custom.K:
        def beside(z): return _far(z[np.abs(z - z[0]) > NECK_OFF], L.warm_way(c, z[0], 0j))     # (not in the neck at its end, which is thinner than the grid can tell)
        D['fit'] = max(beside(h) for h in halves); D['fit_more'] = max(beside(z) for st in more for z in st[-1])
    else: D['fit'] = D['fit_more'] = 0.0
    # every other bulb's arm: the middle bulb's, taken back step by step. An arm crosses its bulb's spine at the bulb's
    # middle; the bulb whose spine lines.py did not keep (too short) gets no arm, and the arm of the bulb that holds c
    # is not taken back (the formula lays the middle bulb onto that bulb, and the middle bulb has its arm)
    spines = {}
    for ln in T['lines']: spines.setdefault(int(ln['level']), []).append((np.asarray(ln['z'], complex), int(ln['body'])))
    whole = np.concatenate([halves[0], halves[1][::-1][1:]]); front = [(whole, len(halves[0]) - 1, 0)]; by = {}
    for lv in range(1, LEVELS + 1):
        nxt = []
        for a, mid, bd in front:
            if bd == 1 % p: continue
            w = L.back(a, c)
            for z in (w, -w):
                near = min(((float(np.abs(sp - z[mid]).min()), b2) for sp, b2 in spines.get(lv, [])), default=(9.0, -1))
                if near[0] > ARM_ON: continue
                n1 = max(ARM_LEAST // 2 + 1, min(mid + 1, int(round(L.length(z[:mid + 1]) / ARM_STEP)) + 1))
                n2 = max(ARM_LEAST // 2 + 1, min(len(z) - mid, int(round(L.length(z[mid:]) / ARM_STEP)) + 1))
                i1 = np.unique(np.round(np.linspace(0, mid, n1)).astype(int)); i2 = np.unique(np.round(np.linspace(mid, len(z) - 1, n2)).astype(int))
                zz = np.concatenate([z[i1], z[i2][1:]]); nxt.append((zz, len(i1) - 1, near[1]))
        by[lv] = [(zz * rot, (zz * zz + c) * rot) for zz, mid, bd in nxt]; front = nxt
    D['by'] = by; D['counts'] = [1] + [len(by[lv]) for lv in range(1, LEVELS + 1)]
    D['arm'] = [[ln * rot for ln in st] for st in arm]; D['more'] = [[[ln * rot for ln in st] for st in m] for m in more]
    return D


def hop(stages, t):
    """the lines of round_back on their way, the share t of the round done -> the lines as they are drawn then: each
    step back in its turn, every place moving straight from where the formula takes it to where it is (the last
    step: two lines from one)"""
    n = len(stages) - 1; x = min(max(t, 0.0), 1.0) * n
    if x >= n: return stages[-1]
    h = int(x); f = C.ease(x - h); frm = stages[h][0]
    return [frm + (to - frm) * f for to in stages[h + 1]]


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
    lines of each step back have come (back: {step back: 0..1}); step 4: the place one round takes the middle to
    ('to': how strong its dot is), the line from the far end to it ('src': how far grown), the bulb's arm ('cross':
    the share of the round back done), the lines to the 45 bulbs ('more': the share of their round back done,
    'more_strong'); the labels"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'root': 0.0, 'mid': 0.0, 'try': None, 'arm': 0.0, 'arm_strong': 1.0, 'rest': 0.0, 'back': {}, 'to': 0.0, 'src': 0.0, 'cross': 0.0, 'more': 0.0, 'more_strong': 1.0, 'labels': {}}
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
        st.update(to=1.0)
        if name == 'go': st.update(to=t); st['labels'] = {'line': 1.0 - t}
        elif name == 'from': st.update(src=C.ease(t))
        elif name == 'arm': st.update(src=1.0, cross=t)
        else:
            st.update(cross=1.0, more=t if name == 'more' else 0.0); st['labels'] = {'cross': t if name == 'label' else 1.0}
    elif n == 5:
        st.update(cross=1.0)
        if name == 'go': st.update(to=1.0 - t, more=1.0, more_strong=1.0 - t); st['labels'] = {'cross': 1.0 - t}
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
    X = cross(k) if (st['to'] > 0 or st['cross'] > 0 or st['back']) else None
    if X is not None:
        for lv in sorted(st['back']):                                  # the arms of the bulbs of each step back, as their spines
            f = st['back'][lv]; wide = 2.0 if lv <= 2 else (1.6 if lv <= 4 else 1.2)
            for z, w in X['by'].get(lv, ()):
                if f >= 1: Sc.curve(img, z, UP, skin.RED, wide, 1.0, slack=W.PLATE)
                elif f > 0: Sc.curve(img, w + (z - w) * f, UP, ON_WAY, wide, 1.0, slack=W.PLATE)
        src = X['arm'][0][0]
        if st['cross'] >= 1:
            for z in X['arm'][-1]: Sc.curve(img, z, UP, skin.RED, 2.6, 1.0, slack=W.PLATE)
        elif st['cross'] > 0:
            Sc.curve(img, src, UP, ON_WAY, 2.0, GHOST, slack=W.PLATE)
            for z in hop(X['arm'], st['cross']): Sc.curve(img, z, UP, ON_WAY, 2.6, 1.0, slack=W.PLATE)
        elif st['src'] > 0: Sc.curve(img, part(src, st['src']), UP, ON_WAY, 2.6, 1.0, slack=W.PLATE)
        if st['more'] > 0 and st['more_strong'] > 0:
            for stages in X['more']:
                for z in hop(stages, st['more']): Sc.curve(img, z, UP, skin.RED if st['more'] >= 1 else ON_WAY, 1.6, st['more_strong'], slack=W.PLATE)
        if st['to'] > 0 and not X['back_to']: Sc.dot(img, X['to'], UP, ON_WAY, 3.0, st['to'], slack=W.PLATE)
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
            'line': S.LABEL_SHAPE if kind == 'else' else S.LABEL_LINE, 'cross': S.LABEL_ARM, 'back': S.LABEL_BACK}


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
        elif name == 'cross': X = cross(k); anchors = [at(D['mid'])] if X is None else [at(X['arm'][-1][i][int(f * (len(X['arm'][-1][i]) - 1))]) for i, f in ((0, 0.4), (1, 0.4), (0, 0.2))]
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
    if X is not None and k != custom.K:
        if max(X['fit'], X['fit_more']) > ARM_FIT:
            raise SystemExit('fractal %d: the arm lies %.4f, a line to a 45 bulb %.4f beside the line it is measured against (more than %.4f)' % (k, X['fit'], X['fit_more'], ARM_FIT))
        if X['back_to']:
            print('   %s: the far half of the spine, taken back once round the cycle, is the arm: within %.4f of the line u = 0 of own.py; the arm taken back, the lines to the 45 bulbs: within %.4f of own.py\'s'
                  % (B.F[k]['name'], X['fit'], X['fit_more']), flush=True)
        else:
            print('   %s: the way from the far end to where a round takes the middle, taken back once round the cycle, is the arm: within %.4f of the ways straight up the warmth from its ends to the middle '
                  '(the lines to the 45 bulbs: %.4f); the line u = 0 of own.py lies up to %.4f beside it' % (B.F[k]['name'], X['fit'], X['fit_more'], X['own']), flush=True)
        print('   %s: arms by step back %s' % (B.F[k]['name'], X['counts']), flush=True)
    [label(k, name) for name in texts(k)]
