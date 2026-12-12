# -*- coding: utf-8 -*-
"""across.py : the line across a bulb (its yz bulbs) on EVERY bulb, from the one rule of part C.

THE ONE RULE. A bulb has three lines through its middle, at right angles: its spine (to the bulbs at its two ends:
its 0 bulbs), its arm (to the bulbs over and under its middle in the flat picture: its 90 bulbs) and its upright
(straight up and down through the middle). What stands beside one of these lines in the flat picture stands the
same way ALL ROUND that line: it is rotated a quarter about it.

    about the spine     the whole flat page: the vertical bulbs (wish.py's standing up; part C's slide 1)
    about the arm       what lies round a flat 90 bulb, out to the 45 bulbs: the line across, next to the plate
    about the upright   what lies round an upright 90 bulb (of the copy the spine gave), out to the 45 bulbs: the
                        line across, next to the top

The spine takes the whole page because a quarter about it sends 0 bulbs to 0 bulbs and 90 bulbs to 90 bulbs. A
quarter about the arm or the upright would send a 0 bulb to where a 90 bulb stands: so each of them takes only its
own half of the way, and the two halves meet in the 45 bulb. (That is the line across as its slide tells it: from
the flat 90 bulb to the upright one, 90 -> 45 -> 90.)

ONE FORMULA FOR THE THREE. Standing a bulb up is a rotation about its spine by any angle (Scene.stand, by the
picture's approach: its slides along the spine included). The arm rotated about the spine by the angle psi draws
the surface the line across lies in:

    X(rho, psi) = the arm's place at rho (0: the middle, 1: the 90 bulb's root), rotated psi about the spine

It is the flat arm at psi = 0 and the upright arm at psi = 90 degrees, in the approach's own warped space, and
between them it goes over from the one space to the other. The flat edge between a 90 bulb and the 45 bulb next to
it is set on X by the edge's own angle (the angle the formula counts its bulbs by): the bulb that hangs delta from
the 90 bulb on the flat edge stands delta from that 90 bulb on the line, rho = 1. For a round bulb with a straight
spine that IS the quarter about the arm (psi = delta from the flat 90 bulb) and the quarter about the upright
(psi = 90 - delta from the upright one). A side bulb is set whole, with all that hangs on it (a similarity: its
root on the ring rho = 1, its length along the ring as it has along the flat edge); the bulb's own body between
the arm and the ray to the 45 bulb is laid place by place (the fin the bulbs stand on).

EVERY BULB. Nothing here is fitted to a bulb: the middle, the arms and the edge's angles are read from the flat
fractal's tables (skin.source: wish.pairs, the partner points of the formula), the rotation is the Scene's own. A
bulb of an upright copy has its line the same way: the copy's chain of bulbs is stood up first (chain), then the
last bulb's arm is rotated about its spine inside that copy.

ONE BULB IS NOT LIKE THE OTHERS: the Mandelbrot set's heart. Its 90 bulbs hang straight across from its cusp, where
its spine ends, so its arm does not cross its spine at right angles and the heart is not the same on the two sides
of its arm. The rule still says where its bulbs stand (on a ring round the cusp, each delta from its 90 bulb); the
heart's own body does not lie across it and is not laid (src: 'bare').

    import across as AC
    AC.has(G, b, way)                  # does body b have a line across (a middle with a bulb over and under it)
    AC.put(Sc, (b,), a=1.0)            # draws the line across of the flat bulb b into the Scene
    AC.put(Sc, (c, b), a=1.0)          # ... of bulb b as it stands in the upright copy of bulb c
    AC.put_all(Sc, a=1.0, depth=2)     # on every bulb of the flat fractal and of the upright copies of the spine
    AC.ring(Sc, chain, side, up, n)    # the ring (rho = 1) of one quarter of the line, for a red line
"""
import math
import numpy as np
import wish as W
import rules as R
import skin

