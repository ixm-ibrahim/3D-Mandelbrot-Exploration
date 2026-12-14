# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 7, "which bulb, which line". Run by cslide.py:

    python ..\\cslide.py c5               the whole slide          python ..\\cslide.py c5 --only 0,24,45    a first look

Three points are followed with the test of lie.py. The first two (lie.steps): each time the point is not kept by part
B's sphere test, it takes the own line of the bulb under it and is rotated a quarter round that line. Bulbs stand
upright and points lie down in the way picked on slide 2 (wish.WAY): in another way than the first a point is slid
as it lies down, so the way it is drawn along ends where the test has it (_arc).

    the first point    a point of the vertical bulb slide 4 goes close to (the bulb that stands highest on the middle
                       bulb), on the eye's side of its upright surface. It has to lie down once, round the middle
                       bulb's own line, and then be kept.
    the second point   a point of a bulb on that bulb (a bulb on a side of it, rotated to the front as slide 4 does).
                       It has to lie down twice: round the middle bulb's own line, then round the own line of the
                       bulb that was stood upright.
    the third point    a point of the middle bulb's line across (across.py), with the middle bulb straight under it.
                       Round spines alone the test must not keep it (lie.kept, across False); the quarter about
                       the middle bulb's arm taken back (lie.lay_across) has to bring it down where across.py took
                       its place from, and part B's sphere test has to keep it there (third).

journey(k) finds the points and stops the build if they do not go that way. The solids are the pieces of slides 1
and 4 (wish.Scene), swollen as part B's sphere test swells them (swell_to(1)), and the lines across (across.py):
a bulb has its line from the frame on in which its vertical bulbs stand (the bulbs of the flat fractal from the
first picture on). lie.against measures that the test keeps the places inside them.

The eye of the close pictures stands round to the side (_az), so that a quarter circle is seen as a curve and not
from its edge; to the side on which the point comes down on the right of the place it left.

A picture may be split into two views side by side (panes), which show the same shapes (wish.View's pane): after
the second point's first quarter circle the picture is copied and split, and the left one goes close to where the
point was, the right one close to where it is now. For its second quarter circle the left one goes back to the
wider picture, so that the close one keeps its surroundings beside it.

The seven steps (the numbers of frames are the same for the three fractals):
    0  one frame: the flat fractal with the vertical bulbs of the bulbs that follow the middle one and their lines
       across, swollen
    1  the picture comes closer and the eye goes round to the side; the first point comes in with the dashed line
       straight down; the middle bulb's own line; the label
    2  the point goes along a quarter circle round that line and lies down; the label
    3  all that goes; the bulbs on the vertical bulb and the vertical bulbs of the bulb that was stood upright
       rise, and their lines across with them; the second point comes in with its dashed line; it goes along its first quarter circle; the picture
       splits into two, the left one goes close to where the point was, the right one to where it is now; the labels
    4  the left picture goes back to the wider one; in both: the dashed line straight down and the own line under
       the point now; the second quarter circle; the label
    5  all that goes and the two pictures become one again, close to the middle bulb and its line across;
       the third point comes in with its dashed line straight down; the middle bulb's arm (red); its label; the
       point goes down its quarter about the arm (the way across.py's own placing of its piece goes, taken back);
       the label
    6  all that goes and the picture goes back to the whole fractal; every bulb gets its vertical bulbs, three
       rounds; then the lines across of the other bulbs come in, the largest bulb's first

On a finer grid than the pictures' the line across is worked out too (cslide.py --tiles 4), on the bulbs the
pictures' grid counted and in their order (across.bulbs_of keeps where they lie, and the finer grid follows that).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
from PIL import ImageDraw
import base as B
import more as M
import wish as W
import rules as R
import lie as LI
import cslide as C
import custom
import skin
import across as AC

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('closer', 12), ('point', 5), ('line', 5), ('label', 3)),
    2: (('rotate', 16), ('label', 3)),
    3: (('go', 3), ('rise', 8), ('point', 5), ('rotate', 16), ('split', 8), ('near', 10), ('label', 3)),
    4: (('wide', 8), ('line', 5), ('label', 3), ('rotate', 14), ('kept', 3)),
    5: (('go', 3), ('out', 10), ('point', 5), ('line', 5), ('label', 3), ('rotate', 16), ('kept', 3)),
    6: (('go', 3), ('out', 12), ('rest', 12), ('across', 8), ('hold', 2)),
}
BOARD = C.Board(PARTS)
ROUNDS = 3                           # how many bulbs a chain has at most in the last step (as slide 4)
EL_NEAR = 46.0                       # degrees the eye stands above the plate in the close pictures
OPEN = 0.72                          # and so far round to the side that this share of a quarter circle's width is seen across the picture (see _az)
ROOM = (700.0, 400.0)                # the room what a close picture shows has in the frame (picture points)
ROOM_HALF = (300.0, 310.0)           # and in one of the two pictures of a split frame
MOST_A, MOST_B = 3.2, 9.0            # the close pictures are at most this many times as large as the whole one: the wide ones, the two of a split frame
SHARE_A, SHARE_B = 0.55, 0.5         # how far the points stand from the middle surface of their bulb: this share of the bulb's thickness there
TRY_B = 40                           # how many places are tried for the second point
SHARE_C = 0.5                        # the third point's height in its piece of the line across, laid flat: this share of the flat fractal's thickness there
TRY_C = 16                           # how many pieces of the middle bulb's line across are tried for the third point
WAY_C = 25                           # its way down is drawn through this many places
VERSION = 'c5 6'


