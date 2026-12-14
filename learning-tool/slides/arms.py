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

AN ARM THROUGH TWO PARTNER POINTS (the points of the edge at the angles t and 1 - t: wish.pairs) is the bulb's own
line between the two: the line from every place of which the stretch of the edge between the two with the root in it
looks as large as the rest of the edge. On the disc it is the circle through the two points that meets the disc's
edge squarely at both, and where it goes through the disc's middle it is a straight line. It meets the bulb's edge
squarely too, and it is the same line whatever place of the bulb the disc is laid out round: it belongs to the bulb
and its two points alone. For t = 1/4 it is the arm of slide 5 (check() measures how far the two are apart). On the
Basilica and the Rabbit, where the formula's angles are the disc's angles, every arm crosses the spine at a right
angle. On Twisted the formula's angles are not the disc's: there the arm of slide 5 crosses the spine at a slant,
and so do the others. (Until 'arms 3' an arm was the straight line between its two points on the disc: straight
through the middle that is the same line, elsewhere it left the edge at a slant and bent less than the bulb does.)

The disc itself is not needed for one arm. Hold the stretch of the edge between the two partners that has the root
in it warm (1) and the rest of the edge cold (0), and let the warmth settle inside the bulb. At each place the warmth
is the share of the full round under which that place sees the warm stretch: so the arm is the line of the bulb
along which the warmth is one half. It is walked from where it crosses the spine to either partner. Which places of
the edge lie between the partners is read from the edge's own angles (own.py).

The arms of another bulb are the middle bulb's arms taken back through the formula, by the steps that take its
partner points back (wish.pairs): the formula lays that bulb onto the middle bulb with every angle kept.

THE NET. The arms through the rows of partner points never cross. Lay more arms evenly between each two rows, and
together they cover the bulb: every place of a bulb lies on exactly one arm. So a place has two numbers (net):

    x      which arm it lies on: the row of wish.pairs, counted on between the rows (0 at the root, half the rows at
           the arm through the two 90 bulbs, the last row at the far end)
    lam    where on that arm: 0 where the arm crosses the spine as it is drawn, +1 at its end on the left of the
           spine, -1 at the one on the right, in between by the arm's own measure t (below), evenly from the spine
           to either end

For the net the disc IS made. How much of the edge each of its places takes up, seen from the middle, is one set
of the warmth's equations solved (their answer for a single warm place at the middle, read at the edge); added up
round the edge from the root it is the angle of each place of the edge on the disc. The places inside follow from
the edge (two more solves). A partner point lies on the disc's edge where the place of the edge nearest to it
lies; the arm of a row is the circle through its two that meets the edge squarely, and the arms between two rows
end evenly between theirs, without a corner at a row. (On Twisted the partner points are crowded very unevenly on
the disc's edge: the left points of the first rows take up most of the left half, those of the last rows almost
nothing. Between two rows there is no rule of the formula that the tool follows: the arms there are the tool's own,
laid evenly.) The arm a place lies on is found by halving, and the arms are taken back to the plate as rows of
places. An arm's own measure t goes from 0 at its end on the right to 1 at the one on the left: the share of the
edge that a place of the arm sees beyond the two places of the edge that lie halfway round from one end of the arm
to the other. It is as smooth from arm to arm as the arms are. (Until 'arms 5' a place's share was that of the
arm's LENGTH on the plate. An arm that ends where the bulb narrows to a side bulb's hanging point is longer than
its neighbours, by the bigger the side bulb the more: the shares jumped from arm to arm, and a bulb stood upright
by them came out folded over itself in thin bands.) An arm of the net ends where the bulb narrows to the point a
side bulb hangs at; of() takes it onto that point itself, eased in over its outer stretch, so that it has no corner.

Approach 3 of standing a bulb upright (wish.plan, wish.shifted) stands every arm up as one straight upright line by
these two numbers, which is what its name says: straightened. The arms of() gives are the net's own, so they come
out exactly straight; the arm walked along the warmth (_middle) is kept as the check of the net (check()).

    import arms as AR
    AR.of(G, b, rows)     # {row: the arm between the two partners of that row of wish.pairs(G, b), as plate places
                          #  from the partner on the right of the bulb's line to the one on the left}; a row whose
                          #  arm is not found is not in it; None: the bulb has no partner points.
                          #  shares=True: {row: (the places, the share lam each lies at)}
    AR.coords(G, b, P)    # (x, lam) of the plate places P of bulb b; None: the bulb has no net
    AR.places(G, b, x, lam)   # the other way round (lam beyond 1 or -1: straight on past the arm's end); None: no net
    python arms.py        # check(): a round disc (arms must be the circles that meet its edge squarely), slide 5's arm on the three fractals,
                          # and the net against the arms walked along the warmth
