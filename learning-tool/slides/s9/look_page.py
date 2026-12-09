# -*- coding: utf-8 -*-
"""look_page.py [width height] : one look at the built page every-option-slide.html in a headless browser.

Opens the page of this folder (and no other address) with the project's own helper for a headless browser, which is
read and not changed (no bytecode is written beside it). At 1100 x 1000 and at 380 x 800 (or at the one size given)
it does what a reader would do: presses every view button, sets entries of the first list and of the second (the
list's value is set and the list is told of the change), clicks on a cell of "All twelve", presses the fractal
buttons and Play, changes things while it plays, and lets one play run to its end. On the way it reads which line
or lines show, which buttons are pressed, what the lists show and what the picture shows, compares the lines with
the ones slide_common.py gives, measures whether anything reaches beyond the screen's width, and photographs the
whole page (as many shots as the page is high, put together). Prints what it saw and the problems the browser
logged; the photographs go to looks\\page_<width>_<what>.png, the print to looks\\page_look_<width>.txt.

An option is always chosen by its key: the list's value for it is the key's place in slide_common.OPTIONS, and the
page's own list is read first to see that the entry at that place carries that option's words. What is looked at:

  the lists      both hold the three groups; the middle group reads the furthest point, the old top, the highest
                 place, a point at the side, the nearest point
  every state    each of the three fractals x each of the twelve options x each of the three views of a shape: the
                 line that shows is that option's line for that fractal and view, and the picture read back from the
                 page is the frame of that option's key (no other option's frame of that view is nearer to it); and
                 "All twelve" for each fractal and option: the one line of all twelve
  the room       for each fractal and option the view buttons and Play stand at the same place in all four views,
                 and with a second option chosen too: a press on a view button moves no button (how many places
                 they take over all states is printed)
"""
import os, sys, io, time, json, base64
import numpy as np
from PIL import Image
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'tools'))
import shot
import slide_common as S

PAGE = os.path.join(HERE, S.NAME + '-slide.html')
LOOKS = os.path.join(HERE, 'looks')
MIDDLE = ('far', 'top', 'peak', 'side', 'near')      # the order asked of the middle group: the furthest point first
NEAR = 2.5                                           # a picture on the page is its frame when it is no further off than this of 255 on average (the frames inside the page are WebP)
NEAR_ALL = 4.5                                       # the same for all twelve, where the page draws its frames round the chosen cells

STATE = """
var A = document.querySelectorAll('#lines p.on'), B = document.querySelectorAll('#lines2 p.on'), L2 = document.getElementById('lines2'),
    vb = document.querySelectorAll('#views button[aria-pressed="true"]'), fb = document.querySelectorAll('#fractals button[aria-pressed="true"]'),
    c = document.getElementById('pic'), sum = 0, d, i;
function told(p) { return p ? { k: p.getAttribute('data-k'), o: p.getAttribute('data-o'), all: p.getAttribute('data-all'), text: p.innerText } : null; }
function top(el) { return Math.round((el.getBoundingClientRect().top + window.scrollY) * 100) / 100; }
function tops(sel) { var e = document.querySelectorAll(sel), out = [], j; for (j = 0; j < e.length; j++) { out.push([Math.round(e[j].getBoundingClientRect().left * 100) / 100, top(e[j])]); } return out; }
try { d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (i = 0; i < d.length; i += 397) { sum = (sum * 31 + d[i]) % 1000000007; } } catch (e) { sum = -1; }
return JSON.stringify({ a: A.length, b: B.length, first: told(A[0]), second: told(B[0]), two: getComputedStyle(L2).display !== 'none',
  view: vb.length === 1 ? vb[0].getAttribute('data-v') : '?' + vb.length, fractal: fb.length === 1 ? fb[0].getAttribute('data-k') : '?' + fb.length,
  list: document.getElementById('option').value, list2: document.getElementById('second').value, picture: sum, cells: c.className,
  buttons: tops('#views button'), lines_high: Math.round(document.getElementById('lines').getBoundingClientRect().height * 100) / 100,
  lines2_high: Math.round(L2.getBoundingClientRect().height * 100) / 100, page_high: document.documentElement.scrollHeight });
"""
FITS = """
var w = document.documentElement.clientWidth, worst = 0, what = '', els = document.querySelectorAll('h1, p.under, button, select, label, canvas, .picture, .lines p.on, main'), i, b;
for (i = 0; i < els.length; i++) { b = els[i].getBoundingClientRect(); if (b.width > 0 && b.right > worst) { worst = b.right; what = els[i].tagName + ' ' + (els[i].innerText || '').slice(0, 30); }
  if (b.width > 0 && b.left < 0) { worst = 99999; what = 'left of the screen: ' + els[i].tagName; } }
function box(id) { var r = document.getElementById(id).getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top + window.scrollY), Math.round(r.width), Math.round(r.height)]; }
return JSON.stringify({ screen: w, page: document.documentElement.scrollWidth, furthest_right: Math.round(worst), by: what, first_list: box('option'), second_list: box('second'),
  picture: box('pic'), page_high: document.documentElement.scrollHeight });
"""
LISTS = """
function read(id) { var s = document.getElementById(id), out = [], i, j, g, o;
  for (i = 0; i < s.children.length; i++) { g = s.children[i];
    if (g.tagName === 'OPTGROUP') { o = []; for (j = 0; j < g.children.length; j++) { o.push([g.children[j].value, g.children[j].textContent]); } out.push([g.label, o]); }
    else { out.push(['', [[g.value, g.textContent]]]); } }
  return out; }
return JSON.stringify({ first: read('option'), second: read('second') });
"""


