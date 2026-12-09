# -*- coding: utf-8 -*-
"""frames.py [--check] [--procs n] : the frames of the slide and the facts its lines are chosen by.

    python frames.py            frames\\9\\f_000.png ... f_036.png and set_9.json
    python frames.py --check    the checks by numbers of what is there (ends with 1 when one fails)

The shape is counted by mset.py, one folder up (python mset.py: about a minute); this script stops when that count
is not there. It draws nothing itself. Every frame is a finished picture of the shared script of the shapes
(pairshape.py), taken as it is, 960 x 600, for the shape mset.py keeps under its number:

    frame 3 * i + v     option i (0..11, in the lists' order) in view v: 0 the shape, 1 from the side, 2 from above
    frame 36            all twelve shapes as small pictures, with the boxes of the twelve cells

In the picture from the side the blue line is lettered "the shape without a reset" (mset.words): this shape has no
slide 6 of its own to name.

The facts of an option are the shared script's facts ('top', 'outside', 'gaps', 'bare', 'at_cut', 'volume', and of
its 'bodies' how many there are and on how many the outline narrows and widens again); for the five picks the height
in the line is the highest place of the counted shape as pickshape.py gives it, as on slides 7 and 9. Four more are
counted here, from the same counts:

    'middle'    the highest kept height over the middle of the plane
    'wall'      on the x-axis, of the spots where the flat shape is wider than 2 * WALL_ROWS + 1 rows of the grid and
                something is kept: the share where the highest kept height is at least twice the one WALL_ROWS rows
                beside the axis (the higher of the two sides). A thin wall along the axis gives a share near 1.
    'cut_top'   the highest kept height on the cut through the middle (the picture from the side), or None when the
                cut is kept at its highest height somewhere
    'same'      the key of the earlier option whose count mset.py keeps for this one too, or None

--procs n: at most n processes at a time (4 unless given).

The checks (--check): every frame is the shared script's picture of its option's key, point for point; the facts
are the counted ones; every line follows its rules from the facts, typed here a second time with the limits as plain
numbers, and every number in a line is the counted one rounded to two places; what the fixed sentences of the whole
circle and the five picks claim holds for the counted shapes; two options that are said to give the same shape have
the same frames; and the lists read as slide 9's lists do (slide 9's words are read, not changed).
"""
import os, sys, json, re, time
import numpy as np
import slide_common as S
P, Q = S.P, S.Q

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
FRAMES = os.path.join(HERE, 'frames')
PROCS = 4


def shapes():
    import mset as MS
    import pairshape as PQ
    import pickshape as PS
    if MS.K != S.K: raise SystemExit('mset.py keeps its shape under the number %r, this slide asks for %r' % (MS.K, S.K))
    if tuple(PQ.OPTIONS) != tuple(S.OPTIONS): raise SystemExit('the twelve options of the shared script are not this slide\'s: %r' % (PQ.OPTIONS,))
    if tuple(PQ.VIEWS) != tuple(S.VIEWS): raise SystemExit('the three views of the shared script are not this slide\'s: %r' % (PQ.VIEWS,))
    MS.shape()
    gone = [key for key in S.OPTIONS[1:] if not MS.counted(key)]
    if gone: raise SystemExit('the shape is not counted for %s: run python mset.py in the folder above first' % ', '.join(gone))
    return MS, PQ, PS


def heights(PQ, key):
    """the highest kept height over each spot of the window's grid, for the option `key`"""
    return PQ._layers(S.K, key)['topmost']


def wall_share(PQ, PS, key):
    w = PS.win(S.K); ins = w['ins']; rm = w['row_mid']; T = heights(PQ, key); off = S.WALL_ROWS
    there = ins[rm] & ins[rm - off] & ins[rm + off] & (T[rm] > 0)
    thin = there & (np.maximum(T[rm - off], T[rm + off]) < 0.5 * T[rm])
    return round(float(thin.sum()) / max(1, int(there.sum())), 4)


def middle_height(PQ, PS, MS, key):
    w = PS.win(S.K)
    return round(float(heights(PQ, key)[w['row_mid'], MS.COL0 - w['ix0']]), 4)


