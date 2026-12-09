# -*- coding: utf-8 -*-
"""frames.py : the frames of the slide that plays: a flat fractal swells into a solid, smaller bulbs grow on top and
underneath, small bulbs grow all over every bulb, and the eye moves in on one small bulb. For the Basilica (0), the
Rabbit (1) and Twisted (3).

    python s1\\frames.py            all three fractals from nothing, then s1\\_frames.flag; says how long it took
    python s1\\frames.py <k> ...    only these fractals (no flag)
    python s1\\frames.py --flag     only checks that every frame is there and writes s1\\_frames.flag
  options: --only 0,18,40   only these frames (a trial; no timeline, no sheet, no flag)
           --out <dir>      another folder than s1\\frames
           --procs <n>      how many processes at a time (default and most: 5; of them at most two of Twisted)
           --no-flag        do not write the flag
           --keep-prep      use s1\\work\\prep_<k>.* as they are (a trial after a run that made them)

WHERE EACH FRACTAL'S SOLID COMES FROM is the one table SOLIDS below: the folder, what must be set before its library
is read, the library's file, the close view, the files it is made from. Nothing else in this file knows a folder of
a solid. A fractal built again elsewhere needs its entry changed and nothing more.

What it makes
  s1\\frames\\<k>\\f_000.png ...  81 pictures of 960 x 540 (RGB, white ground, drawn at twice the size)
  s1\\timeline_<k>.json          size, fps, the frames in order, first and last frame of each step, the holds
  s1\\looks\\run_<k>.png          every third frame and each step's last frame on one sheet, numbered
  s1\\looks\\frames_<k>.txt       the view, the seconds, what hangs in the air frame by frame
  s1\\work\\                      what the processes hand each other (prep_<k>.*, job_*.json, done_*.json)

The steps (frame numbers)
  0   frame 0         the flat fractal: the swollen body squashed to a plate (zscale 0.02)
  1   frames 1..18    the plate rises to the swollen body: zscale from 0.02 to 1, slow at both ends
  2   frames 19..40   the bulbs on top and underneath grow out of the spots where they stand
  3   frames 41..62   the small bulbs grow, each out of its spot, the body rising under it as it grows
  4   frames 63..80   the close look: the eye moves from the usual view to one small bulb seen from the side
  The last frame of step 1, 2, 3 is state(k, 0, 0), state(k, 1, 0), state(k, 1, 1) of the fractal's library; the last
  frame of step 4 is the close view on a grid of its own, twice as fine (and so are the few moving frames before it).

Every frame is drawn the same way
  Every frame of steps 0 to 3 is a state of the library on its fine grid, drawn by the library's own picture, from one
  view: the usual direction, fitted so that the finished solid (with its mirror half) fills 960 x 540 with a margin
  of 6 %. Step 0 and 1 are state(k, 0, 0) with the height squashed.

How a bulb grows
  Step 2: a bulb's size goes from 0 to 1 over 0.7 of the step, gently at first, fast in the middle, gently at the
  end; the highest begin with the step, the lowest when 0.3 of the step has passed (state(k, f, 0) with f a function
  of a bulb's entry). Step 3: the library's own growing(k, u), every small bulb (the last frame holds every one, so
  none may be left out on the way); the small bulbs begin only when the bulbs on top are full grown.
  A small bulb carries far bulbs of its own on necks thinner than the grid can draw. The library leaves out what
  touches nothing on the grid, and whether a neck is drawn changes with the size of the moment: left alone, a far
  bulb is there in one frame, gone in the next and back in the third. So that is decided once, at full size, and
  holds while the bulb grows (grow_steadily; the full-grown bulb is the library's own, untouched).

The close look
  The eye moves in 18 frames, slow at both ends: the direction it looks from goes evenly from the usual one to the
  close view's, the size by equal factors, and the point in the middle of the picture moves so that the small bulb
  glides straight to the middle. The moving frames are drawn from the whole finished solid on the fine grid; the last
  CLOSE_FINE of them and the close view itself from the close view's own grid, twice as fine.
  That grid holds a box, not the whole solid. The box in the close view's file holds the small bulb and its body and
  no more: a picture drawn from it leaves out the bodies that stand behind and beside the bulb, and they would vanish
  at the first frame drawn from it. So the box is made as wide as what those frames show (CLOSE_BOX 'seen': every
  place of the whole solid that is nearest to the eye in one of them, and the whole join of every small bulb among
  them). The close view then shows the bulb with what stands round it. CLOSE_BOX 'saved' gives the bulb alone.

What stands still stays the same from frame to frame
  The renderer walks along each ray in steps; where it starts and how far it may jump come from the solid it draws.
  Left alone both change a little whenever a bulb grows, and thin rims far from any growing bulb shimmer. So every
  frame of steps 0 to 3 of a fractal is drawn with one box and one table of free distances (prep: the finished solid,
  the swollen body and three states of step 2 laid over each other and widened). A frame the table does not hold is
  drawn with its own and is counted.

What hangs in the air
  For every frame of steps 2 and 3: the places inside the solid that the growing has added fall into groups that
  touch face to face; a group that touches no place of the solid as it stood before the step hangs free. Counted,
  with the size of the largest in picture points (looks\\frames_<k>.txt); nothing is taken out of a state here.
  While a bulb grows, a far bulb of its own whose neck the grid cannot draw yet counts as hanging free (it stands
  less than a grid step, under one picture point, off the bulb that carries it); in a step's last frame only what
  the library's own state has.

The solids must stand still while the frames are drawn
  The files a fractal's frames are drawn from are noted when the run begins; if one has changed when the run ends,
  there is no timeline, no sheet and no flag.
"""
import os, sys, json, time, math, datetime, subprocess, importlib
sys.dont_write_bytecode = True                     # nothing is written beside the libraries of the solids
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
_W4 = os.path.join(ROOT, 'bulbs3', 'w4'); _JOIN = os.path.join(ROOT, 'bulbs3', 'join3')

# ====================================================================================================================
# WHERE EACH FRACTAL'S SOLID COMES FROM
#   folder     the folder of the build
#   env        words of the environment that must be set before the library is read
#   path       folders the library's files are found in (put first on the path, in this order)
#   first      the file that is read first; lib: the name under which that file holds the library (None: it is the library)
#   close      the close view (a file in the folder): yaw, pitch (or views[0]), pixels_per_unit, middle, box, times
#   close_from (only where needed) the same small bulb at the same size, looked at from another direction than the file's:
#              'turn' degrees added to its yaw, 'pitch' in place of its pitch. The Rabbit's file looks at its pair from
#              the side where a pink body and a large green bulb of the solid stand behind it; from the opposite side,
#              the eye 10 degrees up, the pair stands against the white ground and nothing stands in front of it.
#   made_from the files the frames are drawn from (in the folder unless a full path): noted before and after a run
#   gb         what one process that holds the whole solid may come to hold (measured: 4.2 to 5.7 GB; here with room)
#   most       how many processes of this fractal may run at a time
# The calls are the same for all three (the library is bulbs3\w4\w4lib.py with the fractal's settings):
#   state(k, sv, ss), picture(G, k, view, size, zscale=, fields=), growing(k, u), solid(k).pieces(), wish2_fine(k),
#   saved(k), fields(G), view_on(G, yaw, pitch, pixels per unit, middle, size), close_grid(k, box, times), R (the renderer)
# ====================================================================================================================
SOLIDS = {
    0: {'name': 'Basilica', 'folder': _W4, 'env': {}, 'path': [_W4], 'first': 'w4lib', 'lib': None,
        'close': 'close_0.json',
        'made_from': ['W4_0_fine.npz', 'copies_0.json', 'w4_0.json', 'joins_0.json', 'arm_0_own.json', 'end_0.json', 'par.json', 'joinlib.py', 'w4lib.py', 'w3lib.py'],
        'gb': 5.5, 'most': 5},
    1: {'name': 'Rabbit', 'folder': os.path.join(_W4, 'rabbit'), 'env': {'RABBIT_JOIN': _JOIN}, 'path': [os.path.join(_W4, 'rabbit')], 'first': 'rsetup', 'lib': 'Q',
        'close': 'closeup_sheet_small.json', 'close_from': {'turn': 180.0, 'pitch': 10.0},
        'made_from': ['W4_1_all_fine.npz', 'copies_1_all.json', 'w4_1_all.json', 'joins_1_all.json', 'arm_1_all_own.json', 'rsetup.py',
                      os.path.join(_JOIN, 'joinlib.py'), os.path.join(_JOIN, 'par.json'), os.path.join(_JOIN, 'end_1_all.json'), os.path.join(_W4, 'w4lib.py'), os.path.join(_W4, 'w3lib.py')],
        'gb': 6.0, 'most': 5},
    3: {'name': 'Twisted', 'folder': os.path.join(_W4, 'twisted'), 'env': {}, 'path': [os.path.join(_W4, 'twisted')], 'first': 'tlib', 'lib': 'Q',
        'close': 'close_small_side_3_all.json',
        'made_from': ['W4_3_all_fine.npz', 'copies_3_all.json', 'w4_3_all.json', 'joins_3_all.json', 'arm_3_all_own.json', 'tops_3_all.json', 'join_from.json', 'tlib.py',
                      os.path.join(_JOIN, 'joinlib.py'), os.path.join(_JOIN, 'par.json'), os.path.join(_W4, 'w4lib.py'), os.path.join(_W4, 'w3lib.py')],
        'gb': 7.5, 'most': 2},
}

