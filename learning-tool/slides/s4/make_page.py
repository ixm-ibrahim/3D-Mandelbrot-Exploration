# -*- coding: utf-8 -*-
"""make_page.py [frames folder] [--out folder] [--format webp|jpeg] [--quality q] [--budget 14] : <NAME>-slide.html

One file with everything inside it: the frames of the three fractals as WebP (or JPEG) in base64, the style and the
script. No link to anything outside, no font from outside, no storage.

The frames folder is frames\\ beside this file unless another is given (slide_common.py says where the timeline is looked for and
where the result goes). Without --quality the highest quality is taken that keeps the file under the budget
(megabytes, 14 unless given), found on every fourth frame first; the file is then checked: the words on it are the
fixed words and no others, nothing in it points outside, every frame inside it opens at the timeline's size, the
slider under the picture has one position for each frame of the slider's part.

The page's script is page_script.js beside this file (kept apart so that it can be read and tried on its own). It
goes into the page without its comments (slide_common.page_script), so the page's source holds no sentence but the
slide's own words.
"""
import os, sys, io, json, base64, html, re
from html.parser import HTMLParser
from PIL import Image
import slide_common as S

HERE = os.path.dirname(os.path.abspath(__file__))
QUALITIES = (90, 86, 82, 78, 74, 70, 66, 62, 58, 54, 50)
BUDGET_MB = 14.0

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
.slide { display: flex; align-items: center; gap: 12px; margin: 0 0 10px; }
.slide label { flex: none; font-weight: 600; }
.slide input { flex: 1 1 auto; min-width: 0; height: 44px; margin: 0; padding: 0; accent-color: #14694e; cursor: pointer; }
.slide input:focus-visible { outline: 3px solid #1d9e75; outline-offset: 2px; }
.lines { display: grid; margin: 0 0 12px; }
.lines p { grid-area: 1 / 1; margin: 0; font-size: 1.0625rem; visibility: hidden; }
.lines p.on { visibility: visible; }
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
<div class="slide">
<label for="height">@SLIDER_WORD@</label>
<input type="range" id="height" min="0" max="@SLIDER_TOP@" step="1" value="0" autocomplete="off">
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


class _Words(HTMLParser):
    """the text a reader can meet on the page: everything outside <script> and <style>"""
    def __init__(self):
        HTMLParser.__init__(self); self.skip = 0; self.words = []; self.links = []; self.inputs = []
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1
        if tag == 'input': self.inputs.append(dict(attrs))
        for a, v in attrs:
            if a in ('src', 'href', 'action', 'srcset', 'poster', 'data') and v is not None: self.links.append((tag, a, v[:40]))
            if a in ('alt', 'title', 'aria-label', 'placeholder') and v: self.words.append(v)
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1
    def handle_data(self, data):
        if not self.skip and data.strip(): self.words.append(data)


def expected_words():
    """every word a reader meets, in the page's order: the title, the heading, the line under it, the fractal buttons,
    the slider's word, the four lines, the four buttons of the parts, Play"""
    w = [S.HEADING, S.HEADING, S.UNDER] + [name for k, name, word in S.FRACTALS] + [S.SLIDER_WORD]
    for n in S.STAGES: w.append(S.STAGE_LINE[n])
    w += [S.STAGE_BUTTON[n] for n in S.STAGES] + [S.PLAY]
    return ' '.join(w)


def check(path, size, counts, mime, sliders):
    """what can be checked without a browser; gives a list of faults (empty when all holds).
    sliders: for each fractal the timeline's word on the slider (first, count, rest)"""
    faults = []
    with open(path, encoding='utf-8') as fh: text = fh.read()
    p = _Words(); p.feed(text)
    got = re.sub(r'\s+', ' ', ' '.join(s.strip() for s in p.words)).strip()
    if got != expected_words(): faults.append('the words on the page are not the fixed words: %r' % got[:700])
    top = set(s['count'] - 1 for s in sliders.values())
    want = {'type': 'range', 'id': 'height', 'min': '0', 'max': str(max(top)), 'step': '1', 'value': '0'}
    if len(top) != 1: faults.append('the fractals differ in the number of slider positions')
    if len(p.inputs) != 1 or any(p.inputs[0].get(a) != v for a, v in want.items()):
        faults.append('the slider under the picture is not one range input from 0 to %d that begins at 0: %r' % (max(top), p.inputs))
    if text.count('<label for="height">') != 1: faults.append('the slider has no word of its own beside it')
    if not (text.find('</canvas>') < text.find('id="height"') < text.find('id="lines"')): faults.append('the slider is not between the picture and the lines')
    for tag, a, v in p.links:
        if not v.startswith('data:image/'): faults.append('<%s %s> points outside: %s' % (tag, a, v))
    m = re.search(r'var SLIDE_DATA = (\{.*?\});\n</script>', text, re.S)
    if not m: faults.append('the frames were not found in the file'); return faults
    D = json.loads(m.group(1).replace('<\\/', '</')); rest = text[:m.start(1)] + text[m.end(1):]
    for bad in ('http:', 'https:', 'ftp:', 'file:', 'url(', '@import', '@font-face', 'localStorage', 'sessionStorage', 'indexedDB', 'document.cookie', 'fetch(',
                'XMLHttpRequest', 'WebSocket', 'sendBeacon', 'EventSource', 'importScripts', 'window.open', '<link', '<iframe', '<object', '<embed', 'eval('):
        if bad in rest: faults.append('found %r in the page outside the frames' % bad)
    if re.search(r'\blab\b', rest, re.I): faults.append('the word "lab" is in the page')
    bare = re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', rest)             # the first picture is written into the page itself
    if '<!--' in bare or '/*' in bare or '//' in bare: faults.append('a comment is in the page (its source holds a sentence that is not one of the fixed words)')
    if '\\' in bare: faults.append('a backslash is in the page outside the frames (a path of a machine?)')
    if S.page_script() not in rest: faults.append("the page's script is not page_script.js without its comments")
    if any(re.fullmatch(r'[A-Za-z0-9+/]+=*', b) is None for k in D['order'] for b in D['set'][k]['frames']): faults.append('something other than base64 among the frames')
    if D.get('still') != list(S.STILL): faults.append('the buttons that show one frame are %r in the file, %r expected' % (D.get('still'), list(S.STILL)))
    if abs(float(D.get('run_ms', 0)) - S.RUN_MS) > 1e-9: faults.append('the slider\'s own pace is %r ms a position in the file, %r expected' % (D.get('run_ms'), S.RUN_MS))
    for k in D['order']:
        fr = D['set'][k]['frames']
        if D['set'][k].get('slider') != sliders[k]: faults.append('fractal %s: the slider is %r in the file, %r in the timeline' % (k, D['set'][k].get('slider'), sliders[k]))
        if len(fr) != counts[k]: faults.append('fractal %s: %d frames in the file, %d in the timeline' % (k, len(fr), counts[k]))
        if [s['n'] for s in D['set'][k]['stages']] != list(S.STAGES) or len(D['set'][k]['hold']) != len(S.STAGES):
            faults.append('fractal %s: the parts or their holds are not the four expected' % k)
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
    ims = [[S.open_frame(p, size) for p in T['paths']] for T in TL]
    total = sum(len(a) for a in ims)

    def build(q):
        D = {'order': [str(T['k']) for T in TL], 'size': list(size), 'still': list(S.STILL), 'run_ms': S.RUN_MS, 'set': {}}
        for T, a in zip(TL, ims):
            D['set'][str(T['k'])] = {'mime': mime, 'fps': T['fps'], 'stages': T['stages'], 'hold': [T['hold'][n] for n in S.STAGES], 'slider': T['slider'],
                                     'frames': [base64.b64encode(encode(im, fmt, q)).decode('ascii') for im in a]}
        first = 'data:%s;base64,%s' % (mime, D['set'][D['order'][0]]['frames'][TL[0]['stages'][0]['last']])
        fb = '\n'.join('<button type="button" data-k="%d" aria-pressed="%s">%s</button>' % (k, 'true' if i == 0 else 'false', html.escape(name))
                       for i, (k, name, word) in enumerate(S.FRACTALS))
        ln = '\n'.join('<p data-n="%d"%s><b>%s</b>%s</p>' % (n, ' class="on"' if n == 0 else '', html.escape(S.line_parts(n)[0]), html.escape(S.line_parts(n)[1]))
                       for n in S.STAGES)
        sb = '\n'.join('<button type="button" data-n="%d" aria-pressed="%s">%s</button>' % (n, 'true' if n == 0 else 'false', html.escape(S.STAGE_BUTTON[n]))
                       for n in S.STAGES)
        sb += '\n<button type="button" id="play" class="play">%s</button>' % html.escape(S.PLAY)
        data = json.dumps(D, separators=(',', ':')).replace('</', '<\\/')
        page = PAGE
        for key, val in (('@HEADING@', html.escape(S.HEADING)), ('@UNDER@', html.escape(S.UNDER)), ('@FRACTAL_BUTTONS@', fb), ('@LINES@', ln),
                         ('@SLIDER_WORD@', html.escape(S.SLIDER_WORD)), ('@SLIDER_TOP@', str(TL[0]['slider']['count'] - 1)),
                         ('@STAGE_BUTTONS@', sb), ('@W@', str(size[0])), ('@H@', str(size[1])), ('@FIRST@', first), ('@SCRIPT@', script), ('@DATA@', data)):
            page = page.replace(key, val)
        return page

    if '--quality' in opts:
        tries = [int(opts['--quality'])]
    else:
        # the highest quality whose file should stay under the budget, judged on every fourth frame
        sample = [im for a in ims for im in a[::4]]; fixed = 40000; start = len(QUALITIES) - 1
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
    faults = check(path, size, {str(T['k']): len(T['paths']) for T in TL}, mime, {str(T['k']): T['slider'] for T in TL})
    print(S.NAME + '-slide.html  %.2f MB  %d frames of %d x %d as %s at quality %d  (%s)' % (
        S.mb(path), total, size[0], size[1], fmt.upper() if fmt == 'jpeg' else 'WebP', q_used,
        ', '.join('%s %d' % (name, len(T['paths'])) for (k, name, word), T in zip(S.FRACTALS, TL))), flush=True)
    if os.path.getsize(path) > budget: print('OVER the aim of %.1f MB' % (budget / 1048576.0), flush=True)
    if faults:
        print('FAULTS in the page:'); [print('  ' + f) for f in faults]; return 1
    print('checked: the fixed words and no others; nothing points outside; every frame inside opens at %d x %d; the slider has %d positions, one for each frame of its part'
          % (size[0], size[1], TL[0]['slider']['count']), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
