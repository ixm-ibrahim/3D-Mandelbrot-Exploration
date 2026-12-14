# -*- coding: utf-8 -*-
"""pyrun.py : the Python that works out a fractal of the reader's own INSIDE THE TOOL'S PAGE, laid out as files a page
may load.

The slides of parts B, C and D are worked out ahead by the programs in slides/ (numpy, scipy, PIL) for three fractals.
For a c of the reader's own the same programs run in the reader's browser, on Pyodide (Python made for the browser).
A page of the tool may only load its own files, and of those not every kind: no archive (.zip, .whl). So what Pyodide
needs is laid out here as files of kinds a page may load, each of them what its name says:

    site/py/pyodide.mjs, pyodide.asm.mjs, pyodide.asm.wasm, pyodide-lock.json     Pyodide itself, as it comes
    site/py/stdlib.json        Python's own library: {file: its text}, the programs of python_stdlib.zip
    site/py/site.json          {'text': {file: its text}, 'wasm': {file: 'm/<n>.wasm'}}: numpy, PIL and the parts of
                               scipy the slides use (SCIPY), without their tests; a compiled module of theirs IS a
                               WebAssembly file, and stands in m/ under that name
    site/py/m/<n>.wasm         the compiled modules
    site/py/slides.json        {file: its text}: the programs of slides/ that work a slide out (SLIDES)
    site/py/worker.mjs         the worker that starts Python from these and works a slide out when asked (pyrun_worker.js)

    python pyrun.py --from DIR         DIR holds Pyodide's own files and the three packages; writes site/py/
    python pyrun.py --from DIR --out D      ... into D

A build for a place where the tool may not carry Python (files that are not this project's own are not put there)
has site/py/slides.json and site/py/worker.mjs only. There the READER hands Python to the page, once: five files of
Pyodide's public place (HANDED), chosen in a box of the tool's page, checked there against their sizes and sha256 and
kept in the browser. Pyodide's two programs are loaded from that public place, which a page may load programs from;
whatever Pyodide then asks for is answered from the five files (pyrun_worker.js). What the page has to know for that
(the place, the five files with size and sha256, the lock entries of the three packages) stands in pyrun_given.py:

    python pyrun.py --given [--out D]  writes site/py/ with slides.json and worker.mjs only
    python pyrun.py --pins DIR         writes pyrun_given.py from DIR's files (once for a version of Pyodide)

Where DIR's files come from (version PYODIDE): pyodide.mjs, pyodide.asm.mjs, pyodide.asm.wasm, python_stdlib.zip and
pyodide-lock.json from the npm package pyodide (npm pack pyodide@<version>), the three packages from
https://cdn.jsdelivr.net/pyodide/v<version>/full/<file>. Each package is checked against the lock file's sha256.
"""
import os, sys, json, zipfile, hashlib, shutil, glob

HERE = os.path.dirname(os.path.abspath(__file__))
PYODIDE = '314.0.8'
CORE = ('pyodide.mjs', 'pyodide.asm.mjs', 'pyodide.asm.wasm', 'pyodide-lock.json')
PACKAGES = ('numpy', 'pillow', 'scipy')
# the parts of scipy the slides' programs load (scipy.ndimage and what it loads in turn); found by running every slide
# in a browser and listing what was loaded. scipy.libs/ holds the shared library scipy.linalg is built on.
SCIPY = ('scipy/__init__.py', 'scipy/__config__.py', 'scipy/_distributor_init.py', 'scipy/version.py', 'scipy/_cyutility',
         'scipy/_lib/', 'scipy/_external/', 'scipy/constants/', 'scipy/fft/', 'scipy/linalg/', 'scipy/ndimage/', 'scipy/sparse/',
         'scipy/spatial/', 'scipy/special/', 'scipy.libs/')
# the programs of slides/ that work a slide out: every program beside cslide.py, and each slide's own two
SLIDES = ('*.py', '[bcd][0-9wy]/frames.py', '[bcd][0-9wy]/slide_common.py', 'b10/frames.py', 'b10/slide_common.py', 's[0-9]*/*.py')
NOT_SLIDES = ('make_', 'try_', 'look_')
SITE = 'lib/python3.14/site-packages/'
# what the reader hands over where the tool may not carry Python: Pyodide's WebAssembly, Python's own library, the packages
HANDED = ('pyodide.asm.wasm', 'python_stdlib.zip')
PLACE = 'https://cdn.jsdelivr.net/pyodide/v%s/full/' % PYODIDE


def _wanted(pkg, name):
    """is the file `name` of package pkg one the page needs?"""
    if '/tests/' in name or '/test/' in name or '.dist-info/' in name: return False
    if not (name.endswith('.py') or name.endswith('.so')): return False
    if pkg == 'scipy': return any(name == p or (p.endswith('/') and name.startswith(p)) or (not p.endswith(('/', '.py')) and name.startswith(p + '.')) for p in SCIPY)
    return True


def _slides(out):
    """the slides' programs and the worker -> out; how many programs"""
    progs = {}; S = os.path.join(HERE, 'slides')
    for pat in SLIDES:
        for p in sorted(glob.glob(os.path.join(S, pat))):
            if os.path.basename(p).startswith(NOT_SLIDES): continue
            with open(p, encoding='utf-8') as fh: progs[os.path.relpath(p, S).replace(os.sep, '/')] = fh.read()
    with open(os.path.join(out, 'slides.json'), 'w', encoding='utf-8', newline='\n') as fh: json.dump(progs, fh, separators=(',', ':'), ensure_ascii=False)
    shutil.copyfile(os.path.join(HERE, 'pyrun_worker.js'), os.path.join(out, 'worker.mjs'))
    return len(progs)


