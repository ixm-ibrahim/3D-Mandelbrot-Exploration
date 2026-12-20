# -*- coding: utf-8 -*-
"""formula_page.py : ONE PAGE, one file, that shows formula.py's solid beside the test's, to turn round and compare.

THE THREE OF THE SLIDES. For each the formula (formula.kept) and the test (lie.kept, approach 3, with the lines
across) are run on the same grid of space round the middle bulb (it ends 1.7 from the middle along the Basilica's
spine and 1.0 for the other two, where the tool's own window ends as well: the Rabbit's ears are cut off by it).
The page holds the skin of both solids as points (a place of the grid that is kept and has a neighbour that is
not), each with the direction its skin faces and a mark where the other solid has nothing there, and draws them
lit, from any side (WebGL). It also holds the three pages through the middle bulb (formula.against's pictures) and
the numbers of formula.against and formula.against_space.

SAN MARCO (OWN). The same, from what formula_look.py keeps of its sheet: the formula's solid on the sheet's grid
(300 by 300 by 186 places) and the three pages. The tool's test does not run for it.

THE FORMULA, RAY-TRACED. For every fractal the page can also work the formula out itself, for every point of the
picture, on the graphics card (formula_rt.js, WebGL 2): no grid, so the view can be made as small as single
precision allows, about 1/2000 of the whole. For that the page holds what the formula takes from c and no more (rt):
c, L, A, q, the places of the spine, the four lines that part the middle bulb from what hangs on its ends, and
by how much the page across is opened.

A C OF YOUR OWN. Beside the four fractals stands the button Custom, with the row the slides of part C have for a
fractal of the reader's own (cslide.py's CUSTOM_ROW; the same words, box and opening c): the flat fractal of c,
small, and x and y of c = x + y i, each on a slider and as a number. The small picture follows a slider at once.
When a slider is let go or a number is entered, the page works the c out itself (formula_c.js: formula.py's
working out of the spine, the measures, the opening and the parting lines, in the browser; on a thread of its own,
so the page does not stand still) and shows it ray-traced, with its three pages through the middle bulb.

A double-click (a double tap) on the picture makes it larger about the place under it; with shift, smaller.

`--check` asks the page's formula and formula.cut for the same pages of the four fractals and of twelve c that
it gives the row, and prints how far they agree; it also sets a c in the row by hand and double-clicks.

    python slides/formula_page.py          makes site_formula/formula.html (the test's grids first: minutes, kept in cache)
    python slides/formula_page.py 1        only the Rabbit's grids (0 the Basilica, 1 the Rabbit, 3 Twisted); no page
    python slides/formula_page.py --look   and a look at the page in a headless browser (looks/formula_page*.png)
    python slides/formula_page.py --check  and the page's own formula against formula.cut, page by page
    python slides/formula_page.py --hands  and only the last part of --check: the row and the double-click, by hand
"""
import os, sys, io, json, math, time, zlib, base64, subprocess
import numpy as np
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import formula as FM
import cslide as CS

OUT = os.path.join(os.path.dirname(HERE), 'site_formula', 'formula.html')
BOX = {0: (1.70, 0.95, 0.80), 1: (1.00, 1.00, 0.80), 3: (1.00, 1.00, 0.80)}     # half the grid's size along the spine, across, up
STEP = {0: 3.40 / 254, 1: 0.0125, 3: 0.0125}                                        # no side of a grid has more than 255 places


def grids(k):
    """the test's and the formula's solid on one grid -> (test, formula, step, the direction the grid's x runs along
    in the fractal's own plane, the same on the tool's rotated plate). Kept in cache."""
    import base as B, wish as W, lie as LI
    path = os.path.join(B.CACHE, 'formula_page_%d.npz' % k); st = STEP[k]; bx, by, bh = BOX[k]
    xs = np.arange(-bx, bx + 1e-9, st); ys = np.arange(-by, by + 1e-9, st); hs = np.arange(-bh, bh + 1e-9, st)
    if os.path.isfile(path):
        Z = np.load(path)
        if float(Z['step']) == st:
            if 'rule' in Z.files and str(Z['rule']) == RULE: return Z['T'], Z['F'], st, complex(Z['frame']), complex(Z['plate'])
            T = Z['T']; fr = complex(Z['frame']); ep = complex(Z['plate']); name, c = FM.FRACTALS[k]; F = np.zeros_like(T); Y, H = np.meshgrid(ys, hs, indexing='ij')
            for i, x in enumerate(xs): zz = (x + 1j * Y) * fr; F[i] = FM.kept(c, zz.real, zz.imag, H, rounds=60)      # the test's half is kept
            np.savez_compressed(path, T=T, F=F, step=st, frame=fr, plate=ep, rule=RULE); return T, F, st, fr, ep
    G = W.geo(k); z = G['bodies'][G['mid']]['line']; d = z[-1] - z[0]; ep = d / abs(d); mid = (z[0] + z[-1]) / 2
    fr = ep / np.exp(1j * np.deg2rad(B.F[k]['angle'])); name, c = FM.FRACTALS[k]
    T = np.zeros((len(xs), len(ys), len(hs)), bool); F = np.zeros_like(T); Y, H = np.meshgrid(ys, hs, indexing='ij'); t0 = time.time()
    for i, x in enumerate(xs):
        p = mid + (x + 1j * Y) * ep; kp, _n = LI.kept(k, p.ravel(), H.ravel(), way=3, across=True); T[i] = kp.reshape(Y.shape)
        zz = (x + 1j * Y) * fr; F[i] = FM.kept(c, zz.real, zz.imag, H, rounds=60)
        if i % 32 == 0: print('   %s: row %d of %d (%.0f s)' % (name, i, len(xs), time.time() - t0), flush=True)
    np.savez_compressed(path, T=T, F=F, step=st, frame=fr, plate=ep, rule=RULE); return T, F, st, fr, ep


RULE = 'piece6'                      # the formula's rule the kept grids were made with (formula.ARM_END and the end rule of fold): another name makes the formula's grids anew
FINER = {0: 3, 1: 3, 3: 2}           # the skins are taken from a grid this many times as fine, worked out near the skin alone (Twisted: the formula's skin has five times the others' points)
BAND = 2                             # ... within this many places of the coarse grid from the coarse skin


def finer(k):
    """both solids on a grid FINER times as fine: a place near a solid's skin is asked anew, every other place takes
    the answer of the coarse place it lies in -> (test, formula, the fine step). Kept in cache: the test's in one
    file, the formula's in another that carries the formula's rule in its name."""
    import base as B, wish as W, lie as LI
    T, F, st, fr, ep = grids(k); R = FINER[k]; out = []; t0 = time.time()
    both = os.path.join(B.CACHE, 'formula_page_fine_%d_%d_%d.npz' % (k, R, BAND))             # (how the two were kept before)
    paths = (os.path.join(B.CACHE, 'formula_page_fine_T_%d_%d_%d.npz' % (k, R, BAND)), os.path.join(B.CACHE, 'formula_page_fine_F_%d_%d_%d_%s.npz' % (k, R, BAND, RULE)))
    bx, by, bh = BOX[k]; name, c = FM.FRACTALS[k]
    off = (np.arange(R) - (R - 1) / 2.0) * st / R; o = np.stack(np.meshgrid(off, off, off, indexing='ij'), -1).reshape(-1, 3)
    for V, which, path in ((T, 'test', paths[0]), (F, 'formula', paths[1])):
        if os.path.isfile(path): out.append(np.load(path)['V']); continue
        if which == 'test' and os.path.isfile(both): V3 = np.load(both)['T']; np.savez_compressed(path, V=V3); out.append(V3); continue
        if which == 'test': G = W.geo(k); z = G['bodies'][G['mid']]['line']; mid = (z[0] + z[-1]) / 2
        band = ndi.binary_dilation(V, iterations=BAND) & ~ndi.binary_erosion(V, iterations=BAND, border_value=1); ix, iy, ih = np.nonzero(band)
        V3 = np.repeat(np.repeat(np.repeat(V, R, 0), R, 1), R, 2); res = np.zeros((len(ix), R ** 3), bool)
        for a in range(0, len(ix), 12000):
            sl = slice(a, a + 12000)
            x = (-bx + ix[sl] * st)[:, None] + o[None, :, 0]; y = (-by + iy[sl] * st)[:, None] + o[None, :, 1]; h = (-bh + ih[sl] * st)[:, None] + o[None, :, 2]
            if which == 'test': kp, _n = LI.kept(k, (mid + (x + 1j * y) * ep).ravel(), h.ravel(), way=3, across=True)
            else: zz = (x + 1j * y) * fr; kp = FM.kept(c, zz.real, zz.imag, h, rounds=60)
            res[sl] = np.asarray(kp).reshape(x.shape)
        j = np.arange(R); J = np.stack(np.meshgrid(j, j, j, indexing='ij'), -1).reshape(-1, 3)
        for n in range(R ** 3): V3[ix * R + J[n, 0], iy * R + J[n, 1], ih * R + J[n, 2]] = res[:, n]
        np.savez_compressed(path, V=V3); out.append(V3); print('   %s: the %s finer near its skin, %d places asked (%.0f s)' % (name, which, res.size, time.time() - t0), flush=True)
    return out[0], out[1], st / R


def skin(V, other, near=4):
    """the skin of the solid V as points -> (how many, bytes as text): for each point its three places of the grid
    (two bytes each, the low one first), a mark (1: the other solid has nothing there or near it) and the direction
    the skin faces (three signed bytes); one row after another, packed"""
    f = ndi.gaussian_filter(V.astype(np.float32), 1.6); edge = V & ~ndi.binary_erosion(V, border_value=1); I = np.nonzero(edge); g = []
    for ax in range(3):
        lo = list(I); hi = list(I); lo[ax] = np.maximum(I[ax] - 1, 0); hi[ax] = np.minimum(I[ax] + 1, V.shape[ax] - 1); g.append(f[tuple(hi)] - f[tuple(lo)])
    g = np.stack(g, 0); g = -g / (np.sqrt((g * g).sum(0)) + 1e-9); far = ~ndi.binary_dilation(other, iterations=near)[I]
    rows = []
    for a in I: a = a.astype(np.uint16); rows += [(a & 255).astype(np.uint8), (a >> 8).astype(np.uint8)]
    rows += [far.astype(np.uint8)] + [np.round(g[j] * 127).astype(np.int8).view(np.uint8) for j in range(3)]
    return len(I[0]), base64.b64encode(zlib.compress(b''.join(r.tobytes() for r in rows), 9)).decode('ascii')


def png64(path):
    return 'data:image/png;base64,' + base64.b64encode(open(path, 'rb').read()).decode('ascii')


# San Marco: the page's key, the button's name, c as formula_look.py takes it, the sheet's title, how far the sheet's
# box reaches (None: as far as the fractal), whether the tool's test runs for c, a line about it. (Any other c is
# typed into the page, which works its lines out itself: formula_c.js.)
OWN = (
    ('sanmarco', 'San Marco', '-0.75+0j', 'San Marco', None, False,
     'c = -0.75: where the Basilica\'s bulb of the set touches the big one. Two bulbs meet at each end and the spine is straight. The tool\'s test does not run here: the path of 0 creeps to its cycle and never settles.'),
)
# what --check gives the page's row of a c of the reader's own, besides the four: the page's own working out of a c (formula_c.js) and its formula against formula.py
TYPED = (('Beside San Marco', '-0.76'), ('Cycle of 4, real c', '-1.3107'), ('Airplane', '-1.754878'), ('Kokopelli', '-0.15652 + 1.032247i'), ('Twisted\'s centre', '0.2819 + 0.5301i'),
         ('Half way to Twisted', '0.26845+0.54255i'), ('Rabbit off centre', '-0.1 + 0.75i'), ('Five bulbs', '-0.5044, 0.5628'), ('Fat rabbit', '-0.125 + 0.649519i'), ('One bulb alone', '0.1 + 0.2i'),
         ('The Rabbit, mirrored', '-0.122561 - 0.744862i'), ('Cycle of 7', '0.121 + 0.6106i'))
