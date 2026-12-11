# -*- coding: utf-8 -*-
"""zoom.py : the part of a slide's solids the reader looks at, worked out anew from a finer grid.

A slide's solids are made from a grid of the flat fractal (base.py), so a reader who goes very near sees the grid.
Here the slide's own program makes the same solids again, for the frame that shows, but only the parts of each solid
that are in the picture, and from a grid many times as fine. The tool's page runs this in the reader's browser, as
it runs custom_page.py (whose answer() hands a question with 'zoom' on to answer() here). The same call works here:

    python zoom.py d2 0 11 3 60          frame 11 of slide d2, the Basilica, approach 3: the middle of the picture, 60 times nearer

    work(folder, k, frame, way, views) -> {'fine': how many times as fine as base's grid, 'solids', 'parts', 'looks', 'places',
                                           'rows': a row for every tile (cslide.tiles_of), 'data': their bytes, base64}

How: the frame is made several times.
    1  coarsely (every PROBE-th place of the grid), to see which solids have places in the picture, and in which
       parts of the grid those places lie: the solid's windows. `views` says what is in the picture: for each pane
       {'R': the rotation's rows across and up, 'pivot': the place of space in its middle, 'size': what a unit is
       of half the pane, across and up, 'pxu': how many points of the reader's picture a unit is}, as the 3D view's
       own eye has them (cslide_view.js).
    2  with wish.ZOOM naming those solids and their windows: wish.Scene._mesh then makes each of them for its windows
       only, from a finer grid (wish.finer says how the flat fractal's numbers are found there). A reader who is
       very near looks at less than one place of the coarse look: then this is first done from a grid only fine
       enough to say where in the windows the picture lies, and the windows drawn in, once or more.
How fine at last: a place to a point of the reader's picture, or as fine as BUDGET places for all the windows
together allow. Part B's solids (bspace.mesh) are made finer where their maker gives a fine form (the plate, the
solid pushed up, the kept sheets, part B's 3D shape, the options' shapes); a slide with a solid that has none
answers with the reason. The options' shapes (optshape.py) are counted for hours where the slides are made, and
the counts are not in the reader's browser: here they are worked out afresh from the option's own rule, for the
places asked only, and a slide of them allows fewer places (its ZOOM_BUDGET). Where the picture holds so much
that this limit would give nothing finer, it is still worked out LEAST times as fine, up to STRETCH times the limit:
the reader waits longer and is told so.
"""
import os, sys, json, math, base64, time
import numpy as np
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import wish as W
import cslide as C
import custom

BUDGET = 2000000                     # the places of the finer grid of all windows together, about
LOOK = 90000                         # ... of a look that only finds the windows
PROBE = 4                            # the first look takes every so many-th place of base's grid
MOST = 4096                          # a grid is at most this many times as fine as base's
LEAST = 2                            # ... and at least: else the reader is not near enough for anything to be gained
STRETCH = 4                          # a slide with a limit of its own (ZOOM_BUDGET) goes up to this many times over it where the picture would else not be worked out at all (LEAST times as fine: it takes longer)
ROOM = 1.5                           # a window is this many places of the look that found it wider than what was seen, on every side
POINT = 1.0                          # no finer than a place to this many points of the reader's picture
GAIN = 0.7                           # a further look is taken while it can make the windows this much smaller at least
TILE_FINE = 1e12                     # a tile's whole numbers are as fine as its 16 bits allow (cslide.tiles_of)


class Not(Exception):
    """what cannot be worked out finer, with the reason for the reader"""


def _seen(views, it):
    """which grid places of a solid are corners of a patch that reaches into the picture (the box round the patch's
    four corners does: so a picture that lies wholly inside one patch still finds it)"""
    out = np.zeros(it['need'].shape, bool)
    for X, Y, T, ok in it['sides']:
        for v in views:
            R = [float(a) for a in v['R']]; px, py, pt = [float(a) for a in v['pivot']]; sx, sy = [float(a) for a in v['size']]
            x = X - px; y = Y - py; t = T - pt; hit = ok.copy()
            for q in ((R[0] * x + R[1] * y + R[2] * t) * sx, (R[3] * x + R[4] * y + R[5] * t) * sy):
                four = (q[:-1, :-1], q[:-1, 1:], q[1:, :-1], q[1:, 1:])
                hit &= (np.minimum.reduce(four) <= 1.0) & (np.maximum.reduce(four) >= -1.0)
            out[:-1, :-1] |= hit; out[:-1, 1:] |= hit; out[1:, :-1] |= hit; out[1:, 1:] |= hit
    return out


def _frame(F, k, frame):
    W.REC = []
    try: F.picture(k, F.state(int(frame)), labels=False)
    finally: got, W.REC = W.REC, None
    return [it for it in got if it.get('kind') == 'solid']


