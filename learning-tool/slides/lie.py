# -*- coding: utf-8 -*-
"""lie.py : part C's rule for every point of space, RUN, not drawn by hand: a point lies down, then part B decides.

Slide 6's rule had to be told which bulb's own line a point takes. Here the point finds it: the own line of the
bulb UNDER it. A point of space is (z, h): the flat place under it and its height.

  1. PART B'S RULE of its slide 4: the point is kept if its sphere's whole circle stays, that is, if the place
     under it is at least as far from the flat fractal's edge as the point is high (passes).
  2. LIE DOWN. A point that is not kept yet takes the own line of the bulb under it (a bulb too small to have a
     line: the line of the bulb it hangs on; no bulb under it: it cannot lie down). It is rotated a quarter round
     that line, the way that brings what slide 1 stood up above the line back down to its side: a point `a` to the
     left of the line and h above the plane then lies h to the left and a under the plane. That is done only
     beside the line itself, not past its ends, and only if the place the point comes down over belongs to the
     bulb or to what hangs on the bulb's sides (the bulb's family, as slide 1 stood it up). What hangs on a side
     was stood up as it is, round the line's direction at the place where it hangs (wish.lay), so it is laid down
     the same way (_once).
  3. AGAIN from 1, with the bulb that is under the point now. Not round the same line twice running: so each own
     line belongs to a bulb that hangs on a side of the bulb before, and that ends by itself.

A point kept without lying down is a point of part B's shape. A point kept after lying down once is a point of a
vertical bulb of slide 1 (slide 6's rule, with the line found, not told). A point kept after lying down twice is a
point of a bulb on a bulb of slide 4, and so on: no rounds are counted by hand.

What is still read from the flat fractal's tables (wish.geo): where each bulb's own line runs (slide 5 finds the
lines from the 2D formula) and which bulbs hang on a bulb's sides.

THE WAYS. Slide 2 has three ways to stand a bulb upright (wish.WAYS). Lying down is the way's standing turned round:
in way 1 the quarter rotation alone (_once), in ways 2 and 3 the rotation and then the slide along the line (and the
rotation in the surface) taken back (_once_way, with wish.plan and Scene.flat_of). Every function here takes the way
as `way`; without it, the way that is set as wish.WAY. The slides call a bulb's own line its bulb spine.

    import lie as LI
    LI.kept(k, p, h)                 # plate places p (ROTATED plate, complex) at the heights h (with their sign)
                                     # (way=2: lying down in that way; so for all of these)
                                     # -> (kept, how many times each kept point lay down)
    LI.steps(k, p, h)                # one point followed (see there)
    LI.volume(k)                     # the rule on a grid of space (kept in cache\\lie_space_<k>.npz; another way: ..._<k>w<way>.npz)
    LI.against(k)                    # the rule against the pieces slide 4 placed by hand: numbers
    LI.numbers(k)                    # what the slides say of both (kept in cache\\lie_numbers_<k>.json)

    python lie.py            prints the numbers of each fractal and draws looks\\lie_solid_<k>.png, lie_above_<k>.png
                             and lie_times_<k>.png (coloured by how many times the places lay down)
"""
import os, sys, math, time
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import wish as W
import rules as R

MOST = 8                             # a point lies down at most this many times (python lie.py prints the most that was seen)
STEP_SPACE = 0.006                   # how far the places of the grid of space are apart (units)
MARGIN = 0.12                        # the grid of space reaches this far beyond the flat fractal
ROUNDS = 3                           # the rounds slide 4 placed by hand
NEAREST = False                      # True: a point with no bulb under it takes the nearest bulb's own line (tried: it changes little)
VERSION = 'lie 14'

_owner = {}


def owner(k):
    """by body number: the number of the body whose own line applies under a place of that body (itself, or the
    first body it hangs on that has a line)"""
    if k not in _owner:
        G = W.geo(k); n = G['n']; parent = G['parent']; bodies = G['bodies']; own = np.zeros(n + 1, np.int64)
        for b in range(1, n + 1):
            a = b; seen = 0
            while a and a not in bodies and seen < 10000: a = int(parent[a]); seen += 1
            own[b] = a if a in bodies else G['mid']
        _owner[k] = own
    return _owner[k]


