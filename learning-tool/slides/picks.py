# -*- coding: utf-8 -*-
"""picks.py : one iteration, then a reset: which place becomes the new point. Five picks.

A point in space is (z, h): z the flat spot under it (a complex number), h its height (>= 0). Its sphere has its
middle at z on the flat plane and is as big as the point is high: its circle is the circle round z with the radius h,
its top is the point. One iteration of the 2D formula (w goes to w*w + c) moves and warps the circle and the sphere
with it: each bit of the sphere's skin stays over its flat place, and its height is multiplied by 2|w| (warp.py draws
this). Write r = |z| and u = z / r, the direction from the fractal's middle (the place 0) to the spot.

Then the reset: the warped sphere is thrown away, a fresh round sphere is put up, its top is the new point.

    key     the list's words                      new spot           new height
    far     the warped circle's furthest point    z*z + c            h*(2*r + h)
    top     the old top                           z*z + c            2*r*h
    peak    the warped sphere's highest place     (z + s*u)^2 + c    2*(r + s)*sqrt(h*h - s*s),  s = (-r + sqrt(r*r + 8*h*h)) / 4
    side    a point at the side                   z*z + c            h*sqrt(4*r*r + h*h)
    near    the warped circle's nearest point     z*z + c            h*|2*r - h|

far, side, near: a fresh circle is drawn round the moved spot z*z + c through the picked point of the warped circle;
the fresh sphere stands on that circle. The picked point is where the round circle's point z + h*u (far), z + i*h*u or
z - i*h*u (side: both end equally far from the moved spot), z - h*u (near) has ended up.
At the fractal's very middle (r = 0) the direction u is free; 1 is taken.

The keys (far, top, peak, side, near) are for scripts only: they are never shown on a page or a picture.

PICKS is the order of the lists: wherever the five picks are listed, played, numbered or drawn in a row, they stand
in this order. A pick's place in it (its number) says nothing else and moves when the order changes: whatever belongs
to a pick (a sentence, a label, a kept picture, a counted fact) is kept and compared under the pick's key.

    import picks as P
    P.PICKS, P.WORD[pick]
    P.step(pick, z, h, c)             -> (new spot, new height); single numbers or arrays
    P.place(pick, z, h, c)            -> where the picked place is before and after the iteration (a dict, see there)
    P.path(pick, z0, h0, c, n)        -> (spots, heights) after 0, 1, ..., n iterations
    P.fate(pick, z0, h0, c)           -> (True, height after NIT iterations) or (False, iterations until flown off)
    P.kept(pick, z, h, c)             -> for arrays of spots and heights: True where the point has not flown off
    P.column(pick, z0, c, top, n)     -> (heights, kept) for n heights from 0 to top over one spot

python picks.py prints the worked case (the Basilica's spot of the slides, 0.20 high) and checks place() against step().
"""
import numpy as np

PICKS = ('far', 'top', 'peak', 'side', 'near')      # the order of the lists
WORD = {'far': "the warped circle's furthest point",
        'top': 'the old top',
        'peak': "the warped sphere's highest place",
        'side': 'a point at the side',
        'near': "the warped circle's nearest point"}
assert set(WORD) == set(PICKS) and len(set(PICKS)) == len(PICKS)
NIT = 300            # iterations counted
FAR_OFF = 4.0        # a spot farther than this from the fractal's middle has flown off
HIGH_OFF = 1000.0    # a point higher than this has flown off


def _dir(z):
    r = np.abs(z)
    return np.where(r > 0, z / np.where(r > 0, r, 1), 1 + 0j)


def step(pick, z, h, c):
    """One iteration, then the reset: the new spot and the new height."""
    z = np.asarray(z, dtype=np.complex128); h = np.asarray(h, dtype=np.float64)
    r = np.abs(z)
    if pick == 'top':  return z * z + c, 2 * r * h
    if pick == 'far':  return z * z + c, h * (2 * r + h)
    if pick == 'side': return z * z + c, h * np.sqrt(4 * r * r + h * h)
    if pick == 'near': return z * z + c, h * np.abs(2 * r - h)
    if pick == 'peak':
        s = (-r + np.sqrt(r * r + 8 * h * h)) / 4
        return (_dir(z) * (r + s)) ** 2 + c, 2 * (r + s) * np.sqrt(np.maximum(h * h - s * s, 0))
    raise ValueError(pick)