K_ALL = (0, 1, 3)
SIZE = (960, 540); SS = 2; FPS = 12; MARGIN = 0.06
PLATE = 0.02                         # the flat fractal: the height squashed to this
N1, N2, N3, N4 = 18, 22, 22, 18      # frames of step 1, 2, 3 and of the close look (18: the Rabbit's eye goes through 105 degrees; in 14 frames that is 11 degrees from one frame to the next)
STAGES = [(0, 0, 0), (1, 1, N1), (2, N1 + 1, N1 + N2), (3, N1 + N2 + 1, N1 + N2 + N3), (4, N1 + N2 + N3 + 1, N1 + N2 + N3 + N4)]     # n, first, last
NFRAMES = 1 + N1 + N2 + N3 + N4
HOLD_MS = {'0': 1800, '1': 2200, '2': 2200, '3': 4000, '4': 5000}     # how long the last frame of each step stays
LATE = 0.30                          # the lowest bulbs on top begin when this share of step 2 has passed
STEADY = True                        # what a growing bulb is made of is decided once, at full size (grow_steadily); False: the library as it is
CLOSE_FINE = 5                       # how many of the moving frames before the close view are drawn from its finer grid (fewer where the grid would grow too big)
CLOSE_BOX = 'seen'                   # the box of the close view's grid. 'seen': everything of the whole solid that the frames drawn from it show.
                                     # 'saved': the box in the close view's file (the bulb and its body alone; bodies behind and beside it then vanish at the first frame drawn from it)
CLOSE_MOST = 700e6                   # the close view's grid may have this many places at the most
def close_gb(places): return 3.0 + 0.9 * places / 1e8      # what the process of a close view's grid may come to hold (measured: 3.1 to 3.3 GB at 140 to 211 million places, 4.4 GB at 432 million, 8.0 at 625 million, 7.0 at 688 million)
WIDEN = 2                            # the shared table of free distances is widened by this many of its own places (4 grid steps each)
SAMPLES2 = (0.3, 0.5, 0.7)           # the states of step 2 that are laid into the shared table
PROCS = 5                            # processes at a time, at the most
SPARE_GB = 3.0                       # memory left free when a process is started
JOB_LIMIT_S = 60 * 60                # a process that runs longer than this is stopped
CHUNKS = {0: 3, 1: 3, 3: 4}          # into how many processes' shares the frames of a fractal are dealt
FRAMES = os.path.join(HERE, 'frames'); LOOKS = os.path.join(HERE, 'looks'); WORK = os.path.join(HERE, 'work'); FLAG = os.path.join(HERE, '_frames.flag')


# -------------------------------------------------------------------------------------------- the machine's memory
def _mem():
    import ctypes
    class MS(ctypes.Structure):
        _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong), ('ullTotalPhys', ctypes.c_ulonglong), ('ullAvailPhys', ctypes.c_ulonglong),
                    ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong), ('ullTotalVirtual', ctypes.c_ulonglong), ('ullAvailVirtual', ctypes.c_ulonglong), ('sullAvailExtendedVirtual', ctypes.c_ulonglong)]
    m = MS(); m.dwLength = ctypes.sizeof(MS); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); return m

def free_gb():
    """free memory of the machine in GB (0 where it cannot be asked)"""
    try: return _mem().ullAvailPhys / 2.0 ** 30
    except Exception: return 0.0

def held_gb(handle=None):
    """(what a process holds now, the most it has held) in GB; handle None: this process"""
    try:
        import ctypes
        from ctypes import wintypes
        class PMC(ctypes.Structure):
            _fields_ = [('cb', wintypes.DWORD), ('PageFaultCount', wintypes.DWORD), ('PeakWorkingSetSize', ctypes.c_size_t), ('WorkingSetSize', ctypes.c_size_t), ('QuotaPeakPagedPoolUsage', ctypes.c_size_t),
                        ('QuotaPagedPoolUsage', ctypes.c_size_t), ('QuotaPeakNonPagedPoolUsage', ctypes.c_size_t), ('QuotaNonPagedPoolUsage', ctypes.c_size_t), ('PagefileUsage', ctypes.c_size_t), ('PeakPagefileUsage', ctypes.c_size_t)]
        k32 = ctypes.windll.kernel32; k32.GetCurrentProcess.restype = ctypes.c_void_p
        fn = k32.K32GetProcessMemoryInfo; fn.argtypes = [ctypes.c_void_p, ctypes.POINTER(PMC), wintypes.DWORD]; fn.restype = wintypes.BOOL
        c = PMC(); c.cb = ctypes.sizeof(PMC); h = ctypes.c_void_p(int(handle)) if handle is not None else ctypes.c_void_p(k32.GetCurrentProcess())
        if not fn(h, ctypes.byref(c), c.cb): return 0.0, 0.0
        return c.WorkingSetSize / 2.0 ** 30, c.PeakWorkingSetSize / 2.0 ** 30
    except Exception:
        return 0.0, 0.0


# -------------------------------------------------------------------------------------------- the steps and their easing
def where(i):
    """frame number -> (step, j, n): the j-th of the n frames of its step"""
    for n, first, last in STAGES:
        if first <= i <= last: return n, i - first + 1, last - first + 1
    raise ValueError(i)

def ease(t):
    t = min(max(float(t), 0.0), 1.0); return t * t * (3.0 - 2.0 * t)

def swell(t):
    """the size of a growing bulb at the share t of its own time: gentle start, fast middle, gentle end"""
    t = min(max(float(t), 0.0), 1.0); return ease(t ** 0.7)

def rise(j, n):
    """the squash of the height at the j-th of the n frames of step 1"""
    return 1.0 if j >= n else PLATE + (1.0 - PLATE) * ease(j / float(n))

def _ranks(values):
    """0 for the biggest value, 1 for the smallest, equal steps between the different values"""
    d = sorted(set(round(float(v), 4) for v in values), reverse=True)
    if len(d) < 2: return {v: 0.0 for v in d}
    return {v: i / (len(d) - 1.0) for i, v in enumerate(d)}

def grow_vertical(pieces, u):
    """for state(k, f, 0): how far each bulb on top has grown when the share u of step 2 has passed. pieces: the
    entries of the bulbs on top by number (the library's solid(k).pieces()); the highest begin first."""
    lst = list(pieces.values()); rk = _ranks([p['height'] for p in lst if p.get('listed', True)])
    def f(p):
        r = rk[round(float(p['height']), 4)] if p.get('listed', True) else 1.0
        return swell((u - LATE * r) / (1.0 - LATE))
    return f

def names(): return ['f_%03d.png' % i for i in range(NFRAMES)]


# -------------------------------------------------------------------------------------------- a fractal's library
def load(k):
    """the library of fractal k with its settings laid in (the table SOLIDS says how)"""
    e = SOLIDS[k]
    for name, val in e['env'].items(): os.environ[name] = val
    sys.path[:] = [p for p in sys.path if not (p and os.path.isdir(p) and os.path.samefile(p, HERE))]     # no file of this folder may be taken for one of the library's
    for d in reversed(e['path']):
        if d in sys.path: sys.path.remove(d)
        sys.path.insert(0, d)
    m = importlib.import_module(e['first']); return getattr(m, e['lib']) if e['lib'] else m

