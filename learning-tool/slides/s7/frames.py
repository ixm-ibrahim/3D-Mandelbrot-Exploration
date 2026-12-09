# -*- coding: utf-8 -*-
"""frames.py [k ...] [--only 0,12,30] [--check] [--procs n] : the frames of the slide "a reset after each iteration"

    python frames.py              all three fractals (0 the Basilica, 1 the Rabbit, 3 Twisted) from nothing
    python frames.py 1            only the Rabbit
    python frames.py 0 --only 0,13,19     only these frames, as a trial: they go into ftrial\\<k>\\ ; no timeline, no sheet
    python frames.py --check      the checks by numbers (see check below); writes nothing but ftrial\\frames_check.txt
    --procs n                     at most n processes draw at the same time (5 unless given)

What it writes, beside this file:
    frames\\<k>\\f_000.png ...     the frames in play order, 960 x 600, white ground
    timeline_<k>.json             the form is written down in slide_common.py
    shapes\\<k>_<pick's key>_solid.png, _side.png, shapes\\tops.json    the two shape pictures of every pick as they
                                  were taken over, and the heights of the shapes' highest places (by fractal and key)
    looks\\run_<k>.png            every third frame and each step's last frame on one sheet, numbered

The frames, in play order (COUNTS, the same for the three fractals):
    step 0 (1)    the point with its see-through sphere and its circle
    step 1 (13)   one iteration in two moves (7 frames, 4 frames), the sphere carried with its circle and its top;
                  a pale copy stays where they were; then (2 frames) the enlarged round picture and two labels
    then for each of the five picks, in the list's order:
    step 2 (6)    the picked place as an amber dot, the fresh circle, the warped sphere going to a ghost while the
                  fresh round sphere comes up, two labels
    step 3 (10)   one frame in which the reset's picture goes; six hops, one a frame; the verdict at the starting
                  point; the upright line over the starting spot in two frames, with its label
    step 4 (3)    goes over evenly to the picture of the 3D shape
    step 5 (3)    goes over evenly to the picture of the shape cut through the middle

The two shape pictures come from pickshape.py (one folder up) when its report shapes7\\_built_shapes.flag is there,
and from standin.py beside this file otherwise; which, is printed and kept in shapes\\tops.json.

THE ROUND PICTURE'S RULE (one rule for the three fractals; round_rule). The place shown is the box round the warped
sphere and the five fresh spheres; `reach` is how far the farthest of them lies from the box's middle. The round
picture stands in the largest circle of white ground of the frame (white: nothing of the plate, of the pale copy,
of the warped sphere or of a fresh sphere; of several circles within 2 points of the largest the one nearest to the
place), ROUND_EDGE points of white round it. Its enlargement is (radius - ROUND_ROOM) / reach, the same for the five
picks. Where that enlargement is less than ROUND_LEAST the place is drawn large already and no round picture is
drawn: the marks and labels then stand in the main picture alone.
"""
import os, sys, json, time, math, re
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import base as B
import more as M
import warp as W
import picks as P
import slide_common as S

FRAMES = os.path.join(HERE, 'frames'); LOOKS = os.path.join(HERE, 'looks'); TRIAL = os.path.join(HERE, 'ftrial'); SHAPES = os.path.join(HERE, 'shapes')
FLAG = os.path.join(HERE, '..', 'shapes7', '_built_shapes.flag')
FPS = 12
SS = B.SS
PICKS = S.PICKS
HOPS = 6                             # step 3 shows the point after 0 .. HOPS iterations

# ---- the labels in the pictures, one constant per text
LABEL_WAS = '%.2f high'                          # step 1, at the pale point: the height it had
LABEL_OLD_TOP = 'the old top: %.2f high'         # step 1, at the marked dot
LABEL_PICK_FAR = 'the furthest point'            # step 2, at the amber dot: the picked place by its short name
LABEL_PICK_TOP = 'the old top'
LABEL_PICK_PEAK = 'the highest place'
LABEL_PICK_SIDE = 'a side point'
LABEL_PICK_NEAR = 'the nearest point'
LABEL_NEW = 'the new point: %.2f high'           # step 2, at the fresh sphere's top
LABEL_KEPT = 'kept'                              # step 3, the verdict at the starting point
LABEL_DISCARDED = 'discarded'
LABEL_UP_TO = 'kept up to %.2f'                  # step 3, at the upright line
LABEL_EVERY = 'kept at every height'
LABEL_ABOVE = 'kept up to %.2f, above the picture'
LABEL_PICK = {'far': LABEL_PICK_FAR, 'top': LABEL_PICK_TOP, 'peak': LABEL_PICK_PEAK, 'side': LABEL_PICK_SIDE, 'near': LABEL_PICK_NEAR}      # by key
assert set(LABEL_PICK) == set(PICKS)

# ---- how many frames each part of a step takes, in play order
PARTS = {0: (('still', 1),),
         1: (('square', 7), ('by c', 4), ('round', 2)),
         2: (('amber', 2), ('fresh', 3), ('labels', 1)),
         3: (('go', 1), ('hops', HOPS), ('verdict', 1), ('column', 2)),
         4: (('solid', 3),),
         5: (('side', 3),)}
COUNTS = {n: sum(c for _, c in PARTS[n]) for n in S.STAGES}
N_FIXED = sum(COUNTS[n] for n in S.FIXED)
N_PICK = sum(COUNTS[n] for n in S.BY_PICK)
NFRAMES = N_FIXED + len(PICKS) * N_PICK

# ---- how things are drawn (finished points unless said)
WAS = 0.45                           # the pale copy: how much of the sphere is there where it was (times M.SEE)
WAS_RIM = 0.32                       # ... of its circle
WAS_INK = 0.48                       # ... and how dark its point, line and spot are (the stills' faint points)
GHOST_FILL = 0.10                    # the thrown-away warped sphere: how much of its body is there
GHOST_LINE = 0.60                    # ... of the line round its outline
GHOST_RIM = 0.45                     # ... and of its warped circle
PICK_COLOUR = (245, 158, 11)         # the picked place: a strong amber dot, dark rim
PICK_R = 8.5                         # ... its radius on the warped circle
PICK_R_ROUND = 11.5                  # ... and where it is also the new point: the new point's white dot stands in it
SECOND = 0.45                        # how much of the twin's dot is there
LINE_GROUND = 4.4                    # the white line under a label's line where it runs over something drawn
ROUND_EDGE = 8                       # white ground round the round picture
ROUND_ROOM = 15                      # between the farthest thing shown and the round picture's rim
ROUND_LEAST = 2.0                    # a round picture that would enlarge less than this is not drawn (tried with 1:
                                     # Twisted's would enlarge 1.45 times, and its labels then find no white ground)
HOP_WIDE = 1.7                       # the line that joins the dots
HOP_HEAD = 9.0                       # ... its arrowhead's length
HOP_ROOM = 2.0                       # ... the room it leaves at a dot's rim
HOP_HEAD_AT = 0.60                   # ... and where on the way its arrowhead's tip stands
NUMBER_PX = 20                       # the small numbers at the dots (the labels' letters are 24)
ABOVE = 12                           # a dot nearer than this to the frame's upper edge, or above it, is shown by an arrow
COLUMN_WIDE = 5.0                    # the upright line over the starting spot
COLUMN_N = 1200                      # ... the heights counted for it, from the plate to the frame's upper edge
COLUMN_LABEL_LOW = 40                # ... its label's line starts at least this far under the frame's upper edge
COUNT_TOP, COUNT_N = 50.0, 5001      # "kept at every height": counted up to this height, at this many heights
SINKS = 0.001                        # "sinks onto the flat plane": lower than this after P.NIT iterations


# ====================================================================================================== the frames
def stage(n, p=0):
    """(first, last) frame of step n; for the steps 2 to 5 of pick number p"""
    if n in S.FIXED:
        a = sum(COUNTS[m] for m in S.FIXED if m < n); return a, a + COUNTS[n] - 1
    a = N_FIXED + p * N_PICK + sum(COUNTS[m] for m in S.BY_PICK if m < n); return a, a + COUNTS[n] - 1


def names(): return ['f_%03d.png' % i for i in range(NFRAMES)]


def where(i):
    """frame i -> (step, pick number or None, the part's name, the frame's number inside the part from 0, the part's frames)"""
    if i < N_FIXED: p = None; cands = S.FIXED
    else: p = (i - N_FIXED) // N_PICK; cands = S.BY_PICK
    for n in cands:
        a, b = stage(n, p or 0)
        if a <= i <= b:
            j = i - a
            for name, c in PARTS[n]:
                if j < c: return n, p, name, j, c
                j -= c
    raise ValueError('no frame %d' % i)


def slow_frames():
    """the frames that stay S.SLOW_MS: one hop comes in"""
    return [i for i in range(NFRAMES) if where(i)[2] == 'hops']


