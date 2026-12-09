# -*- coding: utf-8 -*-
"""port_player.py : the player of part C's slides, put into the page scripts of part B's slides.

What the player does: Play goes on from the picture that shows (from the very end it begins anew); pressed while it
plays, it pauses, and the next press goes on; the button of the step that plays fills from left to right (and says
how far in data-p, which the tool's bar reads); a fractal button keeps the step where a slide has no rule of its own
for it. Slide 10 has nothing that plays and is left alone.

    python port_player.py                    says for each slide whether its script takes the port; changes nothing
    python port_player.py --pages DIR ...    changes built pages in place: every *.html under DIR (or a file) that holds
                                             one of part B's scripts as it is here gets the ported script instead
    python port_player.py --edits FILE       writes, for each slide, the changes as pairs of text (old, new): for a
                                             place where a built page can only be changed by replacing text
    python port_player.py --write            writes the ported scripts over s<N>/page_script.js

--write is not done yet, on purpose: every slide's try_page_harness.js still expects the old Play (a press always
begins anew, a fractal button plays everything), so the harnesses have to be brought up to date together with the
scripts. Until then the scripts here stay as they are, and a built page is brought up with --pages.

The plain slides (1, 2, 3, 5) get cslide_script.js as it is (slide 1 with its own three comments). The others keep
their script and get the same pieces put in, with a "play on" of their own:
    4    the slider: on through the steps and the slider's own run; from a position set by hand, on with that run
    6    the switch: with the whole shape showing, Play begins anew; a fractal button keeps the switch
    7, 8 the list: on with the step that shows for the entry the list shows, then the entries after it
    9    the options: on from the option that shows; no step buttons, so nothing fills
    11   as the plain slides, with its lines that differ from fractal to fractal
"""
import os, sys, io, json, difflib

HERE = os.path.dirname(os.path.abspath(__file__))
SLIDES = (1, 2, 3, 4, 5, 6, 7, 8, 9, 11)
PLAIN = (1, 2, 3, 5)
# build.py changes this one line of a slide's script when it puts the slide into the tool
FIRST_OLD = u'var chosen = order[0];'
FIRST_NEW = (u"var chosen = (function () { try { var m = /[#&]k=([0-9])/.exec(window.location.hash || ''); "
             u"if (m && order.indexOf(m[1]) >= 0) { return m[1]; } } catch (e) {} return order[0]; }());")


def read(name):
    with io.open(os.path.join(HERE, name), encoding='utf-8') as fh: return fh.read()


def stripped(src):
    """a script as it goes into a page: without its comments (slide_common.page_script does the same)"""
    out = []
    for line in src.splitlines():
        cut = None; quote = None; i = 0
        while i < len(line):
            c = line[i]
            if quote:
                if c == '\\': i += 1
                elif c == quote: quote = None
            elif c in '\'"': quote = c
            elif c == '/' and line[i + 1:i + 2] == '/': cut = i; break
            elif c == '/' and line[i + 1:i + 2] == '*': raise SystemExit('a /* comment */ is not provided for (line: %s)' % line.strip())
            i += 1
        if cut is not None:
            line = line[:cut].rstrip()
            if not line: continue
        out.append(line)
    return '\n'.join(out).strip()


class Text(object):
    def __init__(self, n, s): self.n = n; self.s = s
    def swap(self, old, new):
        assert self.s.count(old) == 1, 'slide %d: %d times in its script: %r' % (self.n, self.s.count(old), old[:70])
        self.s = self.s.replace(old, new)
    def after(self, old, more): self.swap(old, old + more)
    def before(self, old, more): self.swap(old, more + old)


# ---- the pieces every slide but 9 gets -------------------------------------------------------------------------
BUTTON = u"  var playButton = doc.getElementById('play');\n"
COLOURS = u"  var DONE = '#1f2328', LEFT = '#68717d';      // the button of the step that plays: the time gone, the time left\n"
STATE = (u"  var filled = null;                        // the button that shows how far its step has played\n"
         u"  var playWord = playButton ? playButton.textContent : '';\n")
