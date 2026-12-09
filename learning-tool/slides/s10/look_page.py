# -*- coding: utf-8 -*-
"""look_page.py [width height] : one look at the built page on-to-part-c-slide.html in a headless browser.

Opens the page of this folder (and no other address) with the project's own helper for a headless browser, which is
read and not changed (no bytecode is written beside it). At 1100 x 1000 and at 380 x 800 (or at the one size
given): lets the opening play run to its end and reads at each step which line shows (and, for step 4, whose line),
which step button and which fractal button are pressed; then presses every fractal button, every step button and
Play, and photographs the page on the way (where the page is higher than the screen, the lower end too). Measures
whether anything reaches beyond the screen's width. Prints what it saw and the problems the browser logged; the
photographs go to looks\\page_<width>_<what>.png, the print to looks\\page_look_<width>.txt.
"""
import os, sys, time, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'tools'))
import shot
import slide_common as S

PAGE = os.path.join(HERE, S.NAME + '-slide.html')
LOOKS = os.path.join(HERE, 'looks')

STATE = """
var on = document.querySelectorAll('#lines p.on'), sb = document.querySelectorAll('#stages button[aria-pressed="true"]'),
    fb = document.querySelectorAll('#fractals button[aria-pressed="true"]'), c = document.getElementById('pic'), sum = 0, d, i;
try { d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (i = 0; i < d.length; i += 997) { sum = (sum * 31 + d[i]) % 1000000007; } } catch (e) { sum = -1; }
return JSON.stringify({ lines: on.length, n: on.length ? on[0].getAttribute('data-n') : null, k: on.length ? on[0].getAttribute('data-k') : null,
  text: on.length ? on[0].innerText : '', button: sb.length === 1 ? sb[0].getAttribute('data-n') : '?' + sb.length,
  fractal: fb.length === 1 ? fb[0].getAttribute('data-k') : '?' + fb.length, picture: sum });
"""
FITS = """
var w = document.documentElement.clientWidth, worst = 0, what = '', els = document.querySelectorAll('h1, p.under, button, canvas, .picture, #lines p, main'), i, b;
for (i = 0; i < els.length; i++) { b = els[i].getBoundingClientRect(); if (b.width > 0 && b.right > worst) { worst = b.right; what = els[i].tagName + ' ' + (els[i].innerText || '').slice(0, 30); }
  if (b.width > 0 && b.left < 0) { worst = 99999; what = 'left of the screen: ' + els[i].tagName; } }
var bs = document.querySelectorAll('button'), over = 0, j, a, c;
for (i = 0; i < bs.length; i++) { a = bs[i].getBoundingClientRect(); if (bs[i].scrollWidth > bs[i].clientWidth + 1) { over++; }
  for (j = i + 1; j < bs.length; j++) { c = bs[j].getBoundingClientRect(); if (a.left < c.right - 1 && c.left < a.right - 1 && a.top < c.bottom - 1 && c.top < a.bottom - 1) { over++; } } }
var ln = document.getElementById('lines').getBoundingClientRect(), st = document.getElementById('stages').getBoundingClientRect(), pc = document.querySelector('.picture').getBoundingClientRect();
return JSON.stringify({ screen: w, page: document.documentElement.scrollWidth, furthest_right: Math.round(worst), by: what, buttons_on_each_other_or_cut: over,
  picture: [Math.round(pc.left), Math.round(pc.top + window.scrollY), Math.round(pc.width), Math.round(pc.height)],
  lines: [Math.round(ln.top + window.scrollY), Math.round(ln.height)], buttons_from: Math.round(st.top + window.scrollY), lines_end_above_buttons: ln.bottom <= st.top + 1,
  page_high: document.documentElement.scrollHeight });
"""