def look(size, say):
    w, h = size; t0 = time.time(); seen = []; ok = []
    sets = {str(k): S.load_set(S.DEFAULT_FRAMES, k) for k, name, word in S.FRACTALS}
    names = {str(k): name for k, name, word in S.FRACTALS}
    num = {key: i for i, key in enumerate(S.OPTIONS)}                  # the list's value for an option: its key's place in the lists
    words = dict(zip(S.OPTIONS, S.ENTRIES))
    frames = {}

    def frame(k, f):
        if (k, f) not in frames: frames[(k, f)] = np.asarray(S.open_frame(sets[k]['paths'][f])).astype(np.int16)
        return frames[(k, f)]

    def line_of(k, key, v): return sets[k]['lines'][num[key]] + (sets[k]['more'][num[key]][v] if v < len(S.VIEWS) else '')

    def state(page): return json.loads(page.js(STATE))

    def canvas(page):
        """the picture on the page, read back point for point"""
        url = page.js("return document.getElementById('pic').toDataURL('image/png');")
        with Image.open(io.BytesIO(base64.b64decode(url.split(',', 1)[1]))) as im: return np.asarray(im.convert('RGB')).astype(np.int16)

    def off(a, b): return float(np.abs(a - b).mean()) if a.shape == b.shape else 999.0

    def photo(page, what):
        """the whole page: as many shots as the page is high, put together"""
        path = os.path.join(LOOKS, 'page_%d_%s.png' % (w, what)); tmp = path + '.part.png'
        m = json.loads(page.js("return JSON.stringify({h: document.documentElement.scrollHeight, v: window.innerHeight});")); H, V = int(m['h']), int(m['v']); parts = []; y = 0
        while True:
            y = min(y, max(0, H - V)); page.js("window.scrollTo(0, %d); return 1;" % y); time.sleep(0.12)
            page.shot(tmp)
            with Image.open(tmp) as im: parts.append((y, im.convert('RGB')))
            if y + V >= H: break
            y += V
        whole = Image.new('RGB', (parts[0][1].size[0], max(H, V)), 'white')
        for y, im in parts: whole.paste(im, (0, y))
        whole.save(path); os.remove(tmp); page.js("window.scrollTo(0, 0); return 1;")

    def told(page, what, wait=0.0, shot_as=None, quiet=False):
        if wait: time.sleep(wait)
        s = state(page); seen.append(s); f = s['first'] or {}
        if not quiet:
            say('  %-64s %s; view %s; first list %s, second list %r; line: %s%s; picture %s' % (
                what + ':', names.get(s['fractal'], s['fractal']), s['view'], s['list'], s['list2'],
                ('all twelve' if f.get('all') else 'entry %s of fractal %s' % (f.get('o'), f.get('k'))) if s['a'] == 1 else 'NOT ONE (%d)' % s['a'],
                (' + entry %s' % (s['second'] or {}).get('o')) if s['two'] and s['b'] else '', s['picture']))
        if shot_as: photo(page, shot_as)
        return s

    def right(s, k, key, key2, v):
        """the page shows fractal k, the option `key`, the second option `key2` (None: none) in view v, with the lines slide_common gives"""
        if not (s['fractal'] == k and s['view'] == str(v) and s['list'] == str(num[key]) and s['list2'] == ('' if key2 is None else str(num[key2])) and s['a'] == 1): return False
        if v == len(S.VIEWS):
            # all twelve: the one line; with a second option its line's place stays on the page, empty
            return bool(s['first']['all']) and s['first']['text'] == S.LINE_TWELVE and s['b'] == 0 and s['two'] == (key2 is not None) and s['cells'] == 'cells'
        if s['first']['k'] != k or s['first']['o'] != str(num[key]) or s['first']['text'] != line_of(k, key, v) or s['cells'] != '': return False
        if key2 is None: return not s['two']
        return s['two'] and s['b'] == 1 and s['second']['o'] == str(num[key2]) and s['second']['text'] == line_of(k, key2, v)

    def choose(page, which, key):
        value = '' if key is None else str(num[key])
        page.js("var s = document.getElementById(%s); s.value = %s; s.dispatchEvent(new Event('change', {bubbles: true})); return 1;" % (json.dumps(which), json.dumps(value)))
    def press(page, sel): page.js("document.querySelector(%s).click(); return 1;" % json.dumps(sel))
    def view(page, v): press(page, '#views button[data-v="%d"]' % v)
    def cell(page, key):
        """a click in the middle of the option's cell of the picture, as a finger or a mouse gives it"""
        b = sets['0']['boxes'][num[key]]; cx, cy = (b[0] + b[2]) / 2.0, (b[1] + b[3]) / 2.0
        page.js("var c = document.getElementById('pic'), r = c.getBoundingClientRect(); c.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true, view: window, "
                "clientX: r.left + %r * r.width / c.width, clientY: r.top + %r * r.height / c.height})); return 1;" % (cx, cy))

    def settled(page, k, f, near):
        """waits until the picture has gone over, then -> (the picture read back, how far it is from frame f of fractal k)"""
        pic = None; d = 999.0
        for _ in range(6):
            time.sleep(0.42); pic = canvas(page); d = off(pic, frame(k, f))
            if d <= near: break
        return pic, d

    say('the page at %d x %d' % (w, h))
    with shot.open_page(shot.file_url(os.path.abspath(PAGE)), size=(w, h), theme='light') as page:
        page.wait("document.readyState === 'complete'", timeout=60)
        fit = json.loads(page.js(FITS)); say('  ' + json.dumps(fit))
        began = page.wait("(function () { var c = document.getElementById('pic'), d = c.getContext('2d').getImageData(c.width >> 1, c.height >> 1, 1, 1).data; return d[3] > 0; }())", timeout=60)
        say('  the first picture is drawn %.1f s after the page was opened%s' % (time.time() - t0, '' if began else ' (NOT SEEN within 60 s)'))
        a = told(page, 'the page as it opens', 0.4, '01_open')
        b = told(page, '3.5 s later (it must not play by itself)', 3.5)
        ok.append(('it opens with the first option, "The shape", no second option, the first option\'s line', right(a, '0', S.WHOLE, None, 0)))
        ok.append(('it does not play by itself after opening', right(b, '0', S.WHOLE, None, 0) and b['picture'] == a['picture']))

        # the lists: their groups and entries as the page holds them; each option is at the place of its key
        L = json.loads(page.js(LISTS)); want = []; i = 0
        for group, n in S.GROUPS:
            want.append([group, [[str(j), S.ENTRIES[j]] for j in range(i, i + n)]]); i += n
        middle = [t for v_, t in L['first'][1][1]] if len(L['first']) == 3 else []
        say('  the first list\'s middle group reads: %s' % ' | '.join(middle))
        ok.append(('both lists hold the three groups and the twelve entries, each entry at the place of its option\'s key (the second list with "%s" first)' % S.NOTHING,
                   L['first'] == want and L['second'] == [['', [['', S.NOTHING]]]] + want))
        ok.append(('the middle group reads: the furthest point, the old top, the highest place, a point at the side, the nearest point',
                   middle == [S.P.WORD[key] for key in MIDDLE] and [words[key] for key in S.PICKS] == middle))

        # every fractal x every option x every view: its own line, its own picture, and the buttons where they were
        spots = {}; worst = [0.0, 0.0]; same = set(); bad_line = []; bad_pic = []; n_states = 0      # worst: one shape, all twelve
        for k, name, word in S.FRACTALS:
            k = str(k); press(page, '#fractals button[data-k="%s"]' % k); time.sleep(0.9)
            for v in range(len(S.VIEWS) + 1):
                view(page, v); time.sleep(0.3); row = []
                for key in S.OPTIONS:
                    choose(page, 'option', key); n_states += 1
                    if v < len(S.VIEWS):
                        pic, d = settled(page, k, S.frame_index(num[key], v), NEAR)
                        others = {key2: off(pic, frame(k, S.frame_index(num[key2], v))) for key2 in S.OPTIONS if key2 != key}
                        nearer = [key2 for key2, d2 in others.items() if d2 < d - 1e-9]
                        same |= {(name, S.VIEW_BUTTON[v], tuple(sorted((key, key2), key=lambda q: num[q]))) for key2, d2 in others.items() if abs(d2 - d) <= 1e-9}
                        if d > NEAR or nearer: bad_pic.append('%s, %s, %s (%.2f off%s)' % (name, S.VIEW_BUTTON[v], words[key], d, '; nearer: ' + ', '.join(words[q] for q in nearer) if nearer else ''))
                    else:
                        pic, d = settled(page, k, S.TWELVE, NEAR_ALL)
                        if d > NEAR_ALL: bad_pic.append('%s, %s, %s (%.2f off)' % (name, S.VIEW_BUTTON[v], words[key], d))
                    j = 0 if v < len(S.VIEWS) else 1; worst[j] = max(worst[j], d); s = told(page, '', quiet=True); row.append(s)
                    if not right(s, k, key, None, v): bad_line.append('%s, %s, %s' % (name, S.VIEW_BUTTON[v], words[key]))
                    spots.setdefault((name, key), []).append(json.dumps(s['buttons']))
                say('  %-9s %-14s the twelve entries: %d show their own line; the view buttons stand at %s; the lines\' place is %s high, the page %s' % (
                    name, S.VIEW_BUTTON[v] + ':', sum(1 for s, key in zip(row, S.OPTIONS) if right(s, k, key, None, v)),
                    sorted({s['buttons'][0][1] for s in row}), sorted({s['lines_high'] for s in row}), sorted({s['page_high'] for s in row})))
                if (k, v) in (('0', 1), ('1', 2), ('3', 1)): photo(page, 'every_%s_%s' % (word, S.VIEW_BUTTON[v].lower().replace(' ', '_')))
        ok.append(('every fractal x every option x "The shape" / "From the side" / "From above" (%d states) and "All twelve" (%d): the line that shows is the option\'s own for that fractal and view%s' % (
            3 * len(S.OPTIONS) * len(S.VIEWS), 3 * len(S.OPTIONS), ' (not: %s)' % '; '.join(bad_line[:4]) if bad_line else ''), not bad_line and n_states == 3 * len(S.OPTIONS) * (len(S.VIEWS) + 1)))
        ok.append(('in each of those states the picture read back from the page is the frame of that option\'s key and view (furthest off %.2f of 255, the limit is %.1f; no other option\'s frame is nearer); '
                   'in "All twelve" it is the frame of all twelve with the page\'s frame round the chosen cell (furthest off %.2f, the limit is %.1f)%s' % (
                       worst[0], NEAR, worst[1], NEAR_ALL, ' (not: %s)' % '; '.join(bad_pic[:4]) if bad_pic else ''), not bad_pic))
        if same: say('  pictures that are one and the same frame for two options (as counted): %s' % '; '.join('%s, %s: %s = %s' % (a_, b_, words[c_[0]], words[c_[1]]) for a_, b_, c_ in sorted(same)))
        moved = ['%s, %s' % (name_, words[key]) for (name_, key), places in spots.items() if len(set(places)) != 1 or len(places) != len(S.VIEWS) + 1]
        everywhere = sorted({p_ for places in spots.values() for p_ in places})
        say('  the view buttons and Play over all %d states: %d place%s on the page (the first button\'s left and top: %s)' % (
            n_states, len(everywhere), '' if len(everywhere) == 1 else 's', '; '.join(str(json.loads(p_)[0]) for p_ in everywhere)))
        ok.append(('the room under the picture: for each of the %d pairs of fractal and option the view buttons and Play stand at the same place in all four views (a press on a view button moves no button)%s' % (
            len(spots), ' -- they move for: %s' % '; '.join(moved[:6]) if moved else ''), not moved and len(spots) == 3 * len(S.OPTIONS)))

        # every view, with the first of the options of two points
        press(page, '#fractals button[data-k="0"]'); time.sleep(0.9)
        choose(page, 'option', 'sides'); p = []
        for v, what in ((0, '02_first_pair_shape'), (1, '03_first_pair_side'), (2, '04_first_pair_above'), (3, '05_first_pair_all_twelve')):
            view(page, v); s = told(page, 'the first pair, view button %d' % v, 0.7, what); p.append(s)
            ok.append(('the first pair in view %d: its own line%s' % (v, ' (with what this view adds)' if 0 < v < 3 and sets['0']['more'][num['sides']][v] else ''), right(s, '0', 'sides', None, v)))
        ok.append(('the four views of the first pair are four different pictures', len({s['picture'] for s in p}) == 4))
        view(page, 0); pics = {}; bad = []
        for key in S.OPTIONS:
            choose(page, 'option', key); s = told(page, 'the first list set to "%s"' % words[key], 0.45); pics[key] = s['picture']
            if not right(s, '0', key, None, 0): bad.append(words[key])
        ok.append(('every entry of the first list, in "The shape": its line and its own picture%s' % (' (not: %s)' % bad if bad else ''), not bad and len(set(pics.values())) == len(S.OPTIONS)))
        # the second list: two shapes side by side; the buttons keep their place through the four views
        choose(page, 'option', 'sides'); choose(page, 'second', 'side'); two_spots = set()
        for v, what in ((0, '06_two_shape'), (1, '07_two_side'), (2, '08_two_above')):
            view(page, v); s = told(page, 'the first pair and "a point at the side" side by side, view button %d' % v, 0.7, what); two_spots.add(json.dumps(s['buttons']))
            ok.append(('two options side by side in view %d: both lines, the first list\'s first' % v, right(s, '0', 'sides', 'side', v) and s['picture'] not in (p[v]['picture'],)))
        view(page, 3); s = told(page, 'all twelve with a second option chosen', 0.7, '09_two_all_twelve'); two_spots.add(json.dumps(s['buttons']))
        ok.append(('all twelve with a second option: one line (of all twelve), the second line\'s place kept empty, another picture than without the second', right(s, '0', 'sides', 'side', 3) and s['picture'] != p[3]['picture']))
        for k_, key_a, key_b in (('1', 'ends', 'sides0'), ('3', 'along', 'peak')):
            press(page, '#fractals button[data-k="%s"]' % k_); choose(page, 'option', key_a); choose(page, 'second', key_b); time.sleep(0.9); mine = set(); good = True
            for v in range(len(S.VIEWS) + 1):
                view(page, v); s = told(page, '%s: "%s" beside "%s", view button %d' % (names[k_], words[key_a], words[key_b], v), 0.6); mine.add(json.dumps(s['buttons'])); good = good and right(s, k_, key_a, key_b, v)
            ok.append(('%s, two options side by side through the four views: both lines each time, and the view buttons stay where they are' % names[k_], good and len(mine) == 1)); two_spots |= mine
        ok.append(('with a second option chosen the view buttons and Play stand at one place in every view and for every fractal tried (%d place%s)' % (len(two_spots), '' if len(two_spots) == 1 else 's'), len(two_spots) == 1))
        press(page, '#fractals button[data-k="0"]'); choose(page, 'option', 'sides'); choose(page, 'second', 'side'); view(page, 3); time.sleep(0.9)
        cell(page, 'cross'); s = told(page, 'a click on the cell of "%s" in all twelve' % words['cross'], 0.7, '10_clicked_cell')
        ok.append(('a click on a cell of all twelve chooses that option and shows it in "The shape" (the second option stays beside it)', right(s, '0', 'cross', 'side', 0)))
        cell(page, 'top'); s2 = told(page, 'a click on the picture in "The shape"', 0.6)
        ok.append(('a click on the picture outside "All twelve" does nothing', s2 == s))
        choose(page, 'second', None); s = told(page, 'the second list set back to its first entry', 0.6)
        ok.append(('the second list at its first entry: one shape again, full size, one line', right(s, '0', 'cross', None, 0) and s['picture'] == pics['cross']))
        # the fractal buttons keep the option and the view
        view(page, 1); press(page, '#fractals button[data-k="1"]'); s = told(page, 'view button 1, then the second fractal button', 1.6, '11_rabbit_cross_side')
        ok.append(('a fractal button keeps the option and the view (its own line with its own numbers)', right(s, '1', 'cross', None, 1)))
        choose(page, 'second', S.WHOLE); press(page, '#fractals button[data-k="3"]'); s = told(page, 'a second option, then the third fractal button', 1.6, '12_twisted_two_side')
        ok.append(('a fractal button keeps the second option too', right(s, '3', 'cross', S.WHOLE, 1)))
        choose(page, 'second', None); view(page, 0); time.sleep(0.5)
        # Play
        order = list(S.OPTIONS)
        press(page, '#play'); T0 = time.time()
        def until(t): time.sleep(max(0.0, T0 + t - time.time()))
        until(1.0); q0 = told(page, 'Play in "The shape", 1.0 s later')
        until(3.5); q1 = told(page, '3.5 s after Play', 0.0, '13_play_second_option')
        until(6.0); q2 = told(page, '6.0 s after Play')
        ok.append(('Play begins with the first option and goes on to the next every 2.5 s, the first list moving along (the furthest point second)',
                   right(q0, '3', order[0], None, 0) and right(q1, '3', order[1], None, 0) and right(q2, '3', order[2], None, 0) and order[1] == 'far'))
        view(page, 3); s = told(page, 'the view button of all twelve while it plays', 0.6); s2 = told(page, '3.2 s later (it must stay)', 3.2)
        ok.append(('a view button while it plays: the play stops at the option shown, the view changes', right(s, '3', order[2], None, 3) and s2 == s))
        press(page, '#play'); T0 = time.time()
        until(1.0); q0 = told(page, 'Play in "All twelve", 1.0 s later')
        until(3.5); q1 = told(page, '3.5 s after Play', 0.0, '14_play_all_twelve')
        ok.append(('Play in "All twelve": the frame moves from cell to cell (the picture changes, the line stays)', right(q0, '3', order[0], None, 3) and right(q1, '3', order[1], None, 3) and q0['picture'] != q1['picture']))
        choose(page, 'option', 'sides0'); s = told(page, 'the first list set to "%s" while it plays' % words['sides0'], 0.6); s2 = told(page, '3.2 s later (it must stay)', 3.2)
        ok.append(('the first list changed while it plays: the play stops there', right(s, '3', 'sides0', None, 3) and s2 == s))
        press(page, '#fractals button[data-k="0"]'); view(page, 2); choose(page, 'second', 'near'); time.sleep(0.6)
        press(page, '#play'); T0 = time.time()
        until(1.0); q0 = told(page, 'Play in "From above" with a second option, 1.0 s later')
        until(8.5); q3 = told(page, '8.5 s after Play', 0.0, '15_play_two_above')
        ok.append(('Play with a second option: the first list\'s shape changes, the second stays beside it', right(q0, '0', order[0], 'near', 2) and right(q3, '0', order[3], 'near', 2)))
        until(2.5 * 11 + 1.0); e1 = told(page, 'one second after the last option has come', 0.0, '16_play_end')
        e2 = told(page, '3.5 s later still (it must stay on the last)', 3.5)
        ok.append(('the play ends on the last option and stays there', right(e1, '0', order[-1], 'near', 2) and e2 == e1))
        fit2 = json.loads(page.js(FITS)); say('  ' + json.dumps(fit2))
        problems = list(page.problems)
    ok.append(('exactly one line shows for the first list every time', all(s['a'] == 1 for s in seen)))
    ok.append(('nothing reaches beyond the screen\'s width (%d): the page is %d wide, the furthest thing ends at %d' % (fit['screen'], max(fit['page'], fit2['page']), max(fit['furthest_right'], fit2['furthest_right'])),
               fit['page'] <= fit['screen'] and fit['furthest_right'] <= fit['screen'] and fit2['page'] <= fit2['screen'] and fit2['furthest_right'] <= fit2['screen']))
    ok.append(('the browser logged no problem', not problems))
    for what, good in ok: say('  %s  %s' % ('holds' if good else 'FAILS', what))
    for p_ in problems: say('  PROBLEM: %s' % p_)
    say('  %d hold, %d fail; took %.0f s' % (sum(1 for _, g_ in ok if g_), sum(1 for _, g_ in ok if not g_), time.time() - t0))
    return all(g_ for _, g_ in ok)


if __name__ == '__main__':
    os.makedirs(LOOKS, exist_ok=True)
    sizes = [(int(sys.argv[1]), int(sys.argv[2]))] if len(sys.argv) >= 3 else [(1100, 1000), (380, 800)]
    good = True
    for size in sizes:
        lines = []
        def say(s):
            print(s, flush=True); lines.append(s)
        good = look(size, say) and good
        with open(os.path.join(LOOKS, 'page_look_%d.txt' % size[0]), 'w', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
    sys.exit(0 if good else 1)
