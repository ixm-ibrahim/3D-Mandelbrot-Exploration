# -*- coding: utf-8 -*-
"""make_page.py [frames folder] [--out folder] [--format webp|jpeg] [--quality q] [--budget 20] : <NAME>-slide.html

One file with everything inside it: the frames of the three fractals as WebP (or JPEG) in base64, the style and the
script. No link to anything outside, no font from outside, no storage.

The frames folder is frames\\ beside this file unless another is given (slide_common.py says where the timeline is
looked for and where the result goes). Without --quality the highest quality is taken that keeps the file under the
budget (megabytes, 20 unless given; the qualities tried go from 82 down to 72), found on every fourth frame first; the file is then checked: the words on it
are the fixed words and no others, nothing in it points outside, every frame inside it opens at the timeline's
size, the list under the picture is one list with the six entries in their order, between the picture and the
lines.

On the page, from the top: the heading, the line under it, the fractal buttons, the picture, the word of the list
with the list, the line of the step shown, the step buttons with Play. The line of step 0 is the same
for every entry of the list and every fractal; the lines of the steps 1 to 6 differ from entry to entry, and those
of the steps 2 to 6 hold counted numbers or sentences chosen by the count, so they differ from fractal to fractal
too: each of them is in the page once for each entry and fractal (all of them lie in one place, one of them shows).

On a screen up to 720 wide the list takes the whole width and is two rows high, and the entry it shows breaks into
rows (the entries are long; the rule that lets a list's shown entry break is `field-sizing: content`; a browser that
does not know it cuts an entry longer than the list's field, and shows it whole in the opened list).

The page's script is page_script.js beside this file (kept apart so that it can be read and tried on its own). It
goes into the page without its comments (slide_common.page_script), so the page's source holds no sentence but the
slide's own words.
"""
import os, sys, io, json, base64, html, re
from html.parser import HTMLParser
from PIL import Image
import slide_common as S

