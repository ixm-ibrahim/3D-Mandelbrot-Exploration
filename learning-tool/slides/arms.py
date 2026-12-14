# -*- coding: utf-8 -*-
"""arms.py : a bulb's arms through its partner points, for part C's slide 2 (the folder cw).

Slide 5 finds two lines of the middle bulb from the 2D formula (lines.py): its SPINE, from the root through the
middle to the end opposite, and its ARM, from one 90 bulb through the middle to the other. Both are found the same
way: a line from a point of the edge to the point v that one round of the formula takes the middle to, taken back
once round the cycle, gives two lines that meet at the middle.

Lay the bulb out as a round disc, its middle at the disc's middle, so that every angle between two lines stays what
it is (there is one such disc but for a rotation). One round of the formula is then squaring, seen from the middle
on the way in and from v on the way out: so every line slide 5 takes back is straight on the disc and goes through
its middle. The spine is a straight line through the middle, the arm another, the lines to the 45 bulbs two more.

AN ARM THROUGH TWO PARTNER POINTS (the points of the edge at the angles t and 1 - t: wish.pairs) is the straight
line between the two on that disc: the bulb's own straight line between them. For t = 1/4 it is the arm of slide 5
(check() measures how far the two are apart). On the Basilica and the Rabbit, where the formula's angles are the
disc's angles, every arm crosses the spine at a right angle. On Twisted the formula's angles are not the disc's:
there the arm of slide 5 crosses the spine at a slant, and so do the others.

The disc itself is never made. Hold the stretch of the edge between the two partners that has the root in it warm
(1) and the rest of the edge cold (0), and let the warmth settle inside the bulb. At the middle it is a: the share
of the full round that the warm stretch takes up, seen from the middle. On the disc a place on the straight line
between the partners sees the warm stretch under half a round, and there the warmth is 1 - a: so the arm is the
line of the bulb along which the warmth is 1 - a. It is walked from where it crosses the spine to either partner.
Which places of the edge lie between the partners is read from the edge's own angles (own.py).

The arms of another bulb are the middle bulb's arms taken back through the formula, by the steps that take its
partner points back (wish.pairs): the formula lays that bulb onto the middle bulb with every angle kept.

    import arms as AR
    AR.of(G, b, rows)     # {row: the arm between the two partners of that row of wish.pairs(G, b), as plate places
                          #  from the partner on the right of the bulb's line to the one on the left}; a row whose
                          #  arm is not found is not in it; None: the bulb has no partner points
    python arms.py        # check(): a round disc (arms must come out straight), and slide 5's arm on the three fractals
"""
import os, sys, math
import numpy as np
from scipy import ndimage as ndi
import base as B
import lines as L
import wish as W
import own as OW

VERSION = 'arms 1'
MOST = 400000                        # the warmth is worked out on at most this many places; a larger bulb: on every 2nd (3rd ...) place
WALK = 0.4                           # a walk along an arm goes this share of a grid place at a time
PLACES = 72                          # an arm is kept as this many places, evenly apart
END_NEAR = 10.0                      # a walk has to end within this many grid places of the partner it goes to


def _bil(a, x, y):
    """the grid a between its places: at the column x and the row y"""
    ix = min(max(int(x), 0), a.shape[1] - 2); iy = min(max(int(y), 0), a.shape[0] - 2); fx = x - ix; fy = y - iy
    return (1 - fy) * ((1 - fx) * a[iy, ix] + fx * a[iy, ix + 1]) + fy * ((1 - fx) * a[iy + 1, ix] + fx * a[iy + 1, ix + 1])


