# -*- coding: utf-8 -*-
"""frames.py : part B's slide "A reset after each iteration" in the form of cslide.py, for its page with the 3D view

    python ..\\cslide.py b7 --way 2      the shapes of the menu's second pick (and so for 3, 4, 5), for every fractal
    python ..\\cslide.py b7              the shapes of the first pick, the finer solids, and the page the-reset-slide.html
    python ..\\cslide.py b7 --look       the same, and the page is looked at in a headless browser

The five picks of the old slide's list are the choices of the page's menu: for cslide.py they are the slide's ways
(wish.WAY is the pick's number while shapes are recorded, 1 to 5 in the order of picks.PICKS), so the page holds the
shapes of every pick for every fractal and the reader changes between them at any step.

What is shown is what ..\\s7\\frames.py draws, from its own pieces and its own count, as shapes of space (..\\bspace.py);
the pieces the old slide draws by hand are recorded here (the amber dot, the hops, the upright line, the labels).
    0  the point with its see-through sphere and its circle
    1  one iteration in two moves, the sphere carried with its circle and its top; a pale copy stays where they
       were; then two labels
    2  the eye comes near where the old slide shows an enlarged round picture (see NEAR); the picked place as an
       amber dot, the fresh circle, the warped sphere going faint while the fresh round sphere comes up, two labels
    3  the eye goes back; six hops, each drawn out from its dot to the next; the verdict at the starting point; the
       upright line over the starting spot, with its label
    4  the counted 3D shape of the pick (..\\pickshape.py) grows from the plate upward, as on slide 6; its labels
    5  the front half is taken away and the eye comes down to 0; then a thin slice along the cut stays, and the
       shape of slide 6 on the same cut as a blue line

What is not as in the old slide, and why:
    - no round picture: the 3D view has one eye. Where the old slide draws one (ROUND_LEAST), the eye itself comes
      that much nearer for step 2, and the labels of step 2 are found on that nearer picture
    - a hop takes HOP_FRAMES frames (the old slide lets a frame of the hops stay 450 ms; cslide.py has no slow frames)
    - the warped sphere on its way to a ghost is a net of lines that goes faint; the pale line round its outline is
      left out
    - the steps 4 and 5 show the counted shape itself, not a picture of it. It is counted on the part of the grid the
      old pictures show (pickshape.win): the shape, and with it the plate, ends where that part ends. Over a spot it
      stands as high as the unbroken stretch of kept heights from the plate ('high'); what is kept above a gap (some
      spots of "the highest place") is left out, the old picture draws it
    - step 5 has no mirror under the flat plane, and what is kept on the cut is a slice of the solid, as fine as the
      Resolution menu's choice; the old picture counts the cut by itself, every drawn point"""
import os, sys, math
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np
import base as B
import more as M
import warp as WARP
import wish as W
import cslide as C
import bspace as BS
import pickshape as PS

S = C.words(HERE)
BS.install()
OLD = BS.load('s7')
PICKS = OLD.PICKS
SS = B.SS
HOPS = OLD.HOPS
HOP_FRAMES = 5                       # a hop is drawn out over this many frames
PARTS = {0: (('still', 1),),
         1: (('square', 7), ('by c', 4), ('round', 2)),
         2: (('near', 5), ('amber', 2), ('fresh', 4), ('labels', 1)),
         3: (('go', 5), ('hops', HOPS * HOP_FRAMES), ('verdict', 1), ('column', 3)),
         4: (('rise', 8), ('top', 1)),
         5: (('cut', 2), ('eye', 8), ('line', 2))}
BOARD = C.Board(PARTS)
SLICE_EYE = 10.0                     # step 5: from this many degrees down only the slice along the cut is there
NUMBER_GAP = 2.0                     # a hop's number: its label's line ends this far before its words' ground
LABEL_UP = (34.0, 40.0)              # steps 4 and 5: a label's line goes this far right (or left) and up from its place


def pick_now():
    """the pick that is recorded: the page's menu numbers them 1 to 5 (cslide.py's ways)"""
    return PICKS[min(len(PICKS), max(1, int(getattr(W, 'WAY', 1)))) - 1]


