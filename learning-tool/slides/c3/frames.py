# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 3, "where the lines come from". Run by cslide.py (one folder up):

    python ..\\cslide.py c3               the whole slide          python ..\\cslide.py c3 --only 0,20,44    a first look

Nothing is placed by hand: the lines are those of lines.py (the middle body's line, and every other line found from
it by steps back through the 2D formula). What the slide says of them is measured here before a frame is drawn
(prepare): z*z + c lays every line of the steps 1 to LEVELS onto a line of the step before, to within FIT.

A line that is taken back is drawn on its way: each of its places z starts at z*z + c, the place of the line it
comes from, and moves straight to z. Two lines leave every line, one for each of the two bodies the formula lays
onto that line's body.

The four steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal from straight above
    1  the root comes in with its label; the line grows from the root to the middle, and on to the point opposite;
       the root's label goes and the line's label comes in
    2  that label goes; the two lines of the first step back leave the middle body's line and move to their bodies;
       the label at one of them
    3  the label goes; the lines of every further step back, one step after the other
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

S = C.words(HERE)
LEVELS = 9                           # steps back that are shown (lines.py goes this far)
EACH = 5                             # frames for each step back of step 3
PARTS = {
    0: (('still', 1),),
    1: (('root', 6), ('arm', 8), ('mirror', 8), ('label', 3)),
    2: (('go', 3), ('back', 16), ('label', 3)),
    3: (('go', 3), ('levels', EACH * (LEVELS - 1)), ('hold', 2)),
}
BOARD = C.Board(PARTS)
UP = W.PLATE / 2.0 + 0.002           # the lines lie just above the plate
FIT = 0.004                          # how far the formula may lay a place of a line from the line of the step before
ON_WAY = W.WALL                      # the colour of a line on its way
VERSION = 'c3 1'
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


def state(i):
    """what frame i shows: how strong the root's dot is, how far the arm and its mirror image have grown, how far
    the lines of each step back have come (back: {step back: 0..1}), the labels"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'root': 0.0, 'arm': 0.0, 'rest': 0.0, 'back': {}, 'labels': {}}
    if n == 0: return st
    st.update(root=1.0, arm=1.0, rest=1.0)
    if n == 1:
        if name == 'root': st.update(root=t, arm=0.0, rest=0.0); st['labels'] = {'root': t}
        elif name == 'arm': st.update(arm=C.ease(t), rest=0.0); st['labels'] = {'root': 1.0}
        elif name == 'mirror': st.update(rest=C.ease(t)); st['labels'] = {'root': max(0.0, 1.0 - j / 3.0)}
        else: st['labels'] = {'line': t}
    elif n == 2:
        if name == 'go': st['labels'] = {'line': 1.0 - t}
        else:
            st['back'] = {1: C.ease(t) if name == 'back' else 1.0}
            if name == 'label': st['labels'] = {'back': t}
    else:
        st['back'] = {1: 1.0}
        if name == 'go': st['labels'] = {'back': 1.0 - t}
        elif name == 'levels':
            lv = 2 + (j - 1) // EACH; f = ((j - 1) % EACH + 1) / float(EACH)
            for a in range(2, lv): st['back'][a] = 1.0
            st['back'][lv] = C.ease(f)
        else:
            for a in range(2, LEVELS + 1): st['back'][a] = 1.0
    return st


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
    if st['arm'] > 0: Sc.curve(img, part(D['arm'], st['arm']), UP, W.LINE, 2.6, 1.0, slack=W.PLATE)
    if st['rest'] > 0: Sc.curve(img, part(D['rest'], st['rest']), UP, W.LINE, 2.6, 1.0, slack=W.PLATE)
    if st['root'] > 0:
        Sc.dot(img, D['root'], UP, W.LINE, 4.2, st['root'], slack=W.PLATE)
        if st['arm'] >= 1: Sc.dot(img, D['mid'], UP, W.LINE, 3.4, 1.0, slack=W.PLATE)
        if st['rest'] >= 1: Sc.dot(img, D['rest'][-1], UP, W.LINE, 4.2, 1.0, slack=W.PLATE)
    if labels:
        for name, strong in st['labels'].items():
            Lb = label(k, name); B.label(img, Lb['frm'], Lb['to'], Lb['text'], Lb['side'], strong)
    return img


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
TEXT = {'root': S.LABEL_ROOT, 'line': S.LABEL_LINE, 'back': S.LABEL_BACK}


def _find(k):
    """every label's place, found once on the frame in which what it names is whole"""
    v, Sc, base = ground(k); D = data(k); out = {}

    def at(q): return v.ppts(np.array([q]), UP)[0]
    for name, step, where in (('root', 1, 'arm'), ('line', 1, 'mirror'), ('back', 2, 'back')):
        img = picture(k, state(BOARD.last_of(step, where)), labels=False)
        if name == 'root': anchors = [at(D['root'])]
        elif name == 'line': anchors = [at(D['rest'][int(f * (len(D['rest']) - 1))]) for f in (0.5, 0.35, 0.65)]
        else: anchors = [at(z[int(f * (len(z) - 1))]) for z, w in D['by'][1] for f in (0.5, 0.3, 0.7)]
        Lb = M.white_place(img, anchors, TEXT[name], gauge=False)
        if Lb is None: raise SystemExit('fractal %d: no white ground for the label %r' % (k, TEXT[name]))
        out[name] = {'text': Lb['text'], 'frm': list(Lb['frm']), 'to': list(Lb['to']), 'side': Lb['side']}
    return out


_labels = {}


def label(k, name):
    if k not in _labels:
        _labels[k] = C.kept_labels('c3', k, '%s|%s|%r|%r' % (VERSION, W._sig(k), sorted(TEXT.items()), sorted(PARTS.items())), lambda: _find(k))
    return _labels[k][name]


def prepare(k):
    """before the frames are drawn by several processes: the lines are measured against what the slide says of them,
    and the labels' places are found"""
    D = data(k)
    if D['fit'] > FIT: raise SystemExit('fractal %d: the formula lays a line %.4f beside the line of the step before (more than %.4f)' % (k, D['fit'], FIT))
    if D['counts'][0] != 1 or D['counts'][1] != 2: raise SystemExit('fractal %d: %d lines at the first step back, 2 expected' % (k, D['counts'][1]))
    print('   %s: lines by step back %s; the formula lays every one onto a line of the step before, to within %.4f' % (B.F[k]['name'], D['counts'], D['fit']), flush=True)
    [label(k, name) for name in TEXT]