def _once(G, Bd, p, h):
    """the points (plate places p, heights h) over body Bd's reach, laid down round its line once where the rule
    allows it -> (did it lie down, the new places, the new heights)"""
    s, a, ok = W.chart(Bd, p); u = Bd['up']; want = ok & (s >= 0.0) & (s <= Bd['long'])
    if not NEAREST: want &= R.look(G, G['inside'], p, False)
    q = p.copy(); t = h.copy(); done = np.zeros(len(p), bool)
    if not want.any(): return done, q, t
    i = np.nonzero(want)[0]; Lz, n = W.on_line(Bd, s[i]); q0 = Lz + (u * h[i]) * n
    lab = R.look(G, G['full'], q0, 0); ins = R.look(G, G['inside'], q0, False); mem = ins & Bd['member'][lab]; rg = mem & Bd['rigid'][lab]
    own = mem & ~rg; j = i[own]; q[j] = q0[own]; t[j] = -u * a[j]; done[j] = True
    if rg.any():
        # what hangs on a side: laid down as it was stood up, round the line's direction at the place where it hangs
        j = i[rg]; fl = Bd['fl'][lab[rg]]; fn = Bd['fn'][lab[rg]]; tt = -1j * fn; rel = p[j] - fl
        q1 = fl + (rel * np.conj(tt)).real * tt + (u * h[j]) * fn; a1 = (rel * np.conj(fn)).real
        lab1 = R.look(G, G['full'], q1, 0); good = R.look(G, G['inside'], q1, False) & Bd['rigid'][lab1] & (np.abs(Bd['fl'][lab1] - fl) < 1e-9)
        jj = j[good]; q[jj] = q1[good]; t[jj] = -u * a1[good]; done[jj] = True
    return done, q, t


_scenes = {}


def _way(way): return int(W.WAY if way is None else way)


def _tag(k, way): return '%d%s' % (k, '' if way == 1 else 'w%d' % way)


def scene(k, way=None):
    """a scene of fractal k that stands bulbs upright in the way `way`: for its plans, its flat_of and across.py's
    tables. It swells into part B's shape, as every picture of the slides does (swell_to(1)): the test asks part B's
    question, and a copy that swells into that shape is left where the standing puts it (the rounded bodies made by
    hand are pressed down onto their ridge, which would set the line across a little lower than it is drawn)."""
    way = _way(way)
    if (k, way) not in _scenes:
        was, W.WAY = W.WAY, way; rec, W.REC = W.REC, None                  # no picture: nothing of it is recorded as a shape
        try: Sc = W.Scene(k, W.View(k)); Sc.swell_to(1.0); _scenes[(k, way)] = Sc
        finally: W.WAY = was; W.REC = rec
    return _scenes[(k, way)]


def _once_way(G, Sc, b, p, h):
    """_once for body number b in the scene's way: the way's standing (wish.plan) turned round -> (did it lie down,
    the new places, the new heights). A place of the bulb itself: Scene.flat_of. What hangs on a side: each side bulb
    with all that hangs on it as one piece, back the way Scene._carried took it. Where the way shears the bulb
    (Twisted) a side bulb that was carried along as it is can stand in the upright page where the bulb's own copy
    stands too: a point there has two places it may be a copy of. The bulb's own place answers if part B's test
    keeps the point there, else the side bulb's."""
    Bd = G['bodies'][b]; Pl = W.plan(G, b, Sc.way); u = Bd['up']
    if Pl is None: return _once(G, Bd, p, h)
    if 'shown' in Bd: Bs, xs, ys = W._shown(Bd); s1, a, ok = W.chart(Bs, p); s1 = np.interp(s1, ys, xs)
    else: s1, a, ok = W.chart(Bd, p)
    want = ok & (s1 >= 0.0) & (s1 <= Bd['long']) & R.look(G, G['inside'], p, False)
    q = p.copy(); t = h.copy(); done = np.zeros(len(p), bool)
    if not want.any(): return done, q, t
    i = np.nonzero(want)[0]; s0, b0 = Sc.flat_of(b, s1[i], u * h[i]); Lz, n = W.on_line(Bd, s0); q0 = Lz + b0 * n
    lab = R.look(G, G['full'], q0, 0); own = R.look(G, G['inside'], q0, False) & Bd['member'][lab] & ~Bd['rigid'][lab]
    # (way 3: the upright copy swells in its own page; a point's way out of that copy's surface is taken back as the same share of the flat solid's)
    j = i[own]; q[j] = q0[own]; t[j] = Sc.flat_h(b, q0[own], s1[j], u * h[j], -u * a[j]); done[j] = True
    sure = np.zeros(len(i), bool); sure[own] = passes(G, q[j], t[j]); rest = i[~sure]
    if len(rest):
        C = Pl['C']; DL = Pl['DL']; F = Pl['F']; AD = Pl['AD']; pr = p[rest]; hr = h[rest]; left = np.ones(len(rest), bool)
        for c, at, kind in Bd['kids']:
            if kind != 'side' or not left.any(): continue
            m = np.nonzero(left)[0]; rel = pr[m] - F[c]; v = (rel * np.conj(AD[c])).real; th = -u * (rel * np.conj(1j * AD[c])).real; off = u * hr[m]
            q1 = C[c] + v * (-1j * DL[c]) + off * DL[c]; lab1 = R.look(G, G['full'], q1, 0)
            good = R.look(G, G['inside'], q1, False) & Bd['rigid'][lab1] & (np.abs(C[lab1] - C[c]) < 1e-9) & (np.abs(F[lab1] - F[c]) < 1e-9)
            if good.any(): mm = m[good]; jj = rest[mm]; q[jj] = q1[good]; t[jj] = th[good]; done[jj] = True; left[mm] = False
    return done, q, t


