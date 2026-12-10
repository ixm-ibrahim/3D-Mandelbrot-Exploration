# -*- coding: utf-8 -*-
"""ways_study.py : the three ways of standing a bulb upright (wish.WAYS), measured. Nothing a slide shows is made
here; the numbers are what the choice between the ways is argued from (README, "The three ways, measured").

    python ways_study.py            every fractal            python ways_study.py 3      Twisted only

For each fractal, on its longest bulbs that have partner points (wish.pairs):

  slant      how far the stretch between two partner points lies off "straight across the own line", in degrees,
             and how far the middle of the stretch lies off the line. This is why the ways differ on Twisted only.
  apart      how far the three ways stand the same place apart (share of the bulb's length).
  For each way:
  over       partner points, upright: how far from one straight over the other at the same height (share of their
             flat distance; 0 is exact), for the middle bulb and as the median of the bulbs.
  mirror     the upright bulb with all that hangs on its sides, as cells of 2 grid steps: the cells of the half
             above that are also cells of the half below mirrored, against the cells in either (1 is a mirror image);
             the same against the half below after a half rotation (above <-> below, one end <-> the other).
  stretch    neighbouring places of the bulb itself: how far apart they are upright against flat (1 is unchanged),
             and the share of neighbours outside 0.67 .. 1.5.
  joint      a side bulb against the edge it hangs on, upright: how far apart the hanging point is as a place of
             the side bulb and as a place of the edge (grid steps).
  two        cells of the upright surface in which two pieces stand on each other (share).
  carried    two places of a bulb that stand one straight over the other are both taken one step on by the 2D
             formula and stood upright in the bulb they land in: how far from one straight over the other they
             stand there (share of the sum of their heights; 0: the formula carries "one over the other" along).
  rule       slide 7's rule run in this way (a point lies down round the own line of the bulb under it, as the way
             stood it up, then part B's rule decides; once): the share of the places inside the pieces placed by
             hand that it keeps, and of the places just outside their piece that it leaves out (lie.against's
             numbers, for each way).

once(), kept() and against() are lie.py's _once, kept and against with the way's own standing turned round: what
slides 5 to 7 need when they are to follow another way than way 1.
"""
import os, sys, math, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import wish as W
import rules as R
import lie as LI

TOP = 30                             # the longest bulbs with partner points that are measured
CELL = 2.0                           # the cells of "mirror", in grid steps


def _big(G, top=TOP): return [b for b in sorted(G['bodies'], key=lambda b: -G['bodies'][b]['long']) if W.pairs(G, b) is not None][:top]


def _places(G, mask): ys, xs = np.nonzero(mask); return (G['x0'] + xs * G['step']) + 1j * (G['y0'] - ys * G['step']), ys, xs


def _along(Bd, q):
    """how far along the drawn line the plate places q stand, and how long that line is"""
    if 'shown' in Bd: Bs, xs, ys = W._shown(Bd); return W.chart(Bs, q)[0], Bs['long']
    return W.chart(Bd, q)[0], Bd['long']


def slant(k):
    G = W.geo(k); rows = []
    for b in _big(G, 400):
        Bd = G['bodies'][b]; K = W.pairs(G, b); zl, zr = K['zl'][1:-1], K['zr'][1:-1]; ch = zl - zr; M = 0.5 * (zl + zr); r = np.abs(ch) / 2
        sM, oM, _ = W.chart(Bd, M); Lz, n = W.on_line(Bd, sM); beta = np.degrees(np.angle(ch / np.abs(ch) / n))
        rows.append((b, float(np.median(np.abs(beta))), float(np.max(np.abs(beta))), float(np.mean(np.abs(oM)) / max(np.mean(r), 1e-9))))
    rows = np.array(rows); mid = rows[rows[:, 0] == G['mid']]
    return {'bulbs': len(rows), 'middle': tuple(mid[0][1:]) if len(mid) else None, 'median': float(np.median(rows[:, 1])), 'most': float(np.median(rows[:, 2])), 'off': float(np.median(rows[:, 3]))}


def apart(k, top=40):
    G = W.geo(k); v = W.View(k); big = sorted(G['bodies'], key=lambda b: -G['bodies'][b]['long'])[:top]; res = {}; out = {2: [], 3: []}
    for way in W.WAYS:
        W.WAY = way; Sc = W.Scene(k, v)
        for b in big:
            P, ys, xs = _places(G, G['inside'] & G['bodies'][b]['member'][G['full']]); res[(way, b)] = Sc.stand((b,), (1.0,), 0.0, P, G['full'][ys, xs], 0.0)
    for b in big:
        for w in (2, 3):
            d = np.sqrt(np.abs(res[(w, b)][0] - res[(1, b)][0]) ** 2 + (res[(w, b)][1] - res[(1, b)][1]) ** 2) / G['bodies'][b]['long']; out[w].append((np.mean(d), np.max(d)))
    W.WAY = 1
    return {w: (float(np.median([a for a, m in out[w]])), float(np.max([m for a, m in out[w]]))) for w in (2, 3)}