RHO = np.linspace(0.0, 1.3, 27)      # the arm's places a surface is known at (1: the root of the bulb over the middle)
NPSI = 46                            # ... and the angles of a quarter
HALF_NEAR = 0.02                     # a side bulb this near the middle of a quarter (lam 1/2) is the 45 bulb: set once
FIN_FROM = 0.3                       # the body's own places are laid from this far out (nearer the middle they lie inside the solid)
SIZE = (0.6, 1.35)                   # a side bulb is set no smaller and no larger than this against the flat fractal
FIN_FAR = 1.2                        # ... and no further out than this (beyond the edge's polygon the body's own angles tell nothing)
FIN_MESH = 1.0 / 3.0                 # the body of a line is smooth: the 3D view's surface of it takes every third of the places a side bulb's takes
                                     # (wish.laid_stride). A page holds a ninth of the places for it; the bodies were nine tenths of what the lines took
CELLS = 10                           # a side bulb of fewer places of the grid than this is left out of a picture (it could not be seen)
LEAST = 0.05                         # a bulb whose spine is shorter than this (units) gets no line across in a picture of the whole fractal


def src(G, b, way=skin.WAY):
    """body b's middle, its arms and the angles of its edge (skin.source) -> None: no line across. They are the flat
    fractal's own and the same for every approach; skin.source reads them through approach 2's or 3's tables, so a
    picture of approach 1 reads them through approach 3's."""
    w = int(way) if int(way) >= 2 else skin.WAY; So = skin.source(G, int(b), w)
    if So is None and int(b) in G['bodies']:
        # a bulb whose two 90 bulbs hang beyond an end of its spine (the Mandelbrot set's heart: they hang across
        # from its cusp) has no place halfway between their roots inside it. Its middle is then the place of its
        # spine that lies deepest inside it; its arms run from there to the two roots.
        # Such a bulb is not the same on the two sides of its arm, so its own body does not lie across it: its
        # line across is drawn as the ring of bulbs alone ('bare').
        z = np.asarray(G['bodies'][int(b)]['line'], complex)
        if len(z) >= 3:
            So = skin.source(G, int(b), w, middle=z[int(np.argmax(R.look(G, G['far'], z, 0.0)))])
            if So is not None: So['bare'] = True
    return So


def has(G, b, way=skin.WAY):
    """does body b have a line across: a middle with a bulb over it and a bulb under it"""
    try: return b in G['bodies'] and src(G, b, way) is not None
    except Exception: return False


def _rooted(G, b, So):
    """the side bulbs of body b in the order of skin.source's rows -> their body numbers"""
    Bd = G['bodies'][b]; near = skin.SAME_AT * G['step']; R = So['R']
    return [int(q) for q, at, kind in Bd['kids'] if kind == 'side' and min(abs(at - R[1]), abs(at - R[-1])) > near]


def _stood(Sc, chain, P, t, a=1.0, back=False, labs=None, h=0.0):
    """the places of space (plate places P with the heights h) of the last body of the chain, rotated t quarters about
    that body's spine inside the copy the bodies before it give (each stood upright) -> (x, y, z). back: rotated the
    other way round. labs: the number of the body each place belongs to (without it: the body itself)."""
    b = int(chain[-1]); P = np.asarray(P, complex); q = P; h = np.broadcast_to(np.asarray(h, float), P.shape)
    if labs is None: labs = np.full(P.shape, b, np.int64)
    put, Sc._put = Sc._put, None                                            # (asked from inside a graft: the standing alone)
    try:
        if t != 0.0: q, h = Sc.stand((b,), (float(t),), a, P, labs, h)
        if back: h = -np.asarray(h)
        if len(chain) > 1: q, h = Sc.stand(tuple(chain), (1.0,) * (len(chain) - 1) + (0.0,), a, q, labs, h)
    finally: Sc._put = put
    return np.stack([np.real(q), np.imag(q), np.asarray(h, float)], -1)


def _about(c, d, ang, x):
    """the points x (x, y, z) rotated by the angle ang about the line through c in the direction d (length 1)"""
    v = x - c; cs, sn = math.cos(ang), math.sin(ang)
    return c + v * cs + np.cross(d, v) * sn + d * (v * d).sum(-1, keepdims=True) * (1.0 - cs)


