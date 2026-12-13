# -*- coding: utf-8 -*-
"""mlines.py : every bulb's own line for the flat shape of "every point its own c" (the Mandelbrot set: mset.py's row
of base's table). lines.py hands this row on to here; part C's slide of that shape stands on it.

lines.py finds a fractal's lines by steps back through the formula. This shape has no such steps: every point is its
own c. Its bulbs have something else. Inside a bulb every c has a cycle that pulls in, and how strongly it pulls is a
number of its own, the cycle's PULL: the product of 2z over the points of the cycle. The pull is 0 at the bulb's
middle, and its size is 1 all round the bulb's edge. It lays the bulb onto a round disc, edge onto edge, with nothing
folded: every point of the bulb has its own pull, and every number of the disc is the pull of one point of the bulb.

So a bulb is measured as a fractal's bulb is measured, by the angles of its internal rays: the point of the edge at
the angle t (a share of a full circle, 0 to 1) is the one whose pull is the point of the circle at that angle. At the
angle 0 the pull is 1: there the bulb hangs on (its root). The bulb's own line is its two internal rays of the
angles 0 and 1/2, joined at the middle: all the points whose pull is a plain number from 1 (the root) through 0
(the middle) to -1 (the point opposite). For the big heart that is the stretch of the x-axis from 1/4 to -3/4.
The partner points of a bulb's edge (wish.pairs) are the points at the angles t and 1 - t.

THE TOP OF A BULB. A fractal's bulb carries its biggest side bulbs over and under its middle, a quarter of the way
round its edge: its 90 bulbs, at the top and the bottom of the bulb as it lies along its line. A round bulb of this
shape has its top at the angle 1/4 too. The heart has not: its edge lies furthest from the x-axis at the angle 1/3,
at -1/8 + 0.65i, and there hangs its biggest side bulb (3 iterations); at 1/4 the heart is over its own cusp. So the
edge is counted from the top (top, by_top): the partner points are handed on at the angles that set the bulb's top a
quarter of the way round. For a round bulb nothing changes. For the heart the count is the pull's, slid along the
x-axis: 0 at the cusp, 1/4 at the top, 1/2 opposite.

A bulb hangs on a bulb's edge at every angle a/q that is a fraction: there the cycle takes q times as many
iterations. Found here: the heart, and from each bulb the bulbs on its edge, as long as a bulb's line is SHORT or
longer. (The small copies of the whole shape, which hang on nothing, are too small to have a line that long.)

    import mlines as ML
    T = ML.lines(k)        # as lines.lines(k): {'lines': [{'z', 'long', 'level', ...}]}; a line has besides
                           #   'per' (the iterations of its bulb's cycle), 'mid' (the bulb's middle),
                           #   'pl', 'pr' (the partner points of its edge: the angles i/64 and 1 - i/64, i = 1 to 31, counted from the bulb's top)

python mlines.py prints the bulbs found and draws looks\\mlines.png.
"""
import os, sys, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B

VERSION = 'own lines 3'
STEP = 0.004             # places on a finished line are about this far apart (lines.STEP)
SHORT = 0.012            # a bulb whose line would be shorter than this is left out (lines.SHORT)
HALVINGS = 6             # the partner points: found to this many halvings of the way round the edge (wish.PAIRS)
WALK = 24                # a pull is reached from the middle in this many steps
NEAR_ROOT = 0.98         # the line is followed to this pull; from there to the root itself, which the bulb it hangs on knows


def _run(c, z, p):
    """p iterations from z -> where it is then, that by z, that by c, the pull, the pull by z, the pull by c"""
    w = z; A = np.ones_like(z); Bc = np.zeros_like(z); D = np.ones_like(z); Dz = np.zeros_like(z); Dc = np.zeros_like(z)
    for _ in range(p):
        Dz = 2 * A * D + 2 * w * Dz; Dc = 2 * Bc * D + 2 * w * Dc; D = 2 * w * D
        A, Bc = 2 * w * A, 2 * w * Bc + 1
        w = w * w + c
    return w, A, Bc, D, Dz, Dc


def _to(pull, c, z, p, rounds=14):
    """the c near c whose cycle of p iterations (a point of it near z) has this pull -> c, z, and c by the pull"""
    c = np.array(c, complex); z = np.array(z, complex); pull = np.asarray(pull, complex)
    for _ in range(rounds):
        w, A, Bc, D, Dz, Dc = _run(c, z, p); F1 = w - z; F2 = D - pull; det = Bc * Dz - (A - 1) * Dc
        det = np.where(np.abs(det) < 1e-300, 1e-300, det)
        c = c - (F1 * Dz - (A - 1) * F2) / det; z = z - (Bc * F2 - Dc * F1) / det
    w, A, Bc, D, Dz, Dc = _run(c, z, p); det = Bc * Dz - (A - 1) * Dc
    return c, z, -(A - 1) / np.where(np.abs(det) < 1e-300, 1e-300, det)