# ====================================================================================================== the count
def edge_height(k):
    """how high over the fractal's spot the frame's upper edge is"""
    v = B.view3(k); return v.at(B.F[k]['spot'])[1] / (v.u * v.cos)


def count(k):
    """what picks.py gives for the slides' point of fractal k, for each pick: the picked place and the new point,
    the point after 0 .. HOPS iterations, whether it is kept, and the heights that are kept over its spot"""
    row = B.F[k]; z0, h0, c = complex(row['spot']), float(row['height']), row['c']; edge = edge_height(k)
    out = {'z0': z0, 'h0': h0, 'z1': z0 * z0 + c, 'h1': 2 * abs(z0) * h0, 'edge': edge}
    for pick in PICKS:
        d = P.place(pick, z0, h0, c); zs, hs = P.path(pick, z0, h0, c, HOPS); ok, what = P.fate(pick, z0, h0, c)
        hh, kp = P.column(pick, z0, c, COUNT_TOP, COUNT_N); H = None; gaps = 0
        if kp.all(): col = 'every'
        else:
            j = int(np.argmin(kp)); lo, hi = float(hh[j - 1]), float(hh[j]); gaps = int(kp[j:].sum())
            for _ in range(40):                                          # the upper end of the unbroken stretch, finer
                mid = (lo + hi) / 2.0
                if P.kept(pick, np.array([z0]), np.array([mid]), c)[0]: lo = mid
                else: hi = mid
            H = lo; col = 'inside' if H < edge else 'above'
        ch, ck = P.column(pick, z0, c, edge, COLUMN_N)
        out[pick] = {'place': d, 'zs': zs, 'hs': hs, 'kept': bool(ok), 'after': float(what) if ok else None, 'n': None if ok else int(what),
                     'column': col, 'H': H, 'gaps': gaps, 'col_h': ch, 'col_k': ck}
    return out


def facts(cs, pick, top):
    """what the timeline says about a pick: the numbers and the choices of the lines' sentences"""
    q = cs[pick]
    return {'new': float(q['place']['height']), 'kept': q['kept'], 'sinks': bool(q['kept'] and q['after'] < SINKS), 'n': q['n'],
            'column': q['column'], 'H': q['H'], 'top': top}


# ====================================================================================================== the shape pictures
def shapes_module():
    """-> (the module that gives the two shape pictures, True when it is the stand-in)"""
    if os.path.isfile(FLAG):
        import pickshape as PS
        return PS, False
    import standin as PS
    return PS, True


def prepare_shapes(ks, say=print):
    """takes the two pictures of every pick over into shapes\\ (named by the pick's key) and writes shapes\\tops.json
    ({"standin": ..., "tops": {k: {the pick's key: height or null}}}); -> its content"""
    PS, stand = shapes_module(); os.makedirs(SHAPES, exist_ok=True); path = os.path.join(SHAPES, 'tops.json'); J = {}
    if os.path.isfile(path):
        try:
            with open(path, encoding='utf-8') as fh: J = json.load(fh)
        except Exception: J = {}
    if J.get('standin') != stand: J = {}
    J['standin'] = stand; J.setdefault('tops', {})
    say('the shape pictures of steps 4 and 5 come from %s' % ('the STAND-IN (standin.py): the counted shapes are not there yet' if stand else 'pickshape.py'))
    for k in ks:
        t0 = time.time(); J['tops'][str(k)] = {}
        for p, pick in enumerate(PICKS):
            for what, fn in (('solid', PS.solid), ('side', PS.side)):
                im = fn(k, pick)
                if not isinstance(im, Image.Image): im = Image.fromarray(np.asarray(im))
                im = im.convert('RGB')
                if im.size != B.SIZE: raise SystemExit('the %s picture of pick %d, fractal %d is %s, not %s' % (what, p + 1, k, im.size, B.SIZE))
                tmp = os.path.join(SHAPES, '_%d_%s_%s.tmp' % (k, pick, what)); im.save(tmp, format='PNG'); os.replace(tmp, os.path.join(SHAPES, '%d_%s_%s.png' % (k, pick, what)))
            t = PS.top(pick, k); J['tops'][str(k)][pick] = None if t is None else float(t[0])
        say('   %s: ten pictures taken over in %.1f s; the highest places: %s' % (B.F[k]['name'], time.time() - t0,
            ', '.join('%d: %s' % (p + 1, 'cut off' if J['tops'][str(k)][pick] is None else '%.4f' % J['tops'][str(k)][pick]) for p, pick in enumerate(PICKS))))
    with open(path + '.tmp', 'w', encoding='utf-8') as fh: json.dump(J, fh)
    os.replace(path + '.tmp', path); return J


def shape_picture(k, pick, what):
    return Image.open(os.path.join(SHAPES, '%d_%s_%s.png' % (k, pick, what))).convert('RGB')


# ====================================================================================================== small pieces
def fin(p): return (p[0] / float(SS), p[1] / float(SS))


def point_at(img, v, z, up, ink=1.0, strong=1.0):
    """a point in space as the slides draw it: the dashed line down, its spot, the ringed dot"""
    B.line_down(img, v, z, up, ink=M.LINE_INK * ink, strong=strong, trim=(B.R_POINT, B.R_SPOT))
    B.spot(img, v, z, strong=strong, ink=ink)
    B.point(img, v, z, up, strong=strong, ink=ink)


def moved_rim(img, v, k, z0, size, sq, mv, strong=1.0):
    """the circle of the sphere round z0 at the moment (sq, mv) of one iteration, as a rim (more.py's line), all of it ink"""
    z, _ = M.rim_parts(k, z0, size, n=2880)
    M.rim_line(img, v, B.moved(k, z, sq, mv, about=z0) if (sq or mv) else z, True, strong)


def round_rim(img, v, k, z, size, strong=1.0):
    """the round circle of the sphere of this size round the flat place z, as a rim, all of it ink"""
    if strong <= 0 or size <= 0: return
    p, _ = M.rim_parts(k, z, size, n=2880); M.rim_line(img, v, p, True, strong)


def ghost_line(img, v, z0, size, strong=1.0):
    """a pale line round the outline of the warped sphere after one whole iteration"""
    if strong <= 0: return
    rgb, part, x0, y0 = W.layer(v, z0, size, 1.0, 1.0)
    deep = ndi.distance_transform_edt(part > 0.5); wide = 1.5 * SS
    a = np.clip(deep, 0, 1) * np.clip(wide + 1.0 - deep, 0, 1)
    tile = np.zeros(part.shape + (4,), np.uint8); tile[..., :3] = B.BALL_RIM; tile[..., 3] = (a * 255 * GHOST_LINE * strong).astype(np.uint8)
    W._lay(img, Image.fromarray(tile, 'RGBA'), x0, y0)


def pick_dot(img, v, z, up, r, strong=1.0):
    """the picked place: a strong dot, r finished points in radius, at the flat place z, `up` units above it"""
    if strong <= 0: return
    x, y = v.at(z, up); r = r * SS; ov = B._layer(img)
    ImageDraw.Draw(ov).ellipse((x - r, y - r, x + r, y + r), fill=PICK_COLOUR + (255,), outline=B.INK + (255,), width=int(2.4 * SS))
    B._put(img, ov, strong)


def hop(img, a, b, head_at=1.0):
    """a thin line from the drawn place a to the drawn place b with a small arrowhead whose tip is at the share
    head_at of the way (1: at b)"""
    ov = B._layer(img); d = ImageDraw.Draw(ov); col = B.INK + (255,)
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    if L < 1e-6: return
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; hd = min(HOP_HEAD * SS, 0.8 * L)
    tip = (a[0] + ux * L * head_at, a[1] + uy * L * head_at)
    d.line([a, b], fill=col, width=int(round(HOP_WIDE * SS)))
    d.polygon([tip, (tip[0] - ux * hd - uy * hd * 0.40, tip[1] - uy * hd + ux * hd * 0.40), (tip[0] - ux * hd + uy * hd * 0.40, tip[1] - uy * hd - ux * hd * 0.40)], fill=col)
    B._put(img, ov, 1.0)


# ====================================================================================================== labels
def text_wide(text, px=24): return B.font(px * SS, False).getlength(text) / float(SS)


def words_box(to, side, tw):
    """the box of a label's words (finished points) for its line's end and side, as base's label draws them"""
    return (to[0] + 2, to[1] - 15, to[0] + 10 + tw, to[1] + 15) if side == 'l' else (to[0] - 10 - tw, to[1] - 15, to[0] - 2, to[1] + 15)


