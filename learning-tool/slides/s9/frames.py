# -*- coding: utf-8 -*-
"""frames.py [--check] [--procs n] : the frames of the slide and the facts its lines are chosen by.

    python frames.py            frames\\<k>\\f_000.png ... f_036.png and set_<k>.json for the three fractals
    python frames.py --check    the checks by numbers of what is there (ends with 1 when one fails)

This slide draws no shape itself. Every frame is a finished picture of the shared script of the shapes
(pairshape.py, one folder up), taken as it is, 960 x 600:

    frame 3 * i + v     option i (0..11, in the lists' order) in view v: 0 the shape, 1 from the side, 2 from above
    frame 36            all twelve shapes of the fractal as small pictures, with the boxes of the twelve cells

A frame's number says where the option stands in the lists; which option that is, set_<k>.json says ("keys", and
"key" in each option's facts). Everything is asked of the shared script by the option's key.

The facts of an option and a fractal are that script's facts ('top', 'outside', 'gaps', 'bare', 'at_cut', and of its
'bodies' how many there are and on how many the outline narrows and widens again). For the five options of slide 7
the height in the line is the one slide 7 says: the highest place of the counted shape as pickshape.py gives it. Two
numbers that the rules of the picture from the side need beyond those facts are read from mend\\more_facts.json (one
folder up; made by mend\\more_facts.py, whose head says how each is counted), by fractal and option's key: of the
cut's columns with something kept the share kept at the cut-off height ('cut_share'), and the cut's own highest kept
height ('cut_top'). They are not worked out a second way here.

--procs n: at most n processes at a time (3 unless given: one for each fractal).

The checks (--check): every frame is the shared script's picture of its option's key, point for point; the facts are
the shared script's, those of shapes8\\facts8.json (read by key) and those of mend\\more_facts.json; every chosen
sentence follows its rule from the facts, typed here a second time with the limits as plain numbers; every number in
a line is the counted one rounded to two places, and the height of a cut in a line is the number the picture from the
side is lettered with; the rules of the additions add nothing to the whole circle and the five picks; and the lines
are held against the built pages of slide 7 and slide 8 (read, not changed), option by option through the words of
those pages' own lists: the same option in the same view reads the same there and here.
"""
import os, sys, json, re, time, html, hashlib
import numpy as np
from PIL import Image
import slide_common as S
P, Q = S.P, S.Q                                           # picks.py and pairs.py: the lists' words by key

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
FRAMES = os.path.join(HERE, 'frames')
FACTS8 = os.path.join(UP, 'shapes8', 'facts8.json')
MORE = os.path.join(UP, 'mend', 'more_facts.json')        # the numbers the rules need beyond the shapes' facts
PROCS = 3
# the beginnings of the lines of slide 7's steps 4 and 5 and of slide 8's steps 4, 5 and 6: only to cut them off those
# pages' lines when comparing; and slide 8's wording of the thin wall, which names its own step
SEVEN_5 = '5. Cut through the middle, from left to right, and seen from the side. Filled: kept. The blue line is the shape of slide 6, where nothing is reset.'
EIGHT_4 = '4. The 3D shape with these two points. '
EIGHT_5 = ('5. Cut through the middle, from left to right, and seen from the side. Filled: kept. The blue line is the shape of slide 6, '
           'where the whole circle is followed and nothing is reset.')
EIGHT_6 = '6. Seen from above: the darker, the higher. The thin line is the flat fractal\'s edge.'
EIGHT_WALL = ' The cut runs through a thin wall of the shape: beside it the shape is much lower (step 6 shows it from above).'
_more = {}


def shapes():
    import pairshape as PQ
    import pickshape as PS
    if tuple(PQ.OPTIONS) != tuple(S.OPTIONS): raise SystemExit('the twelve options of the shared script are not this slide\'s: %r' % (PQ.OPTIONS,))
    if tuple(PQ.VIEWS) != tuple(S.VIEWS): raise SystemExit('the three views of the shared script are not this slide\'s: %r' % (PQ.VIEWS,))
    return PQ, PS


