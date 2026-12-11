# -*- coding: utf-8 -*-
"""base.py : everything the frames of the two playing slides are drawn from.

    python base.py            draws looks\\base_0.png, base_1.png, base_3.png: for each fractal the six pictures of the
                              two stills (upper row "straight down", lower row "the sphere"), each a finished frame
    python base.py 1 3        only these fractals
    python base.py --time     also says how long the pieces take

The three fractals stand in the one table FRACTALS below. A frame is made like this (BASE.md says it at length):

    import base as B
    img = B.frame()                       # an empty frame, drawn at twice the size
    v = B.view2(k)                        # the eye 38 degrees above the plate, placed for slide 2
    B.plate(img, v); B.spot(img, v, B.F[k]['spot']); ...
    B.finish(img, 'f_000.png')            # made smaller, saved

The shape of a fractal (where it is, which colour each bulb has) is worked out once, at the fineness the frames are
drawn at, and kept in cache\\flat_<k>.npz.
"""
import os, sys, math, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
# GRID: the grid the flat fractal is worked out on is this many times as fine as the pictures need (1). A finer one is
# only for the solids of the 3D view's finest choice (cslide.py --tiles sets SLIDES_GRID before anything is worked
# out): no picture is drawn from it. What is worked out on it is kept in a folder of its own.
GRID = max(1, int(os.environ.get('SLIDES_GRID', '1')))
CACHE = os.path.join(HERE, 'cache' if GRID == 1 else 'cache_g%d' % GRID); LOOKS = os.path.join(HERE, 'looks')

# ====================================================================================================================
# THE THREE FRACTALS, one row each
#   c        the fractal's c                     colours  how many bulb colours (grey, green, pink, brown in this order)
#   pxu      picture points to a unit in the finished frame
#   angle    degrees the plate is rotated about the fractal's middle (counted the way angles of the plane are counted)
#   window   the part of the rotated plate that is shown: from, to across; from, to deep (front, back)
#   fades    which end fades out and over what width: {'r': width} the right end, {'l': width} the left, {} none
#   spot     the flat point under the point (a place of the fractal's own plane, before the plate is rotated)
#   height   how high the point stands = the size of its sphere and of the circle
#   higher   how high the higher point of slide 2 stands        cut   where the solid of slide 2 is cut off
#   strokes  where the short strokes stand that go on upward from the cut (places across the rotated plate)
#   mid2     where the middle of the window stands in a frame of slide 2 (picture points from the frame's top left)
#   mid3     the same for slide 3 (the same place for every height of the eye)
# The Basilica's row is the two stills'. The Rabbit's and Twisted's angle, window, spot and height are what
# basework\search.py found (its printed result: basework\search_result.txt); higher = 2.3 * height, cut = 3 * height.
# ====================================================================================================================
FRACTALS = {
    0: {'name': 'Basilica', 'c': complex(-1.0, 0.0), 'colours': 2, 'pxu': 328.0, 'angle': 0.0,
        'window': (-1.72, 0.92, -0.86, 0.86), 'fades': {'r': 0.26},
        'spot': complex(0.24, 0.08), 'height': 0.20, 'higher': 0.46, 'cut': 0.60,
        'strokes': (-1.22, -0.80, -0.36, 0.36), 'mid2': (480, 381), 'mid3': (480, 300),
        'grid': (-1.80, 1.80, -1.00, 1.00)},
    1: {'name': 'Rabbit', 'c': complex(-.122561, .744862), 'colours': 3, 'pxu': 381.09, 'angle': 230.0,
        'window': (-1.3613, 0.9111, -0.7400, 0.7400), 'fades': {'r': 0.2230},
        'spot': complex(0.62, -0.54), 'height': 0.18, 'higher': 0.414, 'cut': 0.54,
        'strokes': None, 'mid2': (480, 397), 'mid3': (480, 300), 'grid': None},
    3: {'name': 'Twisted', 'c': complex(.255, .555), 'colours': 4, 'pxu': 380.04, 'angle': 240.0,
        'window': (-1.3199, 0.9588, -0.7420, 0.7420), 'fades': {'r': 0.2237},
        'spot': complex(0.43, -0.64), 'height': 0.10, 'higher': 0.23, 'cut': 0.30,
        'strokes': (-0.889, -0.527, 0.161, 0.476), 'mid2': (480, 369), 'mid3': (480, 300), 'grid': None},
}
F = FRACTALS
K_ALL = (0, 1, 3)

SIZE = (960, 600)                    # the finished frame, every frame of both slides
SS = 2 * GRID                        # everything is drawn this many times as large and made smaller at the end (2); the grid's step is 1 / SS of a picture point
EYE_LOW = 38.0                       # degrees the lowered eye stands above the plate; 90 is straight above
INK = (31, 35, 40); WHITE = (255, 255, 255); GREY = (110, 114, 120)
BALL = (58, 122, 204); BALL_RIM = (44, 92, 160); LIGHT = (235, 240, 248)     # the sphere, its dashed outline under the plate, what is seen through it
COLOURS = [(193, 188, 177), (26, 144, 106), (197, 104, 140), (166, 117, 76)]  # grey, green, pink, brown as the stills and slide 1's solids show them
THICK = 7.0                          # picture points (at twice the size) the plate's dark rim shows under it from the lowered eye
R_POINT, R_SPOT = 6.5, 5.6           # the point's and the spot's dot
STROKE_AT = (0.189, 0.348, 0.515, 0.788)     # where the strokes above the solid stand when a row names none: shares of the window's width


# ------------------------------------------------------------------------------------------------ small helpers
def faint(col, strong):
    """the colour col drawn weaker on white: strong 1 is col, 0 is white"""
    return tuple(int(255 - (255 - c) * strong) for c in col)


def ease(t):
    """slow at both ends: 0 -> 0, 1 -> 1"""
    t = min(1.0, max(0.0, float(t))); return t * t * (3 - 2 * t)


_FONTS = {False: ('segoeui.ttf', 'arial.ttf', 'DejaVuSans.ttf', 'LiberationSans-Regular.ttf'),
          True: ('segoeuib.ttf', 'arialbd.ttf', 'DejaVuSans-Bold.ttf', 'LiberationSans-Bold.ttf')}
_fonts = {}


