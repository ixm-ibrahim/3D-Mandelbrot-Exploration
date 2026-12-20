# -*- coding: utf-8 -*-
"""formula_look.py : one sheet for one fractal, to look the formula (formula.py) over beside the tool's own test.

    python slides/formula_look.py sanmarco -0.75 "San Marco"              any c: the formula
    python slides/formula_look.py fifth -0.5044+0.5628j "Five bulbs"      ... and the test beside it, where the tool takes c
    python slides/formula_look.py twisted k3 "Twisted"                    k0, k1, k3: the Basilica, the Rabbit, Twisted
    python slides/formula_look.py airplane -1.754878 "The Airplane" lim=0.5     the box reaches 0.5 from the middle
    python slides/formula_look.py fifth -0.5044+0.5628j "Five bulbs" notest     the formula alone
    ... rule=<name>                                                             (formula_page.py's mark on what it reads, see below)

The sheet (looks/formula_look_<name>.png): the formula's solid and the test's from the tool's eye (38 degrees above
the plate, the plate rotated as the tool rotates it), on one grid of 300 by 300 by 186 places in a box as wide as the
fractal; under them the three pages through the middle bulb's middle, 420 by 420 places each, grey where both keep a
place, blue the test alone, red the formula alone. The numbers printed and written on the sheet: of the places
either keeps, the share both keep, for each page and for the box. Both solids, the three pages and the numbers are
kept as well (formula_look_page_<name>.npz beside the test's tables): formula_page.py shows them.

The test is lie.kept, approach 3, with the lines across. It does not run for every c: the tool takes no c whose
path of 0 has not settled on its cycle after 6000 steps (San Marco, c = -0.75: the edge between two bulbs of the
set), and none whose middle bulb it finds no root for (c = -0.76). Such a c gets the formula alone, seen from the
tool's eye and from straight above.

THE TEST OF A FRACTAL OF THE READER'S OWN IS ASKED IN A SECOND RUN. Its tables (own.chart) are not the same when
they are made in a run as when the next run reads them: at c = -1.3107 the test kept 5014 of the upright page's
176 400 places in the run that made the tables and 5630 in every run after it (one bulb more has its chart: 27
files, not 26). So the tables of such a fractal are made by runs of their own first ("warm": until no file is
added, three at most), and the sheet is drawn from tables that were read. They lie in cache_look/<name>/.
"""
import os, sys, math, time, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
N, NC, ROUNDS = 300, 420, 80         # places along the box, places along a page, steps a point is followed
OWN = ('k0', 'k1', 'k3')


def _font(sz, bold=False):
    name = 'DejaVuSans%s.ttf' % ('-Bold' if bold else '')
    for f in ('/usr/share/fonts/truetype/dejavu/' + name,):
        if os.path.isfile(f): return ImageFont.truetype(f, sz)
    try:
        import matplotlib
        return ImageFont.truetype(os.path.join(os.path.dirname(matplotlib.__file__), 'mpl-data', 'fonts', 'ttf', name), sz)
    except Exception: return ImageFont.load_default()


def _test(K, lim, rot, mid, ep, shape):
    """the test on the box's grid (the fractal's own plane) and on the three pages (the frame of the test's own line)"""
    import lie as LI
    s = np.linspace(-lim, lim, N); hs = np.linspace(-lim * 0.62, lim * 0.62, int(N * 0.62)); A, Bb = np.meshgrid(s, s, indexing='ij'); Vt = np.zeros(shape, bool)
    for j0 in range(0, len(hs), 6):
        hh = hs[j0:j0 + 6]; X = np.repeat(A[:, :, None], len(hh), 2); Y = np.repeat(Bb[:, :, None], len(hh), 2); H = np.ascontiguousarray(np.broadcast_to(hh[None, None, :], X.shape))
        kp, _n = LI.kept(K, ((X + 1j * Y) * rot).ravel(), H.ravel(), way=3, across=True); Vt[:, :, j0:j0 + 6] = kp.reshape(X.shape)
    s2 = np.linspace(-lim, lim, NC); A2, B2 = np.meshgrid(s2, s2[::-1]); Z2 = np.zeros_like(A2); T = []
    for plane in ('xy', 'xz', 'yz'):
        x, y, h = (A2, B2, Z2) if plane == 'xy' else (A2, Z2, B2) if plane == 'xz' else (Z2, A2, B2)
        kp, _n = LI.kept(K, (mid + (x + 1j * y) * ep).ravel(), h.ravel(), way=3, across=True); T.append(kp.reshape(A2.shape))
    return Vt, T