# The row of a c of the reader's own is the one the slides of part C have (cslide.CUSTOM_ROW): its button, its words
# for x, y and the small picture, the c it opens with and the box c stays in are cslide's. What the row says here:
CUSTOM_WORDS = {
    'idle': 'A fractal of your own: set c = x + y i. The small picture shows the flat fractal of this c at once. Let a slider go, or enter a number, '
            'and this page works out what the formula takes from c and shows the formula\'s solid, ray-traced.',
    'held': 'Let the slider go: the page works this c out and shows it.',
    'working': 'Working out the lines of this c: from under a second to a few seconds.',
    'done': 'Worked out for @: the picture and the three pages below are the formula\'s. Drag a slider: the small picture follows at once, the big one when the slider is let go.',
    'dust': CS.CUSTOM_WORDS['dust'],
    'cannot': 'This browser cannot make the ray-traced picture, the only picture the page has for a c of your own.',
    'threw': 'The page could not work out the lines of this c.',
    'unread': 'The page cannot read this as a number. Write it as -0.5044 + 0.5628i.'}


def custom():
    """what the page's script needs of the row (CU)"""
    return {'name': CS.CUSTOM_NAME, 'c': list(CS.CUSTOM_C), 'box': list(CS.CUSTOM_BOX), 'words': CUSTOM_WORDS}


def custom_row():
    """cslide.py's row; the number fields take every number of the box, not only the sliders' thousandths"""
    row = CS.custom_row()
    a = row.index('<div id="cbar"'); row = row[:a] + row[row.index('<p id="cnote">'):]          # no bar: the working out is short here
    row = row.replace('<p id="cnote">', '<p id="cnote" role="status">')
    for f in ('cxn', 'cyn'):
        a = row.index('id="%s"' % f); b = row.index('>', a); row = row[:a] + row[a:b].replace('step="0.001"', 'step="any"') + row[b:]
    for need in ('id="custom"', 'id="cprev"', 'id="cx"', 'id="cy"', 'id="cxn"', 'id="cyn"', 'id="cgo"', 'id="cnote"'):
        if need not in row: raise SystemExit('cslide.py\'s row of a fractal of the reader\'s own has no %s' % need)
    return row


ABOUT = {0: 'c = -1: the slides\' Basilica. A cycle of 2, the spine is straight.', 1: 'c = -0.122561 + 0.744862i: the slides\' Rabbit. A cycle of 3, three bulbs meet at each end.',
         3: 'c = 0.255 + 0.555i: the slides\' Twisted. A cycle of 4, four bulbs meet at each end; c is not the centre of its bulb of the set, and the spine is bent.'}


def own(key, arg, title, lim, test):
    """what formula_look.py keeps of a fractal's sheet (the sheet is made first where it is not there, or was made
    by another rule) -> (the formula's solid, the test's or None, the three pages, the numbers, the plate's angle
    in degrees, how far the box reaches)"""
    path = os.path.join(HERE, 'cache_look', key, 'formula_look_page_%s.npz' % key)
    if not (os.path.isfile(path) and str(np.load(path)['rule']) == RULE):
        subprocess.run([sys.executable, os.path.join(HERE, 'formula_look.py'), key, arg, title] + ([] if test else ['notest']) + (['lim=%g' % lim] if lim else []) + ['rule=' + RULE], check=True)
    Z = np.load(path); return Z['Vf'], (Z['Vt'] if Z['Vt'].size else None), Z['cuts'], json.loads(str(Z['num'])), float(Z['ang']), float(Z['lim'])


def reach(c, turn):
    """how far the formula's solid reaches from 0, along the fractal's own plane (x, y) and up, each a little more,
    and how far off the eye of the ray-traced picture's first view stands to hold all of it (formula_rt.js: from
    0.66 above the plate rotated by `turn`, 30 degrees from top to bottom, 16 by 10). From a coarse grid of the
    points 20 steps do not take away (what 80 steps keep is among them). Kept in cache."""
    path = os.path.join(HERE, 'cache', 'formula_page_reach.json'); key = '%r %s %.6f' % (complex(c), RULE, turn)
    known = json.load(open(path)) if os.path.isfile(path) else {}
    if key not in known:
        s = np.linspace(-2.1, 2.1, 85); hs = np.linspace(-1.7, 1.7, 69); X, Y, H = np.meshgrid(s, s, hs, indexing='ij'); V = FM.kept(c, X, Y, H, rounds=20); x, y, h = X[V], Y[V], H[V]
        cs, sn, ce, se = math.cos(turn), math.sin(turn), math.cos(0.66), math.sin(0.66); ty = math.tan(math.radians(15)); back = -sn * ce * x - cs * ce * y + se * h
        far = max(float((np.abs(cs * x - sn * y) / (1.6 * ty) + back).max()), float((np.abs(sn * se * x + cs * se * y + ce * h) / ty + back).max()))
        known[key] = {'box': [round(min(top, float(np.abs(a).max()) + 0.12), 3) for a, top in ((x, 2.2), (y, 2.2), (h, 1.8))], 'far': round(1.04 * far, 3)}
        os.makedirs(os.path.dirname(path), exist_ok=True); json.dump(known, open(path, 'w'))
    return known[key]


def rt(c, turn):
    """all the page's own formula (formula_rt.js) is given of a fractal: c, the direction of a straight spine, L,
    A, q (formula.measures), the places of the spine the quarters are measured on (formula.Chart; none where the
    fold is made about a straight line), where a quarter ends at the partings (formula.piece) their four lines,
    by how much the page across is opened (formula.opening), the angle the plate is rotated by, how far the solid
    reaches and how far off the first view's eye stands (reach)"""
    c = complex(c); L, A, q = FM.measures(c); P = FM.piece(c); Ch = FM.line_chart(c) if P is not None else FM.chart(c); e = FM.spine_dir(c)
    op = FM.opening(c) if P is not None or Ch is None else (0.0, 0.0)             # (formula._kept_bent opens nothing)
    d = {'c': [c.real, c.imag], 'e': [e.real, e.imag], 'q': int(q), 'hasL': bool(np.isfinite(L)), 'hasA': bool(np.isfinite(A)), 'L': float(L) if np.isfinite(L) else 0.0,
         'A': float(A) if np.isfinite(A) else 0.0, 'bent': Ch is not None, 'piece': P is not None, 'open': [float(op[0]), float(op[1])], 'turn': float(turn)}
    if hasattr(op, 'a'): d.update(openA=[round(float(v), 6) for v in op.a], openB=[round(float(v), 6) for v in op.b], openK=FM.OPEN_N / FM.OPEN_R)      # (the opening for every distance from 0)
    d['side'] = int(FM.SIDE)
    d.update(reach(c, turn))
    if Ch is not None:
        d.update(n=len(Ch.z), half=float(Ch.half), long=float(Ch.long), reach=float(FM.PIECE_LIM if P is not None else L + (A if np.isfinite(A) else L)),
                 spine=base64.b64encode(np.c_[Ch.z.real, Ch.z.imag].astype('<f4').tobytes()).decode('ascii'))
    if P is not None:
        (_r, a1, b1), (_w, a2, b2) = FM.partings(c); a0, l0 = Ch.at(np.array([0.0])); flat = lambda z: [round(float(v), 6) for v in np.c_[z.real, z.imag].ravel()]
        d.update(lim=FM.PIECE_LIM, same=FM.SAME or 1e30, part=[flat(a1), flat(b1), flat(a2), flat(b2)], arm0=[float(a0[0].real), float(a0[0].imag), float(l0[0].real), float(l0[0].imag)])
    return d


def facts(c):
    e = FM.spine_dir(c); r = FM.root(c); L, A, q = FM.measures(c); P = FM.spine(c)
    bent = 'is straight' if P is None else 'is bent: it lies up to %.3f off that direction, and the root is %.4f from 0' % (np.abs((P * np.conj(e)).imag).max(), abs(r))
    return {'c': '%g %s %gi' % (c.real, '+' if c.imag >= 0 else '-', abs(c.imag)), 'e': '%.2f' % math.degrees(math.atan2(e.imag, e.real)), 'L': '%.4f' % L, 'A': '%.4f' % A, 'q': q,
            'period': FM.period(c), 'bent': bent}


def page():
    import base as B
    data = {}; order = []
    for k, (name, c) in FM.FRACTALS.items():
        _T, _F, _st, fr, ep = grids(k); T, F, st = finer(k); nT, bT = skin(T, F, FINER[k] + 1); nF, bF = skin(F, T, FINER[k] + 1)
        a = FM.against(k); b = FM.against_space(k); d = facts(c); far = BOX[k][0]
        d.update(name=name, own=0, about=ABOUT[k], dims=list(T.shape), steps=[st, st, st], turn=math.atan2(ep.imag, ep.real), test={'n': nT, 'b': bT}, formula={'n': nF, 'b': bF},
                 pages=['%.3f' % v for v in a], space=['%.3f' % v for v in b], cuts=png64(os.path.join(FM.LOOKS, 'formula_against_%d.png' % k)),
                 ends='The grid of points ends %s from the middle bulb\'s middle, where the tool\'s own window ends: a flat face at the side of the picture is where the grid ends, not a part of the shape.' % (
                     '1.7 along the spine' if k == 0 else '%.1f' % far), rt=rt(c, math.radians(B.F[k]['angle'])))
        data[str(k)] = d; order.append(str(k)); print('%-20s skin: the test %d points, the formula %d' % (name, nT, nF), flush=True)
    for key, name, arg, title, lim, test, about in OWN:
        c = complex(arg); Vf, Vt, cuts, num, ang, lim = own(key, arg, title, lim, test); d = facts(c); nF, bF = skin(Vf, Vf if Vt is None else Vt, 2)
        path = os.path.join(FM.LOOKS, 'formula_against_%s.png' % key); FM.sheet(list(cuts), path); st = 2 * lim / (Vf.shape[0] - 1)
        d.update(name=name, own=1, about=about, dims=list(Vf.shape), steps=[st, st, 1.24 * lim / (Vf.shape[2] - 1)], turn=math.radians(ang), formula={'n': nF, 'b': bF}, test=None,
                 pages=None, space=None, cuts=png64(path), rt=rt(c, math.radians(ang)),
                 ends='The grid of points ends %g from 0 along the plane and %.2f above it: a flat face at the side of the picture is where the grid ends, not a part of the shape.' % (lim, 0.62 * lim))
        if Vt is not None:
            nT, bT = skin(Vt, Vf, 2); d.update(test={'n': nT, 'b': bT}, pages=['%.3f' % v for v in num['pages']], space=['%.3f' % v for v in num['space']])
        data[key] = d; order.append(key); print('%-20s skin: the test %s points, the formula %d' % (name, d['test']['n'] if d['test'] else 'has no', nF), flush=True)
    js, fc = (open(os.path.join(HERE, f), encoding='utf-8').read() for f in ('formula_rt.js', 'formula_c.js'))
    if '</script' in js.lower() + fc.lower(): raise SystemExit('a script of the page holds the end of a script')
    html = PAGE.replace('/*RT*/', js).replace('/*FC*/', fc).replace('/*ROW*/', custom_row()).replace('/*CUSTOM*/', json.dumps(custom()))
    html = html.replace('/*ORDER*/', json.dumps(order)).replace('/*DATA*/', json.dumps(data, separators=(',', ':')))
    os.makedirs(os.path.dirname(OUT), exist_ok=True); open(OUT, 'w', encoding='utf-8').write(html)
    print('%s  %.2f MB' % (OUT, os.path.getsize(OUT) / 1e6)); return OUT


