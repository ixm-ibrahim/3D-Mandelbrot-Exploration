# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 7, "one test for every point of space". Run by cslide.py:

    python ..\\cslide.py c6               the whole slide          python ..\\cslide.py c6 --only 0,15,35    a first look

The test is lie.py's: part B's sphere test, and a point that is not kept lies down round the own line of the bulb under it
and is asked again. lie.volume runs it for every point of a grid of space; lie.against measures it against the
pieces of the manual approach (slide 3). The numbers in the pictures are lie.numbers(k), the fractal's own, in the way of
standing bulbs upright that is picked (wish.WAY): the pieces stand in that way and the test lies a point down in that way.

WHAT IS DRAWN. The solids are wish's pieces (the flat fractal and every chain of up to ROUNDS bulbs stood upright,
swollen as part B's sphere test swells them): the points kept after lying down n times are the points of the chains of n
bulbs, because lying down is standing upright taken back (lie._once). They are drawn from the pieces, not from the
grid, so that they are as fine as the other slides' solids; the last step says how much of the pieces the test keeps.

The six steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal, thin
    1  it swells into part B's shape; the share of the kept points that never lie down
    2  every bulb's vertical bulbs rise (chains of one bulb); the share kept after lying down once
    3  the picture comes close to the bulb slide 3 goes close to; the bulbs on bulbs rise (chains of two); the share
    4  the chains of three rise; the picture goes back to the whole fractal; the share kept after three times and more
    5  the eye goes higher; the grid the test was run on and what it keeps of the manual approach's pieces: two lines
       of words in a free corner of the frame, with no line to anything (they name no place)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import more as M
import wish as W
import lie as LI
import cslide as C

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('swell', 12), ('label', 3)),
    2: (('go', 3), ('rise', 14), ('label', 3)),
    3: (('go', 3), ('closer', 12), ('rise', 12), ('label', 3)),
    4: (('go', 3), ('rise', 10), ('out', 12), ('label', 3)),
    5: (('go', 3), ('above', 12), ('label', 4)),
}
BOARD = C.Board(PARTS)
ROUNDS = 3                           # the chains have at most this many bulbs (as slide 3)
EL_ABOVE = 60.0                      # degrees the eye stands above the plate in the last step
ROW = 34.0                           # how far the last step's two lines of words are apart (picture points)
CORNER = (40.0, 46.0)                # how far from the frame's corner the last step's words begin (picture points); and where words go that find no free ground near what they name
VERSION = 'c6 6'


def F2(): return C._module(os.path.join(HERE, '..', 'c2'), 'frames')          # slide 3: the bulb it goes close to, and its close view


