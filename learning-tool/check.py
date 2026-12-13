# -*- coding: utf-8 -*-
# check.py : what build.py has made (site\): nothing that names a machine or a person, nothing that reaches outside,
# and what was changed against the frame page, in full.
#   python check.py        -> prints; the changed lines of index.html are written to site_diff.txt beside this file
#   python check.py --site DIR --link ADDRESS[,ADDRESS]   -> the tool in DIR beside this file (build.py --only ... --site DIR),
#                              which may name these places outside: the other tools' addresses (build.py --elsewhere)
import io, os, re, sys, json, difflib
import dense
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, 'slides'))
import alive
SITE = os.path.join(HERE, sys.argv[sys.argv.index('--site') + 1] if '--site' in sys.argv else 'site'); BASE = os.path.join(HERE, 'frame.html')
LINKS = [a.split('=', 1)[-1] for a in sys.argv[sys.argv.index('--link') + 1].split(',')] if '--link' in sys.argv else []     # the other tools' addresses, where the parts this tool does not hold stand
PRIV = ['users\\', 'users/', 'appdata', 'documents', 'c:\\', 'c:/', 'scratchpad', 'github', '/home/', '/tmp/', '/root/']
# and the names of this machine and of who works on it
PRIV += [v.lower() for v in (os.environ.get('USERNAME', ''), os.environ.get('USER', ''), os.environ.get('COMPUTERNAME', '')) if len(v) > 2]
# 'mandelbrot' is not among them: the slide that shows the Mandelbrot set names it
WORDS = ['lab', 'julia', 'mandelbulb', 'quaternion', 'douady', 'limacon', 'turn', 'turns', 'turned', 'trial',
         'derivative', 'multiplier', 'orbit']
# 'approach' is not among them any more: it is part C's own word, for "the manual approach" (copies of bulbs, rotated
# up to where we say they go) and for the three approaches to standing a bulb upright (the menu "Vertical bulbs")
found = 0
# a text without what is packed in it: the long runs of base64, and the runs of dense.py's tighter writing, which
# begin with a tilde right after the quote that opens them
def packed(text): return re.sub(r'[A-Za-z0-9+/=]{200,}', '', re.sub(r'(?<=")~' + dense.CLASS + r'{200,}(?=")', '', text))
base = io.open(BASE, encoding='utf-8').read()
HEAD = ('<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
        'html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}'
        'img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n')
base = HEAD + base + '\n</body></html>'          # the frame page as a whole document, as build.py writes it
new = io.open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
# 1. index.html: only what build.py adds may differ from the frame page
d = [l for l in difflib.unified_diff(base.split('\n'), new.split('\n'), lineterm='', n=0) if not l.startswith(('---', '+++', '@@'))]
io.open(os.path.join(HERE, os.path.basename(SITE) + '_diff.txt'), 'w', encoding='utf-8').write('\n'.join(d) + '\n')
minus = [l for l in d if l.startswith('-')]; plus = [l for l in d if l.startswith('+')]
print('index.html: %d lines taken out, %d put in (%s_diff.txt)' % (len(minus), len(plus), os.path.basename(SITE)))
for l in minus: print('   OUT:', l[:200])
added = '\n'.join(l[1:] for l in plus)
low = added.lower()
for w in PRIV:
    if w in low: print('   PRIVATE in what was added to index.html:', w); found += 1
for w in WORDS:
    for m in re.finditer(r'\b' + re.escape(w) + r'\b', low):
        ctx = added[max(0, m.start() - 40):m.end() + 30].replace('\n', ' ')
        if 'Squaring Lab Learning Tool' in ctx: continue                # the page's own title, as published
        print('   WORD in what was added to index.html: %s | %s' % (w, ctx)); found += 1
for m in re.findall(r'(?:src|href)\s*=\s*["\'](https?:[^"\']+)', added): print('   LINK OUT:', m); found += 1
# the parts that stand in the other tool: their addresses are that tool's own, with the part to open and nothing else
OUTS = sorted(set(re.findall(r'"at": "([^"]*)"', (re.findall(r'OUT = (\{.*?\}), PG = ', added) or [''])[0])))
for m in OUTS:
    if not any(re.match(re.escape(link) + r'#part-[a-z]$', m) for link in LINKS): print('   LEADS ELSEWHERE:', m); found += 1