def surface(Sc, chain, a=1.0):
    """the four quarters of the surface the line across of the chain's last body lies in -> {(side of the flat 90
    bulb, +1 the upright 90 bulb on top / -1 underneath): X[rho, psi] (x, y, z)}, psi from the flat 90 bulb (0) to
    the upright one (90 degrees), or None (no line). Where the flat bulb and the upright one are the two ends of one
    rotation (the flat 90 bulb is the one that stands upright there) X is that rotation. In the other two quarters
    the flat 90 bulb is rotated the other way round and the upright one on past upright: X goes from the first to
    the second (the two spaces of the line)."""
    G = Sc.G; b = int(chain[-1]); So = src(G, b, Sc.way)
    if So is None: return None
    key = ('_across', tuple(chain), Sc.way, float(a), Sc.squeeze); kept = G.setdefault('_across', {})
    if key in kept: return kept[key]
    u = 1 if G['bodies'][b]['up'] >= 0 else -1; M = So['M']; ts = np.linspace(0.0, 1.0, NPSI); out = {}
    for jf in (1, -1):
        arm = M + RHO * (So['R'][jf] - M)
        fwd = np.stack([_stood(Sc, chain, arm, t, a) for t in ts], 1)                         # the flat 90 bulb's own way up (or down)
        out[(jf, jf * u)] = fwd
        bck = np.stack([_stood(Sc, chain, arm, t, a, back=True) for t in ts], 1)              # the other way round
        other = M + RHO * (So['R'][-jf] - M)
        past = np.stack([_stood(Sc, chain, other, 2.0 - t, a) for t in ts], 1)                # the other 90 bulb, on past upright
        w = (ts * ts * (3.0 - 2.0 * ts))[None, :, None]; out[(jf, -jf * u)] = (1.0 - w) * bck + w * past
    kept[key] = out; return out


def _at(X, rho, psi):
    """the surface X at rho and psi (psi: a share of the quarter, 0..1) -> (x, y, z)"""
    r = np.clip((np.asarray(rho, float) - RHO[0]) / (RHO[1] - RHO[0]), 0.0, len(RHO) - 1.000001); p = np.clip(np.asarray(psi, float), 0.0, 1.0) * (NPSI - 1.000001)
    i = r.astype(int); j = p.astype(int); fr = (r - i)[..., None]; fp = (p - j)[..., None]
    return (1 - fr) * (1 - fp) * X[i, j] + fr * (1 - fp) * X[i + 1, j] + (1 - fr) * fp * X[i, j + 1] + fr * fp * X[i + 1, j + 1]


def _unit(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)


def _frame(X, rho, psi, d=0.03):
    """at rho and psi of the surface X: the place, the direction along the ring as psi grows, the direction out
    along the arm (at right angles to the first) and the direction across the surface -> four of (x, y, z)"""
    p0 = np.clip(psi - d, 0.0, 1.0); p1 = np.clip(psi + d, 0.0, 1.0); e_psi = _unit(_at(X, rho, p1) - _at(X, rho, p0))
    o = _at(X, rho + d, psi) - _at(X, rho - d, psi); e_out = _unit(o - (o * e_psi).sum(-1, keepdims=True) * e_psi)
    return _at(X, rho, psi), e_psi, e_out, np.cross(e_psi, e_out)


def _own(So, qi, P):
    """the places P by quarter qi's own angles -> (rho: how far out, 1 on the edge's polygon; lam: how far round the
    quarter, 0 at the spine's end, 1 at the 90 bulb's root; whether the place lies in the quarter's part of the plate)"""
    end, side = So['secs'][qi]; M = So['M']; p = So['poly'][qi]; eR = So['R'][side] - M
    sg = np.sign(np.angle((So['E'][end] - M) / eR)); g = np.angle((np.asarray(P, complex) - M) / eR) * sg
    gk = np.angle((p - M) / eR) * sg; gk[-1] = 0.0; lk = np.arange(len(p)) / float(len(p) - 1); o = np.argsort(gk)
    gs = np.maximum.accumulate(gk[o]); lam = np.interp(g, gs, lk[o]); far = np.interp(g, gs, np.abs(p - M)[o])
    return np.abs(np.asarray(P, complex) - M) / np.maximum(far, 1e-12), lam, (g >= -0.02) & (g <= gs[-1])


