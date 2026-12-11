# -*- coding: utf-8 -*-
"""fill.py : two more ways to fill a bulb's bare skin with bulbs, by the manual approach: the wish of part D's
slide 3. (skin.py's own way, lines in three directions, is slide 2.)

After slide 1 the skin of a bulb lies in eight bare triangles, each between three lines of bulbs (skin.py's head):

    E - S   the flat edge, from an end E of the spine to the root S of the flat bulb across from the spine's middle
    E - T   the line over the spine, from E to the root T of the vertical bulb over (under) the middle
    S - T   the line of slide 1

Slide 2 sets each of the three lines into the triangle again and again. Nothing there makes two lines agree on the
bulb at the place where they cross. The two ways here put ONE bulb at a place, of one size:

    1  SPLIT IN FOUR. On each side of a triangle the biggest bulb between its two corners stands in the side's
       middle (in the flat fractal: at the angle halfway). The three are joined: four triangles, each again between
       three bulbs. Again and again. Where a joining line is cut in its middle by the next split, a new bulb stands:
       a share KAPPA as long as that line. KAPPA is measured in the flat fractal (kappa): how long the bulb in the
       middle of a stretch of the flat edge is against the stretch. It comes to about a tenth, for every fractal
       and every stretch tried.
    2  A BULB IN EVERY GAP. A bare triangle is a gap between three lines. The largest bulb that fits stands in it:
       its foot is the circle that touches all three. That leaves three gaps, each between three walls again (lines
       or bulbs), and the largest bulb that fits stands in each. Again and again. A bulb is as long as its foot
       is wide (SHARE). The sizes come from fitting alone: nothing of the flat fractal is in them, and the first
       bulb comes out more than twice as long as the vertical bulbs.
    3  the same places as 2, each bulb KAPPA as long as its foot is wide: as the flat fractal sizes a bulb against
       the gap it stands in.

How both are placed (a proof of concept):

    the SKIN    is raised to the lines across the spine alone (skin.loft: every cut across the spine has the
                bulb's own shape). It passes through all three sides of every triangle, and it is one even surface:
                slide 2's own skin, the highest of three, has creases where one takes over from another.
    a CHART     of a triangle: every place of it by two numbers, how far along the bulb's spine it lies (sg) and how
                far round the spine from the flat edge (th: 0 at the edge, a quarter round over the spine, counted
                evenly along the skin of the cut across the spine there). The three sides are read from what is
                there (the flat edge, the vertical bulbs' roots, the line of slide 1) at 2 ** DEPTH + 1 points each,
                evenly by the angle the flat fractal counts its bulbs by; inside, a point halfway between two points
                has the mean of their two numbers. So the chart is itself made by splitting into four.
    a BULB      is a copy of one of the bulb's own flat side bulbs, with all that hangs on it: the smallest that is
                at least as long as the bulb wanted (the longest, if none is), made as long as wanted. Its root
                stands on the skin, it stands straight out of the skin, and it is flat along the line it stands on
                (way 1: the line it cuts; way 2: the direction of the spine).
    way 2       is worked out in a flat triangle with the three sides' lengths (the straight stretches between the
                corners in space), and the circles are laid into the chart from there. A triangle of skin is not
                flat (its three corners are right angles), so a foot is a circle only nearly. How wide a foot is,
                is read from the flat triangle: on a rough skin the circle laid into the chart runs up and down.

    import fill
    skin.raise_skin(Sc, b, across=True)      # the skin, into the Scene Sc
    B = fill.bulbs(G, b, 1)                  # way 1: every bulb, with the split that makes it ('round')
    fill.put(Sc, b, 1, upto=3)               # ... into the Scene, as far as the third split
    fill.net(G, b, 1, eighth, upto=2)        # the lines to draw on one triangle: [(plate places, heights, the round)]
"""
import os, sys, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wish as W
import skin

