# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 3, "the line across". Run by cslide.py (one folder up):

    python ..\\cslide.py cy               the whole slide, way 1       python ..\\cslide.py cy --way 2     in way 2
    python ..\\cslide.py cy --only 0,21,47 --way 3      a first look at a way

Everything is placed by the manual approach, on the solid slide 2 ends with: the flat fractal and its vertical bulbs
by wish.py, stood upright in the way of the run (wish.WAY, which cslide.py sets: --way), the line across by
across.py, whose head tells the rule in full: a bulb has three lines through its middle (its spine, its arm, its
upright), and what stands beside one of them in the flat picture stands the same way all round it, a quarter on.
About the spine that is slide 2. About the arm and about the upright it is the line across: each takes the flat
edge from its 90 bulb to the 45 bulb. How the line is laid is the same in every way; where its upper end stands is
the way's, with the vertical bulb it ends at.

The line is laid on the bulbs of the flat fractal alone here (across.bulbs_of, depth 1): the bulbs of what was
stood upright get theirs on slide 4.

The red lines: the seam is the straight stretch from the root of a vertical bulb to the root of the flat bulb
beside it (the two ends of across.ring). The arm is the line the body of the line across is laid by (across._arm).

The five steps (the numbers of frames are the same for the three fractals and the three ways):
    0  one frame: the last picture of slide 2
    1  the picture goes close to the middle bulb, the eye looking nearly along its spine; the seam (red) and its label
    2  the seam goes while the eye goes round to the bulb's side; the bulb's three lines (red); then a quarter about
       the arm: the flat edge next to each 90 bulb goes up and down, as far as the 45 bulb
    3  a quarter about the upright: the same edge next to each vertical bulb goes to either side; the two meet in the
       45 bulbs; the label at one of them
    4  the lines and the label go while the picture goes back to the whole fractal; every other bulb of the flat
       fractal gets its line, the largest first; then the label at the middle bulb's line
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import more as M
import wish as W
import cslide as C
import custom
import skin
import across as AC

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('closer', 14), ('seam', 4), ('label', 3)),
    2: (('lines', 10), ('arm', 14), ('hold', 2)),
    3: (('upright', 14), ('label', 3)),
    4: (('out', 12), ('every', 10), ('label', 3)),
}
BOARD = C.Board(PARTS)
CUT_HIGH = 470.0                     # how high the middle bulb with its two 90 bulbs stands in the close picture (picture points)
NEAR_MOST = 4.0                      # the close picture is at most this many times as large as the picture of the whole fractal
EYE_CUT = (14.0, 14.0)               # the eye that looks at the seam: (degrees off the spine's direction, degrees above the plate)
EYE_LINES = (38.0, 30.0)             # the eye that looks at the bulb's three lines and at the quarters about them
REACH = 1.25                         # the arm and the upright are drawn this many times as long as the arm is from the middle to a 90 bulb
SEAM = (1, 1)                        # the seam that is drawn: (the side of the flat bulb, 1 the vertical bulb on top)
MOVING_MESH = AC.FIN_MESH / 2.0      # a line across on its way: the 3D view's surface of its body takes every second of the places it takes at rest
DEPTH = 1                            # the bulbs that get a line here: those of the flat fractal (across.bulbs_of)
TAG = 'cy'                           # the name the labels' places are kept under
VERSION = 'cy 2'


def _src(G):
    """the middle bulb's arm and middle (across.src) -> None: it has no line across (a fractal of the reader's own
    whose middle bulb shows no bulbs over and under its middle)"""
    key = '_cy_src%d' % W.WAY
    if key not in G:
        try: G[key] = AC.src(G, G['mid'], W.WAY)
        except Exception: G[key] = None
    return G[key]