def _walk(pulls, mid, p):
    """from the bulb's middle to each of the pulls, straight, in WALK steps -> their c, and c by the pull there"""
    pulls = np.asarray(pulls, complex); c = np.full(pulls.shape, mid, complex); z = np.zeros(pulls.shape, complex); d = None
    for i in range(1, WALK + 1): c, z, d = _to(pulls * (i / float(WALK)), c, z, p)
    return c, d


def middle(c, n):
    """the middle of the bulb near c whose cycle takes n iterations (the c whose path of 0 comes back to 0 after n,
    and not sooner) -> c, or None"""
    c = complex(c)
    for _ in range(80):
        w = 0j; d = 0j
        for _ in range(n): d = 2 * w * d + 1; w = w * w + c
        if d == 0 or abs(w) > 1e6: return None
        s = w / d; c -= s
        if abs(s) < 1e-15: break
    w = 0j
    for m in range(1, n + 1):
        w = w * w + c
        if abs(w) < 1e-9: return c if m == n else None
    return None


def _line(mid, p, root):
    """the bulb's own line, from its root through its middle to the point opposite, its places evenly apart"""
    import lines as L
    t = np.r_[np.linspace(NEAR_ROOT, 0.0, 26)[:-1], np.linspace(0.0, -1.0, 27)]
    if p == 1: z = t / 2.0 - t * t / 4.0 + 0j               # the heart: c = pull/2 - pull*pull/4
    else: z, _ = _walk(t, mid, p)
    z = np.r_[complex(root), z]
    return L.resample(z, max(4, int(round(L.length(z) / STEP)) + 1))


def top(mid, p):
    """the angle (0 to 1/2) at which the bulb's edge lies furthest from the bulb's own line: the TOP of the bulb,
    where the bulb over its middle hangs (its 90 bulb) -> 1/4 (a round bulb) or 1/3 (a heart)"""
    t = np.linspace(0.02, 0.48, 231); z, _ = _walk(np.exp(2j * math.pi * t), mid, p); e, _ = _walk(np.array([1.0 + 0j, -1.0 + 0j]), mid, p)
    d = np.abs(((z - e[0]) * np.conj(e[1] - e[0])).imag); tt = float(t[int(np.argmax(d))])
    return 1.0 / 3.0 if abs(tt - 1.0 / 3.0) < abs(tt - 0.25) else 0.25


def by_top(s, t0):
    """the angle of the pull at the angle s (0 to 1/2) counted so that the bulb's top is a quarter of the way round:
    tan(pi t) = tan(pi s) tan(pi t0). That is the pull slid along the bulb's own line (the smooth maps of a disc onto
    itself that keep 1 and -1 in place slide it along the line between them), by as much as sets the top at i."""
    s = np.asarray(s, float); return np.arctan2(np.sin(math.pi * s) * math.tan(math.pi * t0), np.cos(math.pi * s)) / math.pi