def cut_top(PQ, key):
    C, best = PQ._cut_of(S.K, key)
    return None if (C[:, -1].any() or best is None) else round(float(best[0]), 4)


def facts_of(MS, PQ, PS, key):
    """the facts the lines of the option `key` are chosen by"""
    f = PQ.facts(S.K, key); top = f['top']
    if key in S.PICKS:
        t = PS.top(key, S.K); top = None if t is None else float(t[0])
    bodies = f['bodies']
    return {'key': key, 'top': None if top is None else float(top), 'outside': float(f['outside']), 'gaps': float(f['gaps']), 'bare': float(f['bare']),
            'at_cut': float(f['at_cut']), 'volume': float(f['volume']), 'middle': middle_height(PQ, PS, MS, key), 'wall': wall_share(PQ, PS, key),
            'bodies': len(bodies), 'bulbs': sum(1 for b in bodies if b.get('waist') is not None), 'cut_top': cut_top(PQ, key), 'same': MS.SAME.get(key)}


def _draw(job):
    """one process: one finished picture"""
    i, v = job; MS, PQ, PS = shapes()
    with MS.words(): im = PQ.picture(S.K, S.OPTIONS[i], S.VIEWS[v])
    if im.size != (960, 600): raise SystemExit('the picture of option %d, view %d is %s' % (i + 1, v, im.size))
    name = 'f_%03d.png' % S.frame_index(i, v); im.save(os.path.join(FRAMES, str(S.K), name)); return name


def make(procs):
    import multiprocessing as mp
    t0 = time.time(); MS, PQ, PS = shapes()
    folder = os.path.join(FRAMES, str(S.K)); os.makedirs(folder, exist_ok=True)
    PQ.key_place(S.K)                                                    # found once, before the processes ask for it
    jobs = [(i, v) for i in range(len(S.OPTIONS)) for v in range(len(S.VIEWS))]
    if procs > 1:
        with mp.Pool(min(procs, len(jobs))) as pool: names = pool.map(_draw, jobs)
    else: names = [_draw(j) for j in jobs]
    with MS.words(): im, boxes = PQ.twelve(S.K, S.VIEWS[0])
    name = 'f_%03d.png' % S.TWELVE; im.save(os.path.join(folder, name)); names.append(name)
    J = {'size': list(im.size), 'frames': names, 'boxes': [[int(v) for v in b] for b in boxes], 'keys': list(S.OPTIONS),
         'options': [facts_of(MS, PQ, PS, key) for key in S.OPTIONS], 'from': 'the counted shapes'}
    path = os.path.join(HERE, 'set_%d.json' % S.K); tmp = path + '.part'
    with open(tmp, 'w', encoding='utf-8') as fh: json.dump(J, fh, indent=1)
    os.replace(tmp, path)
    T = S.load_set(FRAMES)
    print('the twelve lines')
    for i in range(len(S.OPTIONS)):
        print('  %2d  %s%s%s' % (i + 1, T['lines'][i], ''.join(' [from the side:%s]' % m for m in [T['more'][i][1]] if m), ''.join(' [from above:%s]' % m for m in [T['more'][i][2]] if m)))
    print('frames: %d and set_%d.json, taken from the shared script of the shapes, in %.0f s' % (len(names), S.K, time.time() - t0), flush=True)
    return 0


