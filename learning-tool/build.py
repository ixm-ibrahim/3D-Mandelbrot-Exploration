# -*- coding: utf-8 -*-
# build.py : the learning tool, with parts A, B, C and D told as slides.
# It takes the frame page (frame.html: the tool with its parts A and C to F) and changes one thing: while part A, B, C
# or D is open, the shared panel is hidden and a slide viewer stands in its place (Back, Next, one button for each
# slide, the slide's own page in a frame). Each slide page becomes a file of its own, a/slide-NN.html, b/slide-NN.html,
# c/slide-NN.html or d/slide-NN.html, with a few lines added at its end that tell the tool how tall the slide is and
# which fractal is shown, and take the fractal from the tool.
#   python build.py               -> site\index.html, site\a\slide-01.html ..., site\b\..., site\c\..., site\d\... (the folder is made anew)
#   python build.py --upto 7      -> of part B only the slides 1 to 7
#   python build.py --without-a   -> part A stays as the frame page has it (its slides are not needed then)
#   python build.py --without-c   -> part C stays as the frame page has it (its slides are not needed then)
#   python build.py --without-d   -> part D stays as the frame page has it (its slides are not needed then)
#   python build.py --only ab     -> a tool that holds parts A and B alone; --only c: part C alone; --only d: part D alone.
#                                    Each goes to a place of its own (one place may hold 256 MiB), and the parts it does
#                                    not hold lead to the other places: --elsewhere ab=ADDRESS,c=ADDRESS,d=ADDRESS says
#                                    where each of the other tools is (a tool that is not named: its parts say that
#                                    they stand elsewhere and no more; one bare ADDRESS: every other tool is there)
#   python build.py --only c --slides 1-7   -> a tool that holds those slides of part C alone (a part whose shapes are
#                                    more than one place may hold goes to two places or more). The buttons of the
#                                    part's other slides, Back before its first slide and Next after its last lead to
#                                    the tool that holds them: --elsewhere ...,c=ADDRESS (every other slide of the part
#                                    is there) or ...,c:8-10=ADDRESS (those slides are); a slide that is not named says
#                                    no more than that it stands elsewhere. An address ends in #part-d-8: part C, slide 8.
#   python build.py --only c --slides 8-10 --choices 8:5-6   -> of slide 8's second menu the tool holds the choices 5 to 6
#                                    alone (a slide whose shapes are more than one place may hold is dealt out by the
#                                    choices of that menu). The other choices are marked in the menu and lead to the
#                                    tool that holds them: --elsewhere ...,c:8.1-4=ADDRESS (such an address ends in
#                                    #part-d-8.3: part C, slide 8, the menu's third choice)
#   python build.py --only c --slides 1-7 --finest 3   -> of the solids of the finest grid (the Resolution menu's last
#                                    choice) the tool holds those of approach 3 alone: every approach's are more than
#                                    one place may hold, and the slides of a part share them, so they are dealt out by
#                                    approach and not by slide (--finest 1-2: of approaches 1 and 2). For another
#                                    approach the choice is marked and leads to the tool that holds its finest solids:
#                                    --elsewhere ...,c~1=ADDRESS,c~2=ADDRESS (that tool holds the same slides; such an
#                                    address ends in #part-d-3-w1-k3-r2: part C, slide 3, approach 1, fractal 3, the
#                                    menu's third resolution). An approach that is not named there: the choice is greyed.
#                                    ...,c~3:8-8=ADDRESS: approach 3's finest solids of the slides 8 to 8 stand there (and
#                                    those of its other slides where c~3=ADDRESS says, if that is given)
#   python build.py --only c --slides 2-8 --finest 2 --opens-with 2   -> the menu "Vertical bulbs" opens on approach 2
#                                    (a tool that holds one approach's finest solids opens on that approach), unless
#                                    the reader picked another in this tool before or the address names one
#   python build.py --only c --slides 10-10 --finest 3 --finest-fractals 10:0,1   -> of slide 10's finest solids the
#                                    tool holds those of the fractals 0 and 1 only (the numbers that end an address:
#                                    k0 the Basilica, k1 the Rabbit, k3 Twisted). For another fractal the menu's last
#                                    choice is marked and leads to the tool that holds its finest solids of that
#                                    slide: --elsewhere ...,c~3:10-10=ADDRESS (a tool built the same way with the
#                                    other fractals named: --finest-fractals 10:3)
#   python build.py --site DIR    -> the tool goes to DIR beside this file (unless given: site)
#   python build.py --pages DIR   -> the slide pages are read from DIR\a1 ..., DIR\s1, DIR\b2 ... DIR\b10, DIR\s11 and DIR\c1 ... (unless given: slides\)
#   python build.py --py DIR      -> with the Python that works a slide out for a fractal of the reader's own (the Custom
#                                    button of the slides in space): DIR holds Pyodide's files, pyrun.py lays them out
#                                    as site\py\. Without it the tool has no such button.
#   python build.py --py-given    -> with that button, for a place where the tool may not carry Python: site\py\ holds the
#                                    slides' programs and the worker only, and the READER hands Pyodide's files to the
#                                    page, once (a box above the slide; pyrun.py and pyrun_given.py say which files)
#   python build.py --py-given --py-js DIR   -> the same, with Pyodide's two programs taken from DIR into site\py\ and not
#                                    from Pyodide's public place: to try the handing over on a machine without the net
# The finer solids of a slide that has tiles for them (slides\cslide.py --tiles: slides\<slide>\tiles_<k>..._g<G>.json)
# are taken out of its page: the part's folder holds the tiles once for all its slides, t<k>.json (which tiles each
# solid has and where their bytes lie) with t<k>a-NNN.txt (every place of the grid: the menu's High) and t<k>b-NNN.txt
# (a grid four times as fine: Highest), and the page names the solids that show at each step's end. (The files of
# tiles are text, their bytes written in base64: the place the tool is published to serves no file of bare bytes.)
#   python build.py --without-tiles   -> the pages keep their own finer solids, and no tiles are laid out
import io, os, re, sys, json, shutil, base64
import dense
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, 'frame.html')
SITE = os.path.join(HERE, sys.argv[sys.argv.index('--site') + 1] if '--site' in sys.argv else 'site')
ONLY = sys.argv[sys.argv.index('--only') + 1].lower() if '--only' in sys.argv else None
ELSEWHERE = sys.argv[sys.argv.index('--elsewhere') + 1] if '--elsewhere' in sys.argv else None
# the tools the parts are dealt out to, and the parts each holds (by the part's key in the frame page: part C is 'd', part D is 'e')
TOOLS = (('ab', ('a', 'b')), ('c', ('d',)), ('d', ('e',)))
PART_WORD = {'a': 'Part A', 'b': 'Part B', 'd': 'Part C', 'e': 'Part D'}
assert ONLY in (None,) + tuple(t for t, keys in TOOLS), '--only ab (parts A and B), --only c (part C) or --only d (part D)'
assert ONLY or not ELSEWHERE, '--elsewhere goes with --only'
if ELSEWHERE and '=' not in ELSEWHERE: ELSEWHERE = ','.join('%s=%s' % (t, ELSEWHERE) for t, keys in TOOLS if t != ONLY)
ELSEWHERE = dict(item.split('=', 1) for item in ELSEWHERE.split(',')) if ELSEWHERE else {}
# the slides of the one part the tool holds, where it does not hold them all: (first, last)
SLIDES_ONLY = tuple(int(x) for x in sys.argv[sys.argv.index('--slides') + 1].split('-')) if '--slides' in sys.argv else None
assert SLIDES_ONLY is None or (ONLY in ('c', 'd') and len(SLIDES_ONLY) == 2 and 1 <= SLIDES_ONLY[0] <= SLIDES_ONLY[1]), '--slides FIRST-LAST goes with --only c or --only d'
# where the part's other slides stand: [(first, last, the address)], from --elsewhere c=ADDRESS or c:8-10=ADDRESS
ELSE_SLIDES = []
# of one slide's second menu the tool may hold some choices only: (the slide, the first choice it holds, the last),
# and where the others stand: [(first, last, the address)], from --elsewhere c:8.1-4=ADDRESS
CHOICES = None
if '--choices' in sys.argv:
    m = re.match(r'(\d+):(\d+)-(\d+)$', sys.argv[sys.argv.index('--choices') + 1])
    assert m and SLIDES_ONLY, '--choices SLIDE:FIRST-LAST goes with --slides'
    CHOICES = tuple(int(x) for x in m.groups())
    assert SLIDES_ONLY[0] <= CHOICES[0] <= SLIDES_ONLY[1] and 1 <= CHOICES[1] <= CHOICES[2], '--choices: a slide the tool holds, and its choices FIRST-LAST'
ELSE_CHOICES = []
# of the finest grid's solids the tool may hold those of some approaches only (--finest 3, --finest 1-2), and where
# the others' stand: [(approach, first slide, last slide, the address)], from --elsewhere c~1=ADDRESS (every slide) or
# c~3:8-8=ADDRESS (those slides)
FINEST_HELD = None
if '--finest' in sys.argv:
    m = re.match(r'(\d)(?:-(\d))?$', sys.argv[sys.argv.index('--finest') + 1])
    assert m and ONLY == 'c', '--finest APPROACH or FIRST-LAST goes with --only c'
    FINEST_HELD = set(range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1))
# of one slide's finest solids the tool may hold those of some fractals only: (the slide, the fractals), from
# --finest-fractals 10:0,1 (the others' stand where --elsewhere c~3:10-10=ADDRESS says: the approach is the slide's)
FINEST_K = None
if '--finest-fractals' in sys.argv:
    m = re.match(r'(\d+):(\d(?:,\d)*)$', sys.argv[sys.argv.index('--finest-fractals') + 1])
    assert m and FINEST_HELD is not None and SLIDES_ONLY, '--finest-fractals SLIDE:K,K goes with --finest and --slides'
    FINEST_K = (int(m.group(1)), set(int(x) for x in m.group(2).split(',')))
    assert SLIDES_ONLY[0] <= FINEST_K[0] <= SLIDES_ONLY[1], '--finest-fractals: a slide the tool holds'
OPENS_WITH = sys.argv[sys.argv.index('--opens-with') + 1] if '--opens-with' in sys.argv else None
assert OPENS_WITH in (None, '1', '2', '3'), '--opens-with 1, 2 or 3'
ELSE_FINEST = []
for t in sorted(ELSEWHERE):
    mf = re.match(r'([a-z]+)~(\d)(?::(\d+)-(\d+))?$', t)
    if mf and mf.group(1) == ONLY and FINEST_HELD is not None: ELSE_FINEST.append((int(mf.group(2)), int(mf.group(3) or 1), int(mf.group(4) or 10 ** 6), ELSEWHERE.pop(t)))


def finest_at(ap, n):
    """the address of the tool that holds the finest solids of approach ap for slide n (the narrowest range of slides
    that names it), or None"""
    at = sorted((b - a, addr) for q, a, b, addr in ELSE_FINEST if q == ap and a <= n <= b)
    return at[0][1] if at else None


for t in sorted(ELSEWHERE):
    m = re.match(r'([a-z]+)(?::(\d+)-(\d+))?$', t); mc = re.match(r'([a-z]+):(\d+)\.(\d+)-(\d+)$', t)
    if SLIDES_ONLY and m and m.group(1) == ONLY: ELSE_SLIDES.append((int(m.group(2) or 1), int(m.group(3) or 10 ** 6), ELSEWHERE.pop(t)))
    elif CHOICES and mc and mc.group(1) == ONLY and int(mc.group(2)) == CHOICES[0]: ELSE_CHOICES.append((int(mc.group(3)), int(mc.group(4)), ELSEWHERE.pop(t)))
for t, at in list(ELSEWHERE.items()) + [(ONLY, at) for a, b, at in ELSE_SLIDES + ELSE_CHOICES] + [(ONLY, at) for q, a, b, at in ELSE_FINEST]:
    assert t in dict(TOOLS) and (t != ONLY or SLIDES_ONLY or FINEST_HELD is not None), '--elsewhere: %s is not another tool' % t
    assert re.match(r'https://claude\.ai/[A-Za-z0-9/_-]+$', at), '--elsewhere: the address of the other tool, without anything after it'