def state(i): return {'i': int(i), 'labels': {}}


# ====================================================================================================== the eye
def near(k, t):
    """the view of steps 2 and 3: base's view of slide 3, and where the old slide draws an enlarged round picture the
    same view brought t of the way (0 .. 1) to that enlargement, the place shown in the frame's middle"""
    v = B.view3(k); RP = OLD.context(k)['round']
    if not RP['drawn'] or t <= 0: return v
    about = (RP['about'][0] * SS, RP['about'][1] * SS); mid = (B.SIZE[0] * SS / 2.0, B.SIZE[1] * SS / 2.0)
    return OLD.Enlarged(v, RP['times'] ** t, about, (about[0] + (mid[0] - about[0]) * t, about[1] + (mid[1] - about[1]) * t))


def see(v):
    """the frame's view is recorded: an enlarged view as the view of base that puts every place where it puts it"""
    if not isinstance(v, OLD.Enlarged): return BS.see(v)
    if any(r['kind'] == 'view' for r in W.REC): return
    i = v.inner; mid = ((v.to[0] + v.times * (i.mid[0] * SS - v.about[0])) / SS, (v.to[1] + v.times * (i.mid[1] * SS - v.about[1])) / SS)
    W.rec('view', k=i.k, pxu=float(v.pxu), xc=float(i.xc), yc=float(i.yc), mid=(float(mid[0]), float(mid[1])), el=i.el, pane=None, az=0.0)
    W.REC.insert(0, W.REC.pop())


def side_view(k, t):
    """the view of steps 4 and 5: pickshape's view of the solid (t = 0), the eye brought down to 0 degrees (t = 1)
    and the shape lowered so that a cut CUT high stands in the frame's middle"""
    v = PS.view(k)
    if t <= 0: return v
    low = B.SIZE[1] / 2.0 + PS.CUT[k] * v.pxu / 2.0
    return B.View(k, v.el * (1.0 - t), (v.mid[0], v.mid[1] + (low - v.mid[1]) * t))


# ============================================================================= the old slide's hand-drawn pieces, recorded
def _pick_dot(img, v, z, up, r, strong=1.0):
    BS._dot(BS._q(v, z), up, OLD.PICK_COLOUR, r, BS._s(strong), rim=B.INK)


def _ghost_line(img, v, z0, size, strong=1.0): pass


for _name, _new in (('pick_dot', _pick_dot), ('ghost_line', _ghost_line)): setattr(OLD, _name, BS._both(getattr(OLD, _name), _new))


def put(L, strong=1.0):
    """a found label of the old slide (its places in drawn points) goes on the list"""
    if L is not None and strong > 0: BS.label(None, L['frm'], L['to'], L['text'], L['side'], strong)


def number(N, strong=1.0):
    """a hop's small number as a label: a short line from its dot to its words"""
    x, y = N['at']; b = N['box']; cy = (b[1] + b[3]) / 2.0; left = (b[0] + b[2]) / 2.0 >= x
    to = (b[0] - NUMBER_GAP, cy) if left else (b[2] + NUMBER_GAP, cy); L = math.hypot(to[0] - x, to[1] - y) or 1.0; r = min(B.R_POINT + 1.0, L)
    W.rec('label', text=N['text'], frm=[x + (to[0] - x) / L * r, y + (to[1] - y) / L * r], to=[float(to[0]), float(to[1])], side='l' if left else 'r', strong=float(strong))