if OUTS: print('   the parts that stand in another tool lead to: %s' % ', '.join(OUTS))
# the slides of a part this tool holds that stand in another tool (build.py --slides): the same, with the slide named too
SETS_SAID = json.loads((re.findall(r'var SETS = (\{.*?\}), OUT = ', added) or ['{}'])[0])
AWAYS = sorted(set(a for one in SETS_SAID.values() for a in (one.get('away') or {}).values() if a))
for m in AWAYS:
    if not any(re.match(re.escape(link) + r'#part-[a-z]-[0-9]+$', m) for link in LINKS): print('   LEADS ELSEWHERE:', m); found += 1
for key, one in sorted(SETS_SAID.items()):
    if one.get('away'):
        print('   part %s: the slides %s stand in another tool%s' % (one['letter'], ', '.join(sorted(one['away'], key=int)),
              ' (' + ', '.join(sorted(set(a.split('#')[0] for a in one['away'].values() if a))) + ')' if any(one['away'].values()) else ', it is not said where'))
        for n in one['away']:
            if os.path.exists(os.path.join(SITE, one['dir'], 'slide-%02d.html' % int(n))): print('   A SLIDE THAT STANDS ELSEWHERE IS HERE TOO: %s/slide-%02d.html' % (one['dir'], int(n))); found += 1
# how the build has the Python for a fractal of the reader's own: 'own' (the tool carries it), 'given' (the reader hands
# it over), or not at all. A place outside is named only in a build of the second kind, and then only the one place
# the reader downloads Pyodide's files from (and the page loads Pyodide's two programs from): pyrun_given.py's
MODE = (re.findall(r"var PYTHON = ('own'|'given'|false),", added) or ['?'])[0].strip("'")
PLACE = None
if MODE == 'given':
    sys.path.insert(0, HERE); import pyrun_given
    PLACE = pyrun_given.GIVEN['place']
    if not re.match(r'https://cdn\.jsdelivr\.net/pyodide/v[0-9.]+/full/$', PLACE): print('   PLACE: not Pyodide\'s public place:', PLACE); found += 1
for m in sorted(set(re.findall(r'https?://[^\s"\'<>)]+', added))):
    if m != PLACE and m not in OUTS and m not in AWAYS: print('   NAMES A PLACE OUTSIDE:', m); found += 1
print('   Python for a fractal of the reader\'s own: %s%s' % ({'own': 'the tool carries it', 'given': 'the reader hands it over', 'false': 'none'}.get(MODE, MODE),
                                                              '; the one place named: ' + PLACE if PLACE else ''))
print('   the note for searches: %d letters' % len(re.findall(r'claude:search" content="([^"]*)"', new)[0]))
# 2. every slide page (part A's in a\, part B's in b\, part C's in c\): its words (frames taken out), private words, links out, and
#    the added lines. A slide of part A carries the frame page's engine (slides\alive.py): where a page holds exactly that
#    engine it is taken out before the page is read, as the frame page's own lines are in index.html; any other
#    script in its place is read like the rest of the page
ENGINE = '<script id="live-engine">\n%s\n</script>\n' % alive.engine()
FILE_MOST = 32 * 1048576                 # no file of the tool may be bigger
ALL_MOST = 256 * 1048576                 # ... and all of them together no bigger than this, in the place the tool is published to
READS = 'window.fetch(name)'             # the one thing a slide page may read (slides/cslide_view.js): a file of shapes or of tiles beside it, by a name of letters, digits, dots and hyphens
TILES = re.compile(r't\d+\.json$')        # a part's list of the tiles of a fractal's finer solids (build.py, class Tiles): its pages name it, and it names its files of tiles


def gaps(text, where):
    """a shape's lists of tiles, in a page or in a file of shapes: a step that ends on finer solids of the pictures'
    grid and has a list of the finest grid's must have solids in it. (A list made before a step got its solids on the
    finest grid is empty there: the menu's last choice would then show that step no finer than High.) -> how many"""
    n = 0
    for m in re.finditer(r'"tiles"\s*:\s*(?=\{"from")', text):
        try: T = json.JSONDecoder().raw_decode(text, m.end())[0]
        except ValueError: continue
        g1, g4 = T.get('g1'), T.get('g4')
        if not isinstance(g1, dict) or not isinstance(g4, dict): continue
        for fr in sorted(g1, key=lambda x: int(x) if x.isdigit() else 0):
            if g1[fr] and not g4.get(fr):
                print('   NO FINEST SOLIDS for the step that ends on frame %s, in %s (%s): its list of the finest grid is empty' % (fr, where, T.get('from'))); n += 1
    return n