def lay(k, b, p, h, way=None):
    """the points over body number b's reach laid down once, in the way `way` -> (did it lie down, the new places, the new heights)"""
    way = _way(way); G = W.geo(k)
    return _once(G, G['bodies'][b], p, h) if way == 1 else _once_way(G, scene(k, way), b, p, h)


def passes(G, p, h):
    """part B's rule of its slide 4: the place under the point is at least as far from the flat fractal's edge as the point is high"""
    return R.look(G, G['inside'], p, False) & (np.abs(h) <= R.look(G, G['far'], p, 0.0))


ACROSS = True                        # the quarters about a bulb's arm and its upright too (the line across: across.py); False: about the spine alone
ACROSS_LEAST = 0.05                  # ... for bulbs whose spine is this long or longer
ANY, FAMILY, UNDER, NONE = 0, 1, 2, 3  # what a point's next bulb may be: any bulb; a bulb on a side of the last one (its family); the side bulb it came
                                     # down over or a bulb that hangs on that one; none


def _across_bulbs(k, way):
    """the bulbs whose line across the test knows (by the spine's length, longest first) and how far from each
    bulb's middle a point of the line can lie -> [(body, (x, y, 0) of its middle, that distance, by body number: is
    the bulb one of that body's family, by number: does the bulb hang on that one (or is it that one))]"""
    import across as AC
    G = W.geo(k); key = ('_lie_across', way)
    if key not in G:
        out = []; n = G['n']; parent = G['parent']
        for b in sorted(G['bodies'], key=lambda b: -G['bodies'][b]['long']):
            if G['bodies'][b]['long'] < ACROSS_LEAST or not AC.has(G, b, way): continue
            So = AC.src(G, b, way); M = So['M']; reach = 1.6 * max(abs(So['R'][1] - M), abs(So['R'][-1] - M))
            fam = np.zeros(n + 1, bool)
            for d, Bd in G['bodies'].items(): fam[d] = bool(Bd['member'][b])
            und = np.zeros(n + 1, bool); a = int(b); seen = 0
            while a and seen < 100000: und[a] = True; a = int(parent[a]); seen += 1
            out.append((int(b), np.array([M.real, M.imag, 0.0]), float(reach), fam, und))
        G[key] = out
    return G[key]


def lay_across(k, b, p, h, way=None):
    """the points near body b's line across taken back the quarter about its arm or its upright (across.back) ->
    (which point each answer is of, the new places, the new heights, the side bulb each place hangs on: 0 the
    bulb's own body). A point can have more than one answer."""
    import across as AC
    return AC.back(scene(k, _way(way)), int(b), np.stack([p.real, p.imag, h], -1))