PAGES = sys.argv[sys.argv.index('--pages') + 1] if '--pages' in sys.argv else os.path.join(HERE, 'slides')
PY = sys.argv[sys.argv.index('--py') + 1] if '--py' in sys.argv else None
PYG = '--py-given' in sys.argv
PYJS = sys.argv[sys.argv.index('--py-js') + 1] if '--py-js' in sys.argv else None
assert not (PY and PYG), 'either --py DIR (the tool carries Python) or --py-given (the reader hands it over)'
assert PYG or not PYJS, '--py-js goes with --py-given'
# number, the slide's folder, its page there, the words on its button, and how the slide is run:
#   'plays'   it has steps and plays by itself: the tool starts it when it is shown and stops it when it is left
#   'waits'   it has fractal buttons and a play button, but waits for the reader: it is not started or stopped from outside
#   'steps'   it has steps and a play button like a slide that plays, but waits for the reader as well (a slide on which
#             the reader chooses in a menu what is shown: part B's slides 9 and 10)
#   'still'   one shape whatever the fractal, and nothing plays: no fractal buttons, no steps, no play button
# slides 2 to 7, 9 and 10 are told as shapes in space: their pages are made by slides\cslide.py from slides\b2 ... b7,
# b9 and b10, which draw with the old slides' own code (slides\bspace.py) and show the counted shapes as solids
# (slides\optshape.py): python slides\cslide.py b2, and so on. Slides 7, 9 and 10 have a menu (the five picks, the
# twelve options): python slides\cslide.py b7 --way 2 ... first, see slides\b7\frames.py, b9\frames.py, b10\frames.py
SLIDES_B = [
    (1, 's1', 'three-wishes-slide.html', 'What we want', 'plays'),
    (2, 'b2', 'straight-down-slide.html', 'Straight down', 'plays'),
    (3, 'b3', 'sphere-slide.html', 'A sphere', 'plays'),
    (4, 'b4', 'stay-or-fly-off-slide.html', 'Stay or fly off', 'plays'),
    (5, 'b5', 'two-ends-slide.html', 'The two ends', 'plays'),
    (6, 'b6', 'the-3d-shape-slide.html', 'The 3D shape', 'plays'),
    (7, 'b7', 'the-reset-slide.html', 'A reset', 'plays'),
    (8, 'b8', 'two-points-slide.html', 'Two points', 'plays'),
    (9, 'b9', 'every-option-slide.html', 'Every option', 'steps'),
    (10, 'b10', 'its-own-c-slide.html', 'The Mandelbrot set', 'steps'),
    (11, 's11', 'on-to-part-c-slide.html', 'On to part C', 'plays'),
]
# part A's slides: the steps of part A in the frame page, each shown as a slide whose picture the frame page's engine
# draws live inside the slide's own page (slides\alive.py; their pages are made by slides\cslide.py: python slides\cslide.py a1, and so on)
SLIDES_A = [
    (1, 'a1', 'the-2d-fractal-and-its-bulbs-slide.html', 'The bulbs', 'plays'),
    (2, 'a2', 'squaring-a-point-slide.html', 'Squaring a point', 'plays'),
    (3, 'a3', 'squaring-a-disc-slide.html', 'Squaring a disc', 'plays'),
    (4, 'a4', 'one-iteration-slide.html', 'One iteration', 'plays'),
    (5, 'a5', 'repeat-the-iteration-slide.html', 'Repeat it', 'plays'),
    (6, 'a6', 'the-lathe-slide.html', 'The Lathe', 'plays'),
    (7, 'a7', 'the-rabbits-page-slide.html', "The Rabbit's page", 'plays'),
    (8, 'a8', 'what-the-lathe-gives-slide.html', 'What the Lathe gives', 'plays'),
    (9, 'a9', 'the-inflation-wish-slide.html', 'The inflation wish', 'plays'),
]
# part C's slides (their pages are made by slides\cslide.py: python slides\cslide.py c1, and so on)
SLIDES_C = [
    (1, 'c1', 'what-we-expect-slide.html', 'What we expect', 'plays'),
    (2, 'cw', 'three-ways-to-stand-a-bulb-upright-slide.html', 'Vertical bulbs: three approaches', 'plays'),
    (3, 'cy', 'the-line-across-slide.html', 'The line across', 'plays'),
    (4, 'c2', 'bulbs-on-bulbs-slide.html', 'Bulbs on bulbs', 'plays'),
    (5, 'c3', 'where-the-bulb-spines-come-from-slide.html', 'Where the bulb spines come from', 'plays'),
    (6, 'c4', 'where-the-vertical-bulbs-come-from-slide.html', 'Where the vertical bulbs come from', 'plays'),
    (7, 'c5', 'which-bulb-spine-slide.html', 'Which bulb spine', 'plays'),
    (8, 'c6', 'one-test-for-every-point-slide.html', 'One test for every point', 'plays'),
    (9, 'c9', 'mandelbrot-set-with-vertical-bulbs-slide.html', 'The Mandelbrot set', 'plays'),
    (10, 'c8', 'the-surface-bulb-wish-slide.html', 'The surface bulb wish', 'plays'),
]
# part D's slides (their pages are made by slides\cslide.py: python slides\cslide.py dt; dt and dm have a menu of six: also --way 2 ... --way 6,
# d3 one of three: --way 2 and --way 3; then --page)
SLIDES_D = [
    (1, 'dt', 'techniques-to-fill-a-triangle-slide.html', 'Techniques to fill a triangle', 'plays'),
    (2, 'dm', 'what-each-technique-gives-slide.html', 'What each technique gives', 'plays'),
    (3, 'd2', 'filling-the-skin-between-the-lines-slide.html', 'Filling the skin', 'plays'),
    (4, 'd3', 'other-ways-to-fill-the-skin-slide.html', 'Other fillings', 'plays'),
]
upto = int(sys.argv[sys.argv.index('--upto') + 1]) if '--upto' in sys.argv else len(SLIDES_B)
# the parts told as slides: the part's key in the frame page, the folder its slide pages go to, its letter, its
# slides, and where Next leads after its last slide (that part's key, the words on the button)
SETS = [] if '--without-a' in sys.argv or ONLY not in (None, 'ab') else [('a', 'a', 'A', SLIDES_A, ('b', 'Part B'))]
if ONLY in (None, 'ab'): SETS.append(('b', 'b', 'B', [r for r in SLIDES_B if r[0] <= upto], ('d', 'Part C')))
if '--without-c' not in sys.argv and ONLY in (None, 'c'): SETS.append(('d', 'c', 'C', SLIDES_C, ('e', 'Part D')))
if '--without-d' not in sys.argv and ONLY in (None, 'd'): SETS.append(('e', 'd', 'D', SLIDES_D, ('f', 'Part E')))
# the parts this tool does not hold, which stand in another tool: the part's key -> its name and where it is
# (that tool's address, with the part to open named after it; None: not known yet)
OUT_PARTS = dict((key, {'word': PART_WORD[key], 'at': ELSEWHERE[t] + '#part-' + key if t in ELSEWHERE else None})
                 for t, keys in TOOLS if ONLY and t != ONLY for key in keys)
# part D is told anew as slides, under another name than the frame page gives it: the frame page's part D went on
# with the vertical bulbs; the slides' part D is the wish for the bulbs on the rest of the skin
PART_D_OLD, PART_D_NEW = u'Vertical bulbs: the options', u'Surface bulbs: what we expect'
PART_D_SLIDES = any(key == 'e' for key, folder, letter, rows, after in SETS) or 'e' in OUT_PARTS
def _held(n): return SLIDES_ONLY is None or SLIDES_ONLY[0] <= n <= SLIDES_ONLY[1]
SETS = [(key, folder, letter, [(n, os.path.join(PAGES, d, f) if _held(n) else None, w, kind) for n, d, f, w, kind in rows], after) for key, folder, letter, rows, after in SETS]
# the slides of the part that stand in another tool: the slide's number -> that tool's address with the part and the
# slide named after it ('' where no address was given: the slide's button says that it stands elsewhere and no more)
AWAY = {}
for key, folder, letter, rows, after in SETS:
    assert not SLIDES_ONLY or SLIDES_ONLY[1] <= len(rows), '--slides: part %s has %d slides' % (letter, len(rows))
    for n, p, w, kind in rows:
        if p is None:
            at = [addr for a, b, addr in ELSE_SLIDES if a <= n <= b]
            AWAY[n] = at[-1] + '#part-%s-%d' % (key, n) if at else ''
            continue
        assert os.path.exists(p), 'missing: slide %d of part %s, %s (made by %s)' % (n, letter, p, 'make_slide.py in its folder' if letter == 'B' else 'slides/cslide.py')

SEARCH = ('A learning tool about how a flat fractal made by squaring can be grown into a 3D shape, step by step. '
          'Part A gives the 2D formula in playing slides, part B tells how a point in space gets a sphere and which choices that brings, '
          'part C tells where vertical bulbs come from: each bulb stood upright on its spine, three approaches to that, what test of a point gives them, '
          'each inflation mixed with each approach, and the same for the Mandelbrot set. '
          'Part D begins with what we expect on the skin between the flat bulbs and the vertical bulbs; the later parts go on with bulbs all over the surface.')
assert len(SEARCH) < 600

# ---- one line of each slide page's own script is changed: which fractal it opens on
FIRST_OLD = u'var chosen = order[0];'
FIRST_NEW = (u"var chosen = (function () { try { var m = /[#&]k=([0-9])/.exec(window.location.hash || ''); "
             u"if (m && order.indexOf(m[1]) >= 0) { return m[1]; } } catch (e) {} return order[0]; }());")