def hop(v, a, b, grown=1.0):
    """a thin line from the place of space a to the place b ((place of the rotated plate, height) each), clear of
    their dots, drawn `grown` of its way, with a small arrowhead at OLD.HOP_HEAD_AT of the whole way"""
    A = np.array([a[0].real, a[0].imag, a[1]], float); Bp = np.array([b[0].real, b[0].imag, b[1]], float); d = Bp - A; L = float(np.linalg.norm(d))
    room = (B.R_POINT + OLD.HOP_ROOM) / v.pxu
    if L <= 2 * room + 3.0 / v.pxu or grown <= 0: return
    d /= L; A = A + d * room; way = L - 2 * room; end = A + d * way * min(1.0, grown)
    BS._line(v, [complex(A[0], A[1]), complex(end[0], end[1])], np.array([A[2], end[2]]), B.INK, OLD.HOP_WIDE, 1.0)
    if grown < OLD.HOP_HEAD_AT: return
    tip = A + d * way * OLD.HOP_HEAD_AT; hd = min(OLD.HOP_HEAD / v.pxu, 0.8 * way); flat = math.hypot(d[0], d[1])
    n = np.array([-d[2] * d[0] / flat, -d[2] * d[1] / flat, flat]) if flat > 1e-6 else np.array([1.0, 0.0, 0.0])
    m = np.cross(d, n); q = []; h = []
    for w in (n, -n, m, -m):
        for f in (0.4, 0.2):
            e = tip - d * hd + w * hd * f; q += [complex(tip[0], tip[1]), complex(e[0], e[1])]; h += [tip[2], e[2]]
    BS._line(v, q, np.array(h), B.INK, OLD.HOP_WIDE, 1.0)


def column(v, cs, pick, strong):
    """the upright line over the starting spot, from the plate to the height of the old frame's upper edge: ink at the
    heights where a point started there is kept, red where it is discarded"""
    if strong <= 0: return
    q = cs[pick]; p = complex(BS._q(v, cs['z0'])); hh = q['col_h']; kp = q['col_k']
    ends = np.flatnonzero(np.diff(np.concatenate([[2], kp.astype(np.int8), [2]]))); least = 1.0 / v.pxu
    for a, b in zip(ends[:-1], ends[1:]):
        lo = 0.0 if a == 0 else (hh[a - 1] + hh[a]) / 2.0; hi = float(cs['edge']) if b == len(kp) else (hh[b - 1] + hh[b]) / 2.0
        if hi - lo >= least or a == 0: BS._line(v, [p, p], np.array([lo, hi]), B.INK if kp[a] else M.RED, OLD.COLUMN_WIDE, strong)


def hops(img, v, k, cs, pick, upto, grown=1.0, verdict=False, col=0.0, NP=()):
    """step 3: the point after 0 .. upto iterations, each a ringed dot on its dashed line down to its spot, joined in
    order by a thin line with a small arrowhead, at each dot its height; the hop to dot upto + 1 drawn `grown` of
    its way (1: none). A dot above the old frame's upper edge stands at that edge's height, with an arrow up."""
    q = cs[pick]; zs, hs = q['zs'], q['hs']; B.plate(img, v); column(v, cs, pick, col)
    edge = [(OLD.fin(v.at(z))[1] - (OLD.ABOVE + 16.0)) / (v.pxu * v.cos) for z in zs]; above = [h > e for h, e in zip(hs, edge)]
    at = [(complex(BS._q(v, z)), float(min(h, e))) for z, h, e in zip(zs, hs, edge)]
    for i in range(upto): hop(v, at[i], at[i + 1])
    if upto < HOPS and grown < 1.0: hop(v, at[upto], at[upto + 1], grown)
    for i in range(upto + 1): B.spot(img, v, zs[i])
    for i in range(upto + 1): B.line_down(img, v, zs[i], at[i][1], ink=M.LINE_INK, trim=(B.R_POINT, B.R_SPOT))
    for i in range(upto + 1):
        if above[i]:
            p, h = at[i]; w = 7.0 / v.pxu; up = 13.0 / (v.pxu * v.cos)
            BS._line(v, [p - w, p, p + w, p], np.array([h, h + up, h, h + up]), B.INK, 2.2, 1.0)
        elif i == 0: M.point_dot(img, v, zs[0], hs[0], kept=not (verdict and not q['kept']))
        else: B.point(img, v, zs[i], hs[i])
    for i in range(upto + 1):
        if i < len(NP): number(NP[i])


# ====================================================================================================== the labels
# found once for a fractal (and a pick) on the picture as the old slide draws it, with nothing recorded meanwhile
_found = {}