def _windows(G, views, solids):
    """the windows of base's grid that hold what is in the picture of the solids -> ({key: [window]}, solids that have no grid)
    A solid's places that are in the picture, and ROOM places round each, fall into groups that hang together: a window
    is the box round a group (a line of sight goes through a solid's near side and its far side, which lie apart on the grid)."""
    asks = {}; other = 0; shape = G['inside'].shape; step = G['step']
    for it in solids:
        if 'place' not in it: other += 1; continue
        gx0, gy0, ds = it['place']; inview = _seen(views, it) & it['need']
        if not inview.any(): continue
        room = int(math.ceil(ROOM)); lab, n = ndi.label(ndi.binary_dilation(inview, structure=np.ones((3, 3), bool), iterations=room), structure=np.ones((3, 3), bool))
        boxes = []
        for sl in ndi.find_objects(lab):
            # (of the places themselves, with ROOM round them: the dilation only says what hangs together)
            part = inview[sl]; ii = np.flatnonzero(part.any(axis=1)); jj = np.flatnonzero(part.any(axis=0))
            boxes.append([sl[0].start + ii[0] - ROOM, sl[0].start + ii[-1] + ROOM, sl[1].start + jj[0] - ROOM, sl[1].start + jj[-1] + ROOM])
        merged = True
        while merged:                                          # boxes that overlap are one window: no place is made twice
            merged = False
            for i in range(len(boxes)):
                for j in range(i + 1, len(boxes)):
                    p, q = boxes[i], boxes[j]
                    if p[0] <= q[1] and q[0] <= p[1] and p[2] <= q[3] and q[2] <= p[3]:
                        boxes[i] = [min(p[0], q[0]), max(p[1], q[1]), min(p[2], q[2]), max(p[3], q[3])]; del boxes[j]; merged = True; break
                if merged: break
        for i0, i1, j0, j1 in boxes:
            R0 = max(0.0, (G['y0'] - (gy0 - i0 * ds)) / step); R1 = min(shape[0] - 1.0, (G['y0'] - (gy0 - i1 * ds)) / step)
            C0 = max(0.0, (gx0 + j0 * ds - G['x0']) / step); C1 = min(shape[1] - 1.0, (gx0 + j1 * ds - G['x0']) / step)
            if R1 > R0 and C1 > C0: asks.setdefault(it['key'], []).append((R0, R1, C0, C1))
    return asks, other


def _area(asks): return sum((w[1] - w[0]) * (w[3] - w[2]) for ws in asks.values() for w in ws)


def _tight(asks, g):
    """about the area the windows would have if their places were known exactly (g: how far apart the look's places were, in base's steps)"""
    return sum(max(w[1] - w[0] - 2 * ROOM * g, g) * max(w[3] - w[2] - 2 * ROOM * g, g) for ws in asks.values() for w in ws)


def work(folder, k, frame, way=1, views=(), budget=BUDGET, say=None):
    k = int(k); folder = os.path.basename(str(folder)); C._in_way(int(way), os.path.join(HERE, folder)); F = C._module(os.path.join(HERE, folder), 'frames')
    if B.inside_at(k, np.zeros(1, complex)) is None: raise Not('This shape is not worked out finer yet (every point of it is its own c).')
    own = getattr(F, 'ZOOM_BUDGET', None); own = own(k) if callable(own) else own      # a slide whose solids take long to work out says from how many places at most
    most = float(budget)
    if own: most = min(float(budget), STRETCH * float(own)); budget = min(float(budget), float(own))
    was = W.MESH_STRIDE; t0 = time.time(); looks = 1
    try:
        W.MESH_STRIDE = PROBE; W.ZOOM = {'asks': None}      # (no windows yet: every solid whole, but its maker knows what it is for)
        if say: say('which solids are in the picture')
        G = B.shape(k); asks, other = _windows(G, views, _frame(F, k, frame)); g = float(PROBE)
        if not asks: raise Not('This slide\'s solids are not worked out finer yet.' if other else 'No solid is in the picture.')
        if other: raise Not('This slide\'s solids are not all worked out finer yet.')
        # as fine as the reader's picture can show: a place to POINT points of it
        want = max([float(v.get('pxu') or 0.0) for v in views] + [0.0]) * G['step'] / POINT or float(MOST)
        while True:
            area = max(_area(asks), 1e-9); can = math.sqrt(float(budget) / area)
            if can >= min(want, MOST) or _tight(asks, g) > GAIN * area or looks >= 6: break
            f = W.fine_at_most(min(MOST, max(1.0, math.sqrt(LOOK / area))))
            if 1.0 / f > g / 2.0: break
            # a look from a finer grid, at the windows only: where in them the picture's places lie
            if say: say('where the picture lies on the grid (look %d)' % (looks + 1))
            W.ZOOM = {'asks': asks, 'fine': f}; got, _ = _windows(G, views, _frame(F, k, frame)); looks += 1
            if not got: raise Not('Nothing of the solids lies in this part of the picture.')
            asks = got; g = 1.0 / f
        wide = can < LEAST <= math.sqrt(most / area) * (1 + 1e-9)
        if wide: can = float(LEAST)
        fine = W.fine_at_most(min(MOST, want, can))
        if fine < LEAST: raise Not('Go nearer first: from here the picture holds too much of the fractal for a finer grid to add to it.')
        n_w = sum(len(ws) for ws in asks.values())
        if say: say('%d part%s of %d solid%s, from a grid %d times as fine%s' % (n_w, '' if n_w == 1 else 's', len(asks), '' if len(asks) == 1 else 's', fine, ' (much is in the picture: this takes longer)' if wide else ''))
        W.ZOOM = {'asks': asks, 'fine': fine}
        rows = []; blobs = []; places = 0
        for it in _frame(F, k, frame):
            for row, blob in C.tiles_of(it, TILE_FINE): rows.append(row); blobs.append(blob); places += C.tile_places(row)
        if not rows: raise Not('Nothing of the solids lies in this part of the picture.')
    finally:
        W.MESH_STRIDE = was; W.ZOOM = None
    return {'fine': fine, 'solids': len(asks), 'parts': n_w, 'looks': looks, 'places': places, 'rows': rows, 'data': base64.b64encode(b''.join(blobs)).decode('ascii'), 'took': round(time.time() - t0, 1)}