def rules_again(key, f):
    """the sentences of an option's line after its name, and what the two views add, by the rules typed a second
    time with the limits as plain numbers -> (what is seen, from the side, from above)"""
    top, outside, gaps, bare, at_cut = f['top'], f['outside'], f['gaps'], f['bare'], f['at_cut']
    t2 = None if top is None else '%.2f' % top
    if key == 'circle':
        seen = ['Every point of the circle is its own c, and all of them have to stay. So over each spot the shape is as high as the spot is far from the edge of '
                'the Mandelbrot set: pointed bulbs, %s high at most.' % t2]
    elif key == 'far': seen = ['Pointed bulbs, %s high at most. Like the shape without a reset, but lower.' % t2]
    elif key == 'top': seen = ['The Mandelbrot set pushed straight up, without end (cut off here), as on slide 2.']
    elif key == 'peak': seen = ['Pointed bulbs with sharp creases, about %s high.' % t2]
    elif key == 'side': seen = ['Rounded bulbs, %s high at most. Fuller than with the furthest point.' % t2]
    elif key == 'near': seen = ['A tall block, hollow over the middle of the big bulb. Along the rim it goes on above the picture (cut off here).']
    elif top is not None and outside < 0.01 and gaps < 0.05 and bare < 0.10: seen = ['Whole bodies, %s high at most.' % t2]
    else:
        if top is not None: seen = ['It is %s high at most.' % t2]
        elif at_cut < 0.001: seen = ['Only a thin tip of it goes on above the picture (cut off here).']
        else: seen = ['It goes on above the picture (cut off here).']
        if outside >= 0.01: seen.append('Parts of it stand over places outside the Mandelbrot set.')
        if gaps >= 0.05: seen.append('In places a kept part hangs above a gap.')
        if bare >= 0.10: seen.append('Parts of the Mandelbrot set have nothing above them.')
    if f['wall'] >= 0.25: seen.append('Along the x-axis stands a thin wall, much higher than the shape beside it.')
    if f['same']:
        word = dict(zip(S.OPTIONS, S.ENTRIES))[f['same']]
        seen.append('Here c is the point\'s own spot, so this is the same shape as with %s.' % word)
    side = ''
    if f['wall'] >= 0.25: side += ' This cut runs along the thin wall: beside it the shape is much lower (see it from above).'
    if top is None and f['cut_top'] is not None: side += ' This cut itself is %.2f high at most; elsewhere the shape goes on above the picture.' % f['cut_top']
    if f['bulbs'] > 0: side += ' Above a body of this cut the outline narrows and widens again: a smaller part stands on top of the body.'
    above = ' Colour outside the line: points kept over places outside the Mandelbrot set.' if outside >= 0.01 else ''
    return ' '.join(seen), side, above


def nine_words():
    """slide 9's own words of its lists, read from its slide_common.py (None when that file is not there)"""
    import importlib.util
    path = os.path.join(UP, 's9', 'slide_common.py')
    if not os.path.isfile(path): return None
    spec = importlib.util.spec_from_file_location('slide_nine_common', path); N = importlib.util.module_from_spec(spec); spec.loader.exec_module(N)
    return {'entries': list(N.ENTRIES), 'groups': [tuple(g) for g in N.GROUPS], 'options': tuple(N.OPTIONS), 'views': tuple(N.VIEW_BUTTON),
            'words': (N.LIST_WORD, N.SECOND_WORD, N.NOTHING)}


