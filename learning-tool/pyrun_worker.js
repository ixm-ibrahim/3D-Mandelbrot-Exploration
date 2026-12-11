// pyrun_worker.js : the worker that works out a slide for a fractal of the reader's own (site/py/worker.mjs; see pyrun.py).
// It starts Python (Pyodide) and runs the slides' own programs. One worker holds ONE c: the programs keep what they
// have worked out for a fractal, so the tool makes a new worker when the reader changes c.
// Python comes in one of two ways, as the tool's page says in its first message:
//   { start: {} }           from the files beside this one (a build that carries Python: pyrun.py --from DIR)
//   { start: { at, files: { name: bytes }, lib, lock, packages } }
//                           from files the reader handed to the page (a build that may not carry Python): Pyodide's two
//                           programs are loaded from at (a place a page may load programs from), and whatever Pyodide
//                           then asks for there (its WebAssembly, Python's own library, the packages named in lock)
//                           is answered from files. Nothing else is asked of a place that is not the page's own.
//                           files holds each file whole (an ArrayBuffer; a Blob is read here first). lib names the
//                           one that is Python's own library: it is also put in place here, because Pyodide says
//                           nothing when it cannot read it and then stops with "exit(1)".
//
//   in:   { make: { id, slide, x, y, way } }     slide: the slide's folder (c1, cw, b2 ...)
//         { make: { id, zoom: 1, slide, k, frame, way, views, x, y } }      the part of a frame's solids that a 3D
//                                                view looks at, from a finer grid (slides/zoom.py); k: the fractal
//   out:  { say: text }                          a line of progress
//         { made: id, data: {...} }              what the slide's page needs for the fractal (custom_page.make's answer),
//                                                or the part's tiles (zoom.work's answer)
//         { failed: id, why: text }              it cannot be worked out, and why
//         { ready: 1 } / { broken: why }         Python has started / could not start
const BASE = new URL('./', import.meta.url).href;
const say = t => postMessage({ say: String(t) });
let py = null, waiting = [], busy = false;
// what Python and Pyodide said last while Python started: if it cannot start, its own reason is among these lines
let heard = [];
const hear = t => { t = String(t); if (t.trim()) { heard.push(t.trim()); if (heard.length > 20) heard.shift(); } say(t); };
function reason(x) {
  const m = String(x && x.message || x), own = heard.filter(t => /error|cannot|could not|failed|not found/i.test(t) && t.indexOf('Python is loading') < 0);
  const more = (own.length ? own : heard.filter(t => t !== 'Python is loading')).slice(-3).join(' / ');
  return (m + (more && more.indexOf(m) < 0 ? ': ' + more : '')).slice(0, 400);
}

// a zip of files that are stored as they are (Python reads its own library from one)
const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
function crc32(b) { let c = 0xFFFFFFFF; for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }
function stored(files) {
  const enc = new TextEncoder(), parts = [], central = []; let at = 0;
  for (const name of Object.keys(files)) {
    const nm = enc.encode(name), data = enc.encode(files[name]), crc = crc32(data);
    const head = new DataView(new ArrayBuffer(30));
    head.setUint32(0, 0x04034b50, true); head.setUint16(4, 20, true); head.setUint16(6, 0x0800, true); head.setUint16(8, 0, true);
    head.setUint16(10, 0, true); head.setUint16(12, 0x21, true); head.setUint32(14, crc, true); head.setUint32(18, data.length, true);
    head.setUint32(22, data.length, true); head.setUint16(26, nm.length, true); head.setUint16(28, 0, true);
    const cd = new DataView(new ArrayBuffer(46));
    cd.setUint32(0, 0x02014b50, true); cd.setUint16(4, 20, true); cd.setUint16(6, 20, true); cd.setUint16(8, 0x0800, true); cd.setUint16(10, 0, true);
    cd.setUint16(12, 0, true); cd.setUint16(14, 0x21, true); cd.setUint32(16, crc, true); cd.setUint32(20, data.length, true); cd.setUint32(24, data.length, true);
    cd.setUint16(28, nm.length, true); cd.setUint32(42, at, true);
    parts.push(new Uint8Array(head.buffer), nm, data); central.push(new Uint8Array(cd.buffer), nm); at += 30 + nm.length + data.length;
  }
  let size = 0; for (const c of central) size += c.length;
  const end = new DataView(new ArrayBuffer(22)), n = central.length / 2;
  end.setUint32(0, 0x06054b50, true); end.setUint16(8, n, true); end.setUint16(10, n, true); end.setUint32(12, size, true); end.setUint32(16, at, true);
  return new Blob([...parts, ...central, new Uint8Array(end.buffer)]);
}

