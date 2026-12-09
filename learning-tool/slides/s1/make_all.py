# -*- coding: utf-8 -*-
"""make_all.py [frames folder] [--keep-frames] [--out folder] [--no-try] : everything the reader is shown, in order.

    python s1\\make_all.py                  the frames (s1\\frames.py, all three fractals from nothing), then the
                                               page, the three animated pictures and the still sheet, then the sizes
    python s1\\make_all.py --keep-frames    the frames that are there are kept; only page, animated pictures and sheet
    python s1\\make_all.py <folder>         the same from another frames folder (its frames are never made anew);
                                               the results go into that folder unless --out names another

  1. frames.py                (left out with --keep-frames or with another frames folder)
  2. make_page.py             three-wishes-slide.html
  3. make_gif.py              three-wishes-basilica.gif, three-wishes-rabbit.gif, three-wishes-twisted.gif
  4. make_sheet.py            three-wishes-sheet.png
  5. try_page.py              the page's script run on a made-up page (left out with --no-try; needs Windows' cscript)

One step after the other, one process at a time (frames.py starts processes of its own). Stops at the first step that
fails and says which. The last lines are the sizes against their aims (page 9 MB, each animated picture 6 MB) and how
long everything took. A switch that is not one of those above stops it before anything is made.
"""
import os, sys, subprocess, time
import slide_common as S

HERE = os.path.dirname(os.path.abspath(__file__))
AIM_PAGE_MB = 9.0
AIM_GIF_MB = 6.0


def step(title, script, args):
    print('--- %s' % title, flush=True); t0 = time.time()
    env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'
    r = subprocess.run([sys.executable, os.path.join(HERE, script)] + args, env=env)
    print('    (%.0f s)' % (time.time() - t0), flush=True)
    return r.returncode


def main(argv):
    t_all = time.time()
    frames_dir, out_dir, flags, opts = S.parse_args(argv, valued=('--out',), known=('--keep-frames', '--no-try'))
    own = os.path.normcase(os.path.normpath(frames_dir)) == os.path.normcase(os.path.normpath(S.DEFAULT_FRAMES))
    common = [frames_dir, '--out', out_dir]
    if own and '--keep-frames' not in flags:
        if step('the frames (frames.py)', 'frames.py', []) != 0: print('STOPPED: frames.py failed'); return 1
    else:
        print('--- the frames in %s are kept as they are' % frames_dir, flush=True)
    for title, script in (('the page', 'make_page.py'), ('the animated pictures', 'make_gif.py'), ('the still sheet', 'make_sheet.py')):
        if step(title, script, common) != 0: print('STOPPED: %s failed' % script); return 1
    tried = None
    if '--no-try' not in flags: tried = step("the page's script on a made-up page", 'try_page.py', common)
    print('--- sizes', flush=True); bad = 0
    for name, aim in [('three-wishes-slide.html', AIM_PAGE_MB)] + [('three-wishes-%s.gif' % word, AIM_GIF_MB) for k, nm, word in S.FRACTALS] + [('three-wishes-sheet.png', None)]:
        p = os.path.join(out_dir, name)
        if not os.path.isfile(p): print('    %-28s MISSING' % name); bad = 1; continue
        mb = S.mb(p); over = aim is not None and mb > aim; bad = bad or (1 if over else 0)
        print('    %-28s %5.2f MB%s' % (name, mb, '' if aim is None else ('   OVER the aim of %g MB' % aim if over else '   (aim: under %g MB)' % aim)))
    print('    in %s' % out_dir)
    if tried == 2: print("    the page's script was not tried (no cscript on this machine)")
    elif tried == 3: print("    the page's script was not found in the page: a FAULT of the page"); bad = 1
    elif tried not in (None, 0): print("    the trial of the page's script FAILS: see looks\\page_try.txt"); bad = 1
    took = time.time() - t_all
    print('--- everything took %d min %02d s' % (int(took) // 60, int(took) % 60), flush=True)
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