def kept(k, p, h, most=MOST, way=None, across=None):
    """the whole rule for the points over the plate places p (ROTATED plate, complex) at the heights h (with their
    sign) -> (kept, how many times each kept point lay down before it passed).

    A bulb has three pages through its middle: the flat one, the upright one through its spine, and the one across
    (through its arm and its upright). A point that part B's test does not keep where it is may be a point of one
    of the two other pages of a bulb: it is taken back the quarter that set that page up (about the spine: the bulb
    under the point; about the arm or the upright: a bulb whose line across the point is near, across.py) and asked
    again where it comes down. Every such way is followed; the point is kept if one of them ends kept.

    WHICH BULB NEXT. A quarter of a bulb carries along what hangs on that bulb, and nothing else. So after a quarter
    about a bulb's spine the next quarter is one of a bulb on that bulb's sides; after a quarter of a line across,
    one of the side bulb the point came down over, or of a bulb that hangs on that one; and a point that came down
    over the bulb's own body has no bulb left. No bulb comes twice: its three pages are all it has, and a point is
    taken back from one page at a time. (A quarter about the upright is a quarter about the arm of the upright
    page: across.back takes both back at once.) The chain of bulbs goes down the fractal's own order and ends by
    itself. across False: the spine alone (the vertical bulbs and the bulbs on bulbs, without the lines across)."""
    way = _way(way); G = W.geo(k); own = owner(k); p = np.array(p, complex).ravel(); h = np.array(h, float).ravel() + 0.0; n = len(p)
    across = ACROSS if across is None else across; lines = _across_bulbs(k, way) if across else []
    yes = np.zeros(n, bool); times = np.zeros(n, np.int64); src = np.arange(n); last = np.zeros(n, np.int64); cnt = np.zeros(n, np.int64)
    kind = np.zeros(n, np.int8); dom = np.zeros(n, np.int64)
    for r in range(most + 1):
        if not len(src): break
        ok = passes(G, p, h); first = ok & ~yes[src]; yes[src[first]] = True; times[src[first]] = cnt[first]
        go = ~yes[src] & (kind != NONE); src, p, h, last, cnt, kind, dom = src[go], p[go], h[go], last[go], cnt[go], kind[go], dom[go]
        if r == most or not len(src): break
        lab = own[R.look(G, G['full'], p, 0)]; nxt = []
        for b in np.unique(lab):
            if b == 0: continue
            m = np.nonzero((lab == b) & (last != b))[0]                     # the bulb under the point: one that hangs on the last one (it came down there), not the last one again
            if not len(m): continue
            done, q, t = lay(k, int(b), p[m], h[m], way)
            if done.any(): mm = m[done]; z = np.full(len(mm), b); nxt.append((src[mm], q[done], t[done], z, cnt[mm] + 1, np.full(len(mm), FAMILY, np.int8), z))
        if lines:
            x = np.stack([p.real, p.imag, h], -1)
            for b, M3, reach, fam, und in lines:
                may = (kind == ANY) | ((kind == FAMILY) & fam[dom]) | ((kind == UNDER) & und[dom])
                m = np.nonzero((np.abs(x - M3).max(1) <= reach) & (last != b) & may)[0]
                if not len(m): continue
                i, q, t, via = lay_across(k, b, p[m], h[m], way)
                if len(i): mm = m[i]; nxt.append((src[mm], q, t, np.full(len(mm), b), cnt[mm] + 1, np.where(via > 0, UNDER, NONE).astype(np.int8), via))
        if not nxt: break
        src, p, h, last, cnt, kind, dom = (np.concatenate([e[i] for e in nxt]) for i in range(7))
    return yes, np.where(yes, times, 0)


def steps(k, p, h, most=MOST, way=None):
    """one point followed -> [(place, height, passes, body, line place, left)]: where it is before each lying down,
    whether part B's rule keeps it there, the body whose line it lies down round next, the place of that line under
    it and the direction to the side it comes down on; the last entry is where it ends (body None). In another way
    than the first the point does not come down where its quarter circle round that place ends: the next entry says where."""
    way = _way(way); G = W.geo(k); own = owner(k); p = np.array([complex(p)]); h = np.array([float(h)]); out = []; last = 0
    for r in range(most + 1):
        ok = bool(passes(G, p, h)[0]); b = int(own[R.look(G, G['full'], p, 0)[0]])
        if ok or r == most or not b or b == last: out.append((complex(p[0]), float(h[0]), ok, None, None, None)); break
        Bd = G['bodies'][b]; done, q, t = lay(k, b, p, h, way)
        if not done[0]: out.append((complex(p[0]), float(h[0]), ok, None, None, None)); break
        lab = int(R.look(G, G['full'], q, 0)[0])
        if Bd['rigid'][lab]: fl = Bd['fl'][lab]; n = Bd['fn'][lab]; tt = -1j * n; Lz = fl + ((p[0] - fl) * np.conj(tt)).real * tt
        else: s, a, _ok = W.chart(Bd, p); Lz, n = W.on_line(Bd, s); Lz = Lz[0]; n = n[0]
        out.append((complex(p[0]), float(h[0]), ok, b, complex(Lz), complex(n) * Bd['up'] * (1.0 if h[0] >= 0 else -1.0))); p, h = q, t; last = b
    return out