def view(k, near, over=1.0):
    """the view. near: 0 the whole fractal, 1 close to the middle bulb; over: 0 the eye looks nearly along the bulb's
    spine (EYE_CUT), 1 it looks at the bulb from the side (EYE_LINES). Between them the picture and the eye go
    evenly. (The same in every way: the places are the flat fractal's own.)"""
    f = W.fit(k)
    if near <= 0: return W.View(k, W.EYE)
    G = W.geo(k); mid = G['mid']; So = skin.source(G, mid); tp = skin.top_pair(G, mid); e = C.ease(near); o = C.ease(over)
    high = 2.0 * (abs(tp[0]['HANG']) + G['bodies'][tp[0]['q']]['long']); most = min(NEAR_MOST * f[0], CUT_HIGH / high); pxu = f[0] * (most / f[0]) ** e
    c = complex(f[1][0], f[1][1]); c = c + (So['M'] - c) * e
    off = EYE_CUT[0] + (EYE_LINES[0] - EYE_CUT[0]) * o; el = EYE_CUT[1] + (EYE_LINES[1] - EYE_CUT[1]) * o
    az = (skin.along(G, mid) + 180.0) % 360.0 - 180.0 + off                        # from the whole picture's eye (0) the shorter way round
    return W.View(k, W.EYE + (el - W.EYE) * e, pxu=pxu, centre=(c.real, c.imag), az=az * e)


def state(i):
    """what frame i shows: 'near', 'over' (the view); 'arm', 'up': how far the halves of the middle bulb's line about
    the arm and about the upright have come (None: not there; across.put's turn); 'all': the share of the other
    bulbs' lines that are there, the largest bulb's first (None: none); how strong the red lines are: 'seam',
    'lines' (the bulb's three lines), 'ring' (where the line across runs); and the labels"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'near': 1.0, 'over': 1.0, 'arm': None, 'up': None, 'all': None, 'seam': 0.0, 'lines': 0.0, 'ring': 0.0, 'labels': {}}
    if n == 0: st.update(near=0.0)
    elif n == 1:
        st.update(near=t if name == 'closer' else 1.0, over=0.0, seam=0.0 if name == 'closer' else (t if name == 'seam' else 1.0))
        if name == 'label': st['labels'] = {'seam': t}
    elif n == 2:
        if name == 'lines': gone = max(0.0, 1.0 - j / 3.0); st.update(over=t, seam=gone, lines=t); st['labels'] = {'seam': gone}
        else: st.update(arm=C.ease(t) if name == 'arm' else 1.0, lines=1.0, ring=1.0)
    elif n == 3:
        st.update(arm=1.0, up=C.ease(t) if name == 'upright' else 1.0, lines=1.0, ring=1.0)
        if name == 'label': st['labels'] = {'half': t}
    else:
        st.update(arm=1.0, up=1.0)
        if name == 'out': gone = max(0.0, 1.0 - j / 3.0); st.update(near=1.0 - t, lines=gone, ring=gone); st['labels'] = {'half': gone}
        else:
            st.update(near=0.0, all=t if name == 'every' else 1.0)
            if name == 'label': st['labels'] = {'across': t}
    return st


def others(G, way):
    """the bulbs of the flat fractal that get a line across, but the middle bulb: [chain], the largest bulb's first"""
    return [ch for ch in AC.bulbs_of(G, way, depth=DEPTH) if tuple(ch) != (G['mid'],)]


def seam(Sc):
    """the seam: the straight stretch from the root of a vertical bulb of the middle bulb down to the root of the
    flat bulb beside it -> (plate places, heights)"""
    q, h = AC.ring(Sc, (Sc.G['mid'],), SEAM[0], SEAM[1]); t = np.linspace(0.0, 1.0, 9)
    return q[-1] + (q[0] - q[-1]) * t, h[-1] + (h[0] - h[-1]) * t