def more_facts():
    """mend\\more_facts.json: {fractal's number as text: {option's key: its numbers}}. Stops when the file is not
    there, was made from other shapes' facts than those of now, or with other limits than this slide's."""
    if 'J' not in _more:
        if not os.path.isfile(MORE): raise SystemExit('%s is not there: run python more_facts.py in the folder mend first' % os.path.normpath(MORE))
        with open(MORE, encoding='utf-8') as fh: J = json.load(fh)
        with open(FACTS8, 'rb') as fh: sha = hashlib.sha1(fh.read()).hexdigest()
        if J['made_from']['facts8_sha1'] != sha: raise SystemExit('%s was made from other shapes\' facts than those of now: run python more_facts.py in the folder mend' % os.path.normpath(MORE))
        lim = J['limits']
        if float(lim['r8_cut_share_at_cut_at_least']) != S.WALL_CUT_LEAST or float(lim['r8_at_cut_under']) != S.WALL_SHAPE_UNDER:
            raise SystemExit('the limits of %s are not this slide\'s: %r' % (os.path.normpath(MORE), lim))
        _more['J'] = J['facts']
    return _more['J']


def facts8():
    """shapes8\\facts8.json read by the options' keys: {fractal's number as text: {key: facts}}"""
    with open(FACTS8, encoding='utf-8') as fh: J = json.load(fh)
    keys = list(J['options'])
    if sorted(keys) != sorted(S.OPTIONS): raise SystemExit('%s holds other options than this slide\'s: %r' % (os.path.normpath(FACTS8), keys))
    return {k: {key: J['facts'][k][str(keys.index(key))] for key in keys} for k in J['facts']}


def facts_of(PQ, PS, k, key):
    """the facts the lines of the option `key` and fractal k are chosen by"""
    f = PQ.facts(k, key); m = more_facts()[str(k)][key]
    top = f['top']
    if key in S.PICKS:
        t = PS.top(key, k); top = None if t is None else float(t[0])
    bodies = f['bodies']
    return {'key': key, 'top': None if top is None else float(top), 'outside': float(f['outside']), 'gaps': float(f['gaps']), 'bare': float(f['bare']),
            'at_cut': float(f['at_cut']), 'bodies': len(bodies), 'bulbs': sum(1 for b in bodies if b.get('waist') is not None),
            'cut_share': float(m['cut_share_at_cut']), 'cut_top': None if m['cut_top'] is None else float(m['cut_top'])}


def make_one(k):
    t0 = time.time(); PQ, PS = shapes()
    folder = os.path.join(FRAMES, str(k)); os.makedirs(folder, exist_ok=True); names = []
    for i, key in enumerate(S.OPTIONS):
        for v, view in enumerate(S.VIEWS):
            im = PQ.picture(k, key, view)
            if im.size != (960, 600): raise SystemExit('the picture of option %d, view %d, fractal %d is %s' % (i + 1, v, k, im.size))
            name = 'f_%03d.png' % S.frame_index(i, v); im.save(os.path.join(folder, name)); names.append(name)
    im, boxes = PQ.twelve(k, S.VIEWS[0]); name = 'f_%03d.png' % S.TWELVE; im.save(os.path.join(folder, name)); names.append(name)
    J = {'size': list(im.size), 'frames': names, 'boxes': [[int(v) for v in b] for b in boxes], 'keys': list(S.OPTIONS),
         'options': [facts_of(PQ, PS, k, key) for key in S.OPTIONS], 'from': 'the counted shapes'}
    path = os.path.join(HERE, 'set_%d.json' % k); tmp = path + '.part'
    with open(tmp, 'w', encoding='utf-8') as fh: json.dump(J, fh, indent=1)
    os.replace(tmp, path)
    return k, len(names), time.time() - t0


