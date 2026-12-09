# -*- coding: utf-8 -*-
"""make_all.py [--keep-frames] [--frames NAME] [--only s2|s3] [--no-try] : both slides, everything the reader is shown.

    python make_all.py                    for s2\\ and then s3\\: the frames (frames.py, all three fractals from nothing),
                                          the page, the three animated pictures, the still sheet, the trial of the
                                          page's script; then the sizes against their aims
    python make_all.py --keep-frames      the frames that are there are kept; only pages, animated pictures and sheets
    python make_all.py --frames standin   the same from the folder standin\\ inside s2\\ and s3\\ (frames never made
                                          anew); the results go into that folder, not beside the real ones

  per slide:
  1. frames.py                (left out with --keep-frames or --frames)
  2. make_page.py             <name>-slide.html
  3. make_gif.py              <name>-basilica.gif, <name>-rabbit.gif, <name>-twisted.gif
  4. make_sheet.py            <name>-sheet.png
  5. try_page.py              the page's script run on a made-up page (left out with --no-try; needs Windows' cscript)
  <name> is "straight-down" in s2\\ and "sphere" in s3\\ (NAME in each slide_common.py).

One step after the other, one process at a time (frames.py may start processes of its own). Every step runs inside
its slide's folder, with this folder on the path of Python's modules. Stops at the first step that fails and says
which. The last lines are the sizes against their aims (each page under 9 MB; each animated picture under 6 MB and
640 wide) and how long everything took. A switch that is not one of those above stops it before anything is made.
"""
import os, sys, subprocess, time, importlib.util
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SLIDES = ('s2', 's3')
AIM_PAGE_MB = 9.0
AIM_GIF_MB = 6.0
GIF_WIDE = 640


def common_of(folder):
    """the slide_common.py of one slide, loaded under a name of its own (the two slides have one each)"""
    spec = importlib.util.spec_from_file_location('slide_common_' + folder, os.path.join(HERE, folder, 'slide_common.py'))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def step(folder, title, script, args):
    print('--- %s: %s' % (folder, title), flush=True); t0 = time.time()
    env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'
    env['PYTHONPATH'] = HERE + (os.pathsep + env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
    sdir = os.path.join(HERE, folder)
    r = subprocess.run([sys.executable, os.path.join(sdir, script)] + args, env=env, cwd=sdir)
    print('    (%.0f s)' % (time.time() - t0), flush=True)
    return r.returncode


def parse(argv):
    flags = set(); opts = {}; i = 0
    while i < len(argv):
        a = argv[i]
        if a in ('--frames', '--only'):
            if i + 1 >= len(argv): raise SystemExit('%s needs a value' % a)
            opts[a] = argv[i + 1]; i += 2; continue
        if a not in ('--keep-frames', '--no-try'): raise SystemExit('unknown switch %s (known here: --keep-frames, --frames NAME, --only s2|s3, --no-try)' % a)
        flags.add(a); i += 1
    if '--only' in opts and opts['--only'] not in SLIDES: raise SystemExit('--only is s2 or s3')
    return flags, opts


def main(argv):
    t_all = time.time(); flags, opts = parse(argv)
    slides = [f for f in SLIDES if opts.get('--only', f) == f]
    other = opts.get('--frames'); tried = {}; outs = {}
    for folder in slides:
        sdir = os.path.join(HERE, folder)
        if other is not None:
            frames_dir = os.path.join(sdir, other)
            if not os.path.isdir(frames_dir): print('STOPPED: no folder %s' % frames_dir); return 1
            common = [frames_dir]; outs[folder] = frames_dir
            print('--- %s: the frames in %s are taken as they are' % (folder, frames_dir), flush=True)
        else:
            common = []; outs[folder] = sdir
            if '--keep-frames' in flags: print('--- %s: the frames that are there are kept' % folder, flush=True)
            else:
                if not os.path.isfile(os.path.join(sdir, 'frames.py')): print('STOPPED: %s has no frames.py' % sdir); return 1
                if step(folder, 'the frames (frames.py)', 'frames.py', []) != 0: print('STOPPED: %s\\frames.py failed' % folder); return 1
        for title, script in (('the page', 'make_page.py'), ('the animated pictures', 'make_gif.py'), ('the still sheet', 'make_sheet.py')):
            if step(folder, title, script, common) != 0: print('STOPPED: %s\\%s failed' % (folder, script)); return 1
        if '--no-try' not in flags: tried[folder] = step(folder, "the page's script on a made-up page", 'try_page.py', common)
    print('--- sizes', flush=True); bad = 0
    for folder in slides:
        S = common_of(folder); out = outs[folder]; T = S.load_timeline(os.path.join(out, 'frames') if other is None else out, S.FRACTALS[0][0])
        print('    %s  (frames of %d x %d; parts of %s frames)' % (out, T['size'][0], T['size'][1], ', '.join(str(s['last'] - s['first'] + 1) for s in T['stages'])))
        for name, aim in [(S.NAME + '-slide.html', AIM_PAGE_MB)] + [('%s-%s.gif' % (S.NAME, word), AIM_GIF_MB) for k, nm, word in S.FRACTALS] + [(S.NAME + '-sheet.png', None)]:
            p = os.path.join(out, name)
            if not os.path.isfile(p): print('      %-30s MISSING' % name); bad = 1; continue
            mb = S.mb(p); over = aim is not None and mb > aim; bad = bad or (1 if over else 0); more = ''
            if name.endswith(('.gif', '.png')):
                w, h = Image.open(p).size; more = '   %d x %d' % (w, h)
                if name.endswith('.gif') and w != GIF_WIDE: more += '   NOT %d wide' % GIF_WIDE; bad = 1
            print('      %-30s %5.2f MB%s%s' % (name, mb, '' if aim is None else ('   OVER the aim of %g MB' % aim if over else '   (aim: under %g MB)' % aim), more))
        t = tried.get(folder)
        if t == 2: print("      the page's script was not tried (no cscript on this machine)")
        elif t == 3: print("      the page's script was not found in the page: a FAULT of the page"); bad = 1
        elif t not in (None, 0): print("      the trial of the page's script FAILS: see looks\\page_try.txt there"); bad = 1
        elif t == 0: print("      the trial of the page's script holds (looks\\page_try.txt there)")
    took = time.time() - t_all
    print('--- everything took %d min %02d s' % (int(took) // 60, int(took) % 60), flush=True)
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
