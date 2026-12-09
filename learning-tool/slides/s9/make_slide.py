# -*- coding: utf-8 -*-
"""make_slide.py [--keep-frames] [--no-try] [--no-check] [--look] [--procs n] : the whole slide from nothing.

    python make_slide.py                  everything, with at most 5 processes at a time beside this one (6 in all)
    python make_slide.py --procs 3        the same with at most 3 beside this one
    python make_slide.py --keep-frames    the frames and the sets that are there are kept; the rest is made anew
    python make_slide.py --look           at the end the built page is also opened in a headless browser (look_page.py)

  1. frames.py                 the 37 frames of each of the three fractals and set_<k>.json, taken from the shared
                               script of the shapes (one folder up; it draws what is not kept yet). Left out with
                               --keep-frames
  2. at the same time, at most --procs of them:
       frames.py --check       the checks by numbers (left out with --no-check)
       make_page.py            <NAME>-slide.html
       make_sheet.py           <NAME>-sheet-basilica.png, <NAME>-sheet-rabbit.png, <NAME>-sheet-twisted.png
  3. try_page.py               the page's script run on a made-up page (left out with --no-try; needs Windows' cscript)
  4. look_page.py              only with --look: the built page in a headless browser at 1100 and at 380 wide
  NAME is slide_common.NAME. This slide has no animated pictures.

Before anything is made the results of an earlier run are removed (with --keep-frames all but the frames and the
sets), so nothing old can be taken for new. What each step printed is shown when the step has ended and is kept in
looks\\made_<step>.txt. The last lines are where the pictures came from, the sizes against their aims (the page
under 8 MB) and how long everything took. Ends with 0 when every step ended well and every aim is met. A switch
that is not one of those above stops it before anything is made.
"""
import os, sys, subprocess, time, shutil
from PIL import Image
import slide_common as S

HERE = os.path.dirname(os.path.abspath(__file__))
LOOKS = os.path.join(HERE, 'looks')
AIM_PAGE_MB = 8.0
PROCS = 5


def results():
    """[(file, aim in MB or None)]"""
    return [(S.NAME + '-slide.html', AIM_PAGE_MB)] + [('%s-sheet-%s.png' % (S.NAME, word), None) for k, name, word in S.FRACTALS]