def look(size, say):
    w, h = size; t0 = time.time(); seen = {}

    def state(page): return json.loads(page.js(STATE))

    def told(page, what, wait=0.0, photo=None):
        if wait: time.sleep(wait)
        s = state(page); seen[what] = s
        say('  %-52s line of step %s%s; button %s, fractal %s; one line shows: %s; picture %s'
            % (what + ':', s['n'], '' if s['k'] is None else ' (the one of fractal %s)' % s['k'], s['button'], s['fractal'], 'yes' if s['lines'] == 1 else 'NO (%d)' % s['lines'], s['picture']))
        if photo:
            page.shot(os.path.join(LOOKS, 'page_%d_%s.png' % (w, photo)))
            if tall:                                                   # the lower end of a page that is higher than the screen
                page.js("window.scrollTo(0, document.documentElement.scrollHeight); return 1;"); time.sleep(0.15)
                page.shot(os.path.join(LOOKS, 'page_%d_%s_below.png' % (w, photo)))
                page.js("window.scrollTo(0, 0); return 1;")
        return s

    def press(page, sel): page.js("document.querySelector(%s).click(); return 1;" % json.dumps(sel))

    say('the page at %d x %d' % (w, h))
    with shot.open_page(shot.file_url(os.path.abspath(PAGE)), size=(w, h), theme='light') as page:
        page.wait("document.readyState === 'complete'", timeout=60)
        fit = json.loads(page.js(FITS)); say('  ' + json.dumps(fit)); tall = fit['page_high'] > h
        began = page.wait("(function () { var c = document.getElementById('pic'), d = c.getContext('2d').getImageData(c.width >> 1, c.height >> 1, 1, 1).data; return d[3] > 0; }())", timeout=60)
        T0 = time.time(); say('  the first frame is drawn %.1f s after the page was opened%s' % (T0 - t0, '' if began else ' (NOT SEEN within 60 s)'))
        def until(t): time.sleep(max(0.0, T0 + t - time.time()))
        # the opening play: step 0 for 2.5 s, then each step 0.17 s of fading and 2.5 s of staying; step 5 begins 13.2 s after the first frame
        until(1.0); o0 = told(page, '1 s after the first frame', 0.0, '01_basilica_step0')
        until(4.0); o1 = told(page, '4 s after it', 0.0, '02_basilica_step1')
        until(6.6); o2 = told(page, '6.6 s after it', 0.0, '03_basilica_step2')
        until(9.3); o3 = told(page, '9.3 s after it', 0.0, '04_basilica_step3')
        until(12.0); o4 = told(page, '12 s after it', 0.0, '05_basilica_step4')
        until(15.0); o5 = told(page, '15 s after it', 0.0, '06_basilica_step5')
        o6 = told(page, '6 s later still (it must stay)', 6.0)
        press(page, '#fractals button[data-k="1"]')
        r0 = told(page, 'the button Rabbit, 1 s later', 1.0)
        r4 = told(page, '11 s later (its play has reached step 4)', 11.0, '07_rabbit_step4')
        rb = {}
        for n, photo in ((0, '08_rabbit_step0'), (1, '09_rabbit_step1'), (2, '10_rabbit_step2'), (3, '11_rabbit_step3'), (4, None), (5, '12_rabbit_step5')):
            press(page, '#stages button[data-n="%d"]' % n)
            rb[n] = told(page, 'Rabbit, the button of step %d, 1.3 s later' % n, 1.3, photo)
        press(page, '#fractals button[data-k="3"]')
        t0_ = told(page, 'the button Twisted, 1 s later', 1.0, '13_twisted_step0')
        tb = {}
        for n, photo in ((4, '14_twisted_step4'), (2, '15_twisted_step2'), (3, '16_twisted_step3'), (1, '17_twisted_step1'), (5, '18_twisted_step5'), (0, None)):
            press(page, '#stages button[data-n="%d"]' % n)
            tb[n] = told(page, 'Twisted, the button of step %d, 1.3 s later' % n, 1.3, photo)
        press(page, '#fractals button[data-k="0"]')
        b0 = told(page, 'the button Basilica, 1 s later', 1.0)
        press(page, '#stages button[data-n="4"]')
        b4 = told(page, 'Basilica, the button of step 4, 1.3 s later', 1.3)
        press(page, '#play')
        p0 = told(page, 'Play, 0.7 s later', 0.7)
        p1 = told(page, '3.3 s later', 3.3, '19_play')
        fit2 = json.loads(page.js(FITS)); say('  ' + json.dumps(fit2))
        problems = list(page.problems)
    ok = []
    ok.append(('at the opening the line and the button of step 0 show, the button Basilica is the pressed one', o0['n'] == '0' and o0['button'] == '0' and o0['fractal'] == '0'))
    ok.append(('the opening play goes on by itself through the steps 1 to 5, the picture another at each step',
               [o['n'] for o in (o1, o2, o3, o4, o5)] == ['1', '2', '3', '4', '5'] and [o['button'] for o in (o1, o2, o3, o4, o5)] == ['1', '2', '3', '4', '5']
               and len({o['picture'] for o in (o0, o1, o2, o3, o4, o5)}) == 6))
    ok.append(('it stays on the end of step 5 and does not begin anew', o6['n'] == '5' and o6['picture'] == o5['picture']))
    ok.append(('step 4\'s line is the one of the fractal on the picture, the lines of the other steps name no fractal',
               o4['k'] == '0' and r4['k'] == '1' and rb[4]['k'] == '1' and tb[4]['k'] == '3' and b4['k'] == '0'
               and all(s['k'] is None for s in seen.values() if s['n'] != '4')))
    ok.append(('a fractal button plays that fractal from step 0 on (Rabbit reaches step 4 after 12 s)', r0['n'] == '0' and r0['fractal'] == '1' and r4['n'] == '4' and r4['fractal'] == '1'
               and t0_['n'] == '0' and t0_['fractal'] == '3' and b0['n'] == '0' and b0['fractal'] == '0'))
    ok.append(('every step button shows its step with its line, on Rabbit and on Twisted, each another picture',
               all(rb[n]['n'] == str(n) and rb[n]['button'] == str(n) and rb[n]['fractal'] == '1' for n in rb) and len({rb[n]['picture'] for n in rb}) == 6
               and all(tb[n]['n'] == str(n) and tb[n]['button'] == str(n) and tb[n]['fractal'] == '3' for n in tb) and len({tb[n]['picture'] for n in tb}) == 6
               and all(rb[n]['picture'] != tb[n]['picture'] for n in rb)))
    ok.append(('Play begins anew at step 0 and goes on to step 1', p0['n'] == '0' and p1['n'] == '1' and p1['fractal'] == '0'))
    ok.append(('exactly one line shows every time', all(s['lines'] == 1 for s in seen.values())))
    ok.append(('nothing reaches beyond the screen\'s width (%d): the page is %d wide, the furthest thing ends at %d; no button lies on another or cuts its word; the lines end above the step buttons'
               % (fit['screen'], fit['page'], fit['furthest_right']),
               all(f['page'] <= f['screen'] and f['furthest_right'] <= f['screen'] and f['buttons_on_each_other_or_cut'] == 0 and f['lines_end_above_buttons'] for f in (fit, fit2))))
    ok.append(('the browser logged no problem', not problems))
    for what, good in ok: say('  %s  %s' % ('holds' if good else 'FAILS', what))
    for p in problems: say('  PROBLEM: %s' % p)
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
