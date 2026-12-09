# -*- coding: utf-8 -*-
"""pairs.py : two points of the circle in place of the whole circle, and a reset after each iteration. Six pairs.

A point in space is (z, h): z the flat spot under it (a complex number), h its height (>= 0). Its sphere has its
middle at z on the flat plane and is as big as the point is high: its circle is the circle round z with the radius h,
its top is the point. Write r = |z| and u = z / r, the direction from the fractal's middle (the place 0) to the spot.

Only two points of the circle are followed, opposite each other on a line through the spot: z + h*d and z - h*d, where
d is the line's direction (a complex number of the length 1). One iteration of the 2D formula (w goes to w*w + c) moves
both. Then the reset: a fresh round sphere is put on the two moved points, its middle half way between them, its
circle through both. Nothing is picked at the reset: two points fix the sphere. Its top is the new point:

    new spot    half way between the two moved points      z*z + h*h*d*d + c
    new height  half the distance between them             2*r*h

What is chosen is the line the two points lie on:

    key      the list's words                                                    the line's direction d
    sides    the two side points, found again after each reset                   i*u, found again at every reset
    ends     the furthest and the nearest point, found again after each reset    u,   found again at every reset
    sides0   the two side points, their line kept from the start                 i*u0 (u0: the direction of the STARTING spot), kept
    ends0    the furthest and the nearest point, their line kept from the start  u0, kept
    cross    the two points across the direction of c                            i*c/|c|, the same for every point and iteration
    along    the two points along the direction of c                             c/|c|,   the same for every point and iteration

"The side points", "the furthest point" and "the nearest point" are slide 7's words: the points of the round circle at
z + i*h*u and z - i*h*u, at z + h*u and at z - h*u. c is the number of the 2D formula; as a place of the flat plane it
is where the fractal's middle (the place 0) goes at the first iteration. At the fractal's very middle (r = 0) the
direction u is free; 1 is taken.

The keys are for scripts only: they are never shown on a page or a picture.

    import pairs as Q
    Q.PAIRS, Q.WORD[pair]
    Q.line(pair, z, c, z0)            -> the direction d of the line at the spot z of a point that started over z0
    Q.step(pair, z, h, c, z0)         -> (new spot, new height); single numbers or arrays (z0: the starting spot)
    Q.place(pair, z, h, c, z0)        -> the two points before and after the iteration, the new point (a dict)
    Q.path(pair, z0, h0, c, n)        -> (spots, heights) after 0, 1, ..., n iterations
    Q.fate(pair, z0, h0, c)           -> (True, height after NIT iterations) or (False, iterations until flown off)
    Q.kept(pair, z0, h0, c)           -> for arrays of STARTING spots and heights: True where the point has not flown off
    Q.column(pair, z0, c, top, n)     -> (heights, kept) for n heights from 0 to top over one spot

python pairs.py prints the worked case (the Basilica's spot of the slides, 0.20 high) and checks place() against step().
"""
import numpy as np

PAIRS = ('sides', 'ends', 'sides0', 'ends0', 'cross', 'along')
WORD = {'sides': 'the two side points, found again after each reset',
        'ends': 'the furthest and the nearest point, found again after each reset',
        'sides0': 'the two side points, their line kept from the start',
        'ends0': 'the furthest and the nearest point, their line kept from the start',
        'cross': 'the two points across the direction of c',
        'along': 'the two points along the direction of c'}
NIT = 300            # iterations counted
FAR_OFF = 4.0        # a spot farther than this from the fractal's middle has flown off
HIGH_OFF = 1000.0    # a point higher than this has flown off


def _dir(z):
    r = np.abs(z)
    return np.where(r > 0, z / np.where(r > 0, r, 1), 1 + 0j)


