# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 3, "two points across the body's own line". Run by cslide.py:

    python ..\\cslide.py c3               the whole slide          python ..\\cslide.py c3 --only 0,18,40    a first look

What is kept is worked out by rules.py (rule 1: part B's two points and reset, the two points on the line across the
own line of the body the spot lies in). Nothing of that is drawn by hand; the lines and the upright surfaces are
slide 1's.

The point the slide follows (chosen): the point of the middle body's upright surface where the middle of the bulb
stands that stands highest on that body in slide 1's second copy (wish.top_bulb). Where that middle stands over the
middle of the fractal (Basilica), one iteration moves its two flat points onto one place: there a point of the bulb
beside its middle is taken (ASIDE).

The six steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal as a plate, the lines and the upright surfaces of the spine, from the lowered eye
    1  the point comes in with the dashed line down to its spot; its sphere and its circle; the two flat points on
       the line across the body's line; its label
    2  the label goes; two copies of the point slide down the quarter circles to the two flat points; the label
    3  the point and all that belongs to it go; what the rule keeps of the surfaces grows from the lines upward and
       downward (rules.stood)
    4  the surfaces go while the eye rises to straight above; two arrows grow from the two flat points of the chosen
       point to the places one iteration moves them to; the picture comes closer to those two places; they are joined,
       and the place half way between them gets a ring, dark if it lies in the flat fractal, red if not; its label
    5  what step 4 laid on goes; the picture goes back to the whole fractal while the eye comes down again; it changes
       into the 3D shape of the rule (rules.solid)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
from PIL import Image, ImageDraw
import base as B
import more as M
import wish as W
import rules as R
import cslide as C

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('point', 6), ('sphere', 6), ('two', 5), ('label', 3)),
    2: (('rotate', 16), ('label', 3)),
    3: (('clear', 4), ('fill', 16), ('hold', 2)),
    4: (('eye', 12), ('move', 8), ('closer', 12), ('label', 3)),
    5: (('eye', 13), ('shape', 10), ('hold', 2)),
}
BOARD = C.Board(PARTS)
EYE_TOP, EYE_LOW = 90.0, float(W.EYE)
SURFACE_LEAST = 0.1                  # as slide 1: bodies of the spine with a shorter line get no surface drawn
BALL = 0.30                          # how strong the sphere is drawn (faint: the fractal shows through)
ASIDE = 0.035                        # see chosen()
NEAR_APART = 120.0                   # step 4's close view: the two moved places are this many picture points apart,
NEAR_MOST = 5.0                      # but the picture is at most this many times as large as the whole one
VERSION = 'c3 5'


def facts_hold(k):
    """do the counts of rules.py fit what the lines say about fractal k? Stops if not."""
    share = R.stood(k)['bulbs']
    if k in S.WHOLE_COPY and share < S.WHOLE_LEAST: raise SystemExit('fractal %d: only %.1f%% of the second copy\'s bulbs stand with two points; the lines say all' % (k, 100 * share))
    if k in S.BODIES_ONLY and share > S.NONE_MOST: raise SystemExit('fractal %d: %.1f%% of the second copy\'s bulbs stand with two points; the lines say none' % (k, 100 * share))
    T = chosen(k); G = W.geo(k)
    if k in S.WHOLE_COPY and not (T['new_in'] and T['kept'] and T['new_off'] <= 2 * G['step']):
        raise SystemExit('fractal %d: the chosen point does not hop onto a line in the flat fractal and stay; step 4 says it does' % k)
    if k in S.BODIES_ONLY and (T['new_in'] or T['kept']): raise SystemExit('fractal %d: the chosen point hops into the flat fractal or is kept; step 4 says neither' % k)
    if k in S.FLOWN and T['hops'] != S.FLOWN[k]: raise SystemExit('fractal %d: the chosen point has flown off after %d iterations; step 4 says %d' % (k, T['hops'], S.FLOWN[k]))


_chosen = {}


