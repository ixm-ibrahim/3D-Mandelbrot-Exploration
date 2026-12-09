# -*- coding: utf-8 -*-
"""make_page.py [frames folder] [--out folder] [--format webp|jpeg] [--quality q] [--budget 8] : <NAME>-slide.html

One file with everything inside it: the frames of the three fractals as WebP (or JPEG) in base64, the style and the
script. No link to anything outside, no font from outside, no storage.

The frames folder is frames\\ beside this file unless another is given (slide_common.py says where the set of a
fractal is looked for and where the result goes). Without --quality the highest quality is taken that keeps the
file under the budget (megabytes, 8 unless given), found on every fourth frame first; the file is then checked: the
words on it are the fixed words and no others, nothing in it points outside, every frame inside it opens at the
set's size, the two lists hold the twelve entries in their three groups and their order (the second list with the
entry for no second option first), between the picture and the lines.

On the page, from the top: the heading, the line under it, the fractal buttons, the picture, the first list with
its word, the second list with its word, the line of the option shown (and under it the line of the second option
where one is chosen), the view buttons with Play. Each option has one line for each fractal (it holds counted
numbers); what "From the side" and "From above" add to it lies inside it and shows in that view only. The line of
the view of all twelve shapes is one for every fractal. Every line is in the page once for the first list and once
for the second (all of them lie in one place, one of them shows).

The room under the picture: the lines of a list lie on one another in one place, which is as high as the highest of
them. So that this place is as high as the longest line of ALL views, whatever view shows, every line to which a
view adds something lies there once more as that view shows it, never seen (a "room"): a press on a view button
changes the line and moves nothing under it. While a second option is chosen the second line's place stays on the
page in every view (the page's script; in the view of all twelve it is empty).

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
BUDGET_MB = 8.0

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
.picture canvas.cells { cursor: pointer; }
.choose { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 12px; margin: 0 0 10px; }
.choose label { flex: none; font-weight: 600; }
.choose select { flex: 0 1 auto; min-width: 0; max-width: 100%; min-height: 44px; margin: 0; padding: 8px 12px; font: inherit; color: #1f2328; background: #ffffff; border: 1px solid #b9bec5; border-radius: 8px; cursor: pointer; }
.choose select:focus-visible { outline: 3px solid #1d9e75; outline-offset: 2px; }
.lines { display: grid; margin: 0 0 12px; }
.lines.off { display: none; }
.lines p, .lines .room { grid-area: 1 / 1; margin: 0; font-size: 1.0625rem; visibility: hidden; }
.lines p.on { visibility: visible; }
.lines span { display: none; }
.lines[data-view="1"] span[data-in="1"], .lines[data-view="2"] span[data-in="2"] { display: inline; }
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
<label for="option">@LIST_WORD@</label>
<select id="option" autocomplete="off">
@ENTRIES@
</select>
</div>
<div class="choose">
<label for="second">@SECOND_WORD@</label>
<select id="second" autocomplete="off">
<option value="">@NOTHING@</option>
@ENTRIES@
</select>
</div>
<div class="lines" id="lines" data-view="0">
@LINES@
</div>
<div class="lines off" id="lines2" data-view="0">
@LINES2@
</div>
<div class="row" id="views">
@VIEW_BUTTONS@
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
    """the lines of the options as they stand in the page, in the page's order: [(k, option number, the line, what
    "From the side" adds, what "From above" adds)]"""
    return [(T['k'], i, T['lines'][i], T['more'][i][1], T['more'][i][2]) for T in TL for i in range(len(S.OPTIONS))]


def line_html(k, i, text, side, above, on):
    a, b = S.line_parts(text)
    more = ''.join('<span data-in="%d">%s</span>' % (v, html.escape(m)) for v, m in ((1, side), (2, above)) if m)
    return '<p data-k="%d" data-o="%d"%s><b>%s</b>%s%s</p>' % (k, i, ' class="on"' if on else '', html.escape(a), html.escape(b), more)


def rooms(rows):
    """the lines to which a view adds something, as that view shows them: [(the line's first part, the rest with
    what the view adds)], in the page's order"""
    out = []
    for k, i, text, side, above in rows:
        a, b = S.line_parts(text); out += [(a, b + m) for m in (side, above) if m]
    return out


def rooms_html(rows):
    """each of those lines once more, never seen, in the lines' own place: the place is then as high as the longest
    line of all views"""
    return ['<div class="room" aria-hidden="true"><b>%s</b>%s</div>' % (html.escape(a), html.escape(b)) for a, b in rooms(rows)]