def tiles(folder, m, here):
    """the list of tiles m of a part: only numbers and the names of its own files of tiles; every tile's bytes lie in
    its file, no byte of a file belongs to two tiles or to none, and every tile unpacks to what its row says
    -> (how many faults, the files it names, how many solids it lists, how many tiles)"""
    import json, zlib, base64
    q = io.open(os.path.join(SITE, folder, m), encoding='utf-8').read(); stem = m[:-5]
    if not re.match(r'^\{"files":\[("%s[ab]-\d{3}\.txt",?)*\],"solids":\[[-\d\[\],.e]*\]\}$' % re.escape(stem), q): print('   NOT TILES: %s/%s' % (folder, m)); return 1, [], 0, 0
    J = json.loads(q); f = 0; data = {}; ends = {}; n = 0
    for name in J['files']:
        if name not in here: print('   A FILE OF TILES that is not there: %s/%s' % (folder, name)); f += 1; continue
        # (a file of tiles: its bytes as text, in base64 or written the tight way of dense.py, and nothing else)
        raw = io.open(os.path.join(SITE, folder, name), 'rb').read()
        try: data[name] = dense.read(raw) if raw[:1] == b'~' else base64.b64decode(raw, validate=True)
        except ValueError: print('   A FILE OF TILES that is neither base64 nor the tight writing: %s/%s' % (folder, name)); f += 1; continue
        ends[name] = []
    for solid in J['solids']:
        for r in solid:
            n += 1
            name = J['files'][r[0]] if 0 <= r[0] < len(J['files']) else None
            if name not in data or len(r) not in (17, 29): f += 1; continue
            if len(r) == 29:
                # (the boxes of the tile's two sides, each by itself: build.py, SIDED) each lies in the tile's own box, to a
                # step of its whole numbers; of a mirrored tile the row's box is the upper side's and the lower side is it turned over
                box = r[8:14]; e = 1e-4; up, low = r[17:23], r[23:29]
                inside = lambda b, o: all(b[i] <= b[i + 3] and b[i] >= o[i] - e and b[i + 3] <= o[i + 3] + e for i in range(3))
                if not (inside(up, box) and inside(low, [box[0], box[1], -box[5], box[3], box[4], -box[2]] if r[6] & 1 else box)):
                    print('   A TILE whose sides do not lie in its box: %s/%s at %d' % (folder, name, r[1])); f += 1
            nr, nc, nv, fl = r[2], r[3], r[5], r[6]; nq = (nr - 1) * (nc - 1)
            want = (nr * nc + 7) // 8 + (nq + 7) // 8 * (1 if fl & 2 else 2) + nq + 2 * nv * (3 if fl & 1 else 5 if fl & 4 else 6)
            try: got = len(zlib.decompress(data[name][r[1]:r[1] + r[16]]))
            except zlib.error: got = -1
            if got != want or not (0 < nr <= 256 and 0 < nc <= 256 and 0 < nv <= nr * nc): print('   A TILE that is not what its row says: %s/%s at %d' % (folder, name, r[1])); f += 1
            ends[name].append((r[1], r[1] + r[16]))
    for name, e in ends.items():
        e.sort(); at = 0
        for a, b in e:
            if a != at: break
            at = b
        if at != len(data[name]): print('   BYTES no tile owns in %s/%s (at %d of %d)' % (folder, name, at, len(data[name]))); f += 1
    return f, J['files'], len(J['solids']), n


