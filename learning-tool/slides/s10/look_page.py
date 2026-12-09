# -*- coding: utf-8 -*-
"""look_page.py [width height] : one look at the built page its-own-c-slide.html in a headless browser.

Opens the page of this folder (and no other address) with the project's own helper for a headless browser, which is
read and not changed (no bytecode is written beside it). At 1100 x 1000 and at 380 x 800 (or at the one size given)
it does what a reader would do: sets every entry of the first list in every view, sets a second entry beside it,
clicks on a cell of "All twelve". On the way it reads which line or lines show, which button is pressed, what the
lists show and what the picture shows, compares the lines with the ones slide_common.py gives, measures whether
anything reaches beyond the screen's width, and photographs the whole page. Prints what it saw and the problems
the browser logged; the photographs go to looks\\page_<width>_<what>.png, the print to looks\\page_look_<width>.txt.

An option is always chosen by its key: the list's value for it is the key's place in slide_common.OPTIONS, and the
page's own list is read first to see that the entry at that place carries that option's words. What is looked at:

  as it opens    the first list shows the whole circle with a reset on its furthest point (slide_common.FIRST), its
                 line shows and its shape is the picture; a few seconds later nothing has changed (nothing plays)
  the lists      both hold the three groups and the twelve entries (the second with the entry for none first)
  every state    each of the twelve options x each of the three views of a shape: the line that shows is that
                 option's line for that view, and the picture read back from the page is the frame of that option's
                 key (no frame of that view that differs from it is as near; two options can have the very same
                 frame, and which do is printed); and "All twelve" for each option: the one line of all twelve
  the room       for each option the view buttons stand at the same place in all four views, and with a second
                 option chosen too: a press on a view button moves no button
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
NEAR = 2.5                                           # a picture on the page is its frame when it is no further off than this of 255 on average (the frames inside the page are WebP)
NEAR_ALL = 4.5                                       # the same for all twelve, where the page draws its frames round the chosen cells

STATE = """
var A = document.querySelectorAll('#lines p.on'), B = document.querySelectorAll('#lines2 p.on'), L2 = document.getElementById('lines2'),
    vb = document.querySelectorAll('#views button[aria-pressed="true"]'), c = document.getElementById('pic'), sum = 0, d, i;
function told(p) { return p ? { o: p.getAttribute('data-o'), all: p.getAttribute('data-all'), text: p.innerText } : null; }
function top(el) { return Math.round((el.getBoundingClientRect().top + window.scrollY) * 100) / 100; }
function tops(sel) { var e = document.querySelectorAll(sel), out = [], j; for (j = 0; j < e.length; j++) { out.push([Math.round(e[j].getBoundingClientRect().left * 100) / 100, top(e[j])]); } return out; }
try { d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (i = 0; i < d.length; i += 397) { sum = (sum * 31 + d[i]) % 1000000007; } } catch (e) { sum = -1; }
return JSON.stringify({ a: A.length, b: B.length, first: told(A[0]), second: told(B[0]), two: getComputedStyle(L2).display !== 'none',
  view: vb.length === 1 ? vb[0].getAttribute('data-v') : '?' + vb.length, list: document.getElementById('option').value, list2: document.getElementById('second').value,
  picture: sum, cells: c.className, buttons: tops('#views button'), page_high: document.documentElement.scrollHeight,
  other: document.querySelectorAll('#fractals, #play, #stages').length });
"""
FITS = """
var w = document.documentElement.clientWidth, worst = 0, what = '', els = document.querySelectorAll('h1, p.under, button, select, label, canvas, .picture, .lines p.on, main'), i, b;
for (i = 0; i < els.length; i++) { b = els[i].getBoundingClientRect(); if (b.width > 0 && b.right > worst) { worst = b.right; what = els[i].tagName + ' ' + (els[i].innerText || '').slice(0, 30); }
  if (b.width > 0 && b.left < 0) { worst = 99999; what = 'left of the screen: ' + els[i].tagName; } }