def font(px, bold=False):
    key = (int(px), bool(bold))
    if key not in _fonts:
        f = None
        for name in _FONTS[bool(bold)]:
            try: f = ImageFont.truetype(name, int(px)); break
            except Exception: pass
        if f is None:
            try: f = ImageFont.load_default(int(px))
            except Exception: f = ImageFont.load_default()
        _fonts[key] = f
    return _fonts[key]


def frame():
    """an empty frame: white, at twice the finished size (RGBA)"""
    return Image.new('RGBA', (SIZE[0] * SS, SIZE[1] * SS), WHITE + (255,))


def finish(img, path=None):
    """the frame made smaller to SIZE (RGB); saved if a path is given (put in its place in one move)"""
    out = img.convert('RGB').resize(SIZE, Image.LANCZOS)
    if path:
        tmp = path + '.part'; out.save(tmp, 'PNG'); os.replace(tmp, path)
    return out


def _layer(img): return Image.new('RGBA', img.size, (0, 0, 0, 0))


def _put(img, ov, strong=1.0):
    """lays the layer ov over img, the whole of it weaker by strong"""
    if strong <= 0: return
    if strong < 1: ov.putalpha(ov.getchannel('A').point(lambda a: int(a * strong)))
    img.alpha_composite(ov)


def _put_tile(img, tile, x, y):
    """lays the RGBA tile over img with its top left at (x, y); what sticks out of img is left out"""
    x, y = int(x), int(y); W, H = img.size; w, h = tile.size
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    if (x0, y0, x1, y1) != (x, y, x + w, y + h): tile = tile.crop((x0 - x, y0 - y, x1 - x, y1 - y))
    img.alpha_composite(tile, (x0, y0))


# ------------------------------------------------------------------------------------- the fractal's shape (cache)
def _rot(k):
    a = math.radians(F[k]['angle']); return complex(math.cos(a), math.sin(a))


def _work_out(k):
    """the flat fractal of row k on the rotated plate, one place per drawn picture point: where it is, and the colour
    number of the bulb every place belongs to (the number of iterations until the bulb's deepest point first lands
    in the middle bulb, counted round in twos, threes, fours)."""
    row = F[k]; c = row['c']; rot = _rot(k); step = 1.0 / (row['pxu'] * SS); X0, X1, Y0, Y1 = row['window']
    if row['grid']: gx0, gx1, gy0, gy1 = row['grid']
    else:
        g = np.arange(-2.0, 2.0, 0.01); z = g[None, :] + 1j * g[:, None]; z0 = z.copy(); ins = np.ones(z.shape, bool)
        for _ in range(240):
            z[ins] = z[ins] * z[ins] + c; ins &= (np.abs(z) <= 2.0); z[~ins] = 0
        p = z0[ins] * rot
        gx0 = min(p.real.min() - 0.06, X0 - 0.01); gx1 = max(p.real.max() + 0.06, X1 + 0.01)
        gy0 = min(p.imag.min() - 0.06, Y0 - 0.01); gy1 = max(p.imag.max() + 0.06, Y1 + 0.01)
    xs = np.arange(gx0, gx1, step); ys = np.arange(gy1, gy0, -step)
    z = (xs[None, :] + 1j * ys[:, None]) / rot; inside = np.ones(z.shape, bool)
    for _ in range(240):
        z[inside] = z[inside] * z[inside] + c
        inside &= (np.abs(z) <= 2.0)
        z[~inside] = 0
    del z
    er = ndi.binary_erosion(inside, structure=ndi.generate_binary_structure(2, 1))
    lab, n = ndi.label(er)
    idx = ndi.distance_transform_edt(lab == 0, return_distances=False, return_indices=True)
    full = lab[idx[0], idx[1]]; del idx
    dt = ndi.distance_transform_edt(er)
    pos = np.array(ndi.maximum_position(dt, lab, index=np.arange(1, n + 1))); del dt
    def lab_at(w):
        p = w * rot
        ix = np.clip(np.round((p.real - xs[0]) / step).astype(int), 0, len(xs) - 1)
        iy = np.clip(np.round((ys[0] - p.imag) / step).astype(int), 0, len(ys) - 1)
        return full[iy, ix]
    u0 = lab_at(np.array([0j]))[0]
    w = (xs[pos[:, 1]] + 1j * ys[pos[:, 0]]) / rot; cnt = np.zeros(n, int); live = np.ones(n, bool)
    for _ in range(60):
        live &= (lab_at(w) != u0)
        if not live.any(): break
        w[live] = w[live] * w[live] + c; cnt[live] += 1
        w[np.abs(w) > 2] = 0
    per = row['colours']; num = np.zeros(n + 1, np.uint8); num[1:] = (per - cnt % per) % per
    return xs[0], ys[0], step, inside, num[full]


def _sig(k):
    row = F[k]; return '%r|%r|%r|%r|%r|%r|%d' % (row['c'], row['colours'], row['pxu'], row['angle'], row['window'], row['grid'], SS)


_shapes = {}


def shape(k):
    """the flat fractal of row k: dict with x0, y0 (the plate place of the grid's first place, top left), step,
    'inside' (bool, [down, across]) and 'num' (the colour number of the bulb at every place). Worked out once and
    kept in cache\\flat_<k>.npz; worked out again when the row has changed."""
    if k in _shapes: return _shapes[k]
    path = os.path.join(CACHE, 'flat_%d.npz' % k); S = None
    if os.path.isfile(path):
        try:
            with np.load(path, allow_pickle=False) as Z:
                if str(Z['sig']) == _sig(k):
                    S = {'x0': float(Z['x0']), 'y0': float(Z['y0']), 'step': float(Z['step']), 'inside': Z['inside'], 'num': Z['num']}
        except Exception: S = None
    if S is None:
        x0, y0, step, inside, num = _work_out(k)
        os.makedirs(CACHE, exist_ok=True); tmp = os.path.join(CACHE, 'flat_%d.%d.part.npz' % (k, os.getpid()))
        np.savez_compressed(tmp, sig=_sig(k), x0=x0, y0=y0, step=step, inside=inside, num=num); os.replace(tmp, path)
        S = {'x0': float(x0), 'y0': float(y0), 'step': float(step), 'inside': inside, 'num': num}
    _shapes[k] = S; return S


