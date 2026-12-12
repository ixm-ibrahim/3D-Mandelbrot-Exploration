# -*- coding: utf-8 -*-
"""fill.py : other ways to fill a bulb's bare skin with bulbs, by the manual approach: the wish of part D's
slide 4. (skin.py's own way, lines in three directions, is slide 3; which bulb stands in the middle of a triangle:
mid.py, slide 2.)

After slide 1 the skin of a bulb lies in eight bare triangles, each between three lines of bulbs (skin.py's head):

    E - S   the flat edge, from an end E of the spine to the root S of the flat bulb across from the spine's middle
    E - T   the line over the spine, from E to the root T of the vertical bulb over (under) the middle
    S - T   the line of slide 1

So a triangle lies between two big bulbs, halfway along the spine (the flat one at S, the vertical one at T), and
the body at the end of the spine (E: the body the bulb hangs on, or the one that hangs on its far end).

Slide 3 sets each of the three lines into the triangle again and again. Nothing there makes two lines agree on the
bulb at the place where they cross. The ways here put ONE bulb at a place, of one size.

    1  FILLING THE SPACE. A bare triangle is a gap between three lines of bulbs. The widest bulb that fits stands
       in it, then the widest that fits in what is left, and so on, until the bulbs are small (tight_packing).
       What fits: a bulb stands on one point (its root) and is widest halfway up, so a smaller bulb has room
       under a larger one. Two bulbs of one shape that stand side by side touch all along their sides when their
       roots are as far apart as the smaller one is wide. So the smaller bulbs crowd towards the roots of the
       larger ones, as the flat fractal's bulbs crowd towards the root of a larger bulb, and from outside hardly
       any bare skin is left to see. The bulbs come in rounds (the first bulb: round 1; a bulb that touches bulbs
       of the rounds up to r: round r + 1). A bulb as wide as its room is longer than the flat fractal has it
       there: the first one comes out longer than the vertical bulbs.
    2  SPLIT IN FOUR, SIZED BY THE FLAT FRACTAL. A bulb stands in the middle of the triangle (level 3, see THE
       SIZES). On each side of the triangle the biggest bulb between its two corners stands in the side's middle
       (in the flat fractal: at the angle halfway; level 3 too). The three are joined: four triangles, each again
       between three bulbs. Each gets a bulb in its middle (level 4; the middle one of the four has the first bulb
       there) and is split again. Where a joining line is cut in its middle by the next split a bulb stands too,
       of the level of that split's middles.
    3  A BULB IN EVERY GAP, SIZED BY THE FLAT FRACTAL. The largest circle that touches the triangle's three sides,
       then the largest in each of the three gaps it leaves, and so on (packing); the bulb on the first circle is
       of level 3, the three of the gaps it leaves of level 4, and so on.

THE SIZES of ways 2 and 3 are the flat fractal's own. On the flat edge, between the bulb halfway along the spine and
the end of the spine, hangs a smaller bulb; between that one and either neighbour a smaller one again; and so on.
Count them by levels (flat_bulbs): the bulb halfway along the spine is of level 2, the biggest between it and an end
of level 3, the biggest between two neighbours of levels up to L of level L + 1. A bulb of the skin that stands
between bulbs of levels up to L is a copy of a flat bulb of level L + 1, as long as that one is: the one that hangs
as far from the end of the spine as the place on the skin lies (level_long). So the bulb in the middle of a triangle
is the flat bulb between the halfway bulb and the end of the spine. These bulbs are far narrower than the room they
stand in: most of the skin stays bare.

How they are placed (a proof of concept):

    the SKIN    is raised to the lines across the spine alone (skin.loft: every cut across the spine has the
                bulb's own shape). It passes through all three sides of every triangle, and it is one even surface:
                slide 3's own skin, the highest of three, has creases where one takes over from another.
    a CHART     of a triangle: every place of it by two numbers, how far along the bulb's spine it lies (sg) and how
                far round the spine from the flat edge (th: 0 at the edge, a quarter round over the spine, counted
                evenly along the skin of the cut across the spine there). The three sides are read from what is
                there (the flat edge, the vertical bulbs' roots, the line of slide 1) at 2 ** DEPTH + 1 points each,
                evenly by the angle the flat fractal counts its bulbs by; inside, a point halfway between two points
                has the mean of their two numbers. So the chart is itself made by splitting into four.
    a BULB      is a copy of one of the bulb's own flat side bulbs, with all that hangs on it (template): of those
                that are as long as the bulb wanted, the one nearest along the edge; where the flat fractal's bulb
                of that level is too small to have a spine of its own, a larger one, made as small as wanted (a
                level down: rho times as long, as level 3 is against level 2). Its root stands on the skin, it
                stands straight out of the skin, and it is flat along the line it cuts (way 2's bulbs on the
                joining lines) or along the spine (all others). Way 1: of the flat bulbs that are at least as
                wide as wanted, the one nearest along the edge, made as small (or as large: the first bulbs are
                wider than any flat side bulb) as wanted.
    ways 1, 3   are worked out in a flat triangle with the three sides' lengths (the straight stretches between the
                corners in space), and the places and circles are laid into the chart from there. A triangle of
                skin is not flat (its three corners are right angles), so a circle is one only nearly. How wide
                it is, is read from the flat triangle: on a rough skin the circle laid into the chart runs up and
                down. (Way 1 draws, about every root, the circle that is as wide as the bulb: the circles of
                neighbours overlap, as the bulbs stand over one another. Way 3: the circle the bulb's gap has.)
    the ROOM    of way 1 (tight_packing tells the count in full). The bulbs that stand on the three sides already
                take part with their own widths: the xy bulbs of the flat edge, the xz bulbs over the spine, the
                yz bulbs of slide 1's line (line_bulbs), and the body at the end of the spine. A new bulb also
                keeps half its width inside each side: the triangle across the side is filled the same way. All
                of it is counted in the flat triangle, where the skin is taken for flat and the bulbs for
                standing side by side: where the skin bends away from itself the bulbs stand a little apart,
                and what hangs on a bulb's own edge (on the Rabbit and the Twisted: long side bulbs) reaches
                past its neighbours.

    import fill
    skin.raise_skin(Sc, b, across=True)      # the skin, into the Scene Sc
    B = fill.bulbs(G, b, 1)                  # way 1: every bulb, with the round it comes with ('round')
    fill.put(Sc, b, 1, upto=3)               # ... into the Scene, as far as the third round (None: all)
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
SPLITS = 3                   # way 2: how often a triangle is split into four (the triangles of the last split get their middles too)
ROUNDS = 4                   # way 3: how many rounds of gaps get a bulb
SHARE = 1.0                  # (gap_bulbs, not sized: a bulb is this share as long as its foot is wide)
TIGHT_GRID = 320             # way 1: the flat triangle is asked at this many places along its longest stretch
TIGHT_LEAST = 0.07           # ... a bulb narrower than this share of the first bulb is not made
TIGHT_MOST = 90              # ... and at most this many bulbs stand on a triangle
TIGHT_SHOWN = 3              # ... the slide's steps show the rounds up to this one by one, then all
LEAST = 0.004                # a bulb shorter than this (units) is not made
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
    cc = np.interp(x, K['x'], K['cc']); ET = (W._over(Bd, cc)[0], u * np.interp(cc, *skin.crest(G, b, way)))
    # the line of slide 1: the bulb's own edge as slide 1 laid it, from the flat bulb's root (its angle 0.5 on the
    # left, 0 on the right) a quarter round to the vertical bulb's root (0.25: the left bulb's, 0.75: the right one's)
    mine = (u == _upper(G, b, way))
    r = (0.5 - 0.25 * lam if mine else 0.5 + 0.25 * lam) if s > 0 else (0.25 * lam if mine else 1.0 - 0.25 * lam)
    ST = skin.first_at(G, b, r, way)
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
def _across(G, q, at, d):
    """how far body q's own places reach to the right (the first number, below 0) and to the left (the second) of
    the line through the plate place `at` in the direction d (length 1)"""
    iy, ix = np.nonzero((G['full'] == q) & G['inside'])
    if not len(iy): return 0.0, 0.0
    v = (((G['x0'] + ix * G['step']) + 1j * (G['y0'] - iy * G['step']) - at) * np.conj(d)).imag; return float(v.min()), float(v.max())


def _width(G, q):
    """how wide body q is: across its own spine, if it has one; else by the largest circle that fits in it"""
    kept = G.setdefault('_fillwidth', {})
    if q not in kept:
        Bs = G['bodies']; Bq = (Bs.get(q) if isinstance(Bs, dict) else (Bs[q] if 0 <= q < len(Bs) else None)); ln = Bq.get('line') if isinstance(Bq, dict) else None
        if ln is not None and len(ln) >= 2 and abs(complex(ln[-1]) - complex(ln[0])) > 2.0 * G['step']:
            d = complex(ln[-1]) - complex(ln[0]); lo, hi = _across(G, q, complex(ln[0]), d / abs(d)); kept[q] = hi - lo
        else:
            m = (G['full'] == q) & G['inside']; kept[q] = 2.4 * float(G['far'][m].max()) if m.any() else 0.0
    return kept[q]


def flat_bulbs(G, b, way=WAY):
    """the flat side bulbs on the left of body b that have a spine of their own -> {'cols': [{'t', 'q', 'at' (its
    root), 'dir' (the direction it stands out in, in the plate), 'size', 'level', 'wide' (how wide its own body
    is across that direction), 'mid' (how far to the left of its root the middle of that width lies)}] by t, 'rho'}.
    level: the bulb at the edge angle t = an odd number / 2 ** level. The bulb across from the spine's middle
    (t 1/4) has level 2; the biggest between it and an end of the spine (t 1/8, 3/8) level 3; the biggest between
    two neighbours of the levels up to L has level L + 1.
    rho: how long a bulb of level 3 is against the bulb of level 2"""
    Bd = G['bodies'][b]; key = '_fillflat%d' % way
    if key not in Bd:
        cols = []
        for c in sorted(skin.layout(G, b, way)['cols'], key=lambda c: c['t']):
            if c['side'] < 0: continue
            lev = next((n for n in range(1, 11) if abs(c['t'] * 2 ** n - round(c['t'] * 2 ** n)) < 2 ** n * skin.PAIR_T and int(round(c['t'] * 2 ** n)) & 1), None)
            if lev is None: continue
            ln = G['bodies'][c['q']]['line']; d = complex(ln[-1]) - complex(c['at']); lo, hi = _across(G, int(c['q']), complex(c['at']), d / abs(d))
            cols.append({'t': float(c['t']), 'q': int(c['q']), 'at': complex(c['at']), 'dir': d / abs(d), 'size': float(c['size']), 'level': lev, 'wide': hi - lo, 'mid': 0.5 * (hi + lo)})
        two = [c['size'] for c in cols if c['level'] == 2]; three = [c['size'] for c in cols if c['level'] == 3]
        Bd[key] = {'cols': cols, 'rho': float(np.mean(three) / np.mean(two)) if two and three else 0.42}
    return Bd[key]


def level_long(G, b, level, t, e, way=WAY):
    """how long the flat side bulb of the level `level` is that hangs nearest the edge angle t, between the bulb
    across from the spine's middle and the end e of the spine (1 far, 0 root) -> (its length, its edge angle).
    Where the flat fractal's bulb there is too small to have a spine of its own, the nearest bulb one level up is
    taken, rho times as long"""
    F = flat_bulbs(G, b, way); level = max(int(level), 2)
    if level == 2: return max(c['size'] for c in F['cols'] if c['level'] == 2), 0.25
    d = 2.0 ** level; lo, hi = (0.25 * d, 0.5 * d) if e else (0.0, 0.25 * d)
    m = min(max(2.0 * round((float(t) * d - 1.0) / 2.0) + 1.0, lo + 1.0), hi - 1.0); tt = m / d
    got = [c for c in F['cols'] if c['level'] == level and abs(c['t'] - tt) < skin.PAIR_T]
    if got: return got[0]['size'], tt
    return level_long(G, b, level - 1, tt, e, way)[0] * F['rho'], tt


def template(G, b, long, t=0.25, way=WAY):
    """the flat side bulb of body b a bulb of the length `long` is copied from (flat_bulbs' entry): of the smallest
    that are at least as long as wanted (the longest, if none is), the one nearest the edge angle t"""
    cols = flat_bulbs(G, b, way)['cols']; fit = [c for c in cols if c['size'] >= long * (1.0 - 1e-6)]
    if not fit: return max(cols, key=lambda c: c['size'])
    least = min(c['size'] for c in fit); return min((c for c in fit if c['size'] <= 1.15 * least), key=lambda c: abs(c['t'] - t))


def _lat(Ch, i, j):
    """the edge angle of the place of the flat edge (left side: 0 to 0.5) that lies as far from the triangle's end
    of the spine, against the way to the cut across the spine's middle, as the counts (i, j) do"""
    lam = (float(i) + float(j)) / Ch['n']; return 0.5 - 0.25 * lam if Ch['eighth'][0] else 0.25 * lam


def _along_spine(G, b, Ch, i, j, N):
    """the direction of the spine under the counts (i, j), laid into the skin whose outward direction is N"""
    sg, th = numbers(Ch, i, j); z, nl = W.on_line(G['bodies'][b], np.ravel(sg)[:1]); t = -1j * nl[0]
    return _flat_along(N, np.array([t.real, t.imag, 0.0]))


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


# ------------------------------------------------------------------------------------------------ way 2: split in four
def split_bulbs(G, b, way=WAY):
    """the bulbs of the splits -> [{'eighth', 'round' (the step it comes with: 1, 2, ...), 'level' (the flat bulb's
    it is a copy of), 'kind', 'at' (its counts in the chart), 't', 'V', 'N', 'A', 'long'}]. Two kinds:
    'middle'   in the middle of a triangle: of the whole triangle (round 1, level 3), of each triangle the first
               split makes (round 2, level 4), and so on. (The middle one of four has its middle where the triangle
               it was cut from has it: the bulb that stands there stays.)
    'line'     where a joining line is cut in its middle by the next split: round 2 (level 4), round 3 ...
               (the first split's three points are bulbs that stand there already, of level 3)"""
    out = []
    for eighth in eighths(G, b, way):
        Ch = chart(G, b, eighth, way); n = Ch['n']; e = eighth[0]
        for lev in range(2, SPLITS + 1):
            st = n >> lev
            for i in range(st, n, st):
                for j in range(st, n - i, st):
                    if not ((i // st) & 1 or (j // st) & 1): continue
                    (a, c), (d, f) = _parents(i, j, st); P = space(G, b, Ch, a, c, way); Q = space(G, b, Ch, d, f, way)
                    V = space(G, b, Ch, i, j, way); N = out_of(G, b, Ch, i, j, way); A = _flat_along(N, Q - P); long, t = level_long(G, b, lev + 2, _lat(Ch, i, j), e, way)
                    if A is None or long < LEAST: continue
                    out.append({'eighth': eighth, 'round': lev, 'level': lev + 2, 'kind': 'line', 'at': (i, j), 't': t, 'V': V, 'N': N, 'A': A, 'long': long})
        seen = set()
        for r in range(0, SPLITS + 1):
            st = n >> r
            for i in range(0, n, st):
                for j in range(0, n - i, st):
                    for ci, cj in [(i + st / 3.0, j + st / 3.0)] + ([(i + 2.0 * st / 3.0, j + 2.0 * st / 3.0)] if i + j + 2 * st <= n else []):
                        key = (int(round(3 * ci)), int(round(3 * cj)))
                        if key in seen: continue
                        seen.add(key); long, t = level_long(G, b, r + 3, _lat(Ch, ci, cj), e, way)
                        if long < LEAST: continue
                        V = space(G, b, Ch, ci, cj, way); N = out_of(G, b, Ch, ci, cj, way); A = _along_spine(G, b, Ch, ci, cj, N)
                        if A is None: continue
                        out.append({'eighth': eighth, 'round': r + 1, 'level': r + 3, 'kind': 'middle', 'at': (ci, cj), 't': t, 'V': V, 'N': N, 'A': A, 'long': long})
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


# ------------------------------------------------------------------------------------------------ way 3: a bulb in every gap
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


def gap_bulbs(G, b, way=WAY, sized=False):
    """the bulbs of the gaps -> [{'eighth', 'round', 'level', 't', 'V', 'N', 'A', 'long', 'foot': (plate places,
    heights) of the circle the gap's largest bulb touches the walls on}]. sized False: a bulb is SHARE times as long
    as its foot is wide (as large as fits); True: it is as long as the flat bulb of its level (the first round's:
    level 3, the second's 4 ...)"""
    out = []; ring = np.exp(2j * math.pi * np.arange(49) / 48.0)
    for eighth in eighths(G, b, way):
        Ch = chart(G, b, eighth, way); tri = _flat_triangle(G, b, Ch, way)
        for rd, c, r in packing(*tri):
            i, j = _counts(Ch, tri, c); i = float(i); j = float(j); V = space(G, b, Ch, i, j, way); fi, fj = _counts(Ch, tri, c + r * ring); foot = place(G, b, Ch, fi, fj, way)
            long, t = level_long(G, b, rd + 2, _lat(Ch, i, j), eighth[0], way)
            if not sized: long = SHARE * 2.0 * r                    # the foot's width in the flat triangle: on a rough skin the circle laid into the chart is longer than it is round
            if long < LEAST: continue
            N = out_of(G, b, Ch, i, j, way); A = _along_spine(G, b, Ch, i, j, N)
            if A is None: continue
            out.append({'eighth': eighth, 'round': rd, 'level': rd + 2, 't': t, 'V': V, 'N': N, 'A': A, 'long': long, 'foot': foot})
    return out


# ------------------------------------------------------------------------------------------------ way 1: filling the space
def side_bulbs(G, b, eighth, way=WAY):
    """the yz bulbs that stand on the triangle's side S - T (slide 1's line) -> [(how far along the side they
    stand: 0 at S, 1 at T; how wide they are as slide 1 laid them)]"""
    e, s, u = eighth; So = skin.source(G, b, way); Kd = So['kids']; mine = (u == _upper(G, b, way))
    qi = (0 if mine else 3) if s > 0 else (1 if mine else 2)                # the quarter of the copy that lies on this side (skin.SECS)
    P0, Cp = skin.fit4(G, b, skin._pair_ln(G, b, skin.top_pair(G, b, way)), way, own=skin.own_frame(G, b, way)); out = []
    for i in np.nonzero(Kd['quarter'] == qi)[0]:
        qs = np.nonzero(So['kid'] == i)[0]
        if not len(qs): continue
        q = max(qs, key=lambda q: float(((G['full'] == q) & G['inside']).sum()))          # the bulb itself, of all that hangs on it
        out.append((float(Kd['lam'][i]), float(np.linalg.norm(Cp['tab'][i][:, 0])) * _width(G, int(q))))
    return out


def tight_packing(E, S, T, feet=(), grid=TIGHT_GRID, least=TIGHT_LEAST, most=TIGHT_MOST):
    """the bulbs that fill a flat triangle with the corners E, S, T (complex), among the bulbs that stand already
    (`feet`: [(where its root stands, how wide it is)]): the widest that fits, then the widest that fits in what
    is left, and so on, until one is narrower than `least` of the first or there are `most` -> [(the round, where
    its root stands, half its width)].
    What fits. A bulb stands on one point and is widest halfway up, so a smaller bulb finds room under a larger
    one: two bulbs of one shape that stand side by side touch all along their sides when their roots are as far
    apart as the smaller one is wide. So a bulb w wide fits at a place if (1) every bulb at least as wide has its
    root w or more away, (2) the place is not nearer to a smaller bulb's root than that one is wide, and (3) the
    place is w / 2 or more inside the triangle's three sides (the triangle across a side is filled the same way,
    and its bulbs come as near to the side).
    The round of a bulb: 1 + the highest round among the bulbs it touches (the first one: 1; `feet`: 0).
    Found on a grid of places (`grid` along the triangle's longest stretch): a root stands on a grid place."""
    pts = np.array([E, S, T]); x0, x1 = pts.real.min(), pts.real.max(); y0, y1 = pts.imag.min(), pts.imag.max(); h = max(x1 - x0, y1 - y0) / float(grid)
    X, Y = np.meshgrid(np.arange(x0, x1 + h, h), np.arange(y0, y1 + h, h)); P = X + 1j * Y; c = (E + S + T) / 3.0; d = np.full(P.shape, np.inf)
    for a, e_ in ((E, S), (S, T), (T, E)):
        nrm = 1j * (e_ - a) / abs(e_ - a); nrm = nrm if ((c - a) * np.conj(nrm)).real >= 0 else -nrm; d = np.minimum(d, 2.0 * ((P - a) * np.conj(nrm)).real)
    there = []

    def stood(m, w, rd):
        nonlocal d
        far = np.abs(P - m); d = np.where(far < w, np.minimum(d, far), d); there.append((complex(m), float(w), rd))
    for m, w in feet: stood(m, w, 0)
    out = []; first = None
    while len(out) < most:
        i = int(np.argmax(d)); w = float(d.flat[i])
        if w <= 2.0 * h or (first is not None and w < least * first): break
        m = complex(P.flat[i]); first = w if first is None else first
        rd = 1 + max([g for mm, ww, g in there if abs(m - mm) < min(w, ww) + 2.5 * h] + [0])
        out.append((rd, m, 0.5 * w)); stood(m, w, rd)
    return out


def template_wide(G, b, wide, t=0.25, way=WAY):
    """the flat side bulb of body b a bulb `wide` wide is copied from (flat_bulbs' entry): of the narrowest that
    are at least as wide as wanted (the widest, if none is), the one nearest the edge angle t"""
    cols = flat_bulbs(G, b, way)['cols']; fit = [c for c in cols if c['wide'] >= wide * (1.0 - 1e-6)]
    if not fit: return max(cols, key=lambda c: c['wide'])
    least = min(c['wide'] for c in fit); return min((c for c in fit if c['wide'] <= 1.15 * least), key=lambda c: abs(c['t'] - t))


def line_bulbs(G, b, eighth, tri, way=WAY):
    """the bulbs that stand on the triangle's three sides already, in the flat triangle tri -> [(where its root
    stands, how wide it is)]: the xy bulbs of the flat edge E - S, the xz bulbs over the spine E - T (as wide as
    the xy bulbs at the same edge angle: they are copies of them), the yz bulbs of slide 1's line S - T, and the
    body at E (wider than anything that comes)"""
    E, S, T = tri; e = eighth[0]; out = [(E, 4.0 * abs(S - E))]
    for c in flat_bulbs(G, b, way)['cols']:
        lam = (0.5 - c['t']) / 0.25 if e else c['t'] / 0.25
        if not -1e-6 < lam < 1.0 + 1e-6: continue
        out += [(E + lam * (S - E), c['wide']), (E + lam * (T - E), c['wide'])]
    out += [(S + lam * (T - S), wide) for lam, wide in side_bulbs(G, b, eighth, way) if 0.02 < lam < 0.98]
    return out


def tight_bulbs(G, b, way=WAY):
    """the bulbs that fill the skin -> [{'eighth', 'round', 'level', 't', 'V', 'N', 'A', 'long', 'wide', 'tpl' (the
    flat bulb it is a copy of), 'foot': (plate places, heights) of the circle about its root that is as wide as
    the bulb}]"""
    out = []; ring = np.exp(2j * math.pi * np.arange(49) / 48.0)
    for eighth in eighths(G, b, way):
        Ch = chart(G, b, eighth, way); tri = _flat_triangle(G, b, Ch, way); E, S, T = tri
        for rd, c, r in tight_packing(E, S, T, line_bulbs(G, b, eighth, tri, way)):
            i, j = _counts(Ch, tri, c); i = float(i); j = float(j); V = space(G, b, Ch, i, j, way); fi, fj = _counts(Ch, tri, c + r * ring); foot = place(G, b, Ch, fi, fj, way)
            N = out_of(G, b, Ch, i, j, way); A = _along_spine(G, b, Ch, i, j, N)
            if A is None: continue
            t = _lat(Ch, i, j); tpl = template_wide(G, b, 2.0 * r, t, way); f = 2.0 * r / tpl['wide']
            if f * tpl['size'] < LEAST: continue
            out.append({'eighth': eighth, 'round': rd, 'level': rd + 2, 't': t, 'V': V, 'N': N, 'A': A, 'long': f * tpl['size'], 'wide': 2.0 * r, 'tpl': tpl, 'foot': foot})
    return out


# ------------------------------------------------------------------------------------------------ both
def bulbs(G, b, which, way=WAY):
    """every bulb of the filling `which` (1: filling the space, 2: split in four, 3: a bulb in every gap; the last
    two sized as the flat fractal sizes its bulbs) on body b, kept"""
    Bd = G['bodies'][b]; which = int(which); key = '_fillbulbs%d_%d' % (which, way)
    if key not in Bd: Bd[key] = tight_bulbs(G, b, way) if which == 1 else (split_bulbs(G, b, way) if which == 2 else gap_bulbs(G, b, way, sized=True))
    return Bd[key]


def rounds(which): return TIGHT_SHOWN + 1 if int(which) == 1 else (SPLITS + 1 if int(which) == 2 else ROUNDS)


def put(Sc, b, which, upto=None, way=WAY):
    """draws the bulbs of the filling `which` into the Scene Sc, those of the rounds up to `upto` (None: all)"""
    G = Sc.G
    for n, B in enumerate(bulbs(G, b, which, way)):
        if upto is not None and B['round'] > upto: continue
        c = B.get('tpl') or template(G, b, B['long'], B['t'], way)
        f = B['long'] / c['size']                                             # how large the copy is against the flat bulb: its surface for the 3D view from the places that suit that (wish.Scene.graft)
        Sc.graft(b, c['q'], stand(c, B['V'], B['N'], B['A'], f), ('fill', int(b), int(which), n, way), 1.0, size=f)


def net(G, b, which, eighth, upto, way=WAY):
    """the lines to draw on one triangle for the rounds up to `upto` -> [(plate places, heights, the round)]: way 2
    the lines of the splits, way 1 the circles about the roots that are as wide as the bulbs, way 3 the circles
    of the gaps"""
    if int(which) == 2: return split_net(G, b, eighth, min(int(upto), SPLITS), way)
    return [B['foot'] + (B['round'],) for B in bulbs(G, b, which, way) if B['eighth'] == eighth and B['round'] <= upto]


def triangle(G, b, eighth, way=WAY):
    """the three sides of a triangle, on the raised skin -> [(plate places, heights)]"""
    Ch = chart(G, b, eighth, way); n = Ch['n']; m = np.arange(n + 1)
    return [place(G, b, Ch, m, 0 * m, way), place(G, b, Ch, 0 * m, m, way), place(G, b, Ch, n - m, m, way)]
