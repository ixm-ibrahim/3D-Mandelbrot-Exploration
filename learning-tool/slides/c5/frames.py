# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 5, "which own line". Run by cslide.py:

    python ..\\cslide.py c5               the whole slide          python ..\\cslide.py c5 --only 0,24,45    a first look

Two points are followed with the rule of lie.py (lie.steps): each time the point is not kept by part B's rule, it
takes the own line of the bulb under it and is rotated a quarter round that line.

    the first point    a point of the vertical bulb slide 2 goes close to (the bulb that stands highest on the middle
                       bulb), on the eye's side of its upright surface. It has to lie down once, round the middle
                       bulb's own line, and then be kept.
    the second point   a point of a bulb on that bulb (a bulb on a side of it, rotated to the front as slide 2 does).
                       It has to lie down twice: round the middle bulb's own line, then round the own line of the
                       bulb that was stood upright.

journey(k) finds the two points and stops the build if they do not go that way. The solids are the pieces of
slides 1 and 2 (wish.Scene), swollen as part B's rule swells them (swell_to(1)); lie.against measures that the
rule keeps the places inside them.

The six steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal with the vertical bulbs of the bulbs that follow the middle one, swollen
    1  the picture comes closer and the eye goes higher (the bulb that was stood upright lies behind its vertical
       bulb for the Basilica); the first point comes in with the dashed line straight down; the middle bulb's own line; the label
    2  the point goes along a quarter circle round that line and lies down; the label
    3  all that goes; the bulbs on the vertical bulb and the vertical bulbs of the bulb that was stood upright
       rise; the second point comes in with its dashed line; it goes along its first quarter circle; the picture
       comes close to where it is now
    4  the own line under it now; the second quarter circle; the label
    5  all that goes and the picture goes back to the whole fractal; every bulb gets its vertical bulbs, three rounds
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import more as M
import wish as W
import rules as R
import lie as LI
import cslide as C

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('closer', 12), ('point', 5), ('line', 5), ('label', 3)),
    2: (('rotate', 16), ('label', 3)),
    3: (('go', 3), ('rise', 8), ('point', 5), ('rotate', 16), ('closer', 10), ('hold', 2)),
    4: (('line', 5), ('label', 3), ('rotate', 14), ('kept', 3)),
    5: (('go', 3), ('out', 14), ('rest', 12), ('hold', 2)),
}
BOARD = C.Board(PARTS)
ROUNDS = 3                           # how many bulbs a chain has at most in the last step (as slide 2)
EL_NEAR = 58.0                       # degrees the eye stands above the plate in the close pictures
ROOM = (700.0, 400.0)                # the room what a close picture shows has in the frame (picture points)
MOST_A, MOST_B = 3.2, 9.0            # the close pictures are at most this many times as large as the whole one
SHARE_A, SHARE_B = 0.55, 0.5         # how far the points stand from the middle surface of their bulb: this share of the bulb's thickness there
TRY_B = 40                           # how many places are tried for the second point
VERSION = 'c5 3'


def F2(): return C._module(os.path.join(HERE, '..', 'c2'), 'frames')          # slide 2: the bulb it goes close to


def F4(): return C._module(os.path.join(HERE, '..', 'c4'), 'frames')          # slide 4: its points, dashed lines and dots


# ======================================================================================================== the two points
_journey = {}


def _arc(step, f0=0.0, f1=1.0, n=49):
    """the quarter circle of one lying down (an entry of lie.steps with a body), from the share f0 of it to f1
    -> (plate places, heights)"""
    p, h, ok, b, Lz, nn = step; a0 = ((p - Lz) * np.conj(nn)).real; Hh = abs(h); sg = 1.0 if h >= 0 else -1.0
    ph = np.linspace(f0, f1, max(2, int(n * abs(f1 - f0)) + 1)) * math.pi / 2.0
    return Lz + (a0 * np.cos(ph) + Hh * np.sin(ph)) * nn, sg * (Hh * np.cos(ph) - a0 * np.sin(ph))


