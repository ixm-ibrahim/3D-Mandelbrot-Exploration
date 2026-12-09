# -*- coding: utf-8 -*-
# build.py : the learning tool, with parts B and C told as slides.
# It takes the frame page (frame.html: the tool with its parts A and C to F) and changes one thing: while part B or
# part C is open, the shared panel is hidden and a slide viewer stands in its place (Back, Next, one button for each
# slide, the slide's own page in a frame). Each slide page becomes a file of its own, b/slide-NN.html or
# c/slide-NN.html, with a few lines added at its end that tell the tool how tall the slide is and which fractal is
# shown, and take the fractal from the tool.
#   python build.py               -> site\index.html, site\b\slide-01.html ..., site\c\slide-01.html ... (the folder is made anew)
#   python build.py --upto 7      -> of part B only the slides 1 to 7
#   python build.py --without-c   -> part C stays as the frame page has it (its slides are not needed then)
#   python build.py --pages DIR   -> the slide pages are read from DIR\s1 ... DIR\s11 and DIR\c1 ... (unless given: slides\)
import io, os, re, sys, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, 'frame.html')
SITE = os.path.join(HERE, 'site')
PAGES = sys.argv[sys.argv.index('--pages') + 1] if '--pages' in sys.argv else os.path.join(HERE, 'slides')
# number, the slide's folder, its page there, the words on its button, and how the slide is run:
#   'plays'   it has steps and plays by itself: the tool starts it when it is shown and stops it when it is left
#   'waits'   it has fractal buttons and a play button, but waits for the reader: it is not started or stopped from outside
#   'still'   one shape whatever the fractal, and nothing plays: no fractal buttons, no steps, no play button
SLIDES_B = [
    (1, 's1', 'three-wishes-slide.html', 'What we want', 'plays'),
    (2, 's2', 'straight-down-slide.html', 'Straight down', 'plays'),
    (3, 's3', 'sphere-slide.html', 'A sphere', 'plays'),
    (4, 's4', 'stay-or-fly-off-slide.html', 'Stay or fly off', 'plays'),
    (5, 's5', 'two-ends-slide.html', 'The two ends', 'plays'),
    (6, 's6', 'the-3d-shape-slide.html', 'The 3D shape', 'plays'),
    (7, 's7', 'the-reset-slide.html', 'A reset', 'plays'),
    (8, 's8', 'two-points-slide.html', 'Two points', 'plays'),
    (9, 's9', 'every-option-slide.html', 'Every option', 'waits'),
    (10, 's10', 'its-own-c-slide.html', 'The Mandelbrot set', 'still'),
    (11, 's11', 'on-to-part-c-slide.html', 'On to part C', 'plays'),
]
# part C's slides (their pages are made by slides\cslide.py: python slides\cslide.py c1, and so on)
SLIDES_C = [
    (1, 'c1', 'second-copy-slide.html', 'A second copy', 'plays'),
    (2, 'c2', 'bulbs-on-bulbs-slide.html', 'Bulbs on bulbs', 'plays'),
    (3, 'c3', 'two-points-across-slide.html', 'Two points across', 'plays'),
    (4, 'c4', 'sphere-on-the-surface-slide.html', 'A sphere on the surface', 'plays'),
    (5, 'c5', 'again-round-each-line-slide.html', 'The step again', 'plays'),
]
upto = int(sys.argv[sys.argv.index('--upto') + 1]) if '--upto' in sys.argv else len(SLIDES_B)
# the parts told as slides: the part's key in the frame page, the folder its slide pages go to, its letter, its
# slides, and where Next leads after its last slide (that part's key, the words on the button)
SETS = [('b', 'b', 'B', [r for r in SLIDES_B if r[0] <= upto], ('d', 'Part C'))]
if '--without-c' not in sys.argv: SETS.append(('d', 'c', 'C', SLIDES_C, ('e', 'Part D')))
SETS = [(key, folder, letter, [(n, os.path.join(PAGES, d, f), w, kind) for n, d, f, w, kind in rows], after) for key, folder, letter, rows, after in SETS]
for key, folder, letter, rows, after in SETS:
    for n, p, w, kind in rows:
        assert os.path.exists(p), 'missing: slide %d of part %s, %s (made by %s)' % (n, letter, p, 'make_slide.py in its folder' if letter == 'B' else 'slides/cslide.py')

