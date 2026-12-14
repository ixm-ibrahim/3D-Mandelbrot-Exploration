# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 4, "bulbs on bulbs". Run by cslide.py (one folder up):

    python ..\\cslide.py c2               the whole slide          python ..\\cslide.py c2 --only 0,16,45    a first look

Every frame is placed by hand with wish.py and across.py: nothing here follows a rule of squaring. What the bodies
swell into is part B's shape (POINTED = 1), as on slide 1: shapes of that kind only touch, they do not run into
each other. The slide does to one vertical bulb what slides 2 and 3 did to the bulbs of the flat fractal, the one
after the other: its side bulbs rotated a quarter about its spine (Scene.piece), then its own line across, about
its arm and about its upright (across.put on the chain of the two bulbs); then both for every bulb, in one step.

The first picture is slide 3's last: the line across on the bulbs of the flat fractal (across.bulbs_of, depth 1),
laid by the way of the run. The close pictures do not carry those: the middle bulb's line would stand between the
eye and the bulb the slide goes close to. The last step gives every bulb its copy in the close picture, goes back
to the whole fractal, and lays the line on the bulbs of the flat fractal and on the bulbs of what was stood upright
(depth 2).

The bulb the slide goes close to (target): of the bodies that hang on a side of the middle body, the one whose own
line ends highest above the plate when the middle body is stood upright. The close picture shows that line BULB_HIGH
picture points long, but is at most NEAR_MOST times as large as the picture of the whole fractal (the grid is no finer).
On a finer grid than the pictures' (cslide.py --tiles 4, for the solids of the 3D view's finest choice) the bulb is the
one the pictures' grid chose, found by where its line begins: on another grid another bulb can end a little higher.

The red lines of step 3 are the bulb's arm and its upright as they stand in the upright copy (across.surface: the
arm at no angle about the spine, and a quarter on), and the four quarters of the ring its line across runs along.