def make(procs):
    import multiprocessing as mp
    ks = [k for k, name, word in S.FRACTALS]; t0 = time.time()
    more_facts()                                                         # stops here, before anything is made, when the numbers are not there
    if procs > 1:
        with mp.Pool(min(procs, len(ks))) as pool: done = pool.map(make_one, ks)
    else: done = [make_one(k) for k in ks]
    for (k, n, sec), (k_, name, word) in zip(done, S.FRACTALS): print('%-8s %d frames and set_%d.json in %.0f s' % (name, n, k, sec), flush=True)
    for k, name, word in S.FRACTALS:
        T = S.load_set(FRAMES, k)
        print('%s: the twelve lines' % name)
        for i in range(len(S.OPTIONS)):
            print('  %2d  %s%s%s' % (i + 1, T['lines'][i], ''.join(' [from the side:%s]' % m for m in [T['more'][i][1]] if m), ''.join(' [from above:%s]' % m for m in [T['more'][i][2]] if m)))
    print('frames: %d for each of the three fractals, taken from the shared script of the shapes, in %.0f s' % (S.FRAMES, time.time() - t0), flush=True)
    return 0


def page_lines(path, n, list_id, words):
    """the lines of step n of a built page of slide 7 or slide 8, by the option's key: {(key, k): text}. The page
    numbers its list's entries; which option an entry is, is read from the words of the page's own list
    (`words`: {the list's words: key})."""
    with open(path, encoding='utf-8') as fh: text = fh.read()
    text = text[:text.find('<script>')]
    m = re.search(r'<select id="%s"[^>]*>(.*?)</select>' % list_id, text, re.S)
    if not m: raise SystemExit('%s: its list was not found' % path)
    entry = {}
    for value, w in re.findall(r'<option value="(\d+)">(.*?)</option>', m.group(1), re.S):
        w = html.unescape(w)
        if w not in words: raise SystemExit('%s: its list holds the entry %r, which is none of this slide\'s options' % (path, w))
        entry[int(value)] = words[w]
    if sorted(entry.values()) != sorted(words.values()): raise SystemExit('%s: its list does not hold every option once' % path)
    out = {}
    for p, k, body in re.findall(r'<p data-n="%d" data-p="(\d+)" data-k="(\d+)"[^>]*>(.*?)</p>' % n, text, re.S):
        out[(entry[int(p)], int(k))] = html.unescape(re.sub(r'<[^>]+>', '', body))
    return out


def page_line_for_all(path, n):
    """the lines of step n of a built page that are one for every entry and fractal (a step whose line is chosen by
    nothing): a list of them, one text when the page is as expected"""
    with open(path, encoding='utf-8') as fh: text = fh.read()
    text = text[:text.find('<script>')]
    return [html.unescape(re.sub(r'<[^>]+>', '', body)) for body in re.findall(r'<p data-n="%d"(?: class="on")?>(.*?)</p>' % n, text, re.S)]


def rules_again(key, f):
    """the sentences of an option's line after its name, and what the two views add, by the rules typed a second
    time with the limits as plain numbers -> (what is seen or None for the options whose sentence is slide 7's,
    from the side, from above)"""
    top, outside, gaps, bare, at_cut = f['top'], f['outside'], f['gaps'], f['bare'], f['at_cut']
    seen = None
    if key in S.PAIRS:
        if top is not None and outside < 0.01 and gaps < 0.05 and bare < 0.10: seen = ['Whole bodies, %.2f high at most.' % top]
        else:
            if top is not None: seen = ['It is %.2f high at most.' % top]
            elif at_cut < 0.001: seen = ['Only a thin tip of it goes on above the picture (cut off here).']
            else: seen = ['It goes on above the picture (cut off here).']
            if outside >= 0.01: seen.append('Parts of it stand over places outside the flat fractal.')
            if gaps >= 0.05: seen.append('In places a kept part hangs above a gap.')
            if bare >= 0.10: seen.append('Parts of the flat fractal have nothing above them.')
        seen = ' '.join(seen)
    side = ''
    if f['cut_share'] >= 0.25 and at_cut < 0.02: side += ' The cut runs through a thin wall of the shape: beside it the shape is much lower (see it from above).'
    if top is None and f['cut_top'] is not None: side += ' This cut itself is %.2f high at most; elsewhere the shape goes on above the picture.' % f['cut_top']
    if f['bulbs'] > 0: side += ' Above a body of this cut the outline narrows and widens again: a smaller part stands on top of the body.'
    above = ' Colour outside the line: points kept over places outside the flat fractal.' if outside >= 0.01 else ''
    return seen, side, above