FILL = u"""  // the button of the step that plays fills from the left as the step's time goes by; data-p says how far (0 to 1)
  function fill(n, p) {
    var i, b = null;
    for (i = 0; i < stageButtons.length; i++) { if (stageButtons[i].getAttribute('data-n') === String(n)) { b = stageButtons[i]; } }
    if (filled && filled !== b) { filled.style.backgroundImage = ''; filled.removeAttribute('data-p'); }
    filled = (b && p < 1) ? b : null;
    if (b && p < 1) {
      b.style.backgroundImage = 'linear-gradient(to right, ' + DONE + ' ' + (p * 100).toFixed(1) + '%, ' + LEFT + ' ' + (p * 100).toFixed(1) + '%)';
      b.setAttribute('data-p', p.toFixed(3));
    } else if (b) { b.style.backgroundImage = ''; b.removeAttribute('data-p'); }
  }
  function progress() {
    var e;
    if (!seq) { fill(-1, 1); return; }
    e = seq[pos];
    fill(e.n, e.all > 0 ? Math.min(1, (e.t0 + Math.min(acc, e.ms)) / e.all) : 1);
  }
  // the play button says what a press on it does now
  function word() {
    if (!playButton) { return; }
    playButton.textContent = (seq && timer) ? (playButton.getAttribute('data-pause') || 'Pause') : playWord;
    playButton.setAttribute('data-going', (seq && timer) ? '1' : '0');
  }
  // for every entry of what plays: the time of its step's entries before it (t0) and of them all (all); a step that
  // comes once for each entry of the slide's list counts once for each. The time of the last entry does not count:
  // nothing comes after it.
  function timed(list) {
    var tot = {}, i, e, key;
    for (i = 0; i < list.length; i++) { e = list[i]; key = e.n + ' ' + e.p; e.t0 = tot[key] || 0; tot[key] = e.t0 + (i < list.length - 1 ? e.ms : 0); }
    for (i = 0; i < list.length; i++) { list[i].all = tot[list[i].n + ' ' + list[i].p]; }
    return list;
  }

"""
ENDED = u"  function ended() { seq = null; progress(); word(); rest(); }\n"
PAUSE = (u"  // a pause keeps the place in what plays; going on takes it up there\n"
         u"  function pause() { if (seq && timer) { cancelFrame(timer); timer = 0; word(); rest(); } }\n"
         u"  function goOn() { if (seq && !timer) { lastT = -1; timer = nextFrame(tick); word(); } }\n")
ON_PLAY = u"""  // A press that carries data-anew (the tool sets it when a slide that waited is shown) plays from the first picture.
  function onPlay() {
    if (playButton.getAttribute('data-anew')) { playButton.removeAttribute('data-anew'); playAll(chosen); return; }
    if (seq && timer) { pause(); } else if (seq) { goOn(); } else { playOn(chosen); }
  }
"""
PART_OF = u"""  function partOf(k, f) {
    var st = DATA.set[k].stages, n;
    for (n = 0; n < st.length; n++) { if (f >= st[n].first && f <= st[n].last) { return n; } }
    return st.length - 1;
  }
"""
ON_STAGE = u"  function onStage(n) { return function () { playStage(chosen, n); }; }\n"


def engine(T, name):
    """the pieces that are the same for the slides 4, 6, 7, 8 and 11; name: what run() calls the list it is given"""
    T.after(u"  var stageButtons = doc.getElementById('stages').getElementsByTagName('button');\n", BUTTON)
    T.after(u"  var GUARD = 1500;        // a loaded frame whose decoding does not answer is taken as ready after this long\n", COLOURS)
    T.after(u"  var seq = null, pos = 0, acc = 0, lastT = -1, timer = 0, playing = null;\n", STATE)
    T.before(u"  function halt() {\n", FILL)
    T.swap(u"ensure(order[i]).then(function () { if (!seq) { rest(); } }); return; }", u"ensure(order[i]).then(function () { if (!timer) { rest(); } }); return; }")
    T.before(u"  function tick(t) {\n", ENDED)
    T.swap(u"    if (pos < seq.length - 1) { timer = nextFrame(tick); } else { seq = null; rest(); }\n",
           u"    if (pos < seq.length - 1) { progress(); timer = nextFrame(tick); } else { ended(); }\n")
    T.swap(u"      seq = %s; pos = 0; acc = 0; lastT = -1; playing = k;\n" % name, u"      seq = timed(%s); pos = 0; acc = 0; lastT = -1; playing = k;\n" % name)
    T.swap(u"      if (seq.length > 1) { timer = nextFrame(tick); } else { seq = null; rest(); }\n    });\n  }\n",
           u"      if (seq.length > 1) { timer = nextFrame(tick); progress(); word(); } else { ended(); }\n    });\n  }\n" + PAUSE)
    T.swap(u"      else { b.onclick = function () { playAll(chosen); }; }\n", u"      else { b.onclick = onPlay; }\n")