def free_ground(img, extra=()):
    """where a label's words may stand in the frame as it is drawn so far (finished points, [down, across]): white
    there and for M.LABEL_ROOM points around (more.py's rule). extra: boxes that count as drawn."""
    busy = (np.asarray(B.finish(img) if img.mode == 'RGBA' else img) < 250).any(axis=2)
    for x0, y0, x1, y1 in extra: busy[max(0, int(y0)):int(math.ceil(y1)) + 1, max(0, int(x0)):int(math.ceil(x1)) + 1] = True
    return ~ndi.binary_dilation(busy, structure=ndi.generate_binary_structure(2, 2), iterations=M.LABEL_ROOM)


def _crossing(p, q, a, b):
    """do the stretches p-q and a-b cross?"""
    def side(u, w, x): return (w[0] - u[0]) * (x[1] - u[1]) - (w[1] - u[1]) * (x[0] - u[0])
    return side(p, q, a) * side(p, q, b) < 0 and side(a, b, p) * side(a, b, q) < 0


def label_line(L):
    """the line of a found label as a stretch in finished points, from the place it belongs to"""
    return (fin(L['frm']), fin(L['to']))


def _seg_dist(p, q, c):
    """how far the place c lies from the stretch p-q"""
    vx, vy = q[0] - p[0], q[1] - p[1]; L2 = vx * vx + vy * vy
    t = 0.0 if L2 <= 0 else min(1.0, max(0.0, ((c[0] - p[0]) * vx + (c[1] - p[1]) * vy) / L2))
    return math.hypot(c[0] - (p[0] + t * vx), c[1] - (p[1] + t * vy))


def find_label(free, at, text, taken=(), clear=(), r=B.R_POINT, least=M.LINE_LEAST, far=640.0, lines=(), passes=(), steep=True, avoid=()):
    """a label for the place `at` (finished points) by more.py's rule: the shortest line of at least `least` points,
    in any direction, to a place where the words have white ground, inside the frame, and do not touch the words in
    `taken` (boxes); the line passes no dot of `clear` ((x, y, radius)), no words of `taken`, no box of `passes`
    (the small numbers) and crosses no line of `lines` (the lines of the labels found before). r: the line starts
    this far from `at` (a dot's rim). steep=False: no line nearer than 30 degrees to upright (a label at the upright
    line: its line would run along that line and its white ground would hide it). avoid: marks ((x, y, radius))
    that no part of the line, from its start on, may come nearer to than their radius (a spot); a mark with a
    direction ((x, y, radius, (dx, dy)): a place on a dashed line) counts only against a line that runs within 30
    degrees of that direction (a label's line may cross a dashed line, it may not run along it).
    -> {'text', 'frm', 'to', 'side', 'box'} with frm and to in DRAWN points"""
    Hh, Ww = free.shape; tw = text_wide(text); best = None; E = M.LABEL_EDGE; room = M.LABEL_ROOM
    I = np.zeros((Hh + 1, Ww + 1), np.int32); I[1:, 1:] = (~free).cumsum(0).cumsum(1); shut = list(taken) + list(passes)
    for deg in range(0, 360, 3):
        a = math.radians(deg); ux, uy = math.cos(a), -math.sin(a); side = 'l' if ux >= 0 else 'r'; frm = (at[0] + ux * r, at[1] + uy * r)
        if not steep and abs(ux) < 0.4999: continue
        if any(b[0] - 2 < at[0] + ux * s < b[2] + 2 and b[1] - 2 < at[1] + uy * s < b[3] + 2 for b in shut for s in np.arange(r, least, 2.0)): continue
        for dist in np.arange(least, far, 2.0):
            if best is not None and dist >= best[0]: break
            to = (at[0] + ux * dist, at[1] + uy * dist)
            if to[0] < 0 or to[0] > Ww or to[1] < 0 or to[1] > Hh: break
            if any(math.hypot(to[0] - cx, to[1] - cy) < cr for cx, cy, cr in clear): break
            if any(_seg_dist(frm, to, (m[0], m[1])) < m[2] and (len(m) < 4 or abs(ux * m[3][0] + uy * m[3][1]) > 0.866) for m in avoid): break
            if any(b[0] - 2 < to[0] < b[2] + 2 and b[1] - 2 < to[1] < b[3] + 2 for b in shut): break
            if any(_crossing(frm, to, p, q) for p, q in lines): break
            x0, y0, x1, y1 = words_box(to, side, tw)
            if x0 < E or y0 < E or x1 > Ww - E or y1 > Hh - E: continue
            ix0, iy0, ix1, iy1 = int(x0), int(y0), int(math.ceil(x1)) + 1, int(math.ceil(y1)) + 1
            if I[iy1, ix1] - I[iy0, ix1] - I[iy1, ix0] + I[iy0, ix0]: continue
            if any(x0 < b[2] + room and b[0] < x1 + room and y0 < b[3] + room and b[1] < y1 + room for b in taken): continue
            if any(x0 - 2 < m[0] < x1 + 2 and y0 - 2 < m[1] < y1 + 2 for p, q in lines for m in [(p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * s) for s in np.linspace(0.0, 1.0, 25)]): continue
            best = (dist, {'text': text, 'frm': ((at[0] + ux * r) * SS, (at[1] + uy * r) * SS), 'to': (to[0] * SS, to[1] * SS), 'side': side, 'box': (x0, y0, x1, y1)})
            break
    if best is None: raise RuntimeError('no white ground for the label %r' % text)
    return best[1]


def step2_marks(vv, cs, pick):
    """the marks of the reset's picture that a label's line must not run over (finished points, find_label's
    `avoid`): the spot under the new point, and the dashed line down to it (a line may cross it, not run along
    it); where the new point stands beside the old top, the old top with its spot and its dashed line as well;
    the twin of a side point"""
    d = cs[pick]['place']; out = []

    def spot_and_line(z, up):
        s = fin(vv.at(z)); t = fin(vv.at(z, up)); out.append((s[0], s[1], B.R_SPOT + 3.0))
        L = math.hypot(t[0] - s[0], t[1] - s[1])
        if L < 1e-6: return
        way = ((t[0] - s[0]) / L, (t[1] - s[1]) / L)
        for a in np.linspace(0.0, 1.0, max(2, int(L / 4.0)) + 1)[1:-1]: out.append((s[0] + (t[0] - s[0]) * a, s[1] + (t[1] - s[1]) * a, 3.5, way))
    spot_and_line(d['spot'], d['height'])
    if pick == 'peak':
        spot_and_line(cs['z1'], cs['h1']); t = fin(vv.at(cs['z1'], cs['h1'])); out.append((t[0], t[1], B.R_POINT + 3.0))
    if pick == 'side':
        t = fin(vv.at(d['twin'])); out.append((t[0], t[1], PICK_R + 3.0))
    return out


def step2_labels(free, vv, cs, pick):
    """the two labels of step 2's last frame: the picked place's short name at the amber dot, and the new point's
    height at the fresh sphere's top. Neither line runs over a mark of step2_marks. Where the two stand at different
    dots they can be looked for in two orders (the picked place's first, or the new point's first): the order is
    taken whose longer line is the shorter one (the picked place's first when both are alike).
    -> (the picked place's label, the new point's label)"""
    d = cs[pick]['place']; same = pick in ('top', 'peak'); pr = PICK_R_ROUND if same else PICK_R
    pa = fin(vv.at(d['after'], d['after_up'])); na = fin(vv.at(d['spot'], d['height'])); marks = step2_marks(vv, cs, pick)
    tp, tn = LABEL_PICK[pick], LABEL_NEW % d['height']

    def longer(pair): return max(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in (label_line(pair[0]), label_line(pair[1])))

    def picked_first():
        Lp = find_label(free, pa, tp, [], [] if same else [(na[0], na[1], B.R_POINT + 3.0)], r=pr + 0.5, avoid=marks)
        Ln = find_label(free, na, tn, [Lp['box']], [] if same else [(pa[0], pa[1], pr + 3.0)], r=(pr if same else B.R_POINT) + 0.5,
                        lines=[] if same else [label_line(Lp)], avoid=marks)
        return Lp, Ln

    def new_first():
        Ln = find_label(free, na, tn, [], [(pa[0], pa[1], pr + 3.0)], r=B.R_POINT + 0.5, avoid=marks)
        Lp = find_label(free, pa, tp, [Ln['box']], [(na[0], na[1], B.R_POINT + 3.0)], r=pr + 0.5, lines=[label_line(Ln)], avoid=marks)
        return Lp, Ln
    found = []
    for order in ((picked_first,) if same else (picked_first, new_first)):
        try: found.append(order())
        except RuntimeError: pass                                     # this order leaves the second label no white ground
    if not found: raise RuntimeError('no white ground for the two labels of step 2 (%s)' % LABEL_PICK[pick])
    best = found[0]
    if len(found) > 1 and longer(found[1]) < longer(best) - 1.0: best = found[1]
    return best