def _ground(img, zv):
    """the plate as an enlarged view shows it, as grey ground on the drawn frame: base's plate cannot be drawn enlarged"""
    Sh = B.shape(zv.k); iy, ix = np.nonzero(Sh['inside'])
    sx, sy = zv.pxy((Sh['x0'] + ix * Sh['step']) + 1j * (Sh['y0'] - iy * Sh['step']))
    x = np.rint(sx / SS).astype(int); y = np.rint(sy / SS).astype(int); ok = (x >= 0) & (x < B.SIZE[0]) & (y >= 0) & (y < B.SIZE[1])
    m = np.zeros((B.SIZE[1], B.SIZE[0]), bool); m[y[ok], x[ok]] = True
    big = np.repeat(np.repeat(m, SS, axis=0), SS, axis=1); a = np.asarray(img).copy(); a[big] = (200, 203, 208, 255)
    img.paste(Image.fromarray(a, 'RGBA'))


@BS.quiet
def labels1(k):
    """step 1: the height the point had, at the pale point; the old top's height, at the moved point"""
    if ('1', k) not in _found:
        cs = OLD.context(k)['count']; v = B.view3(k); img = B.frame(); OLD.reset_picture(img, v, k, cs, None, OLD.reset_state(None), 1.0)
        free = OLD.free_ground(img); p0 = OLD.fin(v.at(cs['z0'], cs['h0'])); p1 = OLD.fin(v.at(cs['z1'], cs['h1'])); out = []
        try:
            L0 = OLD.find_label(free, p0, OLD.LABEL_WAS % cs['h0'], [], [(p1[0], p1[1], B.R_POINT + 3.0)]); out.append(L0)
            out.append(OLD.find_label(free, p1, OLD.LABEL_OLD_TOP % cs['h1'], [L0['box']], [(p0[0], p0[1], B.R_POINT + 3.0)], lines=[OLD.label_line(L0)]))
        except RuntimeError: pass
        _found[('1', k)] = out
    return _found[('1', k)]


def last_reset(pick): return OLD.reset_state(pick, a=1.0, cir=1.0 if pick in ('far', 'side', 'near') else 0.0, t=1.0)


@BS.quiet
def labels2(k, pick):
    """step 2: the picked place's short name at the amber dot, the new point's height at the fresh sphere's top"""
    if ('2', k, pick) not in _found:
        cs = OLD.context(k)['count']; zv = near(k, 1.0); img = B.frame()
        if isinstance(zv, OLD.Enlarged):
            _ground(img, zv); OLD.start_copy(img, zv, k, cs); OLD.after_things(img, zv, k, cs, last_reset(pick))
        else: OLD.reset_picture(img, zv, k, cs, None, last_reset(pick), 1.0)
        try: out = list(OLD.step2_labels(OLD.free_ground(img), zv, cs, pick))
        except RuntimeError: out = []
        _found[('2', k, pick)] = out
    return _found[('2', k, pick)]


@BS.quiet
def labels3(k, pick):
    """step 3: -> (where the hops' numbers stand, the verdict's label, the upright line's label)"""
    NP, Lv, Lc, at = OLD.step3_labels(k, OLD.context(k)['count'], pick); return NP, Lv, Lc


# ====================================================================================================== the counted shape
_solids = {}


def solid(k, pick):
    """the counted shape of the pick on base's grid: (the places it stands on, how high it stands over each, is it
    cut off there (kept at every counted height), the height it is cut off at or its highest)"""
    if (k, pick) not in _solids:
        d = PS.count(pick, k); w = PS.win(k); shape = B.shape(k)['inside'].shape; a, b, PH, PW = w['iy0'], w['ix0'], w['PH'], w['PW']
        mem = np.zeros(shape, bool); H = np.zeros(shape, np.float32); whole = np.zeros(shape, bool); on = w['ins'] & d['flat']
        mem[a:a + PH, b:b + PW] = on; H[a:a + PH, b:b + PW] = np.where(on, np.minimum(d['high'], PS.CUT[k]), 0.0); whole[a:a + PH, b:b + PW] = on & d['whole']
        _solids[(k, pick)] = (mem, H, whole, float(H.max()))
    return _solids[(k, pick)]


