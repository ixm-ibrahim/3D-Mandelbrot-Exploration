# -*- coding: utf-8 -*-
"""custom_page.py : one slide worked out for a fractal of the reader's own, in the form the slide's page takes it.

The tool's page runs this in the reader's browser (pyrun.py lays Python out for it, pyrun_worker.js calls answer()).
The same call works here:

    python custom_page.py c1 -0.5044 0.5628          works slide c1 out for c = -0.5044 + 0.5628i and says how long each part took
    python custom_page.py c1 -0.5044 0.5628 3        ... with every bulb stood upright in way 3

    make(folder, x, y, way) -> {'k', 'c', 'colours', 'set': the page's SLIDE_DATA.set entry of the fractal,
                                'shapes': its SLIDE_SHAPES entry (the block, and the finer solids of FINE)}

A run of Python holds ONE c (custom.py): make() for another c raises. What cannot be shown says why (answer() gives
{'why': ...}): a c without bulbs, or a step of a slide that does not come about on this fractal.
Lines that begin with '::' are printed as the work goes on: the page shows the last of them. Each ends with '|' and
how far the work has come, from 0 to 1 (the page's bar): the parts count by how long each took on a fractal like the
Rabbit (PARTS; `python custom_page.py <slide> <x> <y> [way]` prints how long each took, to set them by).
"""
import os, sys, json, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import custom

FINE = (2,)                          # the finer solids worked out for the reader's own fractal: every 2nd place (they show for every finer choice of the menu)
_c = None


# How long each part of the work takes, in seconds here (in a browser all of them take a few times as long): by these
# the bar counts. 'flat', 'spines' and 'tree' are the same work on every slide and are done once for a c; 'prepare' is
# what a slide works out of its own before its frames (frames.prepare), 'shapes' goes frame by frame; ways 2 and 3
# first find every bulb's partner points (WAY_MORE, once for a c). A slide not named: OTHER.
PARTS = ('flat', 'spines', 'tree', 'prepare', 'shapes', 'fine')
OTHER = {'flat': 4.9, 'spines': 11.0, 'tree': 4.6, 'prepare': 0.5, 'shapes': 8.0, 'fine': 1.5}
TOOK = {'b2': {'prepare': 0.05, 'shapes': 1.1, 'fine': 0.4}, 'b3': {'prepare': 0.05, 'shapes': 4.3, 'fine': 0.4},
        'b4': {'prepare': 1.5, 'shapes': 5.9, 'fine': 0.5}, 'b5': {'prepare': 0.7, 'shapes': 8.9, 'fine': 0.8},
        'b6': {'prepare': 0.1, 'shapes': 4.4, 'fine': 0.7},
        'c1': {'prepare': 3.0, 'shapes': 9.5, 'fine': 1.6}, 'cw': {'prepare': 9.8, 'shapes': 23.5, 'fine': 3.4},
        'cy': {'prepare': 0.05, 'shapes': 57.7, 'fine': 4.7},
        'c2': {'prepare': 5.9, 'shapes': 17.6, 'fine': 2.3}, 'c3': {'prepare': 16.5, 'shapes': 4.5, 'fine': 0.7},
        'c4': {'prepare': 8.8, 'shapes': 18.0, 'fine': 2.7}, 'c5': {'prepare': 32.8, 'shapes': 24.1, 'fine': 4.0}}
WAY_MORE = {2: 20.0, 3: 75.0}
ONCE = ('spines', 'tree')
WORDS = {'flat': 'the flat fractal', 'spines': 'every bulb\'s spine', 'tree': 'which bulb hangs on which', 'prepare': 'what this slide measures',
         'shapes': 'the slide\'s shapes', 'fine': 'the finer solids'}
_last = [None, -1.0]
_times = []
_ran = set()


def _say(text, share=None, upto=None, left=None):
    """a line the tool's page hears: what is being worked out; how far the whole work has come (0 to 1); how far it
    will have come when this part ends; and how many seconds here the part still takes (the page moves the bar on by them)"""
    if share is None: print(':: ' + text, flush=True); return
    share = max(0.0, min(1.0, share)); upto = max(share, min(1.0, share if upto is None else upto))
    print(':: %s|%.3f|%.3f|%.1f' % (text, share, upto, max(0.0, left or 0.0)), flush=True)