class Warmth(object):
    """a bulb as a grid of places (m: its places, ang: the angle of each place of its edge, in rounds from the root)
    with the equations of the settled warmth solved once for every stretch of the edge"""

    def __init__(self, m, ang):
        from scipy import sparse
        from scipy.sparse.linalg import splu
        self.m = m; self.edge = m & ~ndi.binary_erosion(m); self.inner = m & ~self.edge; self.ang = ang
        n = int(self.inner.sum()); num = -np.ones(m.shape, np.int64); num[self.inner] = np.arange(n); self.num = num; self.n = n
        rows = [np.arange(n)]; cols = [np.arange(n)]; vals = [np.full(n, 4.0)]; self.next = []
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            sh = np.roll(num, (-dy, -dx), axis=(0, 1)); ok = self.inner & (sh >= 0)          # the grid has a free rim, so nothing wraps round
            rows.append(num[ok]); cols.append(sh[ok]); vals.append(np.full(int(ok.sum()), -1.0))
            self.next.append((dy, dx, np.roll(self.edge, (-dy, -dx), axis=(0, 1)) & self.inner))
        self.lu = splu(sparse.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)))

    def settled(self, lo, hi):
        """the warmth when the places of the edge with an angle between lo and hi (rounds, lo < 0 < hi: the stretch
        with the root in it) are held at 1 and the rest of the edge at 0: a grid, nan outside the bulb"""
        a = (self.ang + 0.5) % 1.0 - 0.5; val = np.where(self.edge & (a > lo) & (a < hi), 1.0, 0.0); rhs = np.zeros(self.n)
        for dy, dx, eg in self.next: np.add.at(rhs, self.num[eg], np.roll(val, (-dy, -dx), axis=(0, 1))[eg])
        om = np.full(self.m.shape, np.nan); om[self.inner] = self.lu.solve(rhs); om[self.edge] = val[self.edge]; return om

    def level_line(self, om, lev, start, ends):
        """the line along which the warmth om is lev, walked from the place `start` on it (column, row) both ways until
        it leaves the bulb's inside -> its places (column, row) from the end nearer ends[0] to the one nearer ends[1],
        or None (a walk does not end near its partner)"""
        bad = ~np.isfinite(om); idx = ndi.distance_transform_edt(bad, return_distances=False, return_indices=True); f = om[idx[0], idx[1]]
        gy, gx = np.gradient(f); most = int(4.0 * (om.shape[0] + om.shape[1]) / WALK); walks = []
        for sgn in (1.0, -1.0):
            x, y = start; pts = [(x, y)]
            for _ in range(most):
                ax = _bil(gx, x, y); ay = _bil(gy, x, y); n = math.hypot(ax, ay)
                if n < 1e-14: break
                xm = x - 0.5 * WALK * sgn * ay / n; ym = y + 0.5 * WALK * sgn * ax / n; bx = _bil(gx, xm, ym); by = _bil(gy, xm, ym); n2 = math.hypot(bx, by)
                if n2 < 1e-14: bx, by, n2 = ax, ay, n
                x2 = x - WALK * sgn * by / n2; y2 = y + WALK * sgn * bx / n2
                for _again in range(2):                                    # back onto the line: straight up or down the warmth
                    cx = _bil(gx, x2, y2); cy = _bil(gy, x2, y2); q = cx * cx + cy * cy
                    if q < 1e-28: break
                    d = (_bil(f, x2, y2) - lev) / q; far = math.hypot(d * cx, d * cy)
                    if far > 0.5: d *= 0.5 / far
                    x2 -= d * cx; y2 -= d * cy
                iy = int(round(y2)); ix = int(round(x2))
                if not (0 <= iy < om.shape[0] and 0 <= ix < om.shape[1]) or not self.inner[iy, ix]: pts.append((x2, y2)); break
                x, y = x2, y2; pts.append((x, y))
            walks.append(np.array(pts))
        a, b = walks; e = np.asarray(ends, float)
        if np.hypot(*(a[-1] - e[1])) + np.hypot(*(b[-1] - e[0])) > np.hypot(*(a[-1] - e[0])) + np.hypot(*(b[-1] - e[1])): a, b = b, a
        if np.hypot(*(a[-1] - e[1])) > END_NEAR or np.hypot(*(b[-1] - e[0])) > END_NEAR: return None
        return np.concatenate([b[::-1], a[1:]])


def _even(z, m):
    """the row of places z as m places evenly apart along it, its two ends kept"""
    d = np.abs(np.diff(z)); keep = np.r_[True, d > 1e-12]; z = z[keep]; s = np.r_[0.0, np.cumsum(np.abs(np.diff(z)))]
    if len(z) < 2 or s[-1] <= 0: return np.full(m, z[0], complex)
    u = np.linspace(0.0, s[-1], m); return np.interp(u, s, z.real) + 1j * np.interp(u, s, z.imag)