PAGE = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Part C: the test as one formula for space</title>
<meta name="claude:search" content="An interactive page for version 4 of a formula that extends the Julia sets of z squared plus c into space: the Basilica, the Rabbit, Twisted, San Marco or any c of your own, as lit points beside the tool's test and ray traced on the graphics card, with a switch back to version 1's quarter turn and to a mirror, the rule written out, three cuts through the middle bulb, and notes on where the solid breaks and why.">
<style>
:root{--ink:#1f2328;--grey:#6e7278;--line:#d9dce0;--blue:#3a7acc;--red:#d4482e;--paper:#fff;--soft:#f5f6f7}
*{box-sizing:border-box}body{margin:0;font:16px/1.5 "Segoe UI",Arial,"DejaVu Sans",sans-serif;color:var(--ink);background:var(--paper)}
main{max-width:1000px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:25px;line-height:1.25;margin:6px 0 4px}h2{font-size:18px;margin:30px 0 8px}
.status{color:var(--grey);margin:0 0 14px}.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}
.sep{width:1px;height:26px;background:var(--line);margin:0 4px}[hidden]{display:none!important}
button{font:inherit;padding:6px 13px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink);cursor:pointer}
button:hover{background:var(--soft)}button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
button:disabled{color:#b3b6ba;cursor:default;background:var(--paper)}
.custom{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:10px 0;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--soft)}
.custom canvas{flex:0 0 auto;width:140px;height:100px;aspect-ratio:auto;cursor:default;border:1px solid var(--line);border-radius:6px;background:#fff}
.custom .cset{display:flex;flex:1 1 300px;flex-wrap:wrap;gap:8px 14px;align-items:center}.custom label{display:flex;align-items:center;gap:8px}
.custom input{font:inherit;margin:0}.custom input[type=range]{width:170px}
.custom input[type=number]{width:7.4em;padding:6px 8px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink)}
.custom input:focus{outline:2px solid var(--blue);outline-offset:1px}.custom p{flex:1 1 100%;margin:0;font-size:15px;color:#3a424b}
#cwait{position:absolute;left:0;top:0;right:0;bottom:0;margin:0;display:flex;align-items:center;justify-content:center;text-align:center;padding:20px 12%;background:#fafafa;font-size:17px}
#stage{position:relative;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fafafa;touch-action:none}
canvas{display:block;width:100%;height:auto;aspect-ratio:16/10;cursor:grab}canvas:active{cursor:grabbing}
#note{position:absolute;left:10px;bottom:8px;max-width:calc(100% - 20px);color:var(--grey);font-size:14px;pointer-events:none;background:rgba(250,250,250,.82);padding:1px 7px;border-radius:5px}
#key{position:absolute;right:12px;top:10px;font-size:14px;background:rgba(255,255,255,.85);padding:4px 9px;border-radius:6px}
#key i{display:inline-block;width:11px;height:11px;border-radius:2px;margin:0 5px 0 10px;vertical-align:-1px}
#line{min-height:3em;margin:10px 0 0}#about{margin:0 0 4px;min-height:3em}
pre{background:var(--soft);border:1px solid var(--line);border-radius:8px;padding:12px 14px;overflow-x:auto;font:14px/1.5 Consolas,"DejaVu Sans Mono",monospace}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:right}
th:first-child,td:first-child{text-align:left}th{font-weight:600;color:var(--grey);font-size:14px;vertical-align:bottom}tr.on td{background:var(--soft);font-weight:600}
td.none{text-align:left;color:var(--grey)}
.wrap{overflow-x:auto}#cuts{width:100%;height:auto;border:1px solid var(--line);border-radius:8px;display:block}
.cap{color:var(--grey);font-size:14px;margin:6px 0 0}li{margin:6px 0}
</style></head><body><main>
<p class="status">Part C, after slides 7 and 8</p>
<h1>The test as one formula for space</h1>
<p class="status">A formula: one step, repeated on the point itself. It looks up no bulb. Measured against the test of slides 7 and 8.</p>
<div class="row" id="fr"></div>
/*ROW*/<p class="cap" id="about"></p>
<div class="row" id="md"></div>
<div id="stage"><canvas id="cv" width="1600" height="1000"></canvas><canvas id="rt" width="800" height="500" hidden></canvas><div id="key"></div><div id="note"></div><p id="cwait" hidden></p></div>
<div class="row" id="rtrow" hidden><span class="cap" style="margin:0">Steps a point is followed</span><span id="rounds" class="row" style="margin:0"></span><span class="sep"></span>
<span class="cap" style="margin:0">A point is laid down by</span><span id="foldby" class="row" style="margin:0"></span><span class="sep"></span>
<button id="zin">Zoom in</button><button id="zout">Zoom out</button><button id="mid">To the middle bulb</button><span class="cap" id="rtstate" style="margin:0"></span></div>
<div class="row"><button id="reset">Reset view</button><button id="top">From above</button><button id="sidev">From the side</button><span class="cap" id="count" style="margin:0"></span></div>
<p class="cap" id="ends"></p>
<p id="line"></p>

<h2>The step</h2>
<p>The test looks up every bulb's three lines. The formula names the middle bulb's alone (the bulb that holds 0): one step of z&middot;z + c takes every bulb onto the next bulb of its chain with its lines, one to one, and folds only the middle bulb double. So a point that is followed forward comes to those three lines by itself.</p>
<pre id="step"></pre>
<p class="cap" id="nums"></p>

<h2>Measured against the test</h2>
<p>Of the places the test or the formula keeps, the share both keep: on the three pages through the middle bulb's middle, and in space, on the grid of this page. The tool's test runs for the three fractals of the slides alone.</p>
<div class="wrap"><table id="tab"></table></div>

<h2>The three pages through the middle bulb</h2>
<img id="cuts" alt="The flat page, the upright page and the page across">
<p class="cap" id="cutcap"></p>