def grow_steadily(lib):
    """What a growing bulb is made of does not come and go from frame to frame (this process only; no file of the
    library is touched). The library draws nothing of a small bulb's own bulbs that touch nothing of the solid on the
    grid: a far bulb whose neck is thinner than the grid can draw. Whether such a neck is drawn depends on how it
    falls on the grid at the size of the moment, so while the bulb grows its far bulbs are there in one frame and
    gone in the next. Here that is decided once, at full size, and holds at every size: what the library leaves out
    of the full-grown bulb is left out all the way, and what it draws of the full-grown bulb is drawn all the way (a
    far bulb may then stand less than a grid step off its neck while it grows). A full-grown bulb goes through the
    library untouched, so the last frame of a step is the library's own state, value for value."""
    import threading
    from scipy import ndimage as ndi
    if getattr(lib, '_grows_steadily', False): return
    L = lib.L; JL = lib.JL; one0 = lib.one; trim0 = L.trim; tl = threading.local(); ref = {}
    def trim(st, base, mode='fill', floor_row=False):
        if getattr(tl, 'off', False): return st, 0
        return trim0(st, base, mode, floor_row)
    def whole(st):
        return st[0][1] if len(st) == 1 else np.concatenate([q[1] for q in st], 0)
    def left_out_at_full_size(arm, end, cp, p, per, body, twin, key, floor_row, pad_steps, what):
        """None, or (first place of the full-grown bulb's box, a table over that box: is the nearest place inside the
        full-grown bulb one the library leaves out?, where the full-grown bulb stands)"""
        full = one0(arm, end, cp, p, per, body, 1.0, twin, key, False, floor_row, pad_steps, what)
        if not full['st'] or not full['loose']: return None
        base = body.base; O, M, s = JL.join_place(cp, arm, end, p, 1.0, twin)[:3]
        st = L.stamp(arm, (O, M, s), int(cp['colour_shift']), per, base.origin, base.h, base.fill.shape, body.mode, pad_steps)
        if len(st) != len(full['st']): return None
        ins = L._inside(whole(st), body.mode); loose = ins & ~L._inside(whole(full['st']), body.mode)
        if not loose.any(): return None
        idx = ndi.distance_transform_edt(~ins, return_distances=False, return_indices=True)
        return (st[0][0][0].start, st[0][0][1].start, st[0][0][2].start, loose[idx[0], idx[1], idx[2]], np.asarray(O, float), np.asarray(M, float), float(s))
    def one(arm, end, cp, p, per, body, g=1.0, twin=False, key=None, counts=False, floor_row=False, pad_steps=1.6, what=('rise', 'arm')):
        if counts or g >= 1.0 - 1e-9 or 'arm' not in what or 'rise' not in what: return one0(arm, end, cp, p, per, body, g, twin, key, counts, floor_row, pad_steps, what)
        name = (id(body), id(arm), key if key is not None else (tuple(float(v) for v in cp['touch']), float(cp['scale'])), bool(twin))
        if name not in ref: ref[name] = left_out_at_full_size(arm, end, cp, p, per, body, twin, key, floor_row, pad_steps, what)
        tl.off = True
        try: res = one0(arm, end, cp, p, per, body, g, twin, key, counts, floor_row, pad_steps, what)
        finally: tl.off = False
        r = ref[name]
        if r is None or not res['st']: return res
        z0, y0, x0, table, O1, M1, s1 = r; base = body.base; origin = np.asarray(base.origin, float); h = float(base.h); Og, Mg, sg = JL.join_place(cp, arm, end, p, g, twin)[:3]
        if sg <= 0: return res
        T = np.linalg.inv(np.asarray(Mg, float)).T @ M1.T * (s1 / float(sg)); Og = np.asarray(Og, float); gone = 0; outside = L.LOOSE if body.mode == 'fill' else -1e-6
        for sl, v, cc in res['st']:
            zz, yy, xx = np.nonzero(L._inside(v, body.mode))
            if zz.size == 0: continue
            P = np.stack([origin[0] + h * (xx + sl[2].start), origin[1] + h * (yy + sl[1].start), origin[2] + h * (zz + sl[0].start)], 1)
            q = np.rint((O1[None] + (P - Og[None]) @ T - origin[None]) / h).astype(np.int64)      # the place of the full-grown bulb that this place grows into
            kill = table[np.clip(q[:, 2] - z0, 0, table.shape[0] - 1), np.clip(q[:, 1] - y0, 0, table.shape[1] - 1), np.clip(q[:, 0] - x0, 0, table.shape[2] - 1)]
            if kill.any(): v[zz[kill], yy[kill], xx[kill]] = outside; gone += int(kill.sum())
        res['loose'] = gone
        return res
    L.trim = trim; lib.one = one; lib._grows_steadily = True

def close_of(k):
    """the close view of fractal k: {'yaw', 'pitch', 'pixels_per_unit', 'middle', 'box', 'times'}"""
    e = SOLIDS[k]; J = json.load(open(os.path.join(e['folder'], e['close']), encoding='utf-8')); v = (J.get('views') or [{}])[0]
    C = {'file': e['close'], 'yaw': float(J.get('yaw', v.get('yaw'))), 'pitch': float(J.get('pitch', v.get('pitch'))), 'pixels_per_unit': float(J['pixels_per_unit']),
         'middle': [float(x) for x in J['middle']], 'box': [float(x) for x in J['box']], 'times': int(J.get('times', 2)), 'what': J.get('what', ''), 'copy': J.get('copy')}
    o = e.get('close_from')
    if o:                                              # the same bulb at the same size from another direction (the table says why)
        C['yaw_of_the_file'] = C['yaw']; C['pitch_of_the_file'] = C['pitch']
        C['yaw'] = ((C['yaw'] + float(o.get('turn', 0.0)) + 180.0) % 360.0) - 180.0; C['pitch'] = float(o.get('pitch', C['pitch']))
    return C

def made_from(k):
    e = SOLIDS[k]; return [p if os.path.isabs(p) else os.path.join(e['folder'], p) for p in e['made_from']]

def stamps(k):
    """(file, when last changed, size) of each file the frames of fractal k are drawn from"""
    out = []
    for p in made_from(k):
        st = os.stat(p); out.append((os.path.relpath(p, ROOT), st.st_mtime, st.st_size))
    return out

def changed_since(k, before):
    try: now = stamps(k)
    except OSError as ex: return ['a file is gone: %s' % ex]
    return [a[0] for a, b in zip(before, now) if tuple(a) != tuple(b)]


# -------------------------------------------------------------------------------------------- the view
def _px():
    return min(SIZE[0] / 680.0, SIZE[1] / 380.0)                    # a view's size number times this is picture points to a unit

def fit_to(G, R, yaw, pitch):
    """the view from (yaw, pitch) in which the solid G with its mirror half fills the picture with the margin"""
    r, u, e = R._basis(yaw, pitch); o = G.origin; h = G.h; Z, Y, X = G.fill.shape
    xs = o[0] + h * np.arange(X); ys = o[1] + h * np.arange(Y); a0 = b0 = 1e9; a1 = b1 = -1e9
    for z in range(Z):
        m = G.fill[z] >= 128
        if not m.any(): continue
        yy, xx = np.nonzero(m); sx = xs[xx] * r[0] + ys[yy] * r[1]; a = xs[xx] * u[0] + ys[yy] * u[1]; b = (o[2] + h * z) * u[2]
        a0 = min(a0, float(sx.min())); a1 = max(a1, float(sx.max())); b0 = min(b0, float(a.min() - abs(b))); b1 = max(b1, float(a.max() + abs(b)))
    sc = min(SIZE[0] * (1 - 2 * MARGIN) / max(a1 - a0, 1e-6), SIZE[1] * (1 - 2 * MARGIN) / max(b1 - b0, 1e-6)) / _px()
    return (float(yaw), float(pitch), round(sc, 1), round((a0 + a1) / 2, 4), round((b0 + b1) / 2, 4)), (a0, a1, b0, b1)

def close_view(R, C):
    """the close view as the renderer takes it"""
    r, u, e = R._basis(C['yaw'], C['pitch']); P = np.array(C['middle'], float)
    return (float(C['yaw']), float(C['pitch']), C['pixels_per_unit'] / _px(), float(P @ r), float(P @ u))