def place(pick, z, h, c):
    """Where the picked place is, for one point (z, h).
    'before': its flat place before the iteration, 'before_up': its height there
    'after':  its flat place after the iteration,  'after_up':  its height there
    'twin':   (side only) the flat place where the other side point has ended up
    'spot', 'height': the new point (the same as step gives)."""
    z = complex(z); h = float(h); r = abs(z); u = z / r if r > 0 else 1 + 0j
    new_spot, new_h = step(pick, z, h, c); new_spot = complex(new_spot); new_h = float(new_h)
    d = {'spot': new_spot, 'height': new_h}
    if pick == 'top':
        d.update(before=z, before_up=h, after=z * z + c, after_up=2 * r * h)
    elif pick == 'peak':
        s = (-r + np.sqrt(r * r + 8 * h * h)) / 4
        w = z + s * u; up = float(np.sqrt(max(h * h - s * s, 0)))
        d.update(before=w, before_up=up, after=w * w + c, after_up=2 * abs(w) * up)
    else:
        turn = {'far': 1, 'side': 1j, 'near': -1}[pick]
        w = z + turn * h * u
        d.update(before=w, before_up=0.0, after=w * w + c, after_up=0.0)
        if pick == 'side':
            w2 = z - 1j * h * u; d['twin'] = w2 * w2 + c
    return d


def path(pick, z0, h0, c, n):
    zs = [complex(z0)]; hs = [float(h0)]
    for _ in range(n):
        z, h = step(pick, zs[-1], hs[-1], c); zs.append(complex(z)); hs.append(float(h))
    return np.array(zs), np.array(hs)


def fate(pick, z0, h0, c, nit=NIT):
    z, h = complex(z0), float(h0)
    for i in range(nit):
        z, h = step(pick, z, h, c); z = complex(z); h = float(h)
        if abs(z) > FAR_OFF or h > HIGH_OFF: return False, i + 1
    return True, h


def kept(pick, z, h, c, nit=NIT):
    """True where the point (z, h) has not flown off after nit iterations (arrays of one shape)."""
    shape = np.shape(z)
    z = np.asarray(z, dtype=np.complex128).ravel().copy(); h = np.asarray(h, dtype=np.float64).ravel().copy()
    alive = np.arange(z.size); out = np.zeros(z.size, bool)
    for _ in range(nit):
        z, h = step(pick, z, h, c)
        ok = (np.abs(z) < FAR_OFF) & (h < HIGH_OFF)
        if not ok.all(): z, h, alive = z[ok], h[ok], alive[ok]
        if alive.size == 0: break
    out[alive] = True
    return out.reshape(shape)


def column(pick, z0, c, top, n=600):
    hs = np.linspace(0.0, top, n)
    return hs, kept(pick, np.full(n, complex(z0)), hs, c)


if __name__ == '__main__':
    c, z0, h0 = -1 + 0j, 0.24 + 0.08j, 0.20
    for pick in PICKS:
        d = place(pick, z0, h0, c)
        if pick in ('far', 'side', 'near'):
            by_place = abs(d['after'] - d['spot'])
        else:
            by_place = d['after_up']
        ok, what = fate(pick, z0, h0, c)
        print('%-5s %-36s new spot (%.4f, %.4f) new height %.5f | by the picked place %.5f | %s' % (
            pick, WORD[pick], d['spot'].real, d['spot'].imag, d['height'], by_place,
            'kept' if ok else 'flies off after %d' % what))
        assert abs(by_place - d['height']) < 1e-12
        if pick == 'side': assert abs(abs(d['twin'] - d['spot']) - d['height']) < 1e-12