def shape(k, way):
    """over, mirror, stretch, joint, two for one way"""
    W.WAY = way; G = W.geo(k); v = W.View(k); Sc = W.Scene(k, v); step = G['step']; c = CELL * step; W.WAY = 1
    A = []; mir = []; half = []; C = []; Cbad = []; J = []; E = []
    def iou(a, b): a = set(a.tolist()); b = set(b.tolist()); return len(a & b) / max(1, len(a | b))
    for b in _big(G):
        Bd = G['bodies'][b]; K = W.pairs(G, b); one = (b,); t1 = (1.0,)
        zl, zr = K['zl'][1:-1], K['zr'][1:-1]; lab = np.full(len(zl), b); r = np.abs(zl - zr) / 2
        ql, hl = Sc.stand(one, t1, 0.0, zl, lab, 0.0); qr, hr = Sc.stand(one, t1, 0.0, zr, lab, 0.0)
        A.append(float(np.mean(np.sqrt(np.abs(ql - qr) ** 2 + (hl + hr) ** 2) / (2 * r))))
        for q, at, kind in Bd['kids']:
            if kind != 'side' or q not in G['bodies']: continue
            P = np.array([at]); p, h = Sc.stand(one, t1, 0.0, P, np.full(1, q), 0.0); pj, hj = Sc.stand(one, t1, 0.0, P, np.full(1, b), 0.0)
            J.append(math.hypot(abs(pj[0] - p[0]), hj[0] - h[0]) / step)
        P, ys, xs = _places(G, G['inside'] & (G['full'] == b))
        if len(ys) > 400:
            s0, b0, s1, b1 = Sc.own_at(b, P); X = np.interp(s1, *W._shown(Bd)[1:]) if 'shown' in Bd else s1; U = X + 1j * b1
            idx = -np.ones(G['full'].shape, np.int64); idx[ys, xs] = np.arange(len(ys)); rat = []
            for dy, dx in ((0, 1), (1, 0)):
                ok = (ys + dy < idx.shape[0]) & (xs + dx < idx.shape[1]); j = np.full(len(ys), -1); j[ok] = idx[ys[ok] + dy, xs[ok] + dx]; m = j >= 0
                rat.append(np.abs(U[j[m]] - U[m]) / step)
            rat = np.concatenate(rat); C.append((np.percentile(rat, 5), np.median(rat), np.percentile(rat, 95))); Cbad.append(np.mean((rat > 1.5) | (rat < 0.67)))
        P, ys, xs = _places(G, G['inside'] & Bd['member'][G['full']]); labs = G['full'][ys, xs]; q, h = Sc.stand(one, t1, 0.0, P, labs, 0.0); X, Lg = _along(Bd, q)
        ix = np.round(X / c).astype(np.int64); ih = np.round(np.abs(h) / c).astype(np.int64); up = h > 0.5 * c; dn = h < -0.5 * c; ix2 = np.round((Lg - X) / c).astype(np.int64)
        mir.append(iou(ix[up] * 100003 + ih[up], ix[dn] * 100003 + ih[dn])); half.append(iou(ix[up] * 100003 + ih[up], ix2[dn] * 100003 + ih[dn]))
        piece = np.where(Bd['rigid'][labs], 1 + np.unique(Bd['fl'][labs], return_inverse=True)[1], 0)
        cell = np.round(X / step).astype(np.int64) * 100003 + np.round(h / step).astype(np.int64); o = np.lexsort((piece, cell)); cs, ps = cell[o], piece[o]
        first = np.nonzero(np.r_[True, cs[1:] != cs[:-1]])[0]; E.append(float(np.mean(np.maximum.reduceat(ps, first) != np.minimum.reduceat(ps, first))))
    C = np.array(C)
    return {'over': (A[0], float(np.median(A))), 'mirror': (mir[0], float(np.median(mir))), 'half': (half[0], float(np.median(half))),
            'stretch': (float(np.median(C[:, 0])), float(np.median(C[:, 1])), float(np.median(C[:, 2])), float(np.median(Cbad))),
            'joint': (float(np.median(J)), float(np.max(J))) if J else (float('nan'),) * 2, 'two': (float(np.median(E)), float(np.max(E)))}


