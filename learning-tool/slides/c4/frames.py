# -*- coding: utf-8 -*-
"""frames.py : the pictures of part C's slide 6, "where the vertical bulbs and the line across come from". Run by cslide.py:

    python ..\\cslide.py c4               the whole slide          python ..\\cslide.py c4 --only 0,18,40    a first look

Nothing comes from the manual approach but what the slide says it is told: each body's line, and which places of the flat fractal
belong to a body (the body with what hangs on its sides: its family). What stands on a body's upright surface: the
places of the body's family rotated a quarter round the body's line, each kept because its flat point stays: slide
1's second copy (wish.Scene.copy). The swelling: part B's sphere test (part B's slide 4) with the upright surface in the flat
plane's place, so a place of a copy reaches as far out of its surface as its flat point is from the edge of the flat
fractal (wish.Scene.swell_to(1)).

The point the slide follows (site): a point of the middle body's upright surface above the line, taken where its
sphere shows largest in the close view of steps 3 and 4. For that view the sphere has to stand clear of the plate,
the circle laid flat has to lie clear of the sphere in the picture, and all of it has to have room in the frame.

The eight steps (the numbers of frames are the same for the three fractals):
    0  one frame: the plate, the lines and the upright surfaces
    1  the point comes in with the dashed line down to the line; a copy of it slides down a quarter circle to its
       flat point; the label
    2  the point goes; the whole second copy grows on the surfaces from the lines upward and downward
    3  the picture comes closer to the point; a point beside the surface comes in with the dashed line to the
       surface; the sphere grows round the place where that line ends, with its circle in the surface; the label
    4  a copy of the circle is rotated down round the line onto the plate; the label
    5  all that goes and the picture goes back to the whole fractal; the plate swells into part B's shape, then the
       copies swell the same way
    6  the lines across of the flat fractal's bulbs come into that picture, the largest bulb's first: what the same
       test keeps round a bulb's arm and round its upright (the points across.py draws are the points lie.py's
       test keeps there: slide 8)
    7  one frame: the same test taken again round the three lines of every body of a copy, three rounds: the last
       picture of slide 4 (its frames.py draws it), with the vertical bulbs and the lines across of every bulb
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
import lie as LI
import cslide as C
import custom

S = C.words(HERE)
PARTS = {
    0: (('still', 1),),
    1: (('point', 6), ('rotate', 14), ('label', 3)),
    2: (('go', 3), ('fill', 16), ('hold', 2)),
    3: (('closer', 12), ('point', 5), ('sphere', 8), ('label', 3)),
    4: (('down', 18), ('label', 3)),
    5: (('go', 3), ('back', 12), ('flat', 9), ('copies', 12), ('hold', 2)),
    6: (('across', 8), ('hold', 2)),
    7: (('still', 1),),
}
BOARD = C.Board(PARTS)
EYE = float(W.EYE)
SURFACE_LEAST = 0.1                  # bodies of the spine with a line shorter than this get no surface drawn (their copies stand all the same)
SHARE = 0.85                         # the sphere's size: this share of the room its flat point has in the flat fractal
CLEAR = 1.25                         # the sphere's middle stands at least this many times the sphere's size above the plate
APART = 0.3                          # the circle laid flat lies at least this share of its size clear of the sphere in the picture
NEAR_MOST = 3.2                      # the close view is at most this many times as large as the whole one,
ROOM = (780.0, 430.0)                # and the point, its sphere, the line and the circle laid flat have this room in it (picture points)
ALIKE = 0.995                        # the two sides of a line are alike when this share of a family's places has its mirror place in the flat fractal
BALL_MOST = 84.0                     # and the sphere is at most this many picture points in size there
BALL = 0.62                          # how strong the sphere is drawn (1: base's sphere of the stills)
VERSION = 'c4 6'


# ============================================================================================ the point the slide follows
_site = {}


def site(k):
    """the point of the middle body's upright surface the slide follows: 'q' the place of the line under it, 'h' its
    height, 'n' the direction across the surface to the side its flat point lies on, 'p' its flat point, 'r' the size
    of the sphere round it, 'front' the direction from it across the surface toward the eye, 'sense' (1: the point
    stands above the line as wish stands its flat point up; -1: wish stands that side underneath, which is as good
    where the two sides of the line are alike), 'pxu' and 'mid' the close view: picture points to a unit, and where
    the line's place q stands in the frame. In another way than the first (wish.WAY) the point stands where that way
    stands its flat point up, and the point has to come back to its flat point when the test lays it down (lie.lay)."""
    way = int(W.WAY); key = (k, way)
    if key in _site: return _site[key]
    G = W.geo(k); mid = G['mid']; Bm = G['bodies'][mid]; f = W.fit(k); e = math.radians(EYE); cs, sn = math.cos(e), math.sin(e)
    ys, xs = np.nonzero(Bm['member'][G['full']] & G['inside']); P = (G['x0'] + xs * G['step']) + 1j * (G['y0'] - ys * G['step']); labs = G['full'][ys, xs]
    r = SHARE * G['far'][ys, xs].astype(np.float64)
    if way == 1:
        Lz, n, off = W.lay(Bm, P, labs); h = np.abs(off); n = n * np.where(off >= 0, 1.0, -1.0); sense = np.where(off * Bm['up'] >= 0, 1.0, -1.0)
        # where the two sides of the line are alike, either side may be the one that stands above
        alike = float(R.look(G, G['inside'], Lz - h * n, False).mean()) >= ALIKE
        true = np.abs(Lz + h * n - P) < 2 * G['step']; d = h * n
    else:
        Sc = LI.scene(k, way); Lz, hr = Sc.stand((mid,), (1.0,), 0.0, P, labs); h = np.abs(hr); sense = np.where(hr >= 0, 1.0, -1.0); alike = False
        out = Sc.stand((mid,), (1.0,), 0.0, P, labs, h=1e-4)[0] - Lz; n = out / np.maximum(np.abs(out), 1e-300); d = P - Lz
        n = n * np.where((d * np.conj(n)).real >= 0, 1.0, -1.0)
        done, back, _t = LI.lay(k, mid, Lz, hr, way); true = done & (np.abs(back - P) < 2 * G['step'])
    # in the picture, in units from the line's place (right, up): the point at (0, h cs), its flat point at (dx, py)
    dx = d.real; py = d.imag * sn; dy = h * cs - py
    apart = np.maximum(np.abs(dy) - r * (1.0 + sn), np.abs(dx) - 2.0 * r)
    top = h * cs + r; low = np.minimum(0.0, py - r * sn); left = np.minimum(-r, dx - r); right = np.maximum(r, dx + r)
    pxu = np.minimum(NEAR_MOST * f[0], np.minimum(ROOM[0] / np.maximum(right - left, 1e-9), ROOM[1] / np.maximum(top - low, 1e-9)))
    ok = (r > 0) & (h >= CLEAR * r) & (apart >= APART * r) & true & ((sense > 0) | alike)
    if not ok.any(): raise SystemExit('fractal %d: no point of the middle body\'s surface has room for its sphere' % k)
    i = int(np.argmax(np.where(ok, r * pxu, -1.0))); u = max(f[0], min(float(pxu[i]), BALL_MOST / float(r[i]))); cx = float(left[i] + right[i]) / 2.0; cy = float(top[i] + low[i]) / 2.0
    nn = complex(n[i]); T = {'q': complex(Lz[i]), 'h': float(h[i]), 'n': nn, 'p': complex(P[i]) if way != 1 else complex(Lz[i] + h[i] * n[i]), 'r': float(r[i]), 'body': mid, 'lab': int(labs[i]),
                             'sense': float(sense[i]), 'front': nn if nn.imag < 0 else -nn, 'pxu': u, 'mid': (W.MID[0] - cx * u, W.MID[1] + cy * u)}
    _site[key] = T; return T


def view(k, near=0.0):
    """the view: near 0 the whole fractal, 1 close to the point (site); between them the picture grows evenly"""
    if near <= 0: return W.View(k, EYE)
    f = W.fit(k); T = site(k); e = C.ease(near); c0 = complex(f[1][0], f[1][1]); c = c0 + (T['q'] - c0) * e
    return W.View(k, EYE, pxu=f[0] * (T['pxu'] / f[0]) ** e, centre=(c.real, c.imag), mid=(W.MID[0] + (T['mid'][0] - W.MID[0]) * e, W.MID[1] + (T['mid'][1] - W.MID[1]) * e))


def rotated(Sc, T, P, f):
    """where flat places P near the point's flat point are when the surface they belong to is rotated up round the
    line by the share f of a quarter (0: flat on the plate, 1: upright) -> (plate places, heights)"""
    P = np.atleast_1d(np.asarray(P, complex)); labs = R.look(Sc.G, Sc.G['full'], P, 0).astype(np.int64); labs = np.where(labs > 0, labs, T['lab'])
    q, h = Sc.stand((T['body'],), (float(f),), 0.0, P, labs); return q, T['sense'] * h


def arc(Sc, T, f0, f1, n=61):
    """the quarter circle the point goes along, from the share f0 of the quarter to f1 -> (plate places, heights)"""
    ff = np.linspace(f0, f1, max(2, int(n * abs(f1 - f0)) + 1)); out = [rotated(Sc, T, T['p'], f) for f in ff]
    return np.array([complex(q[0]) for q, h in out]), np.array([float(h[0]) for q, h in out])


def rim(Sc, T, f, size, n=181):
    """the circle of the given size round the point, rotated as in rotated() -> (plate places, heights). In the first
    way: the places of the flat circle, each rotated up as the surface is. In another way a bulb's own places are
    slid by different amounts, which would bend the circle: there the true circle is carried along with its middle,
    in a plane that turns from the flat plane (f = 0) to the upright surface (f = 1)."""
    a = np.linspace(0.0, 2 * math.pi, n)
    if Sc.way == 1: return rotated(Sc, T, T['p'] + size * np.exp(1j * a), f)
    q, h = rotated(Sc, T, T['p'], f); th = float(f) * math.pi / 2.0; t = -1j * T['n']
    return complex(q[0]) + size * (np.cos(a) * t + np.sin(a) * math.cos(th) * T['n']), float(h[0]) + size * np.sin(a) * math.sin(th)


# ================================================================================================== the storyboard
def state(i):
    """what frame i shows"""
    n, name, j, c = BOARD.where(i); t = j / float(c)
    st = {'walls': 1.0, 'lines': 1.0, 'again': False, 'across': None, 'sheet': 0.0, 'point': 0.0, 'arc': None, 'marks': 1.0, 'near': 0.0, 'beside': 0.0, 'ball': 0.0, 'down': None,
          'a_flat': 0.0, 'a_copy': 0.0, 'labels': {}}
    if n == 0: pass
    elif n == 1:
        st.update(point=t if name == 'point' else 1.0, arc=None if name == 'point' else (C.ease(t) if name == 'rotate' else 1.0))
        if name == 'label': st['labels'] = {'flat': t}
    elif n == 2:
        gone = max(0.0, 1.0 - j / 3.0) if name == 'go' else 0.0
        st.update(point=1.0 if name == 'go' else 0.0, arc=1.0 if name == 'go' else None, marks=gone, sheet=0.0 if name == 'go' else (C.ease(t) if name == 'fill' else 1.0))
        if name == 'go': st['labels'] = {'flat': gone}
    elif n == 3:
        st.update(sheet=1.0, near=t if name == 'closer' else 1.0, beside=0.0 if name == 'closer' else (t if name == 'point' else 1.0),
                  ball=1.0 if name == 'label' else (C.ease(t) if name == 'sphere' else 0.0))
        if name == 'label': st['labels'] = {'middle': t}
    elif n == 4:
        st.update(sheet=1.0, near=1.0, beside=1.0, ball=1.0, down=C.ease(t) if name == 'down' else 1.0)
        if name == 'down': st['labels'] = {'middle': max(0.0, 1.0 - j / 3.0)}
        else: st['labels'] = {'kept': t}
    elif n == 6:                                                                    # step 5's last picture, and this share of the lines across of the flat fractal's bulbs
        st.update(sheet=1.0, ball=1.0, down=1.0, marks=0.0, walls=0.0, lines=0.0, a_flat=1.0, a_copy=1.0, across=t if name == 'across' else 1.0)
    elif n == 7: st.update(again=True, across=1.0)                                  # slide 4's last picture: every bulb's vertical bulbs and line across
    else:
        gone = max(0.0, 1.0 - j / 3.0) if name == 'go' else 0.0; there = 1.0 if name == 'go' else (1.0 - t if name == 'back' else 0.0)
        st.update(sheet=1.0, beside=1.0 if name == 'go' else 0.0, ball=1.0, down=1.0, marks=gone, near=there, walls=there, lines=there,
                  a_flat=C.ease(t) if name == 'flat' else (1.0 if name in ('copies', 'hold') else 0.0), a_copy=C.ease(t) if name == 'copies' else (1.0 if name == 'hold' else 0.0))
        if name == 'go': st['labels'] = {'kept': gone}
    return st


# ======================================================================================================= the drawing
def at(v, q, up=0.0):
    x, y = v.pxy(complex(q), up); return float(x), float(y)


def dashes(img, pts, colour, width=2.2, on=4, off=3, strong=1.0, space=None):
    """space: the places of space the line runs through (plate places, heights), for the 3D view"""
    if strong <= 0 or len(pts) < 2: return
    if W.REC is not None:
        if space is not None: W.rec('line', q=np.asarray(space[0], complex), h=np.asarray(space[1], float), colour=tuple(colour), width=float(width), strong=float(strong), dash=True)
        return
    ov = B._layer(img); B._dashed(ImageDraw.Draw(ov), pts, tuple(colour) + (255,), int(width * B.SS), on, off); B._put(img, ov, strong)


def straight(a, b, n=40): return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]


def ball_at(img, v, q, up, size, strong=1.0):
    """a whole sphere round the place of space (plate place q, `up` above it), shaded as base's sphere"""
    if strong <= 0: return
    if W.rec('ball', q=complex(q), h=float(up), r=float(size), colour=tuple(B.BALL), strong=float(strong)): return
    cx, cy = at(v, q, up); Rr = size * v.u
    if Rr < 0.4: return
    r = int(math.ceil(Rr)) + 2; ix, iy = int(round(cx)), int(round(cy))
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; a = (xx - (cx - ix)) / Rr; b = -(yy - (cy - iy)) / Rr; rr = a * a + b * b; w = np.sqrt(np.clip(1 - rr, 0, 1))
    L = np.array([-0.45, 0.55, 0.70]); L = L / np.linalg.norm(L); Hh = L + np.array([0, 0, 1.0]); Hh = Hh / np.linalg.norm(Hh)
    lam = np.clip(a * L[0] + b * L[1] + w * L[2], 0, 1); spec = np.clip(a * Hh[0] + b * Hh[1] + w * Hh[2], 0, 1) ** 46
    rgb = np.clip(np.array(B.BALL)[None, None, :] * (0.38 + 0.62 * lam)[..., None] + 255 * 0.42 * spec[..., None], 0, 255)
    alpha = (rr < 1) * np.clip((1 - np.sqrt(rr)) * Rr / 1.2, 0, 1) * 0.93 * 255 * strong
    B._put_tile(img, Image.fromarray(np.dstack([rgb, alpha]).astype(np.uint8), 'RGBA'), ix - r, iy - r)