WAY = skin.WAY               # the approach the vertical bulbs are stood upright by (wish.WAYS)
DEPTH = 5                    # a triangle's sides are read at 2 ** DEPTH + 1 points
SPLITS = 3                   # way 1: how often a triangle is split into four
ROUNDS = 4                   # way 2: how many rounds of gaps get a bulb
SHARE = 1.0                  # way 2: a bulb is this share as long as its foot is wide
LEAST = 0.005                # a bulb shorter than this (units) is not made
ARC = (257, 65)              # the cut across the spine is measured at this many places along the spine, and at this many across
WAYS = (1, 2, 3)


# ------------------------------------------------------------------------------------------------ the eight triangles
def eighths(G, b, way=WAY):
    """the eight triangles of body b's skin: [(e, s, u)]: the end of the spine (1 far, 0 root), the side of the
    spine (1 left, -1 right), above the plate (1) or below it (-1)"""
    return [(e, s, u) for u in (1, -1) for e in (1, 0) for s in (1, -1)] if skin.top_pair(G, b, way) is not None else []


def _upper(G, b, way=WAY):
    """1 if the vertical bulb of a left flat bulb stands above the plate, else -1"""
    cl, cr = skin.top_pair(G, b, way); return 1 if cl['HANG'] * float(G['bodies'][b]['up']) > 0 else -1


def sides(G, b, eighth, n, way=WAY):
    """the three sides of the triangle at n + 1 points each, evenly by the angle: {'ES', 'ET', 'ST'}, each (plate
    places, heights), from the first corner named to the second"""
    e, s, u = eighth; Bd = G['bodies'][b]; K = W.pairs(G, b); N = float(len(K['x']) - 1); lam = np.arange(n + 1) / float(n)
    # the flat edge: the angle t of the edge (skin._edge), from the end of the spine to the flat bulb across from its middle
    t = (0.25 * lam if not e else 0.5 - 0.25 * lam) if s > 0 else (1.0 - 0.25 * lam if not e else 0.5 + 0.25 * lam)
    ES = np.array([skin._edge(G, b, float(x), way) for x in t])
    # the line over the spine: where the pair that hangs at the chord x has its vertical bulbs, and how high
    x = 0.5 * N * lam if not e else N - 0.5 * N * lam
    ET = (W._over(Bd, np.interp(x, K['x'], K['cc']))[0], u * np.interp(x, K['x'], K['wm']))
    # the line of slide 1: the bulb's own edge as slide 1 laid it, from the flat bulb's root (its angle 0.5 on the
    # left, 0 on the right) a quarter round to the vertical bulb's root (0.25: the left bulb's, 0.75: the right one's)
    mine = (u == _upper(G, b, way))
    r = (0.5 - 0.25 * lam if mine else 0.5 + 0.25 * lam) if s > 0 else (0.25 * lam if mine else 1.0 - 0.25 * lam)
    ST = skin._in_first(G, b, np.array([skin._edge(G, b, float(x), way) for x in r]), way)
    return {'ES': (ES, np.zeros(n + 1)), 'ET': ET, 'ST': (np.asarray(ST[0], complex), np.asarray(ST[1], float))}


def _wide(G, b, sg, side):
    Bd = G['bodies'][b]; W.half_wide(Bd, G, b); return np.interp(sg, Bd['ws'], Bd['wl'] if side > 0 else Bd['wr'])


def surface(G, b, way=WAY):
    """the skin the fillings stand on: (the height above the plate, the depth below it), see the head"""
    return skin.loft(G, b, way)


def _arc(G, b, side, u, way=WAY):
    """the cuts across body b's spine on one side of it, above (u 1) or below the plate, measured along the skin from
    the edge to the place over the spine -> {'sg': the places along the spine, 'sh': shares of the half-width, from
    the edge (1) to the spine (0), 'far': for each place and share how far along the cut it lies (0 the edge, 1 over
    the spine), 'at': for each place the share that lies f of the way, f = 0, ..., 1 evenly}"""
    Bd = G['bodies'][b]; key = '_fillarc%d_%d_%d' % (way, side, u)
    if key in Bd: return Bd[key]
    sgs = np.linspace(0.0, Bd['long'], ARC[0]); sh = np.linspace(1.0, 0.0, ARC[1]); z, nl = W.on_line(Bd, sgs); wide = _wide(G, b, sgs, side)
    P = z[:, None] + side * wide[:, None] * sh[None, :] * nl[:, None]; Lf = surface(G, b, way); H = W.Level(G).at(Lf[0] if u > 0 else Lf[1], P.real, P.imag)
    cum = np.concatenate([np.zeros((ARC[0], 1)), np.cumsum(np.hypot(np.abs(np.diff(P, axis=1)), np.diff(H, axis=1)), axis=1)], axis=1); tot = cum[:, -1:]
    far = np.where(tot > 1e-9, cum / np.maximum(tot, 1e-9), np.linspace(0.0, 1.0, ARC[1])[None, :]); f = np.linspace(0.0, 1.0, ARC[1])
    Bd[key] = {'sg': sgs, 'sh': sh, 'far': far, 'at': np.array([np.interp(f, far[r], sh) for r in range(ARC[0])])}; return Bd[key]