def is_inside(k, z):
    """is the place z of the fractal's own plane in the flat fractal? (array in, array out)"""
    S = shape(k); p = np.asarray(z) * _rot(k)
    ix = np.round((p.real - S['x0']) / S['step']).astype(int); iy = np.round((S['y0'] - p.imag) / S['step']).astype(int)
    ok = (ix >= 0) & (iy >= 0) & (ix < S['inside'].shape[1]) & (iy < S['inside'].shape[0])
    return ok & S['inside'][np.clip(iy, 0, S['inside'].shape[0] - 1), np.clip(ix, 0, S['inside'].shape[1] - 1)]


def inside_at(k, p):
    """is the place p of the ROTATED plate in the flat fractal, asked of the formula itself and not of the grid?
    (array in, array out; the grid's own places are asked the same way: _work_out). A row that is not a fractal of
    one c (the shape where every point is its own c) says itself where it is: its 'inside_at' (mset.py); None: it does not"""
    c = F[k]['c']
    if not isinstance(c, (int, float, complex)):
        own = F[k].get('inside_at'); return None if own is None else own(np.asarray(p, complex))
    z = (np.asarray(p, complex) / _rot(k)).copy(); inside = np.ones(z.shape, bool)
    for _ in range(240):
        z[inside] = z[inside] * z[inside] + c
        inside &= (np.abs(z) <= 2.0)
        z[~inside] = 0
    return inside


_crops = {}


def _crop(k):
    """the shown part of the plate from straight above, at drawn size: its colours with the fading end going white,
    the same without fading, where the fractal is, and how strong every column is (1 in the picture, 0 at a fading end)"""
    if k in _crops: return _crops[k]
    S = shape(k); row = F[k]; X0, X1, Y0, Y1 = row['window']; step = S['step']
    ix0 = int(round((X0 - S['x0']) / step)); ix1 = int(round((X1 - S['x0']) / step))
    iy0 = int(round((S['y0'] - Y1) / step)); iy1 = int(round((S['y0'] - Y0) / step))
    ins = S['inside'][iy0:iy1, ix0:ix1]; num = S['num'][iy0:iy1, ix0:ix1]
    colfull = np.array(COLOURS, np.uint8)[num]
    x = S['x0'] + (ix0 + np.arange(ix1 - ix0)) * step; ramp = np.ones(len(x))
    if 'r' in row['fades']: ramp *= np.clip((X1 - x) / row['fades']['r'], 0, 1)
    if 'l' in row['fades']: ramp *= np.clip((x - X0) / row['fades']['l'], 0, 1)
    top = np.full(ins.shape + (3,), 255.0); top[ins] = colfull[ins]
    top = 255 - (255 - top) * ramp[None, :, None]
    C = {'top': Image.fromarray(top.astype(np.uint8)), 'mask': Image.fromarray((ins * 255 * ramp[None, :]).astype(np.uint8)),
         'colfull': Image.fromarray(colfull), 'ins': Image.fromarray((ins * 255).astype(np.uint8)), 'ramp': ramp,
         'PW': ins.shape[1], 'PH': ins.shape[0], 'ix0': ix0, 'iy0': iy0}
    _crops[k] = C; return C


# ------------------------------------------------------------------------------------------------------- the view
class View:
    """Where a place of space goes in a frame. k: the fractal; el: degrees the eye stands above the plate (90 straight
    above, EYE_LOW the lowered eye, anything between); mid: where the middle of the window stands in the finished
    frame (picture points; it is the same place for every el). All places it gives are in DRAWN points (finished
    points times SS), the measure every piece below works in."""
    def __init__(self, k, el=EYE_LOW, mid=None):
        self.k = k; self.row = F[k]; self.el = float(el); self.e = math.radians(self.el)
        self.mid = tuple(mid) if mid is not None else self.row['mid3']
        self.pxu = self.row['pxu']; self.u = self.pxu * SS            # drawn points to a unit
        X0, X1, Y0, Y1 = self.row['window']; self.xc, self.yc = (X0 + X1) / 2.0, (Y0 + Y1) / 2.0
        self.rot = _rot(k); self.sin, self.cos = math.sin(self.e), math.cos(self.e)

    def pxy(self, p, up=0.0):
        """a place p of the ROTATED plate (complex, or an array of them), up units above it -> (x, y) drawn points"""
        p = np.asarray(p)
        sx = self.mid[0] * SS + (p.real - self.xc) * self.u
        sy = self.mid[1] * SS - (p.imag - self.yc) * self.u * self.sin - np.asarray(up) * self.u * self.cos
        return sx, sy

    def xy(self, z, up=0.0):
        """a place z of the fractal's own plane, up units above it -> (x, y) drawn points (arrays for arrays)"""
        return self.pxy(np.asarray(z) * self.rot, up)

    def pts(self, z, up=0.0):
        """the same as a list of (x, y), ready for a line or a polygon"""
        sx, sy = self.xy(z, up); return list(zip(np.atleast_1d(sx).tolist(), np.atleast_1d(sy).tolist()))

    def at(self, z, up=0.0):
        """one place -> (x, y)"""
        sx, sy = self.xy(z, up); return float(sx), float(sy)

    def ppts(self, p, up=0.0):
        sx, sy = self.pxy(p, up); return list(zip(np.atleast_1d(sx).tolist(), np.atleast_1d(sy).tolist()))

    def on_plate(self, a):
        """the direction that points at angle a (radians) ACROSS THE PICTURE's plate, as a step of the fractal's own
        plane of length 1: view.on_plate(0) points to the right of the picture, on_plate(pi / 2) to the back"""
        return complex(math.cos(a), math.sin(a)) / self.rot

    def corner(self):
        """(x, y, wide, high) of the window as it lies in the frame, drawn points"""
        C = _crop(self.k); TP = C['PH'] * self.sin
        return self.mid[0] * SS - C['PW'] / 2.0, self.mid[1] * SS - TP / 2.0, C['PW'], TP


def view2(k):
    """the view of every frame of slide 2: the lowered eye, the window placed so that the solid and the strokes have room"""
    return View(k, EYE_LOW, F[k]['mid2'])


def view3(k, el=EYE_LOW):
    """a view of slide 3: el = 90 from straight above, EYE_LOW the lowered eye, anything between on the way down"""
    return View(k, el, F[k]['mid3'])


# ------------------------------------------------------------------------------------------------------ the plate
_plates = {}