async function own(name, kind) {
  const r = await fetch(BASE + name);
  if (!r.ok) throw new Error(name + ' did not load (' + r.status + ')');
  return kind === 'bytes' ? new Uint8Array(await r.arrayBuffer()) : r.json();
}
function put(FS, path, data) {
  const dir = path.slice(0, path.lastIndexOf('/'));
  if (dir) FS.mkdirTree(dir);
  FS.writeFile(path, data);
}

// Python from the files beside this one
async function beside() {
  const { loadPyodide } = await import(BASE + 'pyodide.mjs');
  const [std, site] = await Promise.all([own('stdlib.json'), own('site.json')]);
  const lib = URL.createObjectURL(stored(std));
  py = await loadPyodide({ indexURL: BASE, stdLibURL: lib, stdout: hear, stderr: hear });
  URL.revokeObjectURL(lib);
  const FS = py.FS, dir = '/' + site.dir;
  for (const name of Object.keys(site.text)) put(FS, dir + name, site.text[name]);
  const names = Object.keys(site.wasm);
  const got = await Promise.all(names.map(n => own(site.wasm[n], 'bytes')));
  names.forEach((n, i) => put(FS, dir + n, got[i]));
}
// Python from the files the reader handed over: what Pyodide asks for under g.at is answered from them
async function handed(g) {
  const ask = self.fetch.bind(self), F = {}, lib = g.lib || 'python_stdlib.zip';
  // every file whole, before anything is started: one that cannot be read is named
  for (const name of Object.keys(g.files)) {
    const f = g.files[name];
    try { F[name] = f instanceof ArrayBuffer ? new Uint8Array(f) : ArrayBuffer.isView(f) ? f : new Uint8Array(await f.arrayBuffer()); }
    catch (e) { throw new Error('the file ' + name + ' could not be read (' + String(e && (e.name || e.message) || e) + '): hand the five files to this page again'); }
    if (!F[name].length) throw new Error('the file ' + name + ' is empty: hand the five files to this page again');
  }
  if (!F[lib]) throw new Error('the file ' + lib + ' is not among the files handed over');
  self.fetch = (what, how) => {
    const url = String(what && what.url ? what.url : what), name = url.indexOf(g.at) === 0 ? url.slice(g.at.length).split('?')[0] : '';
    if (name && F[name]) return Promise.resolve(new Response(F[name], { status: 200, headers: { 'Content-Type': name.slice(-5) === '.wasm' ? 'application/wasm' : 'application/octet-stream' } }));
    if (url.indexOf(BASE) === 0) return ask(what, how);
    return Promise.reject(new TypeError('not asked of another place: ' + url.slice(0, 120)));
  };
  // what Pyodide writes for the browser's own log while it starts is heard too (it names what it could not load)
  const con = { error: console.error, warn: console.warn };
  const note = (...a) => { try { hear(a.map(v => String(v && v.message || v)).join(' ')); } catch (e) {} };
  console.error = (...a) => { note(...a); con.error.apply(console, a); }; console.warn = (...a) => { note(...a); con.warn.apply(console, a); };
  try {
    const { loadPyodide } = await import(g.at + 'pyodide.mjs');
    py = await loadPyodide({
      indexURL: g.at, stdLibURL: g.at + lib, lockFileContents: g.lock, packageBaseUrl: g.at, stdout: hear, stderr: hear,
      // Python's own library, put where Python looks for it (as Pyodide does from stdLibURL, but from the bytes held here)
      fsInit: (FS, info) => { const v = /python(\d+)\.(\d+)/.exec(info.sitePackages); FS.writeFile('/lib/python' + v[1] + v[2] + '.zip', F[lib]); }
    });
  } finally { console.error = con.error; console.warn = con.warn; }
  await py.loadPackage(g.packages, { messageCallback: () => {}, errorCallback: hear });
}

async function start(g) {
  say('Python is loading');
  if (g && g.files) await handed(g); else await beside();
  const slides = await own('slides.json'), FS = py.FS;
  for (const name of Object.keys(slides)) put(FS, '/slides/' + name, slides[name]);
  py.runPython("import sys, os\nsys.path.insert(0, '/slides'); os.chdir('/slides')\nimport custom_page");
  postMessage({ ready: 1 });
}

async function next() {
  if (busy || !py || !waiting.length) return;
  busy = true; const m = waiting.shift();
  try {
    py.globals.set('ASK', py.toPy(m));
    const out = await py.runPythonAsync('custom_page.answer(ASK)');
    const J = JSON.parse(out);
    if (J.why) postMessage({ failed: m.id, why: J.why }); else postMessage({ made: m.id, data: J });
  } catch (e) { postMessage({ failed: m.id, why: String(e && e.message || e).split('\n').filter(Boolean).pop().slice(0, 300) }); }
  busy = false; next();
}

let started = false;
onmessage = e => {
  const d = e.data; if (!d) return;
  if (d.start && !started) { started = true; start(d.start).then(next, x => postMessage({ broken: reason(x) })); }
  if (d.make) { waiting.push(d.make); next(); }
};
