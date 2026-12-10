// pyrun_worker.js : the worker that works out a slide for a fractal of the reader's own (site/py/worker.mjs; see pyrun.py).
// It starts Python (Pyodide) from the files beside it and runs the slides' own programs. One worker holds ONE c: the
// programs keep what they have worked out for a fractal, so the tool makes a new worker when the reader changes c.
//
//   in:   { make: { id, slide, x, y, way } }     slide: the slide's folder (c1, cw, b2 ...)
//   out:  { say: text }                          a line of progress
//         { made: id, data: {...} }              what the slide's page needs for the fractal (custom_page.make's answer)
//         { failed: id, why: text }              it cannot be worked out, and why
//         { ready: 1 } / { broken: why }         Python has started / could not start
import { loadPyodide } from './pyodide.mjs';

const BASE = new URL('./', import.meta.url).href;
const say = t => postMessage({ say: String(t) });
let py = null, waiting = [], busy = false;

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

async function start() {
  say('Python is loading');
  const [std, site, slides] = await Promise.all([own('stdlib.json'), own('site.json'), own('slides.json')]);
  const lib = URL.createObjectURL(stored(std));
  py = await loadPyodide({ indexURL: BASE, stdLibURL: lib, stdout: say, stderr: say });
  URL.revokeObjectURL(lib);
  const FS = py.FS, dir = '/' + site.dir;
  for (const name of Object.keys(site.text)) put(FS, dir + name, site.text[name]);
  const names = Object.keys(site.wasm);
  const got = await Promise.all(names.map(n => own(site.wasm[n], 'bytes')));
  names.forEach((n, i) => put(FS, dir + n, got[i]));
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

onmessage = e => { const d = e.data; if (d && d.make) { waiting.push(d.make); next(); } };
start().then(next, e => postMessage({ broken: String(e && e.message || e).slice(0, 300) }));