def _plate_at(k, el):
    key = (k, round(el, 3))
    if key in _plates: return _plates[key]
    C = _crop(k); TP = max(1, int(round(C['PH'] * math.sin(math.radians(el)))))
    if TP == C['PH']: top, mask = C['top'], C['mask']
    else: top = C['top'].resize((C['PW'], TP), Image.LANCZOS); mask = C['mask'].resize((C['PW'], TP), Image.LANCZOS)
    dark = Image.eval(top, lambda c: int(c * 0.72))
    if len(_plates) > 12: _plates.pop(next(iter(_plates)))
    _plates[key] = (top, mask, dark); return _plates[key]


def plate(img, view, strong=1.0):
    """the flat fractal as a thin plate, each bulb in its colour, the fading end going white. From straight above it
    is the flat picture; as the eye comes down its dark rim shows under it."""
    if strong <= 0: return
    top, mask, dark = _plate_at(view.k, view.el)
    if strong < 1: mask = mask.point(lambda a: int(a * strong))
    x, y, _, TP = view.corner(); x = int(round(x)); y = int(round(view.mid[1] * SS - top.size[1] / 2.0))
    thick = int(round(THICK * SS * view.cos / math.cos(math.radians(EYE_LOW))))
    if thick > 0: img.paste(dark, (x, y + thick), mask)
    img.paste(top, (x, y), mask)


# ------------------------------------------------------------------------------------------------------ the solid
_solids = {}


def _solid_at(k, el):
    """what the solid is drawn from, for one height of the eye: the tilted plate's colours and place, how light each
    wall is by the way it faces, the colour of the bulb each wall belongs to, and for every place of the picture the
    nearest place of the fractal's rim above it."""
    key = (k, round(el, 3))
    if key in _solids: return _solids[key]
    C = _crop(k); e = math.radians(el); s = math.sin(e); u = F[k]['pxu'] * SS
    PW = C['PW']; TP = max(1, int(round(C['PH'] * s)))
    colplate = np.asarray(C['colfull'].resize((PW, TP), Image.LANCZOS)).astype(np.float32)
    mask = np.asarray(C['ins'].resize((PW, TP), Image.LANCZOS)) > 127
    g = ndi.gaussian_filter(mask.astype(np.float32), 3.2 * SS); gy, gx = np.gradient(g)
    nx, ny = -gx, -gy * s; nn = np.hypot(nx, ny) + 1e-9; nx, ny = nx / nn, ny / nn       # which way a wall faces (right, towards the eye)
    wall = 0.56 + 0.36 * np.clip(nx * -0.50 + ny * 0.87, 0, 1)                            # the light comes from the front left
    # a wall takes the colour of the bulb it belongs to, not of every tiny bulb along it: the colour a little way inside
    gb = ndi.gaussian_filter(mask.astype(np.float32), (9 * SS * s, 9 * SS)); by, bx = np.gradient(gb)
    by = by * s; bn = np.hypot(bx, by) + 1e-9; step_in = 23.0 * SS
    rr, cc = np.mgrid[0:TP, 0:PW].astype(np.float32)
    src = [np.clip(rr + by / bn * step_in * s, 0, TP - 1), np.clip(cc + bx / bn * step_in, 0, PW - 1)]
    soft = np.dstack([ndi.gaussian_filter(ndi.map_coordinates(colplate[..., i], src, order=1), 2 * SS) for i in range(3)])
    softwall = (soft * wall[..., None]).astype(np.float32)
    rows = np.arange(TP, dtype=np.int32)[:, None]
    last = np.maximum.accumulate(np.where(mask, rows, -1), axis=0).astype(np.int32)      # the last place of the fractal at or above each row
    padded = np.pad(mask, 1, mode='edge'); edge = mask & ~ndi.binary_erosion(padded, iterations=max(1, SS))[1:-1, 1:-1]
    xs = F[k]['window'][0] + (np.arange(PW) + 0.5) / u; ramp = np.ones(PW, np.float32)
    if 'r' in F[k]['fades']: ramp *= np.clip((F[k]['window'][1] - xs) / F[k]['fades']['r'], 0, 1)
    if 'l' in F[k]['fades']: ramp *= np.clip((xs - F[k]['window'][0]) / F[k]['fades']['l'], 0, 1)
    P = {'colplate': colplate, 'mask': mask, 'softwall': softwall, 'last': last, 'edge': edge, 'ramp': ramp, 'TP': TP, 'PW': PW}
    if len(_solids) > 3: _solids.pop(next(iter(_solids)))
    _solids[key] = P; return P


def solid(img, view, height, strong=1.0):
    """the flat fractal pushed straight up to `height` units (0: only its upper side, F[k]['cut']: the still's solid),
    drawn sharp: walls shaded by the way they face, each in the colour of the bulb it belongs to, a thin dark line
    round the cut. The fading end goes white. It stands on the plate's upper side; the plate is not drawn by it."""
    if strong <= 0: return
    P = _solid_at(view.k, view.el); TP, PW = P['TP'], P['PW']
    J = max(0, int(round(height * view.u * view.cos))); Hc = TP + J
    R = np.arange(Hc, dtype=np.int32)[:, None]
    prev = P['last'][np.minimum(R[:, 0], TP - 1)]                     # the nearest rim above each place of the picture
    depth = R - prev; seen = (prev >= 0) & (depth <= J); top = seen & (depth == 0)
    pr = np.clip(prev, 0, TP - 1); cols = np.broadcast_to(np.arange(PW)[None, :], prev.shape)
    rgb = P['softwall'][pr, cols] * (0.84 + 0.16 * (J - np.clip(depth, 0, J)) / float(max(J, 1)))[..., None]
    rgb[:TP][top[:TP]] = P['colplate'][top[:TP]]
    line = min(1.0, J / (6.0 * SS))                                   # the line round the cut comes with the first of the rise
    e = np.zeros((Hc, PW), bool); e[:TP] = P['edge']
    rgb[e] *= (1 - 0.38 * line)
    rgb = 255 - (255 - rgb) * P['ramp'][None, :, None]
    tile = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), seen * (255.0 * min(1.0, strong))]).astype(np.uint8), 'RGBA')
    x = int(round(view.mid[0] * SS - PW / 2.0)); y = int(round(view.mid[1] * SS - TP / 2.0)) - J
    _put_tile(img, tile, x, y)