def F2(): return C._module(os.path.join(HERE, '..', 'c2'), 'frames')          # slide 4: the bulb it goes close to


def F4(): return C._module(os.path.join(HERE, '..', 'c4'), 'frames')          # slide 6: its points, dashed lines and dots


# ======================================================================================================== the two points
_journey = {}


def _arc(step, f0=0.0, f1=1.0, n=49, to=None):
    """the way of one lying down (an entry of lie.steps with a body), from the share f0 of it to f1 -> (plate
    places, heights). to: the entry after it. In the first way the point comes down where its quarter circle round
    the line ends. In another way it is slid as well: what is between the circle's end and the place the next entry
    names is added evenly along the way, so that the point ends where the test has it."""
    p, h, ok, b, Lz, nn = step; a0 = ((p - Lz) * np.conj(nn)).real; Hh = abs(h); sg = 1.0 if h >= 0 else -1.0
    f = np.linspace(f0, f1, max(2, int(n * abs(f1 - f0)) + 1)); ph = f * math.pi / 2.0
    q, hh = Lz + (a0 * np.cos(ph) + Hh * np.sin(ph)) * nn, sg * (Hh * np.cos(ph) - a0 * np.sin(ph))
    if to is not None: q = q + f * (to[0] - (Lz + Hh * nn)); hh = hh + f * (to[1] + sg * a0)
    return q, hh


def journey(k):
    """the points of the slide: {'mid', 't' (the middle bulb, the bulb that was stood upright), 'a', 'b': the first
    two points' steps (lie.steps), 'top' (the plate place and height of the top of the vertical bulb), 'c': the
    third point (third; None: the middle bulb has no line across)}
    On a finer grid than the pictures' (cslide.py --tiles 4) only the solids are taken, and those need the two bulbs
    and not the points: there a point that does not go its way stops nothing, and 'a', 'b', 'c' and 'top' are None
    (the test lays a point down from far above a bent line, and where that ends is a matter of a few grid places)."""
    key = (k, int(W.WAY))
    if key in _journey: return _journey[key]
    try: J = _points(k); J['c'] = third(k, J['mid']) if B.GRID <= 1 else None; _journey[key] = J
    except SystemExit:
        if B.GRID <= 1: raise
        mid, t = F2().target(k)['chain']; _journey[key] = {'mid': mid, 't': t, 'a': None, 'b': None, 'top': None, 'c': None}
    return _journey[key]


def third(k, mid):
    """the third point: a point of the middle bulb's line across, in one of the pieces the quarter about the arm set
    there (a bulb of the line; if none will do, the line's own body) -> {'at': (its plate place, its height), 'to':
    (the plate place it comes down over, its height there), 'way': its way down (plate places, heights), 'arm':
    the arm on the plate (from the root of the one 90 bulb through the middle to the other's)}; None: the middle
    bulb has no line across. The place is taken as across.py lays it: a place of the flat fractal with a height
    (SHARE_C of the thickness there) goes where the piece's own placing has it, and its way down is that placing
    at every share of the quarter. Then the test is asked (see the head); a point that does not go that way is
    not taken, and with no such point the build stops. (A fractal of the reader's own on which across.py cannot
    lay the line, or that has no such point, goes without the third point.)"""
    try: return _third(k, mid)
    except Exception:
        if k != custom.K: raise
        return None


