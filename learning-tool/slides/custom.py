# -*- coding: utf-8 -*-
"""custom.py : a fractal of the reader's own. The three fractals of the slides stand in base.py's table FRACTALS, one
row each, and parts of a row were set by hand. Here a row is worked out from c alone, so that every program that asks
the table (base, lines, wish, rules, lie, cslide) runs for any c whose fractal has bulbs.

    import custom
    custom.use(complex(-0.5044, 0.5628))      # the row stands in base.FRACTALS[custom.K] from here on
    import cslide as C
    C.shapes('c1', custom.K)                  # ... and everything that takes a fractal's number takes custom.K

What is worked out, and how (python custom.py prints it for the three fractals beside their hand-set rows):
    colours   how many bulbs the path of 0 goes round before it is back: the length of its cycle (lines.cycle)
    angle     the plate is rotated so that the fractal's long axis lies across the picture, with c towards the eye
              (c on the x-axis: no rotation). This gives 0, 225 and 243 degrees for the three; their rows have 0, 230, 240.
    window    the whole fractal, with a little room round it; no end fades out
    pxu       picture points to a unit, so that the window is as wide in the picture as the three fractals' windows are
    spot, height, higher, cut      part B's point over the flat fractal: the spot lies in the middle bulb, 0.55 of the
              way from its deepest place to its edge, towards the right of the picture; the point stands 0.8 times as
              high as the spot is far from the edge (the three rows: found by a search, 0.8 to 1.1 times)

A c whose path of 0 flies off, or settles on no cycle of at most 64 points, has no bulbs: use() raises NoBulbs.
One fractal of the reader's own at a time: use() another c in a fresh run of python (the programs keep what they have
worked out for a fractal's number).
"""
import os, sys, math, colorsys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B

K = 4                                # the number of the reader's own fractal in base.FRACTALS (0, 1, 3 are the three; 9 is the set of slide 10)
NAME = 'Custom'
WIDE = 866.0                         # picture points the window is wide: what the three rows' pxu times their windows' widths come to
ROOM = 0.06                          # units of room round the fractal in its window
SPOT_AT = 0.55; HEIGHT_OF = 0.8


class NoBulbs(ValueError):
    """the fractal of this c has no bulbs"""


def colours(n):
    """base's bulb colours, and more of them when a fractal goes round more than four bulbs: as strong and as light as the pink"""
    out = [tuple(c) for c in B.COLOURS[:4]]
    for i in range(4, n):
        r, g, b = colorsys.hls_to_rgb((0.58 + 0.381966 * (i - 4)) % 1.0, 0.56, 0.42); out.append((int(r * 255), int(g * 255), int(b * 255)))
    return out[:max(n, 4)]


def _inside(c, step=0.005, n=240):
    g = np.arange(-2.0, 2.0 + step / 2, step); z = g[None, :] + 1j * g[:, None]; z0 = z.copy(); ins = np.ones(z.shape, bool)
    for _ in range(n):
        z[ins] = z[ins] * z[ins] + c; ins &= (np.abs(z) <= 2.0); z[~ins] = 0
    return z0, ins


def angle(c, p=None):
    """degrees the plate is rotated: the fractal's long axis across the picture, c towards the eye"""
    c = complex(c)
    if abs(c.imag) < 1e-9: return 0.0
    if p is None: z0, ins = _inside(c); p = z0[ins]
    q = p - p.mean(); xx = float(np.mean(q.real ** 2)); yy = float(np.mean(q.imag ** 2)); xy = float(np.mean(q.real * q.imag))
    if abs(xx - yy) < 1e-4 * (xx + yy) and abs(xy) < 1e-4 * (xx + yy): return 0.0          # as round as a disc: no long axis
    a = 0.5 * math.degrees(math.atan2(2 * xy, xx - yy))                                  # the long axis, degrees from the x-axis
    for turn in ((-a) % 360.0, (180.0 - a) % 360.0):
        t = math.radians(turn)
        if (c * complex(math.cos(t), math.sin(t))).imag <= 0: return float(round(turn))
    return float(round((-a) % 360.0))


