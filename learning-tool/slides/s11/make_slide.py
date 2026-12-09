# -*- coding: utf-8 -*-
"""make_slide.py [--procs n] [--no-check] : the closing slide of part B ("on to part C") made from nothing

    python make_slide.py            everything: the words' tests, frames, timelines, page, animated pictures, sheet, the trials
    --procs n                       how many processes work at a time (5 unless given; never more than 5 are started)
    --no-check                      leaves out the checks by numbers (frames.py --check)

What it does, in this order (each step is one of the scripts beside this file, run as it would be run by hand):
  0  takes away what an earlier run left: frames\\, the timelines, the page, the animated pictures, the sheet
  1  slide_common.py        the three tests of the words against the facts of the shapes; looks\\words_test.txt
  2  frames.py              the 16 frames of each fractal (the shapes' pictures come from ..\\pairshape.py and from
                            slide 1's frames; nothing is worked out here), the three timelines and looks\\run_<k>.png
  3  at the same time:      make_page.py            on-to-part-c-slide.html
                            make_gif.py --only k    on-to-part-c-basilica.gif, -rabbit.gif, -twisted.gif
                            make_sheet.py           on-to-part-c-sheet.png
  4  try_page.py            the page's script run on a made-up page (Windows' own script host); looks\\page_try.txt
  5  frames.py --check      the checks by numbers; looks\\check.txt
It prints what every step printed, how long it took, and at the end the sizes of the results against their aims
(the page under 5 MB; each animated picture under 4 MB and 640 wide) and the whole time.
Ends with 0 when every step ended well, 1 otherwise (2 from the trial of the page's script alone means: no script
host on this machine, nothing was tried; that is said and does not count as a fault of the slide).

Not part of this run: look_page.py, the one look at the built page in a headless browser (it needs the project's
helper for the browser and about two minutes; it is run by hand, after this).
"""
import os, sys, time, shutil, subprocess, glob

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import slide_common as S
from PIL import Image

MOST = 5
AIM_PAGE_MB = 5.0
AIM_GIF_MB = 4.0
GIF_WIDE = 640