def _sig(k, way=1): return '%s|%s|%d|%g|%g|%d' % (VERSION, W._sig(k), MOST, STEP_SPACE, MARGIN, NEAREST) + ('' if way == 1 else '|way %d' % way) + W.way_sig(way)


def _cached(name, k, make, way=1):
    path = os.path.join(B.CACHE, 'lie_%s_%s.npz' % (name, _tag(k, way)))
    if os.path.isfile(path):
        try:
            Z = dict(np.load(path, allow_pickle=False))
            if str(Z['sig']) == _sig(k, way): return Z
        except Exception: pass
    Z = make(); Z['sig'] = _sig(k, way); os.makedirs(B.CACHE, exist_ok=True); tmp = os.path.join(B.CACHE, 'lie_%s_%s.%d.part.npz' % (name, _tag(k, way), os.getpid()))
    np.savez_compressed(tmp, **Z); os.replace(tmp, path); return Z


_volume = {}


def volume(k, way=None):
    """the rule on a grid of space: {'V' [down the plate, across, height] (bool; the height index 'nh' - 1 is the
    plate), 'N' (how many times each kept place lay down), 'x0', 'y1' (the plate place of V[0, 0]), 'step',
    'by' (how many kept places lay down 0, 1, 2, ... times)}"""
    way = _way(way)
    if (k, way) in _volume: return _volume[(k, way)]

    def make():
        G = W.geo(k); ys, xs = np.nonzero(G['inside']); gs = G['step']; step = STEP_SPACE
        x0, x1 = G['x0'] + xs.min() * gs - MARGIN, G['x0'] + xs.max() * gs + MARGIN; y0, y1 = G['y0'] - ys.max() * gs - MARGIN, G['y0'] - ys.min() * gs + MARGIN
        nx = int((x1 - x0) / step) + 1; ny = int((y1 - y0) / step) + 1; nh = int((y1 - y0) / 2.0 / step) + 1
        X = x0 + np.arange(nx) * step; Y = y1 - np.arange(ny) * step; Hh = (np.arange(2 * nh - 1) - (nh - 1)) * step
        V = np.zeros((ny, nx, 2 * nh - 1), bool); N = np.zeros(V.shape, np.uint8)
        for j in range(ny):
            P = (X[:, None] + 1j * Y[j]) + 0 * Hh[None, :]; kp, n = kept(k, P.ravel(), np.broadcast_to(Hh[None, :], P.shape).ravel(), way=way)
            V[j] = kp.reshape(P.shape); N[j] = n.reshape(P.shape)
        return {'V': np.packbits(V), 'N': N, 'shape': np.array(V.shape), 'x0': np.array(x0), 'y1': np.array(y1), 'step': np.array(step), 'nh': np.array(nh)}
    Z = _cached('space', k, make, way); shape = tuple(int(a) for a in Z['shape'])
    V = np.unpackbits(Z['V'])[:shape[0] * shape[1] * shape[2]].reshape(shape).astype(bool)
    _volume[(k, way)] = {'V': V, 'N': Z['N'], 'x0': float(Z['x0']), 'y1': float(Z['y1']), 'step': float(Z['step']), 'nh': int(Z['nh']), 'k': k,
                  'by': [int((V & (Z['N'] == i)).sum()) for i in range(MOST + 1)]}
    return _volume[(k, way)]


_against = {}