def put_label(img, L, ground=0.0, colour=B.INK, strong=1.0):
    """base's label, its words in `colour`. ground: a white line this many finished points wide is laid under the
    label's thin grey line first (it begins 1.5 points after the line's start, clear of a dot's rim), so that the
    line can be followed where it runs over something drawn; on white ground it changes nothing"""
    if strong <= 0: return
    fnt = B.font(24 * SS, False); ov = B._layer(img); d = ImageDraw.Draw(ov); (ax, ay), (bx, by) = L['frm'], L['to']
    n = math.hypot(bx - ax, by - ay)
    if ground > 0 and n > 3 * SS:
        ux, uy = (bx - ax) / n, (by - ay) / n
        d.line([(ax + ux * 1.5 * SS, ay + uy * 1.5 * SS), (bx, by)], fill=B.WHITE + (255,), width=int(round(ground * SS)))
    d.line([(ax, ay), (bx, by)], fill=B.GREY + (255,), width=int(1.4 * SS))
    tw = d.textlength(L['text'], font=fnt); x = bx + 6 * SS if L['side'] == 'l' else bx - 6 * SS - tw
    d.rectangle((x - 4 * SS, by - fnt.size * 0.62, x + tw + 4 * SS, by + fnt.size * 0.62), fill=B.WHITE + (255,))
    d.text((x, by - fnt.size * 0.66), L['text'], fill=tuple(colour) + (255,), font=fnt)
    B._put(img, ov, strong)


# ====================================================================================================== the round picture
class Enlarged(B.View):
    """base's view v made `times` as big about the drawn place `about`, which goes to the drawn place `to`. Every
    piece of base.py, more.py and warp.py drawn through it comes out that many times as big and as far apart; the
    dots, the lines' widths and the letters keep their size."""
    def __init__(self, v, times, about, to):
        B.View.__init__(self, v.k, v.el, v.mid)
        self.inner = v; self.times = float(times); self.about = about; self.to = to
        self.pxu = v.pxu * times; self.u = v.u * times
        self.mid = tuple(v.mid) + (float(times), float(to[0]), float(to[1]))        # warp.py remembers a sphere by its view's mid

    def pxy(self, p, up=0.0):
        sx, sy = self.inner.pxy(p, up)
        return self.to[0] + (sx - self.about[0]) * self.times, self.to[1] + (sy - self.about[1]) * self.times


def round_rule(k, cs=None):
    """the round picture of fractal k by the rule at the head of this file: -> None (no round picture), or
    {'about': the place shown, 'reach', 'at': the round picture's middle, 'R': its radius, 'times': its enlargement,
     'white': the radius of the white circle found} in finished points; `also` says what was found either way"""
    cs = cs or count(k); v = B.view3(k); z0, h0 = cs['z0'], cs['h0']
    img = B.frame(); B.plate(img, v); M.sphere(img, v, z0, h0, 1.0); B.point(img, v, z0, h0)
    W.ball(img, v, z0, h0, 1.0, 1.0, 1.0); px, py = [], []
    sx, sy = W._net(v, z0, h0, 1.0, 1.0, 48, 192)[:2]; px.append(sx.ravel() / SS); py.append(sy.ravel() / SS)
    t = np.linspace(0.0, math.pi, 181)
    for pick in PICKS:
        d = cs[pick]['place']; M.sphere(img, v, d['spot'], d['height'], 1.0); B.point(img, v, d['spot'], d['height'])
        c = fin(v.at(d['spot'])); R = d['height'] * v.pxu
        px += [c[0] + R * np.cos(t), c[0] + R * np.cos(t)]; py += [c[1] - R * np.sin(t), c[1] + R * v.sin * np.sin(t)]
    px, py = np.concatenate(px), np.concatenate(py)
    about = ((px.min() + px.max()) / 2.0, (py.min() + py.max()) / 2.0); reach = float(np.hypot(px - about[0], py - about[1]).max())
    busy = (np.asarray(B.finish(img)) < 250).any(axis=2)
    dist = ndi.distance_transform_edt(~np.pad(busy, 1, constant_values=True))[1:-1, 1:-1]
    near = np.argwhere(dist >= dist.max() - 2.0); j = int(np.argmin(np.hypot(near[:, 1] - about[0], near[:, 0] - about[1])))
    cy, cx = int(near[j, 0]), int(near[j, 1]); white = float(dist[cy, cx]); R = int(math.floor(white - ROUND_EDGE)); times = (R - ROUND_ROOM) / reach
    found = {'about': about, 'reach': reach, 'at': (cx, cy), 'R': R, 'times': times, 'white': white, 'drawn': times >= ROUND_LEAST}
    return found


_plates = {}


def plate_enlarged(zv, R):
    """base's plate as the enlarged view shows it, worked out at the enlarged size (not base's picture made bigger,
    so its edge stays sharp): the square of 2R x 2R drawn points round the view's place `to`. The flat fractal as
    base works it out (240 iterations, inside while not farther than 2 from the middle), each bulb in the colour
    base's grid gives it, the dark rim under it as far down as base's rim, enlarged; the window's ends and its
    fading end as base's plate has them."""
    v = zv.inner; k = v.k; key = (k, zv.mid, R)
    if key in _plates: return _plates[key]
    Sh = B.shape(k); t = zv.times; c = B.F[k]['c']; X0, X1, Y0, Y1 = B.F[k]['window']; fades = B.F[k]['fades']
    thick = int(round(B.THICK * SS * v.cos / math.cos(math.radians(B.EYE_LOW)) * t))
    X = zv.to[0] - R + np.arange(2 * R) + 0.5; Y = zv.to[1] - R - thick + np.arange(2 * R + thick) + 0.5
    sx = zv.about[0] + (X - zv.to[0]) / t; sy = zv.about[1] + (Y - zv.to[1]) / t
    pr = v.xc + (sx - v.mid[0] * SS) / v.u; pi = v.yc - (sy - v.mid[1] * SS) / (v.u * v.sin)
    z = (pr[None, :] + 1j * pi[:, None]) / v.rot; ins = np.ones(z.shape, bool)
    for _ in range(240):
        z[ins] = z[ins] * z[ins] + c; ins &= (np.abs(z) <= 2.0); z[~ins] = 0
    ins &= ((pr >= X0) & (pr <= X1))[None, :] & ((pi >= Y0) & (pi <= Y1))[:, None]
    ix = np.clip(np.rint((pr - Sh['x0']) / Sh['step']).astype(int), 0, Sh['num'].shape[1] - 1)
    iy = np.clip(np.rint((Sh['y0'] - pi) / Sh['step']).astype(int), 0, Sh['num'].shape[0] - 1)
    col = np.array(B.COLOURS, np.float32)[Sh['num'][iy[:, None], ix[None, :]]]
    out = np.full((2 * R, 2 * R, 3), 255.0, np.float32)
    under = ins[:2 * R]; out[under] = col[:2 * R][under] * 0.72            # the dark rim: the plate's picture, lower by `thick`
    top = ins[thick:]; out[top] = col[thick:][top]
    ramp = np.ones(len(pr))
    if 'r' in fades: ramp *= np.clip((X1 - pr) / fades['r'], 0, 1)
    if 'l' in fades: ramp *= np.clip((pr - X0) / fades['l'], 0, 1)
    out = 255 - (255 - out) * ramp[None, :, None]
    _plates[key] = Image.fromarray(out.astype(np.uint8), 'RGB'); return _plates[key]


def enlarged_view(v, RP):
    return Enlarged(v, RP['times'], (RP['about'][0] * SS, RP['about'][1] * SS), (RP['at'][0] * SS, RP['at'][1] * SS))


def round_picture(img, v, RP, things, strong=1.0):
    """the round picture: what lies within R / times points of the finished place `about`, shown `times` as big
    round `at`, joined to its place by two thin lines and a thin ring. things(layer, view) draws on the plate.
    -> the enlarged view (for the labels' places)"""
    zv = enlarged_view(v, RP); a = zv.about; t = zv.to; R = RP['R'] * SS; r = R / RP['times']
    if strong <= 0: return zv
    lay = B.frame(); lay.paste(plate_enlarged(zv, R), (int(round(t[0] - R)), int(round(t[1] - R))))
    things(lay, zv)
    ov = B._layer(img); d = ImageDraw.Draw(ov); grey = B.GREY + (255,)
    dx, dy = t[0] - a[0], t[1] - a[1]; dist = math.hypot(dx, dy); th = math.atan2(dy, dx); ph = math.acos((r - R) / dist)
    for s in (1, -1):                                                                 # the two lines that touch both circles
        ux, uy = math.cos(th + s * ph), math.sin(th + s * ph)
        d.line([(a[0] + r * ux, a[1] + r * uy), (t[0] + R * ux, t[1] + R * uy)], fill=grey, width=int(round(1.3 * SS)))
    d.ellipse((a[0] - r, a[1] - r, a[0] + r, a[1] + r), outline=grey, width=int(round(1.3 * SS)))
    mask = Image.new('L', img.size, 0); ImageDraw.Draw(mask).ellipse((t[0] - R, t[1] - R, t[0] + R, t[1] + R), fill=255)
    ov.paste(lay, (0, 0), mask)
    ImageDraw.Draw(ov).ellipse((t[0] - R, t[1] - R, t[0] + R, t[1] + R), outline=grey, width=int(round(1.8 * SS)))
    B._put(img, ov, strong)
    return zv