def arm_line(So):
    """the middle bulb's arm as the line across is laid by it, from REACH past the one 90 bulb's root through the
    middle to REACH past the other's -> plate places"""
    keep = AC.RHO <= REACH + 1e-9
    return np.concatenate([AC._arm(So, -1)[keep][::-1], AC._arm(So, 1)[keep][1:]])


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    Sc = W.Scene(k, view(k, st['near'], st['over'])); Sc.swell_to(1.0); G = Sc.G; Sc.flat(1.0); mid = G['mid']; So = _src(G)
    for b in W.spine(G): Sc.copy((b,), 1.0, 1.0)
    try:
        if So is not None:
            for turn, halves in ((st['arm'], (True,)), (st['up'], (False,))):
                if turn is not None: AC.put(Sc, (mid,), turn=turn, halves=halves, mesh=AC.FIN_MESH if turn >= 1.0 else MOVING_MESH)
        if st['all']:
            chains = others(G, Sc.way)
            for ch in chains[:int(math.ceil(st['all'] * len(chains) - 1e-9))]: AC.put(Sc, ch)
    except Exception:
        if k != custom.K: raise              # a fractal of the reader's own on which across.py cannot lay the line goes without it
    img = B.frame(); img.alpha_composite(Sc.image())
    if So is None: pass
    else:
        try:
            if st['seam'] > 0: q, h = seam(Sc); Sc.curve(img, q, h, skin.RED, 2.6, st['seam'], slack=0.02)
            if st['lines'] > 0:
                # the three lines run inside the solid: they are drawn through it
                Mid = complex(So['_chart']['M']); far = REACH * abs(So['R'][1] - Mid); t = np.linspace(-REACH, REACH, 41)
                Sc.curve(img, G['bodies'][mid]['line'], 0.0, skin.RED, 2.6, st['lines'], slack=1e9)
                Sc.curve(img, arm_line(So), 0.0, skin.RED, 2.6, st['lines'], slack=1e9)
                Sc.curve(img, np.full(len(t), Mid), t / REACH * far, skin.RED, 2.6, st['lines'], slack=1e9)
            for side, top in ((1, 1), (1, -1), (-1, 1), (-1, -1)) if st['ring'] > 0 else ():
                q, h = AC.ring(Sc, (mid,), side, top); Sc.curve(img, q, h, skin.RED, 1.6, st['ring'], slack=0.02)
        except Exception:
            if k != custom.K: raise
    if labels:
        for name, strong in st['labels'].items():
            L = label(k, name); B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)
    return img


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
TEXT = {'seam': S.LABEL_SEAM, 'half': S.LABEL_HALF, 'across': S.LABEL_ACROSS}
_labels = {}


def _anchor(k, name, v):
    """where a label's line begins (drawn points): on the seam, halfway; at a 45 bulb of the middle bulb's line
    across, a little out from its root; on that line, halfway up. (A middle bulb without a line across: on its spine.)"""
    G = W.geo(k); Bd = G['bodies'][G['mid']]; So = _src(G); Sc = W.Scene(k, v); Sc.swell_to(1.0)
    try:
        if So is None: raise ValueError('no line across')
        if name == 'seam': q, h = seam(Sc); return [v.ppts(np.array([q[i]]), h[i])[0] for i in (4, 3, 5)]
        if name == 'half': return [v.ppts(np.array([q[len(q) // 2]]), h[len(q) // 2])[0] for q, h in (AC.ring(Sc, (G['mid'],), SEAM[0], SEAM[1], rho=r) for r in (1.12, 1.06, 1.0))]
        q, h = AC.ring(Sc, (G['mid'],), SEAM[0], SEAM[1]); return [v.ppts(np.array([q[i]]), h[i])[0] for i in (len(q) // 2, len(q) // 3, 2 * len(q) // 3)]
    except Exception:
        if So is not None and k != custom.K: raise
        return [v.ppts(W.along_line(Bd, np.array([f * Bd['long']]))[0], W.PLATE / 2.0)[0] for f in (0.3, 0.5, 0.7)]


def _find(k):
    """every label's place, found once on the frame in which what it names is whole (by more.py's rule: the shortest
    line to a place where the words have white ground)"""
    out = {}
    for name, step, part in (('seam', 1, 'seam'), ('half', 3, 'upright'), ('across', 4, 'every')):
        st = state(BOARD.last_of(step, part)); img = picture(k, st, labels=False); anchors = _anchor(k, name, view(k, st['near'], st['over']))
        L = custom.label(k, M.white_place(img, anchors, TEXT[name], gauge=False), anchors, TEXT[name])
        out[name] = {'text': L['text'], 'frm': list(L['frm']), 'to': list(L['to']), 'side': L['side']}
    return out


def label(k, name):
    """a label's place: kept in cache\\<TAG>_labels_<k>.json (a file of its own for each way of standing bulbs upright
    but the first), so that every process draws it at the same place"""
    if (k, W.WAY) not in _labels:
        sig = '%s|%s|%r|%r|%d' % (VERSION, W._sig(k), sorted(TEXT.items()), sorted(PARTS.items()), W.WAY)
        _labels[(k, W.WAY)] = C.kept_labels(TAG + C.way_tag(W.WAY), k, sig, lambda: _find(k))
    return _labels[(k, W.WAY)][name]


def prepare(k):
    """before the frames are drawn by several processes: the solid's pieces and the labels' places are worked out once"""
    G = W.geo(k); _src(G); [label(k, name) for name in TEXT]