def move_views(R, usual, C, n=N4):
    """The views of the n frames of the close look; the last is the close view. The share t of the way goes slow at
    both ends; the direction goes evenly with t, the size by equal factors, and the point in the middle of the
    picture moves so that the close view's middle glides straight to the middle of the picture."""
    yaw0, pitch0, sc0, cx0, cy0 = usual; p0 = sc0 * _px(); p1 = float(C['pixels_per_unit']); r0, u0, e0 = R._basis(yaw0, pitch0)
    P1 = np.array(C['middle'], float); d0 = ((P1 @ r0 - cx0) * p0, (P1 @ u0 - cy0) * p0)      # where the close view's middle stands in the usual view: picture points right of and above the picture's middle
    dyaw = ((C['yaw'] - yaw0 + 180.0) % 360.0) - 180.0; out = []
    for j in range(1, n + 1):
        t = ease(j / float(n)); p = p0 * (p1 / p0) ** t; g = (1.0 - p / p1) / (1.0 - p0 / p1) if abs(p1 - p0) > 1e-9 else 1.0 - t      # the share of that way still to go: as when a picture is enlarged about one fixed point
        yaw = yaw0 + dyaw * t; pitch = pitch0 + (C['pitch'] - pitch0) * t; r, u, e = R._basis(yaw, pitch)
        out.append((float(yaw), float(pitch), float(p / _px()), float(P1 @ r - g * d0[0] / p), float(P1 @ u - g * d0[1] / p)))
    return out

def nearest_places(G, R, view):
    """What a picture of the solid G (its mirror half counted) from the view shows: the picture is laid out in cells
    about a grid step and a half wide, and for every cell the inside place nearest to the eye is kept. Gives the
    places as rows (x, y, height above the flat plane)."""
    yaw, pitch, sc, cx, cy = view; r, u, e = R._basis(yaw, pitch); p = sc * _px(); cell = max(4, int(math.ceil(1.6 * G.h * p)))
    nx = int(math.ceil(SIZE[0] / float(cell))); ny = int(math.ceil(SIZE[1] / float(cell)))
    best = np.full(nx * ny, -np.inf); bx = np.zeros(nx * ny); by = np.zeros(nx * ny); bz = np.zeros(nx * ny)
    o = G.origin; h = G.h; Z, Y, X = G.fill.shape; xs = o[0] + h * np.arange(X); ys = o[1] + h * np.arange(Y)
    for zi in range(Z):
        m = G.fill[zi] >= 128
        if not m.any(): continue
        yy, xx = np.nonzero(m); X_ = xs[xx]; Y_ = ys[yy]
        for sg in (1.0, -1.0):
            z = sg * (o[2] + h * zi)
            if sg < 0 and zi == 0: continue
            sx = (X_ * r[0] + Y_ * r[1] + z * r[2] - cx) * p + SIZE[0] / 2.0; sy = SIZE[1] / 2.0 - (X_ * u[0] + Y_ * u[1] + z * u[2] - cy) * p
            ok = (sx >= 0) & (sx < SIZE[0]) & (sy >= 0) & (sy < SIZE[1])
            if not ok.any(): continue
            c = (sy[ok] / cell).astype(np.int64) * nx + (sx[ok] / cell).astype(np.int64); d = X_[ok] * e[0] + Y_[ok] * e[1] + z * e[2]
            order = np.argsort(d); c = c[order]; d = d[order]; xo = X_[ok][order]; yo = Y_[ok][order]            # the nearest last: it is the one that stays
            better = d > best[c]
            if better.any():
                c = c[better]; best[c] = d[better]; bx[c] = xo[better]; by[c] = yo[better]; bz[c] = abs(z)
    has = np.isfinite(best); return np.stack([bx[has], by[has], bz[has]], 1)

def box_for_the_close_view(lib, k, G, R, C, mv):
    """The box of the close view's own finer grid, so that the frames drawn from it show what frames drawn from the
    whole solid would show: it holds the box of the close view's file, every place of the whole finished solid G that
    the close view or one of the moving frames before it shows (nearest_places), and the whole join of every small
    bulb that has such a place in its reach (the library leaves out a small bulb whose join the box cuts). As many of
    the CLOSE_FINE moving frames before the close view are taken in as the grid can hold (CLOSE_MOST places).
    CLOSE_BOX 'saved': the box of the file as it is, and the close view alone is drawn from it."""
    b = [float(v) for v in C['box']]; st = lib.ST / 2.0 ** int(C['times']); n4 = len(mv)
    def places(q): return (q[1] - q[0]) * (q[3] - q[2]) * (q[5] - q[4]) / st ** 3
    pts_last = nearest_places(G, R, mv[-1]); out_last = int(((pts_last[:, 0] < b[0]) | (pts_last[:, 0] > b[1]) | (pts_last[:, 1] < b[2]) | (pts_last[:, 1] > b[3]) | (pts_last[:, 2] > b[5])).sum())
    res = {'how': CLOSE_BOX, 'box_of_the_file': b, 'places_of_the_file_million': round(places(b) / 1e6, 1), 'step': st,
           'cells_of_the_close_view_that_show_the_solid': int(len(pts_last)), 'of_them_the_nearest_place_is_outside_the_box_of_the_file': out_last}
    if CLOSE_BOX == 'saved':
        res.update({'box': b, 'places_million': round(places(b) / 1e6, 1), 'moving_frames_from_it': 0, 'small_bulbs_seen': None}); return res
    arm = lib.arm_own(k); end = lib.the_end(k); p = lib.par(); cps = lib.copies(k)['copies']; reach = [lib.join_reach(c, arm, end, p, st) for c in cps]
    o = G.origin; far = [o[i] + G.h * (G.fill.shape[2 - i] - 1) for i in range(3)]; pad = 3 * G.h
    pts = {n4: pts_last}; tried = []
    for n in range(CLOSE_FINE, -1, -1):
        for j in range(n4 - n, n4 + 1):
            if j not in pts: pts[j] = nearest_places(G, R, mv[j - 1])
        P = np.concatenate([pts[j] for j in range(n4 - n, n4 + 1)]); seen = []
        q = [min(b[0], P[:, 0].min() - pad), max(b[1], P[:, 0].max() + pad), min(b[2], P[:, 1].min() - pad), max(b[3], P[:, 1].max() + pad), 0.0, max(b[5], P[:, 2].max() + pad)]
        for c, (lo, hi) in zip(cps, reach):
            if ((P[:, 0] >= lo[0]) & (P[:, 0] <= hi[0]) & (P[:, 1] >= lo[1]) & (P[:, 1] <= hi[1]) & (P[:, 2] >= lo[2]) & (P[:, 2] <= hi[2])).any():
                seen.append(c['id']); q = [min(q[0], lo[0] - pad), max(q[1], hi[0] + pad), min(q[2], lo[1] - pad), max(q[3], hi[1] + pad), 0.0, max(q[5], hi[2] + pad)]
        q = [max(q[0], float(o[0])), min(q[1], far[0]), max(q[2], float(o[1])), min(q[3], far[1]), 0.0, min(q[5], far[2])]
        tried.append({'moving_frames': n, 'places_million': round(places(q) / 1e6, 1)})
        if places(q) <= CLOSE_MOST or n == 0:
            res.update({'box': [float(v) for v in q], 'places_million': round(places(q) / 1e6, 1), 'moving_frames_from_it': n, 'small_bulbs_seen': seen, 'small_bulbs_in_all': len(cps), 'tried': tried}); return res


# -------------------------------------------------------------------------------------------- one box, one table for all frames
def occ4_of(R, fill):
    """the coarse table's places (4 grid steps each) that hold anything of the fill, as the renderer finds them"""
    occ2 = R._half(fill) >= 128; Z, Y, X = occ2.shape; Z4, Y4, X4 = (Z + 1) // 2, (Y + 1) // 2, (X + 1) // 2
    p = np.zeros((Z4 * 2, Y4 * 2, X4 * 2), bool); p[:Z, :Y, :X] = occ2
    return p.reshape(Z4, 2, Y4, 2, X4, 2).any(axis=(1, 3, 5))