# ---- each slide's own "play on" ----------------------------------------------------------------------------------
ON_4 = u"""  // on from the picture that shows: the rest of its step, the steps after it, and the slider's own run; from a
  // position of the slider (also one set by hand), on with that run to where the slider rests; from there, anew
  function playOn(k) {
    var set = DATA.set[k], f = shown.f, n, all, i;
    if (shown.k !== k || f < 0) { playAll(k); return; }
    if (f >= set.slider.first) {
      all = sliderRun(k);
      i = all.length - 1;
      while (i >= 0 && all[i].f !== f) { i--; }
      if (i < 0 || i >= all.length - 1) { playAll(k); } else { run(k, all.slice(i)); }
      return;
    }
    n = partOf(k, f);
    if (n >= SLIDE) { playAll(k); return; }
    if (f >= set.stages[n].last) { run(k, steps(k, n + 1, SLIDE - 1).concat(sliderRun(k))); return; }
    run(k, steps(k, n, SLIDE - 1).slice(f - set.stages[n].first).concat(sliderRun(k)));
  }
"""
ON_FRAMES = u"""  // on from the frame that shows through every step after it; from the very end, or with nothing shown yet, from step 0
  function playOn(k) {
    var set = DATA.set[k], last = set.stages.length - 1, f = shown.f, n;
    if (shown.k !== k || f < 0 || f >= set.stages[last].last) { playAll(k); return; }
    n = partOf(k, f);
    if (f >= set.stages[n].last) { run(k, steps(k, n + 1, last)); return; }
    run(k, steps(k, n, last).slice(f - set.stages[n].first));
  }
"""
TO_FRACTAL = u"""  // another fractal: the same step, as far into it; it plays on if the picture was playing, and rests if it rested
  function toFractal(k) {
    var set = DATA.set[k], was = shown.k !== null ? DATA.set[shown.k] : null, last = set.stages.length - 1, going = !!(seq && timer), n, off, list;
    if (!was || shown.f < 0) { playAll(k); return; }
%s    n = partOf(shown.k, shown.f);
    if (n > last) { playAll(k); return; }
    off = Math.min(Math.max(shown.f - was.stages[n].first, 0), set.stages[n].last - set.stages[n].first);
    list = steps(k, n, last).slice(off);
    if (going && list.length > 1) { run(k, list); } else { run(k, [{ f: set.stages[n].first + off, n: n, ms: 0 }]); }
  }
"""
KEEP_SWITCH = u"    if (shown.f === was.sw.on) { run(k, [{ f: set.sw.on, n: partOf(k, set.sw.on), ms: 0 }]); return; }\n"
ON_LIST = u"""  // on from the picture that shows: the rest of its step and the steps after it for the entry the list shows, then
  // the steps of each entry after that one; from the very end, or with nothing shown yet, one whole play
  function playOn(k) {
    var f = shown.f, st, out, p;
    if (shown.k !== k || f < 0) { playAll(k); return; }
    st = stageOf(k, at, pick);
    if (f < st.first || f > st.last) { playAll(k); return; }
    if (at === LAST && pick === ENTRIES - 1 && f >= st.last) { playAll(k); return; }
    out = f >= st.last ? steps(k, at + 1, LAST, pick) : steps(k, at, LAST, pick).slice(f - st.first);
    for (p = pick + 1; p < ENTRIES; p++) { out = out.concat(steps(k, FIXED, LAST, p)); }
    run(k, out);
  }
"""