<h2>Where the two differ, and why</h2>
<ul>
<li><b>Version 4: version 1 with two changes.</b> Version 1 showed one fault: off the centre of its bulb of the Mandelbrot set (Twisted) the page across was cut off flat along its diagonals, half way between the arm and the upright. <i>First, both cells of the page across lay a point onto the same side of the arm.</i> The cell near the arm and the cell near the upright meet on those diagonals, |y| = |h|. Version 1's two quarters gave (h, h, -x) and (h, -h, -x) there: a place and its mirror image in the spine, one shape only where the fractal is its own mirror image. Now they give (h, h, -x) and (-h, -h, x): a place and its partner through 0. z&middot;z + c takes a place and its partner to one place, for every c. <i>Second, after step 2 the height is a size</i>, |h| &middot; (2|z| + |h|), never negative. Version 1 kept h's sign through step 2, so two points that came to one place at heights +h and -h took different quarters at their next turn, (x, -h, y) and (x, h, y), the two sides of the spine. That broke the solid on planes where step 1 itself fits, and it is why the first change alone was not enough (Twisted: 0.243 to 0.199 of the points on the planes that two cells share). Measured on those planes, as the share of kept points that one side alone keeps: the two diagonals of the page across 0.000 for every c, where version 1 had 0.018 for the Rabbit, 0.088 half way to Twisted (c = 0.26845 + 0.54255i under Custom), 0.221 for Twisted and 0.111 for c = -0.08 + 0.70i. All eight planes together: the Rabbit 0.007 for 0.017, half way 0.045 for 0.094, Twisted 0.084 for 0.243. The solid is now its own image under (z, h) to (-z, -h) for every c: of 200 000 points round Twisted's middle bulb none differs from its partner, where 4955 did in version 1. A c on the real line is its own mirror image in every line, so the Basilica and San Marco are the same solids as before, place for place; the Rabbit's page across changes on 0.007 of a cut's places, Twisted's on 0.040. Against the test Twisted's upright page shares 0.767 where version 1 had 0.709, its page across 0.695 for 0.715, space 0.689 for 0.681. The button "version 1's quarter turn" under the ray-traced picture shows the old rule. The points of "The formula" and the three cuts above are version 4's.</li>
<li><b>The page across is opened, so that the 45 bulb comes once.</b> The page across is the flat page's quarter about the arm, used four times: 45 degrees either side of the arm. But the bulb that hangs half way round from the arm's end to the spine's end does not hang at 45 degrees of the flat page: the Basilica's hangs at 48.55 degrees from the spine, San Marco's at 59.12, the Rabbit's at 51.13. A quarter rotated as it is holds that bulb and 3.55 (14.12, 6.13) degrees more, and the page across shows the bulb twice, either side of each diagonal. The quarter is opened by that angle: nothing on the arm, all of it on the diagonal, less off the page. The test shows one bulb too, by moving both onto the middle between them.</li>
<li><b>Beyond the 45 bulb's place the opening follows that bulb.</b> The diagonal is where the quarter about the arm and the quarter about the upright meet: each shows the flat page up to one line, and the other shows the same again, mirrored. With one angle for every distance that line is the straight line from 0 through the bulb's place. The bulb does not stand along it: the Basilica's leans 4 degrees towards the arm, its far end lies at 49.5 degrees, not 48.55. So the far end and the small bulb on it lay on one side of the line and came twice: one bulb with two ends side by side. The bulb's own spine is the line that one round takes onto the arm's line, as the arm is the line a round takes onto the spine. The opening is now read off that line for every distance from 0, so the bulb's spine lies on the diagonal and each quarter shows one half of the bulb. For c = -1.3107 (a cycle of 4) the chain of bulbs on the 45 bulb's end came as two chains that parted; it is one now.</li>
<li><b>A quarter ends at the lines that part the middle bulb from what hangs on its ends.</b> Before, it ended at straight lines 180/q degrees from the bulb's line, seen from the line's end (q bulbs meet there). For q = 2 that is no end at all, so the Basilica was folded everywhere and carried bulbs all along its pages. For the Rabbit (60 degrees) and Twisted (45) the straight lines ran through what hangs on the middle bulb itself and cut it off: the Rabbit's page across was a bare eight-sided shape. Folding everywhere is no way out for them: a quarter fits the flat part beside it only where the flat picture is the same on both sides of the line it is made about, which holds for the Basilica's whole picture and for the Rabbit's middle bulb with what hangs on it, not for the Rabbit's whole picture (its skin turns to dust). The lines that leave an end between its bulbs and cross no bulb are the border that the fractal itself has.</li>
<li><b>No quarter where the place is not measured back as itself.</b> Twisted's bulbs wind into the points where they meet, and its spine with them. A point high above such an end was laid down far to the side of the spine, onto a place that another part of the spine is nearer to: thin blades stood over the roots. A quarter is made only where the place it lays the point onto has the same x and y when it is measured again.</li>
<li><b>The skin between the three lines is not bare.</b> The formula's body has lobes there (the red of "Both"; the last column of the table). A step without a jump cannot leave them out: next to a bulb's 45 bulb the step is one to one onto the surroundings of the next bulb's 90 bulb, where that bulb's line across rises.</li>
<li><b>Twisted's spine is bent, and the fold is made about it as it is.</b> Twisted's c is not the centre of its bulb of the Mandelbrot set: 0 does not come back to 0, and the spine leaves 0 at 133 degrees, where the direction that 0's path alone gives (conj(D)) points to 78 and the root lies at 93. The spine is found from c alone, as the straight line of the bulb laid out as a round disc; it lies within 0.0002 of the spine the tool draws by warmth. Measured with the rule for a quarter's end that the formula had before this one: folded about the straight line along conj(D), the formula and the test share 0.557 of what either keeps; about the straight line along the spine's direction at 0, 0.625; about the bent spine, 0.739 (the table has today's number). The tool's own two ways of rotating (approaches 1 and 3) share 0.785 there.</li>
<li><b>Three planes still break, one about each line, and no step of this kind closes them.</b> Round the spine lie four half pages: the flat page's left half, the upright page's upper half, the flat page's right half, the upright page's lower half. Step 1 leaves the flat part alone, so beside the left half the solid is what part B makes of the left half, and beside the right half what it makes of the right half. A quarter turn fills the cell between them with one of the two, turned. On one side that cell meets the half it shows and fits (0.000 to 0.014 in version 4). On the other it meets the other half: they fit only where one is the mirror image of the other in the spine. The same holds about the arm and about the upright. For a c on the real line every such mirror is the fractal's own (the Basilica, San Marco). Where c is the centre of its bulb of the set it nearly is: on those three planes one side alone keeps 0.013 to 0.028 for the Rabbit and 0.030 to 0.048 for Twisted's centre (c = 0.2819 + 0.5301i: set it under Custom). Off the centre the round turns the bulb about a point that is no longer 0, and the bulbs that hang on it wind one way: half way to Twisted 0.154 to 0.192, Twisted 0.243 to 0.468. Each such break is a flat face, and it repeats on every scale. Twisted's c lies far off its centre: the round's multiplier there has size 0.82 (0 at a centre, 1 where the bulb splits into four), and its arm lies 53 degrees from the spine, not 90.</li>
<li><b>What was tried against it.</b> <i>A mirror in place of the turn</i> (the ray-traced picture has both: "A point is laid down by"). A point is laid down by the mirror in the plane its cell shares with the next cell; that plane's points stay where they are, so the cells fit for every c (0.003 and less). The break moves onto the pages: a point just left of the upright page is laid onto the flat page's left half, a point just right of it onto the right half, and the page's two faces are two pictures (they differ on 0.06 of the Rabbit's upright page, on 0.31 of Twisted's and 0.46 of its page across). Where one face has a bulb and the other has none, the bulb is cut off flat. Against the test the mirror stands as the turn does: the Rabbit 0.874 for 0.875 of space, Twisted 0.696 for 0.689. <i>The turn measured on the bulb's own rays</i>, laid out so that a ray and its mirror partner are mirror images: the Rabbit 0.006, Twisted's centre 0.008, Twisted 0.114; it needs a table for every c and is not in this page. <i>The turn made larger or smaller</i> until the solid's corner on one diagonal comes onto the next: Twisted 0.215. <i>Measuring the fold along the arm as it lies</i> (a sheared measure): the skin is smoother and has holes. <i>Version 3</i>, the page across through the arm as it lies and straight up, turned in the arm's own frame and opened from the arm: on its own walls it breaks as often as version 1 (Twisted 0.220 for 0.248 of the pairs of points either side; version 4 0.146), and opened by 17 and 23 degrees Twisted's page across lost its bulbs with its straight cuts. <i>A page across that leans</i>, through the arm's end as the flat page shows it and as the upright page shows it: with the height a size it breaks least of all (Twisted 0.088), because it has least to break: broad smooth faces with few bulbs. <i>Version 2</i>, a closed form in place of the tables with a mirror for the turn: every bulb off a fold line came twice.</li>
</ul>
<p class="cap">The formula and the measuring: <code>learning-tool/slides/formula.py</code>. This page: <code>learning-tool/slides/formula_page.py</code>; its own formula, for the ray-traced picture: <code>learning-tool/slides/formula_rt.js</code>; what it works out of a c of your own: <code>learning-tool/slides/formula_c.js</code>.</p>
</main>
<script>
/*RT*/
</script>
<script id="fcsrc">
/*FC*/
</script>
<script>
"use strict";
const DATA=/*DATA*/, ORDER=/*ORDER*/, CU=/*CUSTOM*/;
const MODES=[["formula","The formula"],["test","The test"],["both","Both: where they differ"],["rt","The formula, ray-traced: zoom in"]], STEPS=[80,160,320,640];
const LINES={formula:"The formula's solid: every point of space followed by the one step. The vertical bulbs and the lines across are there without a bulb being looked up.",
  test:"The test's solid (slides 7 and 8): part B's test, and a point that fails it is rotated a quarter about a line of the bulb under it and asked again. Each bulb's lines are looked up.",
  both:"Both solids in one place. Red: skin of the formula's solid where the test has nothing. Blue: skin of the test's solid where the formula has nothing. Plain: where they agree.",
  rt:"The formula, asked anew for every point of the picture: a ray from the eye is walked until it comes to a point the formula keeps. Nothing of the shape is stored, so the view can be made as small as the graphics card's numbers allow (7 digits: about 1/2000 of the whole). A coarse picture comes at once and is sharpened while the view stands still. More steps take away the points that leave later: that is what shows as finer detail far in."};
const NOTES={pts:"Drag to turn. Wheel, pinch or double-click: zoom in on the place under the pointer (shift-double-click: out).",
  rt:"Drag to turn. Wheel, pinch or double-click: zoom in on the place under the pointer (shift-double-click: out). Shift-drag or right-drag: move."};
const Q=new URLSearchParams(location.search);
let cur=DATA[Q.get("f")]?Q.get("f"):ORDER[0], mode=Q.get("m")||"formula", view={az:0,el:0.66,zoom:1,T:[0,0,0]}, bufs={}, gl, prog, loc={}, pending=false, rtOK=null, wait=false, steps=80;
const cv=document.getElementById("cv"), rc=document.getElementById("rt"), $=id=>document.getElementById(id);
function el(t,a,txt){const e=document.createElement(t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;}
async function inflate(b64){const bin=atob(b64),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);
  const s=new Blob([u]).stream().pipeThrough(new DecompressionStream("deflate"));return new Uint8Array(await new Response(s).arrayBuffer());}
async function load(k,which){const key=k+which;if(bufs[key])return bufs[key];const d=DATA[k][which],raw=await inflate(d.b),n=d.n,out=new Uint8Array(n*12);
  for(let i=0;i<n;i++){const o=i*12;for(let j=0;j<10;j++)out[o+j]=raw[j*n+i];}
  const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,out,gl.STATIC_DRAW);return bufs[key]={b:b,n:n};}
function setup(){gl=cv.getContext("webgl",{antialias:false,alpha:false});if(!gl){$("note").textContent="This browser does not draw the picture (no WebGL). The pages and the numbers below are whole.";return false;}
  // rx, ry, rz: to the right of the picture, up the picture, towards the eye, as directions of the grid (x, y, up)
  const vs="attribute vec3 p;attribute float fl;attribute vec3 nr;uniform vec3 rx,ry,rz,mid,st;uniform vec2 sc;uniform float ps;uniform float tint;uniform vec3 mark;varying vec3 col;"+
   "void main(){vec3 w=(p-mid)*st;gl_Position=vec4(dot(rx,w)*sc.x,dot(ry,w)*sc.y,-dot(rz,w)*0.3,1.0);gl_PointSize=ps;"+
   "vec3 n=vec3(dot(rx,nr),dot(ry,nr),dot(rz,nr));if(dot(n,n)<0.0004)n=vec3(0.0,0.0,1.0);float l=0.30+0.70*max(0.0,dot(normalize(n),normalize(vec3(-0.35,0.80,0.50))));"+
   "vec3 base=mix(vec3(0.80,0.77,0.70),mark,tint*fl);col=base*l;}";
  const fs="precision mediump float;varying vec3 col;void main(){gl_FragColor=vec4(col,1.0);}";
  function sh(t,s){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o));return o;}
  prog=gl.createProgram();gl.attachShader(prog,sh(gl.VERTEX_SHADER,vs));gl.attachShader(prog,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(prog);gl.useProgram(prog);
  for(const n of ["rx","ry","rz","mid","st","sc","ps","tint","mark"])loc[n]=gl.getUniformLocation(prog,n);loc.p=gl.getAttribLocation(prog,"p");loc.fl=gl.getAttribLocation(prog,"fl");loc.nr=gl.getAttribLocation(prog,"nr");
  gl.enable(gl.DEPTH_TEST);gl.clearColor(0.98,0.98,0.98,1);return true;}
function size(){const r=cv.getBoundingClientRect(),d=Math.min(2,window.devicePixelRatio||1),w=Math.max(320,Math.round(r.width*d)),h=Math.round(w*0.625);
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}}
function ask(){if(!pending){pending=true;requestAnimationFrame(()=>{pending=false;draw();});}}
async function draw(){if(!gl||mode==="rt")return;size();const D=DATA[cur],k=cur,m=mode;
  const sets=m==="both"?[["formula",[0.83,0.28,0.18]],["test",[0.23,0.48,0.80]]]:[[m,[0.83,0.28,0.18]]];
  const got=[];for(const s of sets)got.push(await load(k,s[0]));if(k!==cur||m!==mode)return;
  gl.viewport(0,0,cv.width,cv.height);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  // the plate is rotated by D.turn (as the tool rotates it) and by the hand; the eye stands el above it
  const a=view.az+D.turn,c=Math.cos(a),s=Math.sin(a),ce=Math.cos(view.el),se=Math.sin(view.el);
  gl.uniform3f(loc.rx,c,-s,0);gl.uniform3f(loc.ry,s*se,c*se,ce);gl.uniform3f(loc.rz,-s*ce,-c*ce,se);
  const half=D.dims[0]*D.steps[0]/2, u=view.zoom/(half*1.05), asp=cv.width/cv.height;
  gl.uniform3f(loc.mid,(D.dims[0]-1)/2+view.T[0]/D.steps[0],(D.dims[1]-1)/2+view.T[1]/D.steps[1],(D.dims[2]-1)/2+view.T[2]/D.steps[2]);gl.uniform3f(loc.st,D.steps[0],D.steps[1],D.steps[2]);
  gl.uniform2f(loc.sc,u,u*asp);gl.uniform1f(loc.ps,Math.max(1.5,D.steps[0]*u*cv.width/2*1.8));
  got.forEach((g,i)=>{gl.bindBuffer(gl.ARRAY_BUFFER,g.b);gl.enableVertexAttribArray(loc.p);gl.vertexAttribPointer(loc.p,3,gl.UNSIGNED_SHORT,false,12,0);
    gl.enableVertexAttribArray(loc.fl);gl.vertexAttribPointer(loc.fl,1,gl.UNSIGNED_BYTE,false,12,6);
    gl.enableVertexAttribArray(loc.nr);gl.vertexAttribPointer(loc.nr,3,gl.BYTE,true,12,7);
    gl.uniform1f(loc.tint,m==="both"?1:0);gl.uniform3fv(loc.mark,new Float32Array(sets[i][1]));gl.drawArrays(gl.POINTS,0,g.n);});
  $("count").textContent=got.map((g,i)=>(sets[i][0]==="test"?"the test ":"the formula ")+g.n.toLocaleString("en")+" points of skin").join(", ");}