def march_of(occ4, widen=WIDEN):
    """one box and one table of free distances from the places of all frames laid over each other, widened"""
    from scipy import ndimage as ndi
    occ = ndi.binary_dilation(occ4, structure=np.ones((3, 3, 3), bool), iterations=widen) if widen > 0 else occ4
    d = ndi.distance_transform_edt(~occ).astype(np.float32); zz = np.nonzero(occ.any(axis=(1, 2)))[0]; yy = np.nonzero(occ.any(axis=(0, 2)))[0]; xx = np.nonzero(occ.any(axis=(0, 1)))[0]
    box = (4.0 * zz.max() + 5, 4.0 * yy.min() - 3, 4.0 * yy.max() + 5, 4.0 * xx.min() - 3, 4.0 * xx.max() + 5)
    return {'safe': (4.0 * d - 9.0).reshape(-1), 'qshape': tuple(int(v) for v in occ.shape), 'box': tuple(float(v) for v in box)}

def fields_for(lib, G, M):
    """the renderer's fields of the state G, with the box and the table shared by all frames (if they hold this state)"""
    F = lib.fields(G)
    if M is None or not all(hasattr(F, a) for a in ('safe', 'qshape', 'box')) or tuple(F.qshape) != tuple(M['qshape']): return F, False
    b = F.box; m = M['box']
    holds = bool(bool((M['safe'] <= F.safe + 1e-3).all()) and m[0] >= b[0] and m[1] <= b[1] and m[2] >= b[2] and m[3] <= b[3] and m[4] >= b[4])
    if holds: F.safe = M['safe']; F.box = M['box']
    return F, holds


# -------------------------------------------------------------------------------------------- what hangs in the air
def in_the_air(fill, ref_ins, h, view, most=5):
    """The inside places of the fill that the solid ref (ref_ins: its inside places) does not have fall into groups
    that touch face to face. A group that touches no inside place of ref by a face hangs free. Gives a dict: groups,
    places, the largest group's places, its length in picture points, and the `most` largest (places, length in
    picture points, where in the picture)."""
    from scipy import ndimage as ndi
    ins = fill >= 128; added = ins & ~ref_ins; lost = int((ref_ins & ~ins).sum()); del ins
    out = {'groups': 0, 'places': 0, 'largest': 0, 'largest_px': 0.0, 'inside_places_of_the_solid_before_that_are_gone': lost, 'the_largest': []}
    box = []
    for ax in range(3):
        v = np.nonzero(added.any(axis=tuple(a for a in range(3) if a != ax)))[0]
        if v.size == 0: return out
        box.append(slice(max(int(v[0]) - 1, 0), min(int(v[-1]) + 2, added.shape[ax])))
    box = tuple(box); a = added[box]; del added; r = ref_ins[box]; lab, n = ndi.label(a)
    touch = np.zeros(a.shape, bool)
    touch[1:] |= r[:-1]; touch[:-1] |= r[1:]; touch[:, 1:] |= r[:, :-1]; touch[:, :-1] |= r[:, 1:]; touch[:, :, 1:] |= r[:, :, :-1]; touch[:, :, :-1] |= r[:, :, 1:]
    touch &= a; held = np.zeros(n + 1, bool); held[0] = True; held[np.unique(lab[touch])] = True; del touch
    free = np.nonzero(~held)[0]
    if free.size == 0: return out
    cnt = np.bincount(lab.ravel(), minlength=n + 1); objs = ndi.find_objects(lab); yaw, pitch, sc, cx, cy = view; p = sc * _px(); rows = []
    for j in free:
        sl = objs[j - 1]; ext = max(s.stop - s.start for s in sl)
        rows.append((int(cnt[j]), ext * h * p, [0.5 * (s.start + s.stop - 1) + b.start for s, b in zip(sl, box)]))
    rows.sort(key=lambda q: -q[0]); out['groups'] = len(rows); out['places'] = int(sum(q[0] for q in rows)); out['largest'] = rows[0][0]; out['largest_px'] = round(max(q[1] for q in rows), 1)
    out['the_largest'] = [{'places': q[0], 'px': round(q[1], 1), 'zyx': [round(v, 1) for v in q[2]]} for q in rows[:most]]
    return out

def to_picture(R, G_origin, h, zyx, view):
    """where a place (z, y, x in grid steps) falls in the picture of a view: (points from the left, from the top)"""
    yaw, pitch, sc, cx, cy = view; r, u, e = R._basis(yaw, pitch); p = sc * _px()
    P = np.array([G_origin[0] + h * zyx[2], G_origin[1] + h * zyx[1], G_origin[2] + h * zyx[0]])
    return (round(SIZE[0] / 2.0 + (float(P @ r) - cx) * p, 1), round(SIZE[1] / 2.0 - (float(P @ u) - cy) * p, 1))


# -------------------------------------------------------------------------------------------- the processes that hold a solid
def _say(tag, *a):
    print(tag + ' '.join(str(x) for x in a), flush=True)

def _save(im, out, k, i):
    d = os.path.join(out, str(k)); os.makedirs(d, exist_ok=True)
    tmp = os.path.join(d, '_f_%03d.tmp' % i); im.convert('RGB').save(tmp, format='PNG'); os.replace(tmp, os.path.join(d, 'f_%03d.png' % i))

def _prep_paths(k):
    return os.path.join(WORK, 'prep_%d.json' % k), os.path.join(WORK, 'prep_%d.npz' % k)

def do_prep(job):
    """the view of fractal k, the views of the close look, the one box and table for all frames; and whether the
    finished state is the saved solid"""
    k = job['k']; tag = job['tag']; t0 = time.time(); lib = load(k); R = lib.R; e = SOLIDS[k]
    G = lib.state(k, 1.0, 1.0); t1 = time.time() - t0; S = lib.saved(k); df = int((G.fill != S.fill).sum()); dc = int((G.col != S.col).sum()); del S
    usual = tuple(R.VIEW[k]); view, ext = fit_to(G, R, usual[0], usual[1]); occ = occ4_of(R, G.fill); shape = list(G.fill.shape); h = float(G.h); origin = [float(v) for v in G.origin]; ins3 = int((G.fill >= 128).sum())
    _say(tag, '%s: the finished state in %.0f s; against the saved solid %d places of the fill differ, %d of the colour; view %s' % (e['name'], t1, df, dc, view))
    C = close_of(k); mv = move_views(R, view, C); t = time.time(); CB = box_for_the_close_view(lib, k, G, R, C, mv); del G
    _say(tag, '%s: the box of the close view\'s grid (%s): %s = %.0f million places (the file\'s: %.0f million); the close view and %d moving frames before it are drawn from it; in the close view the nearest place is outside the file\'s box in %d of %d cells; %.0f s' % (
        e['name'], CB['how'], ['%.3f' % v for v in CB['box']], CB['places_million'], CB['places_of_the_file_million'], CB['moving_frames_from_it'], CB['of_them_the_nearest_place_is_outside_the_box_of_the_file'], CB['cells_of_the_close_view_that_show_the_solid'], time.time() - t))
    G = lib.state(k, 0.0, 0.0); occ |= occ4_of(R, G.fill); ins1 = int((G.fill >= 128).sum()); del G
    pieces = lib.solid(k).pieces(); ts = []
    for u in SAMPLES2:
        t = time.time(); G = lib.state(k, grow_vertical(pieces, u), 0.0); occ |= occ4_of(R, G.fill); del G; ts.append(time.time() - t)
    M = march_of(occ)
    pj, pz = _prep_paths(k); os.makedirs(WORK, exist_ok=True)
    np.savez(pz + '.tmp.npz', safe=M['safe'], qshape=np.array(M['qshape']), box=np.array(M['box'])); os.replace(pz + '.tmp.npz', pz)
    J = {'k': k, 'name': e['name'], 'made': time.strftime('%Y-%m-%d %H:%M:%S'), 'view': list(view), 'usual_view': list(usual), 'extent_right_up': [float(v) for v in ext], 'grid': shape, 'step': h, 'origin': origin,
         'close': C, 'close_view': list(close_view(R, C)), 'move_views': [list(v) for v in mv], 'close_box': CB,
         'finished_state_against_the_saved_solid': {'fill_differs': df, 'colour_differs': dc}, 'inside_places': {'swollen_body': ins1, 'finished': ins3},
         'bulbs_on_top': len(pieces), 'seconds': {'first_state': round(t1, 1), 'states_of_step_2': [round(v, 1) for v in ts], 'all': round(time.time() - t0, 1)}, 'held_gb_at_most': round(held_gb()[1], 2)}
    with open(pj + '.tmp', 'w', encoding='utf-8') as fh: json.dump(J, fh, indent=1)
    os.replace(pj + '.tmp', pj)
    _say(tag, '%s: prepared in %.0f s (states of step 2: %s s); held %.1f GB at the most' % (e['name'], time.time() - t0, ', '.join('%.0f' % v for v in ts), held_gb()[1]))
    return {'kind': 'prep', 'k': k, 'seconds': time.time() - t0, 'gb': held_gb()[1]}