def _third(k, mid):
    # The place is laid by the test's own scene (lie.scene: it swells into part B's shape, as the pictures' scenes do),
    # so the test takes it back to where it came from and the point stands in the solid the picture shows.
    G = W.geo(k); Sc = LI.scene(k); own = LI.owner(k); step = G['step']; So = AC.src(G, mid, Sc.way)
    if So is None: return None
    M = So['M']; n = (So['R'][1] - M) / abs(So['R'][1] - M); cands = []
    for Pc in AC.pieces(Sc, (mid,), 1.0, 1.0):
        if not Pc['low']: continue                                           # (the halves about the arm)
        m = ((G['full'] == Pc['q']) & G['inside']) if Pc['q'] is not None else Pc['part'][0]
        if not m.any(): continue
        far = np.where(m, G['far'], -1.0); iy, ix = np.unravel_index(int(np.argmax(far)), far.shape); P = (G['x0'] + ix * step) + 1j * (G['y0'] - iy * step)
        for sg in (1.0, -1.0):
            h0 = sg * SHARE_C * float(far[iy, ix]); lab = int(G['full'][iy, ix])
            q1, h1 = Pc['where'](np.array([P]), np.array([h0]), np.array([lab])); q1 = complex(np.ravel(q1)[0]); h1 = float(np.ravel(h1)[0])
            # first the bulbs of the line, above the plate, where the eye need not go round to the back; of those the one with the longest way down
            cands.append((Pc['q'] is None, h1 < 0, abs(_az(k, P - q1)) > 90.0 if abs(P - q1) > 1e-9 else True, -float(far[iy, ix]) * abs(((P - M) * np.conj(1j * n)).real), len(cands), Pc, P, h0, lab, q1, h1))
    for _fin, _low, _round, _score, _i, Pc, P, h0, lab, q1, h1 in sorted(cands)[:TRY_C]:
        if int(own[R.look(G, G['full'], np.array([q1]), 0)[0]]) != mid: continue                           # the middle bulb is straight under it
        if LI.kept(k, np.array([q1]), np.array([h1]), across=False)[0][0]: continue                         # round spines alone it is not kept
        i, q, t, via = LI.lay_across(k, mid, np.array([q1]), np.array([h1]))
        ok = [j for j in range(len(i)) if abs(q[j] - P) < 2 * step and abs(abs(t[j]) - abs(h0)) < 2 * step and LI.passes(G, q[j:j + 1], t[j:j + 1])[0]]
        if not ok or not LI.kept(k, np.array([q1]), np.array([h1]))[0][0]: continue
        qs, hs = [], []
        for f in np.linspace(1.0, 0.0, WAY_C):
            Pf = [x for x in AC.pieces(Sc, (mid,), 1.0, float(f)) if x['tag'] == Pc['tag']][0]
            qq, hh = Pf['where'](np.array([P]), np.array([h0]), np.array([lab])); qs.append(complex(np.ravel(qq)[0])); hs.append(float(np.ravel(hh)[0]))
        t2 = np.linspace(0.0, 1.0, 21)
        return {'at': (q1, h1), 'to': (complex(qs[-1]), float(hs[-1])), 'way': (np.array(qs), np.array(hs)),
                'arm': np.concatenate([So['R'][-1] + t2 * (M - So['R'][-1]), M + t2[1:] * (So['R'][1] - M)]), 'side': 1 if abs(So['R'][1] - q1) <= abs(So['R'][-1] - q1) else -1}
    if k == custom.K: return None
    raise SystemExit('fractal %d: no point of the middle bulb\'s line across stands over the middle bulb, is not kept round spines alone, comes down where it was taken from and is kept there' % k)


def _points(k):
    """journey(k), worked out"""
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
    return {'mid': mid, 't': t, 'a': a, 'b': best, 'top': (complex(q[0]), float(h[0]))}


# ============================================================================================================= the views
def _whole(k):
    f = W.fit(k); return {'q': complex(f[1][0], f[1][1]), 'up': 0.0, 'pxu': float(f[0]), 'el': float(W.EYE), 'az': 0.0}


def _fit(k, pts, most, room, az):
    """the view from EL_NEAR degrees above and az degrees round to the side that shows the places of space pts
    [(plate place, height)] with `room` round them, at most `most` times as large as the whole one"""
    e = math.radians(EL_NEAR); rot = complex(math.cos(math.radians(az)), math.sin(math.radians(az)))
    P = np.array([complex(q) for q, h in pts]) * rot; Hh = np.array([float(h) for q, h in pts])       # across the picture (real) and away from the eye (imag)
    xs = P.real; ys = P.imag * math.sin(e) + Hh * math.cos(e)
    pxu = min(most * W.fit(k)[0], room[0] / max(xs.max() - xs.min(), 1e-9), room[1] / max(ys.max() - ys.min(), 1e-9))
    ym = float(np.mean(P.imag)); cy = (ys.max() + ys.min()) / 2.0
    return {'q': complex((xs.max() + xs.min()) / 2.0, ym) / rot, 'up': (cy - ym * math.sin(e)) / math.cos(e), 'pxu': float(pxu), 'el': EL_NEAR, 'az': float(az)}