# ====================================================================================================== what is drawn
def start_copy(img, v, k, cs, strong=1.0):
    """the pale copy: where the point, its sphere and its circle were"""
    z0, h0 = cs['z0'], cs['h0']
    M.sphere(img, v, z0, h0, WAS * strong); round_rim(img, v, k, z0, h0, WAS_RIM * strong); point_at(img, v, z0, h0, ink=WAS_INK, strong=strong)


def reset_state(pick, a=0.0, cir=0.0, t=0.0):
    """how much of every piece of the reset's picture is there: a the amber dot, cir the fresh circle, t the fresh
    sphere (and with it the warped sphere's way to a ghost)"""
    if pick is None or pick == 'top': old = (1.0, 1.0)                    # the old top stays: it is the new point
    elif pick == 'peak': old = (1.0, 1.0 + (WAS_INK - 1.0) * t)           # it goes pale beside the new point
    else: old = (1.0 - t, 1.0)                                            # it goes: the new point stands on its line
    return {'pick': pick, 'a': a, 'cir': cir, 't': t, 'warped': M.SEE + (GHOST_FILL - M.SEE) * t, 'ghost': t, 'wrim': 1.0 + (GHOST_RIM - 1.0) * t, 'old': old}


def after_things(lay, vv, k, cs, st, info=None, tag='main'):
    """everything that stands at the place after one iteration, drawn through the view vv (the main picture's, or
    the round picture's): the warped sphere and its warped circle (on their way to a ghost), the old top, the
    picked place, the fresh circle, the fresh round sphere with its top"""
    z0, h0, z1, h1 = cs['z0'], cs['h0'], cs['z1'], cs['h1']; pick = st['pick']; t = st['t']
    W.ball(lay, vv, z0, h0, 1.0, 1.0, st['warped'])
    ghost_line(lay, vv, z0, h0, st['ghost'])
    moved_rim(lay, vv, k, z0, h0, 1.0, 1.0, st['wrim'])
    if pick is not None:
        d = cs[pick]['place']; zc, hc = d['spot'], d['height']
        M.sphere(lay, vv, zc, hc, t)
        round_rim(lay, vv, k, zc, hc, max(st['cir'], t))
    so, si = st['old']
    B.line_down(lay, vv, z1, h1, strong=so, ink=M.LINE_INK * si, trim=(B.R_POINT, B.R_SPOT)); B.spot(lay, vv, z1, strong=so, ink=si)
    if pick is not None:
        B.line_down(lay, vv, zc, hc, strong=t, ink=M.LINE_INK, trim=(B.R_POINT, B.R_SPOT)); B.spot(lay, vv, zc, strong=t)
        if pick == 'side': pick_dot(lay, vv, d['twin'], 0.0, PICK_R, SECOND * st['a'])
        pr = PICK_R_ROUND if pick in ('top', 'peak') else PICK_R
        pick_dot(lay, vv, d['after'], d['after_up'], pr, st['a'])
        if info is not None and st['a'] > 0:
            info.setdefault('amber', {})[tag] = fin(vv.at(d['after'], d['after_up']))
            info.setdefault('circle', {})[tag] = (fin(vv.at(zc)), hc * vv.pxu, abs(d['after'] - zc) * vv.pxu, (abs(d['twin'] - zc) * vv.pxu) if pick == 'side' else None)
    B.point(lay, vv, z1, h1, strong=so, ink=si)
    if pick is not None: B.point(lay, vv, zc, hc, strong=t)


def reset_picture(img, v, k, cs, RP, st, round_strong=1.0, info=None):
    """the main picture of steps 1 (its end) and 2: the plate, the pale copy, the place after one iteration, and the
    round picture where the rule gives one. -> the view the labels' places are taken from"""
    B.plate(img, v); start_copy(img, v, k, cs)
    after_things(img, v, k, cs, st, info, 'main')
    if RP is None or not RP['drawn']: return v
    return round_picture(img, v, RP, lambda lay, zv: after_things(lay, zv, k, cs, st, info, 'round'), round_strong)


def number_places(v, zs, hs, strip_x):
    """where the small numbers stand, for all the dots at once (so that none hops when the next dot comes in). One
    rule: beside its dot, at the first of the places right, left, upper right, upper left, lower right, lower left,
    above, below (then the same farther off, with a thin line) where its white ground touches no dot, no spot, no
    other number and not the upright line's strip, and crosses as few dashed lines and joining lines as can be.
    -> [{'text', 'box', 'at', 'line'}] in finished points"""
    Wd, Hd = B.SIZE; dots = [fin(v.at(z, h)) for z, h in zip(zs, hs)]; spots = [fin(v.at(z)) for z in zs]
    shown = [(x, max(y, ABOVE + 16.0)) for x, y in dots]                  # a dot above the frame: its arrow at the upper edge
    discs = [(x, y, B.R_POINT + 2.0) for x, y in shown] + [(x, y, B.R_SPOT + 1.5) for x, y in spots]
    f = B.font(NUMBER_PX * SS, False); out = []; boxes = []
    def hits_disc(b, c): return math.hypot(c[0] - min(max(c[0], b[0]), b[2]), c[1] - min(max(c[1], b[1]), b[3])) < c[2]
    def crosses(b, p, q):
        tt = np.linspace(0.0, 1.0, 40); x = p[0] + (q[0] - p[0]) * tt; y = p[1] + (q[1] - p[1]) * tt
        return bool(((x > b[0]) & (x < b[2]) & (y > b[1]) & (y < b[3])).any())
    for i, (x, y) in enumerate(shown):
        text = S.two(hs[i]); bw = f.getlength(text) / SS + 8.0; bh = NUMBER_PX + 5.0; best = None; order = 0
        for ring, gap in enumerate((4.0, 24.0, 44.0)):
            g = B.R_POINT + gap
            for sx, sy in ((1, 0), (-1, 0), (1, -1), (-1, -1), (1, 1), (-1, 1), (0, -1), (0, 1)):
                if sx and sy: cx, cy = x + sx * (0.72 * g + bw / 2.0), y + sy * (0.72 * g + bh / 2.0)
                else: cx, cy = x + sx * (g + bw / 2.0), y + sy * (g + bh / 2.0)
                b = (cx - bw / 2.0, cy - bh / 2.0, cx + bw / 2.0, cy + bh / 2.0); cost = 6.0 * ring + 0.1 * order; order += 1
                if b[0] < 4 or b[1] < 4 or b[2] > Wd - 4 or b[3] > Hd - 4: cost += 1000.0
                cost += 100.0 * sum(hits_disc(b, c) for c in discs)
                cost += 100.0 * sum(b[0] < o[2] + 2 and o[0] < b[2] + 2 and b[1] < o[3] + 2 and o[1] < b[3] + 2 for o in boxes)
                if b[0] < strip_x + COLUMN_WIDE / 2.0 + 3 and b[2] > strip_x - COLUMN_WIDE / 2.0 - 3 and b[1] < spots[0][1]: cost += 100.0
                cost += 3.0 * sum(crosses(b, shown[j], spots[j]) for j in range(len(shown)))
                cost += 2.0 * sum(crosses(b, shown[j], shown[j + 1]) for j in range(len(shown) - 1))
                if best is None or cost < best[0]: best = (cost, b, ring)
        boxes.append(best[1]); out.append({'text': text, 'box': best[1], 'at': (x, y), 'line': best[2] > 0})
    return out


def put_number(img, N):
    """one small number on its white ground; a thin line to its dot when it stands farther off"""
    ov = B._layer(img); d = ImageDraw.Draw(ov); b = N['box']; f = B.font(NUMBER_PX * SS, False)
    cx, cy = (b[0] + b[2]) / 2.0, (b[1] + b[3]) / 2.0
    if N['line']:
        x, y = N['at']; L = math.hypot(cx - x, cy - y); ux, uy = (cx - x) / L, (cy - y) / L
        d.line([((x + ux * (B.R_POINT + 1)) * SS, (y + uy * (B.R_POINT + 1)) * SS), (cx * SS, cy * SS)], fill=B.GREY + (255,), width=int(1.4 * SS))
    d.rounded_rectangle((b[0] * SS, b[1] * SS, b[2] * SS, b[3] * SS), radius=3 * SS, fill=B.WHITE + (255,))
    tw = d.textlength(N['text'], font=f); d.text((cx * SS - tw / 2.0, cy * SS - f.size * 0.66), N['text'], fill=B.INK + (255,), font=f)
    B._put(img, ov, 1.0)