def stroke_places(k):
    """the places of the rotated plate where the strokes above the solid stand: on the fractal's back edge"""
    S = shape(k); row = F[k]; X0, X1, Y0, Y1 = row['window']
    xs_ = row['strokes'] if row['strokes'] else [X0 + f * (X1 - X0) for f in STROKE_AT]
    out = []
    for x_ in xs_:
        col = S['inside'][:, int(round((x_ - S['x0']) / S['step']))]
        if col.any(): out.append(complex(x_, S['y0'] - int(np.argmax(col)) * S['step']))
    return out


def strokes(img, view, strong=1.0, height=None):
    """the short strokes with arrowheads that go on upward from the cut: the shape does not end there.
    height: where the solid's upper side is (default: the cut)."""
    if strong <= 0: return
    h = F[view.k]['cut'] if height is None else height
    ov = _layer(img); d = ImageDraw.Draw(ov)
    for p in stroke_places(view.k):
        x, y = view.ppts(p, h)[0]
        for i in range(3):
            y0 = y - (12 + i * 22) * SS; d.line([(x, y0), (x, y0 - 12 * SS)], fill=faint(GREY, 1.0 - 0.28 * i) + (255,), width=int(2.0 * SS))
        d.polygon([(x, y - 82 * SS), (x - 6 * SS, y - 68 * SS), (x + 6 * SS, y - 68 * SS)], fill=faint(GREY, 0.45) + (255,))
    _put(img, ov, strong)


# --------------------------------------------------------------------------------- the point, the spot, the line
def point(img, view, z, up, strong=1.0, ink=1.0):
    """a point in space: a white dot with a dark rim, `up` units above the flat place z.
    strong: how much of it is there (1 all, 0 nothing). ink: how dark its rim is (1 dark; the still's faint points: 0.48)."""
    if strong <= 0: return
    x, y = view.at(z, up); r = R_POINT * SS; ov = _layer(img)
    ImageDraw.Draw(ov).ellipse((x - r, y - r, x + r, y + r), fill=WHITE + (255,), outline=faint(INK, ink) + (255,), width=int(2.4 * SS))
    _put(img, ov, strong)


def spot(img, view, z, strong=1.0, ink=1.0):
    """a flat point: a dark dot with a white rim on the plate at z"""
    if strong <= 0: return
    x, y = view.at(z); r = R_SPOT * SS; ov = _layer(img)
    ImageDraw.Draw(ov).ellipse((x - r, y - r, x + r, y + r), fill=faint(INK, ink) + (255,), outline=WHITE + (255,), width=int(1.6 * SS))
    _put(img, ov, strong)


def line_down(img, view, z, top, bottom=0.0, strong=1.0, ink=1.0, light=False, trim=(0.0, 0.0), dash=None):
    """the dashed line straight above the flat place z, from `top` units up down to `bottom` units up.
    light: the line as it is seen through the sphere (pale, short dashes) instead of dark.
    trim: picture points left free at the upper and at the lower end (room for a dot).
    dash: (drawn, free) in picture points; by default 6.1, 6.1 dark and 3.45, 3.45 light, as in the stills.
    The dashes stand still on the picture while an end of the line moves: they are counted from the plate."""
    if strong <= 0: return
    x, yt = view.at(z, top); _, yb = view.at(z, bottom); _, y0 = view.at(z, 0.0)
    yt += trim[0] * SS; yb -= trim[1] * SS
    if yb - yt < 0.5: return
    on, off = dash if dash else ((3.45, 3.45) if light else (6.1, 6.1)); on *= SS; off *= SS; P = on + off
    col = (LIGHT if light else faint(INK, ink)) + (255,)
    ov = _layer(img); d = ImageDraw.Draw(ov); ub, ut = y0 - yb, y0 - yt            # measured upward from the plate
    n = int(math.floor(ub / P))
    while n * P < ut:
        a, b = max(n * P, ub), min(n * P + on, ut)
        if b - a > 0.3: d.line([(x, y0 - a), (x, y0 - b)], fill=col, width=int(2.0 * SS))
        n += 1
    _put(img, ov, strong)


# ------------------------------------------------------------------------- one iteration in two moves; the circle
def moved(k, z, sq=1.0, mv=1.0, about=None):
    """where the flat place z (complex or array) is at a moment of one iteration. The iteration is played in two
    moves: first SQUARE (sq from 0 to 1: angle a -> (1 + sq) a, distance r -> r ** (1 + sq)), then MOVE BY c
    (mv from 0 to 1: a straight slide by mv * c). moved(k, z) is z * z + c; moved(k, z, 0, 0) is z.
    about: a place near z from which the angle is counted on without a jump (for a circle: its middle); by
    default z itself (right for a single place, or for places close together given as one array's mean)."""
    z = np.asarray(z, complex); ref = complex(about) if about is not None else complex(np.mean(z))
    if abs(ref) < 1e-12: a = np.angle(z)
    else: a = math.atan2(ref.imag, ref.real) + np.angle(z / ref)
    w = np.abs(z) ** (1.0 + sq) * np.exp(1j * (1.0 + sq) * a) + mv * F[k]['c']
    return w if w.ndim else complex(w)


def rim(view, z0, size, n=361, a0=0.0, a1=2 * math.pi):
    """places on the circle round z0, counted by their direction across the picture (0 right, pi / 2 back)"""
    a = np.linspace(a0, a1, n); return z0 + size * (np.cos(a) + 1j * np.sin(a)) / view.rot


def circle(img, view, z0, size, sq=0.0, mv=0.0, strong=1.0):
    """the circle round the flat place z0 as a patch of the plane: four quarters painted alternately lighter and
    darker, and its rim. sq, mv: the moment of the iteration (0, 0 before; 1, 0 squared; 1, 1 after one iteration)."""
    if strong <= 0 or size <= 0: return
    k = view.k; ov = _layer(img); d = ImageDraw.Draw(ov)
    def go(z): return view.pts(moved(k, z, sq, mv, about=z0) if (sq or mv) else z)
    t_out = np.linspace(0, 1, 24)[:, None]
    for q in range(4):
        a0 = math.radians(25 + 90 * q); a1 = a0 + math.pi / 2
        d0, d1 = view.on_plate(a0), view.on_plate(a1)
        poly = np.concatenate([(z0 + size * t_out * d0).ravel(), rim(view, z0, size, 48, a0, a1), (z0 + size * t_out[::-1] * d1).ravel()])
        d.polygon(go(poly), fill=INK + (92 if q % 2 else 40,))
    d.line(go(rim(view, z0, size)), fill=INK + (255,), width=int(3.2 * SS), joint='curve')
    _put(img, ov, strong)