def carried(k, way):
    W.WAY = way; G = W.geo(k); v = W.View(k); Sc = W.Scene(k, v); W.WAY = 1; step = G['step']; rot = B._rot(k); c = B.F[k]['c']; rng = np.random.default_rng(5); out = []
    for b in _big(G):
        Bd = G['bodies'][b]; P, ys, xs = _places(G, G['inside'] & (G['full'] == b) & (G['far'] > 2 * step))
        if len(P) < 200: continue
        P = P[rng.choice(len(P), size=min(len(P), 600), replace=False)]
        s0, b0, s1, b1 = Sc.own_at(b, P); keep = (np.abs(b0) > 4 * step) & (s0 > 0.1 * Bd['long']) & (s0 < 0.9 * Bd['long']); P, s1, b1 = P[keep], s1[keep], b1[keep]
        t0, a0 = Sc.flat_of(b, s1, -b1); Lz, n = W.on_line(Bd, t0); Q = Lz + a0 * n          # the place that stands straight under (or over) each
        ok = R.look(G, G['inside'], Q, False) & (R.look(G, G['full'], Q, 0) == b); P, Q = P[ok], Q[ok]
        if len(P) < 30: continue
        fP = ((P / rot) ** 2 + c) * rot; fQ = ((Q / rot) ** 2 + c) * rot; lp = R.look(G, G['full'], fP, 0); lq = R.look(G, G['full'], fQ, 0)
        for b2 in np.unique(lp):
            m = (lp == b2) & (lq == b2)
            if b2 == 0 or int(b2) not in G['bodies'] or m.sum() < 20: continue
            sa, ba, s1a, b1a = Sc.own_at(int(b2), fP[m]); sb, bb, s1b, b1b = Sc.own_at(int(b2), fQ[m])
            out.append(np.sqrt((s1a - s1b) ** 2 + (b1a + b1b) ** 2) / (np.abs(b1a) + np.abs(b1b) + 1e-12))
    d = np.concatenate(out) if out else np.array([np.nan]); return float(np.median(d)), float(np.percentile(d, 90))


# ------------------------------------------------------------------------------------------ slide 7's rule, in each way
def once(G, Sc, b, p, h):
    """the points (plate places p, heights h) over body b's reach, laid down once in the scene's way where the rule
    allows it: lie._once, with the way's standing (wish.plan) turned round -> (did it lie down, the new places, the
    new heights). A place of the bulb itself: Scene.flat_of. What hangs on a side: each side bulb with all that hangs
    on it as one piece, back the way Scene._carried took it."""
    Bd = G['bodies'][b]; Pl = W.plan(G, b, Sc.way); u = Bd['up']
    if Pl is None: return LI._once(G, Bd, p, h)
    if 'shown' in Bd: Bs, xs, ys = W._shown(Bd); s1, a, ok = W.chart(Bs, p); s1 = np.interp(s1, ys, xs)
    else: s1, a, ok = W.chart(Bd, p)
    want = ok & (s1 >= 0.0) & (s1 <= Bd['long']) & R.look(G, G['inside'], p, False)
    q = p.copy(); t = h.copy(); done = np.zeros(len(p), bool)
    if not want.any(): return done, q, t
    i = np.nonzero(want)[0]; s0, b0 = Sc.flat_of(b, s1[i], u * h[i]); Lz, n = W.on_line(Bd, s0); q0 = Lz + b0 * n
    lab = R.look(G, G['full'], q0, 0); own = R.look(G, G['inside'], q0, False) & Bd['member'][lab] & ~Bd['rigid'][lab]
    j = i[own]; q[j] = q0[own]; t[j] = -u * a[j]; done[j] = True; rest = i[~own]
    if len(rest):
        C = Pl['C']; DL = Pl['DL']; F = Pl['F']; AD = Pl['AD']; pr = p[rest]; hr = h[rest]; left = np.ones(len(rest), bool)
        for c, at, kind in Bd['kids']:
            if kind != 'side' or not left.any(): continue
            m = np.nonzero(left)[0]; rel = pr[m] - F[c]; v = (rel * np.conj(AD[c])).real; th = -u * (rel * np.conj(1j * AD[c])).real; off = u * hr[m]
            q1 = C[c] + v * (-1j * DL[c]) + off * DL[c]; lab1 = R.look(G, G['full'], q1, 0)
            good = R.look(G, G['inside'], q1, False) & Bd['rigid'][lab1] & (np.abs(C[lab1] - C[c]) < 1e-9) & (np.abs(F[lab1] - F[c]) < 1e-9)
            if good.any(): mm = m[good]; jj = rest[mm]; q[jj] = q1[good]; t[jj] = th[good]; done[jj] = True; left[mm] = False
    return done, q, t


