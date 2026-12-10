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
Lines that begin with '::' are printed as the work goes on: the page shows the last of them.
"""
import os, sys, json, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base as B
import custom

FINE = (2,)                          # the finer solids worked out for the reader's own fractal: every 2nd place (the menu's second choice)
_c = None


def _say(text): print(':: ' + text, flush=True)


def make(folder, x, y, way=1):
    global _c
    c = complex(float(x), float(y)); t0 = time.time(); K = custom.K
    if _c is not None and c != _c: raise RuntimeError('this run of Python holds c = %r' % (_c,))
    if _c is None:
        _say('the flat fractal'); row = custom.use(c); _c = c; B.shape(K)
    import cslide as C
    if not folder.startswith('b'):                       # a slide of part B stands nothing upright: it needs the flat fractal alone
        import lines as L, wish as W
        _say('every bulb\'s own line'); L.lines(K)
        _say('which bulb hangs on which'); W.geo(K)
    C._in_way(int(way)); F = C._module(folder, 'frames'); S = C.words(folder)
    _say('the slide\'s shapes')
    if hasattr(F, 'prepare'): F.prepare(K)
    C.write_timeline(folder, K, F.BOARD, S.HOLD_MS)
    J = C.kept_shapes(folder, K, anew=True, way=int(way))
    _say('the finer solids')
    fine = [C.kept_fine(folder, K, stride, anew=True, way=int(way)) for stride, word in C.way_fine(S, int(way)) if stride in FINE]
    T = C.load_timeline(S, folder, K, pictures=False)
    return {'k': str(K), 'c': [c.real, c.imag], 'colours': B.F[K]['colours'], 'took': round(time.time() - t0, 1),
            'set': {'fps': T['fps'], 'stages': T['stages'], 'hold': [T['hold'][n] for n in S.STAGES], 'count': len(T['names'])},
            'shapes': dict(J, fine=fine)}


def answer(ask):
    """what the worker asks: {'slide', 'x', 'y', 'way'} -> JSON of make()'s answer, or of {'why': why not}"""
    ask = dict(ask)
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
    else: print('%s for c = %g%+gi: %d colours, %d frames, block %.2f MB, finer %s MB, %.1f s' % (
        sys.argv[1], out['c'][0], out['c'][1], out['colours'], out['set']['count'], len(out['shapes']['block']) / 1e6,
        ', '.join('%.2f' % (len(f['block']) / 1e6) for f in out['shapes']['fine']), out['took']))