def column_line(img, v, cs, pick, strong=1.0):
    """the upright line over the starting spot, from the plate to the frame's upper edge: ink at the heights where
    a point started there is kept, red where it is discarded, height by height as picks.py counts them"""
    if strong <= 0: return
    q = cs[pick]; x, y0 = v.at(cs['z0']); w = COLUMN_WIDE * SS / 2.0; ys = y0 - q['col_h'] * v.u * v.cos; kp = q['col_k']
    ov = B._layer(img); d = ImageDraw.Draw(ov)
    ends = np.flatnonzero(np.diff(np.concatenate([[2], kp.astype(np.int8), [2]])))        # where a stretch of one kind begins
    for a, b in zip(ends[:-1], ends[1:]):
        lo = y0 if a == 0 else (ys[a - 1] + ys[a]) / 2.0; hi = 0.0 if b == len(kp) else (ys[b - 1] + ys[b]) / 2.0
        d.rectangle((x - w, hi, x + w, lo), fill=(B.INK if kp[a] else M.RED) + (255,))
    B._put(img, ov, strong)


def column_label_text(q):
    if q['column'] == 'every': return LABEL_EVERY
    return (LABEL_UP_TO if q['column'] == 'inside' else LABEL_ABOVE) % q['H']


def hops_picture(img, v, k, cs, pick, upto, verdict=False, column=0.0, NP=None, info=None):
    """the main picture of step 3: the point after 0 .. upto iterations, each a ringed dot on its dashed line down
    to its spot, joined in order by a thin line with a small arrowhead, at each dot its height. verdict: the
    starting point's rim is red when the point is discarded. column: how much of the upright line is there."""
    q = cs[pick]; zs, hs = q['zs'], q['hs']; B.plate(img, v)
    if NP is None: NP = number_places(v, zs, hs, fin(v.at(cs['z0']))[0])
    column_line(img, v, cs, pick, column)
    dots = [fin(v.at(z, h)) for z, h in zip(zs, hs)]; room = B.R_POINT + HOP_ROOM
    for i in range(upto):                                            # the joining line, under the dots
        a, b = dots[i], dots[i + 1]; L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L <= 2 * room + 3: continue
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        hop(img, ((a[0] + ux * room) * SS, (a[1] + uy * room) * SS), ((b[0] - ux * room) * SS, (b[1] - uy * room) * SS), HOP_HEAD_AT)
    for i in range(upto + 1): B.spot(img, v, zs[i])
    for i in range(upto + 1): B.line_down(img, v, zs[i], hs[i], ink=M.LINE_INK, trim=(B.R_POINT, B.R_SPOT))
    for i in range(upto + 1):
        if dots[i][1] < ABOVE:                                       # above the frame: a small arrow at the upper edge
            x = dots[i][0] * SS; ov = B._layer(img)
            ImageDraw.Draw(ov).polygon([(x, 3 * SS), (x - 7 * SS, 16 * SS), (x + 7 * SS, 16 * SS)], fill=B.INK + (255,)); B._put(img, ov, 1.0)
        elif i == 0: M.point_dot(img, v, zs[0], hs[0], kept=not (verdict and not q['kept']))
        else: B.point(img, v, zs[i], hs[i])
    for i in range(upto + 1): put_number(img, NP[i])
    if info is not None:
        info['dots'] = dots[:upto + 1]; info['numbers'] = [N['text'] for N in NP[:upto + 1]]; info['number_boxes'] = [N['box'] for N in NP[:upto + 1]]
    return NP


_step3 = {}


def step3_labels(k, cs, pick):
    """the two labels of step 3, found once on the picture with all the hops and the upright line: the verdict at
    the starting point, and the upright line's label"""
    if (k, pick) in _step3: return _step3[(k, pick)]
    v = B.view3(k); q = cs[pick]; img = B.frame(); NP = hops_picture(img, v, k, cs, pick, HOPS, verdict=True, column=1.0)
    nb = [N['box'] for N in NP]; free = free_ground(img, nb); dots = [fin(v.at(z, h)) for z, h in zip(q['zs'], q['hs'])]
    clear = [(x, y, B.R_POINT + 3.0) for x, y in dots[1:]]
    Lv = find_label(free, dots[0], LABEL_KEPT if q['kept'] else LABEL_DISCARDED, [], clear, r=B.R_POINT + 0.5, passes=nb, steep=False)
    x0, y0 = fin(v.at(cs['z0'])); yH = y0 - (q['H'] if q['column'] == 'inside' else cs['edge']) * v.pxu * v.cos
    at = (x0, max(yH, float(COLUMN_LABEL_LOW)))
    Lc = find_label(free, at, column_label_text(q), [Lv['box']], [(x, y, B.R_POINT + 3.0) for x, y in dots], r=COLUMN_WIDE / 2.0 + 0.5, lines=[label_line(Lv)], passes=nb, steep=False)
    _step3[(k, pick)] = (NP, Lv, Lc, at); return _step3[(k, pick)]


# ====================================================================================================== one frame
CTX = {}                             # what every process needs: the count, the round picture's rule, per fractal
_last = {}                           # frames that other frames are made from: (k, i) -> picture


def context(k):
    if k not in CTX:
        cs = count(k); CTX[k] = {'count': cs, 'round': round_rule(k, cs)}
    return CTX[k]


def draw(k, i, info=None):
    """frame i of fractal k as a finished picture. info: a dict that is filled with what was drawn where (for the checks)"""
    n, p, part, j, c = where(i); pick = None if p is None else PICKS[p]
    if (k, i) in _last and info is None: return _last[(k, i)]
    ctx = context(k); cs, RP = ctx['count'], ctx['round']; v = B.view3(k); z0, h0 = cs['z0'], cs['h0']
    if n >= 4:                                                       # goes over evenly to a shape picture
        a = draw(k, stage(n - 1, p)[1]); b = shape_picture(k, pick, 'solid' if n == 4 else 'side'); t = (j + 1.0) / c
        return b if t >= 1 else Image.blend(a, b, t)
    img = B.frame()
    if n == 0:
        B.plate(img, v); M.sphere(img, v, z0, h0); round_rim(img, v, k, z0, h0); point_at(img, v, z0, h0)
    elif n == 1 and part != 'round':
        if part == 'square': sq, mv, copy = B.ease((j + 1.0) / c), 0.0, min(1.0, (j + 1.0) / 3.0)
        else: sq, mv, copy = 1.0, B.ease((j + 1.0) / c), 1.0
        B.plate(img, v); start_copy(img, v, k, cs, copy)
        W.ball(img, v, z0, h0, sq, mv, M.SEE); moved_rim(img, v, k, z0, h0, sq, mv)
        zt, ht = W.top(k, z0, h0, sq, mv); point_at(img, v, zt, ht)
    elif n == 1:
        vv = reset_picture(img, v, k, cs, RP, reset_state(None), (j + 1.0) / c, info)
        if j == c - 1:
            free = free_ground(img); p0 = fin(v.at(z0, h0)); p1 = fin(vv.at(cs['z1'], cs['h1']))
            L0 = find_label(free, p0, LABEL_WAS % h0, [], [(p1[0], p1[1], B.R_POINT + 3.0)])
            L1 = find_label(free, p1, LABEL_OLD_TOP % cs['h1'], [L0['box']], [(p0[0], p0[1], B.R_POINT + 3.0)], lines=[label_line(L0)])
            put_label(img, L0, LINE_GROUND); put_label(img, L1, LINE_GROUND)
            if info is not None: info['labels'] = [L0, L1]
    elif n == 2:
        circled = pick in ('far', 'side', 'near')
        if part == 'amber': st = reset_state(pick, a=(j + 1.0) / c, cir=(0.5 * j if circled else 0.0))
        elif part == 'fresh': st = reset_state(pick, a=1.0, cir=1.0 if circled else 0.0, t=(j + 1.0) / c)
        else: st = reset_state(pick, a=1.0, cir=1.0 if circled else 0.0, t=1.0)
        vv = reset_picture(img, v, k, cs, RP, st, 1.0, info)
        if part == 'labels':
            Lp, Ln = step2_labels(free_ground(img), vv, cs, pick)
            put_label(img, Lp, LINE_GROUND); put_label(img, Ln, LINE_GROUND)
            if info is not None: info['labels'] = [Lp, Ln]
    else:                                                            # step 3
        q = cs[pick]
        if part == 'go':
            hops_picture(img, v, k, cs, pick, 0, info=info)
            out = Image.blend(draw(k, stage(2, p)[1]), B.finish(img), 0.5); return out
        NP, Lv, Lc, at = step3_labels(k, cs, pick)
        upto = j + 1 if part == 'hops' else HOPS; judged = part in ('verdict', 'column')
        hops_picture(img, v, k, cs, pick, upto, verdict=judged, column=((j + 1.0) / c if part == 'column' else 0.0), NP=NP, info=info)
        if judged: put_label(img, Lv, LINE_GROUND, B.INK if q['kept'] else M.RED)
        if part == 'column' and j == c - 1: put_label(img, Lc, LINE_GROUND)
        if info is not None and judged: info['labels'] = [Lv] + ([Lc] if part == 'column' and j == c - 1 else []); info['column_at'] = at
    out = B.finish(img)
    if info is None and i in (stage(2, p or 0)[1], stage(3, p or 0)[1]) and p is not None:
        if len(_last) > 6: _last.pop(next(iter(_last)))
        _last[(k, i)] = out
    return out