# ---- the lines added to the end of each slide page
HELPER = u"""<script>
/* Inside the tool's frame: tells the tool how tall this slide is, which fractal is shown and what its buttons say,
   and takes the fractal and the presses on the tool's bar from it. */
(function () {
  if (window.parent === window) return;
  var last = 0, AUTO = __AUTO__;   /* AUTO: this slide plays by itself when it opens */
  document.documentElement.setAttribute('data-auto', AUTO ? '1' : '0');
  function tall() {
    var m = document.querySelector('main'); if (!m) return;
    var h = Math.ceil(m.getBoundingClientRect().height);
    if (h && h !== last) { last = h; parent.postMessage({ ltSlide: 1, tall: h }, '*'); }
  }
  function shown() {
    var b = document.querySelector('#fractals button[aria-pressed="true"]');
    return b ? b.getAttribute('data-k') : null;
  }
  /* The tool asks for another fractal: until the first picture of that fractal is drawn (its pictures may still be
     unpacked), the picture's place stays empty, so that the fractal before is not shown under the new name. */
  var cv = document.querySelector('.picture canvas') || document.querySelector('canvas'), veiled = 0;
  function unveil() { if (veiled) { clearTimeout(veiled); veiled = 0; if (cv) cv.style.visibility = ''; } }
  function veil() { if (!cv) return; unveil(); cv.style.visibility = 'hidden'; veiled = setTimeout(unveil, 8000); }
  if (cv && window.CanvasRenderingContext2D) {
    ['drawImage', 'putImageData'].forEach(function (name) {
      var draw = CanvasRenderingContext2D.prototype[name];
      CanvasRenderingContext2D.prototype[name] = function () {
        var r = draw.apply(this, arguments);
        if (veiled && this.canvas === cv) unveil();
        return r;
      };
    });
  }
  /* The tool shows this slide's buttons in its own bar, which stays in sight while the page is scrolled. What the
     buttons say goes to the tool whenever it changes; a press on the bar comes back as a press here. Once the tool
     says that it shows the bar, the buttons are not shown a second time in the slide. */
  var ROWS = ['fractals', 'ways', 'views', 'stages'], sent = '', due = 0, barred = false;
  /* a row's buttons and menus, in their order (a row the page itself does not show, the one fractal button of a slide
     with one shape, has none). A menu (a select in a label) goes to the tool as its label's word, its choices, their
     groups and the one chosen */
  function buttons(id) { var r = document.getElementById(id); return r && !r.hidden ? [].slice.call(r.querySelectorAll('button, select')) : []; }
  function bar() {
    var out = [], t;
    due = 0;
    ROWS.forEach(function (id) {
      var items = buttons(id).map(function (b) {
        var w = b.parentNode.firstChild;
        if (b.tagName === 'SELECT') {
          return { t: (w && w.nodeType === 3 ? w.nodeValue : '').trim(), menu: [].map.call(b.options, function (o) { return o.textContent; }), at: b.selectedIndex,
                   no: [].map.call(b.options, function (o) { return o.disabled ? '1' : '0'; }).join(''),
                   groups: [].map.call(b.querySelectorAll('optgroup'), function (g) { return [g.label, g.children.length]; }), off: !!b.disabled, gone: !!b.hidden };
        }
        return { t: b.textContent, on: b.getAttribute('aria-pressed') === 'true', p: b.getAttribute('data-p'), play: b.id === 'play',
                 going: b.getAttribute('data-going') === '1', off: !!b.disabled, gone: !!b.hidden };
      });
      if (items.length) out.push({ id: id, items: items });
    });
    t = JSON.stringify(out);
    if (t !== sent) { sent = t; parent.postMessage({ ltSlide: 1, bar: out }, '*'); }
  }
  function soon() { if (!due) due = setTimeout(bar, 40); }
  document.addEventListener('change', soon, true);
  if (window.MutationObserver) {
    ROWS.forEach(function (id) {
      var r = document.getElementById(id);
      if (r) new MutationObserver(soon).observe(r, { subtree: true, attributes: true, childList: true, characterData: true });
    });
  }
  function hide() {
    var st, css = [];
    if (barred) return;
    barred = true;
    /* a row of buttons only goes as a whole; in a row that holds something else too, only its buttons go */
    ROWS.forEach(function (id) {
      var r = document.getElementById(id), i, only = true;
      if (!r) return;
      for (i = 0; i < r.children.length; i++) if (r.children[i].tagName !== 'BUTTON' && r.children[i].tagName !== 'LABEL') only = false;
      css.push('#' + id + (only ? '' : ' button'));
    });
    if (!css.length) return;
    st = document.createElement('style');
    st.textContent = css.join(',') + '{display:none!important}';
    document.head.appendChild(st);
  }
  window.addEventListener('resize', tall);
  if (window.ResizeObserver) { new ResizeObserver(tall).observe(document.querySelector('main') || document.body); }
  else { setInterval(tall, 500); }
  document.addEventListener('click', function (e) {
    var b = e.target && e.target.closest ? e.target.closest('#fractals button') : null;
    if (b) parent.postMessage({ ltSlide: 1, fractal: b.getAttribute('data-k') }, '*');
  }, true);
  /* a slide with ways of standing a bulb upright: the way the reader picks from its menu goes along to the other slides */
  document.addEventListener('change', function (e) {
    var b = e.target;
    if (b && b.id === 'waypick' && !b.disabled) parent.postMessage({ ltSlide: 1, way: b.value }, '*');
  }, true);
  /* A slide that offers a fractal of the reader's own (its Custom button): the tool works the slide out for it, in
     Python that runs in the tool's page, and holds its c for every slide. The button shows once the tool says that
     it has that Python (py). held: this slide waits, loaded ahead or left behind; it asks for nothing then. */
  var CU = window.SLIDE_CUSTOM || null, held = false, offered = false;
  function offer() {
    if (offered) return; offered = true;
    CU.on({
      ask: function (slide, x, y, w) { parent.postMessage({ ltSlide: 1, custom: { ask: 1, slide: slide, x: x, y: y, way: w } }, '*'); },
      set: function (x, y) { parent.postMessage({ ltSlide: 1, custom: { set: 1, x: x, y: y } }, '*'); },
      held: function () { return held; }
    });
  }
  /* A slide whose view can be sharpened (its button "Sharpen this view"): the tool works the part of the solids
     that is in view out anew, from a finer grid, in the same Python. The button shows once the tool says it has it. */
  var ZM = window.SLIDE_ZOOM || null, zoomOn = false;
  window.addEventListener('message', function (e) {
    var d = e.data; if (!d || d.ltTool !== 1 || e.source !== window.parent) return;
    var b, c;
    if (d.hold) held = true;
    if (d.show) held = false;
    if (CU && d.py) offer();
    if (ZM && d.py && !zoomOn) { zoomOn = true; ZM.on({ ask: function (q) { parent.postMessage({ ltSlide: 1, zoom: q }, '*'); } }); }
    if (ZM && zoomOn && d.zoom) {
      c = d.zoom;
      if (c.say != null) ZM.said(String(c.say).slice(0, 160));
      if (c.made) ZM.made(+c.made.id, c.made.data);
      if (c.failed) ZM.failed(+c.failed.id, String(c.failed.why).slice(0, 400));
    }
    if (CU && offered && d.cust) CU.take(+d.cust.x, +d.cust.y, !!d.cust.go);
    if (d.way != null && window.SLIDE_WAY) window.SLIDE_WAY(String(d.way).replace(/[^0-9]/g, ''));
    if (d.fractal != null && String(d.fractal) !== shown()) {
      b = document.querySelector('#fractals button[data-k="' + String(d.fractal).replace(/[^0-9]/g, '') + '"]');
      if (b) { veil(); b.click(); }
    }
    /* loaded ahead and not shown yet, or left behind: the play stops on the first still; shown: it plays from the start */
    if (d.hold && AUTO) { b = document.querySelector('#stages button[data-n="0"]'); if (b) b.click(); }
    if (d.show && AUTO) { b = document.getElementById('play'); if (b) { b.setAttribute('data-anew', '1'); b.click(); } }
    if (d.ask) { last = 0; tall(); }
    if (CU && offered && d.custom) {
      c = d.custom;
      if (c.say != null) CU.said(String(c.say).slice(0, 160));
      if (c.made) CU.made(+c.made.x, +c.made.y, +c.made.way, c.made.data);
      if (c.failed) CU.failed(+c.failed.x, +c.failed.y, +c.failed.way, String(c.failed.why).slice(0, 400));
    }
    if (CU && offered && d.show) CU.shown();
    if (d.bar) { hide(); sent = ''; bar(); }
    if (d.press && ROWS.indexOf(d.press.id) >= 0) {
      b = buttons(d.press.id)[+d.press.i];
      /* (a menu may go back to the choice it had: a choice that stands in another tool. So the bar is told anew) */
      if (b && b.tagName === 'SELECT') { b.selectedIndex = +d.press.v; b.dispatchEvent(new Event('change', { bubbles: true })); sent = ''; soon(); }
      else if (b) b.click();
    }
  });
  function ready() { tall(); parent.postMessage({ ltSlide: 1, ready: 1, fractal: shown() }, '*'); bar(); }
  if (document.readyState === 'complete') ready(); else window.addEventListener('load', ready);
})();
</script>
"""

# ---- the viewer: its styles, its markup, its script
STYLE = u"""<style>
/* parts B and C are told as slides: while one of them is open the reading column is wider, and the slide's own page stands in a frame */
.wrap.bs-on{max-width:1030px}
#bs{padding:.5rem 0}
#bs[hidden]{display:none}
/* what stays in sight while the page is scrolled: at the top the parts on one row (once the parts' own buttons are
   out of sight) and under it the open part's bar: for a part told as slides Back, the slides and Next, for any other
   part its row with Back, the step and Next, and under that the fractal buttons and the picture's own buttons of
   the slide that shows; at the bottom of the window that slide's steps and Play and, under them, Back and Next once
   more, until the page is scrolled to the slide's end, where they stand under it */
:root{--lt-fill:#9ad6bf}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--lt-fill:#2f7d63}}
:root[data-theme="dark"]{--lt-fill:#2f7d63}
#ltp{position:sticky;top:0;height:0;z-index:30;margin-top:-14px}
#ltp .ltp-in{position:absolute;left:-6px;right:-6px;top:0;height:38px;box-sizing:border-box;padding:4px 6px;display:flex;align-items:center;gap:6px;
background:var(--bg);opacity:0;pointer-events:none;transition:opacity .12s;overflow-x:auto;white-space:nowrap}
#ltp.on .ltp-in{opacity:1;pointer-events:auto}
#ltp button{flex:0 0 auto;background:var(--panel);color:inherit;border:1px solid var(--line);border-radius:8px;padding:3px 10px;font:inherit;font-size:13px;line-height:1.4;cursor:pointer}
#ltp button[aria-pressed="true"]{background:var(--accent-soft);border-color:var(--accent);font-weight:600}
/* a part that stands in the other tool: its tab, its button on the one row and Next before it are links that lead there */
#ltp a{flex:0 0 auto;background:var(--panel);color:inherit;border:1px solid var(--line);border-radius:8px;padding:3px 10px;font:inherit;font-size:13px;line-height:1.4;text-decoration:none}
.wrap #ytabs a.lt-out{min-width:0;box-sizing:border-box;text-align:left;display:flex;flex-direction:column;gap:2px;padding:9px 12px;border-radius:10px;border:1px solid var(--line);
background:transparent;color:var(--fg);font:inherit;text-decoration:none}
.wrap #ytabs a.lt-out b{font-weight:600;font-size:15px;font-family:var(--font-display)}
.wrap #ytabs a.lt-out span{font-size:13px;line-height:1.3;color:var(--muted);overflow-wrap:anywhere}
.wrap #ytabs a.lt-out:hover,#ltp a:hover,#bs a.lt-next:hover{border-color:var(--muted)}
#bs a.lt-next{background:transparent;color:inherit;border:1px solid var(--line);border-radius:8px;padding:6px 10px;font:inherit;font-size:14px;text-decoration:none}
#bs a.lt-next[hidden]{display:none}
#bse{margin:1rem 0;padding:14px 16px;border:1px solid var(--line);border-radius:10px;background:var(--panel)}
#bse[hidden]{display:none}
#bse p{margin:0 0 .5rem}
#bse a{font-weight:600;color:var(--accent)}
#ybody>div:first-child,#bsb{position:sticky;top:38px;z-index:20;background:var(--panel)}
#ybody>div:first-child{padding:6px 0;margin-top:-6px!important;margin-bottom:4px!important}
#bsb{margin:0 -6px 8px;padding:6px 6px 2px;border-bottom:1px solid var(--line)}
#bs .bsb-row{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin:0 0 6px}
#bsb button,#bsd button{padding:4px 9px;font-size:13px;line-height:1.35;flex:0 0 auto}
#bsb button[aria-pressed="true"],#bsr button[aria-pressed="true"]{background:var(--accent-soft);border-color:var(--accent)}
#bsr button.go{background:var(--accent);border-color:var(--accent);color:var(--panel);font-weight:600;min-width:4.6em}
#bs .sep{flex:0 0 1px;align-self:stretch;min-height:22px;background:var(--muted);opacity:.5;margin:0 9px}
#bs .pick{display:inline-flex;align-items:center;gap:6px;font-size:13px;color:var(--text-secondary);flex:0 0 auto}
#bs select{font:inherit;font-size:13px;line-height:1.35;padding:3px 6px;border:1px solid var(--line);border-radius:8px;background:var(--panel);color:inherit;max-width:17em;text-overflow:ellipsis}
#bs #bst[hidden]{display:none}
#bs #bsd{position:sticky;bottom:0;z-index:20;background:var(--panel);margin:0 -6px;padding:7px 6px 1px;border-top:1px solid var(--line);box-shadow:0 -3px 8px -6px rgba(0,0,0,.35)}
#bs #bsr[hidden]{display:none}
#bsn{font-size:13px;color:var(--text-secondary);min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;flex:0 1 auto}
#bsm{display:none;gap:4px;flex-wrap:wrap}
#bsb.far #bsm{display:inline-flex}
#bsm button,#bsm a.lt-away{min-width:2.1em;padding:4px 6px;text-align:center}
/* a slide of the open part that stands in another tool: its buttons are links that lead there, and so are Back and Next beside it */
#bs a.lt-away{box-sizing:border-box;background:transparent;color:var(--muted);border:1px dashed var(--line);border-radius:8px;font:inherit;font-size:13px;line-height:1.35;text-decoration:none;flex:0 0 auto}
#bs a.lt-away:hover{border-color:var(--muted)}
#bsb .push,#bsd .push{flex:1 1 0}
@media (max-width:700px){
#bs .bsb-row{flex-wrap:nowrap;overflow-x:auto;white-space:nowrap;scrollbar-width:thin}
#bsm{flex-wrap:nowrap}
}
#bsl{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:6px;margin:0 0 8px}
#bsl button,#bsl a.lt-away{display:flex;gap:6px;align-items:baseline;text-align:left;min-width:0;padding:6px 9px;font-size:13px;line-height:1.25}
#bsl button b,#bsl a.lt-away b{font-weight:600}
#bsl button span,#bsl a.lt-away span{overflow-wrap:anywhere}
#bsl button[aria-pressed="true"]{background:var(--accent-soft);border-color:var(--accent)}
#bsw{border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff}
#bsw iframe{display:block;width:100%;height:1040px;border:0;background:#fff}
/* a slide loaded ahead waits here, laid out at its real width but not shown */
#bsw .bsh{height:0;overflow:hidden;visibility:hidden}
#bsw .bsh.on{height:auto;overflow:visible;visibility:visible}
#bsq{display:flex;align-items:center;justify-content:center;min-height:420px;font-size:15px;color:#555}
#bsq[hidden]{display:none}
/* the box in which a reader hands Python's files to the page (a build that may not carry Python) */
#bsp{margin:0 0 8px;padding:10px 12px;border:1px dashed var(--line);border-radius:10px;background:var(--panel);font-size:13px;line-height:1.5}
#bsp[hidden]{display:none}
#bsp.over{border-color:var(--accent);background:var(--accent-soft)}
#bsp p{margin:0 0 6px}
#bsp ol{margin:0 0 6px;padding-left:1.5em}
#bsp li{margin:0 0 4px}
#bsp a{overflow-wrap:anywhere}
#bsp .got{color:var(--text-secondary)}
#bsp #bspn{font-weight:600;margin:0}
#bsp button{padding:3px 9px;font-size:13px;line-height:1.35;margin-left:6px}
#bs button[disabled]{opacity:.45;cursor:default}
@media (max-width:540px){
.wrap.bs-on .part{padding-left:6px;padding-right:6px}
#bsw{border:0;border-radius:0}
}
</style>
"""


# the box in which a reader hands Python's files to the page; the names of the files are put in by the script
PANEL = (u'<div id="bsp" hidden>\n'
         u'<p><b>Python for this page.</b> A fractal of your own, and a view that you sharpen, are worked out by the slides\' own programs, in Python that runs in this browser '
         u'(Pyodide __V__). This page may not fetch Python by itself, so you hand it over, once:</p>\n'
         u'<ol id="bspo">\n'
         u'<li>Download these five files (__MB__ MB together): <span id="bspl"></span></li>\n'
         u'<li><label for="bspf">Choose all five here, or drop them on this box:</label> <input type="file" id="bspf" multiple></li>\n'
         u'</ol>\n'
         u'<p id="bspn" role="status"></p>\n'
         u'<p id="bsps" class="got">The files go nowhere: they stay in this browser, which keeps them for your next visit where it can.</p>\n'
         u'</div>\n')