SEARCH = ('A learning tool about how a flat fractal made by squaring can be grown into a 3D shape, step by step. '
          'Part A gives the 2D formula, part B tells in playing slides how a point in space gets a sphere and which choices that brings, '
          'part C tells in slides how the bodies get bulbs on top: a second copy of the fractal standing upright on each body\'s own line, '
          'and the later parts go on with bulbs on top of the bodies and bulbs all over their surface.')
assert len(SEARCH) < 600

# ---- one line of each slide page's own script is changed: which fractal it opens on
FIRST_OLD = u'var chosen = order[0];'
FIRST_NEW = (u"var chosen = (function () { try { var m = /[#&]k=([0-9])/.exec(window.location.hash || ''); "
             u"if (m && order.indexOf(m[1]) >= 0) { return m[1]; } } catch (e) {} return order[0]; }());")

# ---- the lines added to the end of each slide page
HELPER = u"""<script>
/* Inside the tool's frame: tells the tool how tall this slide is and which fractal is shown, and takes the fractal from it. */
(function () {
  if (window.parent === window) return;
  var last = 0, AUTO = __AUTO__;   /* AUTO: this slide plays by itself when it opens */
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
  var cv = document.querySelector('canvas'), veiled = 0;
  function unveil() { if (veiled) { clearTimeout(veiled); veiled = 0; if (cv) cv.style.visibility = ''; } }
  function veil() { if (!cv) return; unveil(); cv.style.visibility = 'hidden'; veiled = setTimeout(unveil, 8000); }
  if (cv && window.CanvasRenderingContext2D) {
    var draw = CanvasRenderingContext2D.prototype.drawImage;
    CanvasRenderingContext2D.prototype.drawImage = function () {
      var r = draw.apply(this, arguments);
      if (veiled && this.canvas === cv) unveil();
      return r;
    };
  }
  window.addEventListener('resize', tall);
  if (window.ResizeObserver) { new ResizeObserver(tall).observe(document.querySelector('main') || document.body); }
  else { setInterval(tall, 500); }
  document.addEventListener('click', function (e) {
    var b = e.target && e.target.closest ? e.target.closest('#fractals button') : null;
    if (b) parent.postMessage({ ltSlide: 1, fractal: b.getAttribute('data-k') }, '*');
  }, true);
  window.addEventListener('message', function (e) {
    var d = e.data; if (!d || d.ltTool !== 1 || e.source !== window.parent) return;
    var b;
    if (d.fractal != null && String(d.fractal) !== shown()) {
      b = document.querySelector('#fractals button[data-k="' + String(d.fractal).replace(/[^0-9]/g, '') + '"]');
      if (b) { veil(); b.click(); }
    }
    /* loaded ahead and not shown yet, or left behind: the play stops on the first still; shown: it plays from the start */
    if (d.hold && AUTO) { b = document.querySelector('#stages button[data-n="0"]'); if (b) b.click(); }
    if (d.show && AUTO) { b = document.getElementById('play'); if (b) b.click(); }
    if (d.ask) { last = 0; tall(); }
  });
  function ready() { tall(); parent.postMessage({ ltSlide: 1, ready: 1, fractal: shown() }, '*'); }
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
#bs .bs-top{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0 0 10px}
#bs .bs-top span{font-size:13px;color:var(--text-secondary)}
#bsl{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:6px;margin:0 0 10px}
#bsl button{display:flex;gap:6px;align-items:baseline;text-align:left;min-width:0;padding:6px 9px;font-size:13px;line-height:1.25}
#bsl button b{font-weight:600}
#bsl button span{overflow-wrap:anywhere}
#bsl button[aria-pressed="true"]{background:var(--accent-soft);border-color:var(--accent)}
#bsf2{display:flex;justify-content:flex-end;gap:10px;margin:10px 0 0}
#bsw{border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff}
#bsw iframe{display:block;width:100%;height:1040px;border:0;background:#fff}
/* a slide loaded ahead waits here, laid out at its real width but not shown */
#bsw .bsh{height:0;overflow:hidden;visibility:hidden}
#bsw .bsh.on{height:auto;overflow:visible;visibility:visible}
#bsq{display:flex;align-items:center;justify-content:center;min-height:420px;font-size:15px;color:#555}
#bsq[hidden]{display:none}
#bs button[disabled]{opacity:.45;cursor:default}
@media (max-width:540px){
.wrap.bs-on .part{padding-left:6px;padding-right:6px}
#bsw{border:0;border-radius:0}
}
</style>
"""