for folder in ('a', 'b', 'c', 'd'):
    if not os.path.isdir(os.path.join(SITE, folder)): continue
    here = sorted(os.listdir(os.path.join(SITE, folder))); named = set(); lists = {}
    for name in here:
        p = os.path.join(SITE, folder, name)
        if os.path.getsize(p) > FILE_MOST: print('   TOO BIG: %s/%s, %d bytes' % (folder, name, os.path.getsize(p))); found += 1
        if not name.endswith('.html'): continue
        t = io.open(p, encoding='utf-8').read(); stem = name[:-5]; name = folder + '/' + name
        engine = t.count(ENGINE); f = 0
        if engine > 1 or ('id="live-engine"' in t and not engine): print('   ENGINE in', name, ': not the frame page\'s engine for part A, once'); f += 1
        seen = packed(t.replace(ENGINE, '')); low = seen.lower()
        for w in PRIV:
            if w in low: print('   PRIVATE in', name, ':', w); f += 1
        for w in WORDS:
            for m in re.finditer(r'\b' + re.escape(w) + r'\b', low):
                print('   WORD in %s: %s | %s' % (name, w, seen[max(0, m.start() - 40):m.end() + 30].replace('\n', ' '))); f += 1
        for m in re.findall(r'(?:src|href)\s*=\s*["\'](https?:[^"\']+)', seen): print('   LINK OUT in', name, ':', m); f += 1
        for m in re.findall(r'\b(?:fetch|XMLHttpRequest|WebSocket|sendBeacon|importScripts)\b', seen.replace(READS, '', 1)): print('   REACHES OUT in', name, ':', m); f += 1
        # a slide that is dealt out by the choices of its second menu (build.py --choices): where the other choices
        # stand is the other tool's own address, with the part, this slide and the choice named after it. A slide
        # page names no other place outside
        m2 = re.search(r'"away2":(\{[^{}]*\})', seen); aw = json.loads(m2.group(1)) if m2 else {}
        for c, a in sorted(aw.items()):
            if a and not any(re.match(re.escape(link) + r'#part-[a-z]-%d\.%d$' % (int(stem[-2:]), int(c)), a) for link in LINKS): print('   LEADS ELSEWHERE in', name, ':', a); f += 1
        if aw: print('   %s: of its second menu the choices %s stand in another tool%s' % (name, ', '.join(sorted(aw, key=int)),
                     ' (' + ', '.join(sorted(set(a.split('#')[0] for a in aw.values() if a))) + ')' if any(aw.values()) else ', it is not said where'))
        # the finest solids of an approach this tool does not hold (build.py --finest): the way to them is the address
        # of the tool that holds them, with the part, this slide, the approach, the fractal and the resolution after it
        AWAY4 = r'#part-[a-z]-%d(\.[0-9]+)?-w[1-3]-k[0-9]-r[0-9]$' % int(stem[-2:])
        a4 = sorted(set(re.findall(r'"away4":"([^"]*)"', seen)))
        for a in a4:
            if not any(re.match(re.escape(link) + AWAY4, a) for link in LINKS): print('   LEADS ELSEWHERE in', name, ':', a); f += 1
        if a4: print('   %s: the finest solids of %d of its shapes stand in another tool (%s)' % (name, len(a4), ', '.join(sorted(set(a.split('#')[0] for a in a4)))))
        for m in sorted(set(re.findall(r'https?://[^\s"\'<>)\\]+', seen))):
            if m not in aw.values() and m not in a4: print('   NAMES A PLACE OUTSIDE in', name, ':', m); f += 1
        # the files the page names: files of shapes of this page, beside it, and shapes; and the part's lists of tiles,
        # which a file of shapes may name as well
        froms = re.findall(r'"from"\s*:\s*"([^"]*)"', seen)
        f += gaps(seen, name)
        while froms:
            m = froms.pop(0); named.add(m)
            if TILES.match(m) and m in here:
                if m not in lists: lists[m] = tiles(folder, m, here); f += lists[m][0]; named.update(lists[m][1])
                continue
            if not re.match(re.escape(stem) + r'\.\d+w\d+\.json$', m) or m not in here: print('   NAMES A FILE in %s that is not its own, beside it: %s' % (name, m)); f += 1; continue
            q = packed(io.open(os.path.join(SITE, folder, m), encoding='utf-8').read())
            if not re.match(r'^\{"block":""(,"under":"\d+(w\d+)?")?(,"fine":\[(\{"block":""\},?)*\])?(,"tiles":\{"from":"t\d+\.json"(,"g[14]":\{("\d+":\[[\d,]*\],?)*\})*(,"away4":"[^"\\]*")?\})?\}$', q):
                print('   NOT SHAPES: %s/%s' % (folder, m)); f += 1
            else:
                froms += re.findall(r'"from":"(t\d+\.json)"', q)
                f += gaps(q, '%s/%s' % (folder, m))
                for a in re.findall(r'"away4":"([^"]*)"', q):
                    if not any(re.match(re.escape(link) + AWAY4, a) for link in LINKS): print('   LEADS ELSEWHERE in %s/%s: %s' % (folder, m, a)); f += 1
        print('%s %10d bytes; without the frames%s %6d letters; literal data: %d; helper lines: %d; found %d'
              % (name, os.path.getsize(p), ' and the engine' if engine else '', len(seen), t.count('data:image'), t.count('ltSlide'), f))
        found += f
    for name in here:
        if not name.endswith('.html') and name not in named: print('   A FILE no page names: %s/%s' % (folder, name)); found += 1
    if named: print('%s/ %d files of shapes and of tiles beside their pages, %.1f MB (the largest %.1f MB)' % (folder, len(named), sum(os.path.getsize(os.path.join(SITE, folder, n)) for n in named if n in here) / 1e6,
                                                                                                            max(os.path.getsize(os.path.join(SITE, folder, n)) for n in named if n in here) / 1e6))
    for m, (f, files, solids, n) in sorted(lists.items()):
        print('   %s/%s: %d solids in %d tiles, in %d files of %.1f MB' % (folder, m, solids, n, len(files), sum(os.path.getsize(os.path.join(SITE, folder, x)) for x in files if x in here) / 1e6))