"""
import os, sys, math
import numpy as np
from scipy import ndimage as ndi
import base as B
import lines as L
import wish as W
import own as OW

VERSION = 'arms 9'
MOST = 400000                        # the warmth is worked out on at most this many places; a larger bulb: on every 2nd (3rd ...) place
NX, NJ, NL = 512, 256, 128           # the net: so many arms from the root to the far end; each taken back to the plate at NJ even steps of its
                                     # own measure, and kept at NL even shares lam (half of them either side of the spine)
BACK_PTS = 400000                    # the disc is taken back to the plate from about this many of the bulb's places, and all of its edge
BACK_SOFT = (2.0, 2.0)               # the arms taken back are evened out over this many arms and this many of an arm's places
ENDS_APART = 0.03                    # how much of a partner point's place on the disc's edge is its own angle's (see _make_net)
WALK = 0.4                           # a walk along an arm goes this share of a grid place at a time
PLACES = 73                          # an arm is kept as this many places: at even shares of its length either side of the spine
END_NEAR = 10.0                      # a walk has to end within this many grid places of the partner it goes to
END_EASE = 0.3                       # of(): an arm is taken onto its two partner points over this share of its length at either end
END_FAR = 0.06                       # an arm of the net ends within this share of its bulb's length of each of its two partner points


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

    def seen_from(self, x, y):
        """how much of the whole edge each place of it takes up, seen from the place (column x, row y) inside the
        bulb: a grid that adds up to 1 (0 off the edge). It is the settled warmth of that place, were it alone held
        warm among the places of the edge, for every place of the edge at once: the same equations, asked the other
        way round"""
        ix, iy = int(math.floor(x)), int(math.floor(y)); fx, fy = x - ix, y - iy; rhs = np.zeros(self.n)
        for yy, xx, wt in ((iy, ix, (1 - fy) * (1 - fx)), (iy, ix + 1, (1 - fy) * fx), (iy + 1, ix, fy * (1 - fx)), (iy + 1, ix + 1, fy * fx)):
            if self.num[yy, xx] >= 0: rhs[self.num[yy, xx]] += wt
        g = np.zeros(self.m.shape); g[self.inner] = self.lu.solve(rhs); om = np.zeros(self.m.shape)
        for dy, dx, eg in self.next: ys, xs = np.nonzero(eg); np.add.at(om, (ys + dy, xs + dx), g[ys, xs])
        return om / max(om.sum(), 1e-300)

    def spread(self, val):
        """the grid val, given on the edge, settled inside the bulb (every place the mean of its four neighbours): nan outside"""
        rhs = np.zeros(self.n)
        for dy, dx, eg in self.next: np.add.at(rhs, self.num[eg], np.roll(val, (-dy, -dx), axis=(0, 1))[eg])
        out = np.full(self.m.shape, np.nan); out[self.inner] = self.lu.solve(rhs); out[self.edge] = val[self.edge]; return out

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


def _grid(G):
    """the middle bulb as the grid its warmth settles on -> None (no partner points, no chart of its own), or (the
    bulb's places, the edge's angle at each, the grid takes every s-th place of the plate's, with a rim of `off`
    places, the chart's box)"""
    b = G['mid']; K = W.pairs(G, b); C = OW.chart(G, b, 2)                 # (way 2: the chart is the same by every way, and way 3 itself asks for the arms: wish.plan)
    if K is None or C is None: return None
    w = C['w']; m = np.isfinite(w.real); s = max(1, int(math.ceil(math.sqrt(m.sum() / float(MOST)))))
    ang = np.where(m, np.angle(np.where(m, w, 1.0)) / (2.0 * math.pi), 0.0)
    if s > 1:                                                              # a large bulb: every s-th place, the biggest piece of it
        m = m[::s, ::s]; ang = ang[::s, ::s]; lab, n = ndi.label(m, structure=np.ones((3, 3)))
        if n > 1: m = lab == (1 + int(np.argmax(ndi.sum(m, lab, np.arange(1, n + 1)))))
        m = np.pad(ndi.binary_fill_holes(m), 1); ang = np.pad(ang, 1)
    return m, ang, s, (1.0 if s > 1 else 0.0), tuple(int(a) for a in C['box'])


def _cell(G, box, s, off, z):
    """the plate places z as places of the grid of _grid: (columns, rows), not whole numbers"""
    return ((np.real(z) - G['x0']) / G['step'] - box[2]) / s + off, ((G['y0'] - np.imag(z)) / G['step'] - box[0]) / s + off


def _middle(G, rows):
    """the arms of the middle bulb for the rows of its partner points, each walked along its warmth -> {row: plate
    places from the right partner to the left}. The check of the net (check()): of() takes the net's arms"""
    b = G['mid']; K = W.pairs(G, b); C = OW.chart(G, b, 2); Bd = G['bodies'][b]; g = _grid(G)
    if g is None: return {}
    m, ang, s, off, box = g; r0, r1, c0, c1 = box; step = G['step']

    def cell(z): return _cell(G, box, s, off, z)

    def place(p): return (G['x0'] + step * ((p[:, 0] - off) * s + c0)) + 1j * (G['y0'] - step * ((p[:, 1] - off) * s + r0))
    Wm = Warmth(m, ang); out = {}; line = Bd['line']; lx, ly = cell(line); mx, my = cell(0j)
    for i in rows:
        zr, zl = complex(K['zr'][i]), complex(K['zl'][i]); ar = float(np.angle(OW.at(C, G, np.array([zr]), near=True)[0]) / (2.0 * math.pi)); al = float(np.angle(OW.at(C, G, np.array([zl]), near=True)[0]) / (2.0 * math.pi))
        lo, hi = min(ar, al), max(ar, al)
        if not (lo < 0.0 < hi): continue                                   # the two are not on either side of the root
        om = Wm.settled(lo, hi); bad = ~np.isfinite(om); idx = ndi.distance_transform_edt(bad, return_distances=False, return_indices=True); f = om[idx[0], idx[1]]
        lev = 0.5; v = np.array([_bil(f, float(a), float(c_)) for a, c_ in zip(lx, ly)]) - lev
        cross = np.nonzero(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]
        if not len(cross): continue
        j = int(cross[0]); u = v[j] / (v[j] - v[j + 1]); start = (float(lx[j] + u * (lx[j + 1] - lx[j])), float(ly[j] + u * (ly[j + 1] - ly[j])))
        pts = Wm.level_line(om, lev, start, (cell(zr), cell(zl)))
        if pts is None: continue
        z = place(pts); out[int(i)] = _even(np.r_[zr, z, zl], PLACES)
    return out


def _sig(G): return '%s|%s|%d|%d|%d|%d|%d' % (VERSION, OW._sig(G), NX, NJ, NL, MOST, W.PAIRS_ENDS)


def _make_net(G):
    """the net of the middle bulb, worked out -> None, or {'box', 's', 'off' (the grid: _grid), 'X', 'LAM' (the two
    numbers of every place of the grid; nan: not a place of the bulb), 'Z' (the arms as plate places: NX + 1 arms
    from the root to the far end, each at NL + 1 even shares of its length from lam -1 to +1), 'last' (the last row)}"""
    from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator, PchipInterpolator
    g = _grid(G)
    if g is None: return None
    m, ang, s, off, box = g; b = G['mid']; Bd = G['bodies'][b]; K = W.pairs(G, b); step = G['step']; Wm = Warmth(m, ang); last = len(K['x']) - 1
    # the edge on the disc: how much of it each of its places takes up seen from the middle, added up round the edge from the root
    mx, my = _cell(G, box, s, off, 0j); om = Wm.seen_from(float(mx), float(my)); ey, ex = np.nonzero(Wm.edge & (om > 0))
    te = ang[ey, ex] % 1.0; o = np.argsort(te, kind='stable'); te = te[o]; we = om[ey, ex][o]; tt = np.r_[0.0, te, 1.0]; aa = 2.0 * math.pi * np.r_[0.0, np.cumsum(we) - 0.5 * we, 1.0]
    al = np.interp(ang % 1.0, tt, aa)
    # the places inside follow from the edge
    zeta = Wm.spread(np.where(Wm.edge, np.cos(al), 0.0)) + 1j * Wm.spread(np.where(Wm.edge, np.sin(al), 0.0))
    # where the partner points lie on the disc's edge: each as the place of the edge nearest to it. Two rows whose points lie
    # closer together than two places of the grid would get one arm between them: so a little (ENDS_APART) of each point's
    # place is where its own angle round the edge puts it (the row r of `last` rows lies at r / (2 last) of the round on
    # one side and as far back on the other), which is never the same for two rows. The rows of partner points in between
    # are laid evenly between them (no corner at a row), so that the arms lie side by side without a jump
    gy, gx = np.nonzero(Wm.edge); ea = al[gy, gx]; rows = np.asarray(K['X'], float); rr = rows / (2.0 * last)      # (the rows nearer the two ends among them: wish._edge_ends)

    def on_disc(z):
        cx, cy = _cell(G, box, s, off, z); return float(ea[int(np.argmin((gx - cx) ** 2 + (gy - cy) ** 2))])
    far = on_disc(Bd['line'][-1]); aL = np.array([0.0] + [on_disc(z) for z in K['ZL'][1:-1]] + [far]); aR = np.array([2.0 * math.pi] + [on_disc(z) for z in K['ZR'][1:-1]] + [far])
    cL = np.interp(rr, tt, aa); cR = np.interp(1.0 - rr, tt, aa)
    if np.abs(aL - cL)[1:-1].sum() <= np.abs(aL - (2.0 * math.pi - cR))[1:-1].sum():      # (the points on the left are the ones at the small angles)
        aL = (1.0 - ENDS_APART) * np.maximum.accumulate(np.clip(aL, 0.0, far)) + ENDS_APART * np.clip(cL, 0.0, far)
        aR = 2.0 * math.pi - ((1.0 - ENDS_APART) * np.maximum.accumulate(np.clip(2.0 * math.pi - aR, 0.0, 2.0 * math.pi - far)) + ENDS_APART * np.clip(2.0 * math.pi - cR, 0.0, 2.0 * math.pi - far))
        aL[0] = 0.0; aR[0] = 2.0 * math.pi; aL[-1] = aR[-1] = far
    aL = np.maximum.accumulate(np.clip(aL, 0.0, far)); fr = 2.0 * math.pi - far; aR = np.maximum.accumulate(np.clip(2.0 * math.pi - aR, 0.0, fr))     # (on the right: counted the other way round)
    xt = W.net_numbers(last, 16 * NX + 1); aLt = PchipInterpolator(rows, aL)(xt); aRt = 2.0 * math.pi - PchipInterpolator(rows, aR)(xt)

    def ends(x):                                                           # the two ends of the arm x on the disc's edge: on the right, on the left
        return np.exp(1j * np.interp(x, xt, aRt)), np.exp(1j * np.interp(x, xt, aLt))

    def seen(x, z):
        """the places z of the disc against the arm x: u is real on the disc's edge (positive on the stretch with the
        root in it, negative on the rest) and the arm is where its real part is nothing; its size goes from 0 at the
        arm's end on the right to endless at the one on the left -> (u, is the arm a line at all)"""
        R, Lf = ends(x); m = np.exp(0.5j * (np.interp(x, xt, aRt) - 2.0 * math.pi + np.interp(x, xt, aLt))); ok = np.abs(R - Lf) > 1e-9
        g = (z - R) / np.where(np.abs(z - Lf) > 1e-14, z - Lf, 1e-14); gm = (m - R) / np.where(np.abs(m - Lf) > 1e-14, m - Lf, 1e-14)
        return g / np.where(np.abs(gm) > 1e-14, gm, 1e-14), ok

    def on_arm(x, t):
        """the arm x at the share t of its way from its end on the right (0) to the one on the left (1): the places from
        which the stretch of the edge with the root in it looks as large as the rest (a circle that meets the disc's
        edge squarely at both ends)"""
        R, Lf = ends(x); m = np.exp(0.5j * (np.interp(x, xt, aRt) - 2.0 * math.pi + np.interp(x, xt, aLt))); ok = np.abs(R - Lf) > 1e-9
        gm = (m - R) / np.where(np.abs(m - Lf) > 1e-14, m - Lf, 1e-14); u0 = (R / Lf) / np.where(np.abs(gm) > 1e-14, gm, 1e-14)     # the disc's middle
        rho = np.tan(0.5 * math.pi * np.clip(t, 0.0, 1.0 - 1e-9)); g = 1j * np.where(u0.imag >= 0, 1.0, -1.0) * rho * gm
        return np.where(ok & (t < 1.0 - 1e-9), (R - g * Lf) / (1.0 - g), np.where(t >= 1.0 - 1e-9, Lf, R))
    # which arm a place lies on: found by halving (the arms lie in the order of their numbers), and where on it
    z = zeta[m]; lo = np.zeros(len(z)); hi = np.full(len(z), float(last))
    for _ in range(34):
        md = 0.5 * (lo + hi); u, ok = seen(md, z); left = (u.real < 0) | (~ok & (md < 0.5 * last)); lo = np.where(left, md, lo); hi = np.where(left, hi, md)
    x = 0.5 * (lo + hi); u, ok = seen(x, z); tau = np.clip(np.arctan(np.abs(u)) / (0.5 * math.pi), 0.0, 1.0)
    # the arms taken back to the plate, as rows of places
    ys, xs = np.nonzero(m); keep = max(1, int(math.sqrt(len(ys) / float(BACK_PTS)))); pick = (((ys % keep) == 0) & ((xs % keep) == 0)) | Wm.edge[ys, xs]
    zz = (G['x0'] + step * ((xs - off) * s + box[2])) + 1j * (G['y0'] - step * ((ys - off) * s + box[0]))
    pts = np.stack([z.real[pick], z.imag[pick]], -1); vals = np.stack([zz.real[pick], zz.imag[pick]], -1); lin = LinearNDInterpolator(pts, vals); near = NearestNDInterpolator(pts, vals)
    xi = W.net_numbers(last, NX + 1); NA = len(xi) - 1; tj = np.arange(NJ + 1) / float(NJ); q = on_arm(xi[:, None], tj[None, :] + 0.0 * xi[:, None]); qq = np.stack([q.real.ravel(), q.imag.ravel()], -1)
    val = lin(qq); miss = ~np.isfinite(val[:, 0])
    if miss.any(): val[miss] = near(qq[miss])
    Zt = (val[:, 0] + 1j * val[:, 1]).reshape(q.shape)
    # (taken back from place to place of the grid, a row of an arm's places is a little jagged, each arm in its own way: its
    #  length would come out a little longer than its neighbours', and a place's share of it a little off. Evened out from arm
    #  to arm and along, the ends kept)
    e0, e1 = Zt[:, 0].copy(), Zt[:, -1].copy(); Zt = ndi.gaussian_filter(Zt.real, BACK_SOFT, mode='nearest') + 1j * ndi.gaussian_filter(Zt.imag, BACK_SOFT, mode='nearest')
    wj = np.clip(np.minimum(tj, 1.0 - tj) * NJ / (3.0 * BACK_SOFT[1]), 0.0, 1.0)[None, :]; pin = np.where(tj[None, :] < 0.5, e0[:, None], e1[:, None]); Zt = wj * Zt + (1.0 - wj) * ((1.0 - wj) * pin + wj * Zt)
    # where on its arm a place lies: by the arm's own measure t (seen), counted from where the arm crosses the bulb's spine as it
    # is drawn (where it does not: the disc's straight line from the root to the far end) to its two ends
    tx = np.full(NA + 1, 0.5)
    for n in range(1, NA):                                                 # (first: where it crosses the disc's line from the root to the far end)
        cr = np.nonzero(np.sign(q[n, :-1].imag) * np.sign(q[n, 1:].imag) <= 0)[0]
        if len(cr): j = int(cr[len(cr) // 2]); d = q[n, j].imag - q[n, j + 1].imag; tx[n] = (j + (q[n, j].imag / d if abs(d) > 1e-14 else 0.5)) / NJ
    tx[0] = tx[1]; tx[-1] = tx[-2]
    _s, side, _ok = W.chart(Bd, Zt)
    for n in range(1, NA):
        cr = np.nonzero((side[n, :-1] < 0) & (side[n, 1:] >= 0))[0]
        if len(cr): u = cr + side[n, cr] / (side[n, cr] - side[n, cr + 1]); tx[n] = float(u[int(np.argmin(np.abs(u / NJ - tx[n])))]) / NJ
    tx[1:-1] = ndi.gaussian_filter1d(tx[1:-1], 2.0, mode='nearest'); tx = np.clip(tx, 0.02, 0.98)

    def share(t, tx_): return np.where(t >= tx_, (t - tx_) / (1.0 - tx_), -(tx_ - t) / tx_)
    lam = np.clip(share(tau, np.interp(x, xi, tx)), -1.0, 1.0)
    X = np.full(m.shape, np.nan, np.float32); X[m] = x; LAM = np.full(m.shape, np.nan, np.float32); LAM[m] = lam
    lm = np.linspace(-1.0, 1.0, NL + 1); Z = np.zeros((NA + 1, NL + 1), complex)
    for n in range(NA + 1):
        tq = np.where(lm >= 0, tx[n] + lm * (1.0 - tx[n]), tx[n] * (1.0 + lm)); Z[n] = np.interp(tq, tj, Zt[n].real) + 1j * np.interp(tq, tj, Zt[n].imag)
    return {'box': box, 's': int(s), 'off': float(off), 'X': X, 'LAM': LAM, 'Z': Z, 'xi': xi, 'last': int(last)}


def net(G):
    """the net of the middle bulb (see the head) -> None (no partner points, or every point has its own c: no step of
    the formula leads from bulb to bulb), or as _make_net gives it; kept, also in cache\\net_<k>.npz"""
    if '_net' in G: return G['_net']
    G['_net'] = None
    if L.own_c(G['k']) or W.pairs(G, G['mid']) is None: return None
    path = os.path.join(B.CACHE, 'net_%s.npz' % G['k']); N = None
    if os.path.isfile(path):
        try:
            F = np.load(path, allow_pickle=False)
            if str(F['sig']) == _sig(G): N = {'box': tuple(int(a) for a in F['box']), 's': int(F['s']), 'off': float(F['off']), 'X': F['X'], 'LAM': F['LAM'], 'Z': F['Z'], 'xi': F['xi'], 'last': int(F['last'])}
        except Exception: N = None
    if N is None:
        G['_net_busy'] = True
        try: N = _make_net(G)
        finally: G['_net_busy'] = False
        if N is not None:
            try:
                os.makedirs(B.CACHE, exist_ok=True); tmp = path[:-4] + '.%d.part.npz' % os.getpid()
                np.savez_compressed(tmp, sig=_sig(G), box=np.array(N['box']), s=np.array(N['s']), off=np.array(N['off']), X=N['X'], LAM=N['LAM'], Z=N['Z'], xi=N['xi'], last=np.array(N['last'])); os.replace(tmp, path)
            except Exception: pass
    G['_net'] = N; return N


def _steps(G, b):
    """how the formula lays bulb b onto the middle bulb -> None (it does not, within wish.BACK_MOST steps, or the bulb
    has no partner points), or (the places a place inside the bulb goes through on its way, the last of them in the
    middle bulb; does the bulb's count of rows run the other way round than the middle bulb's; is its left the
    middle bulb's right)"""
    Bd = G['bodies'][b]
    if '_steps' in Bd: return Bd['_steps']
    Bd['_steps'] = None; K = W.pairs(G, b); mid = G['mid']
    if K is None: return None
    if b == mid: Bd['_steps'] = ([0j], False, False); return Bd['_steps']
    k = G['k']; rot = B._rot(k); c = B.F[k]['c']; step = G['step']; Km = W.pairs(G, mid)

    def body_at(z):
        q = z * rot; ix = int(round((q.real - G['x0']) / step)); iy = int(round((G['y0'] - q.imag) / step))
        if not (0 <= iy < G['inside'].shape[0] and 0 <= ix < G['inside'].shape[1]) or not G['inside'][iy, ix]: return -1
        return int(G['full'][iy, ix])
    way = [complex(Bd['line'][len(Bd['line']) // 2] / rot)]
    while body_at(way[-1]) != mid:
        if len(way) > W.BACK_MOST or abs(way[-1]) > 4: return None
        way.append(way[-1] ** 2 + c)
    # which of the middle bulb's partner points a partner point on the bulb's left, a quarter of the rows in, goes to
    last = len(K['x']) - 1; r = max(1, last // 4); z = complex(K['zl'][r]) / rot
    for _ in range(len(way) - 1): z = z * z + c
    z = z * rot; cand = ((abs(z - Km['zl'][r]), False, False), (abs(z - Km['zr'][r]), False, True), (abs(z - Km['zl'][last - r]), True, False), (abs(z - Km['zr'][last - r]), True, True))
    d, rev, swap = min(cand); Bd['_steps'] = (way, rev, swap); return Bd['_steps']


def _filled(N):
    """the net's two grids with every place that is not the bulb's own given the numbers of the bulb's nearest place"""
    if '_f' not in N:
        bad = ~np.isfinite(N['X']); idx = ndi.distance_transform_edt(bad, return_distances=False, return_indices=True)
        N['_f'] = (N['X'][idx[0], idx[1]].astype(float), N['LAM'][idx[0], idx[1]].astype(float))
    return N['_f']


def coords(G, b, P):
    """the plate places P of bulb b by the net -> (x, lam) (see the head; between the places of the grid from the four
    places round P, a place that is not the bulb's own as the bulb's nearest place), or None: the bulb has no net"""
    N = net(G); st = _steps(G, b) if N is not None else None
    if st is None: return None
    way, rev, swap = st; P = np.asarray(P, complex)
    if len(way) > 1:
        k = G['k']; rot = B._rot(k); c = B.F[k]['c']; z = P / rot
        for _ in range(len(way) - 1): z = z * z + c
        P = z * rot
    X, LAM = _filled(N); fx, fy = _cell(G, N['box'], N['s'], N['off'], P)
    fx = np.clip(np.nan_to_num(fx), 0.0, X.shape[1] - 1.000001); fy = np.clip(np.nan_to_num(fy), 0.0, X.shape[0] - 1.000001); ix = fx.astype(np.int64); iy = fy.astype(np.int64); ax = fx - ix; ay = fy - iy

    def bil(a): return (1 - ay) * ((1 - ax) * a[iy, ix] + ax * a[iy, ix + 1]) + ay * ((1 - ax) * a[iy + 1, ix] + ax * a[iy + 1, ix + 1])
    x = bil(X); lam = bil(LAM)
    return (N['last'] - x) if rev else x, -lam if swap else lam


def places(G, b, x, lam):
    """the other way round: the plate places of bulb b on the arm x at lam (arrays); lam beyond +1 or -1: straight
    on past the arm's end, as far again as lam is beyond. None: the bulb has no net"""
    N = net(G); st = _steps(G, b) if N is not None else None
    if st is None: return None
    way, rev, swap = st; x = np.asarray(x, float); lam = np.asarray(lam, float); x, lam = np.broadcast_arrays(x, lam)
    if rev: x = N['last'] - x
    if swap: lam = -lam
    Z = N['Z']; xi = N['xi']; fi = np.clip(np.interp(x, xi, np.arange(len(xi), dtype=float)), 0.0, len(xi) - 1.0 - 1e-9); i = fi.astype(np.int64); a = fi - i; lc = np.clip(lam, -1.0, 1.0)
    fj = np.clip((lc + 1.0) * 0.5 * NL, 0.0, NL - 1e-9); j = fj.astype(np.int64); c_ = fj - j
    out = (1 - a) * ((1 - c_) * Z[i, j] + c_ * Z[i, j + 1]) + a * ((1 - c_) * Z[i + 1, j] + c_ * Z[i + 1, j + 1])
    far = np.abs(lam) > 1.0
    if far.any():
        back = NL // 8; je = np.where(lam > 0, NL, 0); jb = np.where(lam > 0, NL - back, back); e = (1 - a) * Z[i, je] + a * Z[i + 1, je]; e0 = (1 - a) * Z[i, jb] + a * Z[i + 1, jb]
        out = np.where(far, e + (np.abs(lam) - 1.0) * (e - e0) * (0.5 * NL / float(back)), out)
    if len(way) > 1:                                                       # back through the formula, each time into the bulb the way goes through
        k = G['k']; rot = B._rot(k); c = B.F[k]['c']; z = out / rot
        for ref in way[-2::-1]: q = np.sqrt(z - c); z = np.where(np.abs(q - ref) <= np.abs(q + ref), q, -q)
        out = z * rot
    return out


def of(G, b, rows, shares=False):
    """the arms of body b through the partner points of the rows of wish.pairs(G, b) -> {row: plate places from the
    partner on the right of the body's line to the one on the left}: the net's arms, with the partner points
    themselves as their ends. shares: {row: (the places, the share lam of the arm's length each lies at: -1 to 1)}.
    None: the body has no partner points or no net (every point has its own c, or the formula does not lay the body
    onto the middle bulb)"""
    K = W.pairs(G, b)
    if K is None or net(G) is None or _steps(G, b) is None: return None
    # (the net's arm ends where the bulb narrows to the point a side bulb hangs at: the bigger that bulb, the longer the narrow
    #  stretch left to its hanging point. The arm is taken onto the point itself, eased in over its outer stretch, so that it has
    #  no corner. An end farther from its partner than END_FAR: not this arm)
    last = len(K['x']) - 1; out = {}; lm = np.linspace(-1.0, 1.0, PLACES); far = END_FAR * G['bodies'][b]['long'] + 6.0 * G['step']
    for r in rows:
        r = int(r)
        if not (0 < r < last): continue
        z = places(G, b, np.full(PLACES, float(r)), lm); zr, zl = complex(K['zr'][r]), complex(K['zl'][r])
        if not np.isfinite(z.real).all() or max(abs(z[0] - zr), abs(z[-1] - zl)) > far: continue
        # its places evenly apart along it (even shares lie far apart where the bulb narrows), each with its share
        fine = np.linspace(-1.0, 1.0, 8 * PLACES); zf = places(G, b, np.full(len(fine), float(r)), fine); d = np.r_[0.0, np.cumsum(np.abs(np.diff(zf)))]
        if d[-1] > 0: at = np.linspace(0.0, d[-1], PLACES); z = np.interp(at, d, zf.real) + 1j * np.interp(at, d, zf.imag); la = np.interp(at, d, fine)
        else: la = lm
        e = (np.arange(PLACES) / float(PLACES - 1)); w0 = np.clip((END_EASE - e) / END_EASE, 0.0, 1.0); w1 = np.clip((e - (1.0 - END_EASE)) / END_EASE, 0.0, 1.0)
        w0 = w0 * w0 * (3.0 - 2.0 * w0); w1 = w1 * w1 * (3.0 - 2.0 * w1)        # (eased over the arm's outer stretch)
        z = z + w0 * (zr - z[0]) + w1 * (zl - z[-1]); z[0] = zr; z[-1] = zl; out[r] = (z, la) if shares else z
    return out


def check():
    """a round disc: every arm must be the circle through its two partners that meets the edge squarely. Then the three fractals: the
    net's arm through the two 90 bulbs must be the arm slide 5 takes back with the formula, the net's arms must be
    the arms walked along the warmth, and a place taken to its two numbers and back must be where it was"""
    R = 260; yy, xx = np.mgrid[-R - 3:R + 4, -R - 3:R + 4]; m = xx * xx + yy * yy <= R * R; ang = np.arctan2(-yy, xx) / (2.0 * math.pi); Wm = Warmth(m, ang)
    for t in (1 / 16.0, 1 / 8.0, 3 / 16.0, 1 / 4.0, 3 / 8.0):
        om = Wm.settled(-t, t); bad = ~np.isfinite(om); idx = ndi.distance_transform_edt(bad, return_distances=False, return_indices=True); f = om[idx[0], idx[1]]
        a = _bil(f, R + 3.0, R + 3.0); x = R + 3.0 + R * math.cos(2 * math.pi * t); y0 = R + 3.0 - R * math.sin(2 * math.pi * t); y1 = R + 3.0 + R * math.sin(2 * math.pi * t)
        th = 2 * math.pi * t; cs = math.cos(th); cx = R / cs if abs(cs) > 1e-9 else 0.0; rr = R * abs(math.tan(th)) if abs(cs) > 1e-9 else 0.0     # the circle that meets the edge squarely at the two
        xs = (cx - math.copysign(rr, cs)) if abs(cs) > 1e-9 else 0.0; pts = Wm.level_line(om, 0.5, (R + 3.0 + xs, R + 3.0), ((x, y1), (x, y0)))
        off = None if pts is None else (np.abs(pts[:, 0] - (R + 3.0)) if abs(cs) <= 1e-9 else np.abs(np.hypot(pts[:, 0] - (R + 3.0) - cx, pts[:, 1] - (R + 3.0)) - rr))
        print('disc, t = %.4f: the warm stretch is %.4f of the round from the middle (2t = %.4f); the arm lies at most %s grid places off the circle that meets the edge squarely (radius %d)'
              % (t, a, 2 * t, 'not found' if off is None else '%.2f' % float(off.max()), R))
    for k in (0, 1, 3):
        G = W.geo(k); b = G['mid']; K = W.pairs(G, b); c = B.F[k]['c']; rot = B._rot(k); cyc = L.cycle(c); p = cyc['p']; v = 0j
        for _ in range(p): v = v * v + c
        raw = L.lines(k)['lines'][0]['z']; r = L.root(c, cyc); far = raw[-1] if abs(raw[0] - r) < abs(raw[-1] - r) else raw[0]
        if L.straight_in(cyc): hf = raw[len(raw) // 2:] if abs(raw[-1] - far) < abs(raw[0] - far) else raw[:len(raw) // 2 + 1][::-1]; lam = L.resample(hf[::-1], L.PTS)
        else: lam = L.resample(L.warm_way(c, far, v), L.PTS)
        two = L.round_back(c, cyc, lam)[-1]; five = np.concatenate([two[0], two[1][::-1]]) * rot; row = (len(K['x']) - 1) // 2; A = of(G, b, [row])
        if row not in A: print('%s: the arm through the 90 bulbs is not found' % B.F[k]['name']); continue
        gap = max(L.gap(five, q) for q in A[row][2:-2]); print('%s: the arm through the 90 bulbs lies at most %.4f units (%.1f grid places) off the arm of slide 5' % (B.F[k]['name'], gap, gap / G['step']))
        rows = list(range(1, len(K['x']) - 1)); A = of(G, b, rows); Wk = _middle(G, rows); gaps = [max(L.gap(A[r_], q) for q in Wk[r_][3:-3]) for r_ in sorted(Wk) if r_ in A]
        print('   the net: %d arms of %d rows; %d of them also walked along the warmth, which lie at most %.4f units (%.1f grid places) off the net\'s (on average %.4f)'
              % (len(A), len(rows), len(gaps), max(gaps), max(gaps) / G['step'], float(np.mean(gaps))))
        for b2 in [b] + [q for q in W.spine(G) if q != b][:2]:
            N = net(G); Bd = G['bodies'][b2]; K2 = W.pairs(G, b2)
            if K2 is None or _steps(G, b2) is None: print('   bulb %d: no net' % b2); continue
            xx = np.random.RandomState(3).uniform(1.0, N['last'] - 1.0, 4000); ll = np.random.RandomState(4).uniform(-0.9, 0.9, 4000); P = places(G, b2, xx, ll); x2, l2 = coords(G, b2, P)
            P2 = places(G, b2, x2, l2); A2 = of(G, b2, [N['last'] // 2]); xa, la = coords(G, b2, A2[N['last'] // 2][3:-3]) if A2 else (np.zeros(1), np.zeros(1))
            print('   bulb %d (%.3f long, %d steps to the middle bulb): there and back a place is %.5f units off on average (most %.4f); along its arm through the 90 bulbs x stays within %.3f of the row, lam goes back %d times'
                  % (b2, Bd['long'], len(_steps(G, b2)[0]) - 1, float(np.abs(P2 - P).mean()), float(np.abs(P2 - P).max()), float(np.abs(xa - N['last'] // 2).max()), int((np.diff(la) < -0.01).sum())))


if __name__ == '__main__': check()
