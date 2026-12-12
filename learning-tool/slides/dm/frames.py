# -*- coding: utf-8 -*-
"""frames.py : the pictures of part D's second slide: what each technique to fill a bare triangle of a bulb's skin
puts on the skin. Run by cslide.py (one folder up):

    python ..\\cslide.py dm               the whole slide, with the first choice of its menu
    python ..\\cslide.py dm --way 2       the shapes of the menu's second choice (and --way 3 ... --way 6)
    python ..\\cslide.py dm --page        the page, from all of them

Everything is placed by the manual approach, on the solid part C ends with: the flat fractal and its vertical bulbs
(the xz bulbs) by wish.py (approach 3), the line of part C's slide 2 (the yz bulbs) by skin.py, the skin through
the three lines and all that a technique stands on it by mid.py, whose head tells the wish in full.

The slide's menu chooses the technique (mid.TECHS numbers them the same; the words: ..\\techs.py):
    1  to the corners     2  to the sides     3  to both     4  split in four     5  a triangle in the middle     6  circles
While cslide.py records the shapes of a choice, wish.WAY is its number: `technique` reads it. (wish.WAY is made for
the approach a bulb is stood upright by. This slide's menu is not about that: every Scene here is set to approach 3.)

The five steps, one frame each (the picture stays close to the middle bulb, the eye a little off its spine; the red
lines and dots are those of the eighth of the skin that faces the eye, the bulbs stand on all eight):
    0  the bare triangle (red) on the skin: its corners and the 45 bulbs of its sides (dots)
    1  the technique's first move: the bulbs of its points, and its lines (red)
    2  the stretches of the flat edge laid on those lines, with their bulbs
    3  again: the bulbs of the points of the second round, and its lines (red, thin)
    4  their stretches laid too, without the red lines
The circles have no lines: their steps 1, 2 and 3 are the first, the second and the third round of circles, each
with its bulbs, and step 4 shows them without the red.
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import wish as W
import cslide as C
import skin
import mid

S = C.words(HERE)
PARTS = {
    0: (('triangle', 1),),
    1: (('bulb', 1),),
    2: (('lines', 1),),
    3: (('again', 1),),
    4: (('result', 1),),
}
BOARD = C.Board(PARTS)
CUT_HIGH = 640.0                     # how high the cut across the middle bulb stands in the picture (picture points)
BULB_LONG = 760.0                    # ... and at most how long the middle bulb's spine would be, seen from the side
NEAR_MOST = 3.4                      # the picture is at most this many times as large as the picture of the whole fractal
EYE = (38.0, 26.0)                   # the eye: (degrees off the spine's direction, degrees above the plate)
APPROACH = skin.WAY                  # how a bulb is stood upright (wish.WAYS): what part C's slide 9 settles on
WIDE = (2.6, 2.2, 1.5, 1.1)          # how wide the red lines are drawn: the triangle's three sides, the lines of the rounds 1, 2, 3
DOT = {'corner': (5.0,), 'side': (4.0, 4.0, 3.0, 2.2), 'point': (0.0, 6.5, 4.2, 3.0), 'half': (0.0, 4.5, 3.0, 2.2)}       # how large the red dots are, by the round
VERSION = 'dm 2'


def technique():
    """the menu's choice whose shapes are being made (mid.TECHS)"""
    w = int(getattr(W, 'WAY', 1) or 1); return w if w in mid.TECHS else 1


def view(k):
    """the view: close to the middle bulb, the eye a little off its spine and above the plate"""
    f = W.fit(k); G = W.geo(k); b = G['mid']; So = skin.source(G, b); tp = skin.top_pair(G, b)
    high = 2.0 * (abs(tp[0]['HANG']) + G['bodies'][tp[0]['q']]['long']); pxu = min(NEAR_MOST * f[0], CUT_HIGH / high, BULB_LONG / G['bodies'][b]['long'])
    az = (skin.along(G, b) + 180.0) % 360.0 - 180.0 + EYE[0]
    return W.View(k, EYE[1], pxu=pxu, centre=(So['M'].real, So['M'].imag), az=az)