HERE = os.path.dirname(os.path.abspath(__file__))
QUALITIES = (82, 80, 78, 76, 74, 72)
BUDGET_MB = 20.0
BY_ENTRY = S.BY_PAIR                 # the steps whose line stands in the page once for each entry and fractal

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>@HEADING@</title>
<style>
:root { color-scheme: light; }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; background: #ffffff; color: #1f2328; font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 16px; line-height: 1.45; }
main { max-width: 994px; margin: 0 auto; padding: 16px 16px 22px; }
h1 { margin: 0 0 6px; font-size: 1.55rem; line-height: 1.25; font-weight: 700; }
.under { margin: 0 0 14px; color: #3a424b; }
.row { display: flex; flex-wrap: wrap; gap: 8px; }
button { font: inherit; min-height: 44px; margin: 0; padding: 8px 16px; border: 1px solid #b9bec5; border-radius: 8px; background: #ffffff; color: #1f2328; cursor: pointer; -webkit-tap-highlight-color: transparent; touch-action: manipulation; }
button[aria-pressed="true"] { background: #1f2328; border-color: #1f2328; color: #ffffff; }
button.play { background: #14694e; border-color: #14694e; color: #ffffff; font-weight: 600; }
@media (hover: hover) {
  button:hover { background: #f1f3f5; }
  button[aria-pressed="true"]:hover { background: #1f2328; }
  button.play:hover { background: #0f5540; }
}
button:active { transform: translateY(1px); }
button:focus-visible { outline: 3px solid #1d9e75; outline-offset: 2px; }
.picture { position: relative; max-width: 962px; margin: 12px 0 10px; border: 1px solid #e2e4e7; border-radius: 10px; overflow: hidden; background: #ffffff; line-height: 0; }
.picture img { display: block; width: 100%; height: auto; }
.picture canvas { position: absolute; left: 0; top: 0; width: 100%; height: 100%; }
.choose { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 12px; margin: 0 0 10px; }
.choose label { flex: none; font-weight: 600; }
.choose select { flex: 0 1 auto; min-width: 0; max-width: 100%; min-height: 44px; margin: 0; padding: 8px 12px; font: inherit; color: #1f2328; background: #ffffff; border: 1px solid #b9bec5; border-radius: 8px; cursor: pointer; }
.choose select:focus-visible { outline: 3px solid #1d9e75; outline-offset: 2px; }
.lines { display: grid; margin: 0 0 12px; }
.lines p { grid-area: 1 / 1; margin: 0; font-size: 1.0625rem; visibility: hidden; }
.lines p.on { visibility: visible; }
@media (max-width: 720px) {
  .choose select { flex: 1 1 100%; width: 100%; height: auto; min-height: 66px; white-space: normal; field-sizing: content; }
}
@media (max-width: 480px) {
  main { padding: 12px 12px 18px; }
  h1 { font-size: 1.3rem; }
  button { padding: 8px 12px; }
}
</style>
</head>
<body>
<main>
<h1>@HEADING@</h1>
<p class="under">@UNDER@</p>
<div class="row" id="fractals">
@FRACTAL_BUTTONS@
</div>
<div class="picture">
<img src="@FIRST@" width="@W@" height="@H@" alt="">
<canvas id="pic" width="@W@" height="@H@" role="img" aria-labelledby="lines"></canvas>
</div>
<div class="choose">
<label for="pair">@LIST_WORD@</label>
<select id="pair" autocomplete="off">
@ENTRIES@
</select>
</div>
<div class="lines" id="lines">
@LINES@
</div>
<div class="row" id="stages">
@STAGE_BUTTONS@
</div>
</main>
<script>
var SLIDE_DATA = @DATA@;
</script>
<script>
@SCRIPT@
</script>
</body>
</html>
"""


def encode(im, fmt, q):
    buf = io.BytesIO()
    if fmt == 'webp': im.save(buf, 'WEBP', quality=int(q), method=6)
    else: im.save(buf, 'JPEG', quality=int(q), optimize=True)
    return buf.getvalue()


def page_lines(TL):
    """the lines as they stand in the page, in the page's order: [(step, entry number or None, k or None, text)]"""
    out = []
    for n in S.STAGES:
        if n not in BY_ENTRY: out.append((n, None, None, TL[0]['lines'][n][0])); continue
        for T in TL:
            for p in range(len(S.PAIRS)): out.append((n, p, T['k'], T['lines'][n][p]))
    return out


class _Words(HTMLParser):
    """the text a reader can meet on the page: everything outside <script> and <style>"""
    def __init__(self):
        HTMLParser.__init__(self); self.skip = 0; self.words = []; self.links = []; self.selects = []; self.options = []; self.inputs = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1
        if tag == 'select': self.selects.append(dict(attrs))
        if tag == 'option': self.options.append([dict(attrs).get('value'), ''])
        if tag in ('input', 'textarea'): self.inputs += 1
        for a, v in attrs:
            if a in ('src', 'href', 'action', 'srcset', 'poster', 'data') and v is not None: self.links.append((tag, a, v[:40]))
            if a in ('alt', 'title', 'aria-label', 'placeholder') and v: self.words.append(v)
        self.last = tag
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1
        self.last = None
    def handle_data(self, data):
        if not self.skip and data.strip():
            self.words.append(data)
            if getattr(self, 'last', None) == 'option': self.options[-1][1] += data


def expected_words(TL):
    """every word a reader meets, in the page's order: the title, the heading, the line under it, the fractal buttons,
    the word of the list, its entries, the lines, the step buttons, Play"""
    w = [S.HEADING, S.HEADING, S.UNDER] + [name for k, name, word in S.FRACTALS] + [S.LIST_WORD] + list(S.ENTRIES)
    w += [text for n, p, k, text in page_lines(TL)]
    w += [S.STAGE_BUTTON[n] for n in S.STAGES] + [S.PLAY]
    return ' '.join(w)


def check(path, size, TL, mime):
    """what can be checked without a browser; gives a list of faults (empty when all holds)"""
    faults = []
    with open(path, encoding='utf-8') as fh: text = fh.read()
    p = _Words(); p.feed(text)
    got = re.sub(r'\s+', ' ', ' '.join(s.strip() for s in p.words)).strip()
    if got != expected_words(TL): faults.append('the words on the page are not the fixed words: %r' % got[:700])
    if len(p.selects) != 1 or p.selects[0].get('id') != 'pair' or p.inputs:
        faults.append('the list under the picture is not one list and nothing else to fill in: %r' % p.selects)
    if [(v, t.strip()) for v, t in p.options] != [(str(i), e) for i, e in enumerate(S.ENTRIES)]:
        faults.append('the entries of the list are not the six entries in their order, numbered from 0: %r' % p.options)
    if 'selected' in text[text.find('<select'):text.find('</select>')]: faults.append('an entry of the list is marked as chosen in the page (the first must show by itself)')
    if text.count('<label for="pair">') != 1: faults.append('the list has no word of its own beside it')
    if not (text.find('</canvas>') < text.find('id="pair"') < text.find('id="lines"')): faults.append('the list is not between the picture and the lines')
    for tag, a, v in p.links:
        if not v.startswith('data:image/'): faults.append('<%s %s> points outside: %s' % (tag, a, v))
    m = re.search(r'var SLIDE_DATA = (\{.*?\});\n</script>', text, re.S)
    if not m: faults.append('the frames were not found in the file'); return faults
    D = json.loads(m.group(1).replace('<\\/', '</')); rest = text[:m.start(1)] + text[m.end(1):]
    for bad in ('http:', 'https:', 'ftp:', 'file:', 'url(', '@import', '@font-face', 'localStorage', 'sessionStorage', 'indexedDB', 'document.cookie', 'fetch(',
                'XMLHttpRequest', 'WebSocket', 'sendBeacon', 'EventSource', 'importScripts', 'window.open', '<link', '<iframe', '<object', '<embed', 'eval('):
        if bad in rest: faults.append('found %r in the page outside the frames' % bad)
    if re.search(r'\blab\b', rest, re.I): faults.append('the word "lab" is in the page')
    for key in tuple(S.PAIRS) + ('top', 'peak', 'far', 'side', 'near'):               # the rules' keys are for scripts only
        if re.search(r'["\']%s["\']' % key, rest): faults.append('the key %r stands in the page as a name' % key)
    if re.search(r'\bturn', rest, re.I): faults.append('the word "turn" is in the page')
    bare = re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', rest)             # the first picture is written into the page itself
    if '<!--' in bare or '/*' in bare or '//' in bare: faults.append('a comment is in the page (its source holds a sentence that is not one of the fixed words)')
    if '\\' in bare: faults.append('a backslash is in the page outside the frames (a path of a machine?)')
    if S.page_script() not in rest: faults.append("the page's script is not page_script.js without its comments")
    if any(re.fullmatch(r'[A-Za-z0-9+/]+=*', b) is None for k in D['order'] for b in D['set'][k]['frames']): faults.append('something other than base64 among the frames')
    if D.get('hold') != [S.HOLD_MS[n] for n in S.STAGES]: faults.append('the stays of the steps\' last frames are %r in the file, %r expected' % (D.get('hold'), [S.HOLD_MS[n] for n in S.STAGES]))
    if D.get('slow_ms') != S.SLOW_MS: faults.append('a hop stays %r ms in the file, %r expected' % (D.get('slow_ms'), S.SLOW_MS))
    nl = len(re.findall(r'<p data-n="\d"', text)); want = len(page_lines(TL))
    if nl != want: faults.append('%d lines in the page, %d expected' % (nl, want))
    for T in TL:
        k = str(T['k']); set_ = D['set'][k]; fr = set_['frames']
        if len(fr) != len(T['paths']): faults.append('fractal %s: %d frames in the file, %d in the timeline' % (k, len(fr), len(T['paths'])))
        if set_.get('stages') != T['stages'] or set_.get('pairs') != [q['stages'] for q in T['pairs']] or set_.get('slow') != T['slow']['frames']:
            faults.append('fractal %s: the steps or the slow frames in the file are not the timeline\'s' % k)
        for i, b in enumerate(fr):
            try:
                im = Image.open(io.BytesIO(base64.b64decode(b))); im.load()
                if im.size != tuple(size): faults.append('fractal %s frame %d is %s' % (k, i, im.size))
                if Image.MIME.get(im.format) != mime: faults.append('fractal %s frame %d is %s' % (k, i, im.format))
            except Exception as e:
                faults.append('fractal %s frame %d does not open: %s' % (k, i, e))
    return faults


def main(argv):
    frames_dir, out_dir, flags, opts = S.parse_args(argv, valued=('--out', '--format', '--quality', '--budget'), known=())
    fmt = opts.get('--format', 'webp').lower()
    if fmt == 'jpg': fmt = 'jpeg'
    if fmt not in ('webp', 'jpeg'): raise SystemExit('--format is webp or jpeg')
    if fmt == 'webp':
        from PIL import features
        if not features.check('webp'): print('this PIL writes no WebP: JPEG is used', flush=True); fmt = 'jpeg'
    mime = 'image/' + fmt; budget = float(opts.get('--budget', BUDGET_MB)) * 1024 * 1024
    script = S.page_script()
    TL = [S.load_timeline(frames_dir, k) for k, name, word in S.FRACTALS]
    size = TL[0]['size']
    for T in TL:
        if T['size'] != size: raise SystemExit('the frames of the fractals differ in size: %s and %s' % (size, T['size']))
        if T['hold'] != TL[0]['hold'] or T['slow']['ms'] != TL[0]['slow']['ms']: raise SystemExit('the fractals differ in the stays of their frames')
    ims = [[S.open_frame(p, size) for p in T['paths']] for T in TL]
    total = sum(len(a) for a in ims)

    def build(q):
        D = {'order': [str(T['k']) for T in TL], 'size': list(size), 'hold': [TL[0]['hold'][n] for n in S.STAGES], 'slow_ms': TL[0]['slow']['ms'], 'set': {}}
        for T, a in zip(TL, ims):
            D['set'][str(T['k'])] = {'mime': mime, 'fps': T['fps'], 'stages': T['stages'], 'pairs': [q_['stages'] for q_ in T['pairs']], 'slow': T['slow']['frames'],
                                     'frames': [base64.b64encode(encode(im, fmt, q)).decode('ascii') for im in a]}
        first = 'data:%s;base64,%s' % (mime, D['set'][D['order'][0]]['frames'][TL[0]['stages'][0]['last']])
        fb = '\n'.join('<button type="button" data-k="%d" aria-pressed="%s">%s</button>' % (k, 'true' if i == 0 else 'false', html.escape(name))
                       for i, (k, name, word) in enumerate(S.FRACTALS))
        en = '\n'.join('<option value="%d">%s</option>' % (i, html.escape(e)) for i, e in enumerate(S.ENTRIES))
        ln = []
        for n, p, k, text in page_lines(TL):
            a, b = S.line_parts(text)
            ln.append('<p data-n="%d"%s%s><b>%s</b>%s</p>' % (n, '' if p is None else ' data-p="%d" data-k="%d"' % (p, k), ' class="on"' if n == 0 else '', html.escape(a), html.escape(b)))
        sb = '\n'.join('<button type="button" data-n="%d" aria-pressed="%s">%s</button>' % (n, 'true' if n == 0 else 'false', html.escape(S.STAGE_BUTTON[n]))
                       for n in S.STAGES)
        sb += '\n<button type="button" id="play" class="play">%s</button>' % html.escape(S.PLAY)
        data = json.dumps(D, separators=(',', ':')).replace('</', '<\\/')
        page = PAGE
        for key, val in (('@HEADING@', html.escape(S.HEADING)), ('@UNDER@', html.escape(S.UNDER)), ('@FRACTAL_BUTTONS@', fb), ('@LINES@', '\n'.join(ln)),
                         ('@LIST_WORD@', html.escape(S.LIST_WORD)), ('@ENTRIES@', en),
                         ('@STAGE_BUTTONS@', sb), ('@W@', str(size[0])), ('@H@', str(size[1])), ('@FIRST@', first), ('@SCRIPT@', script), ('@DATA@', data)):
            page = page.replace(key, val)
        return page

    if '--quality' in opts:
        tries = [int(opts['--quality'])]
    else:
        # the highest quality whose file should stay under the budget, judged on every fourth frame
        sample = [im for a in ims for im in a[::4]]; fixed = 60000; start = len(QUALITIES) - 1
        for j, q in enumerate(QUALITIES):
            est = sum(len(encode(im, fmt, q)) for im in sample) * (total / float(len(sample))) * 4 / 3.0 + fixed
            print('quality %d: about %.2f MB' % (q, est / 1048576.0), flush=True)
            if est <= 0.96 * budget: start = j; break
        tries = list(QUALITIES[start:])
    path = os.path.join(out_dir, S.NAME + '-slide.html'); q_used = None
    for q in tries:
        page = build(q); raw = page.encode('utf-8'); q_used = q
        if len(raw) <= budget or q == tries[-1]: break
        print('quality %d gives %.2f MB: over the budget, the next lower is tried' % (q, len(raw) / 1048576.0), flush=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as fh: fh.write(page)
    faults = check(path, size, TL, mime)
    print(S.NAME + '-slide.html  %.2f MB  %d frames of %d x %d as %s at quality %d  (%s)' % (
        S.mb(path), total, size[0], size[1], fmt.upper() if fmt == 'jpeg' else 'WebP', q_used,
        ', '.join('%s %d' % (name, len(T['paths'])) for (k, name, word), T in zip(S.FRACTALS, TL))), flush=True)
    if q_used != QUALITIES[0]: print('the frames are at quality %d, not %d: at %d the page is over the aim' % (q_used, QUALITIES[0], QUALITIES[0]), flush=True)
    if os.path.getsize(path) > budget: print('OVER the aim of %.1f MB' % (budget / 1048576.0), flush=True)
    if faults:
        print('FAULTS in the page:'); [print('  ' + f) for f in faults]; return 1
    print('checked: the fixed words and no others (%d lines, of them %d that stand once for each entry and fractal); nothing points outside; every frame inside opens at %d x %d; the list has the %d entries in their order'
          % (len(page_lines(TL)), sum(1 for n, p, k, t in page_lines(TL) if p is not None), size[0], size[1], len(S.ENTRIES)), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