def line(pair, z, c, z0=None):
    """The direction of the line the two points lie on (length 1), at the spot z of a point that started over z0."""
    if z0 is None: z0 = z
    if pair == 'sides':  return 1j * _dir(np.asarray(z, dtype=np.complex128))
    if pair == 'ends':   return _dir(np.asarray(z, dtype=np.complex128))
    if pair == 'sides0': return 1j * _dir(np.asarray(z0, dtype=np.complex128))
    if pair == 'ends0':  return _dir(np.asarray(z0, dtype=np.complex128))
    if pair == 'cross':  return 1j * _dir(np.asarray(c, dtype=np.complex128)) + 0 * np.asarray(z, dtype=np.complex128)
    if pair == 'along':  return _dir(np.asarray(c, dtype=np.complex128)) + 0 * np.asarray(z, dtype=np.complex128)
    raise ValueError(pair)


def step(pair, z, h, c, z0=None):
    """One iteration of the two points, then the reset: the new spot and the new height."""
    z = np.asarray(z, dtype=np.complex128); h = np.asarray(h, dtype=np.float64)
    d = line(pair, z, c, z0)
    return z * z + h * h * d * d + c, 2 * np.abs(z) * h


def place(pair, z, h, c, z0=None):
    """For one point (z, h): 'line' the direction, 'before' the two points of the round circle, 'after' the two
    moved points, 'spot' and 'height' the new point (the same as step gives)."""
    z = complex(z); h = float(h)
    d = complex(line(pair, z, c, z0)); a, b = z + h * d, z - h * d
    s, hh = step(pair, z, h, c, z0)
    return {'line': d, 'before': (a, b), 'after': (a * a + c, b * b + c), 'spot': complex(s), 'height': float(hh)}


def path(pair, z0, h0, c, n):
    zs = [complex(z0)]; hs = [float(h0)]
    for _ in range(n):
        z, h = step(pair, zs[-1], hs[-1], c, z0); zs.append(complex(z)); hs.append(float(h))
    return np.array(zs), np.array(hs)


def fate(pair, z0, h0, c, nit=NIT):
    z, h = complex(z0), float(h0)
    for i in range(nit):
        z, h = step(pair, z, h, c, z0); z = complex(z); h = float(h)
        if abs(z) > FAR_OFF or h > HIGH_OFF: return False, i + 1
    return True, h


def kept(pair, z0, h0, c, nit=NIT):
    """True where the point that starts at (z0, h0) has not flown off after nit iterations (arrays of one shape)."""
    shape = np.shape(z0)
    z = np.asarray(z0, dtype=np.complex128).ravel().copy(); h = np.asarray(h0, dtype=np.float64).ravel().copy()
    if h.size != z.size: h = np.broadcast_to(h, z.shape).copy()
    start = z.copy(); alive = np.arange(z.size); out = np.zeros(z.size, bool)
    for _ in range(nit):
        z, h = step(pair, z, h, c, start)
        ok = (np.abs(z) < FAR_OFF) & (h < HIGH_OFF)
        if not ok.all(): z, h, start, alive = z[ok], h[ok], start[ok], alive[ok]
        if alive.size == 0: break
    out[alive] = True
    return out.reshape(shape)


def column(pair, z0, c, top, n=600):
    hs = np.linspace(0.0, top, n)
    return hs, kept(pair, np.full(n, complex(z0)), hs, c)


if __name__ == '__main__':
    c, z0, h0 = -1 + 0j, 0.24 + 0.08j, 0.20
    for pair in PAIRS:
        d = place(pair, z0, h0, c)
        a, b = d['after']
        ok, what = fate(pair, z0, h0, c)
        print('%-6s %-62s new spot (%.4f, %.4f) new height %.5f | %s' % (
            pair, WORD[pair], d['spot'].real, d['spot'].imag, d['height'], 'kept' if ok else 'flies off after %d' % what))
        assert abs((a + b) / 2 - d['spot']) < 1e-12 and abs(abs(a - b) / 2 - d['height']) < 1e-12