def state(i):
    """what frame i shows: 'bulbs', 'laid' (the rounds whose points' bulbs and whose stretches are there), 'net' (the
    rounds whose lines are drawn red), 'red' (how strong the red lines are)"""
    n, name, j, c = BOARD.where(i)
    if technique() == 6: return {'bulbs': (0, 1, 2, 3, 3)[n], 'laid': 0, 'net': (0, 1, 2, 3, 0)[n], 'red': 0.0 if n == 4 else 1.0, 'labels': {}}
    return {'bulbs': (0, 1, 1, 2, 2)[n], 'laid': (0, 0, 1, 1, 2)[n], 'net': (0, 1, 1, 2, 0)[n], 'red': 0.0 if n == 4 else 1.0, 'labels': {}}


def eighth(G, b, v):
    """the eighth of the middle bulb's skin above the plate whose middle is nearest the eye -> (the end of the spine
    it reaches to: 1 far, 0 root; the side of the spine: 1 left, -1 right; 1 above the plate)"""
    def far(e8): X = mid.at(G, b, e8, mid.N / 3.0, mid.N / 3.0); return float(v.far(complex(X[0], X[1]), float(X[2])))
    return min((e8 for e8 in mid.eighths(G, b) if e8[2] > 0), key=far)


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    tech = technique(); v = view(k); Sc = W.Scene(k, v); Sc.way = APPROACH; Sc.swell_to(1.0); G = Sc.G; Sc.flat(1.0); b = G['mid']
    for q in W.spine(G): Sc.copy((q,), 1.0, 1.0)
    skin.put_yz(Sc, b, body=False)                                       # the line of part C's slide 2: its bulbs (its own body lies under the skin)
    mid.put_skin(Sc, b)
    if st['bulbs'] > 0: mid.put(Sc, b, tech, st['bulbs'], st['laid'])
    img = B.frame(); img.alpha_composite(Sc.image())
    if st['red'] > 0:
        e8 = eighth(G, b, v); Sch = mid.scheme(G, b, tech, e8, mid.ROUNDS[tech])
        for q, h in mid.triangle(G, b, e8): Sc.curve(img, q, h, skin.RED, WIDE[0], st['red'], slack=0.02)
        for X, rd in Sch['net']:
            if rd <= st['net']: Sc.curve(img, X[:, 0] + 1j * X[:, 1], X[:, 2], skin.RED, WIDE[rd], st['red'], slack=0.02)
        for X, rd, lam, what in Sch['dots']:
            if rd <= st['net'] and DOT[what][rd] > 0: Sc.dot(img, complex(X[0], X[1]), float(X[2]), skin.RED, DOT[what][rd], st['red'], slack=0.02)
    return img


def draw(k, i): return picture(k, state(i))


# ------------------------------------------------------------------------------------------------ the steps' lines, counted
def _listed(ws):
    ws = list(ws); return ws[0] if len(ws) == 1 else ', '.join(ws[:-1]) + ' and ' + ws[-1]


def _degs(lams): return _listed(mid.degrees(l) for l in sorted(lams))


def _bulb(lam):
    """the bulb at lam, as the lines name it: 'a 45 bulb', 'an 11.25 bulb'"""
    d = mid.degrees(lam); return ('an %s bulb' if d[0] == '8' or d.split('.')[0] in ('11', '18') else 'a %s bulb') % d


def _up(s): return s[:1].upper() + s[1:]


def _verdict(It):
    """what is counted for one point's bulb, as a sentence (slide_common.VERDICT)"""
    d = mid.degrees(It['lam']); al = S.ALL.get(It['of'], 'all %d' % It['of']); one = _up(_bulb(It['lam'])); both = _up(_listed(_bulb(l) for l in [It['lam']] + list(It['ties'])))
    if It['next'] == It['of']: return S.VERDICT['one'] % (one, al) if not It['ties'] else S.VERDICT['several'] % (both, al, d)
    return S.VERDICT['most'] % (al, one, S.NUM.get(It['next'], It['next'])) if not It['ties'] else S.VERDICT['most_several'] % (al, both, S.NUM.get(It['next'], It['next']), d)


def _halves(bulbs):
    """the bulbs halfway on lines between two of a kind, as a sentence (slide_common.HALVES)"""
    on = [It for It in bulbs if It['on']]; names = sorted({l for It in on for l in [It['lam']] + list(It['ties'])})
    if not on: return ''
    return S.HALVES['one'] if len(names) == 1 else S.HALVES['several'] % _up(_listed(_bulb(l) for l in names))