def _share(G, b, side, u, sg, th, way=WAY):
    """the share of the half-width at which the place lies that is th round the spine (0 the edge, a quarter round
    over the spine), at sg along the spine"""
    A = _arc(G, b, side, u, way); Bd = G['bodies'][b]; fr = np.clip(np.asarray(sg, float) / Bd['long'], 0.0, 1.0) * (ARC[0] - 1); fc = np.clip(np.asarray(th, float) / (0.5 * math.pi), 0.0, 1.0) * (ARC[1] - 1)
    r = np.minimum(fr.astype(np.int64), ARC[0] - 2); c = np.minimum(fc.astype(np.int64), ARC[1] - 2); tr = fr - r; tc = fc - c; T = A['at']
    return (T[r, c] * (1 - tc) + T[r, c + 1] * tc) * (1 - tr) + (T[r + 1, c] * (1 - tc) + T[r + 1, c + 1] * tc) * tr


def _round(G, b, side, u, sg, share, way=WAY):
    """the other way round: how far round the spine the place lies that is at this share of the half-width"""
    A = _arc(G, b, side, u, way); Bd = G['bodies'][b]; r = np.clip(np.round(np.asarray(sg, float) / Bd['long'] * (ARC[0] - 1)).astype(np.int64), 0, ARC[0] - 1)
    return 0.5 * math.pi * np.array([np.interp(x, A['sh'][::-1], A['far'][i][::-1]) for i, x in zip(np.ravel(r), np.ravel(np.clip(share, 0.0, 1.0)))])