def _az(k, d=None):
    """degrees the eye of the close pictures stands round to the side: so far that the share OPEN of the second
    point's first quarter circle is seen across the picture, the point coming down on the right of the place it
    left; of the two sides that do that, the one nearer to the whole picture's eye. d: another way down across the
    plate than that one (the third point's)"""
    if d is None: d = journey(k)['b'][1][0] - journey(k)['b'][0][0]
    way = math.degrees(math.atan2(d.imag, d.real)); open_ = math.degrees(math.acos(OPEN))
    return min(((-way + sg * open_ + 180.0) % 360.0 - 180.0 for sg in (1.0, -1.0)), key=abs)


_cams = {}


def cams(k):
    """the slide's views by name: 'whole'; 'a' the wide one for both points' ways; 'a2' the same in one half of a
    split frame; 'from' close to where the second point was (the bulb that was stood upright, as it stands on the
    middle bulb, with the point beside it); 'to' close to where it is after its first quarter circle (the same
    bulb as it lies in the flat fractal, with the point over it); 'c' the one for the third point's way down round
    the middle bulb's arm (without that point: 'a')"""
    key = (k, int(W.WAY))
    if key not in _cams:
        J = journey(k); G = W.geo(k); t = J['t']; z = G['bodies'][t]['line']; a0, a1 = J['a']; b0, b1, b2 = J['b']; az = _az(k); step = G['step']
        pa = [(a0[0], a0[1]), (a0[0], 0.0), (a1[0], a1[1]), J['top'], (complex(z[0]), 0.0), (complex(z[-1]), 0.0), (b0[0], b0[1]), (b1[0], b1[1])]
        ys, xs = np.nonzero((G['full'] == t) & G['inside']); P = ((G['x0'] + xs * step) + 1j * (G['y0'] - ys * step))[::7]      # the bulb's own places
        Sc = W.Scene(k, W.View(k, EL_NEAR)); Sc.swell_to(1.0); q, h = Sc.stand((J['mid'],), (1.0,), 1.0, P, np.full(len(P), t))
        pf = list(zip(q.tolist(), h.tolist())) + [(b0[0], b0[1])]
        pt = [(complex(p), 0.0) for p in P] + [(b1[0], b1[1] * 1.3), (b1[0], 0.0), (b2[0], b2[1]), (2 * b1[0] - b2[0], 0.0)]
        _cams[key] = {'whole': _whole(k), 'a': _fit(k, pa, MOST_A, ROOM, az), 'a2': _fit(k, pa, MOST_A, ROOM_HALF, az),
                    'from': _fit(k, pf, MOST_B, ROOM_HALF, az), 'to': _fit(k, pt, MOST_B, ROOM_HALF, az)}
        X = J['c']; _cams[key]['c'] = _cams[key]['a']
        if X is not None:
            pc = [X['at'], (X['at'][0], 0.0), X['to'], (X['to'][0], 0.0)] + [(complex(z), 0.0) for z in X['arm'][::5]] + list(zip(X['way'][0].tolist(), X['way'][1].tolist()))
            _cams[key]['c'] = _fit(k, pc, MOST_A, ROOM, _az(k, X['to'][0] - X['at'][0]) if abs(X['to'][0] - X['at'][0]) > 1e-9 else az)
    return _cams[key]


def view(k, cam, pane=None):
    """cam: (the view it comes from, the view it goes to, the share of the way). pane: None, or the stretch across
    the frame this view has in a split picture (picture points)"""
    c0, c1, e = cams(k)[cam[0]], cams(k)[cam[1]], C.ease(cam[2])
    q = c0['q'] + (c1['q'] - c0['q']) * e; up = c0['up'] + (c1['up'] - c0['up']) * e; el = c0['el'] + (c1['el'] - c0['el']) * e
    pxu = c0['pxu'] * (c1['pxu'] / c0['pxu']) ** e; az = c0['az'] + (c1['az'] - c0['az']) * e
    x = W.MID[0] if pane is None else (pane[0] + pane[1]) / 2.0
    return W.View(k, el, pxu=pxu, centre=(q.real, q.imag), mid=(x, W.MID[1] + up * pxu * math.cos(math.radians(el))), pane=pane, az=az)


