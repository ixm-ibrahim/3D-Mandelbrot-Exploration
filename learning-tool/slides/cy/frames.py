# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 3, "the line across". Run by cslide.py (one folder up):

    python ..\\cslide.py cy               the whole slide, way 1       python ..\\cslide.py cy --way 2     in way 2
    python ..\\cslide.py cy --only 0,21,47 --way 3      a first look at a way

Everything is placed by the manual approach, on the solid slide 2 ends with: the flat fractal and its vertical bulbs
by wish.py, stood upright in the way of the run (wish.WAY, which cslide.py sets: --way), the line across by
across.py, whose head tells the rule in full. The slide tells it as what it is made of: A STRETCH OF A BULB'S EDGE,
FROM ITS 45 BULB TO ITS 90 BULB, COPIED TWICE. One copy is of the flat edge next to the flat 90 bulb: rotated a
quarter about the bulb's arm it stands up (or down) at that 90 bulb, its 45 end halfway to the vertical bulb. The
other is of the same stretch of the upright copy of the bulb, next to the vertical bulb (a 90 bulb of that copy):
rotated a quarter about the upright it comes down to the side. The two meet in the 45 bulb: 90, 45, 90. How the
line is laid is the same in every way; where its upper end stands is the way's, with the vertical bulb it ends at.

Nothing is laid over a circle: the line's outline is the bulb's own edge. A copy is stiff at its 90 end and gives
way toward its 45 end. The flat stretch is rotated about the arm as it is, and the upright copy's stretch is brought
round the upright as it is; where the bulb is not the same in the flat space and in the approach's upright space
their 45 ends do not fall on one place (each is moved by at most 8 hundredths of the arm's length on the Basilica
and the Rabbit, by up to 27 on Twisted). Both are moved to the middle between the two, a place of a stretch by a
share of that: nothing at the 90 bulb, all of it at the 45 bulb (across.py: WHERE THE HALVES MEET).

The line is laid on the bulbs of the flat fractal alone here (across.bulbs_of, depth 1): the bulbs of what was
stood upright get theirs on slide 4.