def chart(G, b, eighth, way=WAY):
    """the chart of the triangle (see the head) -> {'n': 2 ** DEPTH, 'sg', 'th': (n + 1) x (n + 1) tables, 'eighth'}.
    A point of the triangle has two counts (i, j), from 0 to n with i + j <= n: E is (0, 0), S is (n, 0), T is (0, n);
    the side E - S is j = 0, E - T is i = 0, S - T is i + j = n."""
    Bd = G['bodies'][b]; key = '_fillchart%d' % way; kept = Bd.setdefault(key, {})
    if eighth in kept: return kept[eighth]
    e, s, u = eighth; n = 2 ** DEPTH; Sd = sides(G, b, eighth, n, way); sg = np.zeros((n + 1, n + 1)); th = np.zeros((n + 1, n + 1)); m = np.arange(n + 1)

    def along(p): return np.clip(W.chart(Bd, np.asarray(p, complex))[0], 0.0, Bd['long'])
    sg[m, 0] = along(Sd['ES'][0]); th[m, 0] = 0.0
    sg[0, m] = along(Sd['ET'][0]); th[0, m] = 0.5 * math.pi
    q = Sd['ST'][0]; s_, o_, _ok = W.chart(Bd, q); s_ = np.clip(s_, 0.0, Bd['long'])
    sg[n - m, m] = s_; th[n - m, m] = _round(G, b, s, u, s_, np.abs(o_) / np.maximum(_wide(G, b, s_, s), 1e-9), way)
    th[n, 0] = 0.0; th[0, n] = 0.5 * math.pi; th[0, 0] = 0.25 * math.pi
    for lev in range(1, DEPTH + 1):
        st = n >> lev
        for i in range(st, n, st):
            for j in range(st, n - i, st):
                oi = (i // st) & 1; oj = (j // st) & 1
                if not (oi or oj): continue                                  # known from a split before
                (a, c), (d, f) = _parents(i, j, st)
                sg[i, j] = 0.5 * (sg[a, c] + sg[d, f]); th[i, j] = 0.5 * (th[a, c] + th[d, f])
    kept[eighth] = {'n': n, 'sg': sg, 'th': th, 'eighth': eighth}; return kept[eighth]


def _parents(i, j, st):
    """the two points a point of a split lies halfway between: the ends of the line it cuts (st: how far apart the
    points of that split lie)"""
    oi = (i // st) & 1; oj = (j // st) & 1
    if oi and not oj: return (i - st, j), (i + st, j)                        # a line that runs as E - S does
    if oj and not oi: return (i, j - st), (i, j + st)                        # ... as E - T
    return (i - st, j + st), (i + st, j - st)                                # ... as S - T


def numbers(Ch, i, j):
    """the chart's two numbers (sg, th) at the counts (i, j), which need not be whole: evenly between the three
    points of the smallest triangle they lie in"""
    n = Ch['n']; i = np.asarray(i, float); j = np.asarray(j, float); i = np.clip(i, 0.0, n); j = np.clip(j, 0.0, n - i)
    i0 = np.minimum(i.astype(np.int64), n - 1); j0 = np.minimum(j.astype(np.int64), n - 1 - i0); du = i - i0; dv = j - j0
    low = (du + dv <= 1.0) | (i0 + j0 + 2 > n); out = []
    for A in (Ch['sg'], Ch['th']):
        a = A[i0, j0] * (1.0 - du - dv) + A[i0 + 1, j0] * du + A[i0, j0 + 1] * dv
        i1 = np.minimum(i0 + 1, n); j1 = np.minimum(j0 + 1, n - i1)
        c = A[i1, j1] * (du + dv - 1.0) + A[i0, j0 + 1] * (1.0 - du) + A[i0 + 1, j0] * (1.0 - dv)
        out.append(np.where(low, a, c))
    return out[0], out[1]


def place(G, b, Ch, i, j, way=WAY):
    """where the point with the counts (i, j) lies on the raised skin -> (plate places, heights)"""
    Bd = G['bodies'][b]; e, s, u = Ch['eighth']; i = np.asarray(i, float); j = np.asarray(j, float); shape = np.broadcast(i, j).shape
    sg, th = numbers(Ch, np.ravel(np.broadcast_to(i, shape)), np.ravel(np.broadcast_to(j, shape))); z, nl = W.on_line(Bd, sg)
    p = z + s * _wide(G, b, sg, s) * _share(G, b, s, u, sg, th, way) * nl; Lf = surface(G, b, way); Lv = W.Level(G)
    return p.reshape(shape), (u * Lv.at(Lf[0] if u > 0 else Lf[1], p.real, p.imag)).reshape(shape)


def space(G, b, Ch, i, j, way=WAY):
    """the same as three numbers a point: (across, up the plate, height)"""
    p, h = place(G, b, Ch, i, j, way); return np.stack([p.real, p.imag, h], axis=-1)


def out_of(G, b, Ch, i, j, way=WAY, d=0.75):
    """the direction straight out of the skin at the counts (i, j): three numbers, length 1"""
    i = float(i); j = float(j)
    a = space(G, b, Ch, i + d, j, way) - space(G, b, Ch, i - d, j, way); c = space(G, b, Ch, i, j + d, way) - space(G, b, Ch, i, j - d, way)
    N = np.cross(a, c); ln = float(np.linalg.norm(N))
    if ln < 1e-12: return np.array([0.0, 0.0, float(Ch['eighth'][2])])
    N = N / ln; Bd = G['bodies'][b]; sg, th = numbers(Ch, i, j); z = W.on_line(Bd, np.ravel(sg)[:1])[0][0]; V = space(G, b, Ch, i, j, way)
    return N if float(np.dot(N, V - np.array([z.real, z.imag, 0.0]))) >= 0 else -N


# ------------------------------------------------------------------------------------------------ a bulb of the skin
def kappa(G, b, way=WAY):
    """how long the bulb in the middle of a stretch of body b's flat edge is against the stretch: the mean over its
    four stretches from an end of the spine to the flat bulb across from the middle"""
    Bd = G['bodies'][b]; key = '_fillkappa%d' % way
    if key not in Bd:
        Lo = skin.layout(G, b, way); got = []
        for t0, t1 in ((0.0, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 1.0)):
            c = [c for c in Lo['cols'] if abs(c['t'] - 0.5 * (t0 + t1)) <= skin.PAIR_T]
            if c: got.append(max(x['size'] for x in c) / abs(skin._edge(G, b, t0, way) - skin._edge(G, b, t1, way)))
        Bd[key] = float(np.mean(got)) if got else 0.1
    return Bd[key]


def template(G, b, long, way=WAY):
    """the flat side bulb of body b a bulb of the length `long` is copied from: {'q', 'at' (its root), 'dir' (the
    direction it stands out in, in the plate), 'size'}"""
    Bd = G['bodies'][b]; key = '_filltempl%d' % way
    if key not in Bd:
        got = []
        for c in sorted(skin.layout(G, b, way)['cols'], key=lambda c: c['size']):
            if c['side'] < 0 or any(abs(c['size'] - x['size']) < 0.15 * x['size'] for x in got): continue       # one of a size is enough
            ln = G['bodies'][c['q']]['line']; d = complex(ln[-1]) - complex(c['at'])
            got.append({'q': int(c['q']), 'at': complex(c['at']), 'dir': d / abs(d), 'size': float(c['size'])})
        Bd[key] = got
    T = Bd[key]; fit = [c for c in T if c['size'] >= long]; return fit[0] if fit else T[-1]


def stand(c, V, N, A, f):
    """the function wish.Scene.graft asks, for the flat side bulb c (template) made f times as large and stood with
    its root on the place V of space, straight out along N, flat along A (three numbers each; N and A at right
    angles, length 1)"""
    at = c['at']; d = c['dir']; V = np.asarray(V, float); N = np.asarray(N, float); A = np.asarray(A, float); Bv = np.cross(N, A)

    def fn(P, h, labs):
        P = np.asarray(P, complex); h = np.broadcast_to(np.asarray(h, float), P.shape); rel = (P - at) * np.conj(d)
        X = V + f * (rel.real[..., None] * N + rel.imag[..., None] * A + h[..., None] * Bv)
        return X[..., 0] + 1j * X[..., 1], X[..., 2]
    return fn


def _flat_along(N, D):
    """the direction D laid into the skin whose outward direction is N: length 1, or None"""
    A = D - np.dot(D, N) * N; ln = float(np.linalg.norm(A)); return A / ln if ln > 1e-9 else None


# ------------------------------------------------------------------------------------------------ way 1: split in four
def split_bulbs(G, b, way=WAY):
    """the bulbs of the splits -> [{'eighth', 'round' (the split that makes it: 2, 3, ...; the first split's three
    points are bulbs that stand there already), 'at' (its counts in the chart), 'V', 'N', 'A', 'long'}]"""
    out = []; kp = kappa(G, b, way)
    for eighth in eighths(G, b, way):
        Ch = chart(G, b, eighth, way); n = Ch['n']
        for lev in range(2, SPLITS + 1):
            st = n >> lev
            for i in range(st, n, st):
                for j in range(st, n - i, st):
                    if not ((i // st) & 1 or (j // st) & 1): continue
                    (a, c), (d, f) = _parents(i, j, st); P = space(G, b, Ch, a, c, way); Q = space(G, b, Ch, d, f, way)
                    V = space(G, b, Ch, i, j, way); N = out_of(G, b, Ch, i, j, way); A = _flat_along(N, Q - P); long = kp * float(np.linalg.norm(Q - P))
                    if A is None or long < LEAST: continue
                    out.append({'eighth': eighth, 'round': lev, 'at': (i, j), 'V': V, 'N': N, 'A': A, 'long': long})
    return out


def split_net(G, b, eighth, upto, way=WAY):
    """the lines of the first `upto` splits on one triangle -> [(plate places, heights, the split that drew it)]"""
    Ch = chart(G, b, eighth, way); n = Ch['n']; out = []
    for lev in range(1, upto + 1):
        st = n >> lev
        for c in range(st, n, 2 * st):                                       # the lines this split adds, in the three directions
            m = np.arange(0, n - c + 1)
            for i, j in ((np.full(len(m), c), m), (m, np.full(len(m), c)), (m, n - c - m)): out.append(place(G, b, Ch, i, j, way) + (lev,))
    return out


# ------------------------------------------------------------------------------------------------ way 2: a bulb in every gap
def _touch(walls, seed):
    """the circle that touches three walls from the side the seed lies on -> (its middle, its radius), or None.
    A wall: ('l', a point of the line, the direction to the inside (length 1)) or ('c', a circle's middle, its radius)"""
    def far(p):
        return [((p - w[1]) * np.conj(w[2])).real if w[0] == 'l' else abs(p - w[1]) - w[2] for w in walls]
    x = np.array([seed.real, seed.imag, 0.5 * max(1e-9, min(far(seed)))])
    for _ in range(80):
        F = []; J = []; p = complex(x[0], x[1])
        for w in walls:
            if w[0] == 'l': F.append(((p - w[1]) * np.conj(w[2])).real - x[2]); J.append([w[2].real, w[2].imag, -1.0])
            else: d = p - w[1]; r = max(abs(d), 1e-12); F.append(r - w[2] - x[2]); J.append([d.real / r, d.imag / r, -1.0])
        try: dx = np.linalg.solve(np.array(J), -np.array(F))
        except np.linalg.LinAlgError: return None
        k = 1.0
        while k > 1e-3 and x[2] + k * dx[2] <= 0: k *= 0.5                  # the radius stays above nothing
        x = x + k * dx
        if float(np.abs(dx).max()) < 1e-12: break
    p = complex(x[0], x[1]); f = far(p)
    return (p, float(x[2])) if x[2] > 0 and max(abs(v - x[2]) for v in f) < 1e-7 else None


def _meet(a, c):
    """where two walls meet or touch"""
    if a[0] == 'l' and c[0] == 'l':
        ta, tc = -1j * a[2], -1j * c[2]; M = np.array([[ta.real, -tc.real], [ta.imag, -tc.imag]]); k = np.linalg.solve(M, np.array([(c[1] - a[1]).real, (c[1] - a[1]).imag])); return a[1] + k[0] * ta
    if a[0] == 'c' and c[0] == 'c': return a[1] + (c[1] - a[1]) * a[2] / (a[2] + c[2])
    ln, ci = (a, c) if a[0] == 'l' else (c, a); return ci[1] - ((ci[1] - ln[1]) * np.conj(ln[2])).real * ln[2]


def packing(E, S, T, rounds=ROUNDS):
    """the circles of a flat triangle with the corners E, S, T (complex): the largest that fits, then the largest in
    each gap it leaves, and so on -> [(the round, its middle, its radius)]"""
    c = (E + S + T) / 3.0; walls = []
    for a, d in ((E, S), (S, T), (T, E)):
        nrm = 1j * (d - a) / abs(d - a)
        if ((c - a) * np.conj(nrm)).real < 0: nrm = -nrm
        walls.append(('l', a, nrm))
    gaps = [tuple(walls)]; out = []
    for rd in range(1, rounds + 1):
        nxt = []
        for g in gaps:
            seed = (_meet(g[0], g[1]) + _meet(g[1], g[2]) + _meet(g[0], g[2])) / 3.0; got = _touch(g, seed)
            if got is None: continue
            out.append((rd, got[0], got[1])); D = ('c', got[0], got[1]); nxt += [(g[0], g[1], D), (g[1], g[2], D), (g[0], g[2], D)]
        gaps = nxt
    return out


def _flat_triangle(G, b, Ch, way=WAY):
    """the flat triangle with the lengths of the three sides (the straight stretches between the corners in space),
    E at 0 and S along the first direction -> (E, S, T) (complex)"""
    n = Ch['n']; E = space(G, b, Ch, 0, 0, way); S = space(G, b, Ch, n, 0, way); T = space(G, b, Ch, 0, n, way)
    es = float(np.linalg.norm(S - E)); et = float(np.linalg.norm(T - E)); st = float(np.linalg.norm(T - S)); x = (es * es + et * et - st * st) / (2.0 * es)
    return 0j, complex(es, 0.0), complex(x, math.sqrt(max(et * et - x * x, 1e-12)))


def _counts(Ch, tri, p):
    """the counts (i, j) of the places p of the flat triangle tri"""
    E, S, T = tri; n = Ch['n']; p = np.asarray(p, complex); a = S - E; c = T - E; det = (np.conj(a) * c).imag
    return n * (np.conj(p - E) * c).imag / det, n * (np.conj(a) * (p - E)).imag / det


def gap_bulbs(G, b, way=WAY, share=SHARE):
    """the bulbs of the gaps -> [{'eighth', 'round', 'V', 'N', 'A', 'long', 'foot': (plate places, heights) of the
    circle its foot touches the walls on}]. share: how long a bulb is against the width of its foot"""
    Bd = G['bodies'][b]; out = []; ring = np.exp(2j * math.pi * np.arange(49) / 48.0)
    for eighth in eighths(G, b, way):
        Ch = chart(G, b, eighth, way); tri = _flat_triangle(G, b, Ch, way)
        for rd, c, r in packing(*tri):
            i, j = _counts(Ch, tri, c); V = space(G, b, Ch, i, j, way); fi, fj = _counts(Ch, tri, c + r * ring); foot = place(G, b, Ch, fi, fj, way)
            long = share * 2.0 * r                                          # the foot's width in the flat triangle: on a rough skin the circle laid into the chart is longer than it is round
            if long < LEAST: continue
            N = out_of(G, b, Ch, float(i), float(j), way); sg, th = numbers(Ch, i, j); z, nl = W.on_line(Bd, np.ravel(sg)[:1]); t = -1j * nl[0]
            A = _flat_along(N, np.array([t.real, t.imag, 0.0]))
            if A is None: continue
            out.append({'eighth': eighth, 'round': rd, 'V': V, 'N': N, 'A': A, 'long': long, 'foot': foot})
    return out


# ------------------------------------------------------------------------------------------------ both
def bulbs(G, b, which, way=WAY):
    """every bulb of the filling `which` (1: split in four, 2: a bulb in every gap, as large as fits, 3: the same,
    sized as the flat fractal sizes its bulbs) on body b, kept"""
    Bd = G['bodies'][b]; which = int(which); key = '_fillbulbs%d_%d' % (which, way)
    if key not in Bd: Bd[key] = split_bulbs(G, b, way) if which == 1 else gap_bulbs(G, b, way, SHARE if which == 2 else kappa(G, b, way))
    return Bd[key]


def rounds(which): return SPLITS if int(which) == 1 else ROUNDS


def put(Sc, b, which, upto=None, way=WAY):
    """draws the bulbs of the filling `which` into the Scene Sc, those of the rounds up to `upto` (None: all)"""
    G = Sc.G
    for n, B in enumerate(bulbs(G, b, which, way)):
        if upto is not None and B['round'] > upto: continue
        c = template(G, b, B['long'], way)
        Sc.graft(b, c['q'], stand(c, B['V'], B['N'], B['A'], B['long'] / c['size']), ('fill', int(b), int(which), n, way), 1.0)


def net(G, b, which, eighth, upto, way=WAY):
    """the lines to draw on one triangle for the rounds up to `upto` -> [(plate places, heights, the round)]: way 1
    the lines of the splits, way 2 the circles the bulbs' feet touch the walls on"""
    if int(which) == 1: return split_net(G, b, eighth, min(int(upto), SPLITS), way)
    return [B['foot'] + (B['round'],) for B in bulbs(G, b, which, way) if B['eighth'] == eighth and B['round'] <= upto]


def triangle(G, b, eighth, way=WAY):
    """the three sides of a triangle, on the raised skin -> [(plate places, heights)]"""
    Ch = chart(G, b, eighth, way); n = Ch['n']; m = np.arange(n + 1)
    return [place(G, b, Ch, m, 0 * m, way), place(G, b, Ch, 0 * m, m, way), place(G, b, Ch, n - m, m, way)]