def viewer_markup():
    # the buttons of the slides are put in by the viewer's script, for the part that is open
    return (u'<div id="bs" hidden>\n'
            u'<nav id="bsl" aria-label="The slides"></nav>\n'
            u'<div id="bsb">\n'
            u'<div class="bsb-row"><button id="bsk">&larr; Back</button><span id="bsm"></span><span id="bsn"></span><span class="push"></span><button id="bsf">Next &rarr;</button></div>\n'
            u'<div class="bsb-row" id="bst" role="group" aria-label="The fractal and the picture of this slide" hidden></div>\n'
            u'</div>\n'
            + (PANEL if PYG else u'') +
            u'<div id="bsw"><div id="bsq" role="status" hidden></div></div>\n'
            u'<div id="bsd">\n'
            u'<div class="bsb-row" id="bsr" role="group" aria-label="The steps of this slide" hidden></div>\n'
            u'<div class="bsb-row" id="bsf2"><button id="bsk2">&larr; Back</button><span class="push"></span><button id="bsf3">Next &rarr;</button></div>\n'
            u'</div>\n'
            u'</div>\n'
            + (u'<div id="bse" role="status" hidden></div>\n' if OUT_PARTS else u''))


SCRIPT = u"""<script>
/* Parts B and C as slides. The tool calls __ltpage.onpart(key) whenever a part is opened: with a part that is told as
   slides the shared panel is hidden and the slide viewer shown, with that part's slides; with any other part it is
   the other way round and the slide's frame is taken away.
   SETS: by the part's key, the folder of its slide pages (dir), its letter, the words on its slides' buttons (names),
   and where Next leads after the last slide (next: that part's key, after: the words on the button). */
(function () {
  /* OUT: the parts that stand in the other tool, by the part's key: its name (word) and where it is (at; null: not known) */
  var SETS = __SETS__, OUT = __OUT__, PG = window.__ltpage || (window.__ltpage = {}), key = null, set = null, SL = [], cur = 1, fractal = null, way = null, on = false;
  /* pool: the slides that are loaded now, by number. The one shown, the next one (loaded ahead while the shown one
     is looked at, so that Next shows it at once), and on a roomy machine the one just left (so that Back does too). */
  var pool = {}, ahead = 0;
  var ROOMY = !(navigator.deviceMemory && navigator.deviceMemory <= 4) && window.innerWidth > 540;
  var $ = function (i) { return document.getElementById(i); };
  var bs = $('bs'), body = $('ybody'), wrap = document.querySelector('.wrap'), box = $('bsw'), rot = $('lede-rot'), wait = $('bsq');
  /* A fractal of the reader's own (the Custom button of the slides in space): c = x + y i, and whether the reader had
     it worked out (go: a slide that opens on it asks for it by itself). The slides' own programs work a slide out for
     it, in Python that runs in a worker of this page (py/worker.mjs, laid out by pyrun.py). PYTHON: 'own' where the
     build carries Python, 'given' where the reader hands it to the page, false where the build has no such button.
     One worker holds one c: another c is another worker. What was worked out is kept (the last KEEP answers), so
     that a slide that is opened again has its shapes at once. */
  var PYTHON = __PY__, CUSTOM_K = '4', cust = null, PYW = { w: null, c: '', jobs: [], n: 0, kept: {}, keys: [] }, KEEP = 14;
  /* A build that may not carry Python (PYTHON is 'given'): the reader hands Pyodide's files to this page, once. GIVEN:
     the place they are downloaded from, where Pyodide's two programs are loaded from (at), the five files with size
     and sha256, and what Pyodide is told about the packages among them. A file that is chosen or dropped is taken
     if its size and its sha256 are those of one of the five; what is taken is kept in the browser for the next
     visit, where the browser has such a store. PYF: the files that are here (have; bytes: each whole, as it was summed:
     Python is started from these, so no file is read a second time), whether all five are (ok),
     whether the store is still being read (reading; what a slide asks meanwhile waits in late), and whether Python
     was started from them (used: the box has done its work). */
  var GIVEN = __GIVEN__, PYF = { have: {}, bytes: {}, ok: false, reading: false, used: false, asked: false, late: [] }, bsp = $('bsp');
  try { var f = localStorage.getItem('lt-b-fractal'); if (f === '0' || f === '1' || f === '3' || (PYTHON && f === CUSTOM_K)) fractal = f; } catch (e) {}
  try { var cu = JSON.parse(localStorage.getItem('lt-custom') || 'null'); if (cu && isFinite(+cu.x) && isFinite(+cu.y)) cust = { x: +cu.x, y: +cu.y, go: !!cu.go }; } catch (e) {}
  /* the way of standing a bulb upright the reader picked on a slide that has the menu "Vertical bulbs" (set.ways says
     which slides have it). A slide with a menu of other choices (part B's slide 7, the new point; part C's slides 8
     and 9, the inflation) keeps what is picked on it to itself */
  function wayed(n) { var w = set && set.ways; return !!w && !!w[(n == null ? cur : n) - 1]; }
  var WAY0 = __WAY0__;                                          /* the approach this tool opens on (build.py --opens-with), or null */
  if (WAY0) way = WAY0;
  try { var wy = localStorage.getItem('lt-c-way'); if (wy === '1' || wy === '2' || wy === '3') way = wy; } catch (e) {}
  /* the slide a part was left on */
  function left(k) {
    var c = 1, A = SETS[k].away || {}, N = SETS[k].names.length, i;
    try { var s = +localStorage.getItem('lt-' + SETS[k].dir + '-slide'); if (s >= 1 && s <= N) c = s; } catch (e) {}
    /* a slide that stands in another tool: the first slide this tool holds */
    if (A[c] != null) { for (i = 1; i <= N; i++) { if (A[i] == null) { c = i; break; } } }
    return c;
  }
  /* A part's slides can be dealt out to two tools or more (one place may not hold all its shapes). set.away: the
     slides of the open part that stand in another tool, the slide's number -> that tool's address with the slide
     named after it ('': not known where). Such a slide's buttons are links, and so are Back and Next beside it. */
  function away(n) { return !!set && !!set.away && set.away[n] != null; }
  /* the slide an address names (#part-d-8: the frame page keeps it as __ltat), taken once. An address can name a
     choice of the slide's second menu after it (#part-d-8.5): the slide's page is told it at the end of its own
     address (pick2: the slide and the choice) */
  var pick2 = null, pickR = null;
  function named(k) {
    var at = window.__ltat, n = 0;
    if (at && at.k === k) { window.__ltat = null; if (at.n >= 1 && at.n <= SETS[k].names.length && (SETS[k].away || {})[at.n] == null) n = at.n; }
    if (n && at.c) pick2 = { n: n, c: at.c };
    /* an address that comes from another tool can name the approach, the fractal and the resolution too
       (#part-d-3-w1-k3-r2): the reader's choices there, which this place does not know */
    if (n && at.w && /^[1-3]$/.test(at.w)) way = at.w;
    if (n && at.f && /^[013]$/.test(at.f)) fractal = at.f;
    if (n && at.r) pickR = { n: n, r: at.r };
    return n;
  }
  /* the buttons of the open part's slides: with their names above the bar, as numbers in the bar (shown there once
     the named ones are out of sight) */
  function list() {
    var nav = $('bsl'), nums = $('bsm'), i, b;
    nav.setAttribute('aria-label', 'The slides of part ' + set.letter); nav.textContent = ''; nums.textContent = '';
    function one(i, named) {
      var out = away(i) ? set.away[i] : null, b = document.createElement(out ? 'a' : 'button');
      b.setAttribute('data-s', i);
      if (out) { b.href = out; b.target = '_blank'; b.rel = 'noopener'; b.className = 'lt-away'; }
      else if (away(i)) b.disabled = true;
      else b.setAttribute('aria-pressed', 'false');
      if (named) { b.appendChild(document.createElement('b')).textContent = i; b.appendChild(document.createElement('span')).textContent = SL[i - 1] + (out ? ' \\u2197' : ''); }
      else { b.textContent = i; b.setAttribute('aria-label', name(i)); }
      b.title = away(i) ? SL[i - 1] + ': in another page' : SL[i - 1];
      return b;
    }
    for (i = 1; i <= SL.length; i++) { nav.appendChild(one(i, true)); nums.appendChild(one(i, false)); }
  }
  function name(n) { return 'Slide ' + n + ' of part ' + set.letter + ': ' + SL[n - 1]; }
  function mark() {
    $('bsn').textContent = 'Slide ' + cur + ' of ' + SL.length + ': ' + SL[cur - 1];
    [].forEach.call(document.querySelectorAll('#bsl button, #bsm button'), function (b) { if (!away(+b.getAttribute('data-s'))) b.setAttribute('aria-pressed', +b.getAttribute('data-s') === cur ? 'true' : 'false'); });
    var last = cur >= SL.length, nx = !last && away(cur + 1), pv = cur > 1 && away(cur - 1), t = last ? set.after + ' \\u2192' : 'Next \\u2192';
    var out = last ? OUT[set.next] && OUT[set.next].at : nx ? set.away[cur + 1] : null, before = pv ? set.away[cur - 1] : null;
    $('bsk').disabled = $('bsk2').disabled = cur <= 1 || (pv && !before);
    $('bsf').disabled = $('bsf3').disabled = !!nx && !out;
    $('bsf').textContent = t; $('bsf3').textContent = t;
    /* after the last slide comes a part that stands in the other tool, or the slide before or after this one does:
       Next, or Back, is a link that leads there */
    function leads(id, href, words) {
      var b = $(id), a = $(id + 'a');
      if (!a) { a = document.createElement('a'); a.id = id + 'a'; a.className = 'lt-next'; a.target = '_blank'; a.rel = 'noopener'; a.hidden = true; b.parentNode.insertBefore(a, b.nextSibling); }
      b.hidden = !!href; a.hidden = !href;
      if (href) { a.href = href; a.textContent = words; }
    }
    ['bsf', 'bsf3'].forEach(function (id) { leads(id, out, (last ? set.after : 'Next') + ' \\u2197'); });
    ['bsk', 'bsk2'].forEach(function (id) { leads(id, before, '\\u2190 Back \\u2197'); });
    var h = $('ysr'); if (h && on) h.textContent = name(cur);
  }
  function say(it, what) {
    what.ltTool = 1; what.bar = 1; if (fractal != null) what.fractal = fractal; if (way != null && wayed(it.n)) what.way = way;
    if (PYTHON) { what.py = 1; if (cust) what.cust = cust; }
    try { it.frame.contentWindow.postMessage(what, '*'); } catch (e) {}
  }
  /* The buttons of the slide that shows, as the slide's page says them (a slide page made before the bar says nothing:
     it keeps its own buttons, and the rows stay away). The fractal buttons and the picture's own buttons and menus
     stand in a row at the top, under Back and Next; the steps and Play in the row at the bottom of the window.
     A row is made anew only when its buttons are other buttons; else what they say is brought up to date in place. */
  var TOP = { fractals: 1, ways: 1, views: 1 }, rowOf = {};
  function fill(row, n, B) {
    var shape, bs, j = 0, any = false;
    if (!B.length) { row.hidden = true; row.textContent = ''; rowOf[row.id] = ''; return; }
    shape = n + '|' + B.map(function (g) { return g.id + ':' + g.items.map(function (x) { return x.play ? '*' : x.menu ? x.t + '=' + x.menu.join('/') : x.t; }).join(','); }).join('|');
    if (shape !== rowOf[row.id]) {
      rowOf[row.id] = shape; row.textContent = '';
      B.forEach(function (g, gi) {
        if (gi) row.appendChild(document.createElement('span')).className = 'sep';
        g.items.forEach(function (x, i) {
          var b, l;
          /* inside a group too, a line stands between its buttons and a menu, between two menus, and before Play */
          if (i && (x.menu || g.items[i - 1].menu || x.play)) row.appendChild(document.createElement('span')).className = 'sep';
          if (x.menu) {
            l = document.createElement('label'); l.className = 'pick'; l.appendChild(document.createTextNode(x.t + ' '));
            b = document.createElement('select');
            if (x.groups && x.groups.length) {
              /* a menu whose choices stand in groups: each group under its own words, as on the slide's page */
              (function () {
                var at = 0;
                x.groups.forEach(function (g) {
                  var og = b.appendChild(document.createElement('optgroup')), j2;
                  og.label = g[0];
                  for (j2 = 0; j2 < g[1] && at < x.menu.length; j2++, at++) og.appendChild(document.createElement('option')).textContent = x.menu[at];
                });
                for (; at < x.menu.length; at++) b.appendChild(document.createElement('option')).textContent = x.menu[at];
              })();
            } else x.menu.forEach(function (w) { b.appendChild(document.createElement('option')).textContent = w; });
            l.appendChild(b); row.appendChild(l);
          } else {
            b = document.createElement('button'); if (x.play) b.className = 'go';
            row.appendChild(b);
          }
          b.setAttribute('data-g', g.id); b.setAttribute('data-i', i);
        });
      });
    }
    bs = row.querySelectorAll('button, select');
    B.forEach(function (g) {
      g.items.forEach(function (x) {
        var b = bs[j++], p = x.p == null ? -1 : Math.max(0, Math.min(1, +x.p)), img;
        b.disabled = !!x.off; (x.menu ? b.parentNode : b).style.display = x.gone ? 'none' : '';
        if (!x.gone) any = true;
        if (x.menu) {
          /* a choice the slide has greyed (the finest solids, for a shape that has none) is greyed here too */
          [].forEach.call(b.options, function (o, n) { var d = !!x.no && x.no.charAt(n) === '1'; if (o.disabled !== d) o.disabled = d; });
          if (b.selectedIndex !== x.at) b.selectedIndex = x.at;
          return;
        }
        if (b.textContent !== x.t) b.textContent = x.t;
        if (!x.play) b.setAttribute('aria-pressed', x.on ? 'true' : 'false');
        img = p >= 0 ? 'linear-gradient(to right, var(--lt-fill) ' + (p * 100).toFixed(1) + '%, transparent ' + (p * 100).toFixed(1) + '%)' : '';
        if (b.style.backgroundImage !== img) b.style.backgroundImage = img;
      });
    });
    row.hidden = !any;
    /* a dividing line only between buttons that show: none beside a group whose buttons are all hidden */
    (function () {
      var kids = row.children, seen = false, last = null, i, k;
      for (i = 0; i < kids.length; i++) {
        k = kids[i];
        if (k.className === 'sep') { k.style.display = 'none'; if (seen) { last = k; seen = false; } }
        else if (k.style.display !== 'none') { if (last) { last.style.display = ''; last = null; } seen = true; }
      }
    })();
    wrapped(row);
  }
  /* Where the row goes on in a new line, no dividing line shows: one at the end of a line keeps its room (else what
     follows might come up into the line, with nothing between), one at the start of a line gives its room up.
     Worked out anew only when the row's width, its buttons or which of them show are other than before. */
  function wrapped(row) {
    var kids = row.children, key = row.clientWidth + '|' + rowOf[row.id] + '|', mid = [], i, k, p, q;
    if (row.hidden || !row.clientWidth) return;
    for (i = 0; i < kids.length; i++) key += kids[i].style.display === 'none' ? '0' : '1';
    if (row.getAttribute('data-wrapped') === key) return;
    row.setAttribute('data-wrapped', key);
    for (i = 0; i < kids.length; i++) if (kids[i].className === 'sep') { kids[i].style.visibility = ''; kids[i].style.margin = ''; }
    for (i = 0; i < kids.length; i++) mid[i] = kids[i].offsetTop + kids[i].offsetHeight / 2;
    for (i = 0; i < kids.length; i++) {
      k = kids[i];
      if (k.className !== 'sep' || k.style.display === 'none') continue;
      for (p = i - 1; p >= 0 && (kids[p].className === 'sep' || kids[p].style.display === 'none'); p--) {}
      for (q = i + 1; q < kids.length && (kids[q].className === 'sep' || kids[q].style.display === 'none'); q++) {}
      if (p < 0 || q >= kids.length || Math.abs(mid[p] - mid[q]) < 8) continue;
      k.style.visibility = 'hidden';
      if (Math.abs(mid[i] - mid[q]) < 8) k.style.margin = '0 0 0 -1px';
    }
  }
  function bar(it) {
    var B = it && it.bar ? it.bar : [], n = it ? it.n : 0;
    fill($('bst'), n, B.filter(function (g) { return TOP[g.id]; }));
    fill($('bsr'), n, B.filter(function (g) { return !TOP[g.id]; }));
  }
  function make(n) {
    var it = { n: n, bar: null, wrap: document.createElement('div'), frame: document.createElement('iframe'), ready: false, held: false, tallest: 0 };
    it.wrap.className = 'bsh';
    it.frame.title = name(n);
    it.frame.addEventListener('load', function () { arrived(it); });
    /* the slide opens on the fractal the reader has chosen, and in the way picked: it reads them from the end of its address */
    var ends = [fractal != null ? 'k=' + fractal : '', way != null && wayed(n) ? 'w=' + way : '', pick2 && pick2.n === n ? 'w2=' + pick2.c : '', pickR && pickR.n === n ? 'r=' + pickR.r : ''].filter(Boolean);
    it.frame.src = set.dir + '/slide-' + (n < 10 ? '0' : '') + n + '.html' + (ends.length ? '#' + ends.join('&') : '');
    it.wrap.appendChild(it.frame); box.appendChild(it.wrap); pool[n] = it;
    return it;
  }
  function drop(n) { var it = pool[n]; if (it) { box.removeChild(it.wrap); delete pool[n]; } }
  function clear() { clearTimeout(ahead); Object.keys(pool).forEach(function (k) { drop(+k); }); wait.hidden = true; }
  function plan(ms) {
    clearTimeout(ahead);
    ahead = setTimeout(function () { if (on && cur < SL.length && !pool[cur + 1] && !away(cur + 1)) make(cur + 1); }, ms);
  }
  /* a slide's page has loaded: the one that is wanted is shown, one loaded ahead is told to wait on its first still */
  function arrived(it) {
    if (it.ready || pool[it.n] !== it) return;
    it.ready = true;
    if (on && it.n === cur) { wait.hidden = true; it.wrap.className = 'bsh on'; say(it, {}); plan(1200); }
    else { it.held = true; say(it, { hold: 1 }); }
  }
  function show() {
    var it;
    Object.keys(pool).forEach(function (k) {
      var o = pool[k];
      if (+k !== cur && o.wrap.className !== 'bsh') { o.wrap.className = 'bsh'; if (o.ready) { o.held = true; say(o, { hold: 1 }); } }
    });
    it = pool[cur] || make(cur);
    bar(it);
    if (it.ready) {
      wait.hidden = true; it.wrap.className = 'bsh on';
      if (it.held) { it.held = false; say(it, { show: 1 }); }
      plan(300);
    } else { wait.textContent = 'Loading slide ' + cur + '\\u2026'; wait.hidden = false; clearTimeout(ahead); }
    Object.keys(pool).forEach(function (k) { if (+k < cur - (ROOMY ? 1 : 0) || +k > cur + 1) drop(+k); });
  }
  function open(n, move) {
    n = Math.max(1, Math.min(SL.length, n));
    if (away(n)) return;
    cur = n;
    try { localStorage.setItem('lt-' + set.dir + '-slide', String(cur)); } catch (e) {}
    mark(); show();
    /* the slide's top comes to stand under the bar, if it has gone up out of sight */
    if (move) { var r = box.getBoundingClientRect(), h = 38 + $('bsb').offsetHeight + 6; if (r.top < h) window.scrollBy(0, r.top - h); }
  }
  function next() { if (cur >= SL.length) { if (window.__lt && window.__lt.setPart) window.__lt.setPart(set.next); } else open(cur + 1, 1); }
  function back() { if (cur > 1) open(cur - 1, 1); }
  $('bsk').addEventListener('click', back); $('bsk2').addEventListener('click', back);
  $('bsf').addEventListener('click', next); $('bsf3').addEventListener('click', next);
  $('bsl').addEventListener('click', function (e) { var b = e.target.closest ? e.target.closest('button') : null; if (b) open(+b.getAttribute('data-s'), 0); });
  $('bsm').addEventListener('click', function (e) { var b = e.target.closest ? e.target.closest('button') : null; if (b) open(+b.getAttribute('data-s'), 1); });
  function pressed(e) {
    var b = e.target.closest ? e.target.closest('button') : null, it = pool[cur];
    if (b && it && it.ready) say(it, { press: { id: b.getAttribute('data-g'), i: +b.getAttribute('data-i') } });
  }
  function picked(e) {
    var b = e.target, it = pool[cur];
    if (b && b.tagName === 'SELECT' && it && it.ready) say(it, { press: { id: b.getAttribute('data-g'), i: +b.getAttribute('data-i'), v: b.selectedIndex } });
  }
  ['bst', 'bsr'].forEach(function (id) { $(id).addEventListener('click', pressed); $(id).addEventListener('change', picked); });
  /* the parts on one row, in sight once the parts' own buttons are scrolled away */
  var tabs = $('ytabs'), ltp = document.createElement('div'), ltin = ltp.appendChild(document.createElement('div'));
  ltp.id = 'ltp'; ltin.className = 'ltp-in'; ltin.setAttribute('role', 'navigation'); ltin.setAttribute('aria-label', 'Parts, on one row');
  [].forEach.call(tabs.getElementsByTagName('button'), function (t) {
    var out = OUT[t.getAttribute('data-part')], b = document.createElement(out && out.at ? 'a' : 'button'), w = t.getElementsByTagName('b')[0], sub = t.getElementsByTagName('span')[0];
    b.textContent = (w ? w.textContent : t.textContent) + (out && out.at ? ' \\u2197' : ''); if (sub) b.title = sub.textContent;
    b.setAttribute('data-part', t.getAttribute('data-part'));
    if (out && out.at) { b.href = out.at; b.target = '_blank'; b.rel = 'noopener'; }
    else { b.setAttribute('aria-pressed', t.getAttribute('aria-pressed') || 'false'); b.addEventListener('click', function () { t.click(); }); }
    ltin.appendChild(b);
  });
  /* the tabs themselves: the tool makes them when it starts, so the tab of a part that stands in the other tool is
     changed for a link when the first part opens */
  var linked = false;
  function links() {
    if (linked) return; linked = true;
    Object.keys(OUT).forEach(function (k) {
      var t = $('ytab-' + k), a, i;
      if (!t || !OUT[k].at) return;
      a = document.createElement('a'); a.className = 'lt-out'; a.href = OUT[k].at; a.target = '_blank'; a.rel = 'noopener'; a.id = 'ytabo-' + k;
      for (i = 0; i < t.childNodes.length; i++) a.appendChild(t.childNodes[i].cloneNode(true));
      i = a.getElementsByTagName('b')[0]; if (i) i.textContent += ' \\u2197';
      t.hidden = true; t.parentNode.insertBefore(a, t.nextSibling);
    });
  }
  tabs.parentNode.insertBefore(ltp, tabs.nextSibling);
  function parts(k) {
    links();
    [].forEach.call(ltin.getElementsByTagName('button'), function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-part') === k ? 'true' : 'false'); });
  }
  /* out of sight above: the thing has been scrolled past */
  function past(el, f) {
    function see() { var r = el.getBoundingClientRect(); f(r.width > 0 && r.bottom < 2); }
    if (window.IntersectionObserver) new IntersectionObserver(see, { threshold: [0, 1] }).observe(el);
    window.addEventListener('scroll', see, { passive: true }); window.addEventListener('resize', see);
    see();
  }
  past(tabs, function (gone) { ltp.classList.toggle('on', gone); ltin.setAttribute('aria-hidden', gone ? 'false' : 'true'); });
  past($('bsl'), function (gone) { $('bsb').classList.toggle('far', gone); });
  /* what a slide asked for goes back to the page that asked, if that page is still there */
  function tell(job, what) { var it = pool[job.n]; if (it && it === job.it && it.ready) say(it, job.zoom ? { zoom: what } : { custom: what }); }
  function waiting(it) { Object.keys(pool).forEach(function (k) { var o = pool[k]; if (o !== it && o.ready && o.held) say(o, { hold: 1 }); }); }
  function pyStop() { if (PYW.w) { try { PYW.w.terminate(); } catch (e) {} } PYW.w = null; PYW.c = ''; PYW.jobs = []; }
  function pyHeard(e) {
    var d = e.data || {}, job = PYW.jobs[0], id, i, t, all;
    /* the worker does one thing at a time: what it says is about the first one asked for */
    if (d.say != null && job) { t = String(d.say); if (t.indexOf(':: ') === 0) tell(job, { say: t.slice(3) }); else if (t === 'Python is loading') tell(job, { say: t }); }
    if (d.made != null || d.failed != null) {
      id = d.made != null ? d.made : d.failed; job = null;
      for (i = 0; i < PYW.jobs.length; i++) if (PYW.jobs[i].id === id) { job = PYW.jobs[i]; PYW.jobs.splice(i, 1); break; }
      if (!job) return;
      if (job.zoom) tell(job, d.made != null ? { made: { id: job.zid, data: d.data } } : { failed: { id: job.zid, why: String(d.why || 'This view could not be worked out finer.') } });
      else if (d.made != null) {
        PYW.kept[job.key] = d.data; PYW.keys.push(job.key);
        while (PYW.keys.length > KEEP) delete PYW.kept[PYW.keys.shift()];
        tell(job, { made: { x: job.x, y: job.y, way: job.way, data: d.data } });
      } else tell(job, { failed: { x: job.x, y: job.y, way: job.way, why: String(d.why || 'It could not be worked out.') } });
    }
    if (d.broken != null) {
      all = PYW.jobs; pyStop();
      all.forEach(function (j) { tell(j, { failed: { id: j.zid, x: j.x, y: j.y, way: j.way, why: 'Python could not start in this browser (' + String(d.broken).slice(0, 400) + ').' } }); });
    }
  }
  /* ---- the box for Python's files */
  function pyDb() {   /* the browser's store for the files, or null where it has none */
    return new Promise(function (res) {
      var r; try { r = indexedDB.open('lt-python', 1); } catch (e) { res(null); return; }
      r.onupgradeneeded = function () { try { r.result.createObjectStore('files'); } catch (e) {} };
      r.onsuccess = function () { res(r.result); };
      r.onerror = function () { res(null); }; r.onblocked = function () { res(null); };
    });
  }
  function pyStore(write, f) {   /* f(the store) inside one go at the browser's store; -> what f left in its answer */
    return pyDb().then(function (d) {
      if (!d) return null;
      return new Promise(function (res) {
        var tx, out = {};
        try { tx = d.transaction('files', write ? 'readwrite' : 'readonly'); f(tx.objectStore('files'), out); }
        catch (e) { try { d.close(); } catch (e2) {} res(null); return; }
        tx.oncomplete = function () { d.close(); res(out); };
        tx.onerror = tx.onabort = function () { try { d.close(); } catch (e3) {} res(null); };
      });
    });
  }
  function pySum(blob) {   /* -> { sum, bytes }: the file whole, and its sum */
    var whole;
    return blob.arrayBuffer().then(function (b) { whole = b; return crypto.subtle.digest('SHA-256', b); })
      .then(function (h) { return { bytes: whole, sum: [].map.call(new Uint8Array(h), function (v) { return (v < 16 ? '0' : '') + v.toString(16); }).join('') }; });
  }
  /* files that were chosen, dropped or kept: one whose size is that of one of the five is summed and, with the right
     sum, taken (fresh: and kept in the browser). -> a promise of the names of those that are none of the five */
  function pyTake(list, fresh) {
    var odd = [], jobs = [];
    [].forEach.call(list, function (f) {
      var rows = GIVEN.files.filter(function (F) { return F.size === f.size; });
      if (!rows.length) { odd.push(f.name || 'a kept file'); return; }
      jobs.push(pySum(f).then(function (s) {
        var F = rows.filter(function (R) { return R.sha256 === s.sum; })[0];
        if (!F) { odd.push(f.name || 'a kept file'); return; }
        if (PYF.have[F.name]) return;
        /* the bytes that were summed are the ones Python is started from: the file is not read a second time */
        PYF.have[F.name] = f; PYF.bytes[F.name] = s.bytes;
        if (fresh) pyStore(true, function (st) { st.put(f, F.name); });
      }, function () { odd.push(f.name || 'a kept file'); }));
    });
    return Promise.all(jobs).then(function () {
      PYF.ok = GIVEN.files.every(function (F) { return !!PYF.have[F.name]; });
      return odd;
    });
  }
  function pyForget() {
    PYF.have = {}; PYF.bytes = {}; PYF.ok = false; PYF.used = false; pyStop();
    pyStore(true, function (st) { st.clear(); });
    pyPanel();
  }
  /* the box shows while the reader's own fractal is chosen, or a view was to be sharpened (asked), and Python was not started yet */
  function pyPanel(odd) {
    var n, miss, t, b;
    if (!bsp) return;
    bsp.hidden = !(PYTHON === 'given' && on && (fractal === CUSTOM_K || PYF.asked) && !PYF.used && !PYF.reading);
    if (bsp.hidden) return;
    miss = GIVEN.files.filter(function (F) { return !PYF.have[F.name]; }).map(function (F) { return F.name; }); n = GIVEN.files.length - miss.length;
    [].forEach.call($('bspl').querySelectorAll('span'), function (s) { s.textContent = PYF.have[s.getAttribute('data-f')] ? ' \u2713' : ''; });
    $('bspo').hidden = PYF.ok;
    t = PYF.ok ? (PYF.asked && fractal !== CUSTOM_K ? 'All five files are here. Press Sharpen this view on the slide again.' : 'All five files are here. Press Work out on the slide.')
      : !n ? 'None of the five is here yet.'
      : n + ' of 5 are here. Still to come: ' + miss.join(', ') + '.';
    if (odd && odd.length) t += ' Not taken: ' + odd.join(', ') + ' (not one of the five files of this version of Pyodide).';
    $('bspn').textContent = t;
    if (PYF.ok) {
      b = document.createElement('button'); b.textContent = 'Remove them from this browser'; b.addEventListener('click', pyForget);
      $('bspn').appendChild(b);
    }
  }
  if (PYTHON === 'given' && bsp) {
    try { GIVEN.at = new URL(GIVEN.at, document.baseURI).href; } catch (e) {}
    GIVEN.files.forEach(function (F, i) {
      var l = $('bspl'), a = document.createElement('a'), s = document.createElement('span');
      if (i) l.appendChild(document.createTextNode(', '));
      a.href = GIVEN.place + F.name; a.rel = 'noopener'; a.textContent = F.name;
      l.appendChild(a); l.appendChild(document.createTextNode(' (' + (F.size / 1048576).toFixed(1) + ' MB)'));
      s.className = 'got'; s.setAttribute('data-f', F.name); l.appendChild(s);
    });
    $('bspf').addEventListener('change', function () { var fs = [].slice.call(this.files || []); this.value = ''; pyTake(fs, true).then(pyPanel); });
    bsp.addEventListener('dragover', function (e) { e.preventDefault(); bsp.classList.add('over'); });
    bsp.addEventListener('dragleave', function () { bsp.classList.remove('over'); });
    bsp.addEventListener('drop', function (e) {
      e.preventDefault(); bsp.classList.remove('over');
      if (e.dataTransfer && e.dataTransfer.files) pyTake([].slice.call(e.dataTransfer.files), true).then(pyPanel);
    });
    /* what the browser keeps from a visit before */
    PYF.reading = true;
    pyStore(false, function (st, out) { var q = st.getAll(); q.onsuccess = function () { out.all = q.result || []; }; })
      .then(function (o) { return pyTake(o && o.all ? o.all : [], false); })
      .then(null, function () {})
      .then(function () {
        var late = PYF.late; PYF.reading = false; PYF.late = [];
        pyPanel(); late.forEach(function (a) { custom(a[0], a[1]); });
      });
  }
  function custom(it, c) {
    var x = +c.x, y = +c.y, w, key, job, i;
    if (!PYTHON || !isFinite(x) || !isFinite(y)) return;
    if (c.set) { cust = { x: x, y: y, go: false }; try { localStorage.setItem('lt-custom', JSON.stringify(cust)); } catch (e) {} waiting(it); return; }
    if (!c.ask || !/^[bc][0-9wy]$/.test(String(c.slide))) return;
    w = /^[1-3]$/.test(String(c.way)) ? +c.way : 1;
    if (PYTHON === 'given' && !PYF.ok) {
      if (PYF.reading) { PYF.late.push([it, c]); return; }
      say(it, { custom: { failed: { x: x, y: y, way: w, why: 'Python is not here yet: hand its five files to this page first, in the box above the slide, then press Work out again.' } } });
      pyPanel(); return;
    }
    cust = { x: x, y: y, go: true }; try { localStorage.setItem('lt-custom', JSON.stringify(cust)); } catch (e2) {}
    waiting(it);
    key = c.slide + '|' + x + '|' + y + '|' + w;
    if (PYW.kept[key]) { say(it, { custom: { made: { x: x, y: y, way: w, data: PYW.kept[key] } } }); return; }
    /* (a worker that has only sharpened views of the three fractals holds no c yet: it takes this one) */
    if (PYW.c && PYW.c !== x + ',' + y) pyStop();
    for (i = 0; i < PYW.jobs.length; i++) if (PYW.jobs[i].key === key) { PYW.jobs[i].it = it; PYW.jobs[i].n = it.n; return; }
    if (!pyStart()) { say(it, { custom: { failed: { x: x, y: y, way: w, why: 'Python could not start in this browser.' } } }); return; }
    PYW.c = x + ',' + y;
    job = { id: ++PYW.n, it: it, n: it.n, key: key, x: x, y: y, way: w };
    PYW.jobs.push(job); PYW.w.postMessage({ make: { id: job.id, slide: String(c.slide), x: x, y: y, way: w } });
  }
  /* the worker, started if there is none -> is there one */
  function pyStart() {
    if (PYW.w) return true;
    try { PYW.w = new Worker('py/worker.mjs', { type: 'module' }); }
    catch (e3) { PYW.w = null; return false; }
    PYW.w.onmessage = pyHeard;
    PYW.w.onerror = function (e4) { pyHeard({ data: { broken: (e4 && e4.message) || 'its files did not load' } }); };
    PYW.w.postMessage({ start: PYTHON === 'given' ? { at: GIVEN.at, files: PYF.bytes, lib: 'python_stdlib.zip', lock: GIVEN.lock, packages: GIVEN.packages } : {} });
    if (!PYF.used) { PYF.used = true; pyPanel(); }
    return true;
  }
  /* A slide's 3D view asks for the part of its solids that it looks at, worked out from a finer grid (slides/zoom.py):
     q = { ask, id, slide, k, frame, way, views: for each pane { R, pivot, size, pxu } }. The same worker works it out;
     the reader's own fractal is asked with the c the tool holds. The answer goes back under the slide's own id. */
  function sharper(it, q) {
    var id = +q.id, k = String(q.k), own = k === CUSTOM_K, w = /^[1-9]$/.test(String(q.way)) ? +q.way : 1, x = own && cust ? +cust.x : 0, y = own && cust ? +cust.y : 0, V, bad = false, job;
    function no(why) { say(it, { zoom: { failed: { id: id, why: why } } }); }
    function nums(a, n) { var o = []; if (!Array.isArray(a) || a.length !== n) { bad = true; return o; } a.forEach(function (v) { if (!isFinite(+v)) bad = true; o.push(+v); }); return o; }
    if (!PYTHON || !q.ask || !isFinite(id)) return;
    V = (Array.isArray(q.views) ? q.views : []).slice(0, 2).map(function (v) { v = v || {}; return { R: nums(v.R, 6), pivot: nums(v.pivot, 3), size: nums(v.size, 2), pxu: isFinite(+v.pxu) ? +v.pxu : 0 }; });
    if (bad || !V.length || !/^(b10|[bcd][0-9wy])$/.test(String(q.slide)) || !/^[0-9]$/.test(k) || !(+q.frame >= 0) || (own && !cust)) { no('This view cannot be worked out finer.'); return; }
    if (PYTHON === 'given' && !PYF.ok) {
      PYF.asked = true;
      no(PYF.reading ? 'The files of Python are still being read: press the button again in a moment.'
        : 'Python is not here yet: hand its five files to this page first, in the box above the slide, then press the button again.');
      pyPanel(); return;
    }
    if (own && PYW.c && PYW.c !== x + ',' + y) pyStop();
    if (!pyStart()) { no('Python could not start in this browser.'); return; }
    if (own) PYW.c = x + ',' + y;
    job = { id: ++PYW.n, it: it, n: it.n, zoom: true, zid: id };
    PYW.jobs.push(job); PYW.w.postMessage({ make: { id: job.id, zoom: 1, slide: String(q.slide), k: +k, frame: Math.floor(+q.frame), way: w, views: V, x: x, y: y } });
  }
  window.addEventListener('message', function (e) {
    var d = e.data, it = null; if (!d || d.ltSlide !== 1) return;
    Object.keys(pool).forEach(function (k) { if (pool[k].frame.contentWindow === e.source) it = pool[k]; });
    if (!it) return;
    if (d.custom) custom(it, d.custom);
    if (d.zoom) sharper(it, d.zoom);
    if (d.tall) { var h = Math.min(4000, Math.max(300, +d.tall || 0)); if (h !== it.tallest) { it.tallest = h; it.frame.style.height = (h + 4) + 'px'; } }
    if (d.bar) { it.bar = d.bar; if (on && it.n === cur) bar(it); }
    if (d.ready) arrived(it);
    /* only the slide that is shown says which fractal the reader chose */
    else if (d.fractal != null && it.n === cur) {
      fractal = String(d.fractal); try { localStorage.setItem('lt-b-fractal', fractal); } catch (e2) {}
      pyPanel();
      /* the slides that wait change to it now, so that its pictures are unpacked before they are shown */
      Object.keys(pool).forEach(function (k) { var o = pool[k]; if (o !== it && o.ready && o.held) say(o, { hold: 1 }); });
    }
    /* and the way of standing a bulb upright picked on it: the slides that wait are told at once */
    if (d.way != null && !d.ready && it.n === cur && wayed() && /^[1-3]$/.test(String(d.way))) {
      way = String(d.way); try { localStorage.setItem('lt-c-way', way); } catch (e3) {}
      Object.keys(pool).forEach(function (k) { var o = pool[k]; if (o !== it && o.ready && o.held) say(o, { hold: 1 }); });
    }
  });
  var width = window.innerWidth;
  window.addEventListener('resize', function () { wrapped($('bst')); wrapped($('bsr')); });
  window.addEventListener('resize', function () {
    if (window.innerWidth === width) return; width = window.innerWidth;
    Object.keys(pool).forEach(function (k) { var o = pool[k]; o.tallest = 0; if (o.ready) { try { o.frame.contentWindow.postMessage({ ltTool: 1, ask: 1 }, '*'); } catch (e) {} } });
  });
  var onpart = PG.onpart, onstep = PG.onstep;
  PG.onpart = function (k) {
    if (onpart) onpart(k);
    parts(k);
    on = !!SETS[k];
    /* another part's slides: what is loaded of the part before goes, the list of buttons is made anew */
    if (on && k !== key) { clear(); key = k; set = SETS[k]; SL = set.names; cur = left(k); list(); }
    /* the address names a slide of this part: that one */
    if (on) { var at = named(k); if (at && at !== cur) { cur = at; try { localStorage.setItem('lt-' + set.dir + '-slide', String(cur)); } catch (e) {} } }
    /* a part that stands in the other tool: a box says so, with the link, in place of what the frame page has for it */
    var out = OUT[k], bse = $('bse');
    if (bse) {
      bse.hidden = !out;
      if (out) {
        bse.textContent = '';
        bse.appendChild(document.createElement('p')).textContent = out.word + ' is in a page of its own: one page cannot hold all the shapes of every part.';
        if (out.at) { var a = bse.appendChild(document.createElement('p')).appendChild(document.createElement('a')); a.href = out.at; a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'Open ' + out.word.charAt(0).toLowerCase() + out.word.slice(1) + ' \\u2197'; }
      }
    }
    body.style.display = on || out ? 'none' : '';
    bs.hidden = !on;
    wrap.classList.toggle('bs-on', on);
    if (rot) rot.style.display = on ? 'none' : '';
    if (on) { mark(); show(); }
    else clear();
    pyPanel();
  };
  PG.onstep = function (id) { if (onstep) onstep(id); if (on) mark(); };
  window.__ltslides = {
    open: open,
    frame: function () { var it = pool[cur]; return it && it.ready ? it.frame : null; },
    frameOf: function (n) { var it = pool[n]; return it && it.ready ? it.frame : null; },
    state: function () {
      var it = pool[cur], p = {};
      Object.keys(pool).forEach(function (k) { var o = pool[k]; p[k] = !o.ready ? 'loading' : o.held ? 'waiting' : 'shown'; });
      return { on: on, part: on ? key : null, cur: cur, fractal: fractal, way: way, tallest: it ? it.tallest : 0, frame: !!it, ready: !!(it && it.ready), pool: p, wait: !wait.hidden,
               python: PYTHON, cust: cust, jobs: PYW.jobs.length, kept: PYW.keys.length,
               files: Object.keys(PYF.have).length, handed: PYF.ok, box: !!bsp && !bsp.hidden };
    }
  };
})();
</script>
"""