function press(box,val){for(const b of box.children)if(b.tagName==="BUTTON")b.setAttribute("aria-pressed",b.dataset.v===val?"true":"false");}
function rtState(s){window.RTSTATE=s;const z=s.zoom;$("rtstate").textContent="Seen "+(z>=100?Math.round(z):z>=10?z.toFixed(1):z.toFixed(2))+" times as large"+(s.end?" (as far in as the numbers go)":"")+(s.done?".":s.coarse?", coarse picture.":", sharpening.");}
// ---------------------------------------------------------------- a c of the reader's own: the row of part C's slides
// own: the row is open (the button Custom is pressed). cust: its c = x + y i; key: the c that DATA.typed was worked out
// for; state: idle, asked (the working out is under way), failed (why); inside: the path of 0 stays (else: dust);
// moved: a slider is being moved, the small picture shows the c it passes (peek: whether that one stays).
let own=false, fcw=null, fcurl=null, fcn=0, waiting=null;
const cust={x:CU.c[0],y:CU.c[1],key:"",state:"idle",why:"",inside:true,moved:false,peek:true};
function cKey(){return cust.x+","+cust.y;}
function cHas(){return !!DATA.typed&&cust.key===cKey()&&rtOK!==false;}
function cBox(v,lo,hi,was){v=parseFloat(v);return isNaN(v)?was:Math.max(lo,Math.min(hi,Math.round(v*1e9)/1e9));}
function cFields(x,y){$("cx").value=String(x);$("cxn").value=String(x);$("cy").value=String(y);$("cyn").value=String(y);}
// the flat fractal of c = cx + cy i, small (as the slides draw it): the places that stay are dark. -> does the path of 0 stay?
function cDraw(cx,cy){const pv=$("cprev"),g=pv.getContext("2d"),w=pv.width,h=pv.height,im=g.createImageData(w,h);let x=0,y=0,t,n,stays=true;
  for(n=0;n<600;n++){t=x*x-y*y+cx;y=2*x*y+cy;x=t;if(x*x+y*y>16){stays=false;break;}}
  for(let py=0;py<h;py++)for(let px=0;px<w;px++){x=(px+0.5-w/2)*3.6/w;y=(h/2-py-0.5)*3.6/w;
    for(n=0;n<90;n++){t=x*x-y*y+cx;y=2*x*y+cy;x=t;if(x*x+y*y>16)break;}
    const v=n>=90?38:255-Math.min(84,n*4),i=(py*w+px)*4;im.data[i]=v;im.data[i+1]=v;im.data[i+2]=n>=90?46:v;im.data[i+3]=255;}
  g.putImageData(im,0,0);return stays;}
// what the row says, whether its button rests, and the words over the picture while it is not this c's
function cShow(){const W=CU.words;let t;
  if(rtOK===false)t=W.cannot;
  else if(cust.moved?!cust.peek:!cust.inside)t=W.dust;
  else if(cust.moved)t=W.held;
  else if(cust.state==="asked")t=W.working;
  else if(cust.state==="failed")t=cust.why;
  else if(cHas())t=W.done.split("@").join(DATA.typed.name);
  else t=W.idle;
  $("custom").hidden=!own;$("cnote").textContent=t;$("cgo").disabled=rtOK===false||!cust.inside||cust.moved||cust.state==="asked"||cHas();
  const off=own&&!cHas()&&!(cust.moved&&cur==="typed");$("cwait").hidden=!off;$("cwait").textContent=off?t:"";return off;}
// FC.derive on a thread of its own, so the page does not stand still (where a page cannot have one: here, a moment later).
// A c that is asked for while another is worked out takes its place.
function derive(c,done){const n=++fcn,here=()=>{let r=null;try{r=FC.derive(c);}catch(e){console.error(e);}return r;};
  if(waiting){clearTimeout(waiting.t);waiting=null;if(fcw){fcw.terminate();fcw=null;}}
  if(fcw===null){try{if(!fcurl)fcurl=URL.createObjectURL(new Blob([$("fcsrc").textContent,
      "\nonmessage=function(e){var r=null;try{r=FC.derive(e.data.c);}catch(x){}postMessage({n:e.data.n,r:r});};"],{type:"text/javascript"}));fcw=new Worker(fcurl);
    const lost=()=>{const w=waiting;waiting=null;if(fcw)fcw.terminate();fcw=false;if(w){clearTimeout(w.t);w.done(w.here());}};
    fcw.onmessage=e=>{const w=waiting;if(w&&e.data.n===w.n){clearTimeout(w.t);waiting=null;w.done(e.data.r);}};fcw.onerror=lost;fcw.lost=lost;}catch(e){fcw=false;}}
  if(fcw){waiting={n:n,done:done,here:here,t:setTimeout(()=>{if(waiting&&waiting.n===n)fcw.lost();},45000)};fcw.postMessage({n:n,c:c});}
  else setTimeout(()=>{if(n===fcn)done(here());},30);}
// the row's c is worked out and shown (now: at once and here, for --check)
function cAsk(now){if(rtOK===false||!cust.inside){show();return;}
  if(cHas()){cur="typed";show();return;}
  const key=cKey(),c=[cust.x,cust.y];cust.state="asked";cust.why="";show();
  const got=r=>{if(key!==cKey())return;
    if(!r||!r.ok){cust.state="failed";cust.why=r&&r.why?r.why:CU.words.threw;show();return;}
    if(rtOK)RT.forget("typed");const f=r.facts,bent=f.bent.indexOf("is bent")===0;
    DATA.typed=Object.assign({name:"c = "+f.c,typed:1,own:2,test:null,pages:null,space:null,cuts:null,ends:"",rt:r.rt,
      about:"c = "+f.c+": a cycle of "+f.period+(f.period>1?(f.q>1?", "+f.q+" bulbs meet at each end":", the middle bulb hangs on no other bulb of its cycle")+"; the spine is "+(bent?"bent":"straight")+".":": one bulb alone, no chain of bulbs, so nothing ends the lines.")+
        " Worked out by this page from c alone"+(r.rt.piece||f.period<2||(!bent&&f.q%2===0)?"":" (the lines that part the middle bulb from what hangs on its ends were not found: a quarter ends at straight lines instead)")+". It has the ray-traced picture for it, and the three pages below."},f);
    cust.key=key;cust.state="idle";cur="typed";mode="rt";show();};
  if(now){let r=null;try{r=FC.derive(c);}catch(e){console.error(e);}got(r);}else derive(c,got);}
// another c in the row: the picture follows (a c whose path of 0 flies off has none)
function cSet(x,y,now){const B=CU.box;x=cBox(x,B[0],B[1],cust.x);y=cBox(y,B[2],B[3],cust.y);
  if(x!==cust.x||y!==cust.y){cust.x=x;cust.y=y;cust.state="idle";cust.why="";if(waiting){clearTimeout(waiting.t);waiting=null;if(fcw){fcw.terminate();fcw=null;}}}
  cust.moved=false;cFields(x,y);cust.inside=cDraw(x,y);if(own&&cust.state!=="asked"&&cust.state!=="failed")cAsk(now);else show();}
// a slider that is being moved: the small picture and the number follow; c is set when the slider is let go
function cPeek(){const B=CU.box,x=cBox($("cx").value,B[0],B[1],cust.x),y=cBox($("cy").value,B[2],B[3],cust.y);
  $("cxn").value=String(x);$("cyn").value=String(y);cust.moved=true;cust.peek=cDraw(x,y);cShow();}
// a c given as one text (the page's address: ?c=-0.5044+0.5628i; --check): into the row, and worked out
function typed(text,now){const c=FC.parse(text);own=true;
  if(!c){cust.state="failed";cust.why=CU.words.unread;show();return false;}
  cSet(c[0],c[1],now);return now?cHas():true;}
// the three pages through 0 of a typed c, asked of the page's own formula -> a picture
function pagesOf(d){const n=360,gap=6,lim=d.hasL?Math.max(0.25,Math.min(1.2,2.2*d.L)):1.6,c=el("canvas",{width:3*n+2*gap,height:n}),g=c.getContext("2d");g.fillStyle="#fff";g.fillRect(0,0,c.width,n);
  for(let pl=0;pl<3;pl++){const u=RT.cut(pl,lim,n,d.e,80),im=g.createImageData(n,n);
    for(let y=0;y<n;y++)for(let x=0;x<n;x++){const v=u[(n-1-y)*n+x]?40:245,o=4*(y*n+x);im.data[o]=im.data[o+1]=im.data[o+2]=v;im.data[o+3]=255;}g.putImageData(im,pl*(n+gap),0);}
  return {src:c.toDataURL("image/png"),wide:String(parseFloat((2*lim).toFixed(2)))};}
function show(){let D=DATA[cur];
  if(D.typed)mode="rt";
  if(!D.test&&(mode==="test"||mode==="both"))mode="formula";
  if(mode==="rt"&&rtOK===null){if(!wait){wait=true;press($("fr"),own?"typed":cur);press($("md"),mode);$("rtrow").hidden=false;$("rtstate").textContent="Getting the graphics card ready.";
    setTimeout(()=>{rtOK=RT.init(rc,rtState);if(rtOK&&Q.get("rs"))RT.scale(parseFloat(Q.get("rs")));wait=false;show();},40);}return;}
  if(mode==="rt"&&!rtOK){if(D.typed){cur=ORDER[0];D=DATA[cur];}mode="formula";}
  const rt=mode==="rt",off=cShow();
  press($("fr"),own?"typed":cur);press($("md"),mode);press($("rounds"),String(steps));
  for(const b of $("md").children){if(b.tagName!=="BUTTON")continue;b.disabled=off;if(b.dataset.v==="formula"&&D.typed)b.disabled=true;if((b.dataset.v==="test"||b.dataset.v==="both")&&!D.test)b.disabled=true;if(b.dataset.v==="rt"&&rtOK===false)b.disabled=true;}
  cv.hidden=rt;rc.hidden=!rt;$("rtrow").hidden=!rt;$("note").textContent=rt?NOTES.rt:NOTES.pts;$("mid").hidden=!D.rt.hasL;
  $("about").textContent=off?"":D.about+(D.test||D.typed?"":" This page has the formula alone for it.");
  $("line").textContent=LINES[mode]+(rtOK===false?" (This browser cannot make the ray-traced picture: it needs WebGL 2 with pictures of decimal numbers.)":"");
  $("ends").textContent=rt?"No grid and no window: the whole shape.":D.ends;
  const key=$("key");key.style.display=mode==="both"?"":"none";key.innerHTML='<i style="background:#d4482e"></i>the formula alone<i style="background:#3a7acc"></i>the test alone';
  $("nums").textContent="For "+(D.typed?D.name:D.name+" (c = "+D.c+")")+", a cycle of "+D.period+": the spine leaves 0 at "+D.e+" degrees and "+D.bent+". L = "+D.L+", A = "+D.A+", q = "+D.q+". All of it comes from the path of 0 under z·z + c.";
  for(const r of document.querySelectorAll("#tab tr[data-k]"))r.className=r.dataset.k===cur?"on":"";
  if(rt&&!off){$("count").textContent="";RT.show(cur,D.rt);RT.start();}else{if(rtOK)RT.stop();if(!rt)ask();}       // (under the words nothing is drawn anew)
  if(D.typed&&!D.cuts){const pg=pagesOf(D.rt);D.cuts=pg.src;D.wide=pg.wide;}
  $("cuts").src=D.cuts;$("cutcap").textContent="The flat page, the upright page over the spine, the page across. "+(D.typed?"Each "+D.wide+" wide, worked out by this page. Dark: the formula keeps the place.":
    D.test?"Grey: both keep the place. Blue: the test alone. Red: the formula alone.":"Grey: the formula keeps the place. The tool's test does not run for this c.");}