def panes(k, st):
    """the views of the picture in the state st: [(its stretch across the frame, or None for the whole frame; the view)]"""
    e = st.get('split', 0.0)
    if e <= 0 or st.get('cam2') is None: return [(None, view(k, st['cam']))]
    x = round(B.SIZE[0] * (1.0 - e / 2.0), 1); left, right = (0.0, x), (x, float(B.SIZE[0]))
    return [(left, view(k, st['cam'], left)), (right, view(k, st['cam2'], right))]


# ================================================================================================== the storyboard
def state(i):
    """what frame i shows. cam: the view (of a split picture: the left one's); split: how far the picture is split
    into two (0: one picture; 1: two halves); cam2: the right one's view. a, b: the first and the second point:
    None, or {'show' (how strong the point and its dashed line are), 'line' (how strong the own line under it),
    'arc' (None, or how far it has gone along its quarter circle), and for b 'line2', 'arc2' the same for its
    second lying down}; c: the third point, {'show', 'line' (how strong the arm under it), 'arc' (None, or how far
    it has gone on its way down round the arm)}. rise: how far the bulbs on the vertical bulb and the vertical
    bulbs of the bulb that was stood upright have risen. rest: the same for all the others. across: the share of
    the lines across that are there of the bulbs whose vertical bulbs `rest` brings (the largest bulb's first). A
    bulb whose vertical bulbs stand from the first picture on has its line in every picture, and the bulbs that
    `rise` brings get theirs as they rise (_one)."""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'cam': ('whole', 'whole', 0.0), 'cam2': None, 'split': 0.0, 'a': None, 'b': None, 'c': None, 'rise': 0.0, 'rest': 0.0, 'across': 0.0, 'labels': {}}
    if n == 1:
        st['cam'] = ('whole', 'a', t if name == 'closer' else 1.0)
        if name != 'closer': st['a'] = {'show': t if name == 'point' else 1.0, 'line': 0.0 if name == 'point' else (t if name == 'line' else 1.0), 'arc': None}
        if name == 'label': st['labels'] = {'under': t}
    elif n == 2:
        st['cam'] = ('a', 'a', 0.0); st['a'] = {'show': 1.0, 'line': 1.0, 'arc': C.ease(t) if name == 'rotate' else 1.0}
        if name == 'rotate': st['labels'] = {'under': max(0.0, 1.0 - j / 3.0)}
        else: st['labels'] = {'kept': t}
    elif n == 3:
        gone = max(0.0, 1.0 - j / 3.0) if name == 'go' else 0.0; st['cam'] = ('a', 'a', 0.0)
        if name == 'go': st['a'] = {'show': gone, 'line': gone, 'arc': 1.0}; st['labels'] = {'kept': gone}
        st['rise'] = 0.0 if name == 'go' else (C.ease(t) if name == 'rise' else 1.0)
        if name not in ('go', 'rise'):
            st['b'] = {'show': t if name == 'point' else 1.0, 'line': t if name == 'point' else 1.0,
                       'arc': None if name == 'point' else (C.ease(t) if name == 'rotate' else 1.0), 'line2': 0.0, 'arc2': None}
        if name == 'split': st['split'] = C.ease(t); st['cam'] = ('a', 'a2', t); st['cam2'] = ('a2', 'a2', 0.0)
        elif name == 'near': st['split'] = 1.0; st['cam'] = ('a2', 'from', t); st['cam2'] = ('a2', 'to', t)
        elif name == 'label': st['split'] = 1.0; st['cam'] = ('from', 'from', 0.0); st['cam2'] = ('to', 'to', 0.0); st['labels'] = {'was': t, 'now': t}
    elif n == 4:
        st['split'] = 1.0; st['rise'] = 1.0; st['cam2'] = ('to', 'to', 0.0); st['cam'] = ('from', 'a2', t if name == 'wide' else 1.0)
        st['b'] = {'show': 1.0, 'line': 1.0, 'arc': 1.0, 'line2': 0.0 if name == 'wide' else (t if name == 'line' else 1.0),
                   'arc2': None if name in ('wide', 'line', 'label') else (C.ease(t) if name == 'rotate' else 1.0)}
        if name == 'wide': st['labels'] = {'was': max(0.0, 1.0 - j / 3.0), 'now': max(0.0, 1.0 - j / 3.0)}
        elif name == 'label': st['labels'] = {'next': t}
        elif name == 'rotate': st['labels'] = {'next': max(0.0, 1.0 - j / 3.0)}
        elif name == 'kept': st['labels'] = {'kept2': t}
    elif n == 5:
        gone = max(0.0, 1.0 - j / 3.0) if name == 'go' else 0.0; st['rise'] = 1.0; st['cam'] = ('c', 'c', 0.0)
        if name == 'go':
            st['split'] = 1.0; st['cam'] = ('a2', 'a2', 0.0); st['cam2'] = ('to', 'to', 0.0)
            st['b'] = {'show': gone, 'line': gone, 'arc': 1.0, 'line2': gone, 'arc2': 1.0}; st['labels'] = {'kept2': gone}
        elif name == 'out': st['split'] = 1.0 - C.ease(t); st['cam'] = ('a2', 'c', t); st['cam2'] = ('to', 'a2', t)
        else:
            st['c'] = {'show': t if name == 'point' else 1.0, 'line': 0.0 if name == 'point' else (t if name == 'line' else 1.0),
                       'arc': None if name in ('point', 'line', 'label') else (C.ease(t) if name == 'rotate' else 1.0)}
            if name == 'label': st['labels'] = {'arm': t}
            elif name == 'rotate': st['labels'] = {'arm': max(0.0, 1.0 - j / 3.0)}
            elif name == 'kept': st['labels'] = {'kept3': t}
    elif n == 6:
        gone = max(0.0, 1.0 - j / 3.0) if name == 'go' else 0.0; st['rise'] = 1.0
        if name == 'go': st['cam'] = ('c', 'c', 0.0); st['c'] = {'show': gone, 'line': gone, 'arc': 1.0}; st['labels'] = {'kept3': gone}
        elif name == 'out': st['cam'] = ('c', 'whole', t)
        else: st.update(rest=C.ease(t) if name == 'rest' else 1.0, across=0.0 if name == 'rest' else (t if name == 'across' else 1.0))
    return st