def journey(k):
    """the two points of the slide: {'mid', 't' (the middle bulb, the bulb that was stood upright), 'a', 'b': the
    points' steps (lie.steps), 'top' (the plate place and height of the top of the vertical bulb)}"""
    if k in _journey: return _journey[k]
    G = W.geo(k); T = F2().target(k); mid, t = T['chain']; Bt = G['bodies'][t]; step = G['step']
    v = W.View(k, EL_NEAR); Sc = W.Scene(k, v); Sc.swell_to(1.0)
    ys, xs = np.nonzero((G['full'] == t) & G['inside']); P = (G['x0'] + xs * step) + 1j * (G['y0'] - ys * step); far = G['far'][ys, xs]
    i = int(np.argmax(far)); best = None
    for sg in (1.0, -1.0):
        q, h = Sc.stand((mid,), (1.0,), 1.0, P[i:i + 1], np.array([t]), sg * SHARE_A * float(far[i])); st = LI.steps(k, q[0], h[0])
        if len(st) == 2 and st[0][3] == mid and st[1][2] and (best is None or float(v.far(q[0], h[0])) < best[0]): best = (float(v.far(q[0], h[0])), st)
    if best is None: raise SystemExit('fractal %d: the point of the vertical bulb does not lie down once round the middle bulb\'s own line and stay' % k)
    a = best[1]
    mem = G['inside'] & Bt['member'][G['full']] & Bt['rigid'][G['full']]; ys, xs = np.nonzero(mem)
    P = (G['x0'] + xs * step) + 1j * (G['y0'] - ys * step); far = G['far'][ys, xs]; labs = G['full'][ys, xs]; best = None
    # of each bulb on a side of t the place farthest from the edge, the largest bulbs first
    order = np.argsort(-far); seen = set()
    for i in order:
        if int(labs[i]) in seen: continue
        seen.add(int(labs[i]))
        for sg in (1.0, -1.0):
            q, h = Sc.stand((mid, t), (1.0, 1.0), 1.0, P[i:i + 1], labs[i:i + 1], sg * SHARE_B * float(far[i])); st = LI.steps(k, q[0], h[0])
            if len(st) == 3 and st[0][3] == mid and st[1][3] == t and st[2][2] and st[1][1] > 0 and best is None: best = st
        if best is not None or len(seen) >= TRY_B: break
    if best is None: raise SystemExit('fractal %d: no point of a bulb on the vertical bulb lies down twice (the middle bulb\'s own line, then that bulb\'s) and stays' % k)
    z = Bt['line']; q, h = Sc.stand((mid,), (1.0,), 1.0, z[-1:], np.array([t]))
    _journey[k] = {'mid': mid, 't': t, 'a': a, 'b': best, 'top': (complex(q[0]), float(h[0]))}
    return _journey[k]


# ============================================================================================================= the views
def _whole(k):
    f = W.fit(k); return {'q': complex(f[1][0], f[1][1]), 'up': 0.0, 'pxu': float(f[0]), 'el': float(W.EYE)}


def _fit(k, pts, most):
    """the view from EL_NEAR degrees that shows the places of space pts [(plate place, height)] with ROOM round them, at most `most` times as large as the whole one"""
    e = math.radians(EL_NEAR); xs = np.array([q.real for q, h in pts]); ys = np.array([q.imag * math.sin(e) + h * math.cos(e) for q, h in pts])
    pxu = min(most * W.fit(k)[0], ROOM[0] / max(xs.max() - xs.min(), 1e-9), ROOM[1] / max(ys.max() - ys.min(), 1e-9))
    qi = float(np.mean([q.imag for q, h in pts])); cy = (ys.max() + ys.min()) / 2.0
    return {'q': complex((xs.max() + xs.min()) / 2.0, qi), 'up': (cy - qi * math.sin(e)) / math.cos(e), 'pxu': float(pxu), 'el': EL_NEAR}


_cams = {}


