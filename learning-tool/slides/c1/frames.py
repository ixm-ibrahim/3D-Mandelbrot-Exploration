# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 1, "what we expect": vertical bulbs and the line across. Run by
cslide.py (one folder up):

    python ..\\cslide.py c1               the whole slide          python ..\\cslide.py c1 --only 0,9,31    a first look

Every frame is placed by hand, with wish.py (the vertical bulbs, by approach 3, which slide 2 tells) and across.py
(the line across; its head tells the rule in full): nothing here follows a rule of squaring. A bulb has three lines
through its middle, its spine, its arm and its upright, and what stands beside one of them in the flat picture
stands the same way all round it, a quarter on. About the spine that gives the vertical bulbs; about the arm and
about the upright it gives the line across: each takes the flat edge from its 90 bulb to the 45 bulb. What the
bodies swell into is part B's shape (over each place as high as the place is far from the edge).

The six steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal from straight above
    1  the spines of the bodies of the spine come in (the bodies that follow one another end to end from the middle
       one), with a dot at each end; then the middle bulb's arm (red); the eye comes down and close to the middle
       bulb, a little off its spine's direction (from straight along it the arm and the upright would be drawn on
       each other); the middle bulb's upright grows (red); then the three labels
    2  the labels, the arm and the upright go while the picture goes back to the whole fractal; the upright surfaces
       grow from the spines, upward and downward; then the label at the middle body's surface
    3  that label goes; of every body of the spine a second copy, with all that hangs on its sides, rotates up about
       the body's spine until it stands in the surface; then its label
    4  the surfaces, the spines and the label go while the picture goes close to the middle bulb, its arm and
       its upright red again; a quarter about the arm: the flat edge round each xy bulb goes up and down; then a
       quarter about the upright: the same edge round each xz bulb goes to either side; the two meet in the 45 bulbs
    5  the picture goes back to the whole fractal, with the line across on every bulb; the flat fractal and all
       that stands on it swell together; then the labels at a vertical bulb and at the line across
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
import skin
import across as AC

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('lines', 7), ('arm', 5), ('eye', 12), ('upright', 5), ('label', 3)),
    2: (('out', 8), ('surfaces', 10), ('label', 3)),
    3: (('rotate', 22), ('label', 3)),
    4: (('closer', 10), ('arm', 12), ('upright', 12)),
    5: (('out', 10), ('swell', 16), ('label', 3)),
}
BOARD = C.Board(PARTS)
EYE_TOP, EYE_LOW = 90.0, float(W.EYE)
SURFACE_LEAST = 0.1                  # bodies of the spine with a line shorter than this get no surface drawn (their copies stand up all the same)
POINTED = 1.0                        # what the solids swell into (wish.Scene.swell_to): 1 part B's shape, 0 the rounded bodies made by hand
APPROACH = skin.WAY                  # how a bulb is stood upright (wish.WAYS): approach 3, which slide 2 tells
CUT_HIGH = 470.0                     # how high the middle bulb with its two 90 bulbs stands in the close picture (picture points)
NEAR_MOST = 4.0                      # the close picture is at most this many times as large as the picture of the whole fractal
EYE_LINES = (38.0, 30.0)             # the eye of the close picture: (degrees off the spine's direction, degrees above the plate)
REACH = 1.25                         # the arm and the upright are drawn this many times as long as the arm is from the middle to a 90 bulb
# While a line across is on its way or swells, the patches of its body change from frame to frame, so a page holds the
# body once for every such frame (cslide.blends). The 3D view's surface of the body is coarser in those frames:
MOVING_MESH = AC.FIN_MESH / 2.0      # on its way: every second of the places it takes at rest
SWELL_MESH = AC.FIN_MESH / 3.0       # while everything swells: every third
SWELL_LEVELS = 8                     # the line across swells in so many levels (each frame of a swell would hold its own pieces of every line)
VERSION = 'c1 with the line across 6'


def _src(G):
    """the middle bulb's arm and middle (across.src) -> None: it has no line across (a fractal of the reader's own
    whose middle bulb shows no bulbs over and under its middle)"""
    if '_c1_src' not in G:
        try: G['_c1_src'] = AC.src(G, G['mid'], APPROACH)
        except Exception: G['_c1_src'] = None
    return G['_c1_src']