def state(i):
    """what frame i shows: near (0 the whole fractal, 1 close to slide 3's bulb), el (the eye's height), flat (how
    swollen the flat fractal is), rise (how far the chains of one, two and three bulbs have risen), the labels"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'near': 0.0, 'el': float(W.EYE), 'flat': 0.0, 'rise': (0.0, 0.0, 0.0), 'labels': {}}
    gone = max(0.0, 1.0 - j / 3.0) if name == 'go' else 0.0
    if n == 1:
        st['flat'] = C.ease(t) if name == 'swell' else 1.0
        if name == 'label': st['labels'] = {'none': t}
    elif n == 2:
        st.update(flat=1.0, rise=(0.0 if name == 'go' else (C.ease(t) if name == 'rise' else 1.0), 0.0, 0.0))
        st['labels'] = {'none': gone} if name == 'go' else ({'once': t} if name == 'label' else {})
    elif n == 3:
        st.update(flat=1.0, near=0.0 if name == 'go' else (t if name == 'closer' else 1.0), rise=(1.0, C.ease(t) if name == 'rise' else (1.0 if name == 'label' else 0.0), 0.0))
        st['labels'] = {'once': gone} if name == 'go' else ({'twice': t} if name == 'label' else {})
    elif n == 4:
        st.update(flat=1.0, near=1.0 if name in ('go', 'rise') else (1.0 - t if name == 'out' else 0.0), rise=(1.0, 1.0, 0.0 if name == 'go' else (C.ease(t) if name == 'rise' else 1.0)))
        st['labels'] = {'twice': gone} if name == 'go' else ({'more': t} if name == 'label' else {})
    elif n == 5:
        st.update(flat=1.0, rise=(1.0, 1.0, 1.0), el=W.EYE + (EL_ABOVE - W.EYE) * (0.0 if name == 'go' else (C.ease(t) if name == 'above' else 1.0)))
        st['labels'] = {'more': gone} if name == 'go' else ({'grid': t, 'measured': t} if name == 'label' else {})
    return st


def view(k, st): return F2().view(k, st['near']) if st['near'] > 0 else W.View(k, st['el'])


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    v = view(k, st); Sc = W.Scene(k, v); Sc.swell_to(1.0); G = Sc.G; Sc.flat(st['flat'])
    if st['rise'][0] > 0:
        for ch in W.chains(G, ROUNDS):
            r = st['rise'][len(ch) - 1]
            if r > 0: Sc.piece(ch, [1.0] * (len(ch) - 1) + [r], [1.0] * (len(ch) - 1) + [r])
    img = B.frame(); img.alpha_composite(Sc.image())
    if labels:
        for name, strong in st['labels'].items():
            L = label(k, name); B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)
    return img


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
NAMES = ('none', 'once', 'twice', 'more', 'grid', 'measured')
_labels = {}


def _share(x):
    if x <= 0: return S.LABEL_NONE
    if x < 0.0001: return S.LABEL_LEAST
    return S.LABEL_SHARE % (('%.1f%%' if x >= 0.01 else '%.2f%%') % (100.0 * x))


def text(k, name):
    N = LI.numbers(k)
    if name in ('none', 'once', 'twice', 'more'): return _share(N['by'][('none', 'once', 'twice', 'more').index(name)])
    if name == 'grid': return S.LABEL_GRID % ('%.1f' % (N['places'] / 1e6), '%g' % N['apart'])
    return S.LABEL_MEASURED % ('%.1f%%' % (100.0 * N['in']))


def _find(k):
    """every label's place, found once on the frame in which what it names is whole"""
    G = W.geo(k); T = F2().target(k); out = {}
    z = G['bodies'][G['mid']]['line']; m = z[len(z) // 2]; top = float(LI.R.look(G, G['far'], np.array([m]), 0.0)[0])

    def at(v, q, up=0.0):
        x, y = v.pxy(complex(q), up); return float(x), float(y)
    for name, step, part in (('none', 1, 'swell'), ('once', 2, 'rise'), ('twice', 3, 'rise'), ('more', 4, 'out')):
        st = state(BOARD.last_of(step, part)); v = view(k, st); img = picture(k, st, labels=False)
        body = [at(v, m, top), at(v, z[len(z) // 3], 0.6 * top), at(v, z[2 * len(z) // 3], 0.6 * top)]
        if name == 'none': anchors = body
        elif name == 'twice': Sc = W.Scene(k, v); Sc.swell_to(1.0); anchors = F2()._front(k, Sc, v)
        else: anchors = [at(v, T['at'], T['up'])] + body
        L = M.white_place(img, anchors, text(k, name), gauge=False)
        if L is None:
            # no free ground within reach of what the words name: they stand in the frame's upper left corner
            L = {'text': text(k, name), 'frm': anchors[0], 'to': (CORNER[0] * B.SS, CORNER[1] * B.SS), 'side': 'l'}
        out[name] = {'text': L['text'], 'frm': list(L['frm']), 'to': list(L['to']), 'side': L['side']}
    # the last step's two lines of words name no place: they stand in a corner of the frame, one under the other,
    # with no line to anything (a label that begins where it ends stays where it is when the reader rotates the shape)
    st = state(BOARD.last_of(5, 'above')); img = picture(k, st, labels=False)
    busy = (np.asarray(B.finish(img)) < 250).any(axis=2); Hh, Ww = busy.shape
    wide = max(M._text_wide(text(k, n)) for n in ('grid', 'measured')) + 16.0
    for x0, y0 in ((CORNER[0], CORNER[1]), (Ww - CORNER[0] - wide, CORNER[1]), (Ww - CORNER[0] - wide, Hh - CORNER[1] - ROW), (CORNER[0], Hh - CORNER[1] - 2 * ROW)):
        if not busy[int(max(0, y0 - 18)):int(y0 + ROW + 18), int(max(0, x0 - 8)):int(x0 + wide + 8)].any(): break
    else: x0, y0 = CORNER
    for j, name in enumerate(('grid', 'measured')):
        q = [x0 * B.SS, (y0 + j * ROW) * B.SS]; out[name] = {'text': text(k, name), 'frm': q, 'to': list(q), 'side': 'l'}
    return out


def label(k, name):
    """a label's place: kept in cache\\c6_labels_<k>.json (a file of its own for each way of standing bulbs upright),
    so that every process draws it at the same place"""
    key = (k, int(W.WAY))
    if key not in _labels:
        sig = '%s|%s|%s|%r|%r|%r' % (VERSION, W._sig(k), LI._sig(k, int(W.WAY)), [(n, text(k, n)) for n in NAMES], sorted(PARTS.items()), (ROUNDS, EL_ABOVE))
        _labels[key] = C.kept_labels('c6' + C.way_tag(W.WAY), k, sig, lambda: _find(k))
    return _labels[key][name]


def prepare(k):
    """before the frames are drawn by several processes: what they share is worked out once"""
    W.geo(k); N = LI.numbers(k); F2().target(k); [label(k, name) for name in NAMES]
    # the last step's line says that on Twisted ways 2 and 3 keep more of the pieces placed by hand than way 1
    if k == 3 and W.WAY != 1 and not N['in'] > LI.numbers(k, 1)['in']:
        raise SystemExit('Twisted, way %d: the test keeps %.1f%% of the manual approach\'s shape, way 1 keeps %.1f%%: the last step\'s line says more' % (W.WAY, 100 * N['in'], 100 * LI.numbers(k, 1)['in']))
