# -*- coding: utf-8 -*-
"""make_slide.py [--keep-frames] [--no-try] [--procs n] : the whole slide "the two ends", made from nothing.

    python make_slide.py                 everything: what was there before (frames, timelines, the five results) is
                                         removed first
    python make_slide.py --keep-frames   the frames and timelines that are there are kept; only the page, the animated
                                         pictures, the sheet and the trial are made anew
    python make_slide.py --procs 3       at most this many processes at a time (5 unless given)

  1. frames.py               the frames of the three fractals, the timelines, the run sheets (several processes)
  2. make_page.py            <NAME>-slide.html                              } these four at the same time,
     make_gif.py --only k    <NAME>-basilica.gif, -rabbit.gif, -twisted.gif } as far as --procs allows
  3. make_sheet.py           <NAME>-sheet.png
  4. try_page.py             the page's script run on a made-up page (left out with --no-try; needs Windows' cscript)
  5. frames.py --check       each step's last frame against its make-up, the word at the point against the rim, the labels
     frames.py --steps       how much changes from frame to frame (ftrial\\steps.txt)

Every step runs inside this folder with the folder above it on the path of Python's modules. What each step prints
is kept in looks\\make_<step>.txt and printed here when the step has ended. It stops at the first step that fails
and says which. The last lines are the sizes against their aims (the page under 14 MB; each animated picture under
6 MB and 640 wide), the numbers of frames, and how long every step took.
"""
import os, sys, subprocess, time, shutil
from PIL import Image
import slide_common as S

HERE = os.path.dirname(os.path.abspath(__file__))
LOOKS = os.path.join(HERE, 'looks')
AIM_PAGE_MB = 14.0
AIM_GIF_MB = 6.0
GIF_WIDE = 640


def start(tag, script, args):
    """starts one step; -> (tag, the process, its log's path, when it started)"""
    env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'
    env['PYTHONPATH'] = os.path.dirname(HERE) + (os.pathsep + env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
    os.makedirs(LOOKS, exist_ok=True); log = os.path.join(LOOKS, 'make_%s.txt' % tag); fh = open(log, 'w', encoding='utf-8')
    p = subprocess.Popen([sys.executable, os.path.join(HERE, script)] + args, env=env, cwd=HERE, stdout=fh, stderr=subprocess.STDOUT)
    return tag, p, log, time.time(), fh


def together(steps, at_once, took):
    """runs the steps [(tag, script, args)], at most at_once of them at a time; prints what each printed; -> the
    return codes by tag"""
    waiting = list(steps); running = []; codes = {}
    while waiting or running:
        while waiting and len(running) < at_once: running.append(start(*waiting.pop(0)))
        time.sleep(0.2)
        for r in list(running):
            tag, p, log, t0, fh = r
            if p.poll() is None: continue
            running.remove(r); fh.close(); codes[tag] = p.returncode; took[tag] = time.time() - t0
            print('--- %s  (%.0f s)%s' % (tag, took[tag], '' if p.returncode == 0 else '   ENDED WITH %d' % p.returncode), flush=True)
            with open(log, encoding='utf-8', errors='replace') as f2:
                for line in f2.read().rstrip().splitlines(): print('    ' + line)
            sys.stdout.flush()
    return codes


def main(argv):
    t_all = time.time(); known = ('--keep-frames', '--no-try'); procs = 5; i = 0; flags = set()
    while i < len(argv):
        if argv[i] == '--procs' and i + 1 < len(argv): procs = max(1, int(argv[i + 1])); i += 2; continue
        if argv[i] not in known: raise SystemExit('unknown switch %s (known here: --keep-frames, --no-try, --procs n)' % argv[i])
        flags.add(argv[i]); i += 1
    results = [S.NAME + '-slide.html'] + ['%s-%s.gif' % (S.NAME, word) for k, name, word in S.FRACTALS] + [S.NAME + '-sheet.png']
    took = {}
    for name in results:                                            # nothing of an older run is taken for this one's
        if os.path.isfile(os.path.join(HERE, name)): os.remove(os.path.join(HERE, name))
    if '--keep-frames' in flags: print('--- the frames that are there are kept', flush=True)
    else:
        shutil.rmtree(os.path.join(HERE, 'frames'), ignore_errors=True)
        for k, name, word in S.FRACTALS:
            p = os.path.join(HERE, 'timeline_%d.json' % k)
            if os.path.isfile(p): os.remove(p)
        if together([('frames', 'frames.py', ['--procs', str(procs)])], 1, took)['frames'] != 0: print('STOPPED: frames.py failed'); return 1
    steps = [('page', 'make_page.py', [])] + [('picture_%s' % word, 'make_gif.py', ['--only', str(k)]) for k, name, word in S.FRACTALS]
    t0 = time.time(); codes = together(steps, procs, took); took['page and animated pictures together'] = time.time() - t0
    if any(codes.values()): print('STOPPED: failed: %s' % ', '.join(t for t, c in codes.items() if c)); return 1
    if together([('sheet', 'make_sheet.py', [])], 1, took)['sheet'] != 0: print('STOPPED: make_sheet.py failed'); return 1
    tried = None
    if '--no-try' not in flags: tried = together([('trial', 'try_page.py', [])], 1, took)['trial']
    checks = together([('check', 'frames.py', ['--check']), ('steps', 'frames.py', ['--steps'])], min(2, procs), took)

    print('--- sizes', flush=True); bad = 0
    T = S.load_timeline(os.path.join(HERE, 'frames'), S.FRACTALS[0][0])
    print('    frames of %d x %d, %d a second; frames per part %s, %d for each fractal, %d in all' % (
        T['size'][0], T['size'][1], T['fps'], ', '.join(str(s['last'] - s['first'] + 1) for s in T['stages']), len(T['paths']), len(T['paths']) * len(S.FRACTALS)))
    for name, aim in [(results[0], AIM_PAGE_MB)] + [(r, AIM_GIF_MB) for r in results[1:4]] + [(results[4], None)]:
        p = os.path.join(HERE, name)
        if not os.path.isfile(p): print('      %-26s MISSING' % name); bad = 1; continue
        mb = S.mb(p); over = aim is not None and mb > aim; bad = bad or (1 if over else 0); more = ''
        if name.endswith(('.gif', '.png')):
            im = Image.open(p); more = '   %d x %d' % im.size
            if name.endswith('.gif'):
                more += '   %d frames in the file' % getattr(im, 'n_frames', 1)
                if im.size[0] != GIF_WIDE: more += '   NOT %d wide' % GIF_WIDE; bad = 1
        print('      %-26s %9d bytes  %5.2f MB%s%s' % (name, os.path.getsize(p), mb, '' if aim is None else ('   OVER the aim of %g MB' % aim if over else '   (aim: under %g MB)' % aim), more))
    if tried == 2: print("      the page's script was not tried (no cscript on this machine)")
    elif tried == 3: print("      the page's script was not found in the page: a FAULT of the page"); bad = 1
    elif tried not in (None, 0): print("      the trial of the page's script FAILS: see looks\\page_try.txt"); bad = 1
    elif tried == 0: print("      the trial of the page's script holds (looks\\page_try.txt)")
    if checks.get('check') != 0: print('      frames.py --check FOUND FAULTS: see looks\\make_check.txt'); bad = 1
    else: print('      frames.py --check: no fault (looks\\make_check.txt)')
    print('--- times: ' + ', '.join('%s %.0f s' % (t, s) for t, s in took.items()), flush=True)
    whole = time.time() - t_all
    print('--- everything took %d min %02d s' % (int(whole) // 60, int(whole) % 60), flush=True)
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