def cams(k):
    """the slide's views by name: 'whole'; 'a' for the first point's way and the second point's first quarter circle; 'b' close to the second one's second"""
    if k not in _cams:
        J = journey(k); G = W.geo(k); z = G['bodies'][J['t']]['line']; a0, a1 = J['a']; b0, b1, b2 = J['b']
        pa = [(a0[0], a0[1]), (a0[0], 0.0), (a1[0], a1[1]), J['top'], (complex(z[0]), 0.0), (complex(z[-1]), 0.0), (b0[0], b0[1]), (b1[0], b1[1])]
        pb = [(b1[0], b1[1]), (b1[0], 0.0), (b2[0], b2[1]), (complex(z[0]), 0.0), (complex(z[-1]), 0.0)]
        pb += [(2 * b1[0] - b2[0], 0.0)]                                    # as much room on the other side of the line
        _cams[k] = {'whole': _whole(k), 'a': _fit(k, pa, MOST_A), 'b': _fit(k, pb, MOST_B)}
    return _cams[k]


def view(k, cam):
    """cam: (the view it comes from, the view it goes to, the share of the way)"""
    c0, c1, e = cams(k)[cam[0]], cams(k)[cam[1]], C.ease(cam[2])
    q = c0['q'] + (c1['q'] - c0['q']) * e; up = c0['up'] + (c1['up'] - c0['up']) * e; el = c0['el'] + (c1['el'] - c0['el']) * e
    pxu = c0['pxu'] * (c1['pxu'] / c0['pxu']) ** e
    return W.View(k, el, pxu=pxu, centre=(q.real, q.imag), mid=(W.MID[0], W.MID[1] + up * pxu * math.cos(math.radians(el))))


# ================================================================================================== the storyboard
def state(i):
    """what frame i shows. cam: the view. a, b: the first and the second point: None, or {'show' (how strong the
    point and its dashed line are), 'line' (how strong the own line under it), 'arc' (None, or how far it has gone
    along its quarter circle), and for b 'line2', 'arc2' the same for its second lying down}. rise: how far the
    bulbs on the vertical bulb and the vertical bulbs of the bulb that was stood upright have risen. rest: the same
    for all the others."""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'cam': ('whole', 'whole', 0.0), 'a': None, 'b': None, 'rise': 0.0, 'rest': 0.0, 'labels': {}}
    if n == 1:
        st['cam'] = ('whole', 'a', t if name == 'closer' else 1.0)
        if name != 'closer': st['a'] = {'show': t if name == 'point' else 1.0, 'line': 0.0 if name == 'point' else (t if name == 'line' else 1.0), 'arc': None}
        if name == 'label': st['labels'] = {'under': t}
    elif n == 2:
        st['cam'] = ('a', 'a', 0.0); st['a'] = {'show': 1.0, 'line': 1.0, 'arc': C.ease(t) if name == 'rotate' else 1.0}
        if name == 'rotate': st['labels'] = {'under': max(0.0, 1.0 - j / 3.0)}
        else: st['labels'] = {'kept': t}
    elif n == 3:
        gone = max(0.0, 1.0 - j / 3.0) if name == 'go' else 0.0; st['cam'] = ('a', 'b', t if name == 'closer' else (1.0 if name == 'hold' else 0.0))
        if name == 'go': st['a'] = {'show': gone, 'line': gone, 'arc': 1.0}; st['labels'] = {'kept': gone}
        st['rise'] = 0.0 if name == 'go' else (C.ease(t) if name == 'rise' else 1.0)
        if name in ('point', 'rotate', 'closer', 'hold'):
            st['b'] = {'show': t if name == 'point' else 1.0, 'line': t if name == 'point' else (1.0 if name == 'rotate' else 0.0),
                       'arc': None if name == 'point' else (C.ease(t) if name == 'rotate' else 1.0), 'line2': 0.0, 'arc2': None}
    elif n == 4:
        st['cam'] = ('b', 'b', 0.0); st['rise'] = 1.0
        st['b'] = {'show': 1.0, 'line': 0.0, 'arc': 1.0, 'line2': t if name == 'line' else 1.0, 'arc2': None if name in ('line', 'label') else (C.ease(t) if name == 'rotate' else 1.0)}
        if name == 'label': st['labels'] = {'next': t}
        elif name == 'rotate': st['labels'] = {'next': max(0.0, 1.0 - j / 3.0)}
        elif name == 'kept': st['labels'] = {'kept2': t}
    elif n == 5:
        gone = max(0.0, 1.0 - j / 3.0) if name == 'go' else 0.0; st['rise'] = 1.0
        st['cam'] = ('b', 'whole', 0.0 if name == 'go' else (t if name == 'out' else 1.0))
        if name == 'go': st['b'] = {'show': gone, 'line': 0.0, 'arc': 1.0, 'line2': gone, 'arc2': 1.0}; st['labels'] = {'kept2': gone}
        st['rest'] = C.ease(t) if name == 'rest' else (1.0 if name == 'hold' else 0.0)
    return st