def moved_width(k, z0, size):
    """how wide the circle is after one iteration, at the narrowest through the place its middle goes to (units)"""
    a = np.linspace(0, 2 * math.pi, 361); w = moved(k, z0 + size * np.exp(1j * a), about=z0)
    return 2 * float(np.abs(w - moved(k, z0)).min())


# ------------------------------------------------------------------------------------------------------- the ball
def ball(img, view, z0, size, strong=1.0, under=1.0):
    """the sphere round the flat place z0 (its middle lies on the plate), shaded, with a highlight.
    strong: 1 the still's sphere, 0.20 the still's faint sphere, 0 nothing. under: how much of the half under the
    plate is shown (1: faintly, with its dashed outline, as in the still's picture 2; 0: not at all, as in picture 3).
    Any size, also very small. The spot, the line and the circle seen through it are drawn after it, over it."""
    if strong <= 0: return
    cx, cy = view.at(z0); R = size * view.u
    if R < 0.4: return
    r = int(math.ceil(R)) + 2; ix, iy = int(round(cx)), int(round(cy))
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; a = (xx - (cx - ix)) / R; b = -(yy - (cy - iy)) / R; rr = a * a + b * b
    w = np.sqrt(np.clip(1 - rr, 0, 1)); up = b * view.cos + w * view.sin
    L = np.array([-0.45, 0.55, 0.70]); L = L / np.linalg.norm(L); Hh = L + np.array([0, 0, 1.0]); Hh = Hh / np.linalg.norm(Hh)
    lam = np.clip(a * L[0] + b * L[1] + w * L[2], 0, 1); spec = np.clip(a * Hh[0] + b * Hh[1] + w * Hh[2], 0, 1) ** 46
    shade = 0.38 + 0.62 * lam
    rgb = np.clip(np.array(BALL)[None, None, :] * shade[..., None] + 255 * 0.42 * spec[..., None], 0, 255)
    edge = np.clip((1 - np.sqrt(rr)) * R / 1.2, 0, 1)                    # soft outline
    foot = np.clip(up * R / 1.2 + 0.5, 0, 1)                             # soft line where the sphere meets the plate
    alpha = (rr < 1) * edge * (foot * 0.93 + (1 - foot) * 0.20 * under) * 255 * strong
    _put_tile(img, Image.fromarray(np.dstack([rgb, alpha]).astype(np.uint8), 'RGBA'), ix - r, iy - r)
    if under > 0:
        ov = _layer(img); d = ImageDraw.Draw(ov); t = np.linspace(0.06, math.pi - 0.06, 90)
        _dashed(d, list(zip((cx + R * np.cos(t)).tolist(), (cy + R * np.sin(t)).tolist())), BALL_RIM + (255,), int(1.8 * SS), 6, 5)
        _put(img, ov, strong * under * min(1.0, R / (8.0 * SS)))


def _dashed(d, pts, col, width, on=9, off=7):
    i = 0
    while i < len(pts) - 1:
        d.line(pts[i:i + on + 1], fill=col, width=width); i += on + off


def ring(img, view, z0, size, strong=1.0):
    """the circle where the sphere meets the plate, drawn over the sphere: the far half dashed and pale (seen
    through the sphere), the near half dark"""
    if strong <= 0 or size <= 0: return
    ov = _layer(img); d = ImageDraw.Draw(ov); pts = view.pts(rim(view, z0, size, 241))
    _dashed(d, pts[:121], LIGHT + (255,), int(2.0 * SS))
    d.line(pts[120:], fill=INK + (255,), width=int(3.2 * SS), joint='curve')
    _put(img, ov, strong * min(1.0, size * view.u / (6.0 * SS)))


# ------------------------------------------------------------------------------------------------------ the arrow
def arrow(img, view, a, b, strong=1.0, grown=1.0):
    """a straight arrow on the plate from the flat place a to the flat place b. grown: the share of its length that
    is drawn, from a (1: the whole arrow)."""
    if strong <= 0 or grown <= 0: return
    (ax, ay), (bx, by) = view.at(a), view.at(b); L = math.hypot(bx - ax, by - ay)
    if L < 1e-6: return
    ux, uy = (bx - ax) / L, (by - ay) / L; g = min(1.0, grown); bx, by = ax + ux * L * g, ay + uy * L * g
    hd = min(13.0 * SS, L * g); ov = _layer(img); d = ImageDraw.Draw(ov); col = INK + (255,)
    if L * g > hd: d.line([(ax, ay), (bx - ux * hd * 0.8, by - uy * hd * 0.8)], fill=col, width=int(2.2 * SS))
    d.polygon([(bx, by), (bx - ux * hd - uy * hd * 0.42, by - uy * hd + ux * hd * 0.42), (bx - ux * hd + uy * hd * 0.42, by - uy * hd - ux * hd * 0.42)], fill=col)
    _put(img, ov, strong)


def arrow_ends(k, what):
    """from where to where the still's arrow runs (flat places a, b), for the fractal's spot and height.
    what = 'spot': from the spot to where it is after one iteration, a little room at both dots (slide 2).
    what = 'circle': from the circle's rim to the moved circle's rim, a little room at both (slide 3)."""
    row = F[k]; z0, h, pxu = row['spot'], row['height'], row['pxu']; z1 = moved(k, z0); dirn = (z1 - z0) / abs(z1 - z0)
    if what == 'spot': return z0 + dirn * (14.76 / pxu), z1 - dirn * (14.76 / pxu)
    a = np.linspace(0, 2 * math.pi, 1441); w = moved(k, z0 + h * np.exp(1j * a), about=z0) - z1
    back = float(np.abs(w[np.argmax((w * np.conj(-dirn)).real / np.abs(w))]))      # the moved rim on the line back to the circle
    return z0 + dirn * (h + 9.84 / pxu), z1 - dirn * (back + ARROW_ROOM / pxu)


ARROW_ROOM = 5.0                     # picture points between the arrow's tip and the moved circle's rim