The five steps (the numbers of frames are the same for the three fractals):
    0  one frame: the last picture of slide 3 (the flat fractal, the copies of the spine and the lines across of
       the flat fractal's bulbs, swollen)
    1  the lines across go, one after another, while the picture goes close to the bulb; its own line comes in,
       standing upright, and its label
    2  the label goes; a copy of what hangs on the bulb's sides rotates up about that line, thin, then swells; its label
    3  the label goes; the bulb's arm and upright (red); a quarter about the arm, then a quarter about the upright:
       the bulb's own line across; its label
    4  the label and the lines go; every other body gets its copy the same way, all at once (three rounds: a copy
       about the line of every body of the flat fractal, of every body of those copies, and of every body of those);
       the picture goes back to the whole fractal; every bulb gets its line across, the largest bulb's first

On a finer grid than the pictures' the line across is worked out too (cslide.py --tiles 4), on the bulbs the
pictures' grid counted and in their order (across.bulbs_of keeps where they lie, and the finer grid follows that).
"""
import io, os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import more as M
import wish as W
import cslide as C
import custom
import across as AC

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('closer', 16), ('line', 6), ('label', 3)),
    2: (('rotate', 18), ('swell', 8), ('label', 3)),
    3: (('lines', 5), ('arm', 12), ('upright', 12), ('label', 3)),
    4: (('every', 14), ('out', 12), ('across', 10), ('hold', 2)),
}
BOARD = C.Board(PARTS)
ROUNDS = 3                           # how many bodies a chain has at most
BULB_HIGH = 210.0                    # how long the bulb's line is in the close picture (picture points)
NEAR_MOST = 5.5                      # the close picture is at most this many times as large as the whole one
SAME_BULB = 0.02                     # on a finer grid: the pictures' bulb is the one whose line begins within this of where the pictures' begins (units)
POINTED = 1.0                        # what the solids swell into (wish.Scene.swell_to): 1 part B's shape, 0 the rounded bodies made by hand
ACROSS_GO = 4                        # going close, the lines across are gone after this many frames
MOVING_MESH = AC.FIN_MESH / 2.0      # a line across on its way: the 3D view's surface of its body takes every second of the places it takes at rest
REACH = 1.25                         # the bulb's arm and upright are drawn this many times as long as the arm is from the middle to a 90 bulb
RED = (176, 52, 44)                  # the colour of the bulb's arm and upright and of the ring its line across runs along
TAG = 'c2'                           # the name the labels' places are kept under
VERSION = 'c2 10'
_targets = {}


def _kept(k): return os.path.join(B.HERE, 'cache', 'c2_target_%s.json' % k)            # (the pictures' grid's cache, whatever grid this run works on)


def _keep(k, z0):
    """where the line of the bulb the slide goes close to begins is kept, for a finer grid to find the same bulb by"""
    path = _kept(k); s = json.dumps({'begins': [round(z0.real, 6), round(z0.imag, 6)]})
    try:
        if os.path.isfile(path) and io.open(path, encoding='utf-8').read() == s: return
        os.makedirs(os.path.dirname(path), exist_ok=True); tmp = '%s.%d.part' % (path, os.getpid())
        with io.open(tmp, 'w', encoding='utf-8', newline='\n') as fh: fh.write(s)
        os.replace(tmp, path)
    except OSError: pass


def target(k):
    """the bulb the slide goes close to: {'body', 'chain' (the body it stands on, the bulb), 'at' (the plate place
    under the middle of its line when it stands), 'up' (how high that middle is), 'pxu' (the close picture's measure)}"""
    if (k, W.WAY) not in _targets:
        G = W.geo(k); Sc = W.Scene(k, W.View(k)); Sc.swell_to(POINTED); best = None
        # the bulb is the same in every way of standing bulbs upright (the one that rises highest in the first way); where it stands is the way's
        Sc.way = 1; b = G['mid']; kids = [t for t, at, how in G['bodies'][b]['kids'] if how == 'side' and t in G['bodies']]
        if B.GRID > 1:
            try: at0 = complex(*json.load(io.open(_kept(k), encoding='utf-8'))['begins'])
            except (OSError, ValueError, KeyError, TypeError): raise SystemExit('fractal %d: the slide is made on the pictures\' grid first (the bulb it goes close to is kept there: %s)' % (k, _kept(k)))
            t = min(kids, key=lambda t2: abs(W.drawn(G['bodies'][t2])[0] - at0), default=None)
            if t is None or abs(W.drawn(G['bodies'][t])[0] - at0) > SAME_BULB:
                raise SystemExit('fractal %d: on this grid no bulb on a side of the middle body begins where the pictures\' bulb begins (%s)' % (k, at0))
        else:
            for t in kids:
                z = W.drawn(G['bodies'][t]); q, h = Sc.stand((b,), (1.0,), 1.0, z, np.full(len(z), t))
                if best is None or h[-1] > best[0]: best = (float(h[-1]), b, t)
            rises, b, t = best; _keep(k, complex(W.drawn(G['bodies'][t])[0]))
        Sc.way = W.WAY
        z = W.drawn(G['bodies'][t]); q, h = Sc.stand((b,), (1.0,), 1.0, z, np.full(len(z), t)); at = complex(q[len(z) // 2]); up = float(h[len(z) // 2])
        _targets[(k, W.WAY)] = {'body': t, 'chain': (b, t), 'at': at, 'up': up,
                                'pxu': min(NEAR_MOST * W.fit(k)[0], BULB_HIGH / (G['bodies'][t]['long'] * math.cos(math.radians(W.EYE))))}
    return _targets[(k, W.WAY)]


def view(k, near):
    """the view: 0 the whole fractal, 1 close to the bulb; between them the picture grows evenly"""
    f = W.fit(k)
    if near <= 0: return W.View(k, W.EYE)
    T = target(k); e = C.ease(near); pxu = f[0] * (T['pxu'] / f[0]) ** e
    c = complex(f[1][0], f[1][1]); c = c + (T['at'] - c) * e
    return W.View(k, W.EYE, pxu=pxu, centre=(c.real, c.imag), mid=(W.MID[0], W.MID[1] + T['up'] * e * pxu * math.cos(math.radians(W.EYE))))


def state(i):
    """what frame i shows: how near the picture is, the bulb's copy (None: none; else how far rotated up, how
    swollen), the bulb's own line across ('arm', 'up': how far its halves about the arm and about the upright have
    come; None: not there), the copies of every other body (how far rotated up and swollen), how strong the lines
    are (the bulb's spine: 'line'; its arm and upright: 'red'; the ring of its line across: 'ring'), the labels,
    'across': (the share of the lines across of the other bulbs that are there, the largest bulb's first; of the
    flat fractal's bulbs alone (1) or of the upright copies' too (2)), or None: none"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'near': 0.0, 'own': None, 'own_a': 0.0, 'arm': None, 'up': None, 'rest': 0.0, 'line': 0.0, 'red': 0.0, 'ring': 0.0, 'labels': {}, 'across': None}
    if n == 0: st.update(across=(1.0, 1))
    elif n == 1:
        st.update(near=t if name == 'closer' else 1.0, line=0.0 if name == 'closer' else (t if name == 'line' else 1.0))
        if name == 'closer' and j < ACROSS_GO: st.update(across=(1.0 - j / float(ACROSS_GO), 1))
        if name == 'label': st['labels'] = {'line': t}
    elif n == 2:
        st.update(near=1.0, line=1.0, own=C.ease(t) if name == 'rotate' else 1.0, own_a=0.0 if name == 'rotate' else (C.ease(t) if name == 'swell' else 1.0))
        if name == 'rotate': st['labels'] = {'line': max(0.0, 1.0 - j / 3.0)}
        elif name == 'label': st['labels'] = {'own': t}
    elif n == 3:
        st.update(near=1.0, line=1.0, own=1.0, own_a=1.0, red=1.0, ring=1.0)
        if name == 'lines': st.update(red=t, ring=t); st['labels'] = {'own': max(0.0, 1.0 - j / 3.0)}
        elif name == 'arm': st.update(arm=C.ease(t))
        else:
            st.update(arm=1.0, up=C.ease(t) if name == 'upright' else 1.0)
            if name == 'label': st['labels'] = {'across': t}
    elif n == 4:
        gone = max(0.0, 1.0 - j / 3.0) if name == 'every' else 0.0
        st.update(near=1.0 if name == 'every' else (1.0 - t if name == 'out' else 0.0), own=1.0, own_a=1.0, arm=1.0, up=1.0, rest=C.ease(t) if name == 'every' else 1.0, line=gone, red=gone, ring=gone,
                  across=None if name in ('every', 'out') else ((t if name == 'across' else 1.0), 2))
        if name == 'every': st['labels'] = {'across': gone}
    return st


def lines_across(Sc, share=1.0, depth=2, skip=()):
    """the line across on the picture's biggest bulbs (across.bulbs_of: the bulbs of the flat fractal, the largest
    first, then with depth 2 those of the upright copies), laid by the Scene's way: the first `share` of them.
    skip: chains that have theirs already"""
    try:
        chains = [ch for ch in AC.bulbs_of(Sc.G, Sc.way, depth=depth) if tuple(ch) not in skip]
        for ch in chains[:int(math.ceil(share * len(chains) - 1e-9))]: AC.put(Sc, ch)
    except Exception:
        if Sc.k != custom.K: raise           # a fractal of the reader's own on which across.py cannot lay the line goes without it


def own_across(Sc, T, arm, up):
    """the bulb's own line across: its halves about the arm and about the upright, as far as they have come"""
    try:
        for turn, halves in ((arm, (True,)), (up, (False,))):
            if turn is not None: AC.put(Sc, T['chain'], turn=turn, halves=halves, mesh=AC.FIN_MESH if turn >= 1.0 else MOVING_MESH)
    except Exception:
        if Sc.k != custom.K: raise


def own_lines(Sc, T):
    """the bulb's arm and its upright as they stand in the upright copy, each from REACH past the one end through the
    bulb's middle to REACH past the other -> [(plate places, heights)] (the arm, the upright); [] : the bulb has no
    line across"""
    try: X = AC.surface(Sc, T['chain'])
    except Exception:
        if Sc.k != custom.K: raise
        X = None
    if X is None: return []
    u = 1 if Sc.G['bodies'][T['body']]['up'] >= 0 else -1; keep = AC.RHO <= REACH + 1e-9; out = []
    for col in (0, -1):                                                     # no angle about the spine: the arm; a quarter on: the upright
        x = np.concatenate([X[(-1, -u)][keep, col][::-1], X[(1, u)][keep, col][1:]]); out.append((x[:, 0] + 1j * x[:, 1], x[:, 2]))
    return out


def bulb_line(k, Sc):
    """the bulb's own line as it stands on the middle body: (plate places, heights)"""
    T = target(k); z = W.drawn(W.geo(k)['bodies'][T['body']])
    return Sc.stand((T['chain'][0],), (1.0,), 1.0, z, np.full(len(z), T['body']))


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    v = view(k, st['near']); Sc = W.Scene(k, v); Sc.swell_to(POINTED); G = Sc.G; T = target(k); Sc.flat(1.0); up = set()
    for b in W.spine(G): Sc.copy((b,), 1.0, 1.0); up.add((b,))
    if st.get('across') is not None:
        # (slide 6 shows this slide's last picture with a share of all its lines: a bare number, the bulb's own line among them)
        share, depth = st['across'] if isinstance(st['across'], tuple) else (st['across'], 2); own = st.get('arm') is not None or st.get('up') is not None
        if share: lines_across(Sc, share, depth, skip=(tuple(T['chain']),) if own else ())
    if st['own'] is not None and st['own'] > 0: Sc.piece(T['chain'], (1.0, st['own']), (1.0, st['own_a']))
    own_across(Sc, T, st['arm'], st['up'])
    up.add(T['chain'])
    if st['rest'] > 0:
        r = st['rest']
        for ch in W.chains(G, ROUNDS):
            if ch in up: continue
            had = [ch[:j + 1] in up for j in range(len(ch))]            # which of its bodies stand already
            Sc.piece(ch, [1.0 if x else r for x in had], [1.0 if x else r for x in had])
    img = B.frame(); img.alpha_composite(Sc.image())
    if st['line'] > 0:
        q, h = bulb_line(k, Sc); Sc.curve(img, q, h, W.LINE, 2.4, st['line'], slack=10.0)
        for i in (0, -1): Sc.dot(img, q[i], h[i], W.LINE, 4.0, st['line'], slack=10.0)
    if st['red'] > 0:
        for q, h in own_lines(Sc, T): Sc.curve(img, q, h, RED, 2.4, st['red'], slack=1e9)       # they run inside the solid: drawn through it
    if st['ring'] > 0:
        try:
            for side, top in ((1, 1), (1, -1), (-1, 1), (-1, -1)): q, h = AC.ring(Sc, T['chain'], side, top); Sc.curve(img, q, h, RED, 1.6, st['ring'], slack=0.02)
        except Exception:
            if k != custom.K: raise
    if labels:
        for name, strong in st['labels'].items():
            L = label(k, name); B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)
    return img


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
NAMES = ('line', 'own', 'across')
_labels = {}


def text(name): return {'line': S.LABEL_LINE, 'own': S.LABEL_OWN, 'across': S.LABEL_ACROSS}[name]


def _find(k):
    """every label's place, found once on the frame in which what it names is whole"""
    out = {}
    for name, step, part in (('line', 1, 'line'), ('own', 2, 'swell'), ('across', 3, 'upright')):
        st = state(BOARD.last_of(step, part)); img = picture(k, st, labels=False); v = view(k, st['near']); Sc = W.Scene(k, v); Sc.swell_to(POINTED); q, h = bulb_line(k, Sc)
        if name == 'line': anchors = [v.ppts(np.array([q[int(f * (len(q) - 1))]]), h[int(f * (len(q) - 1))])[0] for f in (0.5, 0.35, 0.65)]
        elif name == 'own': anchors = _front(k, Sc, v)
        else: anchors = _ring(k, Sc, v) or _front(k, Sc, v)
        L = custom.label(k, M.white_place(img, anchors, text(name), gauge=False), anchors, text(name))
        out[name] = {'text': L['text'], 'frm': list(L['frm']), 'to': list(L['to']), 'side': L['side']}
    return out


def _ring(k, Sc, v):
    """where the label of the bulb's own line across points: halfway along the quarters of its ring, the nearest to
    the eye first (drawn points); [] : the bulb has no line across"""
    T = target(k); got = []
    try:
        for side, top in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            q, h = AC.ring(Sc, T['chain'], side, top); i = len(q) // 2; got.append((float(v.far(q[i:i + 1], h[i:i + 1])[0]), v.ppts(q[i:i + 1], h[i:i + 1])[0]))
    except Exception:
        if k != custom.K: raise
        return []
    return [p for d, p in sorted(got, key=lambda g: g[0])]


def _front(k, Sc, v):
    """where the label of the bulb's own copy points: the places of that copy nearest to the eye (drawn points)"""
    G = W.geo(k); T = target(k); Bt = G['bodies'][T['body']]; r0, r1, c0, c1 = Sc._box(T['body'])
    mem = G['inside'][r0:r1, c0:c1] & Bt['member'][G['full'][r0:r1, c0:c1]] & Bt['rigid'][G['full'][r0:r1, c0:c1]]
    ys, xs = np.nonzero(mem); sub = slice(None, None, max(1, len(ys) // 20000)); ys, xs = ys[sub], xs[sub]
    P = (G['x0'] + (c0 + xs) * G['step']) + 1j * (G['y0'] - (r0 + ys) * G['step'])
    q, h = Sc.stand(T['chain'], (1.0, 1.0), 1.0, P, G['full'][r0:r1, c0:c1][ys, xs]); d = v.far(q, h); order = np.argsort(d)
    return [v.ppts(np.array([q[i]]), h[i])[0] for i in order[[0, len(order) // 50, len(order) // 20]]]


def label(k, name):
    """a label's place: kept in cache\\<TAG>_labels_<k>.json (a file of its own for each way of standing bulbs upright
    but the first), so that every process draws it at the same place"""
    if (k, W.WAY) not in _labels:
        sig = '%s|%s|%r|%r|%g|%g|%d' % (VERSION, W._sig(k), [(n, text(n)) for n in NAMES], sorted(PARTS.items()), BULB_HIGH * 1000 + NEAR_MOST, POINTED, W.WAY) + W.way_sig(W.WAY)
        _labels[(k, W.WAY)] = C.kept_labels(TAG + C.way_tag(W.WAY), k, sig, lambda: _find(k))
    return _labels[(k, W.WAY)][name]


def prepare(k):
    """before the frames are drawn by several processes: the solid's pieces and the labels' places are worked out once"""
    W.geo(k); [label(k, name) for name in NAMES]