def pins(src):
    """pyrun_given.py from the files in src: what the page checks the reader's five files against"""
    with open(os.path.join(src, 'pyodide-lock.json'), encoding='utf-8') as fh: lock = json.load(fh)
    rows = {p: lock['packages'][p] for p in PACKAGES}
    for p, row in rows.items():
        assert all(d in rows for d in row['depends']), (p, row['depends'])      # a package needs nothing beyond the three
    files = []
    for name in HANDED + tuple(rows[p]['file_name'] for p in PACKAGES):
        with open(os.path.join(src, name), 'rb') as fh: data = fh.read()
        files.append({'name': name, 'size': len(data), 'sha256': hashlib.sha256(data).hexdigest()})
    for p in PACKAGES:
        assert [f for f in files if f['name'] == rows[p]['file_name']][0]['sha256'] == rows[p]['sha256'], p
    G = {'version': PYODIDE, 'place': PLACE, 'files': files, 'packages': list(PACKAGES), 'lock': {'info': lock['info'], 'packages': rows}}
    with open(os.path.join(HERE, 'pyrun_given.py'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('# -*- coding: utf-8 -*-\n# pyrun_given.py : written by `python pyrun.py --pins DIR` from the files of Pyodide %s; not changed by hand.\n'
                 '# What the tool\'s page checks the five files against that a reader hands to it (see pyrun.py), and what Pyodide\n'
                 '# is told about the three packages among them (their entries of Pyodide\'s own lock file).\n' % PYODIDE)
        fh.write('GIVEN = ' + json.dumps(G, indent=1, sort_keys=True).replace(': true', ': True').replace(': false', ': False') + '\n')
    print('pyrun_given.py: %d files, %.1f MB together' % (len(files), sum(f['size'] for f in files) / 1048576.0))
    return 0


def main(argv):
    if '--pins' in argv: return pins(argv[argv.index('--pins') + 1])
    out = argv[argv.index('--out') + 1] if '--out' in argv else os.path.join(HERE, 'site', 'py')
    if '--given' in argv:
        os.makedirs(out, exist_ok=True)
        print('%s: the slides %d programs and the worker; Python is handed over by the reader' % (out, _slides(out)))
        return 0
    if '--from' not in argv: raise SystemExit(__doc__)
    src = argv[argv.index('--from') + 1]
    with open(os.path.join(src, 'pyodide-lock.json'), encoding='utf-8') as fh: lock = json.load(fh)
    os.makedirs(os.path.join(out, 'm'), exist_ok=True)
    for old in glob.glob(os.path.join(out, 'm', '*.wasm')): os.remove(old)
    for name in CORE: shutil.copyfile(os.path.join(src, name), os.path.join(out, name))
    # Python's own library
    std = {}
    with zipfile.ZipFile(os.path.join(src, 'python_stdlib.zip')) as z:
        for i in z.infolist():
            if i.is_dir(): continue
            std[i.filename] = z.read(i.filename).decode('utf-8')
    with open(os.path.join(out, 'stdlib.json'), 'w', encoding='utf-8', newline='\n') as fh: json.dump(std, fh, separators=(',', ':'), ensure_ascii=False)
    # the packages
    text = {}; wasm = {}; n = 0
    for pkg in PACKAGES:
        row = lock['packages'][pkg]; path = os.path.join(src, row['file_name'])
        with open(path, 'rb') as fh: got = hashlib.sha256(fh.read()).hexdigest()
        if got != row['sha256']: raise SystemExit('%s is not the file the lock file names (sha256)' % row['file_name'])
        with zipfile.ZipFile(path) as z:
            for i in z.infolist():
                if i.is_dir() or not _wanted(pkg, i.filename): continue
                data = z.read(i.filename)
                if i.filename.endswith('.so'):
                    if data[:4] != b'\x00asm': raise SystemExit('%s: a compiled module that is not WebAssembly' % i.filename)
                    name = 'm/%03d.wasm' % n; n += 1
                    with open(os.path.join(out, name), 'wb') as fh: fh.write(data)
                    wasm[i.filename] = name
                else: text[i.filename] = data.decode('utf-8')
    with open(os.path.join(out, 'site.json'), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump({'dir': SITE, 'text': text, 'wasm': wasm}, fh, separators=(',', ':'), ensure_ascii=False)
    progs = range(_slides(out))
    files = sorted(os.path.relpath(os.path.join(d, f), out).replace(os.sep, '/') for d, _, fs in os.walk(out) for f in fs)
    size = sum(os.path.getsize(os.path.join(out, f)) for f in files)
    print('%s: %d files, %.1f MB: Python\'s library %d programs, the packages %d programs and %d compiled modules, the slides %d programs' % (
        out, len(files), size / 1048576.0, len(std), len(text), len(wasm), len(progs)))
    big = max(files, key=lambda f: os.path.getsize(os.path.join(out, f)))
    print('the largest: %s, %.1f MB' % (big, os.path.getsize(os.path.join(out, big)) / 1048576.0))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