def _groups(bulbs):
    """the points of one round by what they lie between, as a sentence (slide_common.GROUPS)"""
    seen = []
    for It in bulbs:
        key = (tuple(sorted(It['labels'])), It['lam'])
        if key not in seen: seen.append(key)
    text = _up(', '.join(S.GROUP % (_degs(labs), _bulb(lam)) for labs, lam in sorted(seen)))
    return S.GROUPS['one' if all(not It['ties'] and It['next'] == It['of'] for It in bulbs) else 'some'] % text


def _sizes(sz):
    sz = sorted(sz)
    if len(sz) <= 3: return S.SIZES['few'] % _listed('%.2f' % x for x in sz)
    return S.SIZES['many'] % ('%.2f' % sz[0], '%.2f' % sz[-1])


def _big(bulbs, what='f', form='%.2f'):
    f = sorted(It[what] for It in bulbs if It.get(what)); lo, hi = (form % f[0], form % f[-1]) if f else ('', '')
    return S.BIG['one'] % lo if lo == hi else S.BIG['many'] % (lo, hi)


def _count(bulbs, words):
    n = len(bulbs); one = sum(1 for It in bulbs if not It['ties'])
    if 'none' not in words: return words['all' if one == n else 'some']
    return words['all'] % n if one == n else words['none'] % n if one == 0 else words['some'] % (n, S.HAVE[1] if one == 1 else S.HAVE[0] % one, n - one)


def lines(k, way):
    """the steps' lines for fractal k and the menu's choice `way`, made from what mid.py counts on the triangle the
    red lines are drawn on (mid.told): which bulb each point gets and whether another is as good, and how many times
    as large the lines are laid. The page shows them in place of the fixed lines. Each is (the words in bold, the rest)"""
    way = int(way); G = W.geo(k); b = G['mid']; old = getattr(W, 'WAY', None); W.WAY = way
    try: v = view(k)
    finally: W.WAY = old
    e8 = eighth(G, b, v); T = mid.told(G, b, way, e8); R1 = T.get(1, {'bulbs': [], 'sizes': []}); R2 = T.get(2, {'bulbs': [], 'sizes': []})
    pts = [It for It in R1['bulbs'] if not It['on']]; first = pts[0] if pts else None
    said = {'labels': _degs(first['labels']) if first else '', 'verdict': _verdict(first) if first else '', 'halves': _halves(R1['bulbs']),
            'groups': _groups(pts) if pts else '', 'big': _big(pts), 'fill': _big(pts, 'fill', '%.0f')}
    L = {0: S.TRIANGLE, 1: (S.FIRST[way][0], S.FIRST[way][1] % said)}
    if way == 6:
        R3 = T.get(3, {'bulbs': [], 'sizes': []}); every = R1['bulbs'] + R2['bulbs'] + R3['bulbs']
        L[2] = (S.CIRCLES[2][0], S.CIRCLES[2][1] % {'groups': _groups(R2['bulbs']), 'fill': _big(R2['bulbs'], 'fill', '%.0f')})
        L[3] = (S.CIRCLES[3][0], S.CIRCLES[3][1] % {'groups': _groups(R3['bulbs']), 'fill': _big(R3['bulbs'], 'fill', '%.0f')})
        L[4] = (S.CIRCLES[4][0], S.CIRCLES[4][1] % {'count': _count(every, S.CIRCLE_COUNT)})
        return L
    sz = R1['sizes']
    L[2] = (S.SECOND[0], S.SECOND[1] % {'sizes': _sizes(sz), 'agree': S.AGREE['yes' if max(sz) / min(sz) <= S.AGREE_WITHIN[0] else 'nearly' if max(sz) / min(sz) <= S.AGREE_WITHIN[1] else 'no']})
    L[3] = (S.AGAIN[0], S.AGAIN[1] % {'pieces': S.PIECES[way], 'count': _count(R2['bulbs'], S.COUNT)})
    L[4] = (S.RESULT[0], S.RESULT[1] % {'sizes': _sizes(R2['sizes']) if len(R2['sizes']) > 3 else S.SIZES['few'] % _listed('%.2f' % x for x in sorted(R2['sizes']))})
    return L


def prepare(k):
    """before the frames are drawn by several processes: the skin and all that stands on it are worked out once"""
    G = W.geo(k); b = G['mid']; skin.inner(G, b); skin.yz_parts(G, b); mid.plan(G, b, technique())