def _middle(G, rows):
    """the arms of the middle bulb for the rows of its partner points -> {row: plate places from the right partner to the left}"""
    b = G['mid']; K = W.pairs(G, b); C = OW.chart(G, b); Bd = G['bodies'][b]
    if K is None or C is None: return {}
    r0, r1, c0, c1 = C['box']; w = C['w']; m = np.isfinite(w.real); step = G['step']; s = max(1, int(math.ceil(math.sqrt(m.sum() / float(MOST)))))
    ang = np.where(m, np.angle(np.where(m, w, 1.0)) / (2.0 * math.pi), 0.0)
    if s > 1:                                                              # a large bulb: every s-th place, the biggest piece of it
        m = m[::s, ::s]; ang = ang[::s, ::s]; lab, n = ndi.label(m, structure=np.ones((3, 3)))
        if n > 1: m = lab == (1 + int(np.argmax(ndi.sum(m, lab, np.arange(1, n + 1)))))
        m = np.pad(ndi.binary_fill_holes(m), 1); ang = np.pad(ang, 1)
    off = 1.0 if s > 1 else 0.0

    def cell(z): return ((np.real(z) - G['x0']) / step - c0) / s + off, ((G['y0'] - np.imag(z)) / step - r0) / s + off

    def place(p): return (G['x0'] + step * ((p[:, 0] - off) * s + c0)) + 1j * (G['y0'] - step * ((p[:, 1] - off) * s + r0))
    Wm = Warmth(m, ang); out = {}; line = Bd['line']; lx, ly = cell(line); mx, my = cell(0j)
    for i in rows:
        zr, zl = complex(K['zr'][i]), complex(K['zl'][i]); ar = float(np.angle(OW.at(C, G, np.array([zr]), near=True)[0]) / (2.0 * math.pi)); al = float(np.angle(OW.at(C, G, np.array([zl]), near=True)[0]) / (2.0 * math.pi))
        lo, hi = min(ar, al), max(ar, al)
        if not (lo < 0.0 < hi): continue                                   # the two are not on either side of the root
        om = Wm.settled(lo, hi); bad = ~np.isfinite(om); idx = ndi.distance_transform_edt(bad, return_distances=False, return_indices=True); f = om[idx[0], idx[1]]
        lev = 1.0 - _bil(f, float(mx), float(my)); v = np.array([_bil(f, float(a), float(c_)) for a, c_ in zip(lx, ly)]) - lev
        cross = np.nonzero(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]
        if not len(cross): continue
        j = int(cross[0]); u = v[j] / (v[j] - v[j + 1]); start = (float(lx[j] + u * (lx[j + 1] - lx[j])), float(ly[j] + u * (ly[j + 1] - ly[j])))
        pts = Wm.level_line(om, lev, start, (cell(zr), cell(zl)))
        if pts is None: continue
        z = place(pts); out[int(i)] = _even(np.r_[zr, z, zl], PLACES)
    return out


def _sig(G, rows): return '%s|%s|%s' % (VERSION, OW._sig(G), ','.join(str(int(r)) for r in rows))


def _kept(G, rows):
    """the middle bulb's arms for the rows, from the cache if they are there (cache\\arms_<k>.npz)"""
    rows = tuple(sorted(set(int(r) for r in rows))); kept = G.setdefault('_arms', {})
    if rows in kept: return kept[rows]
    path = os.path.join(B.CACHE, 'arms_%s.npz' % G['k']); got = None
    if os.path.isfile(path):
        try:
            Z = np.load(path, allow_pickle=False)
            if str(Z['sig']) == _sig(G, rows): got = {int(r): Z['z'][n] for n, r in enumerate(Z['rows'])}
        except Exception: got = None
    if got is None:
        got = _middle(G, rows)
        try:
            os.makedirs(B.CACHE, exist_ok=True); tmp = path[:-4] + '.%d.part.npz' % os.getpid(); rs = sorted(got)
            np.savez_compressed(tmp, sig=_sig(G, rows), rows=np.array(rs, int), z=np.array([got[r] for r in rs], complex).reshape(len(rs), PLACES)); os.replace(tmp, path)
        except Exception: pass
    kept[rows] = got; return got