APPROACH_MENU = u'Vertical bulbs <select id="waypick"'          # in a slide page: its first menu picks the approach to the vertical bulbs (slides/ways.py)


def build():
    t = io.open(BASE, encoding='utf-8').read()

    def once(old, new):
        assert t.count(old) == 1, (t.count(old), old[:80])
        return t.replace(old, new, 1)

    # the note for searches, right after the title
    assert 'claude:search' not in t
    t = once(u'<title>Squaring Lab Learning Tool</title>\n',
             u'<title>Squaring Lab Learning Tool</title>\n<meta name="claude:search" content="%s">\n' % SEARCH)
    # the sentence about rotating does not hold for part B's slides: it is shown with the other parts only
    t = once(u' Every picture can be rotated. Power 2 only.</p>',
             u' <span id="lede-rot">Every picture can be rotated. </span>Power 2 only.</p>')
    # a tool that holds some of the parts: it opens with a part it holds (the part the reader was in last counts only
    # if it is one of them), part C's tool with part C
    if ONLY:
        t = once(u"if(!k){try{k=localStorage.getItem('lt-part')}catch(e){}}",
                 u"if(!k){try{k=localStorage.getItem('lt-part')}catch(e){}if(k&&%s.indexOf(k)>=0)k=null}" % json.dumps(sorted(OUT_PARTS), separators=(',', ':')))
        if ONLY != 'ab': t = once(u"start:k||'a'", u"start:k||'%s'" % dict(TOOLS)[ONLY][0])
    # an address can name a slide after the part (#part-d-8): the viewer opens the part on it
    # (and after the slide a choice of its second menu, the approach, the fractal and the resolution: #part-d-8.1-w3-k1-r2)
    t = once(u"function fromHash(){var m=/^#part-([a-z])$/.exec(location.hash||'');return m?m[1]:null}",
             u"function fromHash(){var m=/^#part-([a-z])(?:-([0-9]+)(?:\\.([0-9]+))?(?:-w([1-9]))?(?:-k([0-9]))?(?:-r([0-9]))?)?$/.exec(location.hash||'');if(m&&m[2])window.__ltat={k:m[1],n:+m[2],c:m[3]?+m[3]:0,w:m[4]||null,f:m[5]||null,r:m[6]||null};return m?m[1]:null}")
    if PART_D_SLIDES:
        t = once(u'<b>Part D</b><span>%s</span>' % PART_D_OLD, u'<b>Part D</b><span>%s</span>' % PART_D_NEW)
        t = once(u"tab:'Part D',sub:'%s'" % PART_D_OLD, u"tab:'Part D',sub:'%s'" % PART_D_NEW)
    # the viewer's markup: inside the open part, after the shared panel
    old = u'<div id="ys" style="min-height:84px"></div>\n</div>\n</section>\n'
    t = once(old, u'<div id="ys" style="min-height:84px"></div>\n</div>\n' + viewer_markup() + u'</section>\n')
    # the viewer's styles and script: before the script that sets the first heading, so that the hooks are in place
    # before the tool starts
    # 'ways': which of the part's slides have the menu "Vertical bulbs" (the approach picked on one goes along to the others)
    sets = json.dumps({key: {'dir': folder, 'letter': letter, 'names': [w for n, p, w, kind in rows], 'next': after[0], 'after': after[1],
                             'ways': [1 if p and APPROACH_MENU in io.open(p, encoding='utf-8').read() else 0 for n, p, w, kind in rows],
                             'away': dict((str(n), AWAY[n]) for n, p, w, kind in rows if p is None)}
                       for key, folder, letter, rows, after in SETS}, ensure_ascii=False, sort_keys=True)
    old = u'<script data-lt-first>'
    given = u'null'
    if PYG:
        import pyrun_given
        G = pyrun_given.GIVEN
        given = json.dumps({'place': G['place'], 'at': u'py/' if PYJS else G['place'], 'files': G['files'], 'lock': G['lock'], 'packages': G['packages']},
                           ensure_ascii=False, sort_keys=True, separators=(',', ':'))
        t = t.replace(u'__V__', G['version']).replace(u'__MB__', u'%d' % round(sum(f['size'] for f in G['files']) / 1048576.0))
    outs = json.dumps(OUT_PARTS, ensure_ascii=False, sort_keys=True)
    t = once(old, STYLE + SCRIPT.replace(u'__SETS__', sets).replace(u'__OUT__', outs).replace(u'__PY__', u"'own'" if PY else u"'given'" if PYG else u'false').replace(u'__GIVEN__', given).replace(u'__WAY0__', u"'%s'" % OPENS_WITH if OPENS_WITH else u'null') + old)
    return t