def answer(ask):
    """what the worker asks: {'zoom': 1, 'slide', 'k', 'frame', 'way', 'views'; for the reader's own fractal 'x', 'y'} -> JSON of work()'s answer, or of {'why': why not}"""
    def say(text): print(':: ' + text, flush=True)
    try:
        if int(ask['k']) == custom.K:
            # the reader's own fractal: this run of Python holds one c (custom_page.py)
            import custom_page as CP
            c = complex(float(ask['x']), float(ask['y']))
            if CP._c is None: say('the flat fractal'); custom.use(c); CP._c = c
            elif CP._c != c: raise Not('This run of Python holds another c.')
    except Not as e: return json.dumps({'why': str(e)})
    except custom.NoBulbs: return json.dumps({'why': 'This c gives a fractal without bulbs.'})
    except Exception as e: return json.dumps({'why': 'This picture could not be worked out finer (%s: %s).' % (type(e).__name__, str(e)[:200])})
    try: return json.dumps(work(str(ask['slide']), int(ask['k']), int(ask['frame']), int(ask.get('way') or 1), list(ask['views']), say=say), separators=(',', ':'))
    except Not as e: return json.dumps({'why': str(e)})
    except SystemExit as e: return json.dumps({'why': 'This picture could not be worked out finer: ' + str(e)[:240].rstrip(' .') + '.'})
    except Exception as e: return json.dumps({'why': 'This picture could not be worked out finer (%s: %s).' % (type(e).__name__, str(e)[:200])})


def look(folder, k, frame, near=8.0, at=None):
    """the view of the frame's own picture, `near` times nearer, looking at the place `at` of space (None: the
    middle of the picture): what the 3D view would send"""
    F = C._module(os.path.join(HERE, os.path.basename(folder)), 'frames'); was = W.MESH_STRIDE
    W.REC = []; W.MESH_STRIDE = PROBE; W.ZOOM = {'asks': None}             # (as work()'s first look: nothing is read that a reader's browser has not)
    try: F.picture(int(k), F.state(int(frame)), labels=False)
    finally: got, W.REC = W.REC, None; W.MESH_STRIDE = was; W.ZOOM = None
    v = [it for it in got if it.get('kind') == 'view'][0]; a = math.radians(v.get('az', 0.0)); e = math.radians(v['el'])
    ca, sa, ce, se = math.cos(a), math.sin(a), math.cos(e), math.sin(e); s = v['pxu'] * near
    pivot = list(at) if at is not None else [v['xc'], v['yc'], 0.0]
    return [{'R': [ca, -sa, 0.0, sa * se, ca * se, ce], 'pivot': pivot, 'size': [s / 480.0, s / 300.0], 'pxu': s}]


if __name__ == '__main__':
    if len(sys.argv) < 4: raise SystemExit(__doc__)
    folder, k, frame = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); way = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    near = float(sys.argv[5]) if len(sys.argv) > 5 else 8.0
    out = json.loads(answer({'zoom': 1, 'slide': folder, 'k': k, 'frame': frame, 'way': way, 'views': look(folder, k, frame, near)}))
    if 'why' in out: print(out['why'])
    else: print('%s, fractal %d, frame %d, %g times nearer: %d parts of %d solids in %d tiles with %d places, from a grid %d times as fine (%d looks), %.2f MB, %.1f s' % (
        folder, k, frame, near, out['parts'], out['solids'], len(out['rows']), out['places'], out['fine'], out['looks'], len(out['data']) / 1e6, out['took']))