# ======================================================================================================= the drawing
def own_line(img, Sc, b, strong):
    """the own line of body b on the plate, with its two ends"""
    if strong <= 0: return
    z = Sc.G['bodies'][b]['line']; up = W.PLATE / 2.0 + 0.002
    Sc.curve(img, z, up, W.LINE, 2.6, strong, slack=10.0)
    for i in (0, -1): Sc.dot(img, z[i], up, W.LINE, 4.0, strong, slack=10.0)


def lying(img, v, step, share, strong):
    """one lying down: the quarter circle as far as the point has gone (dashed) and the point where it is on it"""
    D = F4(); q, h = _arc(step, 0.0, share)
    if share > 0: D.dashes(img, v.ppts(q, h), W.LINE, 2.2, 4, 3, strong, space=(q, h))
    return complex(q[-1]), float(h[-1])


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    D = F4(); J = journey(k); v = view(k, st['cam']); Sc = W.Scene(k, v); Sc.swell_to(1.0); G = Sc.G; mid, t = J['mid'], J['t']
    Sc.flat(1.0); up = set()
    for b in W.spine(G): Sc.copy((b,), 1.0, 1.0); up.add((b,))
    if st['rise'] > 0:
        r = st['rise']
        for ch in ((mid, t), (t,)):
            if ch not in up: Sc.piece(ch, [1.0] * (len(ch) - 1) + [r], [1.0] * (len(ch) - 1) + [r])
    up.update(((mid, t), (t,)))
    if st['rest'] > 0:
        r = st['rest']
        for ch in W.chains(G, ROUNDS):
            if ch in up: continue
            had = [ch[:j + 1] in up for j in range(len(ch))]
            Sc.piece(ch, [1.0 if x else r for x in had], [1.0 if x else r for x in had])
    img = B.frame(); img.alpha_composite(Sc.image())
    # the points, their dashed lines and the own lines are laid over the picture; in the 3D view they are seen through the solids
    W.THROUGH = True
    try: _marks(img, k, st, v, Sc, J)
    finally: W.THROUGH = False
    if labels:
        for name, strong in st['labels'].items():
            L = label(k, name); B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)
    return img