# 3. the Python that works a slide out for a fractal of the reader's own (site\py\, laid out by pyrun.py), if the build has
#    it: only files of the kinds a page may load, each of them what its name says; nothing private in the slides'
#    programs or the worker; nothing in the worker that reaches beyond the page's own files, but for Pyodide's two
#    programs where the reader hands Python over. A build of that kind holds the slides' programs and the worker
#    only: nothing that is not this project's own
PY = os.path.join(SITE, 'py')
if os.path.isdir(PY):
    import json
    names = sorted(os.path.relpath(os.path.join(d, f), PY).replace(os.sep, '/') for d, _, fs in os.walk(PY) for f in fs); f = 0
    for n in names:
        kind = n.rsplit('.', 1)[-1]; q = os.path.join(PY, n)
        if kind not in ('mjs', 'wasm', 'json'): print('   KIND in py/%s: a page may not load it' % n); f += 1
        if kind == 'wasm' and io.open(q, 'rb').read(4) != b'\x00asm': print('   py/%s is not WebAssembly' % n); f += 1
        if kind == 'json':
            try: json.load(io.open(q, encoding='utf-8'))
            except ValueError: print('   py/%s is not JSON' % n); f += 1
    for n in ('worker.mjs', 'slides.json'):
        low = io.open(os.path.join(PY, n), encoding='utf-8').read().lower()
        for w in PRIV:
            if w in low: print('   PRIVATE in py/%s: %s' % (n, w)); f += 1
    worker = io.open(os.path.join(PY, 'worker.mjs'), encoding='utf-8').read()
    for m in re.findall(r'https?:[^\s\'"]+', worker): print('   LINK OUT in py/worker.mjs:', m); f += 1
    for m in re.findall(r'\b(?:XMLHttpRequest|WebSocket|sendBeacon|importScripts)\b', worker): print('   REACHES OUT in py/worker.mjs:', m); f += 1
    if 'fetch(BASE + name)' not in worker or worker.count('fetch(') != 1: print('   py/worker.mjs loads something other than its own files'); f += 1
    if sorted(re.findall(r'\bimport\(([^)]*)\)', worker)) != ["BASE + 'pyodide.mjs'", "g.at + 'pyodide.mjs'"] or re.search(r'^\s*import\s', worker, re.M):
        print('   py/worker.mjs loads a program other than Pyodide\'s'); f += 1
    if (MODE == 'given') != (names == ['slides.json', 'worker.mjs']):
        print('   py/ does not go with the build (%s): %s' % (MODE, ', '.join(names[:6]))); f += 1
    if MODE not in ('own', 'given'): print('   py/ is there, but the page does not use it'); f += 1
    print('py/ %d files, %.1f MB (the largest %.1f MB); found %d' % (len(names), sum(os.path.getsize(os.path.join(PY, n)) for n in names) / 1e6,
                                                                    max(os.path.getsize(os.path.join(PY, n)) for n in names) / 1e6, f))
    found += f
# 4. all of it together. (Where slides 1 and 11 of part B are stand-ins here, the published ones are bigger: OTHER, if given)
OTHER = int(sys.argv[sys.argv.index('--other') + 1]) if '--other' in sys.argv else 0     # so many bytes more than site/ holds, for files published from elsewhere
whole = sum(os.path.getsize(os.path.join(d, n)) for d, _, fs in os.walk(SITE) for n in fs) + OTHER
print('together %.1f MiB of the %d a published tool may hold%s' % (whole / 1048576.0, ALL_MOST // 1048576, ' (with %.1f MiB from elsewhere)' % (OTHER / 1048576.0) if OTHER else ''))
if whole > ALL_MOST: print('   TOO BIG together: %d bytes over' % (whole - ALL_MOST)); found += 1
print('found:', found)