def begin(job):
    """starts one step as a process of its own; what it prints goes into looks\\made_<step>.txt"""
    env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'
    env['PYTHONPATH'] = os.path.dirname(HERE) + (os.pathsep + env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
    job['log'] = os.path.join(LOOKS, 'made_%s.txt' % job['tag']); job['out'] = open(job['log'], 'w', encoding='utf-8'); job['t0'] = time.time()
    job['proc'] = subprocess.Popen([sys.executable, os.path.join(HERE, job['script'])] + job['args'], env=env, cwd=HERE, stdout=job['out'], stderr=subprocess.STDOUT)


def end(job):
    job['out'].close(); job['code'] = job['proc'].returncode; job['took'] = time.time() - job['t0']
    print('--- %s  (%s %s)  %.0f s%s' % (job['title'], job['script'], ' '.join(job['args']), job['took'], '' if job['code'] == 0 else '   ENDED WITH %d' % job['code']), flush=True)
    with open(job['log'], encoding='utf-8', errors='replace') as fh:
        for line in fh.read().rstrip().splitlines(): print('    ' + line, flush=True)


def run(jobs, most):
    """the steps, at most `most` at the same time, in their order; -> the steps as they ended"""
    waiting = list(jobs); going = []; done = []
    while waiting or going:
        while waiting and len(going) < most:
            j = waiting.pop(0); begin(j); going.append(j)
        for j in list(going):
            if j['proc'].poll() is not None: going.remove(j); end(j); done.append(j)
        time.sleep(0.2)
    return done


def job(tag, title, script, args=()):
    return {'tag': tag, 'title': title, 'script': script, 'args': list(args)}


def main(argv):
    t_all = time.time(); flags = set(); procs = PROCS; i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--procs':
            if i + 1 >= len(argv) or not argv[i + 1].isdigit() or int(argv[i + 1]) < 1: raise SystemExit('--procs needs a number, 1 or more')
            procs = int(argv[i + 1]); i += 2; continue
        if a not in ('--keep-frames', '--no-try', '--no-check', '--look'): raise SystemExit('unknown switch %s (known here: --keep-frames, --no-try, --no-check, --look, --procs n)' % a)
        flags.add(a); i += 1
    keep = '--keep-frames' in flags
    for name, aim in results():
        p = os.path.join(HERE, name)
        if os.path.isfile(p): os.remove(p)
    if os.path.isdir(LOOKS):
        for name in os.listdir(LOOKS):
            if name.startswith(('made_', 'page_try')) or ('--look' in flags and name.startswith(('page_1100_', 'page_380_', 'page_look_'))): os.remove(os.path.join(LOOKS, name))
    if not keep:
        shutil.rmtree(os.path.join(HERE, 'frames'), ignore_errors=True)
        for k, name, word in S.FRACTALS:
            p = os.path.join(HERE, 'set_%d.json' % k)
            if os.path.isfile(p): os.remove(p)
    os.makedirs(LOOKS, exist_ok=True)
    print('the slide "%s", with at most %d processes at a time beside this one%s' % (S.NAME, procs, '; the frames that are there are kept' if keep else ''), flush=True)
    ended = []
    if not keep:
        # frames.py waits while its own processes work: one fewer for it, so that with this script never more than procs + 1 run
        ended += run([job('frames', 'the frames of the three fractals', 'frames.py', ['--procs', str(max(1, min(3, procs - 1)))])], 1)
        if ended[-1]['code'] != 0: print('STOPPED: frames.py failed'); return 1
    group = [job('page', 'the page', 'make_page.py'), job('sheet', 'the still sheets', 'make_sheet.py')]
    if '--no-check' not in flags: group += [job('check', 'the checks by numbers', 'frames.py', ['--check'])]
    t_group = time.time(); ended += run(group, procs); t_group = time.time() - t_group
    bad = [j for j in ended if j['code'] != 0]
    tried = None; looked = None
    if '--no-try' not in flags and not any(j['tag'] == 'page' for j in bad):
        ended += run([job('try', "the page's script on a made-up page", 'try_page.py')], 1); tried = ended[-1]['code']
    if '--look' in flags and not any(j['tag'] == 'page' for j in bad):
        ended += run([job('look', 'the built page in a headless browser', 'look_page.py')], 1); looked = ended[-1]['code']
    print('--- what was made', flush=True); fault = 1 if bad else 0
    for j in bad: print('    FAILED: %s %s (looks\\made_%s.txt)' % (j['script'], ' '.join(j['args']), j['tag']))
    T = S.load_set(os.path.join(HERE, 'frames'), S.FRACTALS[0][0])
    print('    frames of %d x %d: %d for each of the %d fractals (%d options in %d views, and all twelve); the pictures and the facts are %s' % (
        T['size'][0], T['size'][1], len(T['paths']), len(S.FRACTALS), len(S.OPTIONS), len(S.VIEWS), T['from'] or 'of unknown origin'))
    for name, aim in results():
        p = os.path.join(HERE, name)
        if not os.path.isfile(p): print('      %-34s MISSING' % name); fault = 1; continue
        mb = S.mb(p); over = aim is not None and mb > aim; fault = fault or (1 if over else 0); more = ''
        if name.endswith('.png'):
            with Image.open(p) as im: more = '   %d x %d' % im.size
        print('      %-34s %5.2f MB%s%s' % (name, mb, '' if aim is None else ('   OVER the aim of %g MB' % aim if over else '   (aim: under %g MB)' % aim), more))
    if tried == 2: print("      the page's script was not tried (no cscript on this machine)")
    elif tried == 3: print("      the page's script was not found in the page: a FAULT of the page"); fault = 1
    elif tried not in (None, 0): print("      the trial of the page's script FAILS: see looks\\page_try.txt"); fault = 1
    elif tried == 0:
        with open(os.path.join(LOOKS, 'page_try.txt'), encoding='utf-8') as fh: last = [l for l in fh.read().splitlines() if l.strip()][-1]
        print("      the trial of the page's script holds: %s (looks\\page_try.txt)" % last.strip())
    if looked is not None:
        print('      the look at the page in a headless browser %s (looks\\page_look_1100.txt, page_look_380.txt)' % ('holds' if looked == 0 else 'FAILS'))
        fault = fault or (1 if looked else 0)
    print('--- times: %s' % '; '.join('%s %.0f s' % (j['tag'], j['took']) for j in ended), flush=True)
    took = time.time() - t_all
    print('--- the steps that ran side by side took %.0f s together; everything took %d min %02d s' % (t_group, int(took) // 60, int(took) % 60), flush=True)
    return fault


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