The red lines. The seam is the straight stretch from the root of a vertical bulb to the root of the flat bulb
beside it (the two ends of across.ring). Of one quarter of the line (SEAM: the seam's) the two stretches of edge
it is copied from are red, and so is each copy on its way and where it stands (across.half_line): the other three
quarters go the same way, and are not marked. The arm is the line the body of the line across is laid by
(across._arm); the copy of the flat stretch goes about it, the copy of the upright stretch about the upright.

The five steps (the numbers of frames are the same for the three fractals and the three ways):
    0  one frame: the last picture of slide 2
    1  the picture goes close to the middle bulb, the eye looking nearly along its spine; the seam (red) and its label
    2  the seam goes while the eye goes round to the bulb's side; the flat edge from the 45 bulb to the 90 bulb and
       the arm (red), the two bulbs' labels; then the copy goes up about the arm (all four of them do, up and down)
    3  the same stretch of the upright copy's edge and the upright (red); its copy comes down about the upright; the
       two copies meet in the 45 bulb, and its label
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
    2: (('stretch', 10), ('copy', 14), ('hold', 2)),
    3: (('second', 14), ('label', 3)),
    4: (('out', 12), ('every', 10), ('label', 3)),
}
BOARD = C.Board(PARTS)
CUT_HIGH = 470.0                     # how high the middle bulb with its two 90 bulbs stands in the close picture (picture points)
NEAR_MOST = 4.0                      # the close picture is at most this many times as large as the picture of the whole fractal
EYE_CUT = (14.0, 14.0)               # the eye that looks at the seam: (degrees off the spine's direction, degrees above the plate)
EYE_LINES = (38.0, 30.0)             # the eye that looks at the stretches of edge and at their copies
REACH = 1.25                         # the arm and the upright are drawn this many times as long as the arm is from the middle to a 90 bulb
SEAM = (1, 1)                        # the seam that is drawn, and the quarter of the line that is marked red: (the side of the flat bulb, 1 the vertical bulb on top)
WIDE = 3.0                           # how wide a red stretch of edge and its copy are drawn (picture points)
AXIS_WIDE = 1.6                      # ... and the line a copy goes about
SLACK = 0.03                         # a red stretch is hidden where a solid is nearer to the eye by more than this (units): the bulbs that hang on it are not
MOVING_MESH = AC.FIN_MESH / 2.0      # a line across on its way: the 3D view's surface of its body takes every second of the places it takes at rest
DEPTH = 1                            # the bulbs that get a line here: those of the flat fractal (across.bulbs_of)
TAG = 'cy'                           # the name the labels' places are kept under
VERSION = 'cy 5'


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
    """what frame i shows: 'near', 'over' (the view); 'arm', 'up': how far the copies of the flat stretches (about
    the arm) and of the upright ones (about the upright) have come (None: not there; across.put's turn); 'all': the
    share of the other bulbs' lines that are there, the largest bulb's first (None: none); how strong the red lines
    are: 'seam'; 'axis' (the arm, the upright), 'src' (the stretch of the flat edge, of the upright copy's edge) and
    'copy' (the copy of each), of the marked quarter; and the labels"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'near': 1.0, 'over': 1.0, 'arm': None, 'up': None, 'all': None, 'seam': 0.0, 'axis': (0.0, 0.0), 'src': (0.0, 0.0), 'copy': (0.0, 0.0), 'labels': {}}
    if n == 0: st.update(near=0.0)
    elif n == 1:
        st.update(near=t if name == 'closer' else 1.0, over=0.0, seam=0.0 if name == 'closer' else (t if name == 'seam' else 1.0))
        if name == 'label': st['labels'] = {'seam': t}
    elif n == 2:
        if name == 'stretch': gone = max(0.0, 1.0 - j / 3.0); st.update(over=t, seam=gone, axis=(t, 0.0), src=(t, 0.0)); st['labels'] = {'seam': gone}
        else:
            come = min(1.0, j / 3.0) if name == 'copy' else 1.0
            st.update(arm=C.ease(t) if name == 'copy' else 1.0, axis=(1.0, 0.0), src=(1.0, 0.0), copy=(1.0, 0.0)); st['labels'] = {'e90': come, 'e45': come}
    elif n == 3:
        come = min(1.0, j / 3.0) if name == 'second' else 1.0
        st.update(arm=1.0, up=C.ease(t) if name == 'second' else 1.0, axis=(1.0 - come, come), src=(1.0, come), copy=(1.0, 1.0))
        st['labels'] = {'e90': 1.0 - come, 'e45': 1.0 - come} if name == 'second' else {'half': t}
    else:
        st.update(arm=1.0, up=1.0)
        if name == 'out': gone = max(0.0, 1.0 - j / 3.0); st.update(near=1.0 - t, axis=(0.0, gone), src=(gone, gone), copy=(gone, gone)); st['labels'] = {'half': gone}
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


def stretch(Sc, low, turn):
    """of the marked quarter (SEAM): the stretch of edge from the 90 bulb to the 45 bulb that a half of the line is a
    copy of (low: the flat edge's, next to the flat 90 bulb; the upright copy's, next to the vertical bulb), where
    its copy is when it has come `turn` of its way (0: the stretch itself) -> (plate places, heights)"""
    return AC.half_line(Sc, (Sc.G['mid'],), SEAM[0], SEAM[1], low, turn, n=33)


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
            # the lines the copies go about run inside the solid: they are drawn through it
            if st['axis'][0] > 0: Sc.curve(img, arm_line(So), 0.0, skin.RED, AXIS_WIDE, st['axis'][0], slack=1e9)
            if st['axis'][1] > 0:
                Mid = complex(So['_chart']['M']); far = REACH * abs(So['R'][1] - Mid); t = np.linspace(-REACH, REACH, 41)
                Sc.curve(img, np.full(len(t), Mid), t / REACH * far, skin.RED, AXIS_WIDE, st['axis'][1], slack=1e9)
            # of the marked quarter: the stretch of edge each half is a copy of, and the copy where it is on its way
            for low, src, cp, turn in ((True, st['src'][0], st['copy'][0], st['arm']), (False, st['src'][1], st['copy'][1], st['up'])):
                if src > 0: q, h = stretch(Sc, low, 0.0); Sc.curve(img, q, h, skin.RED, WIDE, src, slack=SLACK)
                if cp > 0 and turn: q, h = stretch(Sc, low, turn); Sc.curve(img, q, h, skin.RED, WIDE, cp, slack=SLACK)
        except Exception:
            if k != custom.K: raise
    if labels:
        for name, strong in st['labels'].items():
            L = label(k, name); B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)
    return img


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
TEXT = {'seam': S.LABEL_SEAM, 'e90': S.LABEL_90, 'e45': S.LABEL_45, 'half': S.LABEL_HALF, 'across': S.LABEL_ACROSS}
_labels = {}


def _long(G, So, q):
    """how long the side bulb q of the middle bulb is (units): its spine's length, or, for a bulb too small to have a
    spine of its own, as long as a bulb of its many places of the grid is"""
    if int(q) in G['bodies']: return float(G['bodies'][int(q)]['long'])
    nums = AC._rooted(G, G['mid'], So); kid = So['kid'][G['full']]
    return 1.3 * G['step'] * math.sqrt(max(1, int(np.count_nonzero(G['inside'] & (kid == nums.index(int(q)))))))


def _on_bulbs(G, So):
    """for the labels, of the marked quarter: the flat 90 bulb and the flat 45 bulb of the marked stretch of edge
    -> [(the bulb's root, the direction out of the middle bulb there, the bulb's length)] (the 45 bulb's: None if the
    edge shows no bulb there)"""
    mid = G['mid']; Bd = G['bodies'][mid]; R = complex(So['R'][SEAM[0]]); Mid = complex(So['_chart']['M']); near = skin.SAME_AT * G['step']
    q90 = [int(q) for q, at, kind in Bd['kids'] if kind == 'side' and abs(at - R) <= near]
    out = [(R, (R - Mid) / abs(R - Mid), float(G['bodies'][q90[0]]['long']) if q90 and q90[0] in G['bodies'] else 0.12 * abs(R - Mid)), None]
    rows = So['kids']; nums = AC._rooted(G, mid, So); qi = [tuple(e) for e in So['secs']].index(((1 if SEAM[1] > 0 else 0), SEAM[0]))
    at45 = [i for i in range(len(nums)) if int(rows['quarter'][i]) == qi and abs(float(rows['lam'][i]) - 0.5) <= AC.HALF_NEAR]
    if at45:
        i = min(at45, key=lambda i: abs(float(rows['lam'][i]) - 0.5)); nz = complex(rows['ns'][i])
        out[1] = (complex(rows['at'][i]), nz / abs(nz), _long(G, So, nums[i]))
    return out


def _anchor(k, name, v):
    """where a label's line begins (drawn points): on the seam, halfway; on the flat 90 bulb and on the flat 45 bulb
    of the marked stretch; on the 45 bulb of the middle bulb's line across; on that line, halfway up. (A middle bulb
    without a line across: on its spine.)"""
    G = W.geo(k); Bd = G['bodies'][G['mid']]; So = _src(G); Sc = W.Scene(k, v); Sc.swell_to(1.0)
    try:
        if So is None: raise ValueError('no line across')
        if name == 'seam': q, h = seam(Sc); return [v.ppts(np.array([q[i]]), h[i])[0] for i in (4, 3, 5)]
        if name in ('e90', 'e45'):
            on = _on_bulbs(G, So)[0 if name == 'e90' else 1]
            if on is None: q, h = stretch(Sc, True, 0.0); Mid = complex(So['_chart']['M']); return [v.ppts(np.array([Mid + (complex(q[-1]) - Mid) * r]), 0.0)[0] for r in (1.03, 1.0, 1.06)]
            return [v.ppts(np.array([on[0] + on[1] * f * on[2]]), 0.0)[0] for f in (0.5, 0.3, 0.7)]
        q, h = AC.ring(Sc, (G['mid'],), SEAM[0], SEAM[1]); n = len(q) // 2
        if name == 'half':
            # the 45 bulb of the line: the side bulb of the marked quarter whose root stands nearest the ring's middle
            m3 = np.array([q[n].real, q[n].imag, h[n]]); ps = [p for p in AC.pieces(Sc, (G['mid'],)) if p['q'] is not None and p['tag'][2:4] == (SEAM[0], SEAM[1])]
            best = min(ps, key=lambda p: float(np.linalg.norm(p['set'][4] - m3))) if ps else None
            if best is not None and float(np.linalg.norm(best['set'][4] - m3)) <= 0.05 * float(np.hypot(np.abs(np.diff(q)), np.diff(h)).sum()):
                at, e_out = best['set'][4], best['set'][6]; far = _long(G, So, best['q']) * best['set'][8]
                return [v.ppts(np.array([complex(x[0], x[1])]), x[2])[0] for x in (at + e_out * f * far for f in (0.5, 0.3, 0.7))]
            return [v.ppts(np.array([q_[len(q_) // 2]]), h_[len(q_) // 2])[0] for q_, h_ in (AC.ring(Sc, (G['mid'],), SEAM[0], SEAM[1], rho=r) for r in (1.03, 1.0, 1.06))]
        return [v.ppts(np.array([q[i]]), h[i])[0] for i in (n, len(q) // 3, 2 * len(q) // 3)]
    except Exception:
        if So is not None and k != custom.K: raise
        return [v.ppts(W.along_line(Bd, np.array([f * Bd['long']]))[0], W.PLATE / 2.0)[0] for f in (0.3, 0.5, 0.7)]


def _find(k):
    """every label's place, found once on the frame in which what it names is whole (by more.py's rule: the shortest
    line to a place where the words have white ground, and off the labels the same frame has already)"""
    out = {}; taken = {}
    for name, step, part in (('seam', 1, 'seam'), ('e45', 2, 'hold'), ('e90', 2, 'hold'), ('half', 3, 'second'), ('across', 4, 'every')):
        i = BOARD.last_of(step, part); st = state(i); img = picture(k, st, labels=False); anchors = _anchor(k, name, view(k, st['near'], st['over']))
        L = custom.label(k, M.white_place(img, anchors, TEXT[name], taken=taken.get(i, ()), gauge=False), anchors, TEXT[name])
        taken.setdefault(i, []).append(L)
        out[name] = {'text': L['text'], 'frm': list(L['frm']), 'to': list(L['to']), 'side': L['side']}
    return out


def label(k, name):
    """a label's place: kept in cache\\<TAG>_labels_<k>.json (a file of its own for each way of standing bulbs upright
    but the first), so that every process draws it at the same place"""
    if (k, W.WAY) not in _labels:
        sig = '%s|%s|%r|%r|%d' % (VERSION, W._sig(k), sorted(TEXT.items()), sorted(PARTS.items()), W.WAY) + W.way_sig(W.WAY)
        _labels[(k, W.WAY)] = C.kept_labels(TAG + C.way_tag(W.WAY), k, sig, lambda: _find(k))
    return _labels[(k, W.WAY)][name]


def prepare(k):
    """before the frames are drawn by several processes: the solid's pieces and the labels' places are worked out once"""
    G = W.geo(k); _src(G); [label(k, name) for name in TEXT]