# frame.html is the page's body alone: these lines make a whole document of it.
SHELL_HEAD = ('<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">'
              '<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
              'html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}'
              'img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n')
SHELL_FOOT = '\n</body></html>'

# A slide page with a menu of ways holds the shapes of every way (SLIDE_SHAPES: way 1 under the fractal's number, another
# way under <k>w<way>). A page over APART_OVER bytes has the shapes of the other ways put into files beside it,
# slide-NN.<k>w<way>.json: the page keeps { from: the file's name } for each and reads the file when that way is first
# picked (slides/cslide_view.js). So the page stays under what a file of the tool may weigh, and opens with way 1 alone.
APART_OVER = 20 * 1048576
FILE_MOST = 32 * 1048576                 # no file of the tool may be bigger


def apart(s, stem):
    """-> (the page with the shapes of its other ways taken out, {file name: what the file holds})"""
    m = re.search(r'var SLIDE_SHAPES = (\{.*?\});\n</script>', s, re.S)
    if not m: return s, {}
    every = json.loads(m.group(1)); out = {}
    for k3 in list(every):
        if re.match(r'\d+w\d+$', k3):
            name = '%s.%s.json' % (stem, k3); out[name] = json.dumps(every[k3], separators=(',', ':')); every[k3] = {'from': name}
    if not out: return s, {}
    return s[:m.start(1)] + json.dumps(every, separators=(',', ':')) + s[m.end(1):], out