def row(c):
    """the row of base.FRACTALS for the fractal of c (see the head of this file)"""
    import lines as L
    c = complex(c); cyc = L.cycle(c)
    if cyc is None: raise NoBulbs('the fractal of c = %r has no bulbs: the path of 0 flies off, or settles on no cycle of at most 64 points' % (c,))
    z0, ins = _inside(c); p = z0[ins]
    if len(p) < 50: raise NoBulbs('the fractal of c = %r has no bulb wide enough to be drawn' % (c,))
    ang = angle(c, p); t = math.radians(ang); rot = complex(math.cos(t), math.sin(t)); pr = p * rot
    X0, X1 = float(pr.real.min()) - ROOM, float(pr.real.max()) + ROOM; Y0, Y1 = float(pr.imag.min()) - ROOM, float(pr.imag.max()) + ROOM
    half = max(abs(Y0), abs(Y1)); Y0, Y1 = -half, half
    pxu = round(WIDE / (X1 - X0), 2)
    # part B's point: over a spot of the middle bulb (the bulb that holds 0), towards the right of the picture
    from scipy import ndimage as ndi
    step = 0.005; lab, n = ndi.label(ins); g0 = int(round(2.0 / step)); me = lab[g0, g0]
    if me == 0: raise NoBulbs('the fractal of c = %r has no middle bulb' % (c,))
    dt = ndi.distance_transform_edt(lab == me) * step; iy, ix = np.unravel_index(int(np.argmax(dt)), dt.shape)
    deep = z0[iy, ix]; depth = float(dt[iy, ix]); spot = deep + SPOT_AT * depth / rot
    j = int(round((spot.imag + 2.0) / step)); i = int(round((spot.real + 2.0) / step)); far = float(dt[j, i]) if lab[j, i] == me else 0.3 * depth
    height = round(HEIGHT_OF * max(far, 0.2 * depth), 3)
    return {'name': NAME, 'c': c, 'colours': int(cyc['p']), 'pxu': pxu, 'angle': ang,
            'window': (round(X0, 4), round(X1, 4), round(Y0, 4), round(Y1, 4)), 'fades': {},
            'spot': complex(round(spot.real, 3), round(spot.imag, 3)), 'height': height, 'higher': round(2.3 * height, 3), 'cut': round(3 * height, 3),
            'strokes': None, 'mid2': (480, 381), 'mid3': (480, 300), 'grid': None}


def label(k, L, anchors, words):
    """the place of a label that more.white_place looked for: L, when it found one. When no white ground is free near
    what the words name, one of the three fractals stops the run (its slide is set until every label has room); the
    reader's own fractal gets the words beside the first place they name. anchors: as white_place takes them"""
    if L is not None: return L
    if k != K: raise SystemExit('fractal %d: no white ground for the label %r' % (k, words))
    import more as M
    a = np.asarray(anchors, float).reshape(-1, 2)[0]; x0, y0 = float(a[0]), float(a[1])
    wide = B.SS * (M._text_wide(words) + 16); reach = 30 * B.SS; right = x0 + reach + wide < B.SIZE[0] * B.SS
    return {'text': words, 'frm': (x0 + 8 * B.SS * (1 if right else -1), y0), 'to': (x0 + reach * (1 if right else -1), y0), 'side': 'l' if right else 'r'}


def use(c):
    """the fractal of c becomes the fractal number K of every program. -> its row"""
    r = row(c); B.F[K] = r
    while len(B.COLOURS) < r['colours']: B.COLOURS.append(colours(len(B.COLOURS) + 1)[-1])
    return r


if __name__ == '__main__':
    for k in B.K_ALL:
        was = B.F[k]; r = row(was['c'])
        print('%-8s by hand: %d colours, angle %5.1f, %.2f points to a unit, window %s, spot %s, height %.3f' % (
            was['name'], was['colours'], was['angle'], was['pxu'], was['window'], was['spot'], was['height']))
        print('%-8s from c : %d colours, angle %5.1f, %.2f points to a unit, window %s, spot %s, height %.3f' % (
            '', r['colours'], r['angle'], r['pxu'], r['window'], r['spot'], r['height']))
    for a in sys.argv[1:]:
        c = complex(a.replace(' ', '')); print(c, row(c))