def check():
    PQ, PS = shapes(); faults = []; notes = []; t0 = time.time()

    def fault(s): faults.append(s); print('  FAILS  ' + s, flush=True)
    def holds(s): print('  holds  ' + s, flush=True)
    def named(i): return 'option %d (%s)' % (i + 1, S.ENTRIES[i])

    F8 = facts8(); M = more_facts()
    sets = {k: S.load_set(FRAMES, k) for k, name, word in S.FRACTALS}
    # 1. the frames are the shared script's pictures
    bad = 0
    for k, name, word in S.FRACTALS:
        T = sets[k]
        for i, key in enumerate(S.OPTIONS):
            for v, view in enumerate(S.VIEWS):
                a = np.asarray(S.open_frame(T['paths'][S.frame_index(i, v)])); b = np.asarray(PQ.picture(k, key, view).convert('RGB'))
                if a.shape != b.shape or (a != b).any(): bad += 1; fault('%s, %s, view %d: the frame is not the shared script\'s picture' % (name, named(i), v))
        im, boxes = PQ.twelve(k, S.VIEWS[0]); a = np.asarray(S.open_frame(T['paths'][S.TWELVE])); b = np.asarray(im.convert('RGB'))
        if a.shape != b.shape or (a != b).any(): bad += 1; fault('%s: the frame of all twelve is not the shared script\'s picture' % name)
        if [[int(x) for x in bx] for bx in boxes] != T['boxes']: bad += 1; fault('%s: the boxes of the twelve cells are not the shared script\'s' % name)
        if T['size'] != (960, 600): bad += 1; fault('%s: the frames are %s' % (name, T['size']))
    if not bad: holds('the %d frames are the shared script\'s finished pictures of their options\' keys, point for point, 960 x 600; the twelve boxes are its boxes' % (3 * S.FRAMES))
    if sets[0]['boxes'] == sets[1]['boxes'] == sets[3]['boxes']: holds('the boxes of the twelve cells are the same for the three fractals')
    else: fault('the boxes of the twelve cells differ from fractal to fractal (the page holds them once)')
    # 2. the facts
    bad = 0
    for k, name, word in S.FRACTALS:
        for i, key in enumerate(S.OPTIONS):
            mine = sets[k]['options'][i]; now = facts_of(PQ, PS, k, key); kept = F8[str(k)][key]; m = M[str(k)][key]
            if mine != now: bad += 1; fault('%s, %s: the facts in set_%d.json are not the shared script\'s facts now' % (name, named(i), k))
            for a in ('outside', 'gaps', 'bare', 'at_cut'):
                if abs(mine[a] - float(kept[a])) > 1e-9: bad += 1; fault('%s, %s: %s is %r here, %r in facts8.json' % (name, named(i), a, mine[a], kept[a]))
            if len(kept['bodies']) != mine['bodies'] or sum(1 for b in kept['bodies'] if b.get('waist') is not None) != mine['bulbs']:
                bad += 1; fault('%s, %s: the bodies are not those of facts8.json' % (name, named(i)))
            if (mine['top'] is None) != (kept['top'] is None) or (mine['top'] is not None and abs(mine['top'] - float(kept['top'])) > 0.00006):
                bad += 1; fault('%s, %s: the highest place is %r here, %r in facts8.json' % (name, named(i), mine['top'], kept['top']))
            if abs(mine['at_cut'] - float(m['at_cut'])) > 1e-9 or (mine['top'] is None) != bool(m['goes_on']) or mine['cut_share'] != float(m['cut_share_at_cut']) \
                    or mine['cut_top'] != (None if m['cut_top'] is None else float(m['cut_top'])):
                bad += 1; fault('%s, %s: the numbers of the cut are not those of more_facts.json' % (name, named(i)))
            if S.wall(mine) != bool(m['r8']) or S.cut_lower(mine) != bool(m['r7']):
                bad += 1; fault('%s, %s: more_facts.json answers the rules otherwise than this slide (thin wall %r / %r, the cut lower than the shape %r / %r)' % (
                    name, named(i), m['r8'], S.wall(mine), m['r7'], S.cut_lower(mine)))
            # the height of the cut as a line says it is the number the picture from the side is lettered with
            nt = PQ.note(k, key, 'side'); texts = [L['text'] for L in nt['labels'] if isinstance(L, dict)] if nt else None
            want = PQ.TEXT_CUT_OFF if mine['cut_top'] is None else '%s high' % S.two(mine['cut_top'])
            if texts is None or [t for t in texts if t.endswith(' high') or t == PQ.TEXT_CUT_OFF] != [want]:
                bad += 1; fault('%s, %s: the picture from the side is lettered %r, %r expected' % (name, named(i), texts, want))
    if not bad: holds('the facts of the 36 pairs of option and fractal are the shared script\'s, those of facts8.json (read by key) and those of more_facts.json; '
                      'for the options of slide 7 the highest place is pickshape\'s, the same to four places; each picture from the side is lettered with the cut\'s height as counted, or "cut off here"')
    # 3. the chosen sentences, typed a second time, and the numbers
    bad = 0; added = []; count = {'side': 0, 'above': 0}
    for k, name, word in S.FRACTALS:
        T = sets[k]
        for i, key in enumerate(S.OPTIONS):
            f = T['options'][i]; line = T['lines'][i]; a, b = S.line_parts(line); nums = re.findall(r'\d+\.\d+', line)
            if f['key'] != key: bad += 1; fault('%s, %s: its facts are those of %r' % (name, named(i), f['key']))
            seen, w_side, w_above = rules_again(key, f)
            want = [] if f['top'] is None or '%(top)s' not in (S.LINE_CIRCLE if key == S.WHOLE else S.LINE_4.get(key, '%(top)s')) else ['%.2f' % f['top']]
            if nums != want: bad += 1; fault('%s, %s: the numbers in the line are %r, %r expected' % (name, named(i), nums, want))
            if key == S.WHOLE:
                if a != 'The whole circle, never reset:' or abs(f['top'] - PQ.facts(k, S.WHOLE)['top']) > 1e-9: bad += 1; fault('%s, %s: its line' % (name, named(i)))
            elif key in S.PICKS:
                if a != 'The whole circle, a reset after each iteration; the new point is %s:' % P.WORD[key]: bad += 1; fault('%s, %s: the option\'s name in its line' % (name, named(i)))
                tail = b[1:]; src = S.LINE_4[key][len(S.PICK_LEAD):]
                if '%(top)s' in src: src = src % {'top': '%.2f' % f['top']}
                if tail[0] != src[0].upper() or tail[1:] != src[1:] or not b.startswith(' '): bad += 1; fault('%s, %s: what is seen is not slide 7\'s line' % (name, named(i)))
            else:
                if a != 'Two points of the circle, a reset after each iteration; they are %s:' % Q.WORD[key]: bad += 1; fault('%s, %s: the option\'s name in its line' % (name, named(i)))
                if b != ' ' + seen: bad += 1; fault('%s, %s: the sentences of its line do not follow the rules from the facts: %r, %r expected' % (name, named(i), b, ' ' + seen))
            side, above = T['more'][i][1], T['more'][i][2]
            if T['more'][i][0] != '': bad += 1; fault('%s, %s: something is added to the line of the shape itself' % (name, named(i)))
            if side != w_side or above != w_above: bad += 1; fault('%s, %s: what the side view or the view from above adds does not follow the rules from the facts' % (name, named(i)))
            if '%(cut)s' in S.LINE_5_CUT and S.cut_lower(f) and re.findall(r'\d+\.\d+', side) != ['%.2f' % f['cut_top']]: bad += 1; fault('%s, %s: the height of the cut in the line' % (name, named(i)))
            count['side'] += 1 if side else 0; count['above'] += 1 if above else 0
            if key not in S.PAIRS:
                if side or above: added.append('%s, %s' % (name, named(i)))
                # what the rules for the shapes of two points would say of this shape where slide 7's sentence is silent
                if f['outside'] >= 0.01: notes.append('%s, %s: %.3f of its spots stand outside the flat fractal; its sentence is slide 7\'s and has no word for it' % (name, named(i), f['outside']))
                if f['top'] is None and f['at_cut'] < 0.001: notes.append('%s, %s: it goes on above the picture over %.6f of its spots only; its sentence is slide 7\'s and has no word for it' % (name, named(i), f['at_cut']))
                if f['gaps'] >= 0.05: notes.append('%s, %s: over %.3f of its spots a kept part hangs above a gap (the lines of two points say so from 0.05); its sentence is slide 7\'s and has no word for it' % (name, named(i), f['gaps']))
    if not bad: holds('every line: the option\'s name, the sentences chosen by the rules from the facts (typed a second time, the limits as plain numbers), every number the counted one rounded to two places; '
                      '%d lines get an addition from the side, %d from above' % (count['side'], count['above']))
    if not added: holds('the whole circle and the five picks: the rules of the additions for "From the side" and "From above", the same for all twelve options, add nothing to any of them for any fractal')
    else: notes.append('the rules of the additions add something to an option of the whole circle: %s' % '; '.join(added))
    # 4. against the built pages of slide 7 and slide 8, option by option through those pages' own lists
    p7 = os.path.join(UP, 's7', 'the-reset-slide.html'); p8 = os.path.join(UP, 's8', 'two-points-slide.html')
    if os.path.isfile(p7):
        words = {P.WORD[key]: key for key in S.PICKS}; L4 = page_lines(p7, 4, 'pick', words); L5 = page_line_for_all(p7, 5); off = []
        # slide 7's picture from the side has one line for every pick and fractal: nothing is added to it for any of them
        if L5 != [SEVEN_5]: off.append('the line of step 5 is not the one line for every pick known here: %r' % (L5,))
        for k, name, word in S.FRACTALS:
            for key in S.PICKS:
                i = S.OPTIONS.index(key); t = L4.get((key, k), ''); seen = t[len(S.PICK_LEAD):] if t.startswith(S.PICK_LEAD) else None
                if seen is None or S.line_parts(sets[k]['lines'][i])[1] != ' ' + seen[0].upper() + seen[1:]: off.append('%s %s (the shape)' % (name, named(i)))
                if sets[k]['more'][i][1] != '': off.append('%s %s (from the side: something is added here, nothing on slide 7)' % (name, named(i)))
        if off: fault('differs from the lines of steps 4 and 5 on slide 7\'s page: %s' % ', '.join(off))
        else: holds('the 15 lines of the options of slide 7 say what the lines of step 4 on slide 7\'s built page say, letter for letter and number for number '
                    '(each option found on that page by its list\'s words); from the side nothing is added to them here, and that page\'s step 5 has one line for every pick, with nothing added')
    else: notes.append('slide 7\'s page is not there: its lines were not compared')
    if os.path.isfile(p8):
        words = {Q.WORD[key]: key for key in S.PAIRS}; L4, L5, L6 = (page_lines(p8, n, 'pair', words) for n in (4, 5, 6)); off = []
        for k, name, word in S.FRACTALS:
            for key in S.PAIRS:
                i = S.OPTIONS.index(key); T = sets[k]
                if L4.get((key, k)) != EIGHT_4 + S.line_parts(T['lines'][i])[1][1:]: off.append('%s %s (the shape)' % (name, named(i)))
                if L5.get((key, k)) != EIGHT_5 + T['more'][i][1].replace(S.LINE_5_WALL, EIGHT_WALL): off.append('%s %s (from the side)' % (name, named(i)))
                if L6.get((key, k)) != EIGHT_6 + T['more'][i][2]: off.append('%s %s (from above)' % (name, named(i)))
        if off: fault('differs from the lines of steps 4, 5, 6 on slide 8\'s page as it stands now: %s' % ', '.join(off))
        else: holds('the 18 lines of the options of slide 8, and what the side view and the view from above add, say what the lines of steps 4, 5 and 6 on slide 8\'s built page say '
                    '(each option found on that page by its list\'s words; the thin wall\'s sentence names "step 6" there and says "see it from above" here)')
    else: notes.append('slide 8\'s page is not there: its lines were not compared')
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