def run(args, log=None):
    """one script beside this file, run with this Python; -> (what it printed, its end code, seconds)"""
    t = time.time(); env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'
    r = subprocess.run([sys.executable] + args, cwd=HERE, env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    out = (r.stdout or '') + (r.stderr or '')
    if log:
        os.makedirs(os.path.dirname(log), exist_ok=True)
        with open(log, 'w', encoding='utf-8') as fh: fh.write(out)
    return out, r.returncode, time.time() - t


def start(args):
    env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'
    return time.time(), subprocess.Popen([sys.executable] + args, cwd=HERE, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')


def show(title, out, code, secs):
    print('---- %s  (%.0f s%s)' % (title, secs, '' if code == 0 else ', ended with %d' % code), flush=True)
    for line in out.rstrip().splitlines(): print('   ' + line, flush=True)


def main(argv):
    known = ('--procs', '--no-check')
    for a in argv:
        if a.startswith('--') and a not in known: raise SystemExit('unknown switch %s (known here: %s)' % (a, ', '.join(known)))
    procs = min(MOST, max(1, int(argv[argv.index('--procs') + 1]))) if '--procs' in argv else MOST
    t0 = time.time(); bad = 0; looks = os.path.join(HERE, 'looks')
    results = [S.NAME + '-slide.html'] + ['%s-%s.gif' % (S.NAME, word) for k, name, word in S.FRACTALS] + [S.NAME + '-sheet.png']

    # 0. nothing of an earlier run stays
    shutil.rmtree(os.path.join(HERE, 'frames'), ignore_errors=True)
    for p in glob.glob(os.path.join(HERE, 'timeline_*.json')) + [os.path.join(HERE, r) for r in results]:
        if os.path.isfile(p): os.remove(p)
    print('taken away: frames, timelines and results of an earlier run', flush=True)

    # 1. the words against the facts
    out, code, secs = run(['slide_common.py']); show('slide_common.py: the words against the facts of the shapes', out, code, secs); t_words = secs
    if code != 0: print('the words could not be tested: nothing else is tried'); return 1

    # 2. the frames, the timelines
    out, code, secs = run(['frames.py'], os.path.join(looks, 'made_frames.txt')); show('frames.py: the frames, the timelines', out, code, secs); t_frames = secs
    if code != 0: print('the frames were not made: nothing else is tried'); return 1

    # 3. the page, the animated pictures and the sheet, at the same time
    jobs = [('make_page.py: the page', ['make_page.py'])] + [('make_gif.py: the animated picture of %s' % name, ['make_gif.py', '--only', str(k)]) for k, name, word in S.FRACTALS]
    jobs.append(('make_sheet.py: the sheet', ['make_sheet.py'])); t2 = time.time(); waiting = list(jobs); going = []; done = {}
    while waiting or going:
        while waiting and len(going) < procs:
            title, args = waiting.pop(0); going.append((title,) + start(args))
        time.sleep(0.2)
        for item in list(going):                                      # each is taken when it has ended (what these print is short)
            title, t, p = item
            if p.poll() is not None:
                done[title] = (p.stdout.read(), p.returncode, time.time() - t); going.remove(item)
    for title, args in jobs:
        show(title, *done[title])
        if done[title][1] != 0: bad = 1
    t_results = time.time() - t2

    # 4. the page's script on a made-up page
    out, code, secs = run(['try_page.py']); last = out.rstrip().splitlines()[-2:]
    show("try_page.py: the page's script on a made-up page", '\n'.join(last), code, secs)
    for l in [l for l in out.splitlines() if 'FAILS' in l]: print('   ' + l.strip(), flush=True)
    if code == 2: print('   no script host on this machine: the page\'s script was not tried', flush=True)
    elif code != 0: bad = 1
    t_try = secs

    # 5. the checks by numbers
    t_check = 0.0
    if '--no-check' not in argv:
        out, code, secs = run(['frames.py', '--check'], os.path.join(looks, 'check.txt')); t_check = secs
        lines = [l for l in out.splitlines() if 'holds' in l or 'FAILS' in l]
        show('frames.py --check: the checks by numbers (%d hold, %d fail; all of it in looks\\check.txt)' % (sum('holds' in l for l in lines), sum('FAILS' in l for l in lines)),
             '\n'.join(l for l in lines if 'FAILS' in l) or 'no fault', code, secs)
        if code != 0: bad = 1

    print('---- the results', flush=True)
    for r, aim in [(results[0], AIM_PAGE_MB)] + [(r, AIM_GIF_MB) for r in results[1:4]] + [(results[4], None)]:
        p = os.path.join(HERE, r)
        if not os.path.isfile(p): print('   %-28s is MISSING' % r, flush=True); bad = 1; continue
        mb = S.mb(p); over = aim is not None and mb > aim; more = ''
        if over: bad = 1
        if r.endswith(('.gif', '.png')):
            im = Image.open(p); more = '   %d x %d' % im.size
            if r.endswith('.gif'):
                more += '   %d frames in the file' % getattr(im, 'n_frames', 1)
                if im.size[0] != GIF_WIDE: more += '   NOT %d wide' % GIF_WIDE; bad = 1
        print('   %-28s %9d bytes  %5.2f MB%s%s' % (r, os.path.getsize(p), mb, '' if aim is None else ('   OVER the aim of %g MB' % aim if over else '   (aim: under %g MB)' % aim), more), flush=True)
    n = sum(len(glob.glob(os.path.join(HERE, 'frames', str(k), 'f_*.png'))) for k, name, word in S.FRACTALS)
    print('   %d frames in frames\\, three timelines; the whole run took %.0f s (the words\' tests %.0f s, frames.py %.0f s, the page, the animated pictures and the sheet together %.0f s, the trial of the page\'s script %.0f s, the checks by numbers %.0f s)'
          % (n, time.time() - t0, t_words, t_frames, t_results, t_try, t_check), flush=True)
    print('everything ended well' if bad == 0 else 'SOMETHING WENT WRONG: see above', flush=True)
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