def kept(G, Sc, p, h, most=LI.MOST):
    """lie.kept, lying down in the scene's way"""
    own = LI.owner(G['k']); p = np.array(p, complex).ravel(); h = np.array(h, float).ravel() + 0.0
    yes = np.zeros(len(p), bool); times = np.zeros(len(p), np.int64); last = np.zeros(len(p), np.int64); live = np.arange(len(p))
    for r in range(most + 1):
        if not len(live): break
        ok = LI.passes(G, p[live], h[live]); yes[live[ok]] = True; live = live[~ok]
        if r == most or not len(live): break
        lab = own[R.look(G, G['full'], p[live], 0)]; nxt = []
        for b in np.unique(lab):
            if b == 0: continue
            m = live[lab == b]; m = m[last[m] != b]
            if not len(m): continue
            done, q, t = once(G, Sc, int(b), p[m], h[m])
            if done.any(): mm = m[done]; p[mm] = q[done]; h[mm] = t[done]; times[mm] += 1; last[mm] = b; nxt.append(mm)
        live = np.concatenate(nxt) if nxt else np.zeros(0, np.int64)
    return yes, np.where(yes, times, 0)


def against(k, way, rounds=LI.ROUNDS, most=1500, inside=0.85, outside=1.25):
    """lie.against for one way: the pieces are placed by hand in that way, and the rule lies down in that way"""
    W.WAY = way; G = W.geo(k); Sc = W.Scene(k, W.View(k)); Sc.swell_to(1.0); W.WAY = 1; step = G['step']; rng = np.random.default_rng(3); n_in = k_in = n_out = k_out = 0; pieces = 0
    for chain in [()] + list(W.chains(G, rounds)):
        mem = G['inside'] & G['bodies'][chain[-1]]['member'][G['full']] if chain else G['inside']
        ys, xs = np.nonzero(mem & (G['far'] > 3 * step))
        if not len(ys): continue
        pick = rng.choice(len(ys), size=min(len(ys), most), replace=False); ys, xs = ys[pick], xs[pick]
        P = (G['x0'] + xs * step) + 1j * (G['y0'] - ys * step); w = G['far'][ys, xs].astype(np.float64); labs = G['full'][ys, xs]; pieces += 1
        for sign in (1.0, -1.0):
            for share, isin in ((inside, True), (outside, False)):
                q, h = Sc.stand(chain, (1.0,) * len(chain), 1.0, P, labs, sign * share * w) if chain else (P, sign * share * w)
                kp, n = kept(G, Sc, q, h)
                if isin: n_in += len(kp); k_in += int(kp.sum())
                else: n_out += len(kp); k_out += int((~kp).sum())
    return {'pieces': pieces, 'places': n_in, 'in': k_in / max(1, n_in), 'out': k_out / max(1, n_out)}


if __name__ == '__main__':
    for k in [int(a) for a in sys.argv[1:] if a.isdigit()] or B.K_ALL:
        t0 = time.time(); S = slant(k); name = B.F[k]['name']
        print('%s: %d bulbs with partner points' % (name, S['bulbs']))
        if S['middle']: print('  slant    the middle bulb: median %.1f deg, most %.1f deg; the middles of the stretches lie off the own line by %.3f of half a stretch' % S['middle'])
        print('           all: median %.1f deg, most %.1f deg (medians over the bulbs); off the line by %.3f' % (S['median'], S['most'], S['off']))
        Ap = apart(k)
        for w in (2, 3): print('  apart    way %d against way 1: %.2f%% of the bulb\'s length as the mean (median of the bulbs), %.1f%% at most' % (w, 100 * Ap[w][0], 100 * Ap[w][1]))
        for way in W.WAYS:
            Z = shape(k, way); cr = carried(k, way); A = against(k, way)
            print('  way %d   over %.3f (middle bulb), %.3f (median) | mirror %.3f, %.3f | half rotation %.3f, %.3f' % ((way,) + Z['over'] + Z['mirror'] + Z['half']))
            print('          stretch 5%% %.2f, median %.2f, 95%% %.2f; outside 0.67..1.5: %.1f%% | joint median %.2f, most %.2f steps | two %.2f%%, most %.2f%%' % (
                Z['stretch'][:3] + (100 * Z['stretch'][3],) + Z['joint'] + (100 * Z['two'][0], 100 * Z['two'][1])))
            print('          carried median %.3f, 90%% %.3f | rule: of %d places inside %d pieces it keeps %.2f%%, of the places outside their piece it leaves out %.2f%%' % (
                cr + (A['places'], A['pieces'], 100 * A['in'], 100 * A['out'])))
        print('  [%.0f s]' % (time.time() - t0), flush=True)
