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

A C OF YOUR OWN. Beside the fractals stands the button Custom (cslide.py's name for it, and its opening c), with
a row: the flat fractal of c, small, and x and y of c = x + y i, each on a slider and as a number between a - and
a +, which add the increment chosen beside them (it opens with 0.1). The page works a c out itself (formula_c.js:
formula.py's working out of the spine, the measures, the opening and the parting lines, in the browser; on a
thread of its own, so the page does not stand still) and shows it ray-traced, with its three pages through the
middle bulb. A slider that is dragged is followed as it goes: when a c is worked out, the c the row has by then is
asked next. A c whose fractal is dust is shown as the points that stay a few steps longer than 0 does.

THE MANDELBROT SOLID has a button beside the fractals (formula.mandel): every point of space is its own c.

THE MENUS stay at the top of the page. For the ray-traced picture: the iterations, a colour (by bulb, by page, by
path), the rule (version 7, the unswirl warp of unswirl.py for comparison, 6, 5, 4, 1, a mirror). For both pictures: the axes with the flat page's grid, and the view.

A double-click (a double tap) on the picture makes it larger about the place under it; with shift, smaller.

`--check` asks the page's formula and formula.py for the same pages of the four fractals, of sixteen c that it
gives the row and of the Mandelbrot solid, and prints how far they agree; it also works the controls by hand.

    python slides/formula_page.py          makes site_formula/formula.html (the test's grids first: minutes, kept in cache)
    python slides/formula_page.py 1        only the Rabbit's grids (0 the Basilica, 1 the Rabbit, 3 Twisted); no page
    python slides/formula_page.py --look   and a look at the page in a headless browser (looks/formula_page*.png)
    python slides/formula_page.py --check  and the page's own formula against formula.cut, page by page
    python slides/formula_page.py --hands  and only the last part of --check: the controls and the double-click, by hand
    python slides/formula_page.py --warp   and only the page's rule "unswirl warp" against unswirl.py (Twisted)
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


RULE = 'family1'                      # the formula's rule the kept grids were made with (formula.ARM_END and the end rule of fold): another name makes the formula's grids anew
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
         ('The Rabbit, mirrored', '-0.122561 - 0.744862i'), ('Cycle of 7', '0.121 + 0.6106i'), ('The ball', '0'), ('One bulb, on the line of i', '0.3i'),
         ('Dust', '0.5 + 0.5i'), ('Dust beside the Basilica', '-0.75 + 0.3i'))
# The row of a c of the reader's own: the button's name and the c it opens with are the ones the slides of part C
# have (cslide.py). The row itself is this page's: a slider that is moved is followed at once, a number is stepped by
# an increment that the reader chooses, and a c whose fractal is dust is shown as well. What the row says:
CUSTOM_BOX = (-2.2, 1.0, -1.5, 1.5)                 # c = x + y i stays in this box
INCREMENTS = ('1', '0.1', '0.01', '0.001', '0.0001')    # what one press of - or + (or an arrow key in the number) adds; it opens with 0.1
CUSTOM_WORDS = {
    'idle': 'Drag a slider, or step a number with - and +: the picture follows as you go.',
    'working': 'Working out the lines of this c.',
    'dust': 'Disconnected: 0 leaves after @ steps, so no point stays for ever and the fractal is dust. Shown: the points that stay for the count under Iterations (it follows c, a few steps more than 0 takes; change it to see more or less).',
    'thin': '0 stays but settles on no cycle of at most 64 points: this c lies on the edge of the Mandelbrot set or in a bulb of a longer cycle, and the page finds no lines for it: it is folded about the real line. Fewer iterations show more.',
    'cannot': 'This browser cannot make the ray-traced picture, the only picture the page has for a c of your own.',
    'threw': 'The page could not work out the lines of this c; the picture is the last c it could.',
    'unread': 'The page cannot read this as a number. Write it as -0.5044 + 0.5628i.'}
MAND = {'name': 'Mandelbrot', 'mand': 1, 'own': 3, 'test': None, 'formula': None, 'pages': None, 'space': None, 'cuts': None, 'ends': '',
        'about': 'The Mandelbrot solid: every point of space is taken as c = (x + y i, h) itself, and the path of 0 under step 2 is followed. A point is kept if 0 never leaves. '
                 'No quarter is made: the lines of step 1 belong to one c\'s middle bulb, and here every point has its own c. The flat page is the Mandelbrot set.',
        'rt': {'mand': True, 'lone': True, 'c': [0.0, 0.0], 'e': [1.0, 0.0], 'q': 1, 'hasL': False, 'hasA': False, 'L': 0.0, 'A': 0.0, 'bent': False, 'piece': False, 'open': [0.0, 0.0], 'turn': 0.0}}


def custom():
    """what the page's script needs of the row (CU)"""
    return {'name': CS.CUSTOM_NAME, 'c': list(CS.CUSTOM_C), 'box': list(CUSTOM_BOX), 'words': CUSTOM_WORDS}


def custom_row():
    """the row of a c of the reader's own: the flat fractal of c, small; x and y of c = x + y i, each on a slider and
    as a number between a - and a +; the increment of those two"""
    x0, x1, y0, y1 = CUSTOM_BOX; cx, cy = CS.CUSTOM_C

    def pick(f, name, lo, hi, v):
        return ('<span class="pick"><label for="c%s">%s</label><input type="range" id="c%s" min="%g" max="%g" step="0.001" value="%g" aria-label="%s of c, slider">'
                '<button type="button" class="st" id="c%sm" aria-label="%s less by the increment">&minus;</button><input type="number" id="c%sn" min="%g" max="%g" step="any" value="%g" aria-label="%s of c">'
                '<button type="button" class="st" id="c%sp" aria-label="%s more by the increment">+</button></span>') % (f, f, f, lo, hi, v, name, f, name, f, lo, hi, v, name, f, name)
    return ('<div class="custom" id="custom" hidden>\n<canvas id="cprev" width="140" height="100" role="img" aria-label="The flat fractal of this c"></canvas>\n<div class="cset">\n'
            + pick('x', 'x', x0, x1, cx) + '\n' + pick('y', 'y', y0, y1, cy) + '\n<label class="pick">Increment <select id="cstep">'
            + ''.join('<option%s>%s</option>' % (' selected' if v == '0.1' else '', v) for v in INCREMENTS) + '</select></label>\n</div>\n<p id="cnote" role="status"></p>\n</div>\n')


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


WARP_N = 400                          # how many places the page's table of the unswirl warp has along x


def warp(c, box):
    """the unswirl warp of a c that has a twist (unswirl.table), for the page: over the box of the plane the solid
    reaches (and 0.05 more), for each place how far off the place of the partner's plane lies that the warp carries
    onto it, as whole numbers of 16 bits (unit: what 1 of them is). Kept in cache."""
    import unswirl as UW
    bx, by = box[0] + 0.05, box[1] + 0.05; path = os.path.join(HERE, 'cache', 'formula_page_warp_%.6f_%.6f_%d_%.3f_%.3f.npz' % (c.real, c.imag, WARP_N, bx, by))
    if not os.path.isfile(path):
        xs, ys, T, bad = UW.table(c, (-bx, bx, -by, by), WARP_N); D = T - (xs[None, :] + 1j * ys[:, None]); os.makedirs(os.path.dirname(path), exist_ok=True)
        np.savez_compressed(path, xs=xs, ys=ys, D=D, bad=float(bad.mean()))
    Z = np.load(path); xs, ys, D = Z['xs'], Z['ys'], Z['D']; unit = float(max(np.abs(D.real).max(), np.abs(D.imag).max())) / 32767.0
    q = np.round(np.stack([D.real, D.imag], -1) / unit).astype('<i2')                  # (rows: y from below; along a row: x; then the two parts)
    return {'box': [float(xs[0]), float(ys[0]), float(xs[-1]), float(ys[-1])], 'n': [len(xs), len(ys)], 'unit': unit, 'data': base64.b64encode(q.tobytes()).decode('ascii')}


def rt(c, turn, own=False, table=False):
    """all the page's own formula (formula_rt.js) is given of a fractal: c, the direction of a straight spine, L,
    A, q (formula.measures), the places of the spine the quarters are measured on (formula.Chart; none where the
    fold is made about a straight line), where a quarter ends at the partings (formula.piece) their four lines,
    by how much the page across is opened (formula.opening), the angle the plate is rotated by, how far the solid
    reaches and how far off the first view's eye stands (reach).

    Where c has a twist (formula.family) all of these are its partner's, and with them: cw, the c's of the family;
    ct, c itself; own, the same numbers of c itself (own=True), for the rules before version 7; warp (table=True),
    the table of the unswirl warp (warp), for the rule of that name."""
    ct = complex(c); F = None if own else FM.family(ct); c = ct if F is None else FM.partner(ct)
    L, A, q = FM.measures(c); P = FM.piece(c); Ch = FM.line_chart(c) if P is not None else FM.chart(c); e = FM.spine_dir(c)
    op = FM.opening(c) if P is not None or Ch is None else (0.0, 0.0)             # (formula._kept_bent opens nothing)
    d = {'c': [c.real, c.imag], 'e': [e.real, e.imag], 'q': int(q), 'hasL': bool(np.isfinite(L)), 'hasA': bool(np.isfinite(A)), 'L': float(L) if np.isfinite(L) else 0.0,
         'A': float(A) if np.isfinite(A) else 0.0, 'bent': Ch is not None, 'piece': P is not None, 'open': [float(op[0]), float(op[1])], 'turn': float(turn)}
    if hasattr(op, 'a'): d.update(openA=[round(float(v), 6) for v in op.a], openB=[round(float(v), 6) for v in op.b], openK=FM.OPEN_N / FM.OPEN_R)      # (the opening for every distance from 0)
    d['side'] = int(FM.SIDE); d['lone'] = bool(FM.period(c) <= 1 and FM.LONE == 'none')
    if not own: d.update(reach(ct, turn))                                  # (c's own lines: the page measures how far that solid reaches)
    if F is not None: d.update(ct=[ct.real, ct.imag], cw=[round(float(v), 9) for v in np.c_[F[1].real, F[1].imag].ravel()], own=rt(ct, turn, own=True))
    if F is not None and table: d['warp'] = warp(ct, d['box'])
    if Ch is not None:
        d.update(n=len(Ch.z), half=float(Ch.half), long=float(Ch.long), reach=float(FM.PIECE_LIM if P is not None else L + (A if np.isfinite(A) else L)),
                 spine=base64.b64encode(np.c_[Ch.z.real, Ch.z.imag].astype('<f4').tobytes()).decode('ascii'))
    if P is not None:
        (_r, a1, b1), (_w, a2, b2) = FM.partings(c); a0, l0 = Ch.at(np.array([0.0])); flat = lambda z: [round(float(v), 6) for v in np.c_[z.real, z.imag].ravel()]
        d.update(lim=FM.PIECE_LIM, same=FM.SAME or 1e30, part=[flat(a1), flat(b1), flat(a2), flat(b2)], arm0=[float(a0[0].real), float(a0[0].imag), float(l0[0].real), float(l0[0].imag)])
    return d


def facts(c):
    """what the page says of a fractal's lines. Where c has a twist they are its partner's (formula.family): partner
    is that c, own the count of points of c's own cycle."""
    ct = complex(c); c = FM.partner(ct); e = FM.spine_dir(c); r = FM.root(c); L, A, q = FM.measures(c); P = FM.spine(c); name = lambda v, f: (f + ' %s ' + f + 'i') % (v.real, '+' if v.imag >= 0 else '-', abs(v.imag))
    bent = 'is straight' if P is None else 'is bent: it lies up to %.3f off that direction, and the root is %.4f from 0' % (np.abs((P * np.conj(e)).imag).max(), abs(r))
    d = {'c': name(ct, '%g'), 'e': '%.2f' % math.degrees(math.atan2(e.imag, e.real)), 'L': '%.4f' % L, 'A': '%.4f' % A, 'q': q, 'period': FM.period(c), 'bent': bent}
    if c != ct: d.update(partner=name(c, '%.8g'), own=FM.period(ct))
    return d


def page():
    import base as B
    data = {}; order = []
    for k, (name, c) in FM.FRACTALS.items():
        _T, _F, _st, fr, ep = grids(k); T, F, st = finer(k); nT, bT = skin(T, F, FINER[k] + 1); nF, bF = skin(F, T, FINER[k] + 1)
        a = FM.against(k); b = FM.against_space(k); d = facts(c); far = BOX[k][0]
        d.update(name=name, own=0, about=ABOUT[k], dims=list(T.shape), steps=[st, st, st], turn=math.atan2(ep.imag, ep.real), test={'n': nT, 'b': bT}, formula={'n': nF, 'b': bF},
                 pages=['%.3f' % v for v in a], space=['%.3f' % v for v in b], cuts=png64(os.path.join(FM.LOOKS, 'formula_against_%d.png' % k)),
                 ends='The grid of points ends %s from the middle bulb\'s middle, where the tool\'s own window ends: a flat face at the side of the picture is where the grid ends, not a part of the shape.' % (
                     '1.7 along the spine' if k == 0 else '%.1f' % far), rt=rt(c, math.radians(B.F[k]['angle']), table=True))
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
    data['mand'] = dict(MAND)
    html = PAGE.replace('/*RT*/', js).replace('/*FC*/', fc).replace('/*ROW*/', custom_row()).replace('/*CUSTOM*/', json.dumps(custom()))
    html = html.replace('/*ORDER*/', json.dumps(order)).replace('/*DATA*/', json.dumps(data, separators=(',', ':')))
    os.makedirs(os.path.dirname(OUT), exist_ok=True); open(OUT, 'w', encoding='utf-8').write(html)
    print('%s  %.2f MB' % (OUT, os.path.getsize(OUT) / 1e6)); return OUT


PAGE = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Part C: the test as one formula for space</title>
<meta name="claude:search" content="An interactive page for version 7 of a formula that extends the Mandelbrot set and the Julia sets of z squared plus c into space: the Basilica, the Rabbit, Twisted, San Marco, the Mandelbrot solid or any c of your own (disconnected ones too), ray traced on the graphics card with live sliders, an iterations box, colours by bulb, by page or by path, axes and a grid, and switches back to versions 6, 5, 4 and 1 and to the unswirl warp (the exact map that takes Twisted's swirl out, for comparison); with the rule written out, three cuts, and notes on the five tests the rule is built against (the Basilica, the Rabbit, Twisted, any c, the Mandelbrot solid): how version 7 gives a twisted fractal its partner and its twin so that Twisted's cells fit, and what that costs.">
<style>
:root{--ink:#1f2328;--grey:#6e7278;--line:#d9dce0;--blue:#3a7acc;--red:#d4482e;--paper:#fff;--soft:#f5f6f7}
*{box-sizing:border-box}body{margin:0;font:16px/1.5 "Segoe UI",Arial,"DejaVu Sans",sans-serif;color:var(--ink);background:var(--paper)}
main{max-width:1000px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:25px;line-height:1.25;margin:6px 0 4px}h2{font-size:18px;margin:30px 0 8px}
.status{color:var(--grey);margin:0 0 14px}.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}
.sep{width:1px;height:26px;background:var(--line);margin:0 4px}[hidden]{display:none!important}
button,select{font:inherit;padding:6px 13px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink);cursor:pointer}
select{padding:6px 8px}
button:hover{background:var(--soft)}button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
button:disabled{color:#b3b6ba;cursor:default;background:var(--paper)}
button:focus-visible,select:focus-visible,input:focus-visible{outline:2px solid var(--blue);outline-offset:1px}
/* the menus stay at the top of the page while it is scrolled */
#bar{position:sticky;top:0;z-index:5;background:var(--paper);margin:0 -16px;padding:6px 16px 6px;border-bottom:1px solid var(--line);font-size:14px}
#bar .row{margin:5px 0;gap:6px}#bar button,#bar select{padding:4px 9px}#bar .sep{height:22px;margin:0 2px}
#bar .lab{color:var(--grey)}
@media (max-height:640px),(max-width:640px){#bar{position:static}}
.num{display:inline-flex;align-items:center;gap:3px}
.num input,.custom input[type=number]{font:inherit;width:6.6em;padding:4px 6px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink);-moz-appearance:textfield;appearance:textfield}
.num input{width:4.6em}
input[type=number]::-webkit-outer-spin-button,input[type=number]::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
button.st{padding:4px 0!important;width:28px;text-align:center}
.custom{display:flex;flex-wrap:wrap;gap:4px 12px;align-items:center;margin:5px 0;padding:6px 8px;border:1px solid var(--line);border-radius:8px;background:var(--soft)}
.custom canvas{flex:0 0 auto;width:98px;height:70px;aspect-ratio:auto;cursor:default;border:1px solid var(--line);border-radius:6px;background:#fff}
.custom .cset{display:flex;flex:1 1 300px;flex-wrap:wrap;gap:6px 14px;align-items:center}.custom .pick{display:inline-flex;align-items:center;gap:4px}
.custom input{font:inherit;margin:0}.custom input[type=range]{width:190px;margin:0 4px}
.custom p{flex:1 1 100%;margin:0;color:#3a424b}
#cwait{position:absolute;left:0;top:0;right:0;bottom:0;margin:0;display:flex;align-items:center;justify-content:center;text-align:center;padding:20px 12%;background:#fafafa;font-size:17px}
#stage{position:relative;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fafafa;touch-action:none;margin:10px auto 0;max-width:max(420px,calc((100vh - var(--bar,150px) - 20px)*1.6))}
canvas{display:block;width:100%;height:auto;aspect-ratio:16/10;cursor:grab}canvas:active{cursor:grabbing}
#note{position:absolute;left:10px;bottom:8px;max-width:calc(100% - 20px);color:var(--grey);font-size:14px;pointer-events:none;background:rgba(250,250,250,.82);padding:1px 7px;border-radius:5px}
#key{position:absolute;right:12px;top:10px;font-size:14px;background:rgba(255,255,255,.85);padding:4px 9px;border-radius:6px;max-width:60%}
#key i{display:inline-block;width:11px;height:11px;border-radius:2px;margin:0 5px 0 10px;vertical-align:-1px}#key span{white-space:nowrap}
#line{min-height:3em;margin:10px 0 0}#about{margin:8px 0 0;min-height:3em}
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
<div id="bar">
<div class="row"><span id="fr" class="row" style="margin:0"></span><span class="sep"></span><span id="md" class="row" style="margin:0"></span></div>
/*ROW*/<div class="row" id="opts">
<span id="rtopts" class="row" style="margin:0" hidden><span class="lab" id="itlab">Iterations</span><span class="num" role="group" aria-labelledby="itlab"><button type="button" class="st" id="itm" aria-label="Fewer iterations">&minus;</button><input type="number" id="it" min="1" max="5000" step="any" value="80" aria-label="Iterations: how many steps a point is followed"><button type="button" class="st" id="itp" aria-label="More iterations">+</button></span>
<span class="sep"></span><label class="lab" for="colour">Colour</label><select id="colour"><option value="0">plain</option><option value="1">by bulb</option><option value="2">by page</option><option value="3">by path</option></select>
<span class="sep"></span><label class="lab" for="rule">Rule</label><select id="rule"><option value="7">version 7</option><option value="8">unswirl warp</option><option value="6">version 6</option><option value="5">version 5</option><option value="4">version 4</option><option value="1">version 1</option><option value="mirror">a mirror</option></select><span class="sep"></span></span>
<button id="axes" aria-pressed="false">Axes and grid</button><span class="sep"></span>
<button id="reset">Reset view</button><button id="top">From above</button><button id="sidev">From the side</button>
<span id="rtzoom" class="row" style="margin:0" hidden><button id="zin">Zoom in</button><button id="zout">Zoom out</button><button id="mid">To the middle bulb</button></span>
</div>
</div>
<p class="cap" id="about"></p>
<div id="stage"><canvas id="cv" width="1600" height="1000"></canvas><canvas id="rt" width="800" height="500" hidden></canvas><div id="key"></div><div id="note"></div><p id="cwait" hidden></p></div>
<p class="cap"><span id="rtstate"></span><span id="count"></span> <span id="ends"></span></p>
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
<li><b>Version 7: a point carries its twist as a weight. Test 3: Twisted's cells fit within 0.03.</b> <i>Why version 6 broke.</i> Round the spine lie the flat page's left half, the upright page's upper half, the flat page's right half and its lower half. The quarter turn lays the cell beside the upper half onto the right half. On the cell's wall to the right, the point it lays a point onto is that point's own image in the flat page: the wall fits for every c. On its wall to the left it is the point's mirror image in the spine: that wall fits only if what is followed from there on is the mirror image of c's fractal. Version 6 followed c itself, so it broke for every c whose fractal is not its own mirror image. <i>The family.</i> One round of z &middot; z + c scales and turns what lies beside the cycle 0 is drawn to, by a number m. A c whose m is not real has a twist. c(w) is the c of the same bulb of the Mandelbrot set whose round has Re m + i w Im m: c itself at w = 1, its <i>partner</i> at w = 0 (no twist: its fractal is its own mirror image as nearly as the Rabbit's is), its <i>twin</i> at w = -1 (the twist the other way). Near the middle bulb the twin's fractal is the mirror image of c's in the partner's spine: for Twisted, within 0.3 of 0, 0.076 of the places of either belong to one alone, where c against its own mirror image has 0.326. <i>The rule.</i> Step 1 is made about the partner's lines. A point carries a weight w, 1 at first; where it is laid down, w is multiplied by r (3 - r&sup2;) / 2, r being how far off its page the point stands over its height: 1 on the wall that fits, -1 on the wall that needs the mirror image, 0 on the page. Step 2 adds c(w). So a cell holds the whole family between its walls: c on one wall, the twin on the other, the partner on the page. A point that is never laid down keeps w = 1: the flat page is c's own fractal, and so is the body over it up to the first wall. A c without a twist (the Basilica, the Rabbit, San Marco, every centre, every c on the real line) is version 6's solid, place for place. <i>Measured</i>, as the share of kept points on the walls that one side alone keeps (version 6 in brackets): Twisted 0.030 (0.100), its worst wall 0.093 (0.486); half way to Twisted 0.015 (0.056); c = -0.08 + 0.70i 0.009 (0.055); c = -1 + 0.1i 0.007 (0.061); c = 0.6i 0.000 (0.248); Twisted's centre 0.011 (0.011). <i>One bulb alone, or dust:</i> c(w) = Re c + i w Im c. The twin is the conjugate of c, whose fractal is the mirror image of c's place for place, so those cells fit exactly: the flat faces of a c on the line of i are gone. <i>What it costs.</i> The upright page and the page across of a c with a twist show its partner's fractal, not its own, and they stand on the partner's spine, the straight line through 0 and the two roots. The tool's test stands its pages on c's own bent spine, which leaves 0 forty degrees from that line for Twisted: the table's numbers for Twisted's upright page and page across (0.285, 0.514) no longer compare the same pages. Of the test's places in space the formula keeps 0.990, and 1.7 times as many besides: the partner's bulbs are fatter than Twisted's. What is left on the walls (0.030) is that the twin is a mirror image only nearly: where three or more bulbs meet, they stand in one order round the meeting place, and a mirror image has the other order. A c whose fractal is dust and whose partner's is not (c = -1 + 0.3i: the partner is the Basilica) keeps a body beside its standing pages, bounded where c(w) leaves the Mandelbrot set, though its flat page is dust. <i>Test 4, in part.</i> Nothing jumps where c leaves the big heart or the Basilica's bulb, on the real line or off it. Where c leaves a bulb that does not lie on the real line (the Rabbit's) the lines jump from that bulb's partner to the real line. <i>Test 5 waits</i>: the Mandelbrot solid of this page is still step 2 alone.</li>
<li><b>The unswirl warp (Rule: unswirl warp), built beside version 7 for comparison.</b> <i>What it is.</i> The flat fractal of a c with a twist is its partner's flat fractal warped: one map W of the plane, one place to one place, carries the partner's flat formula onto c's, W(z · z + c0) = W(z) · W(z) + c. It is angle-true outside the fractal; inside a bulb it winds the bulb round its cycle point. The rule uses that map at every height alike: a point (z, h) is kept where the partner's version 6 keeps (W<sup>-1</sup>(z), h). <i>What it gives</i> (Twisted). The flat page is Twisted's own fractal (0 of 90,000 places differ with the map itself; 8 as this page reads it from its table), nothing is torn, and the cells fit as the partner's do: 0.012, the worst wall 0.050 (version 7: 0.030 and 0.093; version 6: 0.100 and 0.486). <i>What it costs.</i> Inside Twisted's bulbs the map stretches every small circle 16 to 1, and no map that takes this swirl out stretches less than 14 to 1. A place 0.8 of the way out of a bulb lands 0.08 of the way out of the partner's bulb, so nearly all of a bulb's floor gets the height of the partner's bulb at its top: the bulbs are flat-topped terraces with fluted cliffs, as high as they are wide. With the partner whose bulbs are as thin as Twisted's (multiplier 0.816 in place of 0.095) the map only turns, stretches 53 to 1, and the bulbs come out as blades wound round the cycle's points. This page holds the map for Twisted alone; for a fractal with no twist the rule is version 6, and a c of your own with a twist is shown by version 7.</li>
<li><b>Version 6 (Rule: version 6): five tests in order. The first two pass, the third does not.</b> The rule is built against five tests, each of which adds one thing to the one before, and a later test is not worked on while an earlier one fails. <i>1, the Basilica</i>, its own mirror image in the spine and in the arm: the upright page and the page across carry the flat picture's bulbs with their own bulbs, and the bulbs between the pages are round, not stretched. <i>2, the Rabbit</i>: the same where the spine is not the real line. <i>3, Twisted</i>: the same where the fractal is not its own mirror image in its spine. <i>4, any c</i>: the same, with no jump as c enters the Mandelbrot set. <i>5, the Mandelbrot solid.</i> <i>Test 1: step 2 is the square of the sphere.</i> z &middot; z + c takes a small round patch of the flat page to a round patch. Part B's step does not do that off the page: beside the height's own scale it shears, and a ball at the edge of the flat cell (35 degrees above the plane) lands 3.0 times as long as it is thick. Version 5 set the length right and kept the shear. The new step squares the distance from 0 and squares the direction on the sphere of directions: one scale along the line from 0, one for every direction across it, no shear. On the Basilica's skin between its pages a small round patch is scaled, over six steps, 1.12 times as much one way as the other (nine places in ten below 1.22); version 5 has 1.18 (1.30), versions 1 to 4 have 1.34 (1.69). For c = 0 the solid is the ball of radius 1 with the quarters made: of 200 000 points none is kept outside it and none within 0.999 of 0 is lost. The flat page is z &middot; z + c, place for place. <i>Test 2: a quarter beside the upright's end.</i> Above the Rabbit's top, where the upright page and the page across meet, one cell made its quarter and the other did not (the place it is laid onto lies beyond the arm's end): a slab with flat faces stood there. Beside the page across, nearer the upright than the arm, only the point's own place must now lie beyond no end. On those two planes one side alone kept 0.036 and 0.040 of the kept points; it keeps 0.019 and 0.002, and all eight planes 0.007. A cut square to the Rabbit's spine is round. <i>Test 3 fails.</i> Of each pair of planes two cells share one fits (0.000 to 0.004 for Twisted) and one breaks: 0.185, 0.485 and 0.486 for Twisted. The next note says why no change to step 2 and no other quarter closes them. <i>Test 4, in part.</i> Version 5 made no quarter for a c with one bulb alone or for dust, so the solid jumped wherever c enters a bulb. Version 1's rule is back: such a c is folded about the real line, everywhere. Along the real line there is no jump now. Off it there is: the bulb that c enters has a spine of its own, which is not the real line, and a c with one bulb alone off the real line has flat faces, which is test 3's fault again. <i>Test 5 waits.</i> The Mandelbrot solid of this page is step 2 alone, not the formula's own.</li>
<li><b>Version 5 (Rule: version 5): c = 0 a ball by its length alone, and no quarter for a c without lines.</b> Version 6 keeps the ball and takes the second change back. <i>Why c = 0 was not a ball.</i> It was the formula, not a fault of the picture. Part B's step takes the height to |h| &middot; (2|z| + |h|), and |z|&sup2; + |h| &middot; (2|z| + |h|) is (|z| + |h|)&sup2;: the step squares |z| + |h|, not the distance from 0. For c = 0 it keeps |z| + |h| &le; 1, two cones base to base, and step 1 turned that body onto three pages: pieces of three such bodies that meet in creases. Every bulb's body had that pointed shape. <i>The change.</i> Step 2's point keeps its direction and is given the length |z|&sup2; + h&sup2;, the old length squared. On the flat page nothing changes. For c = 0 the solid is the ball of radius 1: of 200 000 points none is kept outside it and none within 0.999 of 0 is lost. <i>The flat faces for a c on the line of i.</i> Versions 1 to 4 gave a c with one bulb alone (a cycle of 1: the big heart of the Mandelbrot set) a quarter about the real line. Off the real line that fractal is not its own mirror image in it, so the cells of step 1 did not fit, and each misfit is a flat face: on the planes two cells share, one side alone kept 0.042 of the points for c = 0.3i, 0.077 to 0.170 for c = 0.2 + 0.3i, 0.615 to 0.680 for c = 0.6i. A c with one bulb alone has no chain of bulbs: nothing ends a spine and nothing stands on an arm, so there is nothing for a quarter to stand up. Version 5 makes none there (0.000, 0.000, 0.006), and none for a c whose fractal is dust, which the page now shows as well. <i>What it costs.</i> For a real c with one bulb alone the upright page was a copy of the flat page; it is a smooth body's cut now. The solid jumps where c leaves the heart: the quarters appear with the chain of bulbs. Against the test the pages stand as they did (the table), and space falls: the Basilica 0.660 for 0.841, the Rabbit 0.700 for 0.875, Twisted 0.648 for 0.689. The test's bodies are the cones: the formula keeps 0.995, 0.987 and 0.894 of the test's places and half as many again besides (0.51, 0.41, 0.38 of the test's count), the round of each body. Rule: version 4 above the ray-traced picture shows the solid before.</li>
<li><b>Version 4: version 1 with two changes.</b> Version 1 showed one fault: off the centre of its bulb of the Mandelbrot set (Twisted) the page across was cut off flat along its diagonals, half way between the arm and the upright. <i>First, both cells of the page across lay a point onto the same side of the arm.</i> The cell near the arm and the cell near the upright meet on those diagonals, |y| = |h|. Version 1's two quarters gave (h, h, -x) and (h, -h, -x) there: a place and its mirror image in the spine, one shape only where the fractal is its own mirror image. Now they give (h, h, -x) and (-h, -h, x): a place and its partner through 0. z&middot;z + c takes a place and its partner to one place, for every c. <i>Second, after step 2 the height is a size</i>, |h| &middot; (2|z| + |h|), never negative. Version 1 kept h's sign through step 2, so two points that came to one place at heights +h and -h took different quarters at their next turn, (x, -h, y) and (x, h, y), the two sides of the spine. That broke the solid on planes where step 1 itself fits, and it is why the first change alone was not enough (Twisted: 0.243 to 0.199 of the points on the planes that two cells share). Measured on those planes, as the share of kept points that one side alone keeps: the two diagonals of the page across 0.000 for every c, where version 1 had 0.018 for the Rabbit, 0.088 half way to Twisted (c = 0.26845 + 0.54255i under Custom), 0.221 for Twisted and 0.111 for c = -0.08 + 0.70i. All eight planes together: the Rabbit 0.007 for 0.017, half way 0.045 for 0.094, Twisted 0.084 for 0.243. The solid is now its own image under (z, h) to (-z, -h) for every c: of 200 000 points round Twisted's middle bulb none differs from its partner, where 4955 did in version 1. A c on the real line is its own mirror image in every line, so the Basilica and San Marco are the same solids as before, place for place; the Rabbit's page across changes on 0.007 of a cut's places, Twisted's on 0.040. Against the test Twisted's upright page shares 0.767 where version 1 had 0.709, its page across 0.695 for 0.715, space 0.689 for 0.681. Rule: version 1 above the ray-traced picture shows the old rule. (The numbers of this note are version 4's; the points of Formula and the three cuts above are version 5's.)</li>
<li><b>The page across is opened, so that the 45 bulb comes once.</b> The page across is the flat page's quarter about the arm, used four times: 45 degrees either side of the arm. But the bulb that hangs half way round from the arm's end to the spine's end does not hang at 45 degrees of the flat page: the Basilica's hangs at 48.55 degrees from the spine, San Marco's at 59.12, the Rabbit's at 51.13. A quarter rotated as it is holds that bulb and 3.55 (14.12, 6.13) degrees more, and the page across shows the bulb twice, either side of each diagonal. The quarter is opened by that angle: nothing on the arm, all of it on the diagonal, less off the page. The test shows one bulb too, by moving both onto the middle between them.</li>
<li><b>Beyond the 45 bulb's place the opening follows that bulb.</b> The diagonal is where the quarter about the arm and the quarter about the upright meet: each shows the flat page up to one line, and the other shows the same again, mirrored. With one angle for every distance that line is the straight line from 0 through the bulb's place. The bulb does not stand along it: the Basilica's leans 4 degrees towards the arm, its far end lies at 49.5 degrees, not 48.55. So the far end and the small bulb on it lay on one side of the line and came twice: one bulb with two ends side by side. The bulb's own spine is the line that one round takes onto the arm's line, as the arm is the line a round takes onto the spine. The opening is now read off that line for every distance from 0, so the bulb's spine lies on the diagonal and each quarter shows one half of the bulb. For c = -1.3107 (a cycle of 4) the chain of bulbs on the 45 bulb's end came as two chains that parted; it is one now.</li>
<li><b>A quarter ends at the lines that part the middle bulb from what hangs on its ends.</b> Before, it ended at straight lines 180/q degrees from the bulb's line, seen from the line's end (q bulbs meet there). For q = 2 that is no end at all, so the Basilica was folded everywhere and carried bulbs all along its pages. For the Rabbit (60 degrees) and Twisted (45) the straight lines ran through what hangs on the middle bulb itself and cut it off: the Rabbit's page across was a bare eight-sided shape. Folding everywhere is no way out for them: a quarter fits the flat part beside it only where the flat picture is the same on both sides of the line it is made about, which holds for the Basilica's whole picture and for the Rabbit's middle bulb with what hangs on it, not for the Rabbit's whole picture (its skin turns to dust). The lines that leave an end between its bulbs and cross no bulb are the border that the fractal itself has.</li>
<li><b>No quarter where the place is not measured back as itself.</b> Twisted's bulbs wind into the points where they meet, and its spine with them. A point high above such an end was laid down far to the side of the spine, onto a place that another part of the spine is nearer to: thin blades stood over the roots. A quarter is made only where the place it lays the point onto has the same x and y when it is measured again.</li>
<li><b>The skin between the three lines is not bare.</b> The formula's body has lobes there (the red of "Both"; the last column of the table). A step without a jump cannot leave them out: next to a bulb's 45 bulb the step is one to one onto the surroundings of the next bulb's 90 bulb, where that bulb's line across rises.</li>
<li><b>Twisted's spine is bent, and the fold is made about it as it is.</b> Twisted's c is not the centre of its bulb of the Mandelbrot set: 0 does not come back to 0, and the spine leaves 0 at 133 degrees, where the direction that 0's path alone gives (conj(D)) points to 78 and the root lies at 93. The spine is found from c alone, as the straight line of the bulb laid out as a round disc; it lies within 0.0002 of the spine the tool draws by warmth. Measured with the rule for a quarter's end that the formula had before this one: folded about the straight line along conj(D), the formula and the test share 0.557 of what either keeps; about the straight line along the spine's direction at 0, 0.625; about the bent spine, 0.739 (the table has today's number). The tool's own two ways of rotating (approaches 1 and 3) share 0.785 there.</li>
<li><b>Three planes still break, one about each line, and no step of this kind closes them.</b> Round the spine lie four half pages: the flat page's left half, the upright page's upper half, the flat page's right half, the upright page's lower half. Step 1 leaves the flat part alone, so beside the left half the solid is what part B makes of the left half, and beside the right half what it makes of the right half. A quarter turn fills the cell between them with one of the two, turned. On one side that cell meets the half it shows and fits (0.000 to 0.010). On the other it meets the other half: they fit only where one is the mirror image of the other in the spine. The same holds about the arm and about the upright. For a c on the real line every such mirror is the fractal's own (the Basilica, San Marco). Where c is the centre of its bulb of the set it nearly is: on those three planes one side alone keeps 0.011 to 0.027 for the Rabbit and 0.021 to 0.049 for Twisted's centre (c = 0.2819 + 0.5301i: set it under Custom). Off the centre the round turns the bulb about a point that is no longer 0, and the bulbs that hang on it wind one way: half way to Twisted 0.068 to 0.276, Twisted 0.185 to 0.486 (version 4: 0.243 to 0.468). Each such break is a flat face, and it repeats on every scale. Twisted's c lies far off its centre: the round's multiplier there has size 0.82 (0 at a centre, 1 where the bulb splits into four), and its arm lies 53 degrees from the spine, not 90.</li>
<li><b>What was tried against it.</b> <i>A mirror in place of the turn</i> (the ray-traced picture has it: Rule, a mirror; the numbers here were measured with version 4's step 2). A point is laid down by the mirror in the plane its cell shares with the next cell; that plane's points stay where they are, so the cells fit for every c (0.003 and less). The break moves onto the pages: a point just left of the upright page is laid onto the flat page's left half, a point just right of it onto the right half, and the page's two faces are two pictures (they differ on 0.06 of the Rabbit's upright page, on 0.31 of Twisted's and 0.46 of its page across). Where one face has a bulb and the other has none, the bulb is cut off flat. Against the test the mirror stands as the turn does: the Rabbit 0.874 for 0.875 of space, Twisted 0.696 for 0.689. <i>The turn measured on the bulb's own rays</i>, laid out so that a ray and its mirror partner are mirror images: the Rabbit 0.006, Twisted's centre 0.008, Twisted 0.114; it needs a table for every c and is not in this page. <i>The turn made larger or smaller</i> until the solid's corner on one diagonal comes onto the next: Twisted 0.215. <i>Measuring the fold along the arm as it lies</i> (a sheared measure): the skin is smoother and has holes. <i>Version 3</i>, the page across through the arm as it lies and straight up, turned in the arm's own frame and opened from the arm: on its own walls it breaks as often as version 1 (Twisted 0.220 for 0.248 of the pairs of points either side; version 4 0.146), and opened by 17 and 23 degrees Twisted's page across lost its bulbs with its straight cuts. <i>A page across that leans</i>, through the arm's end as the flat page shows it and as the upright page shows it: with the height a size it breaks least of all (Twisted 0.088), because it has least to break: broad smooth faces with few bulbs. <i>Version 2</i>, a closed form in place of the tables with a mirror for the turn: every bulb off a fold line came twice. <i>For the ball: the square of |z| + i h</i>, taken in the upright half plane over z (the step of the usual bulb in space). c = 0 is a ball and the Basilica's bodies are round, but a point higher than it is far from the upright comes down again on the other side: spikes on the Rabbit, a cloud of dust for Twisted. The same with such a point sent straight up: it holds, with stripes on the Rabbit's top. <i>A quarter for one bulb alone with a round step</i>: flat plates through c = 0.3i and 0.6i. <i>An angle about the spine made three times as large</i>, which would lay both half pages onto their own halves with no jump: every bulb comes pleated, or the skin turns to dust.</li>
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
const MODES=[["formula","Formula","The formula's solid, as lit points on a grid"],["test","Test","The test's solid (slides 7 and 8), as lit points on a grid"],["both","Both","Both solids in one place: where they differ"],["rt","Ray-traced","The formula asked anew for every point of the picture: zoom in, colours, iterations"]];
const LINES={formula:"The formula's solid: every point of space followed by the one step. The vertical bulbs and the lines across are there without a bulb being looked up.",
  test:"The test's solid (slides 7 and 8): part B's test, and a point that fails it is rotated a quarter about a line of the bulb under it and asked again. Each bulb's lines are looked up.",
  both:"Both solids in one place. Red: skin of the formula's solid where the test has nothing. Blue: skin of the test's solid where the formula has nothing. Plain: where they agree.",
  rt:"The formula, asked anew for every point of the picture: a ray from the eye is walked until it comes to a point the formula keeps. Nothing of the shape is stored, so the view can be made as small as the graphics card's numbers allow (7 digits: about 1/2000 of the whole). A coarse picture comes at once and is sharpened while the view stands still. More iterations take away the points that leave later: that is what shows as finer detail far in."};
const NOTES={pts:"Drag to turn. Wheel, pinch or double-click: zoom in on the place under the pointer (shift-double-click: out).",
  rt:"Drag to turn about the middle of the picture (after Reset view: about 0). Wheel, pinch or double-click: zoom in on the place under the pointer (shift-double-click: out). Shift-drag or right-drag: move."};
const TINTS=["","Colour: each bulb of the flat fractal has its own; a point that is laid down takes the colour of the bulb it is laid onto, so an upright bulb and its flat twin share one.",
  "Colour by the first quarter a point is given.","Colour by how near to 0 the point's path comes."];
const Q=new URLSearchParams(location.search);
let cur=DATA[Q.get("f")]?Q.get("f"):ORDER[0], mode=Q.get("m")||"formula", view={az:0,el:0.66,zoom:1,T:[0,0,0]}, bufs={}, gl, prog, loc={}, pending=false, rtOK=null, wait=false;
let steps=80, dustAdd=5, axes=false, colour=0;      // steps: the iterations of a fractal that has an inside; dustAdd: for dust, how many more than 0 takes to leave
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
   "vec3 base=mix(vec3(0.80,0.77,0.70),mark,tint*fl);col=tint>1.5?mark:base*l;}";
  const fs="precision mediump float;varying vec3 col;void main(){gl_FragColor=vec4(col,1.0);}";
  function sh(t,s){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o));return o;}
  prog=gl.createProgram();gl.attachShader(prog,sh(gl.VERTEX_SHADER,vs));gl.attachShader(prog,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(prog);gl.useProgram(prog);
  for(const n of ["rx","ry","rz","mid","st","sc","ps","tint","mark"])loc[n]=gl.getUniformLocation(prog,n);loc.p=gl.getAttribLocation(prog,"p");loc.fl=gl.getAttribLocation(prog,"fl");loc.nr=gl.getAttribLocation(prog,"nr");
  gl.enable(gl.DEPTH_TEST);gl.clearColor(0.98,0.98,0.98,1);return true;}
function size(){const r=cv.getBoundingClientRect(),d=Math.min(2,window.devicePixelRatio||1),w=Math.max(320,Math.round(r.width*d)),h=Math.round(w*0.625);
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}}
function ask(){if(!pending){pending=true;requestAnimationFrame(()=>{pending=false;draw();});}}
// the three lines through 0 and the grid of the flat page, as rows of points in the places of the points' grid: the
// grid's x runs along the spine, so the real line lies at the angle D.turn - D.rt.turn to it
function lines(k){const key=k+"lines";if(bufs[key])return bufs[key];const D=DATA[k],ph=D.turn-D.rt.turn,c=Math.cos(ph),s=Math.sin(ph),m=[0,1,2].map(i=>(D.dims[i]-1)/2),out=[],parts=[];
  const far=[0,1,2].map(i=>D.dims[i]*D.steps[i]/2+0.15),put=(x,y,h)=>out.push(m[0]+(x*c+y*s)/D.steps[0],m[1]+(y*c-x*s)/D.steps[1],m[2]+h/D.steps[2]);
  const R=Math.ceil(Math.max(far[0],far[1])*2)/2;for(let g=-R;g<=R+1e-9;g+=0.5)for(let i=0;i<=500;i++){const t=-R+2*R*i/500;put(g,t,0);put(t,g,0);}parts.push(out.length/3);
  for(let a=0;a<3;a++){for(let i=0;i<=900;i++){const t=-far[a]+2*far[a]*i/900;put(a===0?t:0,a===1?t:0,a===2?t:0);}parts.push(out.length/3);}
  const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(out),gl.STATIC_DRAW);return bufs[key]={b:b,parts:parts};}
async function draw(){if(!gl||mode==="rt")return;size();const D=DATA[cur],k=cur,m=mode;if(!D[m==="both"?"formula":m])return;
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
  if(axes){const L=lines(k),w=cv.width/900;gl.bindBuffer(gl.ARRAY_BUFFER,L.b);gl.vertexAttribPointer(loc.p,3,gl.FLOAT,false,12,0);gl.disableVertexAttribArray(loc.fl);gl.disableVertexAttribArray(loc.nr);
    gl.vertexAttrib1f(loc.fl,1);gl.vertexAttrib3f(loc.nr,0,0,0);gl.uniform1f(loc.tint,2);
    [[0.62,0.64,0.68],[0.83,0.24,0.16],[0.16,0.58,0.26],[0.20,0.42,0.86]].forEach((col,i)=>{gl.uniform1f(loc.ps,i?Math.max(2,2.6*w):Math.max(1,1.2*w));gl.uniform3fv(loc.mark,new Float32Array(col));
      gl.drawArrays(gl.POINTS,i?L.parts[i-1]:0,L.parts[i]-(i?L.parts[i-1]:0));});}
  $("count").textContent=got.map((g,i)=>(sets[i][0]==="test"?"The test ":"The formula ")+g.n.toLocaleString("en")+" points of skin").join(", ")+".";}
function press(box,val){for(const b of box.children)if(b.tagName==="BUTTON")b.setAttribute("aria-pressed",b.dataset.v===val?"true":"false");}
function rtState(s){window.RTSTATE=s;const z=s.zoom;$("rtstate").textContent="Seen "+(z>=100?Math.round(z):z>=10?z.toFixed(1):z.toFixed(2))+" times as large"+(s.end?" (as far in as the numbers go)":"")+(s.done?".":s.coarse?", coarse picture.":", sharpening.");}
// a button that is held goes on: once, and after a moment ten times a second (a key on it: once)
function hold(b,fn){let t=0,i=0;const stop=()=>{clearTimeout(t);clearInterval(i);t=i=0;};
  b.addEventListener("pointerdown",e=>{if(e.button!==0||b.disabled)return;stop();fn();t=setTimeout(()=>{i=setInterval(fn,100);},420);});
  for(const n of ["pointerup","pointerleave","pointercancel","blur"])b.addEventListener(n,stop);b.addEventListener("click",e=>{if(e.detail===0)fn();});}
// ---------------------------------------------------------------- the iterations: how many steps a point is followed
// A fractal that falls to dust keeps no point for ever: 0 itself leaves after D.esc steps. For it the count is D.esc
// and a few more (dustAdd), so it follows c; what is typed for such a c is kept as that "few more".
function effSteps(){const D=DATA[cur];return D&&D.typed&&D.esc>0?Math.max(2,Math.min(5000,D.esc+dustAdd)):steps;}
function itSet(n){n=Math.round(parseFloat(n));if(isNaN(n)){$("it").value=String(effSteps());return;}n=Math.max(1,Math.min(5000,n));const D=DATA[cur];
  if(D&&D.typed&&D.esc>0)dustAdd=n-D.esc;else steps=n;$("it").value=String(effSteps());if(rtOK){RT.rounds(effSteps());if(D.typed||D.mand){D.cuts=null;cutShow();cutsLater();}}}
function itStep(dir){const n=effSteps(),g=dir>0?n:n-1,k=g<20?1:g<200?10:g<2000?100:500;itSet(n+dir*k);}
// ---------------------------------------------------------------- a c of the reader's own
// own: the row is open (the button Custom is pressed). cust: its c = x + y i; key: the c that DATA.typed was worked out
// for; state: idle, asked (the working out is under way), failed (why); esc: after how many steps 0 leaves (0: it
// stays); inc: what one press of - or + adds. job: a c is being worked out; the c the row has when the answer
// comes is asked next, so a slider that is dragged is followed as fast as the working out goes.
let own=false, fcw=null, fcurl=null, fcn=0, waiting=null, job=null, cutT=0;
const cust={x:CU.c[0],y:CU.c[1],key:"",state:"idle",why:"",esc:0,inc:0.1};
function cKey(){return cust.x+","+cust.y;}
function cHas(){return !!DATA.typed&&cust.key===cKey()&&rtOK!==false;}
function cBox(v,lo,hi,was){v=parseFloat(v);return isNaN(v)?was:Math.max(lo,Math.min(hi,Math.round(v*1e9)/1e9));}
function cFields(x,y){$("cx").value=String(x);$("cxn").value=String(x);$("cy").value=String(y);$("cyn").value=String(y);}
function escOf(cx,cy){let x=0,y=0,t;for(let n=1;n<=4000;n++){t=x*x-y*y+cx;y=2*x*y+cy;x=t;if(x*x+y*y>16)return n;}return 0;}
// the flat fractal of c = cx + cy i, small (as the slides draw it): the places that stay are dark
function cDraw(cx,cy){const pv=$("cprev"),g=pv.getContext("2d"),w=pv.width,h=pv.height,im=g.createImageData(w,h);let x,y,t,n;
  for(let py=0;py<h;py++)for(let px=0;px<w;px++){x=(px+0.5-w/2)*3.6/w;y=(h/2-py-0.5)*3.6/w;
    for(n=0;n<90;n++){t=x*x-y*y+cx;y=2*x*y+cy;x=t;if(x*x+y*y>16)break;}
    const v=n>=90?38:255-Math.min(84,n*4),i=(py*w+px)*4;im.data[i]=v;im.data[i+1]=v;im.data[i+2]=n>=90?46:v;im.data[i+3]=255;}
  g.putImageData(im,0,0);}
// what the row says, and the words over the picture while the page has no picture of a c of the reader's own yet
function cShow(){const W=CU.words,T=DATA.typed;let t;
  if(rtOK===false)t=W.cannot;
  else if(cust.state==="failed")t=cust.why;
  else if(cust.esc>0)t=W.dust.split("@").join(String(cust.esc));
  else if(cHas()&&T.period===0)t=W.thin;
  else if(!T)t=W.working;
  else t=W.idle;
  $("custom").hidden=!own;$("cnote").textContent=t;
  const off=own&&(rtOK===false||!T);$("cwait").hidden=!off;$("cwait").textContent=off?t:"";return off;}
// FC.derive on a thread of its own, so the page does not stand still (where a page cannot have one: here, a moment later)
function derive(c,done){const n=++fcn,here=()=>{let r=null;try{r=FC.derive(c);}catch(e){console.error(e);}return r;};
  if(fcw===null){try{if(!fcurl)fcurl=URL.createObjectURL(new Blob([$("fcsrc").textContent,
      "\nonmessage=function(e){var r=null;try{r=FC.derive(e.data.c);}catch(x){}postMessage({n:e.data.n,r:r});};"],{type:"text/javascript"}));fcw=new Worker(fcurl);
    const lost=()=>{const w=waiting;waiting=null;if(fcw)fcw.terminate();fcw=false;if(w){clearTimeout(w.t);w.done(w.here());}};
    fcw.onmessage=e=>{const w=waiting;if(w&&e.data.n===w.n){clearTimeout(w.t);waiting=null;w.done(e.data.r);}};fcw.onerror=lost;fcw.lost=lost;}catch(e){fcw=false;}}
  if(fcw){waiting={n:n,done:done,here:here,t:setTimeout(()=>{if(waiting&&waiting.n===n)fcw.lost();},45000)};fcw.postMessage({n:n,c:c});}
  else setTimeout(()=>{if(n===fcn)done(here());},30);}
// the row's c is worked out and shown (now: at once and here, for --check). The picture of the c before stays until then.
function cAsk(now){if(rtOK===false){show();return;}
  if(cHas()){cur="typed";show();return;}
  if(job){cShow();return;}
  const key=cKey(),c=[cust.x,cust.y],sw=own&&!!DATA.typed&&cur!=="typed";job=key;cust.state="asked";
  if(sw){cur="typed";mode="rt";}if(sw||!DATA.typed)show();else cShow();        // (Custom pressed anew: the picture of the c before, or the words, until this c is worked out)
  const got=r=>{job=null;
    if(!r||!r.ok){if(key===cKey()){cust.state="failed";cust.why=r&&r.why?r.why:CU.words.threw;}}
    else{if(rtOK)RT.forget("typed");const f=r.facts,bent=f.bent.indexOf("is bent")===0,esc=escOf(c[0],c[1]);
      DATA.typed=Object.assign({name:"c = "+f.c,typed:1,own:2,test:null,formula:null,pages:null,space:null,cuts:null,ends:"",rt:r.rt,esc:esc,
        about:"c = "+f.c+": "+(esc>0&&f.partner?"0 leaves after "+esc+" steps: the fractal is disconnected, and the picture shows the points kept for the count under Iterations. ":"")+
          (f.partner?"It has a twist, so step 1 is made about the lines of its partner, c = "+f.partner+" (the twist taken out), and the upright page and the page across show the partner's fractal. The partner: ":"")+(f.period>1?"a cycle of "+f.period+(f.q>1?", "+f.q+" bulbs meet at each end":", the middle bulb hangs on no other bulb of its cycle")+"; the spine is "+(bent?"bent":"straight")+
            ". Worked out by this page from c alone"+(r.rt.piece||(!bent&&f.q%2===0)?"":" (the lines that part the middle bulb from what hangs on its ends were not found: a quarter ends at straight lines instead)")+"."
          :f.period===1?"a cycle of 1: one bulb alone, no chain of bulbs, so nothing ends a line. The quarter is made everywhere, about the real line (Rule, version 5: no quarter)."
          :esc>0&&!f.partner?"0 leaves after "+esc+" steps. The fractal is disconnected and has no bulbs. The quarter is made everywhere, about the real line: the picture shows the points kept for the count under Iterations."
          :f.partner?"0 leaves, or settles on no cycle of at most 64 points: no lines. The quarter is made everywhere, about the real line."
          :"0 stays, but settles on no cycle of at most 64 points. No lines are found: the quarter is made everywhere, about the real line.")},f);
      ownLines();cust.key=key;if(key===cKey())cust.state="idle";if(own){cur="typed";mode="rt";}}
    show();if(own&&key!==cKey()&&cust.state!=="failed")cAsk(now);};
  if(now){let r=null;try{r=FC.derive(c);}catch(e){console.error(e);}got(r);}else derive(c,got);}
// another c in the row: the small picture at once, the big one as soon as the c is worked out
function cSet(x,y,now){const B=CU.box;x=cBox(x,B[0],B[1],cust.x);y=cBox(y,B[2],B[3],cust.y);
  if(x!==cust.x||y!==cust.y||cust.state==="failed"){cust.x=x;cust.y=y;cust.state="idle";cust.why="";}
  cFields(x,y);cDraw(x,y);cust.esc=escOf(x,y);if(own)cAsk(now);else cShow();}
// a c given as one text (the page's address: ?c=-0.5044+0.5628i; --check): into the row, and worked out
function typed(text,now){const c=FC.parse(text);own=true;
  if(!c){cust.state="failed";cust.why=CU.words.unread;show();return false;}
  cSet(c[0],c[1],now);return now?cHas():true;}
// the three pages through 0 of a typed c or of the Mandelbrot solid, asked of the page's own formula -> a picture
function pagesOf(d,rounds){const n=360,gap=6,lim=d.mand?2.1:d.hasL?Math.max(0.25,Math.min(1.2,2.2*d.L)):1.6,c=el("canvas",{width:3*n+2*gap,height:n}),g=c.getContext("2d");g.fillStyle="#fff";g.fillRect(0,0,c.width,n);
  for(let pl=0;pl<3;pl++){const u=RT.cut(pl,lim,n,d.e,rounds),im=g.createImageData(n,n);
    for(let y=0;y<n;y++)for(let x=0;x<n;x++){const v=u[(n-1-y)*n+x]?40:245,o=4*(y*n+x);im.data[o]=im.data[o+1]=im.data[o+2]=v;im.data[o+3]=255;}g.putImageData(im,pl*(n+gap),0);}
  return {src:c.toDataURL("image/png"),wide:String(parseFloat((2*lim).toFixed(2)))};}
// ... made when the picture has stood still for a moment (a slider that is dragged does not wait for them)
function cutsLater(){clearTimeout(cutT);cutT=setTimeout(()=>{const D=DATA[cur];if(!D||!(D.typed||D.mand)||D.cuts||mode!=="rt"||!rtOK||!RT.able())return;
  if(job||(D.typed&&own&&!cHas())){cutsLater();return;}
  const pg=pagesOf(D.rt,effSteps());D.cuts=pg.src;D.wide=pg.wide;cutShow();},350);}
function cutShow(){const D=DATA[cur],im=$("cuts");if(D.cuts)im.src=D.cuts;im.style.opacity=D.cuts?"1":"0.3";
  $("cutcap").textContent=!D.cuts?"The three pages of this picture are made when it has stood still for a moment.":
    D.mand?"The flat page (the Mandelbrot set itself), the upright page over the real line, the page across through 0. Each "+D.wide+" wide, worked out by this page. Dark: the formula keeps the place.":
    "The flat page, the upright page over the spine, the page across. "+(D.typed?"Each "+D.wide+" wide, worked out by this page. Dark: the formula keeps the place.":
    D.test?"Grey: both keep the place. Blue: the test alone. Red: the formula alone.":"Grey: the formula keeps the place. The tool's test does not run for this c.");}
// what the colours of the picture say
function keyShow(){const key=$("key"),rt=mode==="rt",sw=(c,t)=>'<span><i style="background:'+c+'"></i>'+t+'</span>';let h="";
  if(mode==="both")h+=sw("#d4482e","the formula alone")+sw("#3a7acc","the test alone");
  if(rt&&colour===2)h+=sw("#ccc4b3","no quarter")+sw("#5c94db","from beside the upright page")+sw("#e68f4d","from beside the page across");
  if(axes)h+=(h?"<br>":"")+sw("#d43d29","the real line")+sw("#29943f","the line of i")+sw("#336bdb","up")+(rt?"":sw("#9ea3ad","grid: 0.5"));
  key.style.display=h?"":"none";key.innerHTML=h;}
function show(){let D=DATA[cur];
  if(D.typed||D.mand)mode="rt";
  if(!D.test&&(mode==="test"||mode==="both"))mode="formula";
  if(mode==="rt"&&rtOK===null){if(!wait){wait=true;press($("fr"),own?"typed":cur);press($("md"),mode);$("rtstate").textContent="Getting the graphics card ready. ";
    setTimeout(()=>{rtOK=RT.init(rc,rtState);if(rtOK){if(Q.get("rs"))RT.scale(parseFloat(Q.get("rs")));rule();RT.colour(colour);RT.axes(axes);}wait=false;show();},40);}return;}
  if(mode==="rt"&&!rtOK){if(D.typed||D.mand){cur=ORDER[0];D=DATA[cur];}mode="formula";}
  const rt=mode==="rt",off=cShow();
  press($("fr"),own?"typed":cur);press($("md"),mode);$("it").value=String(effSteps());
  for(const b of $("md").children){if(b.tagName!=="BUTTON")continue;b.disabled=off;if(b.dataset.v==="formula"&&!D.formula)b.disabled=true;if((b.dataset.v==="test"||b.dataset.v==="both")&&!D.test)b.disabled=true;if(b.dataset.v==="rt"&&rtOK===false)b.disabled=true;}
  cv.hidden=rt;rc.hidden=!rt;$("rtopts").hidden=!rt;$("rtzoom").hidden=!rt;$("note").textContent=rt?NOTES.rt:NOTES.pts;$("mid").hidden=!D.rt.hasL;
  $("about").textContent=off?"":D.about+(D.test||D.typed||D.mand?"":" This page has the formula alone for it.");
  $("line").textContent=LINES[mode]+(rt&&colour?" "+TINTS[colour]:"")+(rtOK===false?" (This browser cannot make the ray-traced picture: it needs WebGL 2 with pictures of decimal numbers.)":"");
  $("ends").textContent=rt?"No grid and no window: the whole shape.":D.ends;if(!rt)$("rtstate").textContent="";
  $("nums").textContent=D.mand?"The Mandelbrot solid takes no lines: every point of space is its own c, and step 2 alone is repeated on 0.":
    "For "+(D.typed?D.name:D.name+" (c = "+D.c+")")+(D.partner?", which has a twist: the lines are its partner's, c = "+D.partner+" (Rule, version 6 and before: c's own lines). The partner":"")+
    (D.rt.lone?(D.period===1?", a cycle of 1":"")+": no lines are taken from it. Step 1 is made about the real line, everywhere (Rule, version 5: step 1 is left out).":
    ", a cycle of "+D.period+": the spine leaves 0 at "+D.e+" degrees and "+D.bent+". L = "+D.L+", A = "+D.A+", q = "+D.q+". All of it comes from the path of 0 under z·z + c.")+
    ($("rule").value!=="8"?"":!D.partner?" Rule, unswirl warp: no twist, so nothing is warped; this is version 6.":D.rt.warp?" Rule, unswirl warp: the flat place of every point is carried to the partner's plane, at every height alike, and the partner's version 6 is asked there. The map comes from a table of "+D.rt.warp.n[0]+" by "+D.rt.warp.n[1]+" places; a place is followed forward up to 48 steps to where the table reads true, and taken back.":" Rule, unswirl warp: this page holds the warp's table for Twisted alone; this c is shown by version 7.");
  for(const r of document.querySelectorAll("#tab tr[data-k]"))r.className=r.dataset.k===cur?"on":"";
  if(rt&&!off){$("count").textContent="";RT.rounds(effSteps());RT.show(cur,D.rt);RT.start();}else{if(rtOK)RT.stop();if(!rt)ask();}       // (under the words nothing is drawn anew)
  keyShow();cutShow();if((D.typed||D.mand)&&!D.cuts)cutsLater();
  document.documentElement.style.setProperty("--bar",$("bar").offsetHeight+"px");}
// the rule the ray-traced picture is made by (the box Rule)
function rule(){const v=$("rule").value;ownLines();RT.version(v==="mirror"?6:parseInt(v,10));RT.turn(v!=="mirror");for(const k of ["typed","mand"])if(DATA[k])DATA[k].cuts=null;}
// a c of the reader's own that has a twist: the rules before version 7 fold about its own lines, which are worked out when such a rule is first asked for
function ownLines(){const T=DATA.typed;if(!T||!T.rt.ct||T.rt.own||$("rule").value==="7"||$("rule").value==="8")return;try{T.rt.own=FC.lines(T.rt.ct).rt;}catch(e){console.error(e);}}
function build(){const fr=$("fr"),md=$("md");
  ORDER.forEach(k=>{const b=el("button",{"data-v":k},DATA[k].name);b.onclick=()=>{own=false;if(cur!==k)view.T=[0,0,0];cur=k;show();};fr.appendChild(b);});
  {const b=el("button",{"data-v":"mand",title:"The Mandelbrot solid: every point of space is c itself"},DATA.mand.name);b.onclick=()=>{own=false;cur="mand";mode="rt";show();};fr.appendChild(b);}
  {const b=el("button",{"data-v":"typed",title:"A Julia set of your own: set c"},CU.name);b.onclick=()=>{own=true;if(cust.state==="failed")cust.state="idle";cSet(cust.x,cust.y);};fr.appendChild(b);
   const X=$("cx"),Y=$("cy"),XN=$("cxn"),YN=$("cyn"),by=d=>Math.round((d*cust.inc)*1e9)/1e9;
   X.oninput=X.onchange=()=>cSet(X.value,cust.y);Y.oninput=Y.onchange=()=>cSet(cust.x,Y.value);       // a slider that is dragged is followed as it goes
   XN.onchange=()=>cSet(XN.value,cust.y);YN.onchange=()=>cSet(cust.x,YN.value);
   const keys=(f,go)=>f.addEventListener("keydown",e=>{if(e.key==="ArrowUp"||e.key==="ArrowDown"){e.preventDefault();go(e.key==="ArrowUp"?1:-1);}});
   keys(XN,d=>cSet(cust.x+by(d),cust.y));keys(YN,d=>cSet(cust.x,cust.y+by(d)));
   hold($("cxm"),()=>cSet(cust.x+by(-1),cust.y));hold($("cxp"),()=>cSet(cust.x+by(1),cust.y));hold($("cym"),()=>cSet(cust.x,cust.y+by(-1)));hold($("cyp"),()=>cSet(cust.x,cust.y+by(1)));
   $("cstep").onchange=()=>{cust.inc=parseFloat($("cstep").value)||0.1;};cust.inc=parseFloat($("cstep").value)||0.1;
   cFields(cust.x,cust.y);cDraw(cust.x,cust.y);cust.esc=escOf(cust.x,cust.y);}
  for(const m of MODES){const b=el("button",{"data-v":m[0],title:m[2]},m[1]);b.onclick=()=>{if(m[0]!=="rt"&&(own||cur==="mand")){own=false;cur=ORDER[0];}mode=m[0];show();};md.appendChild(b);}
  {const it=$("it");it.onchange=()=>itSet(it.value);it.addEventListener("keydown",e=>{if(e.key==="ArrowUp"||e.key==="ArrowDown"){e.preventDefault();itStep(e.key==="ArrowUp"?1:-1);}});
   hold($("itm"),()=>itStep(-1));hold($("itp"),()=>itStep(1));if(Q.get("n"))steps=Math.max(1,Math.min(5000,parseInt(Q.get("n"),10)||80));}
  {const cs=$("colour");if(/^[0-3]$/.test(Q.get("col")||""))cs.value=Q.get("col");colour=parseInt(cs.value,10);cs.onchange=()=>{colour=parseInt(cs.value,10);if(rtOK)RT.colour(colour);show();};
   const rl=$("rule"),f0=Q.get("fold");rl.value=f0==="mirror"?"mirror":f0==="v1"?"1":f0==="v4"?"4":f0==="v5"?"5":f0==="v6"?"6":f0==="warp"?"8":"7";rl.onchange=()=>{if(rtOK)rule();show();};
   rl.title="Version 7: the rule (a point carries its twist as a weight; step 1 about the partner's lines). Unswirl warp: for comparison. Every point's flat place is carried to the partner's plane by the map that turns one fractal into the other, at every height alike, and the partner's version 6 is asked there (this page holds that map for Twisted alone; a fractal with no twist: version 6). Version 6: no weight, step 1 about c's own lines. Version 5: step 2 is part B's with the length of a square, and no quarter for one bulb alone or dust. Version 4: step 2 as part B has it (c = 0 is two cones). Version 1: besides, the two cells of the page across on two sides of the arm, and the height keeps its sign. A mirror: version 6 with a mirror in place of the quarter turn.";
   const ax=$("axes");axes=Q.get("axes")==="1";ax.setAttribute("aria-pressed",String(axes));ax.onclick=()=>{axes=!axes;ax.setAttribute("aria-pressed",String(axes));if(rtOK)RT.axes(axes);keyShow();if(mode!=="rt")ask();};}
  $("step").textContent=
   "x: how far along the spine from 0 the spine's place nearest to z is (towards the root +)\n"+
   "y: how far z is from the spine, to its left +          h: up\n"+
   "The spine is the middle bulb's own straight line. In the plane it is bent, unless c is on the\n"+
   "real line: there x + iy = z · conj(e).\n\n"+
   "THE FAMILY OF c (version 7). One round of z · z + c scales and turns what lies beside the\n"+
   "cycle that 0 is drawn to, by a number m. Where m is not real, c has a twist: its fractal is\n"+
   "not its own mirror image in its spine. c(w) is the c of the same bulb of the Mandelbrot set\n"+
   "whose round has  Re m + i w Im m:\n"+
   "     c(1) = c      c(0) the partner: no twist      c(-1) the twin: the twist the other way\n"+
   "One bulb alone, or dust: c(w) = Re c + i w Im c, and the twin is the conjugate of c.\n"+
   "The spine, the arm and their ends are the partner's. A point carries a weight w, 1 at first.\n"+
   "A c without a twist (m real: the Basilica, the Rabbit, San Marco) is its whole family.\n\n"+
   "1. The point lies down. The smallest of |x|, |y|, |h| says beside which page it stands:\n"+
   "     |h| smallest   the flat page      it stays\n"+
   "     |y| smallest   the upright page   (x, y, h) <- (x, -h, y)    a quarter about the spine\n"+
   "     |x| smallest   the page across (square to the spine)\n"+
   "                    |y| >= |h|         (x, y, h) <- (h, y, -x)    a quarter about the arm\n"+
   "                    |h| >  |y|         (x, y, h) <- (-y, -h, x)   about the upright, then the arm\n"+
   "   The two lines of the page across meet on its diagonals, |y| = |h|. There they give\n"+
   "   (h, h, -x) and (-h, -h, x): a place and its partner through 0, at heights of one size.\n"+
   "   z · z + c takes a place and its partner to one place, and step 2 makes the height a size:\n"+
   "   from step 2 on the two are one point, for every c.\n"+
   "   Where the point is laid down its weight changes (x, y, h: before the quarter):\n"+
   "     r = -y / h   beside the upright page          r = x / h   beside the page across\n"+
   "     w <- w · r · (3 - r · r) / 2\n"+
   "   A cell lies between two walls. On one, r = 1: the quarter lays the point onto its own image\n"+
   "   in the flat page, and that wall fits for every c. On the other, r = -1: it lays it onto its\n"+
   "   mirror image in the line, and that wall fits if what follows is the mirror image of c's\n"+
   "   fractal: the twin's. On the page itself r = 0: the partner's fractal.\n"+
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
   "   Beside the page across, nearer the upright than the arm, the point's own place alone must\n"+
   "   lie beyond no end: the cell beside the upright page makes its quarter there as well.\n\n"+
   "   A c WITHOUT LINES. A c whose middle bulb is alone (a cycle of 1) has no chain of bulbs, and\n"+
   "   a c whose fractal is dust (0 leaves) has no bulb: nothing ends a line. The quarter is made\n"+
   "   everywhere, about the real line. Off the real line such a c has a twist; its twin is its\n"+
   "   conjugate, whose fractal is the mirror image of its own place for place: the cells fit.\n\n"+
   "2. The square of the sphere (version 6). p = (z, h), |p|² = |z|² + h²:\n"+
   "     k = |p|² / (|p|² + h²)\n"+
   "     z <- z · z · k + c(w),     h <- 2 |h| |p| · k\n"+
   "   The new point lies |p|² from 0: the distance is squared, as z · z squares it on the page.\n"+
   "   The direction is squared as well: on the sphere of directions round 0, with the flat page\n"+
   "   for its equator, a direction goes where z · z takes a number of the number sphere (twice\n"+
   "   round the upright, and up towards it). A small round patch of a sphere round 0 lands as a\n"+
   "   round patch, as z · z + c lands every small round patch of the flat page. On the flat page\n"+
   "   k = 1: z · z + c. For c = 0 the kept points are the ball of radius 1.\n"+
   "   Versions 1 to 4 took part B's step, h <- |h| · (2|z| + |h|): it squares |z| + |h| (c = 0 is\n"+
   "   two cones) and shears, so bulbs off the pages were stretched and pointed. Version 5 set the\n"+
   "   length right and kept the shear.\n\n"+
   "3. Only a point laid down about a straight spine or its arm beyond that line's end stands up\n"+
   "   again, a quarter about the line step 2 has laid the spine onto: steps 1 to 3 together are\n"+
   "   part B's step taken on the page the point stands beside.\n\n"+
   "A point is kept if it never leaves the ball of radius 4. On the flat page (h = 0) no quarter is\n"+
   "made and w stays 1: this is z·z + c.\n"+
   "For a c on the real line whose bulbs meet two at a time it is z·z + c on the upright page too.\n\n"+
   "THE MANDELBROT SOLID (not yet the formula's own). A point (x + y i, h) of space is taken as\n"+
   "c. 0 is followed by step 2 alone, the height keeping its sign: z <- z · z · k + (x + y i),\n"+
   "h <- 2 h |p| · k + h. The point is kept if 0 never leaves. Its flat page is the Mandelbrot\n"+
   "set. Step 1 is not in it: which lines a point of space is folded about is test 4's question.";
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
  window.addEventListener("resize",()=>{document.documentElement.style.setProperty("--bar",$("bar").offsetHeight+"px");ask();});}
build();if(typeof DecompressionStream==="undefined"){$("note").textContent="This browser is too old to unpack the picture. The pages and the numbers below are whole.";}else{setup();}show();
window.PAGE={go:function(k,m){own=false;cur=k;if(m)mode=m;show();},typed:function(t){return typed(t,true);},view:function(){return view;},steps:effSteps,
  row:function(){return {own:own,has:cHas(),state:cust.state,c:[cust.x,cust.y],esc:cust.esc,inc:cust.inc,thread:!!fcw,name:DATA.typed?DATA.typed.name:"",shown:DATA.typed?(DATA.typed.rt.ct||DATA.typed.rt.c):null};}};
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
    js += "await p.evaluate(()=>PAGE.go('mand','rt'));await p.waitForTimeout(300);" + done + "await shot('_mand');"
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
       The same again with the point laid down by a mirror (formula.FOLD = 'mirror'; the page's box Rule).
    2. A C THAT IS TYPED IN (TYPED). The same four pages for each, the c typed into the page's box: the page works
       out the spine, the measures, the opening and the parting lines itself (formula_c.js). Beside the shares:
       how far the page's numbers lie from formula.py's (the root, the spine's direction, L and A, the opening,
       the spine's places). A c with one bulb alone, or with none (dust: with the count of steps the page
       takes for it), has no lines: the pages alone. Then the Mandelbrot solid's four pages (formula.mandel).
    3. THE RAYS (rays). The ray-traced picture itself, for the whole of Twisted and for a place 60 times as large
       on the Basilica."""
    cuts = ("const cuts=(d,n,r)=>{RT.stop();const lim=d.mand?2.1:Math.max(0.25,Math.min(1.2,2.2*(d.hasL?d.L:1)));"
            "return {lim:lim,rounds:r||80,cuts:[0,1,2,3].map(pl=>{const u=RT.cut(pl,lim,n,d.e,r||80),o=new Uint8Array(Math.ceil(u.length/8));for(let i=0;i<u.length;i++)if(u[i])o[i>>3]|=128>>(i&7);"
            "let t='';for(let i=0;i<o.length;i+=4096)t+=String.fromCharCode.apply(null,o.subarray(i,i+4096));return btoa(t);})};};")
    js = (_BROWSER % (500, 400)) + "await p.goto('file://%s?m=rt&rs=0.3');await p.waitForFunction(()=>RT.able(),null,{timeout:300000});const out={},typed={};" % path
    js += "for(const k of await p.evaluate(()=>ORDER)){out[k]=await p.evaluate(a=>{%s const d=DATA[a[0]].rt;RT.show(a[0],d);return cuts(d,a[1]);},[k,%d]);}" % (cuts, n)
    js += "const mir={};for(const k of await p.evaluate(()=>ORDER)){mir[k]=await p.evaluate(a=>{%s const d0=DATA[a[0]].rt,d=d0.own||d0;RT.version(6);RT.turn(false);RT.show(a[0],d0);const r=cuts(d,a[1]);RT.turn(true);RT.version(7);return r;},[k,%d]);}" % (cuts, n)
    js += ("for(const t of %s){typed[t]=await p.evaluate(a=>{%s const t0=performance.now();if(!PAGE.typed(a[0]))return {none:document.getElementById('cnote').textContent};"
           "const d=DATA.typed.rt,r=cuts(d,a[1],PAGE.steps()),c=FC.parse(a[0]);r.ms=performance.now()-t0;r.c=c;r.c0=d.c;r.esc=DATA.typed.esc;if(d.lone){r.lone=true;return r;}const F=FC.make(d.c),S=F.spine();r.piece=d.piece;r.bent=d.bent;r.open=d.open;r.openA=d.openA||null;r.openB=d.openB||null;r.e=d.e;r.root=F.root();"
           "r.L=d.hasL?d.L:null;r.A=d.hasA?d.A:null;r.q=d.q;r.turn=d.turn;r.box=d.box;r.far=d.far;r.spine=d.bent?Array.from(d.spine):null;return r;},[t,%d]);}" % (json.dumps([t for _n, t in TYPED]), cuts, n))
    js += "const mand=await p.evaluate(a=>{%s PAGE.go('mand','rt');return cuts(DATA.mand.rt,a,80);},%d);" % (cuts, n)
    js += "console.log(JSON.stringify({out:out,mir:mir,typed:typed,mand:mand,errs:errs}));await b.close();})();"
    got = json.loads(_node(js, 1500)); names = dict([(str(k), v[0]) for k, v in FM.FRACTALS.items()] + [(o[0], o[1]) for o in OWN]); cs = dict([(str(k), v[1]) for k, v in FM.FRACTALS.items()] + [(o[0], complex(o[2])) for o in OWN])
    print('problems:', got['errs']); worst = 1.0

    def shares(c, r):                # (c None: the Mandelbrot solid)
        row = []; lim = r['lim']; s = np.linspace(-lim, lim, n); A, Bb = np.meshgrid(s, s[::-1]); f = 1 + 0j if c is None else FM.spine_dir(FM.partner(c) if FM.FAMILY else c); R = int(r.get('rounds', 80)); O = np.zeros_like(A)
        for i, plane in enumerate(('xy', 'xz', 'yz', 'leans')):
            g = np.unpackbits(np.frombuffer(base64.b64decode(r['cuts'][i]), np.uint8))[:n * n].reshape(n, n)[::-1].astype(bool)
            x, y, h = (A, Bb, O) if i == 0 else (A, O, Bb) if i == 1 else (O, A, Bb) if i == 2 else (0.8 * A - 0.36 * Bb + 0.07 * 0.48, 0.6 * A + 0.48 * Bb - 0.07 * 0.64, 0.8 * Bb + 0.07 * 0.6)
            zz = (x + 1j * y) * f; k = FM.mandel(zz.real, zz.imag, h, rounds=R) if c is None else FM.kept(c, zz.real, zz.imag, h, rounds=R)
            row.append(float((g & k).sum()) / max(1, int((g | k).sum())) if (g | k).any() else 1.0)
        return row
    for key, r in got['out'].items():
        row = shares(cs[key], r); worst = min(worst, min(row)); print('%-22s pages %.2f wide: flat %.4f  upright %.4f  across %.4f  leaning %.4f' % ((names[key], 2 * r['lim']) + tuple(row)), flush=True)
    print('laid down by a mirror (version 6 with formula.FOLD = \'mirror\'; the page: Rule, a mirror):'); FM.version(6); FM.FOLD = 'mirror'
    for key, r in got['mir'].items():
        row = shares(cs[key], r); worst = min(worst, min(row)); print('%-22s pages %.2f wide: flat %.4f  upright %.4f  across %.4f  leaning %.4f' % ((names[key], 2 * r['lim']) + tuple(row)), flush=True)
    FM.FOLD = 'turn'; FM.version(7); print('typed into the box (the lines are the partner\'s where c has a twist):')
    for name, text in TYPED:
        r = got['typed'][text]
        if 'none' in r: print('%-22s the page shows nothing: %s' % (name, r['none'])); worst = 0.0; continue
        c = complex(*r['c']); row = shares(c, r); worst = min(worst, min(row)); ct = c; c = FM.partner(ct); far = abs(complex(*r['c0']) - c)      # (from here on c is the c of the lines)
        if far > 1e-9: print('   (the page takes %r for the partner of this c, formula.py %r)' % (complex(*r['c0']), c)); worst = 0.0
        if r.get('lone'):            # (one bulb alone, or dust: no lines, so nothing but the pages to compare)
            p = FM.period(c); z = 0j; esc = 0
            for i in range(1, 4001):
                z = z * z + ct
                if abs(z) > 4: esc = i; break
            print('%-26s pages %.2f wide, %d steps: flat %.4f  upright %.4f  across %.4f  leaning %.4f   no lines (a cycle of %d%s), worked out in %.1f s' % (
                (name, 2 * r['lim'], r['rounds']) + tuple(row) + (p, ': 0 leaves after %d steps' % esc if esc else '', r['ms'] / 1000)), flush=True)
            if p > 1 or esc != r['esc']: print('   (the page takes this c for one without lines, formula.py does not, or 0 leaves after another count)'); worst = 0.0
            continue
        L, A, q = FM.measures(c); P = FM.piece(c); Ch = FM.line_chart(c) if P is not None else FM.chart(c)
        op = FM.opening(c) if P is not None or Ch is None else (0.0, 0.0); off = [abs(complex(*r['root']) - FM.root(c)), abs(complex(*r['e']) - FM.spine_dir(c)), max(abs(r['open'][0] - op[0]), abs(r['open'][1] - op[1]))]
        if hasattr(op, 'a'): off.append(float(max(np.abs(np.array(r['openA']) - op.a).max(), np.abs(np.array(r['openB']) - op.b).max())) if r.get('openA') else 1.0)      # (the opening for every distance)
        for mine, theirs in ((r['L'], L), (r['A'], A)): off.append(abs(mine - theirs) if mine is not None and np.isfinite(theirs) else float((mine is None) != (not np.isfinite(theirs))))
        if r['spine'] is not None and Ch is not None and len(r['spine']) == 2 * len(Ch.z): z = np.array(r['spine']).reshape(-1, 2); off.append(float(np.abs(z[:, 0] + 1j * z[:, 1] - Ch.z).max()))
        else: off.append(float((r['spine'] is None) != (Ch is None)))
        same = r['q'] == q and r['piece'] == (P is not None) and r['bent'] == (Ch is not None)
        print('%-22s pages %.2f wide: flat %.4f  upright %.4f  across %.4f  leaning %.4f   the page\'s numbers off by at most %.1e%s%s, worked out in %.1f s' % (
            (name, 2 * r['lim']) + tuple(row) + (max(off), '' if same else ' (q, or the rule for the ends, is ANOTHER)', '' if c == ct else ' (a twist: the partner\'s lines)', r['ms'] / 1000)), flush=True)
        if not same: worst = 0.0
    row = shares(None, got['mand']); worst = min(worst, min(row)); print('%-26s pages %.2f wide: flat %.4f  upright %.4f  across %.4f  leaning %.4f' % (('The Mandelbrot solid', 2 * got['mand']['lim']) + tuple(row)))
    print('the least share: %.4f' % worst); warped(path, n); rays(path); hands(path); return worst


def warped(path, n=300, lim=1.25, R=60):
    """the page's rule "unswirl warp" against unswirl.kept, for Twisted: four cuts through 0 of n by n places (the
    flat page, the planes x-height and y-height, one that leans), of the places either keeps the share both keep;
    and the warped flat cut against Twisted's own flat fractal, which the true warp gives back place for place."""
    import unswirl as UW
    c = FM.FRACTALS[3][1]
    js = (_BROWSER % (1100, 900)) + "await p.goto('file://%s?m=rt&rs=0.5&f=3&fold=warp');await p.waitForFunction(()=>RT.able()&&window.RTSTATE,null,{timeout:300000});await p.waitForTimeout(1500);" % path
    js += "const out={};out.cuts=await p.evaluate(a=>{RT.version(8);const r=[];for(let k=0;k<4;k++)r.push(Array.from(RT.cut(k,a[0],a[1],[1,0],a[2])).join(''));return r;},[%r,%d,%d]);" % (lim, n, R)
    js += "out.w=await p.evaluate(()=>DATA['3'].rt.warp);console.log(JSON.stringify({out:out,errs:errs}));await b.close();})();"
    got = json.loads(_node(js, 900)); out = got['out']; w = out['w']; print('the unswirl warp (Twisted). problems:', got['errs'])
    q = np.frombuffer(base64.b64decode(w['data']), '<i2').reshape(w['n'][1], w['n'][0], 2).astype(float) * w['unit']
    xs = np.linspace(w['box'][0], w['box'][2], w['n'][0]); ys = np.linspace(w['box'][1], w['box'][3], w['n'][1]); wp = UW.Warp(xs, ys, (xs[None, :] + 1j * ys[:, None]) + q[..., 0] + 1j * q[..., 1], c)
    s = np.linspace(-lim, lim, n); A, Bb = np.meshgrid(s, s); O = np.zeros_like(A); row = []
    planes = [(A, Bb, O), (A, O, Bb), (O, A, Bb), tuple(A * u + Bb * v + 0.07 * k for u, v, k in zip((0.8, 0.6, 0.0), (-0.36, 0.48, 0.8), (0.48, -0.64, 0.6)))]
    for k, (X, Y, H) in enumerate(planes):
        G = np.array(list(out['cuts'][k]), int).reshape(n, n).astype(bool); P = UW.kept(c, wp, X, Y, H, rounds=R); row.append((G & P).sum() / max(1, (G | P).sum()))
    z = A + 1j * Bb; K = np.ones(z.shape, bool)
    for i in range(R): z = np.where(K, z * z + c, z); K &= np.abs(z) < 4
    G = np.array(list(out['cuts'][0]), int).reshape(n, n).astype(bool)
    print('   pages %.2f wide, %d steps: flat %.4f  x and height %.4f  y and height %.4f  leaning %.4f; the warped flat cut and Twisted\'s own flat fractal differ in %d of %d places (the fractal: %d)' % (
        (2 * lim, R) + tuple(row) + (int((G ^ K).sum()), n * n, int(K.sum()))), flush=True)
    return min(row)


def hands(path):
    """THE CONTROLS, BY HAND. Custom is pressed: the row's opening c is worked out. A c is entered into the two
    numbers; a slider is moved by the keys; a slider is dragged without being let go (the picture has to follow);
    a number is stepped by + and - with two increments, and by an arrow key; a c whose fractal is dust is set (the
    picture has to show it, with a count of iterations of its own); the iterations are stepped and typed; the
    Mandelbrot solid, the colours, the axes and the rules are shown; the view is turned after Reset view (it has to
    turn about 0). Then a double-click on the ray-traced picture and one with shift, and the same on the points'
    picture: by how much each makes the picture larger (GLIDE: 2.5)."""
    done = "await p.waitForTimeout(700);await p.waitForFunction(()=>window.RTSTATE&&window.RTSTATE.done,null,{timeout:600000});"
    has = "await p.waitForFunction(a=>{const r=PAGE.row();return r.has&&Math.abs(r.c[0]-a[0])<1e-12&&Math.abs(r.c[1]-a[1])<1e-12&&r.shown&&r.shown[0]===r.c[0]&&r.shown[1]===r.c[1]&&document.getElementById('cwait').hidden;},%s,{timeout:300000});"
    row = "Object.assign(PAGE.row(),{note:document.getElementById('cnote').textContent,cover:!document.getElementById('cwait').hidden,pressed:document.querySelector('#fr button[aria-pressed=true]').textContent,steps:PAGE.steps(),it:document.getElementById('it').value})"
    js = (_BROWSER % (1100, 900)) + "await p.goto('file://%s?rs=0.3');await p.waitForTimeout(1500);const out={};let t0=Date.now();" % path
    js += "await p.click('#fr button[data-v=typed]');out.asked=await p.evaluate(()=>%s);" % row + has % json.dumps(list(CS.CUSTOM_C)) + "out.open=await p.evaluate(()=>%s);out.open.ms=Date.now()-t0;t0=Date.now();" % row
    js += "await p.fill('#cxn','-0.5044');await p.press('#cxn','Enter');await p.fill('#cyn','0.5628');await p.press('#cyn','Enter');" + has % '[-0.5044,0.5628]' + "out.set=await p.evaluate(()=>%s);out.set.ms=Date.now()-t0;" % row
    js += "await p.focus('#cx');for(let i=0;i<3;i++)await p.keyboard.press('ArrowRight');" + has % '[-0.501,0.5628]' + "out.slid=await p.evaluate(()=>%s);" % row
    js += "await p.evaluate(()=>{const X=document.getElementById('cx');X.value='-0.4';X.dispatchEvent(new Event('input',{bubbles:true}));});" + has % '[-0.4,0.5628]' + "out.drag=await p.evaluate(()=>%s);" % row      # (dragged: no change is told, the slider is not let go)
    js += "await p.click('#cxp');" + has % '[-0.3,0.5628]' + "out.plus=await p.evaluate(()=>%s);" % row
    js += "await p.selectOption('#cstep','0.01');await p.click('#cym');" + has % '[-0.3,0.5528]' + "await p.focus('#cyn');await p.keyboard.press('ArrowUp');await p.keyboard.press('ArrowUp');" + has % '[-0.3,0.5728]' + "out.fine=await p.evaluate(()=>%s);" % row
    js += "await p.fill('#cxn','0.5');await p.press('#cxn','Enter');" + has % '[0.5,0.5728]' + done + "out.dust=await p.evaluate(()=>%s);await p.screenshot({path:'%s'});" % (row, os.path.join(FM.LOOKS, 'formula_page_dust.png'))
    js += "await p.click('#itp');out.dust2=await p.evaluate(()=>PAGE.steps());await p.fill('#cxn','-0.5044');await p.press('#cxn','Enter');await p.fill('#cyn','0.5628');await p.press('#cyn','Enter');" + has % '[-0.5044,0.5628]'
    js += "out.it=[await p.evaluate(()=>PAGE.steps())];await p.click('#itp');out.it.push(await p.evaluate(()=>PAGE.steps()));await p.click('#itm');await p.click('#itm');out.it.push(await p.evaluate(()=>PAGE.steps()));"
    js += "await p.fill('#it','33');await p.press('#it','Enter');out.it.push(await p.evaluate(()=>PAGE.steps()));await p.fill('#it','80');await p.press('#it','Enter');out.it.push(await p.evaluate(()=>PAGE.steps()));" + done
    js += "const sel=async(id,v)=>{await p.selectOption(id,v);" + done + "};const tried=[];"
    js += "for(const v of ['1','2','3','0']){await sel('#colour',v);tried.push('colour '+v);}await p.click('#axes');" + done + "tried.push('axes');for(const v of ['6','4','1','mirror','5','8','7']){await sel('#rule',v);tried.push('rule '+v);}"
    js += "await p.click('#fr button[data-v=mand]');" + done + "out.mand=await p.evaluate(()=>({pressed:document.querySelector('#fr button[aria-pressed=true]').textContent,cover:!document.getElementById('cwait').hidden,box:DATA.mand.rt.box}));await sel('#colour','1');"
    js += "await p.screenshot({path:'%s'});await sel('#colour','0');await p.click('#axes');out.tried=tried;" % os.path.join(FM.LOOKS, 'formula_page_mand.png')
    js += "await p.click('#fr button[data-v=typed]');" + has % '[-0.5044,0.5628]' + done
    js += "const bx=await (await p.$('#rt')).boundingBox(),X=bx.x+bx.width*0.42,Y=bx.y+bx.height*0.55,z=()=>p.evaluate(()=>window.RTSTATE.zoom);"
    js += "await p.mouse.move(X,Y);await p.mouse.wheel(0,-600);" + done + "out.T=[await p.evaluate(()=>RT.view().T.slice())];await p.click('#reset');" + done
    js += "await p.mouse.move(X,Y);await p.mouse.down();await p.mouse.move(X+60,Y+25,{steps:4});await p.mouse.up();" + done + "out.T.push(await p.evaluate(()=>RT.view().T.slice()));await p.click('#reset');" + done      # (turned after Reset view: about 0)
    js += "await p.mouse.click(X,Y);await p.waitForTimeout(600);out.z=[await z()];await p.mouse.dblclick(X,Y);" + done + "out.z.push(await z());await p.keyboard.down('Shift');await p.mouse.dblclick(X,Y);await p.keyboard.up('Shift');" + done + "out.z.push(await z());"
    js += "out.sticky=await p.evaluate(()=>{window.scrollTo(0,900);return [Math.round(document.getElementById('bar').getBoundingClientRect().top),Math.round(window.scrollY)];});await p.evaluate(()=>window.scrollTo(0,0));"
    js += "await p.evaluate(()=>PAGE.go('1','formula'));await p.click('#axes');await p.waitForTimeout(1500);const v=()=>p.evaluate(()=>{const w=PAGE.view();return [w.zoom,w.T[0],w.T[1],w.T[2]];});out.v=[await v()];"
    js += "const cx=await (await p.$('#cv')).boundingBox(),U=cx.x+cx.width*0.7,V=cx.y+cx.height*0.4;await p.mouse.dblclick(U,V);await p.waitForTimeout(900);out.v.push(await v());"
    js += "await p.keyboard.down('Shift');await p.mouse.dblclick(U,V);await p.keyboard.up('Shift');await p.waitForTimeout(900);out.v.push(await v());await p.screenshot({path:'%s'});" % os.path.join(FM.LOOKS, 'formula_page_hands.png')
    js += "console.log(JSON.stringify({out:out,errs:errs}));await b.close();})();"
    got = json.loads(_node(js, 1500)); o = got['out']; bad = list(got['errs'])
    print('the row, by hand:')
    print('  Custom pressed            the button pressed: %s; over the picture: %r' % (o['asked']['pressed'], o['asked']['note'][:44]))
    if o['asked']['pressed'] != CS.CUSTOM_NAME: bad.append('Custom is pressed and its button does not show it')
    for key, word in (('open', 'the opening c'), ('set', 'two numbers entered'), ('slid', 'a slider, three keys'), ('drag', 'a slider dragged, not let go'), ('plus', '+ with the increment 0.1'), ('fine', '- and two arrow keys, 0.01')):
        r = o[key]; print('  %-28s %s, shown: %s%s, on a thread of its own: %s' % (word, r['name'], r['has'] and not r['cover'], ', after %.1f s' % (r['ms'] / 1000) if 'ms' in r else '', r['thread']))
        if not r['has'] or r['cover'] or r['pressed'] != CS.CUSTOM_NAME: bad.append('the row: %s is not shown' % word)
        if not r['thread']: bad.append('the row: %s was not worked out on a thread of its own' % word)
    d = o['dust']; print('  %-28s shown: %s; 0 leaves after %d steps, the picture is made with %d (the box says %s); + makes it %d. The row says: %r' % ('c = 0.5 + 0.5728i (dust)', d['has'] and not d['cover'], d['esc'], d['steps'], d['it'], o['dust2'], d['note'][:60]))
    if not d['has'] or d['cover'] or d['esc'] < 1 or d['steps'] != d['esc'] + 5 or o['dust2'] != d['steps'] + 1: bad.append('the row: a c that falls to dust is not shown with a count of iterations of its own')
    print('  the iterations            %s (80; + 90; - - 70; typed 33; typed 80)' % o['it'])
    if o['it'] != [80, 90, 70, 33, 80]: bad.append('the iterations do not follow their box')
    print('  shown without a fault     %s; the Mandelbrot solid: pressed %s, its box %s' % (', '.join(o['tried']), o['mand']['pressed'], [round(v, 2) for v in o['mand']['box']]))
    if o['mand']['pressed'] != 'Mandelbrot' or o['mand']['cover']: bad.append('the Mandelbrot solid is not shown')
    T = o['T']; print('  the place the view turns about: zoomed in %s; turned after Reset view %s' % ([round(v, 3) for v in T[0]], [round(v, 3) for v in T[1]]))
    if max(abs(v) for v in T[1]) > 1e-9: bad.append('after Reset view the picture does not turn about 0')
    print('  the menus                 scrolled %d down, the bar\'s top is at %d' % (o['sticky'][1], o['sticky'][0]))
    if o['sticky'][1] < 300 or abs(o['sticky'][0]) > 1: bad.append('the menus do not stay at the top of the page')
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
        if '--warp' in sys.argv: warped(path)
        if '--hands' in sys.argv: hands(path)
        if '--look' in sys.argv: look(path)