def ported(n):
    """the script of slide n with the player put in"""
    if n in PLAIN:
        T = Text(n, read('cslide_script.js'))
        if n == 1:                         # slide 1 words three comments its own way
            mine = read('s1/page_script.js').split('\n'); plain = read('s2/page_script.js').split('\n')
            for i in (2, 11, 134): T.swap(plain[i] + '\n', mine[i] + '\n')
        return T.s
    T = Text(n, read('s%d/page_script.js' % n))
    if n == 9: return nine(T)
    engine(T, 'what' if n in (7, 8) else 'list')
    if n == 4:
        T.before(u"  function halt() {\n", PART_OF + u"\n")
        T.swap(u"    halt();\n    own = true; chosen = k; markFractal(k); mark(SLIDE);\n", u"    halt(); progress(); word();\n    own = true; chosen = k; markFractal(k); mark(SLIDE);\n")
        T.before(ON_STAGE, ON_4 + ON_PLAY)
    elif n == 6:
        T.swap(u"  function onFractal(k) { return function () { playAll(k); }; }\n", u"  function onFractal(k) { return function () { toFractal(k); }; }\n")
        T.before(ON_STAGE, ON_FRAMES + TO_FRACTAL % KEEP_SWITCH + ON_PLAY)
    elif n in (7, 8):                      # slide 8 calls the entry the list shows `pair`
        T.before(ON_STAGE, (ON_LIST if n == 7 else ON_LIST.replace(u'pick', u'pair')) + ON_PLAY)
    elif n == 11:
        T.before(u"  function halt() {\n", PART_OF + u"\n")
        T.swap(u"  function onFractal(k) { return function () { playAll(k); }; }\n", u"  function onFractal(k) { return function () { toFractal(k); }; }\n")
        T.before(ON_STAGE, ON_FRAMES + TO_FRACTAL % u"" + ON_PLAY)
    return T.s


def nine(T):
    """slide 9 plays its options one after the other and has no step buttons: Play goes on from the option that
    shows (from the last one it begins with the first) and pauses when pressed again"""
    T.after(u"  var list = doc.getElementById('option'), list2 = doc.getElementById('second');\n",
            u"  var playButton = doc.getElementById('play'), playWord = playButton ? playButton.textContent : '';\n")
    T.before(u"  function go() {\n",
             u"  // the play button says what a press on it does now\n"
             u"  function word() {\n"
             u"    if (!playButton) { return; }\n"
             u"    playButton.textContent = playing ? (playButton.getAttribute('data-pause') || 'Pause') : playWord;\n"
             u"    playButton.setAttribute('data-going', playing ? '1' : '0');\n"
             u"  }\n")
    T.swap(u"      if (option >= OPTIONS - 1) { playing = false; }\n", u"      if (option >= OPTIONS - 1) { playing = false; word(); }\n")
    T.swap(u"    var mine = ++command;\n    playing = false;\n    markFractal(chosen); markView(view); setLists();\n",
           u"    var mine = ++command;\n    playing = false; word();\n    markFractal(chosen); markView(view); setLists();\n")
    old = T.s[T.s.index(u"  // the options one after the other from the first"):T.s.index(u"  // a click on the picture while all the shapes show")]
    new = u"""  // the options one after the other, in the view that shows, each staying for its time: on from the option that
  // shows, and from the last option anew from the first. The first list moves along by itself, the second option
  // stays; it ends on the last option. Pressed while it plays, it stops at the option that shows. A press that
  // carries data-anew (the tool sets it when a slide that waited is shown) begins with the first option.
  function play() {
    var mine = ++command, was = playing, anew = !!(playButton && playButton.getAttribute('data-anew'));
    if (anew) { playButton.removeAttribute('data-anew'); }
    playing = false; word();
    markFractal(chosen);
    if (was && !anew) { return; }
    ensure(chosen).then(function () {
      if (mine !== command) { return; }
      if (anew || option >= OPTIONS - 1) { option = 0; }
      acc = 0; playing = OPTIONS > 1;
      put(); word();
      go();
    });
  }
"""
    T.swap(old, new)
    return T.s