# ------------------------------------------------------------------------------------------------------ the labels
def label(img, frm, to, text, side='l', strong=1.0):
    """a label in the stills' lettering: a thin grey line from the drawn place frm to the drawn place to, and the
    text beside `to` on a white ground. side 'l': the text begins at `to` (it stands to the right of the line's
    end); 'r': the text ends there."""
    if strong <= 0: return
    fnt = font(24 * SS, False); ov = _layer(img); d = ImageDraw.Draw(ov)
    if tuple(frm) != tuple(to): d.line([tuple(frm), tuple(to)], fill=GREY + (255,), width=int(1.4 * SS))      # words that name no place have no line
    tw = d.textlength(text, font=fnt); x = to[0] + 6 * SS if side == 'l' else to[0] - 6 * SS - tw
    d.rectangle((x - 4 * SS, to[1] - fnt.size * 0.62, x + tw + 4 * SS, to[1] + fnt.size * 0.62), fill=WHITE + (255,))
    d.text((x, to[1] - fnt.size * 0.66), text, fill=INK + (255,), font=fnt)
    _put(img, ov, strong)


# The stills' labels by name: the text, where the line starts and where it ends.
#   'from': ('point', which) the point's dot ('point' or 'higher'), ('spot',) the spot, ('spot1',) the spot after one
#           iteration, ('rim', a) the circle's rim in the direction a across the picture, ('moved', a) the place the
#           rim's place in the fractal's direction a goes to, ('moved_at', a) the moved rim in the direction a across
#           the picture from the place the circle's middle goes to, ('ball', fx, fy) a place on the sphere's picture
#           (shares of its size right and down from its middle), ('top',) the point on top of the sphere
#   'off':  a step from that place before the line starts (picture points right, down)
#   'to':   the line's end, picture points right and down from the place
#   'side': on which side of the line's end the text stands
LABELS = {
    's2.point':   {'text': 'the point', 'from': ('point', 'height'), 'off': (R_POINT, 0), 'to': (96, -6), 'side': 'l'},
    's2.higher':  {'text': 'a higher point', 'from': ('point', 'higher'), 'off': (R_POINT, 0), 'to': (96, -26), 'side': 'l'},
    's2.under':   {'text': 'the spot under both', 'from': ('spot',), 'off': (-4, 4), 'to': (-130, 142), 'side': 'r'},
    's2.spot':    {'text': 'the spot', 'from': ('spot',), 'off': (4, 4), 'to': (70, 70), 'side': 'l'},
    's2.after':   {'text': 'the spot after one iteration', 'from': ('spot1',), 'off': (0, -R_SPOT), 'to': (10, -118), 'side': 'r'},
    's3.before':  {'text': 'before', 'from': ('rim', 1.1), 'off': (0, 0), 'to': (46, -52), 'side': 'l'},
    's3.after1':  {'text': 'after one iteration', 'from': ('moved', 2.2), 'off': (0, 0), 'to': (-30, -96), 'side': 'r'},
    's3.point':   {'text': 'the point', 'from': ('top',), 'off': (0, -R_POINT), 'to': (60, -92), 'side': 'l'},
    's3.sphere':  {'text': 'its sphere', 'from': ('ball', -0.80, -0.42), 'off': (0, 0), 'to': ('ball', -1.0, -1.02, -70, 0), 'side': 'r'},
    's3.circle':  {'text': 'the circle', 'from': ('rim', -1.0), 'off': (0, 0), 'to': (84, 30), 'side': 'l'},
    's3.after3':  {'text': 'after one iteration', 'from': ('moved', 2.2), 'off': (0, 0), 'to': (-30, -120), 'side': 'r'},
}
# what differs from the list above for one fractal (where the Basilica's place would lie on something or off the frame)
LABELS_OF = {
    0: {},
    1: {'s2.point':  {'off': (-R_POINT, 0), 'to': (-66, -40), 'side': 'r'},
        's2.higher': {'off': (-R_POINT, 0), 'to': (-66, -40), 'side': 'r'},
        's2.under':  {'off': (4, 4), 'to': (46, 130), 'side': 'l'},
        's2.after':  {'to': (-20, -172), 'side': 'l'},
        's3.before': {'from': ('rim', 2.4), 'to': (-25, -85), 'side': 'r'},
        's3.after1': {'from': ('moved_at', 0.9), 'to': (20, -128), 'side': 'l'},
        's3.point':  {'to': (-70, -70), 'side': 'r'},
        's3.sphere': {'to': ('ball', -1.0, -0.9, -50, 0)},
        's3.after3': {'from': ('moved_at', 0.9), 'to': (20, -96), 'side': 'l'}},
    3: {'s2.point':  {'off': (-R_POINT, 0), 'to': (-56, -66), 'side': 'r'},
        's2.higher': {'off': (-R_POINT, 0), 'to': (-64, -74), 'side': 'r'},
        's2.under':  {'to': (-30, 114), 'side': 'l'},
        's2.after':  {'to': (-20, -150), 'side': 'l'},
        's3.before': {'from': ('rim', 1.9), 'to': (-30, -110), 'side': 'r'},
        's3.after1': {'from': ('moved_at', -2.0), 'to': (-60, 140), 'side': 'r'},
        's3.point':  {'to': (-60, -150), 'side': 'r'},
        's3.sphere': {'to': ('ball', -1.0, -2.4, -27, 0)},
        's3.circle': {'to': (25, 107)},
        's3.after3': {'from': ('moved_at', -2.0), 'to': (-90, 110), 'side': 'r'}},
}


# which labels stand in which picture of the stills: (slide, picture) -> names
STILL_LABELS = {(2, 1): ('s2.point', 's2.higher', 's2.under'), (2, 2): ('s2.after', 's2.spot'), (2, 3): (),
                (3, 1): ('s3.before', 's3.after1'), (3, 2): ('s3.point', 's3.sphere', 's3.circle'), (3, 3): ('s3.after3',)}


def label_spec(k, name):
    L = dict(LABELS[name]); L.update(LABELS_OF.get(k, {}).get(name, {})); return L