def against(k, rounds=ROUNDS, most=4000, inside=0.85, outside=1.25, way=None):
    """the rule against the pieces placed by hand (the flat fractal swollen as part B's rule swells it, and every
    chain of up to `rounds` bulbs stood up, as slide 4 places them): places of each piece's two sides are taken at
    `inside` times their height from the piece's middle surface (inside the piece) and at `outside` times.
    -> {'pieces', 'places', 'in' (the share of the places inside a piece that the rule keeps), 'out' (the share of
    the places outside their piece that the rule does not keep; such a place may lie inside another piece), 'deep'
    ({how many bulbs deep a piece is (0: the flat fractal, 2: a bulb on a bulb): (pieces, 'in', 'out') of those})}.
    The pieces are placed by hand in the way `way`, and the rule lies down in that way."""
    way = _way(way); key = (k, rounds, way)
    if key in _against: return _against[key]
    G = W.geo(k); was, W.WAY = W.WAY, way
    try: Sc = W.Scene(k, W.View(k))
    finally: W.WAY = was
    Sc.swell_to(1.0); step = G['step']; rng = np.random.default_rng(3)
    n_in = k_in = n_out = k_out = 0; pieces = 0; deep = {}
    for chain in [()] + list(W.chains(G, rounds)):
        if chain: mem = G['inside'] & G['bodies'][chain[-1]]['member'][G['full']]
        else: mem = G['inside']
        ys, xs = np.nonzero(mem & (G['far'] > 3 * step))
        if not len(ys): continue
        pick = rng.choice(len(ys), size=min(len(ys), most), replace=False); ys, xs = ys[pick], xs[pick]
        P = (G['x0'] + xs * step) + 1j * (G['y0'] - ys * step); w = G['far'][ys, xs].astype(np.float64); labs = G['full'][ys, xs]; pieces += 1
        d = deep.setdefault(len(chain), [0, 0, 0, 0, 0]); d[0] += 1
        for sign in (1.0, -1.0):
            for share, isin in ((inside, True), (outside, False)):
                if chain: q, h = Sc.stand(chain, (1.0,) * len(chain), 1.0, P, labs, sign * share * w)
                else: q, h = P, sign * share * w
                kp, n = kept(k, q, h, way=way)
                if isin: n_in += len(kp); k_in += int(kp.sum()); d[1] += len(kp); d[2] += int(kp.sum())
                else: n_out += len(kp); k_out += int((~kp).sum()); d[3] += len(kp); d[4] += int((~kp).sum())
    _against[key] = {'pieces': pieces, 'places': n_in, 'in': k_in / max(1, n_in), 'out': k_out / max(1, n_out),
                     'deep': {n: (d[0], d[2] / max(1, d[1]), d[4] / max(1, d[3])) for n, d in sorted(deep.items())}}
    return _against[key]


def numbers(k, way=None):
    """what the slides say of the rule's run: {'places' (of the grid of space), 'apart', 'kept' (places), 'by' (the
    shares of the kept places that lay down 0, 1, 2, 3 and more times), 'most' (times), 'pieces', 'in' (the share of
    the places inside the pieces placed by hand that the rule keeps)}; kept in cache\\lie_numbers_<k>.json"""
    import json
    way = _way(way); path = os.path.join(B.CACHE, 'lie_numbers_%s.json' % _tag(k, way))
    if os.path.isfile(path):
        try:
            Z = json.load(open(path))
            if Z.get('sig') == _sig(k, way): return Z
        except Exception: pass
    vol = volume(k, way); A = against(k, way=way); by = vol['by']; tot = max(1, sum(by))
    Z = {'sig': _sig(k, way), 'places': int(vol['V'].size), 'apart': STEP_SPACE, 'kept': int(tot), 'by': [by[0] / tot, by[1] / tot, by[2] / tot, sum(by[3:]) / tot],
         'most': max(i for i, b in enumerate(by) if b), 'pieces': A['pieces'], 'in': A['in']}
    os.makedirs(B.CACHE, exist_ok=True); tmp = path + '.%d.part' % os.getpid(); json.dump(Z, open(tmp, 'w')); os.replace(tmp, path); return Z