def chosen(k):
    """the point the slide follows: a point of the middle body's upright surface where wish.top_bulb's bulb should
    stand. 'q' the place of the line under it, 'h' its height, 'n' the direction across the line there AS THE RULE HAS
    IT (rules.across), on the bulb's side; 'p' and 'm' its two flat points (p the one in the bulb); 'fp' and 'fm' where
    one iteration moves those; 'new' the place half way between them, where the reset puts the fresh sphere;
    'new_in': whether that place lies in the flat fractal; 'new_off': how far it is from the line of the body it lies in;
    'kept': whether the rule keeps the point; 'hops': after how many iterations it has flown off if not"""
    if k not in _chosen:
        G = W.geo(k); T = dict(W.top_bulb(G)); rot = B._rot(k); c = complex(B.F[k]['c']); Bm = G['bodies'][G['mid']]; side = T['n']

        def two(q):
            d = complex(R.look(G, R.across(k), np.array([q]), 1j)[0]); n = d if (d * side.conjugate()).real >= 0 else -d
            p, m = q + T['h'] * n, q - T['h'] * n; return n, p, m, ((p / rot) ** 2 + c) * rot, ((m / rot) ** 2 + c) * rot
        n, p, m, fp, fm = two(T['q'])
        if abs(fp - fm) < 1e-6:
            # the bulb's middle stands over the middle of the fractal, where the two flat points are moved onto one
            # place: a point of the bulb beside its middle shows more
            s_ = float(W.chart(Bm, np.array([T['q']]))[0][0]); T['q'] = complex(W.on_line(Bm, np.array([s_ + ASIDE]))[0][0]); n, p, m, fp, fm = two(T['q'])
        lab = int(R.look(G, G['full'], np.array([p]), 0)[0])
        if not (bool(R.look(G, G['inside'], np.array([p]), False)[0]) and G['bodies'][T['body']]['member'][lab]):
            raise SystemExit('fractal %d: the point followed does not stand in the bulb' % k)
        T.update(n=n, p=p, m=m, fp=fp, fm=fm, flat=p)
        P = R.path(k, T['q'], T['h']); T['new'] = complex(P[1][0]); T['kept'] = len(P) == R.NIT_STOOD + 1; T['hops'] = len(P) - 1
        assert abs(T['new'] - (fp + fm) / 2.0) < 1e-9
        T['new_in'] = bool(R.look(G, G['inside'], np.array([T['new']]), False)[0])
        lab = int(R.look(G, G['full'], np.array([T['new']]), 0)[0])
        while lab and lab not in G['bodies']: lab = int(G['parent'][lab])
        T['new_off'] = float(abs(W.chart(G['bodies'][lab], np.array([T['new']]))[1][0])) if lab in G['bodies'] else float('inf')
        _chosen[k] = T
    return _chosen[k]


