# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 1, "a second copy, upright". Run by cslide.py (one folder up):

    python ..\\cslide.py c1               the whole slide          python ..\\cslide.py c1 --only 0,9,31    a first look

Every frame is placed by hand with wish.py: nothing here follows a rule of squaring. What the bodies swell into is
part B's shape (over each place as high as the place is far from the edge): shapes of that kind only touch where a
copy stands on a body, they do not run into each other.

The five steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal from straight above
    1  the lines of the bodies of the spine come in (the bodies that follow one another end to end from the middle
       one), with a dot at each end of a line; then the label at the middle body's line
    2  the label goes while the eye comes down to 38 degrees, slow at both ends; then the upright surfaces grow from
       the lines, upward and downward, and the label at the middle body's surface comes in
    3  that label goes; of every body of the spine a second copy, with all that hangs on its sides, rotates up about
       the body's line until it stands in the surface; then its label
    4  the surfaces, the lines and the label go; the flat fractal and the upright copy swell together; then the label
       at the bulb on top of the middle body
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import more as M
import wish as W
import cslide as C
import custom

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('lines', 7), ('label', 3)),
    2: (('eye', 14), ('surfaces', 10), ('label', 3)),
    3: (('rotate', 22), ('label', 3)),
    4: (('go', 4), ('swell', 16), ('label', 3)),
}
BOARD = C.Board(PARTS)
EYE_TOP, EYE_LOW = 90.0, float(W.EYE)
SURFACE_LEAST = 0.1                  # bodies of the spine with a line shorter than this get no surface drawn (their copies stand up all the same)
POINTED = 1.0                        # what the solids swell into (wish.Scene.swell_to): 1 part B's shape, 0 the rounded bodies made by hand
VERSION = 'c1 labels 5'