def main(argv):
    name, arg = argv[0], argv[1]; rest = argv[2:]; title = next((a for a in rest if a not in ('notest', 'warm') and not a.startswith(('lim=', 'rule='))), name)
    notest = 'notest' in rest; warm = 'warm' in rest; LIM = [float(a[4:]) for a in rest if a.startswith('lim=')]; rule = next((a[5:] for a in rest if a.startswith('rule=')), '')
    import base as B
    if arg not in OWN:
        B.CACHE = os.path.join(HERE, 'cache_look', name)
        if not notest and not warm:                                   # the tables first, in runs of their own (see the head)
            os.makedirs(B.CACHE, exist_ok=True)
            if not any(f.startswith('formula_look_test') for f in os.listdir(B.CACHE)):
                for _ in range(3):
                    was = len(os.listdir(B.CACHE))
                    if subprocess.call([sys.executable, os.path.abspath(__file__), name, arg, 'warm'] + ['lim=%g' % a for a in LIM]): notest = True; break
                    if len(os.listdir(B.CACHE)) == was: break
        os.makedirs(B.CACHE, exist_ok=True)
    import custom, formula as FM
    t0 = time.time(); K = None
    if arg in OWN: K = int(arg[1]); c = complex(B.F[K]['c']); ang = float(B.F[K]['angle'])
    else:
        c = complex(arg.replace(' ', ''))
        if not notest:
            try: r = custom.use(c); K = custom.K; ang = float(r['angle'])
            except custom.NoBulbs as err: print('no test:', err, flush=True)
    z0, ins = custom._inside(c); pts = z0[ins]
    if K is None: ang = float(custom.angle(c, pts))
    lim = LIM[0] if LIM else float(np.ceil((np.abs(pts).max() + 0.08) * 10) / 10); rot = np.exp(1j * np.deg2rad(ang))
    p = FM.period(c); e = FM.spine_dir(c); rt = FM.root(c); q = FM.meet(c) if p > 1 else 1; A = FM.arm_end(c); shape = (N, N, int(N * 0.62)); fr = e; T = Vt = None
    if K is not None:
        import wish as W
        try: G = W.geo(K); zl = G['bodies'][G['mid']]['line']; d = zl[-1] - zl[0]; ep = d / abs(d); mid = (zl[0] + zl[-1]) / 2; fr = ep / rot
        except SystemExit as err: print('no test:', err, flush=True); K = None
    if K is not None:
        tp = os.path.join(B.CACHE, 'formula_look_test_%s_%g.npz' % (arg if arg in OWN else 'own', lim))
        if os.path.isfile(tp) and not warm: Z = np.load(tp); Vt = Z['Vt']; T = list(Z['T'])
        else:
            Vt, T = _test(K, lim, rot, mid, ep, shape)
            if not warm: np.savez_compressed(tp, Vt=Vt, T=np.array(T))
    if warm: return 0 if K is not None else 1
    if p == 0: print('%s: the path of 0 leaves or settles on no cycle of at most 64 points; the formula has no lines to fold about' % name); return 1
    os.makedirs(FM.LOOKS, exist_ok=True); tmp = [os.path.join(FM.LOOKS, 'formula_look_%s_%s.part.png' % (name, w)) for w in 'ft']
    Vf = FM.solid(c, tmp[0], lim=lim, n=N, rounds=ROUNDS, el=38.0, az=ang)
    Ch = FM.chart(c); bend = 0.0 if Ch is None else float(np.abs((FM.spine(c) * np.conj(e)).imag).max())      # how far the spine leaves the straight line along its direction at 0
    num = {'name': name, 'c': [c.real, c.imag], 'cycle': p, 'q': q, 'L': abs(rt), 'A': float(A), 'e_degrees': math.degrees(np.angle(e)), 'root_degrees': math.degrees(np.angle(rt)), 'box': lim,
           'spine_long': abs(rt) if Ch is None else float(Ch.half), 'spine_off_straight': bend}
    if K is not None:
        FM.solid(c, tmp[1], lim=lim, n=N, el=38.0, az=ang, V=Vt); both = int((Vf & Vt).sum()); nt = max(1, int(Vt.sum()))
        num['space'] = [both / max(1, int((Vf | Vt).sum())), both / nt, int((Vf & ~Vt).sum()) / nt]
    else: FM.solid(c, tmp[1], lim=lim, n=N, el=90.0, az=ang, V=Vf)
    cuts = []; pages = []
    for i, plane in enumerate(('xy', 'xz', 'yz')):
        f = FM.cut(c, plane, frame=fr, lim=lim, n=NC, rounds=ROUNDS)
        if T is not None: pages.append(float((T[i] & f).sum()) / max(1, int((T[i] | f).sum()))); cuts.append(FM.overlay(T[i], f))
        else: cuts.append(FM.overlay(f, f))
    if T is not None: num['pages'] = pages
    np.savez_compressed(os.path.join(B.CACHE, 'formula_look_page_%s.npz' % name), Vf=Vf, Vt=Vt if Vt is not None else np.zeros(0, bool), cuts=np.array([np.asarray(x, np.uint8) for x in cuts]),
                        num=json.dumps(num), ang=ang, lim=lim, rule=rule)             # what formula_page.py shows of this fractal
    # ---- the sheet
    W_, PAD = 1800, 30; cw = (W_ - 3 * PAD) // 2; ch = int(cw * 620 / 900); pw = (W_ - 4 * PAD) // 3
    S = Image.new('RGB', (W_, PAD + 96 + ch + 44 + pw + 44 + 78), (255, 255, 255)); dr = ImageDraw.Draw(S)
    dr.text((PAD, PAD), title, font=_font(34, True), fill=(20, 20, 20))
    cs = ('%.6g%+.6gi' % (c.real, c.imag)) if c.imag else '%.6g' % c.real
    sp = 'spine straight, L = %.4f' % abs(rt) if Ch is None else 'spine bent: %.4f long to the root, %.4f off the straight line at most' % (Ch.half, bend)
    dr.text((PAD, PAD + 46), 'c = %s    cycle of %d bulbs    %d meet at the root    %s    arm A = %.4f' % (cs, p, q, sp, A), font=_font(22), fill=(70, 70, 70))
    y = PAD + 96
    for path, x, cap in ((tmp[0], PAD, 'The formula, from the tool\'s eye (38 degrees above the plate)'),
                         (tmp[1], 2 * PAD + cw, 'The tool\'s test (approach 3, lines across), same eye, same grid' if K is not None else 'The formula, from straight above (the tool\'s test does not run for this c)')):
        S.paste(Image.open(path).convert('RGB').resize((cw, ch), Image.LANCZOS), (x, y)); dr.rectangle([x, y, x + cw - 1, y + ch - 1], outline=(200, 200, 200))
        dr.text((x + 4, y + ch + 8), cap, font=_font(22), fill=(40, 40, 40)); os.remove(path)
    y2 = y + ch + 44
    for i, (im, cap) in enumerate(zip(cuts, ('Flat page', 'Upright page (through the spine)', 'Page across (through the arm)'))):
        x = PAD + i * (pw + PAD); S.paste(Image.fromarray(np.asarray(im)).convert('RGB').resize((pw, pw), Image.NEAREST), (x, y2)); dr.rectangle([x, y2, x + pw - 1, y2 + pw - 1], outline=(200, 200, 200))
        dr.text((x + 4, y2 + pw + 8), cap + (': %.3f agree' % pages[i] if T is not None else ''), font=_font(22), fill=(40, 40, 40))
    if T is not None:
        key = ['Pages: grey = both keep it, blue = the test alone, red = the formula alone.',
               'Space: %.3f of what either keeps both keep. The formula keeps %.3f of the test\'s volume, and %.3f of the test\'s volume besides.' % tuple(num['space'])]
    else: key = ['Pages: grey = the formula keeps it.', 'No test to compare: the tool\'s test does not run for this c.']
    for i, line in enumerate(key): dr.text((PAD, y2 + pw + 46 + 28 * i), line, font=_font(20), fill=(70, 70, 70))
    out = os.path.join(FM.LOOKS, 'formula_look_%s.png' % name); S.save(out)
    print(json.dumps(num)); print('wrote %s (%.0f s)' % (out, time.time() - t0)); return 0


if __name__ == '__main__':
    if len(sys.argv) < 3: print(__doc__); sys.exit(1)
    sys.exit(main(sys.argv[1:]))