def entries_html():
    out = []; i = 0
    for words, n in S.GROUPS:
        out.append('<optgroup label="%s">' % html.escape(words, quote=True))
        for _ in range(n): out.append('<option value="%d">%s</option>' % (i, html.escape(S.ENTRIES[i]))); i += 1
        out.append('</optgroup>')
    return '\n'.join(out)


class _Words(HTMLParser):
    """the text a reader can meet on the page: everything outside <script> and <style>, and the words of the lists' groups"""
    def __init__(self):
        HTMLParser.__init__(self); self.skip = 0; self.words = []; self.links = []; self.selects = []; self.inputs = 0; self.last = None
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag in ('script', 'style'): self.skip += 1
        if tag == 'select': self.selects.append({'id': d.get('id'), 'attrs': d, 'items': []})
        if tag == 'optgroup' and self.selects: self.selects[-1]['items'].append(['group', d.get('label'), ''])
        if tag == 'option' and self.selects: self.selects[-1]['items'].append(['entry', d.get('value'), ''])
        if tag in ('input', 'textarea'): self.inputs += 1
        for a, v in attrs:
            if a in ('src', 'href', 'action', 'srcset', 'poster', 'data') and v is not None: self.links.append((tag, a, v[:40]))
            if a in ('alt', 'title', 'aria-label', 'placeholder', 'label') and v: self.words.append(v)
        self.last = tag
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1
        self.last = None
    def handle_data(self, data):
        if not self.skip and data.strip():
            self.words.append(data)
            if self.last == 'option' and self.selects: self.selects[-1]['items'][-1][2] += data


def list_words():
    """the words of one list in the page's order: each group's words, then its entries"""
    out = []; i = 0
    for words, n in S.GROUPS:
        out.append(words); out += S.ENTRIES[i:i + n]; i += n
    return out


def list_items():
    out = []; i = 0
    for words, n in S.GROUPS:
        out.append(('group', words, ''))
        for _ in range(n): out.append(('entry', str(i), S.ENTRIES[i])); i += 1
    return out


def expected_words(TL):
    """every word a reader meets, in the page's order: the title, the heading, the line under it, the fractal buttons,
    the first list's word and its groups and entries, the second list's word, its first entry and the same groups and
    entries, the lines (once for each list; the first list's with the line of all twelve; after each list's lines
    the lines of the room: those to which a view adds something, as that view shows them), the view buttons, Play"""
    w = [S.HEADING, S.HEADING, S.UNDER] + [name for k, name, word in S.FRACTALS] + [S.LIST_WORD] + list_words() + [S.SECOND_WORD, S.NOTHING] + list_words()
    opt = []
    for k, i, text, side, above in page_lines(TL):
        a, b = S.line_parts(text); opt += [a, b] + [m for m in (side, above) if m]
    room = [part for ab in rooms(page_lines(TL)) for part in ab]
    w += opt + list(S.line_parts(S.LINE_TWELVE)) + room + opt + room
    w += list(S.VIEW_BUTTON) + [S.PLAY]
    return re.sub(r'\s+', ' ', ' '.join(s.strip() for s in w)).strip()