def named(img, view, name, strong=1.0):
    """one of the stills' labels by its name (the keys of LABELS), for the view's fractal, its spot and its height"""
    k = view.k; row = F[k]; z0, h = row['spot'], row['height']; L = label_spec(k, name); f = L['from']
    if f[0] == 'point': p = view.at(z0, row[f[1]])
    elif f[0] == 'top': p = view.at(z0, h)
    elif f[0] == 'spot': p = view.at(z0)
    elif f[0] == 'spot1': p = view.at(moved(k, z0))
    elif f[0] == 'rim': p = view.at(z0 + h * view.on_plate(f[1]))
    elif f[0] == 'moved': p = view.at(moved(k, z0 + h * complex(math.cos(f[1]), math.sin(f[1])), about=z0))
    elif f[0] == 'moved_at':
        w = (moved(k, rim(view, z0, h, 721), about=z0) - moved(k, z0)) * view.rot; want = complex(math.cos(f[1]), math.sin(f[1]))
        p = view.at(moved(k, z0) + w[int(np.argmax((w * np.conj(want)).real / np.abs(w)))] / view.rot)
    else:
        c = view.at(z0); R = h * view.u; p = (c[0] + R * f[1], c[1] + R * f[2])
    frm = (p[0] + L['off'][0] * SS, p[1] + L['off'][1] * SS); t = L['to']
    if t[0] == 'ball':
        c = view.at(z0); R = h * view.u; to = (c[0] + R * t[1] + t[3] * SS, c[1] + R * t[2] + t[4] * SS)
    else: to = (p[0] + t[0] * SS, p[1] + t[1] * SS)
    label(img, frm, to, L['text'], L['side'], strong)


# ----------------------------------------------------------------------- the six pictures of the two stills
def s2_picture(img, view, n, labels=True):
    """picture n (1, 2, 3) of the still "drop the point straight down" = the last frame of step n of slide 2.
    view: view2(k)."""
    k = view.k; row = F[k]; z0, h, h2 = row['spot'], row['height'], row['higher']
    if n == 1:
        plate(img, view); spot(img, view, z0); line_down(img, view, z0, h2)
        point(img, view, z0, h); point(img, view, z0, h2)
    elif n == 2:
        plate(img, view); line_down(img, view, z0, h2, ink=0.48)
        point(img, view, z0, h, ink=0.48); point(img, view, z0, h2, ink=0.48)
        a, b = arrow_ends(k, 'spot'); arrow(img, view, a, b)
        spot(img, view, z0); spot(img, view, moved(k, z0))
    else:
        solid(img, view, row['cut']); strokes(img, view)
    if labels:
        for name in STILL_LABELS[(2, n)]: named(img, view, name)
    return img


def s3_picture(img, view, n, labels=True):
    """picture n (1, 2, 3) of the still "the point gets a sphere" = the last frame of step n of slide 3.
    view: view3(k, 90) for picture 1, view3(k) for pictures 2 and 3."""
    k = view.k; row = F[k]; z0, h = row['spot'], row['height']
    plate(img, view)
    if n == 1:
        circle(img, view, z0, h); circle(img, view, z0, h, 1, 1)
        a, b = arrow_ends(k, 'circle'); arrow(img, view, a, b)
    elif n == 2:
        ball(img, view, z0, h, 1.0, 1.0); ring(img, view, z0, h)
        line_down(img, view, z0, h, light=True, trim=(R_POINT, R_SPOT))
        spot(img, view, z0); point(img, view, z0, h)
    else:
        ball(img, view, z0, h, 0.20, 0.0); circle(img, view, z0, h, strong=0.32); circle(img, view, z0, h, 1, 1)
        a, b = arrow_ends(k, 'circle'); arrow(img, view, a, b)
    if labels:
        for name in STILL_LABELS[(3, n)]: named(img, view, name)
    return img


# ----------------------------------------------------------------------------------------------------- the looks
def look(k, timing=False):
    """looks\\base_<k>.png: the six pictures of the two stills for fractal k, each a finished frame; upper row the
    still "straight down", lower row "the sphere"."""
    t0 = time.time(); shape(k); t1 = time.time()
    W, H = SIZE; g = 6; sheet = Image.new('RGB', (3 * W + 4 * g, 2 * H + 3 * g), (150, 154, 160)); times = []
    for r in range(2):
        for n in (1, 2, 3):
            t = time.time(); img = frame()
            if r == 0: s2_picture(img, view2(k), n)
            else: s3_picture(img, view3(k, 90.0 if n == 1 else EYE_LOW), n)
            out = finish(img); times.append(time.time() - t)
            sheet.paste(out, (g + (n - 1) * (W + g), g + r * (H + g)))
    os.makedirs(LOOKS, exist_ok=True); path = os.path.join(LOOKS, 'base_%d.png' % k); sheet.save(path)
    row = F[k]; z0, h = row['spot'], row['height']
    print('%s: %s  %d x %d | the shape %.1f s | the six pictures %s s' % (row['name'], path, sheet.size[0], sheet.size[1], t1 - t0, ' '.join('%.2f' % t for t in times)))
    print('   circle %.1f points wide, moved circle %.1f at the narrowest; the spot goes from (%.3f, %.3f) to (%.3f, %.3f)'
          % (2 * h * row['pxu'], moved_width(k, z0, h) * row['pxu'], z0.real, z0.imag, moved(k, z0).real, moved(k, z0).imag))
    if timing:
        v = view2(k); img = frame(); marks = []
        for name, fn in (('frame', lambda: frame()), ('plate', lambda: plate(img, v)), ('solid', lambda: solid(img, v, row['cut'] * 0.6)),
                         ('strokes', lambda: strokes(img, v)), ('point', lambda: point(img, v, z0, h)), ('spot', lambda: spot(img, v, z0)),
                         ('line_down', lambda: line_down(img, v, z0, h)), ('circle', lambda: circle(img, v, z0, h, 0.5, 0)),
                         ('ball', lambda: ball(img, v, z0, h)), ('ring', lambda: ring(img, v, z0, h)), ('arrow', lambda: arrow(img, v, *arrow_ends(k, 'spot'))),
                         ('label', lambda: named(img, v, 's2.point')), ('finish', lambda: finish(img)),
                         ('plate at a new height of the eye', lambda: plate(img, view3(k, 61.3)))):
            t = time.time(); fn(); marks.append('%s %.0f' % (name, 1000 * (time.time() - t)))
        print('   one call of each piece, thousandths of a second: ' + ', '.join(marks))
    return path


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    for k in ([int(a) for a in args] or K_ALL): look(k, '--time' in sys.argv)