def _marks(img, k, st, v, Sc, J):
    """the two points on their way: the own lines, the dashed lines straight down, the quarter circles, the points"""
    D = F4(); mid, t = J['mid'], J['t']
    a = st['a']
    if a is not None and a['show'] > 0:
        s0, s1 = J['a']; own_line(img, Sc, mid, a['line'] * a['show'])
        D.down_line(img, v, s0[0], s0[1], a['show']); D.flat_spot(img, v, s0[0], a['show'])
        if a['arc'] is not None:
            q, h = lying(img, v, s0, a['arc'], a['show']); D.point_at(img, v, s0[0], s0[1], a['show'], ink=0.45); D.point_at(img, v, q, h, a['show'])
        else: D.point_at(img, v, s0[0], s0[1], a['show'])
    b = st['b']
    if b is not None and b['show'] > 0:
        s0, s1, s2 = J['b']; own_line(img, Sc, mid, b['line'] * b['show']); own_line(img, Sc, t, b['line2'] * b['show'])
        if b['arc'] is None:
            D.down_line(img, v, s0[0], s0[1], b['show']); D.flat_spot(img, v, s0[0], b['show']); D.point_at(img, v, s0[0], s0[1], b['show'])
        else:
            if b['arc2'] is None and b['arc'] < 1: D.down_line(img, v, s0[0], s0[1], b['show']); D.flat_spot(img, v, s0[0], b['show'])
            q, h = lying(img, v, s0, b['arc'], b['show']); D.point_at(img, v, s0[0], s0[1], b['show'], ink=0.45)
            if b['arc2'] is None:
                if b['arc'] >= 1 and b['line2'] > 0: D.down_line(img, v, s1[0], s1[1], b['line2'] * b['show']); D.flat_spot(img, v, s1[0], b['line2'] * b['show'])
                D.point_at(img, v, q, h, b['show'])
            else:
                q, h = lying(img, v, s1, b['arc2'], b['show']); D.point_at(img, v, s1[0], s1[1], b['show'], ink=0.45); D.point_at(img, v, q, h, b['show'])


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
NAMES = ('under', 'kept', 'next', 'kept2')
_labels = {}


def text(name): return {'under': S.LABEL_UNDER, 'kept': S.LABEL_KEPT, 'next': S.LABEL_NEXT, 'kept2': S.LABEL_KEPT_AGAIN}[name]


def _beside(anchor, words):
    """a label beside the place it names, on a white ground of its own: where no free ground is near"""
    wide = B.SS * (M._text_wide(words) + 16); x0, y0 = anchor; reach = 30 * B.SS; right = x0 + reach + wide < B.SIZE[0] * B.SS
    return {'text': words, 'frm': (x0 + 8 * B.SS * (1 if right else -1), y0), 'to': (x0 + reach * (1 if right else -1), y0), 'side': 'l' if right else 'r'}


def _find(k):
    """every label's place, found once on the frame in which what it names is whole"""
    D = F4(); J = journey(k); G = W.geo(k); out = {}
    for name, step, part in (('under', 1, 'line'), ('kept', 2, 'rotate'), ('next', 4, 'line'), ('kept2', 4, 'rotate')):
        st = state(BOARD.last_of(step, part)); v = view(k, st['cam']); img = picture(k, st, labels=False); up = W.PLATE / 2.0 + 0.002
        if name == 'under':
            Bd = G['bodies'][J['mid']]; s, a, ok = W.chart(Bd, np.array([J['a'][0][0]])); anchors = [D.at(v, W.on_line(Bd, s + d)[0][0], up) for d in (-0.12, 0.12, -0.2, 0.2)]
        elif name == 'kept': anchors = [D.at(v, J['a'][1][0], J['a'][1][1])]
        elif name == 'next':
            z = G['bodies'][J['t']]['line']; anchors = [D.at(v, z[int(f * (len(z) - 1))], up) for f in (0.8, 0.65, 0.95)]
        else: anchors = [D.at(v, J['b'][2][0], J['b'][2][1])]
        L = M.white_place(img, anchors, text(name), gauge=False) or _beside(anchors[0], text(name))
        out[name] = {'text': L['text'], 'frm': list(L['frm']), 'to': list(L['to']), 'side': L['side']}
    return out


def label(k, name):
    """a label's place: kept in cache\\c5_labels_<k>.json, so that every process draws it at the same place"""
    if k not in _labels:
        sig = '%s|%s|%s|%r|%r|%r' % (VERSION, W._sig(k), LI.VERSION, [(n, text(n)) for n in NAMES], sorted(PARTS.items()), (EL_NEAR, ROOM, MOST_A, MOST_B, SHARE_A, SHARE_B))
        _labels[k] = C.kept_labels('c5', k, sig, lambda: _find(k))
    return _labels[k][name]


def prepare(k):
    """before the frames are drawn by several processes: what they share is worked out once"""
    W.geo(k); journey(k); cams(k); [label(k, name) for name in NAMES]