def check(path, size, TL, mime):
    """what can be checked without a browser; gives a list of faults (empty when all holds)"""
    faults = []
    with open(path, encoding='utf-8') as fh: text = fh.read()
    p = _Words(); p.feed(text)
    got = re.sub(r'\s+', ' ', ' '.join(s.strip() for s in p.words)).strip()
    if got != expected_words(TL): faults.append('the words on the page are not the fixed words: %r' % got[:700])
    if [s['id'] for s in p.selects] != ['option', 'second'] or p.inputs: faults.append('the lists are not the two lists and nothing else to fill in: %r' % [s['id'] for s in p.selects])
    else:
        a = [(x[0], x[1], x[2].strip()) for x in p.selects[0]['items']]; b = [(x[0], x[1], x[2].strip()) for x in p.selects[1]['items']]
        if a != list_items(): faults.append('the first list does not hold the twelve entries in their three groups and their order, numbered from 0: %r' % a[:4])
        if b != [('entry', '', S.NOTHING)] + list_items(): faults.append('the second list does not hold the entry for no second option and then the same twelve: %r' % b[:4])
    if ' selected' in text[text.find('<select'):text.rfind('</select>')]: faults.append('an entry of a list is marked as chosen in the page (the first must show by itself)')
    if text.count('<label for="option">') != 1 or text.count('<label for="second">') != 1: faults.append('a list has no word of its own beside it')
    if not (text.find('</canvas>') < text.find('id="option"') < text.find('id="second"') < text.find('id="lines"') < text.find('id="lines2"') < text.find('id="views"')):
        faults.append('the order on the page is not: the picture, the two lists, the lines, the view buttons')
    for tag, a, v in p.links:
        if not v.startswith('data:image/'): faults.append('<%s %s> points outside: %s' % (tag, a, v))
    m = re.search(r'var SLIDE_DATA = (\{.*?\});\n</script>', text, re.S)
    if not m: faults.append('the frames were not found in the file'); return faults
    D = json.loads(m.group(1).replace('<\\/', '</')); rest = text[:m.start(1)] + text[m.end(1):]
    for bad in ('http:', 'https:', 'ftp:', 'file:', 'url(', '@import', '@font-face', 'localStorage', 'sessionStorage', 'indexedDB', 'document.cookie', 'fetch(',
                'XMLHttpRequest', 'WebSocket', 'sendBeacon', 'EventSource', 'importScripts', 'window.open', '<link', '<iframe', '<object', '<embed', 'eval('):
        if bad in rest: faults.append('found %r in the page outside the frames' % bad)
    if re.search(r'\blab\b', rest, re.I): faults.append('the word "lab" is in the page')
    for key in S.OPTIONS + S.VIEWS:                                                  # the shared scripts' keys are for scripts only
        if re.search(r'["\']%s["\']' % key, rest): faults.append('the key %r stands in the page as a name' % key)
    if re.search(r'\bturn', rest, re.I): faults.append('the word "turn" is in the page')
    bare = re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', rest)             # the first picture is written into the page itself
    if '<!--' in bare or '/*' in bare or '//' in bare: faults.append('a comment is in the page (its source holds a sentence that is not one of the fixed words)')
    if '\\' in bare: faults.append('a backslash is in the page outside the frames (a path of a machine?)')
    if S.page_script() not in rest: faults.append("the page's script is not page_script.js without its comments")
    if any(re.fullmatch(r'[A-Za-z0-9+/]+=*', b) is None for k in D['order'] for b in D['set'][k]['frames']): faults.append('something other than base64 among the frames')
    if D.get('stay') != S.STAY_MS or D.get('fade') != S.FADE_MS: faults.append('an option stays %r ms and a change takes %r ms in the file; %r and %r expected' % (D.get('stay'), D.get('fade'), S.STAY_MS, S.FADE_MS))
    if D.get('views') != len(S.VIEWS) or D.get('boxes') != TL[0]['boxes']: faults.append('the number of views or the boxes of the twelve cells in the file are not the set\'s')
    want = len(page_lines(TL))
    n1 = len(re.findall(r'<p data-k="\d" data-o="\d+"', text[text.find('id="lines"'):text.find('id="lines2"')]))
    n2 = len(re.findall(r'<p data-k="\d" data-o="\d+"', text[text.find('id="lines2"'):text.find('id="views"')]))
    if (n1, n2) != (want, want) or text.count('<p data-all="1"') != 1: faults.append('%d and %d lines of options in the page, %d expected in each place; and one line of all twelve' % (n1, n2, want))
    # the room: in each list's place, every line to which a view adds something lies once more as that view shows it
    want_room = rooms_html(page_lines(TL)); adds = sum(1 for r in page_lines(TL) for m in r[3:5] if m)
    r1 = re.findall(r'<div class="room"[^>]*>.*?</div>', text[text.find('id="lines"'):text.find('id="lines2"')], re.S)
    r2 = re.findall(r'<div class="room"[^>]*>.*?</div>', text[text.find('id="lines2"'):text.find('id="views"')], re.S)
    if r1 != want_room or r2 != want_room or len(want_room) != adds or text.count('class="room"') != 2 * adds:
        faults.append('the room under the picture: %d and %d lines as a view shows them, %d expected in each place (one for each line and view that adds to it)' % (len(r1), len(r2), adds))
    if '.lines p, .lines .room { grid-area: 1 / 1; margin: 0; font-size: 1.0625rem; visibility: hidden; }' not in text:
        faults.append('the lines and the lines of the room do not lie in one place, unseen, with the same letters')
    if text.count(' class="on"') != 1 or '<p data-k="%d" data-o="0" class="on">' % TL[0]['k'] not in text: faults.append('not exactly one line shows when the page opens: the first option\'s of the first fractal')
    for T in TL:
        k = str(T['k']); fr = D['set'][k]['frames']
        if len(fr) != len(T['paths']): faults.append('fractal %s: %d frames in the file, %d in the set' % (k, len(fr), len(T['paths'])))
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
    TL = [S.load_set(frames_dir, k) for k, name, word in S.FRACTALS]
    size = TL[0]['size']
    for T in TL:
        if T['size'] != size: raise SystemExit('the frames of the fractals differ in size: %s and %s' % (size, T['size']))
        if T['boxes'] != TL[0]['boxes']: raise SystemExit('the boxes of the twelve cells differ from fractal to fractal')
    ims = [[S.open_frame(p, size) for p in T['paths']] for T in TL]
    total = sum(len(a) for a in ims)

    def build(q):
        D = {'order': [str(T['k']) for T in TL], 'size': list(size), 'views': len(S.VIEWS), 'stay': S.STAY_MS, 'fade': S.FADE_MS, 'boxes': TL[0]['boxes'], 'set': {}}
        for T, a in zip(TL, ims):
            D['set'][str(T['k'])] = {'mime': mime, 'frames': [base64.b64encode(encode(im, fmt, q)).decode('ascii') for im in a]}
        first = 'data:%s;base64,%s' % (mime, D['set'][D['order'][0]]['frames'][S.frame_index(0, 0)])
        fb = '\n'.join('<button type="button" data-k="%d" aria-pressed="%s">%s</button>' % (k, 'true' if i == 0 else 'false', html.escape(name))
                       for i, (k, name, word) in enumerate(S.FRACTALS))
        rows = page_lines(TL); k0 = TL[0]['k']
        ln = [line_html(k, i, text, side, above, (k, i) == (k0, 0)) for k, i, text, side, above in rows]
        a, b = S.line_parts(S.LINE_TWELVE); ln.append('<p data-all="1"><b>%s</b>%s</p>' % (html.escape(a), html.escape(b)))
        ln2 = [line_html(k, i, text, side, above, False) for k, i, text, side, above in rows]
        ln += rooms_html(rows); ln2 += rooms_html(rows)
        vb = '\n'.join('<button type="button" data-v="%d" aria-pressed="%s">%s</button>' % (v, 'true' if v == 0 else 'false', html.escape(word))
                       for v, word in enumerate(S.VIEW_BUTTON))
        vb += '\n<button type="button" id="play" class="play">%s</button>' % html.escape(S.PLAY)
        data = json.dumps(D, separators=(',', ':')).replace('</', '<\\/')
        page = PAGE
        for key, val in (('@HEADING@', html.escape(S.HEADING)), ('@UNDER@', html.escape(S.UNDER)), ('@FRACTAL_BUTTONS@', fb), ('@LINES@', '\n'.join(ln)), ('@LINES2@', '\n'.join(ln2)),
                         ('@LIST_WORD@', html.escape(S.LIST_WORD)), ('@SECOND_WORD@', html.escape(S.SECOND_WORD)), ('@NOTHING@', html.escape(S.NOTHING)), ('@ENTRIES@', entries_html()),
                         ('@VIEW_BUTTONS@', vb), ('@W@', str(size[0])), ('@H@', str(size[1])), ('@FIRST@', first), ('@SCRIPT@', script), ('@DATA@', data)):
            page = page.replace(key, val)
        return page

    if '--quality' in opts:
        tries = [int(opts['--quality'])]
    else:
        # the highest quality whose file should stay under the budget, judged on every fourth frame
        sample = [im for a in ims for im in a[::4]]; fixed = 90000; start = len(QUALITIES) - 1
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
    rows = page_lines(TL)
    print('checked: the fixed words and no others (%d lines of options for each list, of them %d with an addition for the side view and %d for the view from above; one line of all twelve; '
          'for the room under the picture each of those %d lines with an addition once more as its view shows it, unseen); '
          'nothing points outside; every frame inside opens at %d x %d; the two lists hold the %d entries in their %d groups and their order'
          % (len(rows), sum(1 for r in rows if r[3]), sum(1 for r in rows if r[4]), len(rooms(rows)), size[0], size[1], len(S.ENTRIES), len(S.GROUPS)), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