def arm_line(G):
    """the middle bulb's arm as it is drawn (plate places): the bulb's own line from one 90 bulb through the middle to
    the other (arms.py: straight on the Basilica, a slow S on Twisted), carried on straight past either bulb until it
    is REACH times as long. A bulb without arms (a fractal of the reader's own): the two straight stretches from the
    middle. None: the bulb has no line across. Its second half goes to the 90 bulb So['R'][1]"""
    So = _src(G)
    if So is None: return None
    if '_c1_arm' not in G:
        Mid = So['M']; t = np.linspace(-REACH, REACH, 41); z = np.where(t >= 0, Mid + t * (So['R'][1] - Mid), Mid - t * (So['R'][-1] - Mid))
        try:
            import arms as AR
            K = W.pairs(G, G['mid']); row = (len(K['x']) - 1) // 2; A = AR.of(G, G['mid'], [row]) if K is not None else None
            if A and row in A:
                a = A[row] if abs(A[row][-1] - So['R'][1]) <= abs(A[row][0] - So['R'][1]) else A[row][::-1]; more = np.linspace(0.0, REACH - 1.0, 9)[1:]

                def on(e, before): d = (e - before) / max(abs(e - before), 1e-12); return e + more * abs(e - Mid) * d
                z = np.r_[on(a[0], a[2])[::-1], a, on(a[-1], a[-3])]
        except Exception: pass                                               # (its arms are not found: the straight stretches)
        G['_c1_arm'] = z
    return G['_c1_arm']


def view(k, near, el=EYE_LOW):
    """the view. near: 0 the whole fractal, the eye el degrees above the plate; 1 close to the middle bulb, seen from
    the side (EYE_LINES). Between them the picture and the eye go evenly."""
    f = W.fit(k)
    if near <= 0: return W.View(k, el)
    G = W.geo(k); mid = G['mid']; So = skin.source(G, mid); tp = skin.top_pair(G, mid); e = C.ease(near)
    high = 2.0 * (abs(tp[0]['HANG']) + G['bodies'][tp[0]['q']]['long']); most = min(NEAR_MOST * f[0], CUT_HIGH / high); pxu = f[0] * (most / f[0]) ** e
    c = complex(f[1][0], f[1][1]); c = c + (So['M'] - c) * e
    az = (skin.along(G, mid) + 180.0) % 360.0 - 180.0 + EYE_LINES[0]                # from the whole picture's eye (0) the shorter way round
    return W.View(k, el + (EYE_LINES[1] - el) * e, pxu=pxu, centre=(c.real, c.imag), az=az * e)