def state(i):
    """what frame i shows: the eye's height, how far the copy is rotated up (None: no copy), how swollen everything
    is, how strong the lines, the dots, the surfaces are drawn and how far those have grown, and the labels"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'el': EYE_LOW, 'turn': None, 'a': 0.0, 'lines': 0.0, 'dots': 0.0, 'walls': 0.0, 'grown': 1.0, 'labels': {}}
    if n == 0: st.update(el=EYE_TOP)
    elif n == 1:
        st.update(el=EYE_TOP, lines=1.0 if name == 'label' else t, dots=1.0 if name == 'label' else t)
        if name == 'label': st['labels'] = {'line': t, 'root': t, 'far': t}
    elif n == 2:
        st.update(lines=1.0, dots=1.0)
        if name == 'eye':
            st.update(el=EYE_TOP + (EYE_LOW - EYE_TOP) * C.ease(t)); st['labels'] = {name_: max(0.0, 1.0 - j / 3.0) for name_ in ('line', 'root', 'far')}
        else:
            st.update(walls=1.0, grown=C.ease(t) if name == 'surfaces' else 1.0)
            if name == 'label': st['labels'] = {'surface': t}
    elif n == 3:
        st.update(lines=1.0, walls=1.0, turn=C.ease(t) if name == 'rotate' else 1.0, dots=max(0.0, 1.0 - j / 3.0) if name == 'rotate' else 0.0)
        if name == 'rotate': st['labels'] = {'surface': max(0.0, 1.0 - j / 3.0)}
        else: st['labels'] = {'copy': t}
    else:
        st.update(turn=1.0)
        if name == 'go': st.update(lines=1.0 - t, walls=1.0 - t); st['labels'] = {'copy': 1.0 - t}
        else:
            st.update(a=C.ease(t) if name == 'swell' else 1.0)
            if name == 'label': st['labels'] = {'bulb': t}
    return st


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    v = W.View(k, st['el']); Sc = W.Scene(k, v); Sc.swell_to(POINTED); G = Sc.G; Sc.flat(st['a'])
    if st['turn'] is not None and st['turn'] > 0:
        for b in W.spine(G): Sc.copy((b,), st['turn'], st['a'])
    img = B.frame(); img.alpha_composite(Sc.image()); walls = W.surfaces(G, SURFACE_LEAST)
    if st['walls'] > 0:
        for zz, reach, ids in walls: Sc.wall_on(img, zz, -reach, reach, st['walls'], st['grown'])
    if st['lines'] > 0 or st['dots'] > 0:
        for zz, reach, ids in walls:
            Sc.curve(img, zz, W.PLATE / 2.0 + 0.002, W.LINE, 2.2, st['lines'], slack=W.PLATE)
            for b in ids:
                for q in (W.drawn(G['bodies'][b])[0], W.drawn(G['bodies'][b])[-1]): Sc.dot(img, q, W.PLATE / 2.0 + 0.002, W.LINE, 3.6, st['dots'], slack=W.PLATE)
    if labels:
        for name, strong in st['labels'].items():
            L = label(k, name); B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)
    return img


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
TEXT = {'line': S.LABEL_LINE, 'root': S.LABEL_ROOT, 'far': S.LABEL_FAR, 'surface': S.LABEL_SURFACE, 'copy': S.LABEL_COPY, 'bulb': S.LABEL_BULB}
_labels = {}


def _anchor(k, name, v):
    """where a label's line begins (drawn points): on the middle body's line a third of the way along; at that line's
    two ends (the root: the end the 2D formula leaves in place, at the angle 0 of the bulb's edge; the far end, at
    1/2); at the upper rim of its surface; at the top of its upright copy"""
    G = W.geo(k); Bd = G['bodies'][G['mid']]
    if name in ('root', 'far'):
        import lines as L
        z = W.drawn(Bd); root = complex(L.lines(k)['roots'][0]) * W.View(k).rot; ends = sorted((complex(z[0]), complex(z[-1])), key=lambda e: abs(e - root))
        if abs(ends[0] - root) > 0.02: raise SystemExit('fractal %d: neither end of the middle bulb\'s line is its root (%.3f apart)' % (k, abs(ends[0] - root)))
        return [v.ppts(np.array([ends[0 if name == 'root' else 1]]), W.PLATE / 2.0)[0]]
    if name == 'line': return [v.ppts(W.along_line(Bd, np.array([f * Bd['long']]))[0], W.PLATE / 2.0)[0] for f in (0.3, 0.5, 0.7)]
    if name == 'surface':
        zz, reach, ids = next(w for w in W.surfaces(G, SURFACE_LEAST) if G['mid'] in w[2])
        return [v.ppts(np.array([zz[int(f * (len(zz) - 1))]]), reach)[0] for f in (0.35, 0.5, 0.65)]
    if name == 'copy': q, h = W.top_of(G, G['mid']); return [v.ppts(np.array([q]), h * 0.985)[0]]
    Sc = W.Scene(k, v); Sc.swell_to(POINTED); q, h = W.top_of(G, G['mid'], Sc, 1.0); return [v.ppts(np.array([q]), h)[0]]      # the bulb as it stands when swollen


def _find(k):
    """every label's place, found once on the frame in which what it names is whole (by more.py's rule: the shortest
    line to a place where the words have white ground)"""
    out = {}; taken = {}
    for name, step, part in (('line', 1, 'lines'), ('root', 1, 'lines'), ('far', 1, 'lines'), ('surface', 2, 'surfaces'), ('copy', 3, 'rotate'), ('bulb', 4, 'swell')):
        st = state(BOARD.last_of(step, part)); img = picture(k, st, labels=False)
        anchors = _anchor(k, name, W.View(k, st['el']))            # the labels of one step keep clear of each other
        L = custom.label(k, M.white_place(img, anchors, TEXT[name], taken=taken.get(step, ()), gauge=False), anchors, TEXT[name]); taken.setdefault(step, []).append(L)
        out[name] = {'text': L['text'], 'frm': list(L['frm']), 'to': list(L['to']), 'side': L['side']}
    return out


def label(k, name):
    """a label's place: kept in cache\\c1_labels_<k>.json, so that every process draws it at the same place"""
    if k not in _labels:
        path = os.path.join(B.CACHE, 'c1_labels_%d.json' % k); sig = '%s|%s|%r|%r|%g' % (VERSION, W._sig(k), sorted(TEXT.items()), sorted(PARTS.items()), POINTED); J = None
        if os.path.isfile(path):
            with open(path, encoding='utf-8') as fh: J = json.load(fh)
            if J.get('sig') != sig: J = None
        if J is None:
            J = {'sig': sig, 'labels': _find(k)}; tmp = path + '.%d.part' % os.getpid()
            with open(tmp, 'w', encoding='utf-8') as fh: json.dump(J, fh, indent=1)
            os.replace(tmp, path)
        _labels[k] = J['labels']
    return _labels[k][name]


def prepare(k):
    """before the frames are drawn by several processes: the solid's pieces and the labels' places are worked out once"""
    W.geo(k); [label(k, name) for name in TEXT]