# The finer solids of a slide's 3D view (its Resolution menu) do not lie in its page here. Where a slide's folder holds
# lists of tiles (slides/cslide.py --tiles: tiles_<k>_g<grid>.json, the tiles themselves in slides/tiles), the page's
# own finer solids are taken out and the page is told the tiles in their place: for a fractal (and for a fractal in
# another way) tiles: { from: t<k>.json, g1: { frame: [solids] }, g4: the same }. The tiles of all the slides of a
# part lie beside its pages, each once: t<k>.json lists for each solid its tiles (the number of the file, where the
# tile's bytes begin in it, the tile's row), the bytes lie in t<k>a-NNN.txt (grid 1: High) and t<k>b-NNN.txt (grid 4:
# Highest), about TILE_FILE bytes each, written as text in base64 (a third longer: the place the tool is published
# to serves text, pages, pictures and the like, and no file of bare bytes). The 3D view reads the list, and the
# files of the tiles it shows.
TILE_FILE = 900 * 1024
TILE_LISTS = os.path.join(HERE, 'slides')
WITHOUT_TILES = '--without-tiles' in sys.argv


class Tiles:
    """the tiles of one part's slides, for one fractal"""
    tight = False                        # the files are written the tight way (dense.py), not in base64: see tight() below

    def __init__(self, out, k): self.out = out; self.k = k; self.names = {}; self.solids = []; self.files = []; self.open = {}; self.size = 0; self.places = {}

    def solid(self, name, grid, sided=False):
        path = os.path.join(TILE_LISTS, 'tiles', name)
        # (sided: each tile's row is followed by the boxes of its two sides, see SIDED)
        sides = json.load(io.open(path + '.sides.json', encoding='utf-8')) if sided and grid == 4 and os.path.isfile(path + '.sides.json') else None
        if (name, grid) in self.names:
            had = self.solids[self.names[(name, grid)]]
            if sides:
                for t, sd in zip(had, sides):
                    if len(t) == 17: t.extend(sd)
            return self.names[(name, grid)]
        rows = json.load(io.open(path + '.json', encoding='utf-8')); data = io.open(path + '.bin', 'rb').read(); at = 0; tiles = []
        tag = {1: 'a', 4: 'b'}[grid]
        if sides: assert len(sides) == len(rows), name; rows = [row + sd for row, sd in zip(rows, sides)]
        for row in rows:
            cur = self.open.get(tag)
            if cur is None or len(cur[1]) + row[14] > TILE_FILE and len(cur[1]): cur = self.flush(tag)
            tiles.append([cur[0], len(cur[1])] + row); cur[1].extend(data[at:at + row[14]]); at += row[14]
            self.places[grid] = self.places.get(grid, 0) + row[3] * (1 if row[4] & 1 else 2)
        assert at == len(data), name
        self.names[(name, grid)] = len(self.solids); self.solids.append(tiles)
        return self.names[(name, grid)]

    def flush(self, tag=None):
        """the file of tiles that is being filled is written; -> the next one of its kind: [its number, its bytes]"""
        for g in ([tag] if tag else sorted(self.open)):
            cur = self.open.get(g)
            if cur is not None and len(cur[1]):
                text = dense.write(bytes(cur[1])).encode('ascii') if self.tight else base64.b64encode(bytes(cur[1])); io.open(os.path.join(self.out, self.files[cur[0]]), 'wb').write(text); self.size += len(text)
            if tag: self.files.append('t%d%s-%03d.txt' % (self.k, g, sum(1 for f in self.files if f.startswith('t%d%s-' % (self.k, g))))); self.open[g] = [len(self.files) - 1, bytearray()]
        return self.open.get(tag)

    def close(self):
        self.flush()
        name = 't%d.json' % self.k; s = json.dumps({'files': self.files, 'solids': self.solids}, separators=(',', ':'))
        io.open(os.path.join(self.out, name), 'w', encoding='utf-8', newline='\n').write(s)
        return name, len(s) + self.size