def solid(k, v, sigma=1.1, by_times=False):
    """the rule's shape (volume(k)) as a picture from wish's view v, for looking: as rules.solid draws its shape.
    by_times: coloured by how many times the places lay down, not by bulb."""
    vol = volume(k); full = vol['V']; step = vol['step']; G = W.geo(k); nh = vol['nh']
    f = ndi.gaussian_filter(full.astype(np.float32), sigma)
    edge = full & ~ndi.binary_erosion(full, border_value=1); iy, ix, ih = np.nonzero(edge)
    gy, gx, gh = [g[iy, ix, ih] for g in np.gradient(f)]
    norm = np.sqrt(gx * gx + gy * gy + gh * gh) + 1e-9; shift = np.clip((f[iy, ix, ih] - 0.5) / norm, -1.5, 1.5)
    nx_, ny_, nz_ = -gx / norm, gy / norm, -gh / norm
    px = vol['x0'] + (ix + shift * nx_) * step; py = vol['y1'] - iy * step + shift * ny_ * step; pz = (ih - (nh - 1)) * step + shift * nz_ * step
    times = vol['N'][iy, ix, ih]; keep = (-ny_ * v.cos + nz_ * v.sin) > -0.15
    px, py, pz, nx_, ny_, nz_, times = [a[keep] for a in (px, py, pz, nx_, ny_, nz_, times)]
    shade = np.clip(0.50 + 0.50 * (nx_ * W.LIGHT[0] + ny_ * W.LIGHT[1] + nz_ * W.LIGHT[2]) / W.LIGHT[2], 0.38, 1.06).astype(np.float32)
    sx = v.mid[0] * W.SS + (px - v.xc) * v.u; sy = v.mid[1] * W.SS - (py - v.yc) * v.u * v.sin - pz * v.u * v.cos
    dep = ((py - v.yc) * v.cos - pz * v.sin).astype(np.float32)
    Wd, Hd = W.SIZE[0] * W.SS, W.SIZE[1] * W.SS; zb = np.full(Wd * Hd, np.inf, np.float32); sh = np.zeros(Wd * Hd, np.float32); nm = np.zeros(Wd * Hd, np.uint8)
    if by_times: num = np.minimum(times, 3).astype(np.uint8)
    else:
        idx = ndi.distance_transform_edt(~G['inside'], return_distances=False, return_indices=True)
        num = R.look(G, G['num'].astype(np.uint8)[idx[0], idx[1]], px + 1j * py, 0)
    m = int(math.ceil(step * v.u)) + 2; offs = np.arange(m) - (m - 1) / 2.0
    for dy in offs:
        for dx in offs:
            qx = np.floor(sx + dx).astype(np.int64); qy = np.floor(sy + dy).astype(np.int64)
            inb = (qx >= 0) & (qx < Wd) & (qy >= 0) & (qy < Hd); at = (qy * Wd + qx)[inb]; d = dep[inb]
            np.minimum.at(zb, at, d); win = d <= zb[at]; sh[at[win]] = shade[inb][win]; nm[at[win]] = num[inb][win]
    hit = np.isfinite(zb); col = np.array(B.COLOURS, np.float32)[nm] * sh[:, None]
    out = np.zeros((Wd * Hd, 4), np.uint8); out[:, :3] = np.clip(col, 0, 255); out[:, 3] = hit * 255
    return Image.fromarray(out.reshape(Hd, Wd, 4), 'RGBA')


if __name__ == '__main__':
    os.makedirs(B.LOOKS, exist_ok=True)
    for k in [int(a) for a in sys.argv[1:] if a.isdigit()] or B.K_ALL:
        t0 = time.time(); vol = volume(k); t1 = time.time(); A = against(k); t2 = time.time(); by = vol['by']; tot = max(1, sum(by))
        print('%s, lie down and then part B\'s rule: %d x %d x %d places of space %.4f apart, %.2f%% kept  [%.0f s]' % (
            B.F[k]['name'], vol['V'].shape[1], vol['V'].shape[0], vol['V'].shape[2], vol['step'], 100 * vol['V'].mean(), t1 - t0))
        print('   of the kept places, lain down 0, 1, 2, ... times: ' + ', '.join('%.2f%%' % (100.0 * b / tot) for b in by if b) + '  (most: %d times)' % max(i for i, b in enumerate(by) if b))
        print('   against the %d pieces placed by hand (%d rounds): of %d places inside a piece the rule keeps %.2f%%; of the places outside their piece it leaves out %.2f%%  [%.0f s]' % (
            A['pieces'], ROUNDS, A['places'], 100 * A['in'], 100 * A['out'], t2 - t1))
        for name, el, bt in (('solid', W.EYE, False), ('above', 62.0, False), ('times', W.EYE, True)):
            v = W.View(k, el); img = B.frame(); img.alpha_composite(solid(k, v, by_times=bt)); B.finish(img, os.path.join(B.LOOKS, 'lie_%s_%d.png' % (name, k)))