def viewer_markup():
    # the buttons of the slides are put in by the viewer's script, for the part that is open
    return (u'<div id="bs" hidden>\n'
            u'<div class="bs-top"><button id="bsk">&larr; Back</button><span id="bsn"></span><button id="bsf">Next &rarr;</button></div>\n'
            u'<nav id="bsl" aria-label="The slides"></nav>\n'
            u'<div id="bsw"><div id="bsq" role="status" hidden></div></div>\n'
            u'<div id="bsf2"><button id="bsk2">&larr; Back</button><button id="bsf3">Next &rarr;</button></div>\n'
            u'</div>\n')


SCRIPT = u"""<script>
/* Parts B and C as slides. The tool calls __ltpage.onpart(key) whenever a part is opened: with a part that is told as
   slides the shared panel is hidden and the slide viewer shown, with that part's slides; with any other part it is
   the other way round and the slide's frame is taken away.
   SETS: by the part's key, the folder of its slide pages (dir), its letter, the words on its slides' buttons (names),
   and where Next leads after the last slide (next: that part's key, after: the words on the button). */
(function () {
  var SETS = __SETS__, PG = window.__ltpage || (window.__ltpage = {}), key = null, set = null, SL = [], cur = 1, fractal = null, on = false;
  /* pool: the slides that are loaded now, by number. The one shown, the next one (loaded ahead while the shown one
     is looked at, so that Next shows it at once), and on a roomy machine the one just left (so that Back does too). */
  var pool = {}, ahead = 0;
  var ROOMY = !(navigator.deviceMemory && navigator.deviceMemory <= 4) && window.innerWidth > 540;
  var $ = function (i) { return document.getElementById(i); };
  var bs = $('bs'), body = $('ybody'), wrap = document.querySelector('.wrap'), box = $('bsw'), rot = $('lede-rot'), wait = $('bsq');
  try { var f = localStorage.getItem('lt-b-fractal'); if (f === '0' || f === '1' || f === '3') fractal = f; } catch (e) {}
  /* the slide a part was left on */
  function left(k) {
    var c = 1;
    try { var s = +localStorage.getItem('lt-' + SETS[k].dir + '-slide'); if (s >= 1 && s <= SETS[k].names.length) c = s; } catch (e) {}
    return c;
  }
  /* the buttons of the open part's slides */
  function list() {
    var nav = $('bsl'), i, b;
    nav.setAttribute('aria-label', 'The slides of part ' + set.letter); nav.textContent = '';
    for (i = 1; i <= SL.length; i++) {
      b = document.createElement('button'); b.setAttribute('data-s', i); b.setAttribute('aria-pressed', 'false');
      b.appendChild(document.createElement('b')).textContent = i; b.appendChild(document.createElement('span')).textContent = SL[i - 1];
      nav.appendChild(b);
    }
  }
  function name(n) { return 'Slide ' + n + ' of part ' + set.letter + ': ' + SL[n - 1]; }
  function mark() {
    $('bsn').textContent = 'Slide ' + cur + ' of ' + SL.length;
    [].forEach.call(document.querySelectorAll('#bsl button'), function (b) { b.setAttribute('aria-pressed', +b.getAttribute('data-s') === cur ? 'true' : 'false'); });
    $('bsk').disabled = $('bsk2').disabled = cur <= 1;
    var last = cur >= SL.length, t = last ? set.after + ' \\u2192' : 'Next \\u2192';
    $('bsf').textContent = t; $('bsf3').textContent = t;
    var h = $('ysr'); if (h && on) h.textContent = name(cur);
  }
  function say(it, what) {
    what.ltTool = 1; if (fractal != null) what.fractal = fractal;
    try { it.frame.contentWindow.postMessage(what, '*'); } catch (e) {}
  }
  function make(n) {
    var it = { n: n, wrap: document.createElement('div'), frame: document.createElement('iframe'), ready: false, held: false, tallest: 0 };
    it.wrap.className = 'bsh';
    it.frame.title = name(n);
    it.frame.addEventListener('load', function () { arrived(it); });
    /* the slide opens on the fractal the reader has chosen: it reads it from the end of its address */
    it.frame.src = set.dir + '/slide-' + (n < 10 ? '0' : '') + n + '.html' + (fractal != null ? '#k=' + fractal : '');
    it.wrap.appendChild(it.frame); box.appendChild(it.wrap); pool[n] = it;
    return it;
  }
  function drop(n) { var it = pool[n]; if (it) { box.removeChild(it.wrap); delete pool[n]; } }
  function clear() { clearTimeout(ahead); Object.keys(pool).forEach(function (k) { drop(+k); }); wait.hidden = true; }
  function plan(ms) {
    clearTimeout(ahead);
    ahead = setTimeout(function () { if (on && cur < SL.length && !pool[cur + 1]) make(cur + 1); }, ms);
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
    if (it.ready) {
      wait.hidden = true; it.wrap.className = 'bsh on';
      if (it.held) { it.held = false; say(it, { show: 1 }); }
      plan(300);
    } else { wait.textContent = 'Loading slide ' + cur + '\\u2026'; wait.hidden = false; clearTimeout(ahead); }
    Object.keys(pool).forEach(function (k) { if (+k < cur - (ROOMY ? 1 : 0) || +k > cur + 1) drop(+k); });
  }
  function open(n, move) {
    cur = Math.max(1, Math.min(SL.length, n));
    try { localStorage.setItem('lt-' + set.dir + '-slide', String(cur)); } catch (e) {}
    mark(); show();
    if (move) { var r = bs.getBoundingClientRect(); if (r.top < 0) bs.scrollIntoView(); }
  }
  function next() { if (cur >= SL.length) { if (window.__lt && window.__lt.setPart) window.__lt.setPart(set.next); } else open(cur + 1, 1); }
  function back() { if (cur > 1) open(cur - 1, 1); }
  $('bsk').addEventListener('click', back); $('bsk2').addEventListener('click', back);
  $('bsf').addEventListener('click', next); $('bsf3').addEventListener('click', next);
  $('bsl').addEventListener('click', function (e) { var b = e.target.closest ? e.target.closest('button') : null; if (b) open(+b.getAttribute('data-s'), 0); });
  window.addEventListener('message', function (e) {
    var d = e.data, it = null; if (!d || d.ltSlide !== 1) return;
    Object.keys(pool).forEach(function (k) { if (pool[k].frame.contentWindow === e.source) it = pool[k]; });
    if (!it) return;
    if (d.tall) { var h = Math.min(4000, Math.max(300, +d.tall || 0)); if (h > it.tallest) { it.tallest = h; it.frame.style.height = (h + 4) + 'px'; } }
    if (d.ready) arrived(it);
    /* only the slide that is shown says which fractal the reader chose */
    else if (d.fractal != null && it.n === cur) {
      fractal = String(d.fractal); try { localStorage.setItem('lt-b-fractal', fractal); } catch (e2) {}
      /* the slides that wait change to it now, so that its pictures are unpacked before they are shown */
      Object.keys(pool).forEach(function (k) { var o = pool[k]; if (o !== it && o.ready && o.held) say(o, { hold: 1 }); });
    }
  });
  var width = window.innerWidth;
  window.addEventListener('resize', function () {
    if (window.innerWidth === width) return; width = window.innerWidth;
    Object.keys(pool).forEach(function (k) { var o = pool[k]; o.tallest = 0; if (o.ready) { try { o.frame.contentWindow.postMessage({ ltTool: 1, ask: 1 }, '*'); } catch (e) {} } });
  });
  var onpart = PG.onpart, onstep = PG.onstep;
  PG.onpart = function (k) {
    if (onpart) onpart(k);
    on = !!SETS[k];
    /* another part's slides: what is loaded of the part before goes, the list of buttons is made anew */
    if (on && k !== key) { clear(); key = k; set = SETS[k]; SL = set.names; cur = left(k); list(); }
    body.style.display = on ? 'none' : '';
    bs.hidden = !on;
    wrap.classList.toggle('bs-on', on);
    if (rot) rot.style.display = on ? 'none' : '';
    if (on) { mark(); show(); }
    else clear();
  };
  PG.onstep = function (id) { if (onstep) onstep(id); if (on) mark(); };
  window.__ltslides = {
    open: open,
    frame: function () { var it = pool[cur]; return it && it.ready ? it.frame : null; },
    frameOf: function (n) { var it = pool[n]; return it && it.ready ? it.frame : null; },
    state: function () {
      var it = pool[cur], p = {};
      Object.keys(pool).forEach(function (k) { var o = pool[k]; p[k] = !o.ready ? 'loading' : o.held ? 'waiting' : 'shown'; });
      return { on: on, part: on ? key : null, cur: cur, fractal: fractal, tallest: it ? it.tallest : 0, frame: !!it, ready: !!(it && it.ready), pool: p, wait: !wait.hidden };
    }
  };
})();
</script>
"""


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
    # the viewer's markup: inside the open part, after the shared panel
    old = u'<div id="ys" style="min-height:84px"></div>\n</div>\n</section>\n'
    t = once(old, u'<div id="ys" style="min-height:84px"></div>\n</div>\n' + viewer_markup() + u'</section>\n')
    # the viewer's styles and script: before the script that sets the first heading, so that the hooks are in place
    # before the tool starts
    sets = json.dumps({key: {'dir': folder, 'letter': letter, 'names': [w for n, p, w, kind in rows], 'next': after[0], 'after': after[1]}
                       for key, folder, letter, rows, after in SETS}, ensure_ascii=False, sort_keys=True)
    old = u'<script data-lt-first>'
    t = once(old, STYLE + SCRIPT.replace(u'__SETS__', sets) + old)
    return t