def solid_mesh(k, pick, level=None, only=None, tag='pick'):
    mem, H, whole, top = solid(k, pick)
    return BS.mesh(k, (tag, pick), 9.0 if level is None else float(level), mem if only is None else mem & only, H if level is None else np.minimum(H, float(level)), -W.PLATE, -W.PLATE / 2.0)


def six_line(k, v, strong):
    """the shape of slide 6 on the cut, as a blue line just before the cut: over each place of the cut that the counted
    shape stands on as high as the place is far from the flat fractal's edge, and down to the plate at the ends"""
    if strong <= 0.02: return
    Sh = B.shape(k); r = BS.cut_rows(k)[0]; mem = solid(k, pick_now())[0][r]; E = M.edge(k)[r]; y = Sh['y0'] - (r + 1) * Sh['step']
    ends = np.flatnonzero(np.diff(np.concatenate([[0], mem.astype(np.int8), [0]]))); every = max(1, int(round(BS.RIM_APART / (Sh['step'] * v.pxu))))
    for a, b in zip(ends[::2], ends[1::2]):
        if b - a < 2: continue
        cols = np.unique(np.concatenate([np.arange(a, b, every), [b - 1]])); x = Sh['x0'] + cols * Sh['step']; h = E[cols].astype(float)
        x = np.concatenate([[x[0]], x, [x[-1]]]); h = np.concatenate([[0.0], h, [0.0]])
        for i in range(0, max(1, len(x) - 1), BS.RIM_MOST - 1):
            BS._line(v, x[i:i + BS.RIM_MOST] + 1j * y, h[i:i + BS.RIM_MOST], PS.SIX_COLOUR, PS.LINE_SIX, strong, through=True)


def up_label(v, place, height, text, strong, left=False, higher=0.0):
    """a label for the place of space (flat place, height): its line goes LABEL_UP from it, its words stand at the end"""
    x, y = OLD.fin(v.at(place, height)); dx = -LABEL_UP[0] if left else LABEL_UP[0]
    W.rec('label', text=text, frm=[x, y], to=[x + dx, max(20.0, y - LABEL_UP[1] - higher)], side='r' if left else 'l', strong=float(strong))


def shape_labels(k, pick, v, strong, cut=False):
    """the labels of the counted shape: its highest place with its height, or 'cut off here' where it goes on above
    the height it is cut off at (and 'no top' for the old top). cut: of the slice along the cut."""
    mem, H, whole, top = solid(k, pick); r = BS.cut_rows(k)[0]
    if cut: mem = mem & BS.cut_rows(k)[2]; whole = whole & BS.cut_rows(k)[2]
    if not mem.any(): return
    if whole.any():
        iy, ix = np.nonzero(whole); order = np.argsort(ix); j = order[int(0.7 * (len(order) - 1))]
        up_label(v, M.plane_place(k, ix[j], iy[j]), PS.CUT[k], PS.TEXT_CUT_OFF, strong)
        if pick == 'top':
            j = order[int(0.3 * (len(order) - 1))]; up_label(v, M.plane_place(k, ix[j], iy[j]), PS.CUT[k], PS.TEXT_NO_TOP, strong, left=True)
        return
    t = PS.top_on_cut(pick, k) if cut else PS.top(pick, k)
    if t is not None: up_label(v, t[1], t[0], PS.TEXT_HIGH % t[0], strong)


# ====================================================================================================== one frame
def picture(k, st, labels=True):
    """the shapes of frame st['i'] of fractal k go on wish.REC (while shapes are recorded; nothing is drawn here)"""
    with BS.live(): return _shapes(k, st['i'])