return JSON.stringify({ screen: w, page: document.documentElement.scrollWidth, furthest_right: Math.round(worst), by: what, page_high: document.documentElement.scrollHeight });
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
    T = S.load_set(S.DEFAULT_FRAMES)
    num = {key: i for i, key in enumerate(S.OPTIONS)}                  # the list's value for an option: its key's place in the lists
    words = dict(zip(S.OPTIONS, S.ENTRIES))
    frames = {}

    def frame(f):
        if f not in frames: frames[f] = np.asarray(S.open_frame(T['paths'][f])).astype(np.int16)
        return frames[f]

    def line_of(key, v): return T['lines'][num[key]] + (T['more'][num[key]][v] if v < len(S.VIEWS) else '')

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
            say('  %-58s view %s; first list %s, second list %r; line: %s%s; picture %s' % (
                what + ':', s['view'], s['list'], s['list2'], ('all twelve' if f.get('all') else 'entry %s' % f.get('o')) if s['a'] == 1 else 'NOT ONE (%d)' % s['a'],
                (' + entry %s' % (s['second'] or {}).get('o')) if s['two'] and s['b'] else '', s['picture']))
        if shot_as: photo(page, shot_as)
        return s

    def right(s, key, key2, v):
        """the page shows the option `key`, the second option `key2` (None: none) in view v, with the lines slide_common gives"""
        if not (s['view'] == str(v) and s['list'] == str(num[key]) and s['list2'] == ('' if key2 is None else str(num[key2])) and s['a'] == 1): return False
        if v == len(S.VIEWS):
            # all twelve: the one line; with a second option its line's place stays on the page, empty
            return bool(s['first']['all']) and s['first']['text'] == S.LINE_TWELVE and s['b'] == 0 and s['two'] == (key2 is not None) and s['cells'] == 'cells'
        if s['first']['o'] != str(num[key]) or s['first']['text'] != line_of(key, v) or s['cells'] != '': return False
        if key2 is None: return not s['two']
        return s['two'] and s['b'] == 1 and s['second']['o'] == str(num[key2]) and s['second']['text'] == line_of(key2, v)

    def choose(page, which, key):
        value = '' if key is None else str(num[key])
        page.js("var s = document.getElementById(%s); s.value = %s; s.dispatchEvent(new Event('change', {bubbles: true})); return 1;" % (json.dumps(which), json.dumps(value)))
    def view(page, v): page.js("document.querySelector(%s).click(); return 1;" % json.dumps('#views button[data-v="%d"]' % v))
    def cell(page, key):
        """a click in the middle of the option's cell of the picture, as a finger or a mouse gives it"""
        b = T['boxes'][num[key]]; cx, cy = (b[0] + b[2]) / 2.0, (b[1] + b[3]) / 2.0
        page.js("var c = document.getElementById('pic'), r = c.getBoundingClientRect(); c.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true, view: window, "
                "clientX: r.left + %r * r.width / c.width, clientY: r.top + %r * r.height / c.height})); return 1;" % (cx, cy))

    def settled(page, f, near):
        """waits until the picture has gone over, then -> (the picture read back, how far it is from frame f)"""
        pic = None; d = 999.0
        for _ in range(6):
            time.sleep(0.42); pic = canvas(page); d = off(pic, frame(f))
            if d <= near: break
        return pic, d

    say('the page at %d x %d' % (w, h))
    with shot.open_page(shot.file_url(os.path.abspath(PAGE)), size=(w, h), theme='light') as page:
        page.wait("document.readyState === 'complete'", timeout=60)
        fit = json.loads(page.js(FITS)); say('  ' + json.dumps(fit))
        began = page.wait("(function () { var c = document.getElementById('pic'), d = c.getContext('2d').getImageData(c.width >> 1, c.height >> 1, 1, 1).data; return d[3] > 0; }())", timeout=60)
        say('  the first picture is drawn %.1f s after the page was opened%s' % (time.time() - t0, '' if began else ' (NOT SEEN within 60 s)'))
        a = told(page, 'the page as it opens', 0.4, '01_open'); pic0 = canvas(page)
        b = told(page, '3.5 s later (nothing plays)', 3.5)
        ok.append(('it opens on "%s" in "The shape", no second option, with that option\'s line and its shape as the picture (%.2f of 255 off its frame)' % (words[S.FIRST], off(pic0, frame(S.frame_index(num[S.FIRST], 0)))),
                   right(a, S.FIRST, None, 0) and off(pic0, frame(S.frame_index(num[S.FIRST], 0))) <= NEAR))
        ok.append(('nothing plays: 3.5 s later everything is as it was', b == a))
        ok.append(('the page has no fractal buttons, no steps and no play button', a['other'] == 0 and len(a['buttons']) == len(S.VIEW_BUTTON)))

        # the lists: their groups and entries as the page holds them; each option is at the place of its key
        L = json.loads(page.js(LISTS)); want = []; i = 0
        for group, n in S.GROUPS:
            want.append([group, [[str(j), S.ENTRIES[j]] for j in range(i, i + n)]]); i += n
        ok.append(('both lists hold the three groups and the twelve entries, each entry at the place of its option\'s key (the second list with "%s" first)' % S.NOTHING,
                   L['first'] == want and L['second'] == [['', [['', S.NOTHING]]]] + want))

        # every option x every view: its own line, its own picture, and the buttons where they were
        spots = {}; worst = [0.0, 0.0]; bad_line = []; bad_pic = []; n_states = 0; same = set()      # worst: one shape, all twelve
        for v in range(len(S.VIEWS) + 1):
            view(page, v); time.sleep(0.3); row = []
            for key in S.OPTIONS:
                choose(page, 'option', key); n_states += 1
                if v < len(S.VIEWS):
                    pic, d = settled(page, S.frame_index(num[key], v), NEAR)
                    mine = frame(S.frame_index(num[key], v))
                    twin = [key2 for key2 in S.OPTIONS if key2 != key and not (frame(S.frame_index(num[key2], v)) != mine).any()]      # another option with the very same frame
                    same |= {(S.VIEW_BUTTON[v], tuple(sorted((key, key2), key=lambda q: num[q]))) for key2 in twin}
                    others = {key2: off(pic, frame(S.frame_index(num[key2], v))) for key2 in S.OPTIONS if key2 != key and key2 not in twin}
                    nearer = [key2 for key2, d2 in others.items() if d2 <= d]
                    if d > NEAR or nearer: bad_pic.append('%s, %s (%.2f off%s)' % (S.VIEW_BUTTON[v], words[key], d, '; as near or nearer: ' + ', '.join(words[q] for q in nearer) if nearer else ''))
                else:
                    pic, d = settled(page, S.TWELVE, NEAR_ALL)
                    if d > NEAR_ALL: bad_pic.append('%s, %s (%.2f off)' % (S.VIEW_BUTTON[v], words[key], d))
                j = 0 if v < len(S.VIEWS) else 1; worst[j] = max(worst[j], d); s = told(page, '', quiet=True); row.append(s)
                if not right(s, key, None, v): bad_line.append('%s, %s' % (S.VIEW_BUTTON[v], words[key]))
                spots.setdefault(key, []).append(json.dumps(s['buttons']))
            say('  %-14s the twelve entries: %d show their own line; the view buttons stand at %s; the page is %s high' % (
                S.VIEW_BUTTON[v] + ':', sum(1 for s, key in zip(row, S.OPTIONS) if right(s, key, None, v)), sorted({s['buttons'][0][1] for s in row}), sorted({s['page_high'] for s in row})))
        ok.append(('every option x "The shape" / "From the side" / "From above" (%d states) and "All twelve" (%d): the line that shows is the option\'s own for that view%s' % (
            len(S.OPTIONS) * len(S.VIEWS), len(S.OPTIONS), ' (not: %s)' % '; '.join(bad_line[:4]) if bad_line else ''), not bad_line and n_states == len(S.OPTIONS) * (len(S.VIEWS) + 1)))
        if same: say('  frames that are one and the same picture for two options (as counted): %s' % '; '.join('%s: %s = %s' % (a_, words[c_[0]], words[c_[1]]) for a_, c_ in sorted(same, key=lambda t: (S.VIEW_BUTTON.index(t[0]), num[t[1][0]], num[t[1][1]]))))
        ok.append(('in each of those states the picture read back from the page is the frame of that option\'s key and view (furthest off %.2f of 255, the limit is %.1f; no frame that differs from it is as near); '
                   'in "All twelve" it is the frame of all twelve with the page\'s frame round the chosen cell (furthest off %.2f, the limit is %.1f)%s' % (
                       worst[0], NEAR, worst[1], NEAR_ALL, ' (not: %s)' % '; '.join(bad_pic[:4]) if bad_pic else ''), not bad_pic))
        moved = [words[key] for key, places in spots.items() if len(set(places)) != 1 or len(places) != len(S.VIEWS) + 1]
        ok.append(('the room under the picture: for each of the %d options the view buttons stand at the same place in all four views (a press on a view button moves no button)%s' % (
            len(spots), ' -- they move for: %s' % '; '.join(moved[:6]) if moved else ''), not moved and len(spots) == len(S.OPTIONS)))

        # the photographs: the first option's three views and all twelve; an option with an addition from the side
        choose(page, 'option', S.FIRST)
        for v, what in ((0, '02_first_shape'), (1, '03_first_side'), (2, '04_first_above'), (3, '05_all_twelve')):
            view(page, v); s = told(page, 'the first option, view button %d' % v, 0.7, what)
        with_side = [key for key in S.OPTIONS if T['more'][num[key]][1]]
        if with_side:
            choose(page, 'option', with_side[0]); view(page, 1); s = told(page, '"%s" from the side' % words[with_side[0]], 0.7, '06_addition_side')
            ok.append(('an option to which the side view adds something shows its line with that addition', right(s, with_side[0], None, 1) and T['more'][num[with_side[0]]][1].strip() in s['first']['text']))
        # the second list: two shapes side by side; the buttons keep their place through the four views
        choose(page, 'option', 'sides'); choose(page, 'second', 'side'); two_spots = set(); view(page, 0); time.sleep(0.5); one = {}
        for v, what in ((0, '07_two_shape'), (1, '08_two_side'), (2, '09_two_above')):
            view(page, v); s = told(page, 'two options side by side, view button %d' % v, 0.7, what); two_spots.add(json.dumps(s['buttons'])); one[v] = s['picture']
            ok.append(('two options side by side in view %d: both lines, the first list\'s first' % v, right(s, 'sides', 'side', v)))
        view(page, 3); s = told(page, 'all twelve with a second option chosen', 0.7, '10_two_all_twelve'); two_spots.add(json.dumps(s['buttons']))
        ok.append(('all twelve with a second option: one line (of all twelve), the second line\'s place kept empty', right(s, 'sides', 'side', 3)))
        ok.append(('with a second option chosen the view buttons stand at one place in every view', len(two_spots) == 1))
        cell(page, 'cross'); s = told(page, 'a click on the cell of "%s" in all twelve' % words['cross'], 0.7, '11_clicked_cell')
        ok.append(('a click on a cell of all twelve chooses that option and shows it in "The shape" (the second option stays beside it)', right(s, 'cross', 'side', 0)))
        cell(page, 'top'); s2 = told(page, 'a click on the picture in "The shape"', 0.6)
        ok.append(('a click on the picture outside "All twelve" does nothing', s2 == s))
        choose(page, 'second', None); s = told(page, 'the second list set back to its first entry', 0.6); pic, d = settled(page, S.frame_index(num['cross'], 0), NEAR)
        ok.append(('the second list at its first entry: one shape again, full size, one line', right(s, 'cross', None, 0) and d <= NEAR))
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