def spot_at(img, v, q, up, strong=1.0, ink=1.0):
    """base's flat point (a dark dot with a white rim) at a place of space"""
    if strong <= 0: return
    if W.rec('dot', q=complex(q), h=float(up), colour=tuple(B.faint(B.INK, ink)), radius=float(B.R_SPOT), strong=float(strong)): return
    x, y = at(v, q, up); r = B.R_SPOT * B.SS; ov = B._layer(img)
    ImageDraw.Draw(ov).ellipse((x - r, y - r, x + r, y + r), fill=B.faint(B.INK, ink) + (255,), outline=B.WHITE + (255,), width=int(1.6 * B.SS)); B._put(img, ov, strong)


def ring_up(img, v, Sc, T, size, strong=1.0):
    """the circle where the sphere meets the upright surface, drawn over the sphere: the half seen through the sphere
    dashed and pale, the half on the eye's side dark (as base's ring on the plate)"""
    if strong <= 0 or size <= 0: return
    q, h = rim(Sc, T, 1.0, size, 241)
    if W.rec('line', q=q, h=h, colour=tuple(B.INK), width=3.2, strong=float(strong)): return
    pts = v.ppts(q, h); near = (-(q - T['q']).imag * v.cos + (h - T['h']) * v.sin) > 0
    ov = B._layer(img); d = ImageDraw.Draw(ov); i = 0; n = len(pts)
    while i < n - 1:                                                       # runs of places on the same side of the sphere
        j = i
        while j < n - 1 and near[j + 1] == near[i]: j += 1
        run = pts[i:min(j + 2, n)]
        if near[i]: d.line(run, fill=B.INK + (255,), width=int(3.2 * B.SS), joint='curve')
        else: B._dashed(d, run, B.LIGHT + (255,), int(2.0 * B.SS))
        i = j + 1
    B._put(img, ov, strong * min(1.0, size * v.u / (6.0 * B.SS)))