def read_prep(k):
    pj, pz = _prep_paths(k); J = json.load(open(pj, encoding='utf-8')); Z = np.load(pz)
    M = {'safe': Z['safe'], 'qshape': tuple(int(v) for v in Z['qshape']), 'box': tuple(float(v) for v in Z['box'])}
    return J, M

def do_frames(job):
    """draws the frames of the job's list (steps 0 to 3, and the moving frames of the close look that come from the
    whole solid), in order"""
    k = job['k']; tag = job['tag']; out = job['out']; lib = load(k); R = lib.R; J, M = read_prep(k); view = tuple(J['view']); mv = [tuple(v) for v in J['move_views']]; e = SOLIDS[k]
    if STEADY: grow_steadily(lib)
    idx = sorted(job['frames']); recs = []; G0 = F0 = ref1 = ref2 = Gfull = Ffull = None; pieces = None
    last12 = max([i for i in idx if where(i)[0] <= 2] or [-1]); last3 = max([i for i in idx if where(i)[0] <= 3] or [-1])
    for i in idx:
        t0 = time.time(); stage, j, n = where(i); z = 1.0; air = None; shared = None; v = view
        if stage <= 2 and G0 is None: G0 = lib.state(k, 0.0, 0.0)
        if stage <= 1:
            G = G0; z = PLATE if stage == 0 else rise(j, n)
            if F0 is None: F0 = fields_for(lib, G0, M)
            F, shared = F0
        elif stage == 2:
            if pieces is None: pieces = lib.solid(k).pieces()
            if ref1 is None: ref1 = G0.fill >= 128
            G = lib.state(k, 1.0, 0.0) if j == n else lib.state(k, grow_vertical(pieces, j / float(n)), 0.0)
            ts = time.time() - t0; air = in_the_air(G.fill, ref1, G.h, view); F, shared = fields_for(lib, G, M)
        elif stage == 3:
            if ref2 is None: ref2 = lib.wish2_fine(k).fill >= 128
            G = lib.state(k, 1.0, 1.0) if j == n else lib.state(k, 1.0, lib.growing(k, j / float(n)))
            ts = time.time() - t0; air = in_the_air(G.fill, ref2, G.h, view); F, shared = fields_for(lib, G, M)
        else:
            if Gfull is None: Gfull = lib.state(k, 1.0, 1.0); Ffull = lib.fields(Gfull)
            G = Gfull; F = Ffull; v = mv[j - 1]
        tstate = time.time() - t0
        if air is not None:
            for q in air['the_largest']: q['at'] = to_picture(R, G.origin, G.h, q['zyx'], view)
        im = lib.picture(G, k, v, SIZE, ss=SS, fields=F, zscale=z); _save(im, out, k, i)
        rec = {'k': k, 'i': i, 'step': stage, 'seconds': round(time.time() - t0, 1), 'seconds_state': round(tstate, 1), 'shared': shared, 'air': air, 'zscale': z, 'view': list(v)}
        recs.append(rec)
        _say(tag, '%s f_%03d  %.1f s (state and counts %.1f)%s%s' % (e['name'], i, rec['seconds'], tstate, '' if shared in (True, None) else '  (drawn with its own box and table)',
                                                                 ('  in the air: %d groups, %d places, the largest %d places = %.1f points' % (air['groups'], air['places'], air['largest'], air['largest_px'])) if air and air['groups'] else ''))
        if stage >= 2: del G, F
        if i >= last12 and G0 is not None: G0 = F0 = ref1 = None
        if i >= last3: ref2 = None
    return {'kind': 'frames', 'k': k, 'frames': recs, 'gb': held_gb()[1]}

def do_close(job):
    """the close view on its own finer grid: the last frame, and the CLOSE_FINE moving frames before it"""
    k = job['k']; tag = job['tag']; out = job['out']; lib = load(k); R = lib.R; J, M = read_prep(k); C = J['close']; e = SOLIDS[k]; mv = [tuple(v) for v in J['move_views']]
    t0 = time.time(); note = {}; CB = J['close_box']; G, laid = lib.close_grid(k, CB['box'], int(C['times']), note=note); tg = time.time() - t0; F = lib.fields(G); recs = []; first = STAGES[4][1]
    cut = note.get('copies_the_box_cuts', []); lost = sorted(set(cut) & set(CB.get('small_bulbs_seen') or []), key=str)     # a small bulb the frames would show and the box still cuts
    _say(tag, '%s: the close view\'s grid %s = %.0f million places, step %.5f, %d small bulbs in its box, %d left out because the box cuts them (of them %d that a frame would show); %.0f s' % (e['name'], G.fill.shape, G.fill.size / 1e6, G.h, laid, len(cut), len(lost), tg))
    for i in sorted(job['frames']):
        t = time.time(); stage, j, n = where(i); v = mv[j - 1]
        im = lib.picture(G, k, v, SIZE, ss=SS, fields=F); _save(im, out, k, i)
        recs.append({'k': k, 'i': i, 'step': 4, 'seconds': round(time.time() - t + (tg if not recs else 0.0), 1), 'seconds_state': round(tg if not recs else 0.0, 1), 'shared': None, 'air': None, 'zscale': 1.0, 'view': list(v),
                     'close_grid': {'shape': list(G.fill.shape), 'step': float(G.h), 'small_bulbs_in_the_box': int(laid), 'left_out_because_the_box_cuts_them': len(cut), 'of_them_seen_in_a_frame': len(lost)}})
        _say(tag, '%s f_%03d  %.1f s (from the close view\'s grid)' % (e['name'], i, time.time() - t))
    return {'kind': 'close', 'k': k, 'frames': recs, 'gb': held_gb()[1]}

def worker(path):
    job = json.load(open(path, encoding='utf-8')); t0 = time.time()
    try:
        res = {'prep': do_prep, 'frames': do_frames, 'close': do_close}[job['kind']](job); res['ok'] = True
    except Exception:
        import traceback; res = {'ok': False, 'error': traceback.format_exc()}; print(res['error'], flush=True)
    res['seconds_all'] = round(time.time() - t0, 1)
    with open(job['done'] + '.tmp', 'w', encoding='utf-8') as fh: json.dump(res, fh)
    os.replace(job['done'] + '.tmp', job['done'])
    return 0 if res['ok'] else 1


