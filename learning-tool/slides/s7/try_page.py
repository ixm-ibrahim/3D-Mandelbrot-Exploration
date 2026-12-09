# -*- coding: utf-8 -*-
"""try_page.py [frames folder] [--out folder] : runs the script of the built page on a made-up page, without a browser.

Takes <NAME>-slide.html from the results folder (the same folder make_page.py wrote it to), cuts its script, its
steps, stays, frames per second and slow frames and the list of its lines out of it, puts them into
try_page_harness.js and runs that with Windows' own script host (cscript, the old JScript). Prints one line per
thing tried ("holds" or "FAILS") and the count.

What this tries: which frames the script draws, in which order and when; which line and which buttons are marked;
which entry the list shows; what a press does ("Play", the step buttons, the fractal buttons), also in the middle
of a play or of the decoding; the list changed by hand: while step 0 or 1 shows, while each of the steps 2 to 5
shows, while a whole play, a step button's step or the steps after an earlier change play, twice quickly, before
the frames are decoded, after a change of fractal, and Play after a change; a hidden page; a slow screen; decoding
that misbehaves; a broken frame. What it cannot try: anything a browser does itself (decoding real pictures,
drawing them, the layout, the looks of the buttons and of the list, how the list opens under a finger, a narrow
screen, a sandboxed frame). On a machine without cscript it says so.

Ends with 0 when everything tried holds, 1 when something fails, 2 when there is no cscript (nothing was tried),
3 when the script cannot be found in the page (a fault of the page).
"""
import os, sys, re, json, subprocess, shutil
import slide_common as S

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == '__main__':
    frames_dir, out_dir, flags, opts = S.parse_args(sys.argv[1:], valued=('--out',), known=())
    page = os.path.join(out_dir, S.NAME + '-slide.html')
    with open(page, encoding='utf-8') as fh: text = fh.read()
    m = re.search(r'var SLIDE_DATA = (\{.*?\});\n</script>\n<script>\n(.*?)\n</script>', text, re.S)
    if not m: print('the script was not found in %s' % page); sys.exit(3)
    D = json.loads(m.group(1)); script = m.group(2)
    lines = [[int(a), None if b == '' else int(b), None if c == '' else int(c)] for a, b, c in re.findall(r'<p data-n="(\d+)"(?: data-p="(\d+)" data-k="(\d+)")?', text)]
    real = {'order': D['order'], 'size': D['size'], 'hold': D.get('hold'), 'slow_ms': D.get('slow_ms'), 'lines': lines,
            'set': {k: {'mime': v['mime'], 'fps': v['fps'], 'stages': v['stages'], 'picks': v['picks'], 'slow': v['slow'], 'count': len(v['frames'])} for k, v in D['set'].items()}}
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