def ring_laid(img, v, Sc, T, f, strong=1.0):
    """the copy of the circle, rotated down to the share f of a quarter (0: flat on the plate): a see-through patch and its rim"""
    if strong <= 0: return
    q, h = rim(Sc, T, f, T['r'])
    if W.rec('fill', q=q, h=h, colour=tuple(B.INK), width=3.2, strong=float(strong)): return
    pts = v.ppts(q, h); ov = B._layer(img); d = ImageDraw.Draw(ov)
    d.polygon(pts, fill=B.INK + (46,)); d.line(pts, fill=B.INK + (255,), width=int(3.2 * B.SS), joint='curve'); B._put(img, ov, strong)


def point_at(img, v, q, up, strong=1.0, ink=1.0):
    """base's point in space (a white dot with a dark rim) at the plate place q, `up` above it"""
    if strong <= 0: return
    if W.rec('dot', q=complex(q), h=float(up), colour=(255, 255, 255), radius=float(B.R_POINT), strong=float(strong), rim=tuple(B.faint(B.INK, ink))): return
    B.point(img, v, complex(q) / v.rot, up, strong, ink)


def flat_spot(img, v, q, strong=1.0):
    """base's flat point (a dark dot with a white rim) on the plate at the plate place q"""
    if strong <= 0: return
    if W.rec('dot', q=complex(q), h=0.0, colour=tuple(B.INK), radius=float(B.R_SPOT), strong=float(strong)): return
    B.spot(img, v, complex(q) / v.rot, strong)