def pieces(Sc, chain, a=1.0, turn=1.0, cells=CELLS):
    """the pieces of the line across of the chain's last body -> [{'q': the side bulb (None: the body's own fin),
    'where': where its places of space go (Scene.graft), 'tag', 'part': the fin's places, 'size', 'low'}]. Each
    quarter of the line has two halves: next to the flat 90 bulb the flat edge from that bulb to the 45 bulb (the
    quarter about the arm: low), next to the upright 90 bulb the flat edge from THAT bulb to its 45 bulb (the
    quarter about the upright). turn: how far each half has come on its quarter (1: there; 0: the first still lies
    flat, the second still stands in the upright copy). cells: side bulbs of fewer places of the grid are left out."""
    G = Sc.G; b = int(chain[-1]); So = src(G, b, Sc.way); Xs = surface(Sc, chain, a)
    if Xs is None: return []
    u = 1 if G['bodies'][b]['up'] >= 0 else -1; rows = So['kids']; nums = _rooted(G, b, So); secs = [tuple(s) for s in So['secs']]; out = []
    if '_cells' not in So: So['_cells'] = np.bincount(So['kid'][G['full']][G['inside'] & (So['kid'][G['full']] >= 0)], minlength=len(nums) + 1)
    big = So['_cells']; turn = min(1.0, max(0.0, float(turn))); M3 = np.array([So['M'].real, So['M'].imag, 0.0])
    for (jf, top), X in Xs.items():
        ju = top * u                                                        # the side whose 90 bulb stands upright at this end of the quarter
        for low in (True, False):
            # next to the flat 90 bulb the end of the spine that goes up is the far end; next to the upright one the
            # far end goes to the side that stands up (spine -> across -> up)
            qi = secs.index(((1 if top > 0 else 0), jf)) if low else secs.index(((1 if jf == u else 0), ju))
            # how large the half is set: as long along the ring as the flat edge is from the 45 bulb's root to the 90 bulb's
            pl = So['poly'][qi]; hp = pl[len(pl) // 2:]; rg = _at(X, np.ones(24), np.linspace(0.0, 0.5, 24) if low else np.linspace(0.5, 1.0, 24))
            size = float(np.clip(np.linalg.norm(np.diff(rg, axis=0), axis=1).sum() / max(float(np.abs(np.diff(hp)).sum()), 1e-9), SIZE[0], SIZE[1]))
            move = None
            if turn < 1.0:
                # on its way: about the arm from where it lies flat, about the upright from where it stands in the
                # upright copy (the line from the middle to the 90 bulb's root, as the Scene has it there)
                c0 = _at(X, 0.0, 0.0 if low else 1.0); c1 = _at(X, 1.0, 0.0 if low else 1.0); d = _unit(c1 - c0); pk = pl[(3 * len(pl)) // 4]
                s0 = _stood(Sc, chain, np.array([pk]), 0.0 if low else 1.0, a)[0]; s1 = _at(X, 1.0, 0.25 if low else 0.75)
                sg = 1.0 if np.linalg.norm(_about(c1, d, 0.5 * math.pi, s0) - s1) <= np.linalg.norm(_about(c1, d, -0.5 * math.pi, s0) - s1) else -1.0
                move = (c1, d, sg * 0.5 * math.pi, 0.0 if low else 1.0)

            def moved(P, h, lab, x1, move=move):
                """where a place is on its way (see turn): x1 where it ends; lab: the body it goes with -> (plate places, heights)"""
                if move is not None:
                    c, d, ang, t0 = move; x0 = _stood(Sc, chain, P, t0, a, labs=np.full(np.shape(P), lab, np.int64), h=h)
                    x1 = _about(c, d, turn * ang, (1.0 - turn) * x0 + turn * _about(c, d, -ang, x1))
                return x1[..., 0] + 1j * x1[..., 1], x1[..., 2]
            for i, q in enumerate(nums):
                lam = float(rows['lam'][i])
                if int(rows['quarter'][i]) != qi or lam >= 1.0 or lam < 0.5 - HALF_NEAR or (not low and lam <= 0.5 + HALF_NEAR) or big[i] < cells: continue
                psi = (1.0 - lam) if low else lam; at, e_psi, e_out, _n = _frame(X, 1.0, psi)
                e_to = -e_psi if low else e_psi                               # along the ring towards the 90 bulb this half hangs on
                tz, nz, root = complex(rows['ts'][i]), complex(rows['ns'][i]), complex(rows['at'][i]); hand = 1.0 if (np.conj(tz) * nz).imag >= 0 else -1.0
                e_h = hand * np.cross(e_to, e_out); sz = 1.0 + turn * (size - 1.0)

                def where(P, h, labs, root=root, tz=tz, nz=nz, at=at, e_to=e_to, e_out=e_out, e_h=e_h, sz=sz, moved=moved, q=int(q)):
                    rel = np.asarray(P, complex) - root; al = (rel * np.conj(tz)).real; ou = (rel * np.conj(nz)).real
                    return moved(P, h, q, at + sz * (al[..., None] * e_to + ou[..., None] * e_out + np.asarray(h, float)[..., None] * e_h))
                out.append({'q': int(q), 'where': where, 'tag': ('across', tuple(chain), jf, top, low, int(q)), 'part': None, 'size': sz, 'low': low,
                            'set': (i, root, tz, nz, at, e_to, e_out, e_h, size)})
            fm = So.setdefault('_fin', {})
            if qi not in fm:
                rho, lam, inq = _grid_own(G, So, qi); m = So['own'] & inq & (lam >= 0.5 - 0.02) & (rho >= FIN_FROM) & (rho <= FIN_FAR); fm[qi] = (m, skin._box(m))
            m, mbox = fm[qi]
            if not m.any(): continue

            def lay(P, h, labs, X=X, qi=qi, low=low, moved=moved):
                rho, lam, _in = _own(So, qi, P); lam = np.clip(lam, 0.5, 1.0); psi = (1.0 - lam) if low else lam; rho = np.clip(rho, 0.0, RHO[-1] - 0.04)
                at, e_psi, e_out, e_n = _frame(X, rho, psi)
                return moved(P, h, b, at + np.asarray(h, float)[..., None] * e_n)
            out.append({'q': None, 'where': lay, 'tag': ('across', tuple(chain), jf, top, low, 'fin'), 'part': (m, mbox), 'size': 1.0, 'low': low, 'set': (X, qi)})
    return out


def _own_back(So, qi, rho, lam):
    """_own the other way round: the plate places that lie rho far out and lam round quarter qi"""
    end, side = So['secs'][qi]; M = So['M']; p = So['poly'][qi]; eR = So['R'][side] - M; sg = np.sign(np.angle((So['E'][end] - M) / eR))
    gk = np.angle((p - M) / eR) * sg; gk[-1] = 0.0; lk = np.arange(len(p)) / float(len(p) - 1); o = np.argsort(gk); gs = np.maximum.accumulate(gk[o])
    ls = lk[o]; g = np.interp(lam, ls[::-1], gs[::-1]); far = np.interp(g, gs, np.abs(p - M)[o])
    return M + rho * far * np.exp(1j * sg * g) * eR / abs(eR)


BACK_N = (36, 40)                    # the test: a fin is looked up at this many places out along the arm and round its half quarter
BACK_NEAR = 1.5                      # ... and a point of space belongs to it no further from the nearest of them than this many of their steps


def back(Sc, b, x, h_most=None):
    """THE RULE TURNED ROUND, for the test (lie.py): the points of space x (x, y, z) that the line across of the flat
    bulb b could hold, taken back the quarter about the arm (or the upright) that set them there -> (which were
    taken back, their plate places, their heights). A point near a side bulb of the line goes back to that bulb as
    it hangs on the flat edge; a point in the fin goes back to the body's own place. Whether the point is KEPT there
    is the test's next question (part B's test at the place it came down over, or one more quarter)."""
    from scipy.spatial import cKDTree
    G = Sc.G; So = src(G, b, Sc.way); x = np.asarray(x, float); n = len(x); done = np.zeros(n, bool); P = np.zeros(n, complex); H = np.zeros(n)
    if So is None or not n: return done, P, H
    key = ('_back', int(b), Sc.way); kept = G.setdefault('_across', {})
    if key not in kept:
        pcs = pieces(Sc, (int(b),), 1.0, 1.0, cells=4); lab = So['kid'][G['full']]; ins = G['inside'] & (lab >= 0); iy, ix = np.nonzero(ins)
        z = (G['x0'] + G['step'] * ix) + 1j * (G['y0'] - G['step'] * iy); li = lab[iy, ix]; rad = np.zeros(len(So['kids']['lam']) + 1)
        np.maximum.at(rad, li, np.abs(z - So['kids']['at'][li])); ks = [Pc['set'] for Pc in pcs if Pc['q'] is not None]; K = None
        if ks:
            K = {'i': np.array([e[0] for e in ks]), 'root': np.array([e[1] for e in ks]), 'tz': np.array([e[2] for e in ks]), 'nz': np.array([e[3] for e in ks]),
                 'at': np.array([e[4] for e in ks]), 'to': np.array([e[5] for e in ks]), 'out': np.array([e[6] for e in ks]), 'h': np.array([e[7] for e in ks]),
                 'size': np.array([e[8] for e in ks])}
            K['rad'] = 1.05 * K['size'] * rad[K['i']] + 2.0 * G['step']; K['tree'] = cKDTree(K['at'])
        F = None; at_, en_, rr_, lam_, qi_ = [], [], [], [], []; step = 0.0
        for Pc in pcs:
            if Pc['q'] is not None: continue
            X, qi = Pc['set']; rr = np.linspace(FIN_FROM, FIN_FAR, BACK_N[0]); pp = np.linspace(0.0, 0.5, BACK_N[1]) if Pc['low'] else np.linspace(0.5, 1.0, BACK_N[1])
            R_, P_ = np.meshgrid(rr, pp, indexing='ij'); at, e_psi, e_out, e_n = _frame(X, R_.ravel(), P_.ravel()); g = at.reshape(BACK_N + (3,))
            step = max(step, float(np.linalg.norm(g[1:] - g[:-1], axis=-1).max()), float(np.linalg.norm(g[:, 1:] - g[:, :-1], axis=-1).max()))
            at_.append(at); en_.append(e_n); rr_.append(R_.ravel()); lam_.append((1.0 - P_.ravel()) if Pc['low'] else P_.ravel()); qi_.append(np.full(at.shape[0], qi))
        if at_: F = {'at': np.concatenate(at_), 'n': np.concatenate(en_), 'rho': np.concatenate(rr_), 'lam': np.concatenate(lam_), 'qi': np.concatenate(qi_), 'step': step}; F['tree'] = cKDTree(F['at'])
        kept[key] = (K, F)
    K, F = kept[key]
    if K is not None:
        near = min(3, len(K['i'])); dist, j = K['tree'].query(x, k=near, distance_upper_bound=float(K['rad'].max()))
        if near == 1: dist = dist[:, None]; j = j[:, None]
        for c in range(near):
            m = np.nonzero(~done & np.isfinite(dist[:, c]))[0]
            if not len(m): continue
            jj = j[m, c]; m = m[dist[m, c] <= K['rad'][jj]]; jj = j[m, c]
            if not len(m): continue
            rel = (x[m] - K['at'][jj]) / K['size'][jj][:, None]
            q = K['root'][jj] + (rel * K['to'][jj]).sum(1) * K['tz'][jj] + (rel * K['out'][jj]).sum(1) * K['nz'][jj]; hh = (rel * K['h'][jj]).sum(1)
            ok = R.look(G, G['inside'], q, False) & (So['kid'][R.look(G, G['full'], q, 0)] == K['i'][jj])
            mm = m[ok]; done[mm] = True; P[mm] = q[ok]; H[mm] = hh[ok]
    if F is not None:
        m = np.nonzero(~done)[0]
        if len(m):
            dist, j = F['tree'].query(x[m], distance_upper_bound=0.6); ok = np.isfinite(dist); m = m[ok]; j = j[ok]
            if len(m):
                v = x[m] - F['at'][j]; hh = (v * F['n'][j]).sum(1); off = np.linalg.norm(v - hh[:, None] * F['n'][j], axis=1); q = np.zeros(len(m), complex)
                for qi in np.unique(F['qi'][j]): g = F['qi'][j] == qi; q[g] = _own_back(So, int(qi), F['rho'][j][g], F['lam'][j][g])
                ok = (off <= BACK_NEAR * F['step']) & R.look(G, G['inside'], q, False) & (R.look(G, G['full'], q, 0) == b)
                mm = m[ok]; done[mm] = True; P[mm] = q[ok]; H[mm] = hh[ok]
    return done, P, H


def _grid_own(G, So, qi):
    ny, nx = G['full'].shape; X = G['x0'] + G['step'] * np.arange(nx); Y = G['y0'] - G['step'] * np.arange(ny)
    return _own(So, qi, X[None, :] + 1j * Y[:, None])


def put(Sc, chain, a=1.0, turn=1.0, fin=True, bulbs=True, halves=(True, False), cells=CELLS):
    """draws the line across of the chain's last body into the Scene (see the head) -> how many pieces. turn: see
    pieces. halves: (True,) the halves about the arm alone, (False,) those about the upright."""
    chain = tuple(int(c) for c in chain); b = chain[-1]; n = 0
    if (src(Sc.G, b, Sc.way) or {}).get('bare'): fin = False
    for Pc in pieces(Sc, chain, a, turn, cells):
        if Pc['low'] not in halves: continue
        if Pc['q'] is None:
            if fin: Sc.graft(b, None, Pc['where'], Pc['tag'], a, part=Pc['part'], phase=turn, size=FIN_MESH); n += 1
        elif bulbs: Sc.graft(b, Pc['q'], Pc['where'], Pc['tag'], a, phase=turn, size=Pc['size']); n += 1
    return n


def bulbs_of(G, way=skin.WAY, least=LEAST, depth=2):
    """the bulbs a picture of the whole fractal draws a line across on -> [chain]: every bulb of the flat fractal
    whose spine is `least` long or longer, and (depth 2) every such bulb of the upright copies of the spine's bulbs"""
    bodies = G['bodies']; flat = [(int(b),) for b in sorted(bodies, key=lambda b: -bodies[b]['long']) if bodies[b]['long'] >= least and has(G, b, way)]
    out = list(flat)
    if depth >= 2:
        for c in W.spine(G):
            fam = bodies[c]['family']
            out += [(int(c), int(q)) for q in fam.tolist() if q != c and q in bodies and bodies[q]['long'] >= least and has(G, q, way)]
    return out


def put_all(Sc, a=1.0, least=LEAST, depth=2):
    """the line across on every bulb of the picture (bulbs_of) -> the chains it was drawn on"""
    got = bulbs_of(Sc.G, Sc.way, least, depth)
    for ch in got: put(Sc, ch, a)
    return got


def ring(Sc, chain, side, top, n=31, a=1.0, rho=1.0):
    """the ring of one quarter of the line across, from the flat 90 bulb on `side` to the upright one on top (top 1)
    or underneath (-1) -> (plate places, heights), for a red line"""
    X = surface(Sc, chain, a)[(int(side), int(top))]; x = _at(X, np.full(n, float(rho)), np.linspace(0.0, 1.0, n))
    return x[:, 0] + 1j * x[:, 1], x[:, 2]