def check():
    MS, PQ, PS = shapes(); faults = []; notes = []; t0 = time.time()

    def fault(s): faults.append(s); print('  FAILS  ' + s, flush=True)
    def holds(s): print('  holds  ' + s, flush=True)
    def named(i): return 'option %d (%s)' % (i + 1, S.ENTRIES[i])

    T = S.load_set(FRAMES); num = {key: i for i, key in enumerate(S.OPTIONS)}
    # 1. the frames are the shared script's pictures
    bad = 0; pics = {}
    with MS.words():
        for i, key in enumerate(S.OPTIONS):
            for v, view in enumerate(S.VIEWS):
                a = np.asarray(S.open_frame(T['paths'][S.frame_index(i, v)])); b = np.asarray(PQ.picture(S.K, key, view).convert('RGB')); pics[(key, v)] = a
                if a.shape != b.shape or (a != b).any(): bad += 1; fault('%s, view %d: the frame is not the shared script\'s picture' % (named(i), v))
        im, boxes = PQ.twelve(S.K, S.VIEWS[0])
    a = np.asarray(S.open_frame(T['paths'][S.TWELVE])); b = np.asarray(im.convert('RGB'))
    if a.shape != b.shape or (a != b).any(): bad += 1; fault('the frame of all twelve is not the shared script\'s picture')
    if [[int(x) for x in bx] for bx in boxes] != T['boxes']: bad += 1; fault('the boxes of the twelve cells are not the shared script\'s')
    if T['size'] != (960, 600): bad += 1; fault('the frames are %s' % (T['size'],))
    if not bad: holds('the %d frames are the shared script\'s finished pictures of their options\' keys, point for point, 960 x 600; the twelve boxes are its boxes' % S.FRAMES)
    # 2. the facts
    bad = 0
    for i, key in enumerate(S.OPTIONS):
        mine = T['options'][i]; now = facts_of(MS, PQ, PS, key)
        if mine != now: bad += 1; fault('%s: the facts in set_%d.json are not the counted ones now: %r, now %r' % (named(i), S.K, mine, now))
        with MS.words(): nt = PQ.note(S.K, key, 'side')                   # the note is kept under the picture's lettering
        texts = [L['text'] for L in nt['labels'] if isinstance(L, dict)] if nt else None
        want = PQ.TEXT_CUT_OFF if mine['cut_top'] is None else '%s high' % S.two(mine['cut_top'])
        if texts is None or [t for t in texts if t.endswith(' high') or t == PQ.TEXT_CUT_OFF] != [want]:
            bad += 1; fault('%s: the picture from the side is lettered %r, %r expected' % (named(i), texts, want))
        if texts is not None and key != S.WHOLE and MS.TEXT_NO_RESET not in texts: bad += 1; fault('%s: the blue line of the picture from the side is not lettered %r: %r' % (named(i), MS.TEXT_NO_RESET, texts))
    if not bad: holds('the facts of the twelve options are the counted ones; each picture from the side is lettered with the cut\'s height as counted, or "%s", and its blue line with "%s"'
                      % (PQ.TEXT_CUT_OFF, MS.TEXT_NO_RESET))
    # 3. the lines, typed a second time, and their numbers
    bad = 0; count = {'side': 0, 'above': 0}
    for i, key in enumerate(S.OPTIONS):
        f = T['options'][i]; line = T['lines'][i]; a, b = S.line_parts(line); seen, w_side, w_above = rules_again(key, f)
        name = ('The whole circle, never reset:' if key == S.WHOLE else
                'The whole circle, a reset after each iteration; the new point is %s:' % P.WORD[key] if key in S.PICKS else
                'Two points of the circle, a reset after each iteration; they are %s:' % Q.WORD[key])
        if a != name: bad += 1; fault('%s: the option\'s name in its line is %r' % (named(i), a))
        if b != ' ' + seen: bad += 1; fault('%s: the sentences of its line do not follow the rules from the facts: %r, %r expected' % (named(i), b, ' ' + seen))
        nums = re.findall(r'\d+\.\d+', b); want = ['%.2f' % f['top']] if (f['top'] is not None and key != 'top' and key != 'near') else []
        if nums != want: bad += 1; fault('%s: the numbers in the line are %r, %r expected' % (named(i), nums, want))
        side, above = T['more'][i][1], T['more'][i][2]
        if T['more'][i][0] != '': bad += 1; fault('%s: something is added to the line of the shape itself' % named(i))
        if side != w_side or above != w_above: bad += 1; fault('%s: what the side view or the view from above adds does not follow the rules from the facts' % named(i))
        count['side'] += 1 if side else 0; count['above'] += 1 if above else 0
    if not bad: holds('every line: the option\'s name, the sentences by the rules from the facts (typed a second time, the limits as plain numbers), every number the counted one rounded to two places; '
                      '%d lines get an addition from the side, %d from above' % (count['side'], count['above']))
    # 4. what the fixed sentences claim
    F = {f['key']: f for f in T['options']}; w = PS.win(S.K); ins = w['ins']; cut = float(PS.CUT[S.K]); plain = np.minimum(np.where(ins, w['edge'], 0.0), cut)
    claims = [
        ('the whole circle, never reset: its highest place is the known 0.5 (within two grid steps)', F['circle']['top'] is not None and abs(F['circle']['top'] - 0.5) <= 2 * MS.STEP),
        ('the furthest point: "like the shape without a reset, but lower": nowhere higher than that shape (at most %.4f above it), and its volume is %.2f of it'
         % (float((heights(PQ, 'far') - plain).max()), F['far']['volume']), float((heights(PQ, 'far') - plain).max()) <= MS.STEP and F['far']['volume'] < 1.0 and F['far']['top'] is not None),
        ('the old top: "pushed straight up, without end": kept at the cut-off height over %.3f of its spots, and %.4f of the flat shape\'s spots have nothing above them'
         % (F['top']['at_cut'], F['top']['bare']), F['top']['top'] is None and F['top']['at_cut'] >= 0.95 and F['top']['bare'] < 0.01 and F['top']['outside'] == 0.0),
        ('the highest place: it has a highest place (%s)' % F['peak']['top'], F['peak']['top'] is not None),
        ('a point at the side: "fuller than with the furthest point": %.2f against %.2f of the volume of the shape without a reset' % (F['side']['volume'], F['far']['volume']),
         F['side']['top'] is not None and F['side']['volume'] > F['far']['volume']),
        ('the nearest point: "a tall block, hollow over the middle of the big bulb": it goes on above the picture over %.2f of its spots, over the middle it is %.2f high (the cut-off: %.2f)'
         % (F['near']['at_cut'], F['near']['middle'], cut), F['near']['top'] is None and F['near']['at_cut'] >= 0.05 and F['near']['middle'] < 0.5 * cut),
        ('the slide opens on the whole circle with a reset on its furthest point', S.FIRST == 'far' and S.FIRST in S.PICKS and 'furthest' in P.WORD[S.FIRST]),
    ]
    for what, good in claims: (holds if good else fault)(what)
    walls = [key for key in S.OPTIONS if S.wall(F[key])]
    holds('a thin wall along the x-axis by the count: %s; the share for every option: %s' % (', '.join(S.ENTRIES[num[k]] for k in walls) or 'for no option', ', '.join('%s %.2f' % (k, F[k]['wall']) for k in S.OPTIONS)))
    # 5. two options said to give the same shape have the same frames, and are the same rule in mset.py
    bad = 0; pairs_same = [(key, F[key]['same']) for key in S.OPTIONS if F[key]['same']]
    for key, other in pairs_same:
        for v in range(len(S.VIEWS)):
            if (pics[(key, v)] != pics[(other, v)]).any(): bad += 1; fault('%s is said to give the shape of %s, but their frames of view %d differ' % (named(num[key]), named(num[other]), v))
        z = np.array([0.3 - 0.2j, -1.1 + 0.05j]); g = np.array([0.1, 0.3]); c = np.array([0.2 + 0.1j, -0.7 + 0.3j]); h = np.array([0.05, 0.2])
        za, ga = MS.step(key, z, g, c, h); zb, gb = MS.step(other, z, g, c, h)
        if not (np.allclose(za, zb, rtol=0, atol=1e-15) and np.allclose(ga, gb, rtol=0, atol=1e-15)): bad += 1; fault('%s and %s do not move a point alike in mset.py' % (key, other))
    if not bad: holds('the same shape twice: %s' % '; '.join('%s = %s (the same frames in all three views, one rule in mset.py)' % (S.ENTRIES[num[a]], S.ENTRIES[num[b]]) for a, b in pairs_same))
    # 6. the lists are slide 9's
    N = nine_words()
    if N is None: notes.append('slide 9\'s slide_common.py is not there: the lists were not compared with it')
    elif N['entries'] != list(S.ENTRIES) or N['groups'] != [tuple(g) for g in S.GROUPS] or N['options'] != tuple(S.OPTIONS) or N['views'] != tuple(S.VIEW_BUTTON) \
            or N['words'] != (S.LIST_WORD, S.SECOND_WORD, S.NOTHING):
        fault('the lists or the view buttons do not read as on slide 9')
    else: holds('the two lists (their words, their three groups, their twelve entries in their order) and the four view buttons read as on slide 9')
    for n in notes: print('  note   ' + n, flush=True)
    print('the checks by numbers: %s (%d fail, %d notes) in %.0f s' % ('all hold' if not faults else 'NOT all hold', len(faults), len(notes), time.time() - t0), flush=True)
    return 1 if faults else 0


if __name__ == '__main__':
    argv = sys.argv[1:]; procs = PROCS; flags = set(); i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--procs':
            if i + 1 >= len(argv) or not argv[i + 1].isdigit() or int(argv[i + 1]) < 1: raise SystemExit('--procs needs a number, 1 or more')
            procs = int(argv[i + 1]); i += 2; continue
        if a != '--check': raise SystemExit('unknown switch %s (known here: --check, --procs n)' % a)
        flags.add(a); i += 1
    sys.exit(check() if '--check' in flags else make(procs))