def _partners(mid, p):
    n = 2 ** HALVINGS; t = by_top(np.arange(1, n // 2) / float(n), top(mid, p))
    zl, _ = _walk(np.exp(2j * math.pi * t), mid, p); zr, _ = _walk(np.exp(-2j * math.pi * t), mid, p)
    return zl, zr


def bulbs():
    """-> [{'per', 'mid', 'root', 'level', 'on' (the number of the bulb it hangs on, -1 the heart), 'angle' (a, q)}]"""
    out = [{'per': 1, 'mid': 0j, 'root': 0.25 + 0j, 'level': 0, 'on': -1, 'angle': (0, 1)}]; i = 0
    while i < len(out):
        P = out[i]; p = P['per']; far, _ = _walk(np.array([-1.0 + 0j]), P['mid'], p); size = abs(far[0] - P['root'])
        fr = [(a, q) for q in range(2, int(math.sqrt(2.0 * size / SHORT)) + 2) for a in range(1, q) if math.gcd(a, q) == 1]
        if fr and p <= 48:
            ang = np.array([2.0 * math.pi * a / q for a, q in fr]); at, d = _walk(np.exp(1j * ang), P['mid'], p)
            for (a, q), th, cb, dd in zip(fr, ang, at, d):
                r = abs(dd) / (q * q)
                if 2.0 * r < SHORT or p * q > 96: continue
                out_dir = dd * np.exp(1j * th) / abs(dd); m = None
                for f in (1.0, 0.8, 1.25, 0.6):
                    m = middle(cb + out_dir * r * f, p * q)
                    if m is not None and abs(m - (cb + out_dir * r)) < 0.8 * r: break
                    m = None
                if m is None: continue
                out.append({'per': p * q, 'mid': m, 'root': complex(cb), 'level': P['level'] + 1, 'on': i, 'angle': (a, q)})
        i += 1
    return out


def sig(k): return '%r|%s|%g|%g|%d|%d|%g' % (B.F[k]['c'], VERSION, STEP, SHORT, HALVINGS, WALK, NEAR_ROOT)


_kept = {}


def lines(k):
    """the lines of the row k of base's table (the row of mset.py); worked out once and kept in cache\\lines_<k>.npz"""
    import lines as L
    if k in _kept: return _kept[k]
    path = os.path.join(B.CACHE, 'lines_%d.npz' % k); T = None
    if os.path.isfile(path):
        try:
            with np.load(path, allow_pickle=False) as Z:
                if str(Z['sig']) == sig(k):
                    T = {'period': 1, 'middles': Z['mid'][:1], 'roots': Z['root'][:1], 'lines': []}
                    for i in range(int(Z['n'])):
                        z = Z['z_%d' % i]
                        T['lines'].append({'z': z, 'level': int(Z['level'][i]), 'body': -1, 'wide': np.zeros(len(z)), 'long': L.length(z),
                                           'per': int(Z['per'][i]), 'mid': complex(Z['mid'][i]), 'pl': Z['pl_%d' % i], 'pr': Z['pr_%d' % i]})
        except Exception: T = None
    if T is None:
        got = bulbs(); T = {'period': 1, 'middles': np.array([0j]), 'roots': np.array([0.25 + 0j]), 'lines': []}; save = {}
        for P in got:
            z = _line(P['mid'], P['per'], P['root'])
            if L.length(z) < SHORT: continue
            pl, pr = _partners(P['mid'], P['per'])
            T['lines'].append({'z': z, 'level': P['level'], 'body': -1, 'wide': np.zeros(len(z)), 'long': L.length(z), 'per': P['per'], 'mid': P['mid'], 'pl': pl, 'pr': pr})
        for i, ln in enumerate(T['lines']): save['z_%d' % i] = ln['z']; save['pl_%d' % i] = ln['pl']; save['pr_%d' % i] = ln['pr']
        os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'lines_%d.%d.part.npz' % (k, os.getpid()))
        np.savez_compressed(tmp, sig=sig(k), n=len(T['lines']), level=np.array([ln['level'] for ln in T['lines']]),
                            per=np.array([ln['per'] for ln in T['lines']]), mid=np.array([ln['mid'] for ln in T['lines']]),
                            root=np.array([ln['z'][0] for ln in T['lines']]), **save)
        os.replace(tmp, path)
    _kept[k] = T; return T


if __name__ == '__main__':
    import mset as MS
    from PIL import Image, ImageDraw
    T = lines(MS.K); S = B.shape(MS.K)
    print('%d bulbs with a line of %g or longer' % (len(T['lines']), SHORT))
    for ln in sorted(T['lines'], key=lambda e: -e['long'])[:24]:
        print('  cycle of %3d   middle %+.6f %+.6fi   line %.4f long, from %+.4f %+.4fi to %+.4f %+.4fi   level %d'
              % (ln['per'], ln['mid'].real, ln['mid'].imag, ln['long'], ln['z'][0].real, ln['z'][0].imag, ln['z'][-1].real, ln['z'][-1].imag, ln['level']))
    ins = S['inside']; im = Image.fromarray(np.where(ins, 225, 255).astype(np.uint8)).convert('RGB'); d = ImageDraw.Draw(im)
    def px(z): return [((w.real - S['x0']) / S['step'], (S['y0'] - w.imag) / S['step']) for w in np.atleast_1d(z)]
    for ln in T['lines']:
        d.line(px(ln['z']), fill=(38, 74, 150), width=2)
        for q, col in ((ln['pl'], (200, 60, 60)), (ln['pr'], (40, 150, 80))):
            for x, y in px(q): d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=col)
    os.makedirs(os.path.join(HERE, 'looks'), exist_ok=True); im.save(os.path.join(HERE, 'looks', 'mlines.png')); print('looks/mlines.png')