# ======================================================================================================= the drawing
def own_line(img, Sc, b, strong):
    """the own line of body b on the plate, with its two ends"""
    if strong <= 0: return
    z = Sc.G['bodies'][b]['line']; up = W.PLATE / 2.0 + 0.002
    Sc.curve(img, z, up, W.LINE, 2.6, strong, slack=10.0)
    for i in (0, -1): Sc.dot(img, z[i], up, W.LINE, 4.0, strong, slack=10.0)


def lying(img, v, step, share, strong, to):
    """one lying down: its way as far as the point has gone (dashed) and the point where it is on it. to: the entry after it"""
    D = F4(); q, h = _arc(step, 0.0, share, to=to)
    if share > 0: D.dashes(img, v.ppts(q, h), W.LINE, 2.2, 4, 3, strong, space=(q, h))
    return complex(q[-1]), float(h[-1])


def _one(k, st, v, J):
    """the picture of the state st from the view v (RGBA at drawn size): the solids, and over them the points and lines"""
    Sc = W.Scene(k, v); Sc.swell_to(1.0); G = Sc.G; mid, t = J['mid'], J['t']
    Sc.flat(1.0); up = set()
    for b in W.spine(G): Sc.copy((b,), 1.0, 1.0); up.add((b,))
    first = set(up); risen = [ch for ch in ((mid, t), (t,)) if ch not in up]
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
    try:
        # a bulb's line across is there when its vertical bulbs are: from the first picture on, as they rise, or with the rest
        lines = AC.bulbs_of(G, Sc.way); rest = [ch for ch in lines if ch not in first and ch not in risen]; r = st['rise']
        for ch in lines:
            if ch in first: AC.put(Sc, ch)
            elif ch in risen and r > 0: AC.put(Sc, ch, turn=r, mesh=AC.FIN_MESH if r >= 1.0 else AC.FIN_MESH / 2.0)
        for ch in rest[:int(math.ceil(st['across'] * len(rest) - 1e-9))]: AC.put(Sc, ch)
    except Exception:
        if k != custom.K: raise                  # a fractal of the reader's own on which across.py cannot lay the line goes without it
    img = B.frame(); img.alpha_composite(Sc.image())
    # the points, their dashed lines and the own lines are laid over the picture; in the 3D view they are seen through the solids
    if J['a'] is None: return img                                       # (a finer grid: the solids alone, see journey)
    W.THROUGH = True
    try: _marks(img, k, st, v, Sc, J)
    finally: W.THROUGH = False
    return img


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size). A split picture: each view is drawn and its
    stretch of the frame is taken from it. For the 3D view the shapes are the same in both, so they are recorded
    once, and of the second view only that it is there."""
    J = journey(k); PV = panes(k, st) if J['a'] is not None else [(None, W.View(k))]             # (a finer grid: the solids alone, from any eye; see journey)
    if W.REC is not None:
        img = _one(k, st, PV[0][1], J)
        for pane, v in PV[1:]: W.rec_view(v)
        return img
    img = None
    for pane, v in PV:
        part = _one(k, st, v, J)
        if pane is None: img = part; continue
        if img is None: img = B.frame()
        x0, x1 = int(round(pane[0] * B.SS)), int(round(pane[1] * B.SS))
        if x1 > x0: img.paste(part.crop((x0, 0, x1, part.size[1])), (x0, 0))
        if pane[0] > 0 and x1 > x0: ImageDraw.Draw(img).line([(x0, 0), (x0, img.size[1])], fill=(200, 205, 212, 255), width=2 * B.SS)
    if labels:
        for name, strong in st['labels'].items():
            if name in ('arm', 'kept3') and J['c'] is None: continue
            L = label(k, name); B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)
    return img


def _marks(img, k, st, v, Sc, J):
    """the points on their way: the own lines, the dashed lines straight down, the quarter circles, the points"""
    D = F4(); mid, t = J['mid'], J['t']
    c3 = st['c']; X = J['c']
    if c3 is not None and c3['show'] > 0 and X is not None:
        if c3['line'] > 0: Sc.curve(img, X['arm'], W.PLATE / 2.0 + 0.002, skin.RED, 2.6, c3['line'] * c3['show'], slack=10.0)
        D.down_line(img, v, X['at'][0], X['at'][1], c3['show']); D.flat_spot(img, v, X['at'][0], c3['show'])
        if c3['arc'] is not None:
            n = max(1, int(round(c3['arc'] * (WAY_C - 1))) + 1); q, h = X['way'][0][:n], X['way'][1][:n]
            if n > 1: D.dashes(img, v.ppts(q, h), skin.RED, 2.2, 4, 3, c3['show'], space=(q, h))
            D.point_at(img, v, X['at'][0], X['at'][1], c3['show'], ink=0.45); D.point_at(img, v, complex(q[-1]), float(h[-1]), c3['show'])
        else: D.point_at(img, v, X['at'][0], X['at'][1], c3['show'])
    a = st['a']
    if a is not None and a['show'] > 0:
        s0, s1 = J['a']; own_line(img, Sc, mid, a['line'] * a['show'])
        D.down_line(img, v, s0[0], s0[1], a['show']); D.flat_spot(img, v, s0[0], a['show'])
        if a['arc'] is not None:
            q, h = lying(img, v, s0, a['arc'], a['show'], s1); D.point_at(img, v, s0[0], s0[1], a['show'], ink=0.45); D.point_at(img, v, q, h, a['show'])
        else: D.point_at(img, v, s0[0], s0[1], a['show'])
    b = st['b']
    if b is not None and b['show'] > 0:
        s0, s1, s2 = J['b']; own_line(img, Sc, mid, b['line'] * b['show']); own_line(img, Sc, t, b['line2'] * b['show'])
        if b['arc'] is None:
            D.down_line(img, v, s0[0], s0[1], b['show']); D.flat_spot(img, v, s0[0], b['show']); D.point_at(img, v, s0[0], s0[1], b['show'])
        else:
            if b['arc2'] is None and b['arc'] < 1: D.down_line(img, v, s0[0], s0[1], b['show']); D.flat_spot(img, v, s0[0], b['show'])
            q, h = lying(img, v, s0, b['arc'], b['show'], s1); D.point_at(img, v, s0[0], s0[1], b['show'], ink=0.45)
            if b['arc2'] is None:
                if b['arc'] >= 1 and b['line2'] > 0: D.down_line(img, v, s1[0], s1[1], b['line2'] * b['show']); D.flat_spot(img, v, s1[0], b['line2'] * b['show'])
                D.point_at(img, v, q, h, b['show'])
            else:
                q, h = lying(img, v, s1, b['arc2'], b['show'], s2); D.point_at(img, v, s1[0], s1[1], b['show'], ink=0.45); D.point_at(img, v, q, h, b['show'])


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
# name: (the step and the part on whose last frame what it names is whole, which of the frame's views it stands in)
NAMES = {'under': (1, 'line', 0), 'kept': (2, 'rotate', 0), 'was': (3, 'near', 0), 'now': (3, 'near', 1), 'next': (4, 'line', 1), 'kept2': (4, 'rotate', 1),
         'arm': (5, 'line', 0), 'kept3': (5, 'rotate', 0)}
_labels = {}


def text(name):
    return {'under': S.LABEL_UNDER, 'kept': S.LABEL_KEPT, 'was': S.LABEL_WAS, 'now': S.LABEL_NOW, 'next': S.LABEL_NEXT, 'kept2': S.LABEL_KEPT_AGAIN,
            'arm': S.LABEL_ARM, 'kept3': S.LABEL_KEPT_ARM}[name]


def _beside(anchor, words, x1):
    """a label beside the place it names, on a white ground of its own: where no free ground is near. x1: where its view's stretch of the frame ends (drawn points)"""
    wide = B.SS * (M._text_wide(words) + 16); x0, y0 = anchor; reach = 30 * B.SS; right = x0 + reach + wide < x1
    return {'text': words, 'frm': (x0 + 8 * B.SS * (1 if right else -1), y0), 'to': (x0 + reach * (1 if right else -1), y0), 'side': 'l' if right else 'r'}