def down_line(img, v, q, top, strong=1.0):
    """base's dashed line from the place of space (q, top) straight down to the plate"""
    if strong <= 0: return
    if W.rec('line', q=np.array([complex(q), complex(q)]), h=np.array([float(top), 0.0]), colour=tuple(B.INK), width=2.0, strong=float(strong), dash=True): return
    B.line_down(img, v, complex(q) / v.rot, top, 0.0, strong, trim=(B.R_POINT, 0.0))


def picture(k, st, labels=True):
    """the frame of fractal k in the state st (RGBA at drawn size)"""
    if st['again']: F2 = again(); return F2.picture(k, dict(F2.state(F2.BOARD.n - 1), across=st['across'], arm=None, up=None), labels=False)
    v = view(k, st['near']); Sc = W.Scene(k, v); G = Sc.G; T = site(k); rot = v.rot; spine = W.spine(G)
    if st['a_flat'] > 0 or st['a_copy'] > 0: Sc.swell_to(1.0)
    Sc.flat(st['a_flat'])
    if 0 < st['sheet'] < 1:
        Hh, top = W.stood_high(k); mask = Hh <= st['sheet'] * top + 1e-6
        for b in spine: Sc.copy((b,), 1.0, 0.0, only=mask)
    elif st['sheet'] >= 1:
        for b in spine: Sc.copy((b,), 1.0, st['a_copy'])
    if st['across']: again().lines_across(Sc, st['across'], 1)            # the flat fractal's bulbs alone (slide 4's frames.py lays them)
    img = B.frame(); img.alpha_composite(Sc.image()); walls = W.surfaces(G, SURFACE_LEAST)
    if st['walls'] > 0:
        for zz, reach, ids in walls: Sc.wall_on(img, zz, -reach, reach, st['walls'])
    if st['lines'] > 0:
        for zz, reach, ids in walls: Sc.curve(img, zz, W.PLATE / 2.0 + 0.002, W.LINE, 2.2, st['lines'], slack=10.0)
    m = st['marks']
    if st['point'] > 0 and m > 0:                                             # step 1: the point, and its copy on the way down to its one flat point
        down_line(img, v, T['q'], T['h'], st['point'] * m)
        if st['arc'] is not None:
            q, h = arc(Sc, T, 1.0, 1.0 - st['arc']); dashes(img, v.ppts(q, h), W.LINE, 2.2, 4, 3, m, space=(q, h))
            point_at(img, v, q[-1], float(h[-1]), m, ink=0.55)
            if st['arc'] >= 1: flat_spot(img, v, T['p'], m)
        point_at(img, v, T['q'], T['h'], st['point'] * m)
    if st['beside'] > 0 and m > 0:                                            # steps 3 and 4: the point beside the surface, its sphere, the circle
        s = st['beside'] * m; bq = T['q'] + T['r'] * T['front']
        ball_at(img, v, T['q'], T['h'], T['r'] * st['ball'], BALL * m); ring_up(img, v, Sc, T, T['r'] * st['ball'], m)
        a, b = at(v, bq, T['h']), at(v, T['q'], T['h']); room = B.R_POINT * B.SS / max(1e-9, math.hypot(b[0] - a[0], b[1] - a[1]))
        a = (a[0] + (b[0] - a[0]) * min(1.0, room), a[1] + (b[1] - a[1]) * min(1.0, room))
        dashes(img, straight(a, b, 24), B.LIGHT if st['ball'] > 0.5 else B.INK, 2.0, 2, 2, s, space=(np.array([bq, T['q']]), np.array([T['h'], T['h']])))
        if st['down'] is not None:
            f = 1.0 - st['down']; q, h = arc(Sc, T, 1.0, f); dashes(img, v.ppts(q, h), W.LINE, 2.2, 4, 3, m, space=(q, h))
            ring_laid(img, v, Sc, T, f, m); spot_at(img, v, complex(q[-1]), float(h[-1]), m, ink=1.0 if f <= 0 else 0.55)
        spot_at(img, v, T['q'], T['h'], s); point_at(img, v, bq, T['h'], s)
    if labels:
        for name, strong in st['labels'].items():
            L = label(k, name); B.label(img, L['frm'], L['to'], L['text'], L['side'], strong)
    return img