def state(i):
    """what frame i shows"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'el': EYE_LOW, 'walls': 1.0, 'lines': 1.0, 'point': 0.0, 'ball': 0.0, 'two': 0.0, 'arc': None, 'sheet': 0.0, 'above': 0.0, 'moved': 0.0, 'half': 0.0, 'near': 0.0,
          'solid': 0.0, 'labels': {}}
    if n == 1:
        st.update(point=t if name == 'point' else 1.0, ball=0.0 if name == 'point' else (t if name == 'sphere' else 1.0),
                  two=1.0 if name == 'label' else (t if name == 'two' else 0.0))
        if name == 'label': st['labels'] = {'point': t}
    elif n == 2:
        st.update(point=1.0, ball=1.0, two=1.0, arc=C.ease(t) if name == 'rotate' else 1.0)
        if name == 'rotate': st['labels'] = {'point': max(0.0, 1.0 - j / 3.0)}
        else: st['labels'] = {'rotated': t}
    elif n == 3:
        gone = 1.0 - t if name == 'clear' else 0.0
        st.update(point=gone, ball=gone, two=gone, arc=1.0 if name == 'clear' else None, sheet=0.0 if name == 'clear' else (C.ease(t) if name == 'fill' else 1.0))
        if name == 'clear': st['labels'] = {'rotated': gone}; st['arc_strong'] = gone
    elif n == 4:
        st.update(sheet=1.0, el=EYE_LOW + (EYE_TOP - EYE_LOW) * C.ease(t) if name == 'eye' else EYE_TOP, walls=1.0 - t if name == 'eye' else 0.0,
                  above=0.0 if name == 'eye' else 1.0, moved=0.0 if name == 'eye' else (C.ease(t) if name == 'move' else 1.0),
                  near=t if name == 'closer' else (1.0 if name == 'label' else 0.0), half=1.0 if name == 'label' else (max(0.0, (j - c + 4) / 3.0) if name == 'closer' else 0.0))
        if name == 'label': st['labels'] = {'new': t}
    elif n == 5:
        u = max(0.0, (j - 3) / float(c - 3)) if name == 'eye' else 1.0; gone = max(0.0, 1.0 - j / 3.0) if name == 'eye' else 0.0      # what step 4 laid on goes first, then the eye moves
        st.update(sheet=1.0, walls=0.0, lines=1.0 if name == 'eye' else 0.0, el=EYE_TOP + (EYE_LOW - EYE_TOP) * C.ease(u), above=gone, moved=1.0, half=1.0, near=1.0 - u,
                  solid=0.0 if name == 'eye' else (C.ease(t) if name == 'shape' else 1.0))
        if name == 'eye': st['labels'] = {'new': gone}
    return st


_solids = {}


def solid_frame(k):
    """the 3D shape of the rule from the lowered eye, as a whole frame (drawn size)"""
    if k not in _solids: img = B.frame(); img.alpha_composite(R.solid(k, W.View(k, EYE_LOW))); _solids[k] = img
    return _solids[k]


def quarter(T, f, side):
    """a place on the quarter circle from the point (f = 0) down to its flat point on one side (f = 1): (plate place, height)"""
    a = np.asarray(f, float) * math.pi / 2.0; return T['q'] + side * T['h'] * np.sin(a) * T['n'], T['h'] * np.cos(a)


def view(k, el, near=0.0):
    """the view: near 0 the whole fractal, 1 close to the two places the flat points are moved to (the place half way
    between them in the middle of the frame); between them the picture grows evenly"""
    if near <= 0: return W.View(k, el)
    f = W.fit(k); T = chosen(k); e = C.ease(near); most = min(NEAR_MOST, NEAR_APART / (abs(T['fp'] - T['fm']) * f[0]))
    c = complex(f[1][0], f[1][1]); c = c + (T['new'] - c) * e; return W.View(k, el, pxu=f[0] * max(1.0, most) ** e, centre=(c.real, c.imag))


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    if st['solid'] >= 1: return solid_frame(k).copy()
    v = view(k, st['el'], st['near']); Sc = W.Scene(k, v); G = Sc.G; T = chosen(k); rot = v.rot; Sc.flat(0.0)
    if st['sheet'] > 0 and st['el'] < 89.5:
        Hh, top = W.stood_high(k); mask = R.stood(k)['mask'] & (Hh <= st['sheet'] * top + 1e-6)
        for b in W.spine(G): Sc.copy((b,), 1.0, 0.0, only=mask)
    img = B.frame(); img.alpha_composite(Sc.image()); walls = W.surfaces(G, SURFACE_LEAST)
    if st['walls'] > 0:
        for zz, reach, ids in walls: Sc.wall_on(img, zz, -reach, reach, st['walls'])
    if st['lines'] > 0:
        for zz, reach, ids in walls: Sc.curve(img, zz, W.PLATE / 2.0 + 0.002, W.LINE, 2.2, st['lines'], slack=10.0)
    z0 = T['q'] / rot                                                         # base's pieces take places of the fractal's own plane
    if st['ball'] > 0: B.ball(img, v, z0, T['h'], BALL * st['ball'], under=0.0); B.ring(img, v, z0, T['h'], st['ball'])
    if st['point'] > 0: B.line_down(img, v, z0, T['h'], 0.0, st['point'], light=st['ball'] > 0.5, trim=(M.R_POINT if hasattr(M, 'R_POINT') else 6.0, 0.0))
    if st['arc'] is not None:
        strong = st.get('arc_strong', 1.0); f = np.linspace(0.0, st['arc'], max(2, int(60 * st['arc']) + 1))
        for side in (1.0, -1.0):
            q, h = quarter(T, f, side); ov = B._layer(img); d = ImageDraw.Draw(ov); pts = v.ppts(q, h)
            B._dashed(d, pts, W.LINE + (255,), int(2.2 * B.SS), 4, 3); B._put(img, ov, strong)
            qe, he = quarter(T, st['arc'], side); B.point(img, v, complex(qe) / rot, float(he), strong, ink=0.55)
    if st['two'] > 0:
        for w in (T['p'], T['m']): B.spot(img, v, w / rot, st['two'])
    if st['point'] > 0: B.point(img, v, z0, T['h'], st['point'])
    if st['above'] > 0:
        ov = B._layer(img); d = ImageDraw.Draw(ov); a = v.ppts(np.array([T['p']]))[0]; b = v.ppts(np.array([T['m']]))[0]
        n_ = 40; pts = [(a[0] + (b[0] - a[0]) * i / n_, a[1] + (b[1] - a[1]) * i / n_) for i in range(n_ + 1)]
        B._dashed(d, pts, B.INK + (255,), int(1.8 * B.SS), 2, 2); B._put(img, ov, st['above'])
        g = st['moved']; hf = st['half'] * st['above']
        if hf > 0:
            ov = B._layer(img); d = ImageDraw.Draw(ov); a = v.ppts(np.array([T['fp']]))[0]; b = v.ppts(np.array([T['fm']]))[0]
            pts = [(a[0] + (b[0] - a[0]) * i / n_, a[1] + (b[1] - a[1]) * i / n_) for i in range(n_ + 1)]
            B._dashed(d, pts, B.INK + (255,), int(1.8 * B.SS), 2, 2); B._put(img, ov, hf)
        for w, fw in ((T['p'], T['fp']), (T['m'], T['fm'])):
            B.spot(img, v, w / rot, st['above']); room = (fw - w) / abs(fw - w) * (B.R_SPOT + 2.5) / v.pxu      # the arrow ends at the rim of the moved point
            if g > 0: B.arrow(img, v, (w + room) / rot, (fw - room) / rot, st['above'], g)
            if g >= 1: B.spot(img, v, fw / rot, st['above'])
        if hf > 0: mark(img, v, T['new'], T['new_in'], hf)
    if labels:
        for name, strong in st['labels'].items():
            L = label(k, name); B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)
    if 0 < st['solid'] < 1: img = Image.blend(img, solid_frame(k), st['solid'])
    return img


def mark(img, v, w, inside, strong):
    """the place half way between the two moved points, seen from above: a ring round it, dark if the place lies in
    the flat fractal, red if not"""
    x, y = v.ppts(np.array([w]))[0]; r = 9.0 * B.SS; ov = B._layer(img); d = ImageDraw.Draw(ov)
    d.ellipse((x - r, y - r, x + r, y + r), outline=(B.INK if inside else M.RED) + (255,), width=int(3.0 * B.SS))
    d.ellipse((x - 2.2 * B.SS, y - 2.2 * B.SS, x + 2.2 * B.SS, y + 2.2 * B.SS), fill=(B.INK if inside else M.RED) + (255,)); B._put(img, ov, strong)


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
def _find(k):
    """every label's place, found once on the frame in which what it names is whole"""
    T = chosen(k); out = {}; taken = []
    for name, step, part, text in (('point', 1, 'two', S.LABEL_POINT), ('rotated', 2, 'rotate', S.LABEL_ROTATED), ('new', 4, 'closer', S.LABEL_IN if T['new_in'] else S.LABEL_OUT)):
        st = state(BOARD.last_of(step, part)); img = picture(k, st, labels=False); v = view(k, st['el'], st['near'])
        if name == 'point': anchors = [v.ppts(np.array([T['q']]), T['h'])[0]]
        elif name == 'rotated': anchors = [v.ppts(np.array([T['m']]))[0], v.ppts(np.array([T['p']]))[0]]
        else: anchors = [v.ppts(np.array([T['new']]))[0]]; taken = []
        L = M.white_place(img, anchors, text, taken=taken, gauge=False)
        if L is None: raise SystemExit('fractal %d: no white ground for the label %r' % (k, text))
        taken.append(L); out[name] = {'text': L['text'], 'frm': list(L['frm']), 'to': list(L['to']), 'side': L['side']}
    return out


_labels = {}


def label(k, name):
    if k not in _labels: _labels[k] = C.kept_labels('c3', k, '%s|%s|%r' % (VERSION, R._sig(k), sorted(PARTS.items())), lambda: _find(k))
    return _labels[k][name]


def prepare(k):
    """before the frames are drawn by several processes: the rule is run and the labels' places are found once"""
    W.geo(k); R.stood(k); R.volume(k); facts_hold(k); [label(k, name) for name in ('point', 'rotated', 'new')]
