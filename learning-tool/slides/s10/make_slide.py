# -*- coding: utf-8 -*-
"""make_slide.py [--keep-frames] [--no-check] [--look] [--procs n] : the whole slide from nothing.

    python make_slide.py                  everything, with at most 4 processes at a time beside this one
    python make_slide.py --procs 3        the same with at most 3 beside this one
    python make_slide.py --keep-frames    the frames and the set that are there are kept; the rest is made anew
    python make_slide.py --look           at the end the built page is also opened in a headless browser (look_page.py)

  1. mset.py --count           one folder up: the flat shape and the counts of the eleven options with a reset. It makes
                               only what is not kept yet (from nothing about a minute, otherwise a second)
  2. frames.py                 the 37 frames and set_9.json, taken from the shared script of the shapes (one folder
                               up). Left out with --keep-frames
  3. at the same time:
       frames.py --check       the checks by numbers (left out with --no-check)
       make_page.py            <NAME>-slide.html
  4. look_page.py              only with --look: the built page in a headless browser at 1100 and at 380 wide
  NAME is slide_common.NAME. This slide has one shape and nothing plays: no animated pictures, no still sheets, and
  no trial of the page's script on a made-up page (the look in the browser is its trial).

Before anything is made the results of an earlier run are removed (with --keep-frames all but the frames and the
set), so nothing old can be taken for new. What each step printed is shown when the step has ended and is kept in
looks\\made_<step>.txt. The last lines are where the pictures came from, the page's size against its aim (under
2 MB) and how long everything took. Ends with 0 when every step ended well and the aim is met. A switch that is not
one of those above stops it before anything is made.
"""
import os, sys, subprocess, time, shutil
import slide_common as S

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
LOOKS = os.path.join(HERE, 'looks')
AIM_PAGE_MB = 2.0
PROCS = 4


def begin(job):
    """starts one step as a process of its own; what it prints goes into looks\\made_<step>.txt"""
    env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'
    env['PYTHONPATH'] = UP + (os.pathsep + env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
    job['log'] = os.path.join(LOOKS, 'made_%s.txt' % job['tag']); job['out'] = open(job['log'], 'w', encoding='utf-8'); job['t0'] = time.time()
    job['proc'] = subprocess.Popen([sys.executable, job['script']] + job['args'], env=env, cwd=os.path.dirname(job['script']), stdout=job['out'], stderr=subprocess.STDOUT)


def end(job):
    job['out'].close(); job['code'] = job['proc'].returncode; job['took'] = time.time() - job['t0']
    print('--- %s  (%s %s)  %.0f s%s' % (job['title'], os.path.relpath(job['script'], HERE), ' '.join(job['args']), job['took'], '' if job['code'] == 0 else '   ENDED WITH %d' % job['code']), flush=True)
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


def job(tag, title, script, args=(), folder=HERE):
    return {'tag': tag, 'title': title, 'script': os.path.join(folder, script), 'args': list(args)}


def main(argv):
    t_all = time.time(); flags = set(); procs = PROCS; i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--procs':
            if i + 1 >= len(argv) or not argv[i + 1].isdigit() or int(argv[i + 1]) < 1: raise SystemExit('--procs needs a number, 1 or more')
            procs = int(argv[i + 1]); i += 2; continue
        if a not in ('--keep-frames', '--no-check', '--look'): raise SystemExit('unknown switch %s (known here: --keep-frames, --no-check, --look, --procs n)' % a)
        flags.add(a); i += 1
    keep = '--keep-frames' in flags; page = os.path.join(HERE, S.NAME + '-slide.html'); set_file = os.path.join(HERE, 'set_%d.json' % S.K)
    if os.path.isfile(page): os.remove(page)
    if os.path.isdir(LOOKS):
        for name in os.listdir(LOOKS):
            if name.startswith('made_') or ('--look' in flags and name.startswith(('page_1100_', 'page_380_', 'page_look_'))): os.remove(os.path.join(LOOKS, name))
    if not keep:
        shutil.rmtree(os.path.join(HERE, 'frames'), ignore_errors=True)
        if os.path.isfile(set_file): os.remove(set_file)
    os.makedirs(LOOKS, exist_ok=True)
    print('the slide "%s", with at most %d processes at a time beside this one%s' % (S.NAME, procs, '; the frames that are there are kept' if keep else ''), flush=True)
    # the two steps that wait while their own processes work get one fewer, so that with this script never more than procs + 1 run
    own = str(max(1, procs - 1))
    ended = run([job('count', 'the shape: what is not counted yet', 'mset.py', ['--count', '--procs', own], UP)], 1)
    if ended[-1]['code'] != 0: print('STOPPED: mset.py failed'); return 1
    if not keep:
        ended += run([job('frames', 'the frames', 'frames.py', ['--procs', own])], 1)
        if ended[-1]['code'] != 0: print('STOPPED: frames.py failed'); return 1
    group = [job('page', 'the page', 'make_page.py')]
    if '--no-check' not in flags: group += [job('check', 'the checks by numbers', 'frames.py', ['--check'])]
    t_group = time.time(); ended += run(group, procs); t_group = time.time() - t_group
    bad = [j for j in ended if j['code'] != 0]; looked = None
    if '--look' in flags and not any(j['tag'] == 'page' for j in bad):
        ended += run([job('look', 'the built page in a headless browser', 'look_page.py')], 1); looked = ended[-1]['code']
    print('--- what was made', flush=True); fault = 1 if bad else 0
    for j in bad: print('    FAILED: %s %s (looks\\made_%s.txt)' % (os.path.relpath(j['script'], HERE), ' '.join(j['args']), j['tag']))
    T = S.load_set(os.path.join(HERE, 'frames'))
    print('    frames of %d x %d: %d (%d options in %d views, and all twelve); the pictures and the facts are %s' % (
        T['size'][0], T['size'][1], len(T['paths']), len(S.OPTIONS), len(S.VIEWS), T['from'] or 'of unknown origin'))
    name = os.path.basename(page)
    if not os.path.isfile(page): print('      %-34s MISSING' % name); fault = 1
    else:
        mb = S.mb(page); over = mb > AIM_PAGE_MB; fault = fault or (1 if over else 0)
        print('      %-34s %5.2f MB%s' % (name, mb, '   OVER the aim of %g MB' % AIM_PAGE_MB if over else '   (aim: under %g MB)' % AIM_PAGE_MB))
    if looked is not None:
        print('      the look at the page in a headless browser %s (looks\\page_look_1100.txt, page_look_380.txt)' % ('holds' if looked == 0 else 'FAILS'))
        fault = fault or (1 if looked else 0)
    print('--- times: %s' % '; '.join('%s %.0f s' % (j['tag'], j['took']) for j in ended), flush=True)
    took = time.time() - t_all
    print('--- the steps that ran side by side took %.0f s together; everything took %d min %02d s' % (t_group, int(took) // 60, int(took) % 60), flush=True)
    return fault


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