class _Bar:
    """how far the work on one slide has come: the parts that run in this call, each counted by how long it takes"""
    def __init__(self, folder, parts, way=1):
        w = dict(OTHER, **TOOK.get(folder, {})); more = 'way %d' % way
        if way in WAY_MORE and more not in _ran: w['prepare'] += WAY_MORE[way]
        for p in ONCE:
            if p in _ran: w[p] = 0.05
        self.parts = [(p, max(0.05, float(w.get(p, 1.0)))) for p in parts]; self.more = more
        self.total = sum(v for p, v in self.parts); self.t = time.time()

    def at(self, part, inner=0.0):
        done = 0.0
        for p, v in self.parts:
            if p == part: done += v * max(0.0, min(1.0, inner)); break
            done += v
        return done / self.total

    def told(self, part, inner):
        s = self.at(part, inner)
        if inner <= 0.0 or s >= _last[1] + 0.01:
            _last[0] = part; _last[1] = s; _say(WORDS[part], s, self.at(part, 1.0), dict(self.parts)[part] * (1.0 - max(0.0, min(1.0, inner))))

    def begin(self, part):
        now = time.time()
        if _times and _times[-1][1] is None: _times[-1][1] = now - self.t; _ran.add(_times[-1][0])
        _times.append([part, None]); self.t = now; _last[1] = -1.0; self.told(part, 0.0)

    def frames(self, part):
        """-> what cslide.ON_FRAME is given while the part runs: every frame moves the bar (told when it has moved a hundredth)"""
        return lambda done, of: self.told(part, done / float(max(1, of)))

    def share(self, part):
        """-> what a part that knows how far it has come (0 to 1) is given to say so"""
        return lambda inner: self.told(part, inner)

    def end(self, whole=False):
        if _times and _times[-1][1] is None:
            _times[-1][1] = time.time() - self.t
            if whole: _ran.add(_times[-1][0]); _ran.add(self.more)


def make(folder, x, y, way=1):
    global _c
    c = complex(float(x), float(y)); t0 = time.time(); K = custom.K
    if _c is not None and c != _c: raise RuntimeError('this run of Python holds c = %r' % (_c,))
    import cslide as C
    C._in_way(int(way)); F = C._module(folder, 'frames'); S = C.words(folder)
    stands = not folder.startswith('b')                  # a slide of part B stands nothing upright: it needs the flat fractal alone
    del _times[:]
    bar = _Bar(folder, [p for p in PARTS if (p != 'flat' or _c is None) and (p not in ONCE or stands) and (p != 'prepare' or hasattr(F, 'prepare'))], int(way))
    whole = False
    if stands: import lines as L, wish as W
    try:
        if _c is None:
            bar.begin('flat'); row = custom.use(c); _c = c; B.shape(K)
        if stands:
            bar.begin('spines'); L.ON_PART = bar.share('spines'); L.lines(K); L.ON_PART = None
            bar.begin('tree'); W.geo(K)
        if hasattr(F, 'prepare'): bar.begin('prepare'); F.prepare(K)
        bar.begin('shapes'); C.ON_FRAME = bar.frames('shapes')
        C.write_timeline(folder, K, F.BOARD, S.HOLD_MS)
        J = C.kept_shapes(folder, K, anew=True, way=int(way))
        bar.begin('fine'); C.ON_FRAME = bar.frames('fine')
        fine = [C.kept_fine(folder, K, stride, anew=True, way=int(way)) for stride in FINE] if getattr(S, 'FINE', C.FINE) else []
        whole = True
    finally:
        C.ON_FRAME = None; bar.end(whole)
        if stands: L.ON_PART = None
    T = C.load_timeline(S, folder, K, pictures=False)
    return {'k': str(K), 'c': [c.real, c.imag], 'colours': B.F[K]['colours'], 'took': round(time.time() - t0, 1), 'parts': [[p, round(t or 0.0, 1)] for p, t in _times],
            'set': {'fps': T['fps'], 'stages': T['stages'], 'hold': [T['hold'][n] for n in S.STAGES], 'count': len(T['names'])},
            'shapes': dict(J, fine=fine)}


def answer(ask):
    """what the worker asks: {'slide', 'x', 'y', 'way'} -> JSON of make()'s answer, or of {'why': why not}"""
    ask = dict(ask)
    if ask.get('zoom'):
        import zoom
        return zoom.answer(ask)
    try: return json.dumps(make(str(ask['slide']), ask['x'], ask['y'], ask.get('way') or 1), separators=(',', ':'))
    except custom.NoBulbs as e: return json.dumps({'why': 'This c gives a fractal without bulbs: there is nothing to stand upright.', 'more': str(e)})
    except SystemExit as e:
        why = str(e); head = 'fractal %d: ' % custom.K
        if why.startswith(head): why = why[len(head):]
        return json.dumps({'why': 'This slide cannot be shown for this c: ' + why[:240].rstrip(' .') + '.'})
    except Exception as e: return json.dumps({'why': 'This slide could not be worked out for this c (%s: %s).' % (type(e).__name__, str(e)[:200])})


if __name__ == '__main__':
    if len(sys.argv) < 4: raise SystemExit(__doc__)
    out = json.loads(answer({'slide': sys.argv[1], 'x': float(sys.argv[2]), 'y': float(sys.argv[3]), 'way': int(sys.argv[4]) if len(sys.argv) > 4 else 1}))
    if 'why' in out: print(out['why'], out.get('more', ''))
    else:
        print('%s for c = %g%+gi: %d colours, %d frames, block %.2f MB, finer %s MB, %.1f s' % (
            sys.argv[1], out['c'][0], out['c'][1], out['colours'], out['set']['count'], len(out['shapes']['block']) / 1e6,
            ', '.join('%.2f' % (len(f['block']) / 1e6) for f in out['shapes']['fine']), out['took']))
        print('PARTS %r: %r,' % (sys.argv[1], dict((p, t) for p, t in out['parts'])))