# frame.html is the page's body alone: these lines make a whole document of it.
SHELL_HEAD = ('<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">'
              '<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
              'html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}'
              'img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n')
SHELL_FOOT = '\n</body></html>'

if os.path.isdir(SITE): shutil.rmtree(SITE)
os.makedirs(SITE)
page = SHELL_HEAD + build() + SHELL_FOOT
io.open(os.path.join(SITE, 'index.html'), 'w', encoding='utf-8', newline='\n').write(page)
print('index.html %d bytes (the frame page: %d)' % (os.path.getsize(os.path.join(SITE, 'index.html')), os.path.getsize(BASE)))
total = os.path.getsize(os.path.join(SITE, 'index.html')); files = 1
for key, folder, letter, rows, after in SETS:
    os.makedirs(os.path.join(SITE, folder))
    for n, p, w, kind in rows:
        s = io.open(p, encoding='utf-8').read()
        assert kind in ('plays', 'waits', 'still'), (n, kind)
        assert s.count('</body>') == 1 and 'ltSlide' not in s, p
        # a still slide has neither fractal buttons nor a play button; a slide that plays has its steps
        assert s.count('id="fractals"') == (0 if kind == 'still' else 1), p
        assert s.count('id="play"') == (0 if kind == 'still' else 1), p
        assert s.count('id="stages"') == (1 if kind == 'plays' else 0), p
        # the slide's first fractal: the one named at the end of its address (#k=1), else its own first one (a still
        # slide has one shape only, which is its own first one)
        assert s.count(FIRST_OLD) == 1, (p, s.count(FIRST_OLD))
        s = s.replace(FIRST_OLD, FIRST_NEW, 1)
        # only a slide that plays is started and stopped from outside
        s = s.replace('</body>', HELPER.replace('__AUTO__', 'true' if kind == 'plays' else 'false') + '</body>', 1)
        out = os.path.join(SITE, folder, 'slide-%02d.html' % n)
        io.open(out, 'w', encoding='utf-8', newline='\n').write(s)
        total += os.path.getsize(out); files += 1
        print('%s/slide-%02d.html %10d bytes  %-24s %s' % (folder, n, os.path.getsize(out), w, re.findall(r'<title>(.*?)</title>', s[:3000])[0]))
print('together %.1f MB in %d files' % (total / 1e6, files))