def of(G, b, rows):
    """the arms of body b through the partner points of the rows of wish.pairs(G, b) -> {row: plate places from the
    partner on the right of the body's line to the one on the left}, without the rows whose arm is not found; None:
    the body has no partner points, or every point has its own c (no step of the formula leads from bulb to bulb)"""
    K = W.pairs(G, b); k = G['k']
    if K is None or L.own_c(k): return None
    last = len(K['x']) - 1; rows = [int(r) for r in rows if 0 < int(r) < last]; mid = G['mid']
    if b == mid: A = _kept(G, rows); return {r: A[r] for r in rows if r in A}
    # another bulb: the middle bulb's arms, taken back by the steps that take the partner points back (as wish.pairs does)
    A = _kept(G, sorted(set(rows) | set(last - r for r in rows))); rot = B._rot(k); c = B.F[k]['c']; step = G['step']; Bd = G['bodies'][b]

    def body_at(z):
        q = z * rot; ix = int(round((q.real - G['x0']) / step)); iy = int(round((G['y0'] - q.imag) / step))
        if not (0 <= iy < G['inside'].shape[0] and 0 <= ix < G['inside'].shape[1]) or not G['inside'][iy, ix]: return -1
        return int(G['full'][iy, ix])
    way = [complex(Bd['line'][len(Bd['line']) // 2] / rot)]
    while body_at(way[-1]) != mid:
        if len(way) > W.BACK_MOST or abs(way[-1]) > 4: return {}
        way.append(way[-1] ** 2 + c)
    back = {}
    for r, z in A.items():
        z = z / rot
        for ref in way[-2::-1]: q = np.sqrt(z - c); z = np.where(np.abs(q - ref) <= np.abs(q + ref), q, -q)
        back[r] = z * rot
    out = {}; near = 12.0 * step
    for r in rows:
        zr, zl = complex(K['zr'][r]), complex(K['zl'][r]); best = None
        for z in (back.get(r), back.get(last - r)):
            if z is None: continue
            for zz in (z, z[::-1]):
                d = abs(zz[0] - zr) + abs(zz[-1] - zl)
                if best is None or d < best[0]: best = (d, zz)
        if best is not None and best[0] < 2.0 * near: z = best[1].copy(); z[0] = zr; z[-1] = zl; out[r] = z
    return out


def check():
    """a round disc: every arm must be the straight line between its two partners. Then the three fractals: the arm
    through the two 90 bulbs must be the arm slide 5 takes back with the formula"""
    R = 260; yy, xx = np.mgrid[-R - 3:R + 4, -R - 3:R + 4]; m = xx * xx + yy * yy <= R * R; ang = np.arctan2(-yy, xx) / (2.0 * math.pi); Wm = Warmth(m, ang)
    for t in (1 / 16.0, 1 / 8.0, 3 / 16.0, 1 / 4.0, 3 / 8.0):
        om = Wm.settled(-t, t); bad = ~np.isfinite(om); idx = ndi.distance_transform_edt(bad, return_distances=False, return_indices=True); f = om[idx[0], idx[1]]
        a = _bil(f, R + 3.0, R + 3.0); x = R + 3.0 + R * math.cos(2 * math.pi * t); y0 = R + 3.0 - R * math.sin(2 * math.pi * t); y1 = R + 3.0 + R * math.sin(2 * math.pi * t)
        pts = Wm.level_line(om, 1.0 - a, (x, R + 3.0), ((x, y1), (x, y0)))
        print('disc, t = %.4f: the warm stretch is %.4f of the round from the middle (2t = %.4f); the arm lies at most %s grid places off the straight line (radius %d)'
              % (t, a, 2 * t, 'not found' if pts is None else '%.2f' % float(np.abs(pts[:, 0] - x).max()), R))
    for k in (0, 1, 3):
        G = W.geo(k); b = G['mid']; K = W.pairs(G, b); c = B.F[k]['c']; rot = B._rot(k); cyc = L.cycle(c); p = cyc['p']; v = 0j
        for _ in range(p): v = v * v + c
        raw = L.lines(k)['lines'][0]['z']; r = L.root(c, cyc); far = raw[-1] if abs(raw[0] - r) < abs(raw[-1] - r) else raw[0]
        if L.straight_in(cyc): hf = raw[len(raw) // 2:] if abs(raw[-1] - far) < abs(raw[0] - far) else raw[:len(raw) // 2 + 1][::-1]; lam = L.resample(hf[::-1], L.PTS)
        else: lam = L.resample(L.warm_way(c, far, v), L.PTS)
        two = L.round_back(c, cyc, lam)[-1]; five = np.concatenate([two[0], two[1][::-1]]) * rot; row = (len(K['x']) - 1) // 2; A = of(G, b, [row])
        if row not in A: print('%s: the arm through the 90 bulbs is not found' % B.F[k]['name']); continue
        gap = max(L.gap(five, q) for q in A[row][2:-2]); print('%s: the arm through the 90 bulbs lies at most %.4f units (%.1f grid places) off the arm of slide 5' % (B.F[k]['name'], gap, gap / G['step']))


if __name__ == '__main__': check()