# A slide with two menus holds the shapes of every pair of their choices, and one such slide can be more than one place
# may hold. It is dealt out by the choices of its second menu (--choices): the page of this tool keeps the shapes of
# the pairs of the choices it holds, and SLIDE_DATA.away2 tells its script where each other choice stands (the other
# tool's address with the part, the slide and the choice named after it; '': not known where), away2says the words of
# the way there. The first pair's shapes stay in every such page, bare (no finer solids, no tiles): the page's script
# knows a fractal by them.
AWAY2_SAYS = [u'\u201c%s\u201d is shown in another tool, which holds the rest of this slide: its pictures are more than one tool may hold.', u'Open it there \u2197']
# The solids of the finest grid are dealt out by approach (--finest): which approach a shape of a slide of part C is
# of. A slide with the menu of approaches: its choice (a slide with two menus: the first menu's choice of the pair);
# FINEST_OF: the slides without that menu whose bulbs are stood upright by one approach (0, and every slide not
# named: of no approach, held everywhere).
FINEST_WAYED = ('cw', 'cy', 'c2', 'c4', 'c5', 'c6')
# SIDED: the slides whose finest solids lie in one another (slide 10 of part C: the same bulb stood at seven angles about
# its spine). There the tiles in view never get few enough for the 3D view by the tiles' own boxes, each of which
# reaches from one skin of its solid to the other. The rows of such a slide's finest tiles are followed by the box of
# each side by itself (slides/cslide.py, tile_sides; slides/tiles/<name>.sides.json), and the 3D view goes by those.
SIDED = ('c8',)
FINEST_OF = {'c1': 3, 'c8': 3, 'c9': 3}
AWAY4_SAYS = [u'The Highest resolution of these shapes is in another tool: every approach\u2019s finest solids are more than one tool may hold.', u'Open it there \u2197']
# ... and by fractal, where one slide's finest solids of one approach are more than a tool may hold (--finest-fractals)
AWAY4K_SAYS = [u'The Highest resolution of this fractal is in another tool: this slide\u2019s finest solids are more than one tool may hold.', u'Open it there \u2197']
def approach_of(d, D, shape):
    """the approach the shapes numbered `shape` (1: the first) of the slide in slides/<d> are of (0: of none)"""
    if d in FINEST_OF: return FINEST_OF[d]
    if d not in FINEST_WAYED: return 0
    ways = D.get('ways') or []
    return (shape - 1) % len(ways) + 1 if D.get('ways2') and ways else shape




def dealt(s, n, key):
    """the page s of slide n of the part with that key -> (the page as this tool holds it, the shapes in it that are bare)"""
    if not CHOICES or CHOICES[0] != n: return s, ()
    md = re.search(r'var SLIDE_DATA = (\{.*?\});\n</script>', s, re.S); D = json.loads(md.group(1).replace('<\\/', '</'))
    ways, ways2 = D.get('ways') or [], D.get('ways2') or []
    assert ways and ways2 and CHOICES[2] <= len(ways2), '--choices: slide %d has no second menu with %d choices' % (n, CHOICES[2])
    held = [c for c in ways2 if CHOICES[1] <= c <= CHOICES[2]]; D['away2'] = {}
    for c in ways2:
        if c in held: continue
        at = [addr for a, b, addr in ELSE_CHOICES if a <= c <= b]
        D['away2'][str(c)] = at[-1] + '#part-%s-%d.%d' % (key, n, c) if at else ''
    D['away2says'] = AWAY2_SAYS
    s = s[:md.start(1)] + json.dumps(D, separators=(',', ':')).replace('</', '<\\/') + s[md.end(1):]
    m = re.search(r'var SLIDE_SHAPES = (\{.*?\});\n</script>', s, re.S); every = json.loads(m.group(1)); bare = []
    for k3 in list(every):
        mk = re.match(r'(\d+)(?:w(\d+))?$', k3)
        if not mk or not isinstance(every[k3], dict): continue
        pair = int(mk.group(2) or 1)
        if (pair - 1) // len(ways) + 1 in held: continue
        if pair == 1: every[k3].pop('fine', None); bare.append(k3)
        else: del every[k3]
    return s[:m.start(1)] + json.dumps(every, separators=(',', ':')) + s[m.end(1):], tuple(bare)


def tiled(s, d, stores, out, bare=(), n=0, key=''):
    """the page s of the slide whose program lies in slides/<d>: its finer solids taken out where the slide has tiles for
    them, and the tiles named in their place -> the page (unchanged if the slide has none). bare: the shapes that get
    no tiles (dealt). n, key: the slide's number and its part's key (for the address of the tool that holds the finest
    solids of an approach this tool does not hold them of: --finest)"""
    m = re.search(r'var SLIDE_SHAPES = (\{.*?\});\n</script>', s, re.S); md = re.search(r'var SLIDE_DATA = (\{.*?\});\n</script>', s, re.S)
    if not m or not md or WITHOUT_TILES: return s
    every = json.loads(m.group(1)); D = json.loads(md.group(1).replace('<\\/', '</')); found = False; said = False
    for k3 in list(every):
        mk = re.match(r'(\d+)(w\d+)?$', k3)
        if not mk or not isinstance(every[k3], dict) or k3 in bare: continue
        k = int(mk.group(1)); lists = {}
        for grid in (1, 4):
            path = os.path.join(TILE_LISTS, d, 'tiles_%d%s_g%d.json' % (k, mk.group(2) or '', grid))
            if os.path.isfile(path): lists[grid] = json.load(io.open(path, encoding='utf-8'))
        if 1 not in lists: continue                                    # (the finest tiles stand in for nothing: without the others the page's own finer solids stay)
        # the finest solids of an approach this tool does not hold: left out, and the way to the tool that holds them
        # (the slide, the choice of a second menu, the approach, the fractal and the resolution named after its address)
        shape = int((mk.group(2) or 'w1')[1:]); ap = approach_of(d, D, shape); away4 = None
        other_k = bool(FINEST_K and FINEST_K[0] == n and k not in FINEST_K[1])      # (a fractal whose finest solids of this slide another tool holds)
        if FINEST_HELD is not None and ap and (ap not in FINEST_HELD or other_k) and 4 in lists:
            del lists[4]; ways = D.get('ways') or []; mr = re.search(r'<select id="v3dres" data-finest="(\d)"', s)
            if finest_at(ap, n) and mr:
                away4 = '%s#part-%s-%d%s-w%d-k%d-r%s' % (finest_at(ap, n), key, n, '.%d' % ((shape - 1) // len(ways) + 1) if D.get('ways2') and ways else '', ap, k, mr.group(1))
        ends = sorted(set(str(st['last']) for st in D['set'][str(k)]['stages']))
        for grid, L in lists.items():
            if L.get('grid') != grid or sorted(L['at']) != ends: raise SystemExit('%s: the tiles of fractal %s (grid %d) are of the frames %s, the steps end on %s' % (d, k3, grid, sorted(L['at']), ends))
        if k not in stores: stores[k] = Tiles(out, k)
        T = {'from': 't%d.json' % k}
        for grid, L in sorted(lists.items()): T['g%d' % grid] = dict((f, [stores[k].solid(name, grid, d in SIDED) for name in names]) for f, names in L['at'].items())
        if away4: T['away4'] = away4; said = AWAY4K_SAYS if other_k and ap in FINEST_HELD else (said or AWAY4_SAYS)
        every[k3]['tiles'] = T; every[k3].pop('fine', None); found = True
    if not found: return s
    s = s[:m.start(1)] + json.dumps(every, separators=(',', ':')) + s[m.end(1):]
    if said:
        md = re.search(r'var SLIDE_DATA = (\{.*?\});\n</script>', s, re.S); D['away4says'] = said
        s = s[:md.start(1)] + json.dumps(D, separators=(',', ':')).replace('</', '<\\/') + s[md.end(1):]
    return s


# base64 loses a quarter of every letter. A page whose 3D view can read the tighter writing of dense.py (it says so:
# the word DENSE91 in slides/cslide_view.js) has its blocks of shapes written that way here, 7.7% shorter, and the
# files of tiles of a part are written that way when all the part's pages can read it. A slide's page by itself, as
# slides/cslide.py makes it, stays in base64.
def tight(s):
    """the page with every block of its shapes written the tight way (unchanged if its 3D view cannot read that)"""
    m = re.search(r'var SLIDE_SHAPES = (\{.*?\});\n</script>', s, re.S)
    if not m or 'DENSE91' not in s: return s
    every = json.loads(m.group(1))
    for one in every.values():
        if not isinstance(one, dict): continue
        for e in [one] + [x for x in one.get('fine', []) if isinstance(x, dict)]:
            if isinstance(e.get('block'), str) and e['block'][:1] != dense.MARK: e['block'] = dense.from_base64(e['block'])
    return s[:m.start(1)] + json.dumps(every, separators=(',', ':')) + s[m.end(1):]


if os.path.isdir(SITE): shutil.rmtree(SITE)
os.makedirs(SITE)
page = SHELL_HEAD + build() + SHELL_FOOT
io.open(os.path.join(SITE, 'index.html'), 'w', encoding='utf-8', newline='\n').write(page)
print('index.html %d bytes (the frame page: %d)' % (os.path.getsize(os.path.join(SITE, 'index.html')), os.path.getsize(BASE)))
total = os.path.getsize(os.path.join(SITE, 'index.html')); files = 1
for key, folder, letter, rows, after in SETS:
    os.makedirs(os.path.join(SITE, folder)); stores = {}
    rows = [r for r in rows if r[1] is not None]                    # (a slide that stands in another tool has no page here)
    Tiles.tight = all('DENSE91' in io.open(p, encoding='utf-8').read() for n, p, w, kind in rows)
    for n, p, w, kind in rows:
        s = io.open(p, encoding='utf-8').read()
        assert kind in ('plays', 'steps', 'waits', 'still'), (n, kind)
        assert s.count('</body>') == 1 and 'ltSlide' not in s, p
        # a still slide has neither fractal buttons nor a play button; a slide that plays has its steps
        assert s.count('id="fractals"') == (0 if kind == 'still' else 1), p
        assert s.count('id="play"') == (0 if kind == 'still' else 1), p
        assert s.count('id="stages"') == (1 if kind in ('plays', 'steps') else 0), p
        # the slide's first fractal: the one named at the end of its address (#k=1), else its own first one (a still
        # slide has one shape only, which is its own first one)
        assert s.count(FIRST_OLD) == 1, (p, s.count(FIRST_OLD))
        s = s.replace(FIRST_OLD, FIRST_NEW, 1)
        # only a slide that plays is started and stopped from outside
        s = s.replace('</body>', HELPER.replace('__AUTO__', 'true' if kind == 'plays' else 'false') + '</body>', 1)
        beside = {}
        s, bare = dealt(s, n, key)
        s = tight(tiled(s, os.path.basename(os.path.dirname(p)), stores, os.path.join(SITE, folder), bare, n, key))
        if len(s) > APART_OVER: s, beside = apart(s, 'slide-%02d' % n)
        out = os.path.join(SITE, folder, 'slide-%02d.html' % n)
        io.open(out, 'w', encoding='utf-8', newline='\n').write(s)
        total += os.path.getsize(out); files += 1
        print('%s/slide-%02d.html %10d bytes  %-24s %s' % (folder, n, os.path.getsize(out), w, re.findall(r'<title>(.*?)</title>', s[:3000])[0]))
        for name in sorted(beside):
            io.open(os.path.join(SITE, folder, name), 'w', encoding='utf-8', newline='\n').write(beside[name])
            total += len(beside[name]); files += 1
        if beside: print('   beside it, the shapes of the other ways: %d files, %.1f MB' % (len(beside), sum(len(v) for v in beside.values()) / 1e6))
        for name in ['slide-%02d.html' % n] + sorted(beside):
            if os.path.getsize(os.path.join(SITE, folder, name)) > FILE_MOST: raise SystemExit('%s/%s is over %d bytes: too big for a file of the tool' % (folder, name, FILE_MOST))
    for k in sorted(stores):
        name, size = stores[k].close(); total += size; files += 1 + len(stores[k].files)
        print('%s/%s and %d files of tiles, %.1f MB: %s' % (folder, name, len(stores[k].files), size / 1e6, ', '.join('grid %d: %.1f million places' % (g, n / 1e6) for g, n in sorted(stores[k].places.items()))))
        for f in stores[k].files + [name]:
            if os.path.getsize(os.path.join(SITE, folder, f)) > FILE_MOST: raise SystemExit('%s/%s is over %d bytes: too big for a file of the tool' % (folder, f, FILE_MOST))
print('together %.1f MB in %d files' % (total / 1e6, files))
if PYG:
    import pyrun
    pyrun.main(['--given', '--out', os.path.join(SITE, 'py')])
    if PYJS:
        for name in ('pyodide.mjs', 'pyodide.asm.mjs'): shutil.copyfile(os.path.join(PYJS, name), os.path.join(SITE, 'py', name))
        print('NOT FOR A PLACE THAT MAY NOT CARRY PYTHON: site/py holds Pyodide\'s two programs (--py-js)')
if PY:
    import pyrun
    pyrun.main(['--from', PY, '--out', os.path.join(SITE, 'py')])