def in_page(text, tool):
    """a script as a page holds it: without comments, and in a page of the built tool with its first fractal's line changed"""
    s = stripped(text)
    if tool: assert s.count(FIRST_OLD) == 1; s = s.replace(FIRST_OLD, FIRST_NEW)
    return s


def pairs(old, new, page_like):
    """the change from old to new as pairs of text (old, new), each old standing once in page_like"""
    a = old.split('\n'); b = new.split('\n'); out = []
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != 'equal']
    for tag, i1, i2, j1, j2 in ops:
        lo, hi, jlo, jhi = i1, i2, j1, j2
        while True:
            t = '\n'.join(a[lo:hi])
            if t and page_like.count(t) == 1: break
            if lo > 0 and (hi - i2 >= i1 - lo or hi >= len(a)): lo -= 1; jlo -= 1
            elif hi < len(a): hi += 1; jhi += 1
            else: raise SystemExit('no text of its own round a change')
        if out and lo < out[-1][1]:           # runs into the pair before: one pair for both
            plo, phi, pjlo, pjhi = out.pop(); lo, jlo = min(lo, plo), min(jlo, pjlo); hi, jhi = max(hi, phi), max(jhi, pjhi)
        out.append((lo, hi, jlo, jhi))
    got = [('\n'.join(a[lo:hi]), '\n'.join(b[jlo:jhi])) for lo, hi, jlo, jhi in out]
    t = old
    for o, n_ in got: assert t.count(o) == 1; t = t.replace(o, n_)
    assert t == new, 'the pairs do not give the new script'
    return got


if __name__ == '__main__':
    args = sys.argv[1:]
    new = {n: ported(n) for n in SLIDES}
    old = {n: read('s%d/page_script.js' % n) for n in SLIDES}
    for n in SLIDES:
        s = stripped(new[n])
        assert '//' not in s and '/*' not in s, n
    if '--write' in args:
        raise SystemExit('not yet: bring every try_page_harness.js up to date first (see the head of this file)')
    if '--edits' in args:
        res = {}
        for n in SLIDES:
            o, w = in_page(old[n], True), in_page(new[n], True)
            res[str(n)] = [{'old_text': a, 'new_text': b} for a, b in pairs(o, w, o)]
        with io.open(args[args.index('--edits') + 1], 'w', encoding='utf-8', newline='\n') as fh: json.dump(res, fh)
        for n in SLIDES: print('slide %2d: %d pairs, %d letters to find, %d to put' % (n, len(res[str(n)]), sum(len(e['old_text']) for e in res[str(n)]), sum(len(e['new_text']) for e in res[str(n)])))
        sys.exit(0)
    if '--pages' in args:
        files = []
        for p in args[args.index('--pages') + 1:]:
            if os.path.isdir(p):
                for d, _, fs in os.walk(p): files += [os.path.join(d, f) for f in sorted(fs) if f.endswith('.html')]
            else: files.append(p)
        done = 0
        for f in files:
            with io.open(f, encoding='utf-8', newline='') as fh: page = fh.read()
            hit = None
            for n in SLIDES:
                for tool in (True, False):
                    o = in_page(old[n], tool)
                    if hit is None and page.count(o) == 1: hit = (n, o, in_page(new[n], tool))
            if hit is None:
                print('%-60s %s' % (f, 'has the new player already' if any(in_page(new[n], t) in page for n in SLIDES for t in (True, False)) else 'holds none of the scripts: left as it is'))
                continue
            with io.open(f, 'w', encoding='utf-8', newline='') as fh: fh.write(page.replace(hit[1], hit[2]))
            done += 1; print('%-60s the script of slide %s: the new player is in' % (f, '1, 2, 3 and 5' if hit[0] in PLAIN else hit[0]))
        print('%d of %d pages changed' % (done, len(files)))
        sys.exit(0)
    for n in SLIDES:
        print('slide %2d: %4d lines become %4d' % (n, len(old[n].splitlines()), len(new[n].splitlines())))
    print('nothing is changed: --pages DIR changes built pages, --edits FILE writes the changes as pairs of text')