def save(im, folder, k, i):
    d = os.path.join(folder, str(k)); os.makedirs(d, exist_ok=True)
    tmp = os.path.join(d, '_f_%03d.tmp' % i); im.save(tmp, format='PNG'); os.replace(tmp, os.path.join(d, 'f_%03d.png' % i))


def do_frames(job):
    k, which, folder, ctx = job; t0 = time.time(); CTX[k] = ctx
    for i in which: save(draw(k, i), folder, k, i)
    return k, len(which), time.time() - t0


def write_timeline(k, tops):
    cs = context(k)['count']
    t = {"size": list(B.SIZE), "fps": FPS, "frames": names(),
         "stages": [{"n": n, "first": stage(n)[0], "last": stage(n)[1]} for n in S.FIXED],
         "picks": [{"key": pick, "stages": [{"n": n, "first": stage(n, p)[0], "last": stage(n, p)[1]} for n in S.BY_PICK],
                    "facts": facts(cs, pick, tops[str(k)][pick])} for p, pick in enumerate(PICKS)],
         "hold_ms": {str(n): S.HOLD_MS[n] for n in S.STAGES}, "slow": {"ms": S.SLOW_MS, "frames": slow_frames()}}
    path = os.path.join(HERE, 'timeline_%d.json' % k)
    with open(path + '.tmp', 'w', encoding='utf-8') as fh: json.dump(t, fh)
    os.replace(path + '.tmp', path); return path