function build(){const fr=$("fr"),md=$("md"),rd=$("rounds");
  ORDER.forEach(k=>{const b=el("button",{"data-v":k},DATA[k].name);b.onclick=()=>{own=false;if(cur!==k)view.T=[0,0,0];cur=k;show();};fr.appendChild(b);});
  {const b=el("button",{"data-v":"typed"},CU.name);b.onclick=()=>{own=true;if(cust.state==="failed"&&cust.why===CU.words.unread)cust.state="idle";cSet(cust.x,cust.y);};fr.appendChild(b);
   const X=$("cx"),Y=$("cy"),XN=$("cxn"),YN=$("cyn"),let_go=()=>setTimeout(()=>{if(cust.moved)cSet(cust.x,cust.y);},60);
   X.oninput=Y.oninput=cPeek;X.onchange=()=>cSet(X.value,cust.y);Y.onchange=()=>cSet(cust.x,Y.value);
   X.onpointerup=Y.onpointerup=X.onkeyup=Y.onkeyup=X.onblur=Y.onblur=let_go;       // (a slider let go where it was taken: no change is told)
   XN.onchange=()=>cSet(XN.value,cust.y);YN.onchange=()=>cSet(cust.x,YN.value);
   $("cgo").onclick=()=>{cust.state="idle";cAsk();};cFields(cust.x,cust.y);cust.inside=cDraw(cust.x,cust.y);}
  for(const m of MODES){if(m[0]==="rt")md.appendChild(el("span",{"class":"sep"}));const b=el("button",{"data-v":m[0]},m[1]);b.onclick=()=>{mode=m[0];show();};md.appendChild(b);}
  for(const n of STEPS){const b=el("button",{"data-v":String(n)},String(n));b.onclick=()=>{steps=n;RT.rounds(n);press(rd,String(n));};rd.appendChild(b);}
  const fb=$("foldby");for(const m of [["arm","a quarter turn (version 4)","The formula's rule. Both cells of the page across lay a point onto the same side of the arm, and after step 2 the height is a size, never negative."],["turn","version 1's quarter turn","As version 1 had it: the two cells of the page across laid onto the two sides of the arm, and the height kept its sign. The same shape for a c on the real line; Twisted's page across is cut off flat along its diagonals."],["mirror","a mirror","Tried in its place. No break on the planes two cells share for any c; the two faces of a page become two different pictures instead."]]){
    const b=el("button",{"data-v":m[0],title:m[2]},m[1]);b.onclick=()=>{RT.version(m[0]==="turn"?1:4);RT.turn(m[0]!=="mirror");press(fb,m[0]);};fb.appendChild(b);}
  {const f0=Q.get("fold")==="mirror"?"mirror":(Q.get("fold")==="v1"?"turn":"arm");press(fb,f0);if(f0==="mirror")RT.turn(false);if(f0==="turn")RT.version(1);}
  $("step").textContent=
   "x: how far along the spine from 0 the spine's place nearest to z is (towards the root +)\n"+
   "y: how far z is from the spine, to its left +          h: up\n"+
   "The spine is the middle bulb's own straight line. In the plane it is bent, unless c is on the\n"+
   "real line: there x + iy = z · conj(e).\n\n"+
   "1. The point lies down. The smallest of |x|, |y|, |h| says beside which page it stands:\n"+
   "     |h| smallest   the flat page      it stays\n"+
   "     |y| smallest   the upright page   (x, y, h) <- (x, -h, y)    a quarter about the spine\n"+
   "     |x| smallest   the page across (square to the spine)\n"+
   "                    |y| >= |h|         (x, y, h) <- (h, y, -x)    a quarter about the arm\n"+
   "                    |h| >  |y|         (x, y, h) <- (-y, -h, x)   about the upright, then the arm\n"+
   "   The two lines of the page across meet on its diagonals, |y| = |h|. There they give\n"+
   "   (h, h, -x) and (-h, -h, x): a place and its partner through 0, at heights of one size.\n"+
   "   z · z + c takes a place and its partner to one place, and step 2 makes the height a size:\n"+
   "   from step 2 on the two are one point, for every c. (Version 1's second line was\n"+
   "   (y, -h, -x): the place's mirror image, the same only where the fractal is its own.)\n"+
   "   Its new flat place z is the spine's place x along it, and y to the left of it.\n"+
   "   Beside the page across the quarter is opened: phi, the angle between the new place and the\n"+
   "   arm's line, becomes phi - D · u·u·(3 - 2u) · (1 - |h| / |x|), u = phi / 45 (x, h: new).\n"+
   "   D is the angle that puts the bulb half way round from the arm's end to the spine's end on\n"+
   "   the diagonal: 45 less the angle at which it hangs. Beyond that bulb's place D follows the\n"+
   "   bulb, where a bulb stands in line there (two or four bulbs meet at an end): for each distance\n"+
   "   from 0, 45 less the angle at which the bulb's own spine lies at that distance (the places\n"+
   "   one round takes onto the arm's line), 20 at most (D itself where D is more). So that spine\n"+
   "   lies on the diagonal. Where the arm's end lies off square to the spine (c off the centre\n"+
   "   of its bulb of the Mandelbrot set) D is made less, and nothing is opened from 15 degrees off.\n\n"+
   "   WHERE A QUARTER ENDS. From each of the bulb's four ends (the root, the far end, the arm's\n"+
   "   two ends) lines run out between the bulbs that meet there and cross no bulb. They part the\n"+
   "   plane: the middle bulb's own piece, and what hangs on each end. A quarter is made if the\n"+
   "   point's own flat place, the place it is laid onto and the way to that place lie\n"+
   "     about the spine               beyond neither end of the spine\n"+
   "     about the arm, the upright    beyond none of the four ends\n"+
   "   and if the place it is laid onto is measured back as that same place (x and y again).\n"+
   "   Two bulbs at each end of a straight spine (the Basilica, San Marco): nothing hangs off the\n"+
   "   line there. The quarter is made everywhere, and beyond an end it goes on into the bulb that\n"+
   "   stands in line: about the upright, and about the spine and the arm.\n"+
   "   A point that gets no quarter stays: another bulb is under it, and step 2 takes it on.\n\n"+
   "2. One step of part B's formula (the furthest point):\n"+
   "     z <- z · z + c\n"+
   "     h <- |h| · (2 |z| + |h|)       a size: how far the furthest point lands, never negative\n"+
   "   (Version 1 kept h's sign. A point below the flat page and its partner above it then took\n"+
   "   different quarters at their next turn, and the solid broke where it need not.)\n\n"+
   "3. Only a point laid down about a straight spine or its arm beyond that line's end stands up\n"+
   "   again, a quarter about the line step 2 has laid the spine onto: steps 1 to 3 together are\n"+
   "   part B's step taken on the page the point stands beside.\n\n"+
   "A point is kept if it never leaves the ball of radius 4. On the flat page (h = 0) this is z·z + c.\n"+
   "For a c on the real line whose bulbs meet two at a time it is z·z + c on the upright page too.";
  const t=$("tab"),h=el("tr");for(const w of ["","flat page","upright page","page across","space: both of either","of the test's places kept","kept besides, as a share of the test's"])h.appendChild(el("th",{},w));t.appendChild(h);
  for(const k of ORDER){const D=DATA[k],r=el("tr",{"data-k":k});r.appendChild(el("td",{},D.name));
    if(D.pages)for(const v of D.pages.concat(D.space))r.appendChild(el("td",{},v));else r.appendChild(el("td",{"colspan":"6","class":"none"},"the tool's test does not run for this c"));t.appendChild(r);}
  let drag=null;const pts=new Map();
  cv.addEventListener("pointerdown",e=>{cv.setPointerCapture(e.pointerId);pts.set(e.pointerId,[e.clientX,e.clientY]);drag=pts.size===2?{d:dist(),z:view.zoom}:null;});
  cv.addEventListener("pointermove",e=>{if(!pts.has(e.pointerId))return;const q=pts.get(e.pointerId),dx=e.clientX-q[0],dy=e.clientY-q[1];pts.set(e.pointerId,[e.clientX,e.clientY]);
    if(pts.size===1){view.az+=dx*0.008;view.el=Math.max(-1.55,Math.min(1.55,view.el+dy*0.008));}else if(drag){view.zoom=Math.max(0.5,Math.min(12,drag.z*dist()/drag.d));}ask();});
  const up=e=>{pts.delete(e.pointerId);drag=null;};cv.addEventListener("pointerup",up);cv.addEventListener("pointercancel",up);
  function dist(){const a=[...pts.values()];return Math.hypot(a[0][0]-a[1][0],a[0][1]-a[1][1])||1;}
  // the points' picture grows about the place under the pointer: the place the eye looks at (view.T) moves in the picture's plane
  function grow(e,k){const D=DATA[cur],r=cv.getBoundingClientRect(),z=Math.max(0.5,Math.min(12,view.zoom*k)),half=D.dims[0]*D.steps[0]/2,asp=r.width/r.height;
    const nx=(e.clientX-r.left)/r.width*2-1,ny=1-(e.clientY-r.top)/r.height*2,u0=view.zoom/(half*1.05),u1=z/(half*1.05),dx=nx*(1/u0-1/u1),dy=ny/asp*(1/u0-1/u1);
    const a=view.az+D.turn,c=Math.cos(a),s=Math.sin(a),ce=Math.cos(view.el),se=Math.sin(view.el),far=half*1.2;
    view.T=[view.T[0]+dx*c+dy*s*se,view.T[1]-dx*s+dy*c*se,view.T[2]+dy*ce].map(v=>Math.max(-far,Math.min(far,v)));view.zoom=z;ask();}
  let glide=0,tap=null,down=null;
  function glideTo(e,out){const t=performance.now();if(t-glide<350)return;glide=t;let i=0;const k=Math.pow(out?0.4:2.5,1/8),step=()=>{grow(e,k);if(++i<8)requestAnimationFrame(step);};step();}
  cv.addEventListener("wheel",e=>{e.preventDefault();grow(e,Math.exp(-e.deltaY*0.0015));},{passive:false});
  cv.addEventListener("dblclick",e=>{e.preventDefault();glideTo(e,e.shiftKey);});
  cv.addEventListener("pointerdown",e=>{down={id:e.pointerId,t:performance.now(),x:e.clientX,y:e.clientY};});
  cv.addEventListener("pointerup",e=>{if(e.pointerType!=="touch"||!down||down.id!==e.pointerId||performance.now()-down.t>300||Math.hypot(e.clientX-down.x,e.clientY-down.y)>10)return;      // (a double tap of a finger)
    const t=performance.now();if(tap&&t-tap.t<400&&Math.hypot(e.clientX-tap.x,e.clientY-tap.y)<40){tap=null;glideTo(e,false);}else tap={t:t,x:e.clientX,y:e.clientY};});
  $("reset").onclick=()=>{if(mode==="rt")RT.reset();else{view={az:0,el:0.66,zoom:1,T:[0,0,0]};ask();}};
  $("top").onclick=()=>{if(mode==="rt")RT.look(0,1.55);else{view.az=0;view.el=1.55;ask();}};
  $("sidev").onclick=()=>{if(mode==="rt")RT.look(0,0);else{view.az=0;view.el=0.0;ask();}};
  $("zin").onclick=()=>RT.zoom(0.5);$("zout").onclick=()=>RT.zoom(2);$("mid").onclick=()=>RT.middle();
  window.addEventListener("resize",ask);}