def again():
    """slide 4's frames.py: it lays the lines across, and its last picture is the test taken again round the three
    lines of every body of a copy"""
    F2 = C._module(os.path.join(HERE, '..', 'c2'), 'frames')
    if F2.POINTED != 1.0: raise SystemExit("slide 4 does not draw part B's shape (its POINTED is %g): its last picture is not what this slide's last step says" % F2.POINTED)
    return F2


def draw(k, i): return picture(k, state(i))


# ================================================================================================================ the labels
def _find(k):
    """every label's place, found once on the frame in which what it names is whole. In the close view the upright
    surfaces fill the frame: there a label may stand on a surface (it has a white ground of its own), where nothing
    else is"""
    T = site(k); out = {}
    for name, step, part, text in (('flat', 1, 'rotate', S.LABEL_FLAT), ('middle', 3, 'sphere', S.LABEL_MIDDLE), ('kept', 4, 'down', S.LABEL_KEPT)):
        st = state(BOARD.last_of(step, part)); v = view(k, st['near']); img = picture(k, dict(st, walls=0.0) if st['near'] > 0 else st, labels=False)
        if name == 'flat': anchors = [at(v, T['p'])]
        elif name == 'middle': anchors = [at(v, T['q'], T['h'])]
        else: anchors = [at(v, T['p'] + T['r'] * v.on_plate(a) * v.rot) for a in (-math.pi / 2, 0.0, math.pi, math.pi / 2)]      # on the rim of the circle laid flat
        L = M.white_place(img, anchors, text, gauge=False)
        if name == 'middle' and L is None:
            # no free ground near the sphere in this close view: beside the sphere, on a white ground of its own
            wide = B.SS * (M._text_wide(text) + 16); x0, y0 = anchors[0]; reach = T['r'] * v.u + 22 * B.SS; right = x0 + reach + wide < B.SIZE[0] * B.SS
            L = {'text': text, 'frm': (x0, y0), 'to': (x0 + 0.87 * reach * (1 if right else -1), y0 - 0.5 * reach), 'side': 'l' if right else 'r'}
        if name == 'kept':
            # beside the circle laid flat, on a white ground of its own: free ground is far away in the close view
            wide = B.SS * (M._text_wide(text) + 16); x0, y0 = at(v, T['p']); reach = T['r'] * v.u + 22 * B.SS; right = x0 + reach + wide < B.SIZE[0] * B.SS
            L = {'text': text, 'frm': (x0 + (reach - 16 * B.SS) * (1 if right else -1), y0), 'to': (x0 + reach * (1 if right else -1), y0), 'side': 'l' if right else 'r'}
        L = custom.label(k, L, anchors, text)
        out[name] = {'text': L['text'], 'frm': list(L['frm']), 'to': list(L['to']), 'side': L['side']}
    return out


_labels = {}


def label(k, name):
    """a label's place: kept in the cache, in a file of its own for each way of standing bulbs upright"""
    key = (k, int(W.WAY))
    if key not in _labels:
        sig = '%s|%s|%r' % (VERSION, R._sig(k), sorted(PARTS.items())) + ('' if W.WAY == 1 else '|way %d' % W.WAY) + W.way_sig(W.WAY)
        _labels[key] = C.kept_labels('c4' + C.way_tag(W.WAY), k, sig, lambda: _find(k))
    return _labels[key][name]


def prepare(k):
    """before the frames are drawn by several processes: what they share is worked out once"""
    W.geo(k); W.stood_high(k); site(k); [label(k, name) for name in ('flat', 'middle', 'kept')]; again().prepare(k)