def run_sheet(k):
    """every third frame in order and each step's last frame, numbered, on one sheet"""
    ends = set(stage(n)[1] for n in S.FIXED) | set(stage(n, p)[1] for n in S.BY_PICK for p in range(len(PICKS)))
    pick = sorted(set(list(range(0, NFRAMES, 3))) | ends); ncol = 6; w, h = B.SIZE[0] // 3, B.SIZE[1] // 3; bar = 16
    nrow = (len(pick) + ncol - 1) // ncol; sh = Image.new('RGB', (ncol * w, nrow * (h + bar)), (255, 255, 255)); dr = ImageDraw.Draw(sh)
    for a, i in enumerate(pick):
        im = Image.open(os.path.join(FRAMES, str(k), 'f_%03d.png' % i)).convert('RGB').reduce(3); x = (a % ncol) * w; y = (a // ncol) * (h + bar)
        n, p, part, j, c = where(i)
        sh.paste(im, (x, y + bar)); dr.text((x + 4, y + 2), '%s %d: step %d%s (%s)%s' % (B.F[k]['name'], i, n, '' if p is None else ', pick %d' % (p + 1), part, ', last' if i in ends else ''), fill=(40, 40, 40))
        dr.rectangle((x, y + bar, x + w - 1, y + bar + h - 1), outline=(200, 203, 208))
    os.makedirs(LOOKS, exist_ok=True); path = os.path.join(LOOKS, 'run_%d.png' % k); tmp = path + '.tmp'; sh.save(tmp, format='PNG'); os.replace(tmp, path); return path


# ====================================================================================================== the checks
def _amber_at(a, near, reach=16):
    """where the amber dot stands on the picture a, read off its strong amber points within `reach` points of the
    place `near`: the middle of the smallest circle that holds them all (looked for every quarter of a point). A
    dot drawn over a part of it (the new point's dot in its middle, the pale old top beside it) does not move that
    middle, as it would move the plain middle of the amber points."""
    x0, y0 = int(round(near[0])), int(round(near[1])); H, Wd = a.shape[:2]
    xa, xb, ya, yb = max(0, x0 - reach), min(Wd, x0 + reach + 1), max(0, y0 - reach), min(H, y0 + reach + 1)
    sub = a[ya:yb, xa:xb].astype(int); m = (np.abs(sub[..., 0] - PICK_COLOUR[0]) < 28) & (np.abs(sub[..., 1] - PICK_COLOUR[1]) < 28) & (np.abs(sub[..., 2] - PICK_COLOUR[2]) < 40)
    if m.sum() < 12: return None
    yy, xx = np.nonzero(m); px = xa + xx + 0.5; py = ya + yy + 0.5; g = np.arange(-6.0, 6.01, 0.25)
    cx = px.mean() + g[None, :, None]; cy = py.mean() + g[:, None, None]
    far = np.hypot(px[None, None, :] - cx, py[None, None, :] - cy).max(axis=2); j, i = np.unravel_index(int(np.argmin(far)), far.shape)
    return (px.mean() + g[i], py.mean() + g[j])


def check(ks, say, tops):
    """for the 15 pairs of fractal and pick:
       1. step 2's new height and spot are P.step's
       2. the amber dot stands within one finished point of P.place's place, in the main picture and in the round
          picture (measured on the frame: the middle of its amber points)
       3. far, side, near: the fresh circle passes within one point of the picked point (and of the twin)
       4. step 3's seven places and heights are P.path's (the dots drawn, and each dot's middle is white on the
          frame), its verdict P.fate's, its upright line P.column's (read off the frame, row by row)
       5. every number in a line or a label is the counted one rounded to two places"""
    worst = 0
    for k in ks:
        row = B.F[k]; z0, h0, c = complex(row['spot']), float(row['height']), row['c']; v = B.view3(k); ctx = context(k); cs, RP = ctx['count'], ctx['round']
        say('==== %d %s: the point %.2f high over (%.2f, %.2f); the frame\'s upper edge is %.4f high over the spot' % (k, row['name'], h0, z0.real, z0.imag, cs['edge']))
        say('   the round picture: the place (%.0f, %.0f), reach %.1f; the largest white circle has the radius %.1f at (%d, %d); radius %d, enlargement %.2f -> %s'
            % (RP['about'][0], RP['about'][1], RP['reach'], RP['white'], RP['at'][0], RP['at'][1], RP['R'], RP['times'], 'drawn' if RP['drawn'] else 'NOT drawn (less than %.1f)' % ROUND_LEAST))
        info = {}; draw(k, stage(1)[1], info); texts = [L['text'] for L in info['labels']]
        ok = texts == [LABEL_WAS % h0, LABEL_OLD_TOP % (2 * abs(z0) * h0)]; worst = max(worst, 0 if ok else 999)
        say('   step 1, its labels: %r -> %s' % (texts, 'as counted' if ok else 'NOT as counted'))
        for p, pick in enumerate(PICKS):
            q = cs[pick]; d = q['place']; bad = []
            sp, sh = P.step(pick, z0, h0, c); sp, sh = complex(sp), float(sh)
            if abs(sp - d['spot']) > 1e-12 or abs(sh - d['height']) > 1e-12: bad.append('the new point is not P.step\'s')
            info = {}; a = np.asarray(draw(k, stage(2, p)[1], info)); far = []
            for tag, vv in (('main', v), ('round', enlarged_view(v, RP) if RP['drawn'] else None)):
                if vv is None: continue
                want = fin(vv.at(d['after'], d['after_up'])); got = _amber_at(a, want)
                off = 99.0 if got is None else math.hypot(got[0] - want[0], got[1] - want[1]); far.append('%s %.2f' % (tag, off))
                if off > 1.0: bad.append('the amber dot is %.2f points off in the %s picture' % (off, tag))
                if abs(info['amber'][tag][0] - want[0]) > 1e-6 or abs(info['amber'][tag][1] - want[1]) > 1e-6: bad.append('the amber dot was drawn at another place (%s)' % tag)
            ring = ''
            if pick in ('far', 'side', 'near'):
                tag = 'round' if RP['drawn'] else 'main'; mid, rad, dist, twin = info['circle'][tag]
                ring = '; the fresh circle passes %.4f points from the picked point%s' % (abs(rad - dist), '' if twin is None else ', %.4f from the twin' % abs(rad - twin))
                if abs(rad - dist) > 1.0 or (twin is not None and abs(rad - twin) > 1.0): bad.append('the fresh circle misses the picked point')
            want = [LABEL_PICK[pick], LABEL_NEW % sh]; texts2 = [L['text'] for L in info['labels']]
            if texts2 != want: bad.append('step 2\'s labels are %r' % texts2)
            # step 3
            zs, hs = P.path(pick, z0, h0, c, HOPS); okf, what = P.fate(pick, z0, h0, c)
            info3 = {}; f3 = np.asarray(draw(k, stage(3, p)[1], info3)); hopsf = {}; af = np.asarray(draw(k, stage(3, p)[0] + HOPS, hopsf))
            dots = [fin(v.at(z, h)) for z, h in zip(zs, hs)]
            if len(hopsf['dots']) != HOPS + 1 or max(math.hypot(a_[0] - b_[0], a_[1] - b_[1]) for a_, b_ in zip(hopsf['dots'], dots)) > 1e-6: bad.append('step 3\'s dots are not P.path\'s')
            if hopsf['numbers'] != [S.two(h) for h in hs]: bad.append('step 3\'s numbers are %r' % hopsf['numbers'])
            white = 0
            for x, y in dots:
                if 0 <= int(y) < B.SIZE[1] and 0 <= int(x) < B.SIZE[0] and af[int(y), int(x)].min() > 235: white += 1
            verdict = info3['labels'][0]['text']
            if verdict != (LABEL_KEPT if okf else LABEL_DISCARDED): bad.append('the verdict is %r' % verdict)
            # the upright line, read off the frame: every row from the upper edge down to the starting point's dot
            # (the rows that a number's or a label's white ground covers are passed over; a row may differ where the
            # line changes its colour, and where a joining line or a label's thin line crosses it)
            x0, y0 = fin(v.at(z0)); yd = fin(v.at(z0, h0))[1]; col = f3[:, int(x0)].astype(int); miss = 0; rows = 0; hh, kp = P.column(pick, z0, c, cs['edge'], 4 * B.SIZE[1])
            covered = [b for b in hopsf['number_boxes']] + [L['box'] for L in info3['labels']]
            for y in range(1, int(yd - B.R_POINT - 3)):
                if any(b[0] - 3 <= x0 <= b[2] + 3 and b[1] - 3 <= y + 0.5 <= b[3] + 3 for b in covered): continue
                hgt = (y0 - (y + 0.5)) / (v.pxu * v.cos); kept_here = bool(kp[min(len(kp) - 1, int(round(hgt / cs['edge'] * (len(kp) - 1))))])
                is_dark = col[y, 0] < 110 and col[y, 1] < 110; is_red = col[y, 0] > 150 and col[y, 1] < 120 and col[y, 2] < 120
                rows += 1
                if (kept_here and not is_dark) or (not kept_here and not is_red): miss += 1
            if miss > 6: bad.append('the upright line differs from P.column in %d of %d rows' % (miss, rows))
            Hf = None
            if not q['column'] == 'every':
                j = int(np.argmin(P.column(pick, z0, c, COUNT_TOP, COUNT_N)[1])); Hf = float(np.linspace(0.0, COUNT_TOP, COUNT_N)[j - 1])
                if not (Hf - 1e-9 <= q['H'] <= Hf + COUNT_TOP / (COUNT_N - 1) + 1e-9): bad.append('H %.4f does not lie in the count\'s step above %.4f' % (q['H'], Hf))
            if info3['labels'][1]['text'] != column_label_text(q): bad.append('the upright line\'s label is %r' % info3['labels'][1]['text'])
            # the numbers in the lines and labels
            fc = facts(cs, pick, tops[str(k)][pick]); lines = {n: S.stage_line(n, p, fc) for n in S.BY_PICK}
            want_nums = {2: [S.two(sh)], 3: ([] if okf else [str(what)]) + ([] if q['column'] == 'every' else [S.two(q['H'])]),
                         4: [] if tops[str(k)][pick] is None else [S.two(tops[str(k)][pick])]}
            for n in (2, 3, 4):
                got_nums = re.findall(r'\d+\.\d+|(?<=after )\d+(?= iterations)', lines[n][2:])
                got_nums = [g for g in got_nums if not (n == 4 and g in ('2', '6'))]
                if got_nums != want_nums[n]: bad.append('the numbers of step %d\'s line are %r, counted %r' % (n, got_nums, want_nums[n]))
            if q['gaps']: bad.append('the kept heights over the spot are NOT one unbroken stretch (%d kept above the first discarded)' % q['gaps'])
            worst = max(worst, 999 if bad else 0)
            say('   pick %d (%s): new height %.5f over (%.4f, %.4f); the amber dot off by (points): %s%s' % (p + 1, P.WORD[pick], sh, sp.real, sp.imag, ', '.join(far), ring))
            say('        step 3: heights %s; %s; kept over the spot: %s; the upright line read off the frame differs in %d of %d rows; %d of %d dots\' middles are white on the frame'
                % (' '.join(S.two(h) for h in hs), ('kept (%.1e high after %d)' % (what, P.NIT)) if okf else 'flies off after %d' % what,
                   'at every height up to %g' % COUNT_TOP if q['column'] == 'every' else 'up to %.4f (%s the picture)' % (q['H'], 'inside' if q['column'] == 'inside' else 'above'), miss, rows, white, len(dots)))
            say('        labels: %s | %s' % (' | '.join(texts2), ' | '.join(L['text'] for L in info3['labels'])))
            for n in (2, 3, 4): say('        line %d: %s' % (n, lines[n]))
            say('        -> %s' % ('all as counted' if not bad else 'FAULTS: ' + '; '.join(bad)))
    return worst


def main(argv):
    ks = [int(a) for j, a in enumerate(argv) if a.isdigit() and (j == 0 or argv[j - 1] not in ('--only', '--procs'))] or list(B.K_ALL)
    for a in argv:
        if a.startswith('--') and a not in ('--only', '--procs', '--check'): raise SystemExit('unknown switch %s (known here: --only, --procs, --check)' % a)
    for k in ks:
        if k not in B.K_ALL: raise SystemExit('fractals are %s' % (B.K_ALL,))
    print('frames of %d x %d, %d a second; frames per step %s; %d for every pick and %d for each of the %d picks, %d in all; hold %s; a hop stays %d ms'
          % (B.SIZE[0], B.SIZE[1], FPS, [COUNTS[n] for n in S.STAGES], N_FIXED, N_PICK, len(PICKS), NFRAMES, S.HOLD_MS, S.SLOW_MS), flush=True)
    for n in S.STAGES: print('   step %d: %s' % (n, ', '.join('%s %d' % q for q in PARTS[n])), flush=True)
    t0 = time.time(); J = prepare_shapes(ks)
    for k in ks:
        RP = context(k)['round']
        print('%s: the round picture: enlargement %.2f, radius %d at (%d, %d) -> %s' % (B.F[k]['name'], RP['times'], RP['R'], RP['at'][0], RP['at'][1], 'drawn' if RP['drawn'] else 'not drawn'), flush=True)
    if '--check' in argv:
        lines = []
        def say(s):
            print(s, flush=True); lines.append(s)
        worst = check(ks, say, J['tops']); os.makedirs(TRIAL, exist_ok=True)
        say('the checks by numbers: %s' % ('all hold' if worst == 0 else 'FAULTS, see above'))
        if ks == list(B.K_ALL):
            with open(os.path.join(TRIAL, 'frames_check.txt'), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
        return 0 if worst == 0 else 1
    only = None
    if '--only' in argv: only = sorted(set(int(x) for x in argv[argv.index('--only') + 1].split(',') if x.strip() != ''))
    procs = int(argv[argv.index('--procs') + 1]) if '--procs' in argv else 5
    which = only if only is not None else list(range(NFRAMES)); folder = TRIAL if only is not None else FRAMES
    per = max(1, min(len(which), (2 * procs) // len(ks))); jobs = [(k, which[q::per], folder, CTX[k]) for q in range(per) for k in ks if which[q::per]]
    if len(jobs) == 1 or procs <= 1: done = [do_frames(j) for j in jobs]
    else:
        import multiprocessing as mp
        with mp.Pool(min(len(jobs), procs)) as pool: done = pool.map(do_frames, jobs, chunksize=1)
    for k in ks:
        print('%s: %d frames in %s (%.0f s of drawing)' % (B.F[k]['name'], sum(n for kk, n, _ in done if kk == k), os.path.join(folder, str(k)), sum(s for kk, _, s in done if kk == k)), flush=True)
    if only is None:
        for k in ks:
            d = os.path.join(FRAMES, str(k)); keep = set(names())
            for nm in os.listdir(d):                                # nothing of an older, longer run stays behind
                if nm not in keep: os.remove(os.path.join(d, nm))
            if not all(os.path.isfile(os.path.join(d, nm)) for nm in keep): raise SystemExit('frames of fractal %d are missing' % k)
            print('   ' + write_timeline(k, J['tops']), flush=True); print('   ' + run_sheet(k), flush=True)
    print('done in %.0f s' % (time.time() - t0), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