def _find(k):
    """every label's place, found once on the frame in which what it names is whole; in a split picture inside its own view's stretch"""
    D = F4(); J = journey(k); G = W.geo(k); out = {}; up = W.PLATE / 2.0 + 0.002
    for name, (step, part, pi) in NAMES.items():
        st = state(BOARD.last_of(step, part)); pane, v = panes(k, st)[pi]; img = picture(k, st, labels=False)
        if pane is not None:                                                # the other view's stretch is no ground for this label
            d = ImageDraw.Draw(img)
            if pane[0] > 0: d.rectangle((0, 0, int(pane[0] * B.SS) + 6 * B.SS, img.size[1]), fill=(120, 120, 120, 255))
            if pane[1] < B.SIZE[0]: d.rectangle((int(pane[1] * B.SS) - 6 * B.SS, 0, img.size[0], img.size[1]), fill=(120, 120, 120, 255))
        if name == 'under':
            Bd = G['bodies'][J['mid']]; s, a, ok = W.chart(Bd, np.array([J['a'][0][0]])); anchors = [D.at(v, W.on_line(Bd, s + d)[0][0], up) for d in (-0.12, 0.12, -0.2, 0.2)]
        elif name == 'kept': anchors = [D.at(v, J['a'][1][0], J['a'][1][1])]
        elif name == 'was': anchors = [D.at(v, J['b'][0][0], J['b'][0][1])]
        elif name == 'now': anchors = [D.at(v, J['b'][1][0], J['b'][1][1])]
        elif name == 'next':
            z = G['bodies'][J['t']]['line']; anchors = [D.at(v, z[int(f * (len(z) - 1))], up) for f in (0.8, 0.65, 0.95, 0.5, 0.35)]
        elif name in ('arm', 'kept3') and J['c'] is None: anchors = [(B.SIZE[0] * B.SS / 2.0, B.SIZE[1] * B.SS / 2.0)]      # (no third point: the label is not drawn)
        elif name == 'arm':
            z = J['c']['arm']; half = z[len(z) // 2:] if J['c']['side'] > 0 else z[:len(z) // 2 + 1][::-1]; anchors = [D.at(v, half[int(f * (len(half) - 1))], up) for f in (0.6, 0.8, 0.4, 0.95)]
        elif name == 'kept3': anchors = [D.at(v, J['c']['to'][0], J['c']['to'][1])]
        else: anchors = [D.at(v, J['b'][2][0], J['b'][2][1])]
        L = M.white_place(img, anchors, text(name), gauge=False) or _beside(anchors[0], text(name), (B.SIZE[0] if pane is None else pane[1]) * B.SS)
        out[name] = {'text': L['text'], 'frm': list(L['frm']), 'to': list(L['to']), 'side': L['side']}
    return out


def label(k, name):
    """a label's place: kept in cache\\c5_labels_<k>.json (a file of its own for each way of standing bulbs upright),
    so that every process draws it at the same place"""
    key = (k, int(W.WAY))
    if key not in _labels:
        sig = '%s|%s|%s|%r|%r|%r' % (VERSION, W._sig(k), LI.VERSION, [(n, text(n)) for n in NAMES], sorted(PARTS.items()), (EL_NEAR, OPEN, ROOM, ROOM_HALF, MOST_A, MOST_B, SHARE_A, SHARE_B))
        _labels[key] = C.kept_labels('c5' + C.way_tag(W.WAY), k, sig + ('' if W.WAY == 1 else '|way %d' % W.WAY) + W.way_sig(W.WAY), lambda: _find(k))
    return _labels[key][name]


def prepare(k):
    """before the frames are drawn by several processes: what they share is worked out once"""
    W.geo(k); journey(k); cams(k); [label(k, name) for name in NAMES]
