# -*- coding: utf-8 -*-
"""try_page.py [frames folder] [--out folder] : runs the script of the built page on a made-up page, without a browser.

Takes <NAME>-slide.html from the results folder (the same folder make_page.py wrote it to), cuts its script, its
numbers (frames per fractal, the boxes of the twelve cells, how long an option stays, how long a change takes), the
list of its lines and the entries of its lists out of it, puts them into try_page_harness.js and runs that with
Windows' own script host (cscript, the old JScript). Prints one line per thing tried ("holds" or "FAILS") and the
count.

What this tries: which frames the script puts on the picture, where and when; which line or lines and which buttons
are marked; what the lists show. Every option in every view for every fractal; the second list (two shapes side by
side, their lettering, two lines; all 144 pairs in the first view); a click on each of the twelve cells of "All
twelve", on a wide and on a narrow screen; Play from each view, with and without a second option; changes while it
plays (each list, a view button, a fractal button, a click on a cell, Play again); quick changes; changes before
the frames are decoded; a hidden page; a slow screen; a browser without the screen's clock; decoding that
misbehaves; a broken frame; a browser that gives no second canvas. What it cannot try: anything a browser does
itself (decoding real pictures, drawing them and the lettering, the layout, the looks of the buttons and of the
lists, how a list opens under a finger, a narrow screen's layout). look_page.py looks at those in a real browser.
On a machine without cscript it says so.

Ends with 0 when everything tried holds, 1 when something fails, 2 when there is no cscript (nothing was tried),
3 when the script cannot be found in the page (a fault of the page).
"""
import os, sys, re, json, subprocess, shutil, html
import slide_common as S

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == '__main__':
    frames_dir, out_dir, flags, opts = S.parse_args(sys.argv[1:], valued=('--out',), known=())
    page = os.path.join(out_dir, S.NAME + '-slide.html')
    with open(page, encoding='utf-8') as fh: text = fh.read()
    m = re.search(r'var SLIDE_DATA = (\{.*?\});\n</script>\n<script>\n(.*?)\n</script>', text, re.S)
    if not m: print('the script was not found in %s' % page); sys.exit(3)
    D = json.loads(m.group(1)); script = m.group(2); head = text[:m.start()]
    a, b, c = head.find('id="lines"'), head.find('id="lines2"'), head.find('id="views"')

    def lines(part):
        return ['all' if x else [int(k), int(o)] for x, k, o in re.findall(r'<p (?:(data-all)="1"|data-k="(\d+)" data-o="(\d+)")', part)]
    first = head[head.find('<select id="option"'):head.find('</select>')]
    second = head[head.find('<select id="second"'):head.rfind('</select>')]
    entries = [html.unescape(t) for v, t in re.findall(r'<option value="(\d+)">(.*?)</option>', first)]
    nothing = [html.unescape(t) for t in re.findall(r'<option value="">(.*?)</option>', second)]
    counts = {len(v['frames']) for v in D['set'].values()}; mimes = {v['mime'] for v in D['set'].values()}
    if len(counts) != 1 or len(mimes) != 1 or len(nothing) != 1: print('the page\'s frames or lists are not as expected: %r %r %r' % (counts, mimes, nothing)); sys.exit(3)
    real = {'order': D['order'], 'size': D['size'], 'views': D.get('views'), 'stay': D.get('stay'), 'fade': D.get('fade'), 'boxes': D.get('boxes'),
            'count': counts.pop(), 'mime': mimes.pop(), 'linesA': lines(head[a:b]), 'linesB': lines(head[b:c]), 'entries': entries, 'nothing': nothing[0]}
    with open(os.path.join(HERE, 'try_page_harness.js'), encoding='utf-8') as fh: harness = fh.read()
    harness = harness.replace('/*@DATA@*/', json.dumps(real)).replace('/*@SCRIPT@*/', script)
    looks = os.path.join(out_dir, 'looks'); os.makedirs(looks, exist_ok=True); js = os.path.join(looks, 'page_try.js')
    with open(js, 'w', encoding='ascii', errors='replace', newline='\r\n') as fh: fh.write(harness)
    exe = shutil.which('cscript')
    if exe is None: print('cscript is not on this machine: the script was not run (page_try.js is written)'); sys.exit(2)
    r = subprocess.run([exe, '//nologo', '//E:JScript', js], capture_output=True, text=True, encoding='mbcs', errors='replace')
    out = (r.stdout or '') + (r.stderr or ''); print(out.rstrip())
    with open(os.path.join(looks, 'page_try.txt'), 'w', encoding='utf-8') as fh: fh.write(out)
    print('the script of %s, %d characters; the answers are kept in looks\\page_try.txt' % (os.path.basename(page), len(script)))
    sys.exit(0 if r.returncode == 0 and 'FAILS' not in out and ' hold, 0 fail' in out else 1)