def state(i):
    """what frame i shows: the eye's height over the whole fractal 'el' and how close the picture is ('near'); how far the copy is rotated
    up ('turn'; None: no copy); how swollen everything is ('a'); how strong the spines, the dots, the surfaces are
    drawn and how far those have grown; how strong the middle bulb's arm and upright are drawn ('arm_line',
    'up_line', 'up_grown'); how far the halves of the line across about the arm and about the upright have come
    ('arm', 'up': None: not there; across.put's turn); 'all': the line on every bulb; 'ring': how strong the red
    lines are where the line across runs; and the labels"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'el': EYE_LOW, 'near': 0.0, 'turn': None, 'a': 0.0, 'lines': 0.0, 'dots': 0.0, 'walls': 0.0, 'grown': 1.0, 'arm_line': 0.0, 'up_line': 0.0, 'up_grown': 1.0,
          'arm': None, 'up': None, 'all': False, 'ring': 0.0, 'labels': {}}
    if n == 0: st.update(el=EYE_TOP)
    elif n == 1:
        st.update(el=EYE_TOP, lines=1.0, dots=1.0)
        if name == 'lines': st.update(lines=t, dots=t)
        elif name == 'arm': st.update(arm_line=t)
        elif name == 'eye': st.update(near=t, arm_line=1.0)
        else:
            st.update(near=1.0, arm_line=1.0, up_line=1.0, up_grown=C.ease(t) if name == 'upright' else 1.0)
            if name == 'label': st['labels'] = {'line': t, 'arm': t, 'upright': t}
    elif n == 2:
        st.update(lines=1.0, dots=1.0, walls=1.0)
        if name == 'out':
            gone = max(0.0, 1.0 - j / 3.0); st.update(near=1.0 - t, walls=0.0, arm_line=gone, up_line=gone); st['labels'] = {name_: gone for name_ in ('line', 'arm', 'upright')}
        elif name == 'surfaces': st.update(grown=C.ease(t))
        else: st['labels'] = {'surface': t}
    elif n == 3:
        st.update(lines=1.0, walls=1.0, turn=C.ease(t) if name == 'rotate' else 1.0, dots=max(0.0, 1.0 - j / 3.0) if name == 'rotate' else 0.0)
        if name == 'rotate': st['labels'] = {'surface': max(0.0, 1.0 - j / 3.0)}
        else: st['labels'] = {'copy': t}
    elif n == 4:
        st.update(turn=1.0, near=1.0)
        if name == 'closer':
            st.update(near=t, lines=1.0 - t, walls=1.0 - t, arm_line=1.0 if t >= 0.5 else 0.0, up_line=1.0 if t >= 0.5 else 0.0); st['labels'] = {'copy': max(0.0, 1.0 - j / 3.0)}
        elif name == 'arm': st.update(arm=C.ease(t), arm_line=1.0, up_line=1.0, ring=1.0)
        else: st.update(arm=1.0, up=C.ease(t), arm_line=1.0 if t < 1 else 0.0, up_line=1.0 if t < 1 else 0.0, ring=1.0)
    else:
        st.update(turn=1.0, arm=1.0, up=1.0, all=True)
        if name == 'out': st.update(near=1.0 - t)
        else:
            st.update(a=C.ease(t) if name == 'swell' else 1.0)
            if name == 'label': st['labels'] = {'bulb': t, 'across': t}
    return st


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    Sc = W.Scene(k, view(k, st['near'], st['el'])); Sc.way = APPROACH; Sc.swell_to(POINTED); G = Sc.G; Sc.flat(st['a']); mid = G['mid']; So = _src(G)
    if st['turn'] is not None and st['turn'] > 0:
        for b in W.spine(G): Sc.copy((b,), st['turn'], st['a'])
    try:
        if So is None: pass
        elif st['all']:
            a = st['a']; between = 0.0 < a < 1.0
            if between: a = (min(int(a * SWELL_LEVELS), SWELL_LEVELS - 1) + 0.5) / float(SWELL_LEVELS)
            AC.put_all(Sc, a, mesh={int(ch[-1]): SWELL_MESH for ch in AC.bulbs_of(G, APPROACH)} if between else None)
        else:
            for turn, halves in ((st['arm'], (True,)), (st['up'], (False,))):
                if turn is not None: AC.put(Sc, (mid,), a=st['a'], turn=turn, halves=halves, mesh=AC.FIN_MESH if turn >= 1.0 else MOVING_MESH)
    except Exception:
        if k != custom.K: raise              # a fractal of the reader's own on which across.py cannot lay the line goes without it
    img = B.frame(); img.alpha_composite(Sc.image()); walls = W.surfaces(G, SURFACE_LEAST)
    if st['walls'] > 0:
        for zz, reach, ids in walls: Sc.wall_on(img, zz, -reach, reach, st['walls'], st['grown'])
    if st['lines'] > 0 or st['dots'] > 0:
        for zz, reach, ids in walls:
            Sc.curve(img, zz, W.PLATE / 2.0 + 0.002, W.LINE, 2.2, st['lines'], slack=W.PLATE)
            for b in ids:
                for q in (W.drawn(G['bodies'][b])[0], W.drawn(G['bodies'][b])[-1]): Sc.dot(img, q, W.PLATE / 2.0 + 0.002, W.LINE, 3.6, st['dots'], slack=W.PLATE)
    if So is not None:
        # the arm and the upright run inside the solid: they are drawn through it
        Mid = So['M']; far = REACH * abs(So['R'][1] - Mid); t = np.linspace(-REACH, REACH, 41)
        if st['arm_line'] > 0: Sc.curve(img, arm_line(G), 0.0, skin.RED, 2.6, st['arm_line'], slack=1e9)
        if st['up_line'] > 0: Sc.curve(img, np.full(len(t), Mid), t / REACH * far * st['up_grown'], skin.RED, 2.6, st['up_line'], slack=1e9)
        try:
            for side, top in ((1, 1), (1, -1), (-1, 1), (-1, -1)) if st['ring'] > 0 else ():
                q, h = AC.ring(Sc, (mid,), side, top, a=st['a']); Sc.curve(img, q, h, skin.RED, 1.6, st['ring'], slack=0.02)
        except Exception:
            if k != custom.K: raise
    if labels:
        for name, strong in st['labels'].items():
            L = label(k, name); B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)
    return img


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
TEXT = {'line': S.LABEL_LINE, 'arm': S.LABEL_ARM, 'upright': S.LABEL_UPRIGHT, 'surface': S.LABEL_SURFACE, 'copy': S.LABEL_COPY, 'bulb': S.LABEL_BULB, 'across': S.LABEL_ACROSS}
_labels = {}


def _anchor(k, name, v):
    """where a label's line begins (drawn points): on the middle body's spine a third of the way along; on its arm
    and at the top of its upright; at the upper rim of its surface; at the top of its upright copy; on its line
    across, halfway up. (A middle bulb without a line across: its arm, its upright and its line across are not
    drawn, and their labels stand at the spine.)"""
    G = W.geo(k); Bd = G['bodies'][G['mid']]; So = _src(G)
    if name == 'line' or (So is None and name in ('arm', 'upright', 'across')): return [v.ppts(W.along_line(Bd, np.array([f * Bd['long']]))[0], W.PLATE / 2.0)[0] for f in (0.3, 0.5, 0.7)]
    if name == 'arm': z = arm_line(G); n = len(z); return [v.ppts(z[int(round((n - 1) * (0.5 + 0.5 * f / REACH))):][:1], W.PLATE / 2.0)[0] for f in (0.6, 0.8, 1.0)]
    if name == 'upright': return [v.ppts(np.array([So['M']]), f * REACH * abs(So['R'][1] - So['M']))[0] for f in (0.8, 0.9, 1.0)]
    if name == 'surface':
        zz, reach, ids = next(w for w in W.surfaces(G, SURFACE_LEAST) if G['mid'] in w[2])
        return [v.ppts(np.array([zz[int(f * (len(zz) - 1))]]), reach)[0] for f in (0.35, 0.5, 0.65)]
    Sc = W.Scene(k, v); Sc.way = APPROACH; Sc.swell_to(POINTED)
    if name == 'copy': q, h = W.top_of(G, G['mid'], Sc, 0.0); return [v.ppts(np.array([q]), h * 0.985)[0]]
    if name == 'across':
        try: q, h = AC.ring(Sc, (G['mid'],), 1, 1); return [v.ppts(np.array([q[i]]), h[i])[0] for i in (len(q) // 2, len(q) // 3, 2 * len(q) // 3)]
        except Exception:
            if k != custom.K: raise
            return _anchor(k, 'line', v)
    q, h = W.top_of(G, G['mid'], Sc, 1.0); return [v.ppts(np.array([q]), h)[0]]      # the bulb as it stands when swollen


def _find(k):
    """every label's place, found once on the frame in which what it names is whole (by more.py's rule: the shortest
    line to a place where the words have white ground)"""
    out = {}; taken = {}
    for name, step, part in (('line', 1, 'upright'), ('arm', 1, 'upright'), ('upright', 1, 'upright'), ('surface', 2, 'surfaces'), ('copy', 3, 'rotate'), ('bulb', 5, 'swell'), ('across', 5, 'swell')):
        st = state(BOARD.last_of(step, part)); img = picture(k, st, labels=False)
        anchors = _anchor(k, name, view(k, st['near'], st['el']))  # the labels of one step keep clear of each other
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
    G = W.geo(k); _src(G); [label(k, name) for name in TEXT]