build();if(typeof DecompressionStream==="undefined"){$("note").textContent="This browser is too old to unpack the picture. The pages and the numbers below are whole.";}else{setup();}show();
window.PAGE={go:function(k,m){own=false;cur=k;if(m)mode=m;show();},typed:function(t){return typed(t,true);},view:function(){return view;},row:function(){return {own:own,has:cHas(),state:cust.state,c:[cust.x,cust.y],thread:!!fcw,name:DATA.typed?DATA.typed.name:""};}};
if(Q.get("c"))typed(Q.get("c"));
</script></body></html>
'''


def _node(js, wait=900):
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True, cwd=HERE, timeout=wait)
    if r.returncode: print(r.stderr[-2000:])
    return r.stdout


_BROWSER = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});"
            "const p=await b.newPage({viewport:{width:%d,height:%d}});const errs=[];p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));")


def look(path):
    """the page in a headless browser: the points of three fractals, the ray-traced picture of the four (whole and far in), and the row of a c of the reader's own"""
    png = os.path.join(FM.LOOKS, 'formula_page.png'); done = "await p.waitForFunction(()=>window.RTSTATE&&window.RTSTATE.done,null,{timeout:600000});"
    js = (_BROWSER % (1100, 900)) + "await p.goto('file://%s?rs=0.6');await p.waitForTimeout(2500);const shot=async n=>p.screenshot({path:'%s'.replace('.png',n+'.png')});await shot('');" % (path, png)
    js += "for(const [n,k,m] of [['_1','1','formula'],['_2','1','both'],['_3','3','formula'],['_5','sanmarco','formula']]){await p.evaluate(a=>PAGE.go(a[0],a[1]),[k,m]);await p.waitForTimeout(2000);await shot(n);}"
    js += "for(const k of ['3','0','sanmarco','1']){await p.evaluate(a=>PAGE.go(a,'rt'),k);await p.waitForFunction(()=>RT.able(),null,{timeout:300000});await p.waitForTimeout(300);" + done + "await shot('_rt_'+k);}"
    js += "await p.click('#top');await p.waitForTimeout(300);" + done + "await shot('_rt_1_above');"
    js += "await p.evaluate(()=>PAGE.go('3','rt'));await p.waitForTimeout(300);" + done + "for(let i=0;i<5;i++){await p.evaluate(()=>RT.zoom(0.25));await p.waitForTimeout(400);}" + done + "await shot('_rt_3_in');"
    has = "await p.waitForFunction(a=>{const r=PAGE.row();return r.has&&r.c[0]===a[0]&&r.c[1]===a[1]&&DATA.typed.cuts;},%s,{timeout:300000});await p.waitForTimeout(300);"
    put = "await p.fill('#cxn','%s');await p.press('#cxn','Enter');await p.fill('#cyn','%s');await p.press('#cyn','Enter');"
    js += "await p.click('#fr button[data-v=typed]');" + has % json.dumps(list(CS.CUSTOM_C)) + done + "await shot('_custom');"
    js += put % ('-0.15652', '1.032247') + has % '[-0.15652,1.032247]' + done + "await shot('_typed');"
    js += "await p.evaluate(()=>{RT.middle();});await p.waitForTimeout(300);" + done + "await shot('_typed_in');await p.screenshot({path:'%s'.replace('.png','_typed_whole.png'),fullPage:true});" % png
    js += put % ('0.5', '0.5') + "await p.waitForTimeout(1500);await shot('_typed_none');"
    js += "await p.evaluate(()=>PAGE.go('0','formula'));await p.waitForTimeout(800);await p.screenshot({path:'%s'.replace('.png','_whole.png'),fullPage:true});console.log('problems:',JSON.stringify(errs));await b.close();})();" % png
    print(_node(js, 1500))


def check(path, n=300):
    """THE PAGE'S OWN FORMULA (formula_rt.js: single precision, on the graphics card) AGAINST formula.py (double
    precision). Three checks, printed.

    1. THE STEP. Four pages of each of the page's four fractals, n by n places each, in the frame of the spine's
       direction at 0: the flat page, the upright page and the page across through 0 (formula.cut), and a page that
       leans, beside 0 (formula.kept), which the fold meets in all its cases -> of the places either keeps, the
       share both keep. The two differ where a place lies next to the skin: there the seventh digit decides.
       The same again with the point laid down by a mirror (formula.FOLD = 'mirror', the page's other button).
    2. A C THAT IS TYPED IN (TYPED). The same four pages for each, the c typed into the page's box: the page works
       out the spine, the measures, the opening and the parting lines itself (formula_c.js). Beside the shares:
       how far the page's numbers lie from formula.py's (the root, the spine's direction, L and A, the opening,
       the spine's places).
    3. THE RAYS (rays). The ray-traced picture itself, for the whole of Twisted and for a place 60 times as large
       on the Basilica."""
    cuts = ("const cuts=(d,n)=>{RT.stop();const lim=Math.max(0.25,Math.min(1.2,2.2*(d.hasL?d.L:1)));"
            "return {lim:lim,cuts:[0,1,2,3].map(pl=>{const u=RT.cut(pl,lim,n,d.e),o=new Uint8Array(Math.ceil(u.length/8));for(let i=0;i<u.length;i++)if(u[i])o[i>>3]|=128>>(i&7);"
            "let t='';for(let i=0;i<o.length;i+=4096)t+=String.fromCharCode.apply(null,o.subarray(i,i+4096));return btoa(t);})};};")
    js = (_BROWSER % (500, 400)) + "await p.goto('file://%s?m=rt&rs=0.3');await p.waitForFunction(()=>RT.able(),null,{timeout:300000});const out={},typed={};" % path
    js += "for(const k of await p.evaluate(()=>ORDER)){out[k]=await p.evaluate(a=>{%s const d=DATA[a[0]].rt;RT.show(a[0],d);return cuts(d,a[1]);},[k,%d]);}" % (cuts, n)
    js += "const mir={};for(const k of await p.evaluate(()=>ORDER)){mir[k]=await p.evaluate(a=>{%s const d=DATA[a[0]].rt;RT.turn(false);RT.show(a[0],d);const r=cuts(d,a[1]);RT.turn(true);return r;},[k,%d]);}" % (cuts, n)
    js += ("for(const t of %s){typed[t]=await p.evaluate(a=>{%s const t0=performance.now();if(!PAGE.typed(a[0]))return {none:document.getElementById('cnote').textContent};"
           "const d=DATA.typed.rt,r=cuts(d,a[1]),c=FC.parse(a[0]),F=FC.make(c),S=F.spine();r.ms=performance.now()-t0;r.c=c;r.piece=d.piece;r.bent=d.bent;r.open=d.open;r.openA=d.openA||null;r.openB=d.openB||null;r.e=d.e;r.root=F.root();"
           "r.L=d.hasL?d.L:null;r.A=d.hasA?d.A:null;r.q=d.q;r.turn=d.turn;r.box=d.box;r.far=d.far;r.spine=d.bent?Array.from(d.spine):null;return r;},[t,%d]);}" % (json.dumps([t for _n, t in TYPED] + ['0.5 + 0.5i']), cuts, n))
    js += "console.log(JSON.stringify({out:out,mir:mir,typed:typed,errs:errs}));await b.close();})();"
    got = json.loads(_node(js, 1500)); names = dict([(str(k), v[0]) for k, v in FM.FRACTALS.items()] + [(o[0], o[1]) for o in OWN]); cs = dict([(str(k), v[1]) for k, v in FM.FRACTALS.items()] + [(o[0], complex(o[2])) for o in OWN])
    print('problems:', got['errs']); worst = 1.0

    def shares(c, r):
        row = []; lim = r['lim']; s = np.linspace(-lim, lim, n); A, Bb = np.meshgrid(s, s[::-1]); f = FM.spine_dir(c)
        for i, plane in enumerate(('xy', 'xz', 'yz', 'leans')):
            g = np.unpackbits(np.frombuffer(base64.b64decode(r['cuts'][i]), np.uint8))[:n * n].reshape(n, n)[::-1].astype(bool)
            if i < 3: k = FM.cut(c, plane, lim=lim, n=n)
            else: x = 0.8 * A - 0.36 * Bb + 0.07 * 0.48; y = 0.6 * A + 0.48 * Bb - 0.07 * 0.64; zz = (x + 1j * y) * f; k = FM.kept(c, zz.real, zz.imag, 0.8 * Bb + 0.07 * 0.6)
            row.append(float((g & k).sum()) / max(1, int((g | k).sum())))
        return row
    for key, r in got['out'].items():
        row = shares(cs[key], r); worst = min(worst, min(row)); print('%-22s pages %.2f wide: flat %.4f  upright %.4f  across %.4f  leaning %.4f' % ((names[key], 2 * r['lim']) + tuple(row)), flush=True)
    print('laid down by a mirror (formula.FOLD = \'mirror\'; the page: "A point is laid down by"):'); FM.FOLD = 'mirror'
    for key, r in got['mir'].items():
        row = shares(cs[key], r); worst = min(worst, min(row)); print('%-22s pages %.2f wide: flat %.4f  upright %.4f  across %.4f  leaning %.4f' % ((names[key], 2 * r['lim']) + tuple(row)), flush=True)
    FM.FOLD = 'turn'; print('typed into the box:')
    for name, text in TYPED:
        r = got['typed'][text]
        if 'none' in r: print('%-22s the page shows nothing: %s' % (name, r['none'])); worst = 0.0; continue
        c = complex(*r['c']); row = shares(c, r); worst = min(worst, min(row)); L, A, q = FM.measures(c); P = FM.piece(c); Ch = FM.line_chart(c) if P is not None else FM.chart(c)
        op = FM.opening(c) if P is not None or Ch is None else (0.0, 0.0); off = [abs(complex(*r['root']) - FM.root(c)), abs(complex(*r['e']) - FM.spine_dir(c)), max(abs(r['open'][0] - op[0]), abs(r['open'][1] - op[1]))]
        if hasattr(op, 'a'): off.append(float(max(np.abs(np.array(r['openA']) - op.a).max(), np.abs(np.array(r['openB']) - op.b).max())) if r.get('openA') else 1.0)      # (the opening for every distance)
        for mine, theirs in ((r['L'], L), (r['A'], A)): off.append(abs(mine - theirs) if mine is not None and np.isfinite(theirs) else float((mine is None) != (not np.isfinite(theirs))))
        if r['spine'] is not None and Ch is not None and len(r['spine']) == 2 * len(Ch.z): z = np.array(r['spine']).reshape(-1, 2); off.append(float(np.abs(z[:, 0] + 1j * z[:, 1] - Ch.z).max()))
        else: off.append(float((r['spine'] is None) != (Ch is None)))
        same = r['q'] == q and r['piece'] == (P is not None) and r['bent'] == (Ch is not None)
        print('%-22s pages %.2f wide: flat %.4f  upright %.4f  across %.4f  leaning %.4f   the page\'s numbers off by at most %.1e%s, worked out in %.1f s' % (
            (name, 2 * r['lim']) + tuple(row) + (max(off), '' if same else ' (q, or the rule for the ends, is ANOTHER)', r['ms'] / 1000)), flush=True)
        if not same: worst = 0.0
    r = got['typed']['0.5 + 0.5i']; print('%-22s %s' % ('c = 0.5 + 0.5i', 'the page says: ' + r['none'] if 'none' in r else 'the page draws it, and should not')); print('the least share: %.4f' % worst); rays(path); hands(path); return worst


def hands(path):
    """THE ROW AND THE DOUBLE-CLICK, BY HAND. The button Custom is pressed: the row's opening c is worked out. A c is
    entered into the row's two numbers; a slider is moved by the keys. Then a double-click on the ray-traced picture
    and one with shift, and the same on the points' picture: by how much each makes the picture larger (GLIDE: 2.5)."""
    done = "await p.waitForTimeout(700);await p.waitForFunction(()=>window.RTSTATE&&window.RTSTATE.done,null,{timeout:600000});"
    has = "await p.waitForFunction(a=>{const r=PAGE.row();return r.has&&r.c[0]===a[0]&&r.c[1]===a[1]&&DATA.typed.cuts;},%s,{timeout:300000});"
    row = "Object.assign(PAGE.row(),{note:document.getElementById('cnote').textContent,cover:!document.getElementById('cwait').hidden,pressed:document.querySelector('#fr button[aria-pressed=true]').textContent,go:!document.getElementById('cgo').disabled})"
    js = (_BROWSER % (1100, 900)) + "await p.goto('file://%s?rs=0.3');await p.waitForTimeout(1500);const out={};let t0=Date.now();" % path
    js += "await p.click('#fr button[data-v=typed]');out.asked=await p.evaluate(()=>%s);" % row + has % json.dumps(list(CS.CUSTOM_C)) + "out.open=await p.evaluate(()=>%s);out.open.ms=Date.now()-t0;t0=Date.now();" % row
    js += "await p.fill('#cxn','-0.5044');await p.press('#cxn','Enter');await p.fill('#cyn','0.5628');await p.press('#cyn','Enter');" + has % '[-0.5044,0.5628]' + "out.set=await p.evaluate(()=>%s);out.set.ms=Date.now()-t0;" % row
    js += "await p.focus('#cx');for(let i=0;i<3;i++)await p.keyboard.press('ArrowRight');" + has % '[-0.501,0.5628]' + "out.slid=await p.evaluate(()=>%s);" % row
    js += "await p.fill('#cxn','0.5');await p.press('#cxn','Enter');await p.waitForTimeout(600);out.dust=await p.evaluate(()=>%s);" % row
    js += "await p.fill('#cxn','-0.5044');await p.press('#cxn','Enter');" + has % '[-0.5044,0.5628]' + done
    js += "const bx=await (await p.$('#rt')).boundingBox(),X=bx.x+bx.width*0.42,Y=bx.y+bx.height*0.55,z=()=>p.evaluate(()=>window.RTSTATE.zoom);out.z=[await z()];"
    js += "await p.mouse.click(X,Y);await p.waitForTimeout(600);out.z=[await z()];await p.mouse.dblclick(X,Y);" + done + "out.z.push(await z());await p.keyboard.down('Shift');await p.mouse.dblclick(X,Y);await p.keyboard.up('Shift');" + done + "out.z.push(await z());"
    js += "await p.evaluate(()=>PAGE.go('1','formula'));await p.waitForTimeout(1500);const v=()=>p.evaluate(()=>{const w=PAGE.view();return [w.zoom,w.T[0],w.T[1],w.T[2]];});out.v=[await v()];"
    js += "const cx=await (await p.$('#cv')).boundingBox(),U=cx.x+cx.width*0.7,V=cx.y+cx.height*0.4;await p.mouse.dblclick(U,V);await p.waitForTimeout(900);out.v.push(await v());"
    js += "await p.keyboard.down('Shift');await p.mouse.dblclick(U,V);await p.keyboard.up('Shift');await p.waitForTimeout(900);out.v.push(await v());await p.screenshot({path:'%s'});" % os.path.join(FM.LOOKS, 'formula_page_hands.png')
    js += "console.log(JSON.stringify({out:out,errs:errs}));await b.close();})();"
    got = json.loads(_node(js, 1500)); o = got['out']; bad = list(got['errs'])
    print('the row, by hand:')
    print('  Custom pressed            the button pressed: %s; over the picture: %r' % (o['asked']['pressed'], o['asked']['note'][:44]))
    for key, word in (('open', 'the opening c'), ('set', 'two numbers entered'), ('slid', 'a slider, three keys')):
        r = o[key]; print('  %-25s %s, shown: %s%s, on a thread of its own: %s, Work out rests: %s' % (word, r['name'], r['has'] and not r['cover'], ', after %.1f s' % (r['ms'] / 1000) if 'ms' in r else '', r['thread'], not r['go']))
        if not r['has'] or r['cover'] or r['pressed'] != CS.CUSTOM_NAME: bad.append('the row: %s is not shown' % word)
        if not r['thread']: bad.append('the row: %s was not worked out on a thread of its own' % word)
    print('  %-25s the row says: %r; the words stand over the picture: %s' % ('c = 0.5 + 0.5628i', o['dust']['note'][:52], o['dust']['cover']))
    if o['dust']['has'] or not o['dust']['cover']: bad.append('the row shows a picture for a c that falls to dust')
    z = o['z']; v = o['v']
    print('the double-click:')
    print('  ray-traced                %.3f times as large; with shift %.3f times (2.5 and 0.4)' % (z[1] / z[0], z[2] / z[1]))
    print('  the points                %.3f times as large, the eye\'s place moved by %.3f; with shift %.3f times' % (v[1][0] / v[0][0], math.dist(v[1][1:], v[0][1:]), v[2][0] / v[1][0]))
    if abs(z[1] / z[0] - 2.5) > 0.02 or abs(z[2] / z[1] - 0.4) > 0.01: bad.append('a double-click on the ray-traced picture does not make it 2.5 times as large')
    if abs(v[1][0] / v[0][0] - 2.5) > 0.02 or abs(v[2][0] / v[1][0] - 0.4) > 0.01 or math.dist(v[1][1:], v[0][1:]) < 0.05: bad.append('a double-click on the points\' picture does not make it 2.5 times as large about its place')
    print('problems:', bad); return bad


def rays(path, every=9):
    """the ray-traced picture against formula.kept, ray by ray (every 9th point of the picture each way). The page
    says how far each ray came and how it ended. A ray that MET the shape: formula.kept is asked a quarter of a
    step before that place (it should not keep it) and a quarter of a step behind it (it should), and all along
    the ray before it, a step apart (it should keep nothing there). A ray that went THROUGH: formula.kept is asked
    all along it. "Something on the way" counts a ray on which formula.kept keeps two places in a row that the page
    walked past: a part of the shape at least a point of the picture thick, missed."""
    done = "await p.waitForTimeout(500);await p.waitForFunction(()=>window.RTSTATE&&window.RTSTATE.done,null,{timeout:900000});"
    js = (_BROWSER % (1100, 900)) + "await p.goto('file://%s?m=rt&rs=0.5&f=3');await p.waitForFunction(()=>RT.able(),null,{timeout:300000});const out={};" % path + done + "out['3']=await p.evaluate(e=>RT.dump(e),%d);" % every
    js += "await p.evaluate(()=>PAGE.go('0','rt'));" + done + "const bx=await (await p.$('#rt')).boundingBox();await p.mouse.move(bx.x+bx.width*0.5,bx.y+bx.height*0.3);"
    js += "for(let i=0;i<3;i++){await p.mouse.wheel(0,-910);" + done + "}out['0']=await p.evaluate(e=>RT.dump(e),%d);console.log(JSON.stringify({out:out,errs:errs}));await b.close();})();" % every
    got = json.loads(_node(js, 1500)); print('problems:', got['errs'])
    for key, D in got['out'].items():
        name, c = FM.FRACTALS[int(key)]; E = D['eye']; R = np.array(D['rays'], float).reshape(-1, 5); C = np.array(E['C']); box = np.array(D['box'])
        uv = np.c_[(R[:, 0] + 0.5) / D['w'] * 2 - 1, (R[:, 1] + 0.5) / D['h'] * 2 - 1]
        rd = np.array(E['fwd'])[None] + np.array(E['right'])[None] * (uv[:, :1] * E['tanX']) + np.array(E['up'])[None] * (uv[:, 1:] * E['tanY']); rd /= np.linalg.norm(rd, axis=1)[:, None]
        r = np.where(np.abs(rd) < 1e-9, 1e-9, rd); a = (-box - C) / r; b = (box - C) / r; t0 = np.maximum(np.minimum(a, b).max(1), E['near']); t1 = np.minimum(np.maximum(a, b).min(1), E['far'])
        ask = lambda P: FM.kept(c, P[:, 0], P[:, 1], P[:, 2]); met = (R[:, 3] == 1) & (R[:, 4] > 0.5); thru = R[:, 3] == 2; t = R[:, 2]; fine = np.maximum(t * D['pix'], 3e-7)
        Pm = C + rd[met] * (t[met] - 0.25 * fine[met])[:, None]; Pp = C + rd[met] * (t[met] + 0.25 * fine[met])[:, None]; before = ask(Pm); behind = ask(Pp)
        end = np.where(met, t - 1.5 * fine, np.where(thru, t1, t0)); miss = np.zeros(len(R), bool); tt = t0.copy(); was = np.zeros(len(R), bool); live = (met | thru) & (tt < end)
        while live.any():
            i = np.nonzero(live)[0]; k = ask(C + rd[i] * tt[i][:, None]); miss[i] |= k & was[i]; was[i] = k; tt[i] += np.maximum(tt[i] * D['pix'], 3e-7); live = (met | thru) & (tt < end)
        print('%-9s seen %.0f times as large, %d by %d points, %d rays asked: %d met the shape, %d went through, %d still walking' % (
            name, _larger(E, D), D['w'], D['h'], len(R), int(met.sum()), int(thru.sum()), int((R[:, 3] == 0).sum())))
        print('          met: kept a quarter step behind %.4f, not kept a quarter step before %.4f; something on the way before it: %d rays' % (behind.mean(), 1 - before.mean(), int((miss & met).sum())))
        print('          went through: something on the way: %d of %d rays' % (int((miss & thru).sum()), int(thru.sum())), flush=True)


def _larger(E, D):
    """how many times as large as the whole a picture shows its middle: the first view's distance over this one's (as formula_rt.js has it)"""
    b = D['box']; d0 = 1.06 * max(b[0], b[1], b[2] * 1.2) / (math.tan(math.radians(15)) * 1.6); return d0 / max(1e-9, E['dist'])


if __name__ == '__main__':
    only = [int(a) for a in sys.argv[1:] if a.lstrip('-').isdigit()]
    if only:
        for k in only: finer(k)
    else:
        path = page()
        if '--check' in sys.argv: check(path)
        if '--hands' in sys.argv: hands(path)
        if '--look' in sys.argv: look(path)