# -------------------------------------------------------------------------------------------- the one who deals the work out
def run_jobs(jobs, procs):
    """Starts the jobs as processes, at most `procs` at a time, of each fractal at most its own number, and only when
    the machine has the memory the job may come to hold. Gives the jobs' answers in the order of the list."""
    os.makedirs(WORK, exist_ok=True); pending = list(jobs); running = []; env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'; env['PYTHONDONTWRITEBYTECODE'] = '1'
    for n, jb in enumerate(jobs):
        jb['file'] = os.path.join(WORK, 'job_%s.json' % jb['id']); jb['done'] = os.path.join(WORK, 'done_%s.json' % jb['id'])
        if os.path.exists(jb['done']): os.remove(jb['done'])
        with open(jb['file'], 'w', encoding='utf-8') as fh: json.dump(jb, fh)
    def stop(why):
        for jb in running:
            if jb['proc'].poll() is None: jb['proc'].terminate()
        raise SystemExit(why)
    while pending or running:
        for jb in list(running):
            rc = jb['proc'].poll()
            if rc is None:
                if time.time() - jb['t0'] > JOB_LIMIT_S: stop('the process %s ran longer than %d minutes: stopped' % (jb['id'], JOB_LIMIT_S // 60))
                continue
            running.remove(jb)
            if rc != 0 or not os.path.exists(jb['done']): stop('the process %s failed (it ended with %s)' % (jb['id'], rc))
            jb['answer'] = json.load(open(jb['done'], encoding='utf-8'))
            if not jb['answer'].get('ok'): stop('the process %s failed' % jb['id'])
            print('    done: %s in %.0f s, held %.1f GB at the most' % (jb['id'], time.time() - jb['t0'], jb['answer'].get('gb', 0.0)), flush=True)
        for jb in list(pending):
            if len(running) >= procs: break
            if sum(1 for r in running if r['k'] == jb['k']) >= SOLIDS[jb['k']]['most']: continue
            owed = sum(max(r['gb'] - held_gb(r['proc']._handle)[0], 0.0) for r in running)      # what the running ones may still take
            free = free_gb()
            if running and free - owed < jb['gb'] + SPARE_GB: continue
            if not running and free < jb['gb'] + SPARE_GB:
                print('    %.1f GB are free, %s may come to hold %.1f GB: started all the same, nothing else is running here' % (free, jb['id'], jb['gb']), flush=True)
            jb['proc'] = subprocess.Popen([sys.executable, os.path.abspath(__file__), '--worker', jb['file']], env=env, cwd=ROOT); jb['t0'] = time.time(); running.append(jb); pending.remove(jb)
            print('    started: %s (%.1f GB free, %d running)' % (jb['id'], free, len(running)), flush=True)
            time.sleep(1.0)
        time.sleep(1.5)
    return [jb['answer'] for jb in jobs]

def all_there(k, out=FRAMES):
    return all(os.path.isfile(os.path.join(out, str(k), n)) for n in names())

def write_timeline(k):
    t = {"size": list(SIZE), "fps": FPS, "frames": names(), "stages": [{"n": n, "first": a, "last": b} for n, a, b in STAGES], "hold_ms": dict(HOLD_MS)}
    p = os.path.join(HERE, 'timeline_%d.json' % k)
    with open(p + '.tmp', 'w', encoding='utf-8') as fh: json.dump(t, fh)
    os.replace(p + '.tmp', p); return p

def run_sheet(k, out=FRAMES):
    """every third frame in order, and each step's last frame, numbered, on one sheet"""
    from PIL import Image, ImageDraw
    ends = {b: n for n, a, b in STAGES}; pick = sorted(set(list(range(0, NFRAMES, 3)) + list(ends))); ncol = 4; w, h = SIZE[0] // 2, SIZE[1] // 2; bar = 16
    nrow = (len(pick) + ncol - 1) // ncol; sh = Image.new('RGB', (ncol * w, nrow * (h + bar)), (255, 255, 255)); dr = ImageDraw.Draw(sh)
    for a, i in enumerate(pick):
        im = Image.open(os.path.join(out, str(k), 'f_%03d.png' % i)).convert('RGB').reduce(2); x = (a % ncol) * w; y = (a // ncol) * (h + bar)
        sh.paste(im, (x, y + bar)); dr.text((x + 4, y + 2), '%s  frame %d  step %d%s' % (SOLIDS[k]['name'], i, where(i)[0], ', its last frame' if i in ends else ''), fill=(40, 40, 40))
    os.makedirs(LOOKS, exist_ok=True); p = os.path.join(LOOKS, 'run_%d.png' % k); sh.save(p); return p

def write_flag(note_lines):
    lines = [datetime.datetime.now().strftime('%Y-%m-%d %H:%M') + ' frames of the slide that plays, with the close look (s1)']
    for k in K_ALL:
        if not all_there(k): raise SystemExit('frames of %s are missing: no flag' % SOLIDS[k]['name'])
        lines.append('%s: %d frames of %d x %d in s1\\frames\\%d\\, s1\\timeline_%d.json, s1\\looks\\run_%d.png' % (SOLIDS[k]['name'], NFRAMES, SIZE[0], SIZE[1], k, k, k))
    lines.append('steps: frame 0 flat; %d..%d inflation; %d..%d bulbs on top and underneath; %d..%d small bulbs; %d..%d the close look (its last frame is the close view); %d frames a second; holds %s ms' % (
        STAGES[1][1], STAGES[1][2], STAGES[2][1], STAGES[2][2], STAGES[3][1], STAGES[3][2], STAGES[4][1], STAGES[4][2], FPS, ', '.join(str(HOLD_MS[str(n)]) for n in range(5))))
    lines.append('where the frames lie and what the timeline holds: the head of s1\\frames.py')
    lines += note_lines
    p = os.path.join(LOOKS, 'frames_run.txt')
    if os.path.isfile(p): lines += [s.rstrip() for s in open(p, encoding='utf-8').read().splitlines() if s.strip()]
    for k in K_ALL:
        p = os.path.join(LOOKS, 'frames_%d.txt' % k)
        if os.path.isfile(p): lines += ['  ' + s.rstrip() for s in open(p, encoding='utf-8').read().splitlines() if s.strip()]
    weak = os.path.join(HERE, 'frames_weak.txt'); newest = max(os.path.getmtime(os.path.join(FRAMES, str(k), n)) for k in K_ALL for n in names())
    if os.path.isfile(weak) and os.path.getmtime(weak) < newest:
        lines.append('what is weak: not written down yet for these frames (s1\\frames_weak.txt is older than the frames: it tells of the frames before them)')
    elif os.path.isfile(weak):
        lines.append('what is weak (s1\\frames_weak.txt, written by the one who looked):')
        lines += ['  ' + s.rstrip() for s in open(weak, encoding='utf-8').read().splitlines() if s.strip()]
    else:
        lines.append('what is weak: not written down yet (no s1\\frames_weak.txt)')
    with open(FLAG, 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
    print('wrote', FLAG, flush=True)

def notes_of(k, J, recs, before):
    """what a run found for fractal k, as lines"""
    e = SOLIDS[k]; C = J['close']; L = [e['name'], 'the solid: %s (the table at the top of s1\\frames.py)' % os.path.relpath(e['folder'], ROOT),
         'view (yaw, pitch, size number, middle right, middle up): %s   (usual view: %s)' % (J['view'], J['usual_view']),
         'the finished state against the saved solid: %d places of the fill differ, %d of the colour' % (J['finished_state_against_the_saved_solid']['fill_differs'], J['finished_state_against_the_saved_solid']['colour_differs']),
         'the close view: %s (%s%s): yaw %.1f, pitch %.1f, %.0f picture points to a unit; the usual view has %.0f' % (C['file'], C.get('what', ''), ', small bulb number %s' % C['copy'] if C.get('copy') is not None else '', C['yaw'], C['pitch'], C['pixels_per_unit'], J['view'][2] * _px())
         + ('; the file looks from yaw %.1f, pitch %.1f: here the same bulb is looked at from another direction (close_from in the table)' % (C['yaw_of_the_file'], C['pitch_of_the_file']) if 'yaw_of_the_file' in C else ''),
         'made from (file, last changed): ' + ', '.join('%s %s' % (os.path.basename(n), datetime.datetime.fromtimestamp(t).strftime('%m-%d %H:%M:%S')) for n, t, size in before)]
    mine = sorted([r for r in recs if r['k'] == k], key=lambda r: r['i'])
    if mine:
        secs = [r['seconds'] for r in mine]; L.append('%d frames, %.0f s of the processes in all, %.1f s a frame (slowest %.1f s, frame %d)' % (len(mine), sum(secs), sum(secs) / len(secs), max(secs), max(mine, key=lambda r: r['seconds'])['i']))
        own = [r['i'] for r in mine if r['shared'] is False]
        L.append('frames of steps 0 to 3 drawn with the one box and table shared by all: %d of %d%s' % (sum(1 for r in mine if r['shared'] is True), sum(1 for r in mine if r['shared'] is not None), ('; with their own: %s' % own) if own else ''))
        for st in (2, 3):
            a = [r for r in mine if r['step'] == st and r['air'] is not None]; hang = [r for r in a if r['air']['groups']]
            L.append('step %d, in the air (frame: groups / places / the largest in places and in picture points): %s' % (st, ', '.join('%d: %d / %d / %d = %.1f' % (r['i'], r['air']['groups'], r['air']['places'], r['air']['largest'], r['air']['largest_px']) for r in hang) or 'nothing in any of its %d frames' % len(a)))
            big = [(r['i'], q) for r in hang for q in r['air']['the_largest'][:1] if q['px'] >= 3.0]
            if big: L.append('   the largest of a frame where it is 3 picture points long or longer (frame: places, points long, at): ' + ', '.join('%d: %d, %.1f, (%.0f, %.0f)' % (i, q['places'], q['px'], q['at'][0], q['at'][1]) for i, q in big))
            if a and a[-1]['i'] == STAGES[st][2]: L.append('   in the step\'s last frame (the library\'s own state): %d groups, %d places, the largest %d places = %.1f picture points' % (a[-1]['air']['groups'], a[-1]['air']['places'], a[-1]['air']['largest'], a[-1]['air']['largest_px']))
            gone = ['%d: %d' % (r['i'], r['air']['inside_places_of_the_solid_before_that_are_gone']) for r in a if r['air']['inside_places_of_the_solid_before_that_are_gone']]
            if gone: L.append('   places of the solid before the step that are no longer inside (frame: places): %s' % ', '.join(gone))
        cg = [r for r in mine if r.get('close_grid')]; CB = J.get('close_box') or {}
        if cg: L.append('the close view\'s own grid: %s, step %.5f, %d small bulbs in its box, %d left out because the box cuts them (of them %d that a frame would show); frames drawn from it: %s' % (
            cg[0]['close_grid']['shape'], cg[0]['close_grid']['step'], cg[0]['close_grid']['small_bulbs_in_the_box'], cg[0]['close_grid']['left_out_because_the_box_cuts_them'], cg[0]['close_grid'].get('of_them_seen_in_a_frame', 0), [r['i'] for r in cg]))
        if CB: L.append('its box (%s): %s = %.0f million places; the box in the close view\'s file: %s = %.0f million places; seen from the close view, the nearest place of the whole solid lies outside the file\'s box in %d of the %d cells of the picture that show the solid' % (
            CB['how'], [round(v, 3) for v in CB['box']], CB['places_million'], [round(v, 3) for v in CB['box_of_the_file']], CB['places_of_the_file_million'], CB['of_them_the_nearest_place_is_outside_the_box_of_the_file'], CB['cells_of_the_close_view_that_show_the_solid']))
    return L

def main(argv):
    t_all = time.time(); ks = []; only = None; out = FRAMES; procs = PROCS; flag = True; flag_only = False; keep_prep = False; whole_only = False; a = list(argv)
    while a:
        s = a.pop(0)
        if s == '--worker': return worker(a.pop(0))
        elif s == '--only': only = [int(v) for v in a.pop(0).split(',')]
        elif s == '--out': out = os.path.abspath(a.pop(0))
        elif s == '--procs': procs = max(1, min(PROCS, int(a.pop(0))))
        elif s == '--no-flag': flag = False
        elif s == '--flag': flag_only = True
        elif s == '--keep-prep': keep_prep = True
        elif s == '--whole': whole_only = True
        elif s in ('0', '1', '3'): ks.append(int(s))
        else: raise SystemExit('unknown value %s (a fractal is 0, 1 or 3; the switches are --only, --out, --procs, --no-flag, --flag, --keep-prep)' % s)
    if flag_only: write_flag([]); return 0
    whole = (not ks) and only is None and out == FRAMES
    ks = ks or list(K_ALL); idx = only if only is not None else list(range(NFRAMES))
    before = {k: stamps(k) for k in ks}
    print('%s  frames of %s; %.1f GB of memory free' % (datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), ', '.join(SOLIDS[k]['name'] for k in ks), free_gb()), flush=True)
    if whole and flag and os.path.isfile(FLAG): os.remove(FLAG)     # the flag says "all frames are made": not so until this run has ended well
    need = [k for k in ks if not (keep_prep and all(os.path.exists(p) for p in _prep_paths(k)))]
    if need:
        print('--- the view and the shared table of each fractal', flush=True)
        run_jobs([{'id': 'prep_%d' % k, 'kind': 'prep', 'k': k, 'gb': SOLIDS[k]['gb'], 'tag': '[prep %d] ' % k} for k in sorted(need, key=lambda k: -SOLIDS[k]['gb'])], procs)
    t_prep = time.time() - t_all
    for k in ks:
        if changed_since(k, before[k]): raise SystemExit('the solid of %s changed while the run was being prepared (%s): nothing drawn; run again' % (SOLIDS[k]['name'], ', '.join(changed_since(k, before[k]))))
    first4, last4 = STAGES[4][1], STAGES[4][2]; jobs = {k: [] for k in ks}
    for k in ks:
        CB = read_prep(k)[0]['close_box']; fine = set() if whole_only else set(range(last4 - int(CB['moving_frames_from_it']), last4 + 1))     # the frames drawn from the close view's own grid
        whole_solid = [i for i in idx if i not in fine]; n = max(1, min(CHUNKS[k], len(whole_solid) // 8))     # a share of fewer than 8 frames is not worth a process of its own
        cl = [i for i in idx if i in fine]
        if cl: jobs[k].append({'id': 'close_%d' % k, 'kind': 'close', 'k': k, 'frames': cl, 'out': out, 'gb': close_gb(CB['places_million'] * 1e6), 'tag': '[%d.c] ' % k})
        for c in range(n):
            if whole_solid[c::n]: jobs[k].append({'id': 'frames_%d_%d' % (k, c), 'kind': 'frames', 'k': k, 'frames': whole_solid[c::n], 'out': out, 'gb': SOLIDS[k]['gb'], 'tag': '[%d.%d] ' % (k, c)})
    order = []                                                      # the fractal with the fewest processes at a time is dealt first, then turn by turn
    rows = [jobs[k] for k in sorted(ks, key=lambda k: SOLIDS[k]['most'])]
    while any(rows):
        for row in rows:
            if row: order.append(row.pop(0))
    print('--- the frames: %d in %d processes\' shares' % (sum(len(j['frames']) for j in order), len(order)), flush=True)
    answers = run_jobs(order, procs); recs = [r for ans in answers for r in ans.get('frames', [])]; total = time.time() - t_all
    print('%d frames in %.0f s (of them %.0f s preparing; %.1f s a frame in its process, at most %d processes at a time)' % (len(recs), total, t_prep, sum(r['seconds'] for r in recs) / max(len(recs), 1), procs), flush=True)
    moved = {k: changed_since(k, before[k]) for k in ks}
    if any(moved.values()):
        raise SystemExit('THE SOLIDS CHANGED WHILE THE FRAMES WERE DRAWN (%s): the frames in %s do not belong together; run again' % ('; '.join('%s: %s' % (SOLIDS[k]['name'], ', '.join(v)) for k, v in moved.items() if v), out))
    os.makedirs(LOOKS, exist_ok=True); notes = {}
    for k in ks:
        J, M = read_prep(k); notes[k] = notes_of(k, J, recs, before[k]); print('\n'.join(notes[k]), flush=True)
    if only is not None:
        with open(os.path.join(out, 'trial_records.json'), 'w', encoding='utf-8') as fh: json.dump(recs, fh)
        return 0
    for k in ks:
        if not all_there(k, out): raise SystemExit('frames of %s are missing' % SOLIDS[k]['name'])
        for n in os.listdir(os.path.join(out, str(k))):            # no frame of an older run with more frames stays behind
            if (n.startswith('f_') or n.startswith('_f_')) and n not in names(): os.remove(os.path.join(out, str(k), n))
        if out == FRAMES:
            write_timeline(k); run_sheet(k, out)
            with open(os.path.join(LOOKS, 'frames_%d.txt' % k), 'w', encoding='utf-8') as fh: fh.write(datetime.datetime.now().strftime('%Y-%m-%d %H:%M') + '\n' + '\n'.join(notes[k]) + '\n')
            with open(os.path.join(LOOKS, 'records_%d.json' % k), 'w', encoding='utf-8') as fh: json.dump([r for r in recs if r['k'] == k], fh)
    if whole:
        with open(os.path.join(LOOKS, 'frames_run.txt'), 'w', encoding='utf-8') as fh:
            fh.write('%s all three fractals from nothing by one command (python s1\\frames.py): %d frames in %.0f s, at most %d processes at a time\n' % (datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), len(recs), total, procs))
    if whole and flag: write_flag([])
    print('frames.py took %.0f s' % (time.time() - t_all), flush=True)
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