def _shapes(k, i):
    n, part, j, c = BOARD.where(i); t = j / float(c); last = j == c; img = B.frame()
    if not BS.on(): return img
    pick = pick_now(); cs = OLD.context(k)['count']; v = B.view3(k); z0, h0 = cs['z0'], cs['h0']
    if n == 0:
        B.plate(img, v); M.sphere(img, v, z0, h0); OLD.round_rim(img, v, k, z0, h0); OLD.point_at(img, v, z0, h0)
    elif n == 1 and part != 'round':
        if part == 'square': sq, mv, copy = B.ease(t), 0.0, min(1.0, j / 3.0)
        else: sq, mv, copy = 1.0, B.ease(t), 1.0
        B.plate(img, v); OLD.start_copy(img, v, k, cs, copy)
        WARP.ball(img, v, z0, h0, sq, mv, M.SEE); OLD.moved_rim(img, v, k, z0, h0, sq, mv)
        zt, ht = WARP.top(k, z0, h0, sq, mv); OLD.point_at(img, v, zt, ht)
    elif n == 1:
        OLD.reset_picture(img, v, k, cs, None, OLD.reset_state(None), 1.0)
        for L in labels1(k): put(L, t)
    elif n == 2 or part == 'go':
        circled = pick in ('far', 'side', 'near')
        if part == 'near': zv = near(k, B.ease(t)); st = OLD.reset_state(None)
        elif part == 'amber': zv = near(k, 1.0); st = OLD.reset_state(pick, a=t, cir=(0.5 * (j - 1) if circled else 0.0))
        elif part == 'fresh': zv = near(k, 1.0); st = OLD.reset_state(pick, a=1.0, cir=1.0 if circled else 0.0, t=t)
        elif part == 'labels': zv = near(k, 1.0); st = last_reset(pick)
        else: zv = near(k, 1.0 - B.ease(t)); st = last_reset(pick)                  # step 3 begins: the eye goes back
        see(zv); OLD.reset_picture(img, zv, k, cs, None, st, 1.0)
        if part == 'labels':
            for L in labels2(k, pick): put(L)
    elif n == 3:
        NP, Lv, Lc = labels3(k, pick)
        if part == 'hops':
            done = (j - 1) // HOP_FRAMES; g = ((j - 1) % HOP_FRAMES + 1) / float(HOP_FRAMES)
            if g >= 1.0: hops(img, v, k, cs, pick, done + 1, NP=NP)
            else: hops(img, v, k, cs, pick, done, grown=g, NP=NP)
        else:
            hops(img, v, k, cs, pick, HOPS, verdict=True, col=t if part == 'column' else 0.0, NP=NP); put(Lv)
            if part == 'column' and last: put(Lc)
    elif n == 4:
        v4 = side_view(k, 0.0); BS.see(v4); top = solid(k, pick)[3]
        BS.put(solid_mesh(k, pick, None if part == 'top' else top * t))
        if part == 'top': shape_labels(k, pick, v4, 1.0)
    else:
        r, behind, on_it = BS.cut_rows(k)
        el = PS.EYE * (1.0 - B.ease(t)) if part == 'eye' else PS.EYE if part == 'cut' else 0.0
        v5 = side_view(k, 1.0 - el / PS.EYE); BS.see(v5)
        if part == 'cut' and j == 1: BS.put(solid_mesh(k, pick))
        elif el > SLICE_EYE: BS.put(solid_mesh(k, pick, only=behind, tag='pick half'))
        else: BS.put(solid_mesh(k, pick, only=on_it, tag='pick slice'))
        if part == 'line':
            six_line(k, v5, t)
            if last:
                shape_labels(k, pick, v5, 1.0, cut=True)
                E = np.where(solid(k, pick)[0][r], M.edge(k)[r], 0.0); col = int(np.argmax(E))
                if E[col] > 8.0 / v5.pxu: up_label(v5, M.plane_place(k, col, r), float(E[col]), PS.TEXT_SIX, 1.0, left=True, higher=26.0)
    return img


def lines(k, way):
    """the old slide's lines for fractal k and the menu's choice `way`, with their counted numbers: the page shows
    them in place of the fixed lines (..\\s7\\slide_common.stage_line, from the facts ..\\s7\\frames.py counts)"""
    p = int(way) - 1; pick = PICKS[p]; t = PS.top(pick, k); f = OLD.facts(OLD.context(k)['count'], pick, None if t is None else float(t[0]))
    return {n: OLD.S.stage_line(n, p, f) for n in S.STAGES}


def draw(k, i):
    """this slide has no drawn pictures of its own (the old slide's are ..\\s7\\frames.py's): an empty frame"""
    return B.frame()


def prepare(k): B.shape(k); M.edge(k); M.N[k]; OLD.context(k)
