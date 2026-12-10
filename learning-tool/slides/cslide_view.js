(function () {
  // The picture of a slide: the shapes of the frame that shows, in space, to be rotated by hand, also while the slide plays.
  // SLIDE_SHAPES: { k: { block: base64 of the deflated bytes, fine: [the same for each finer choice of the Resolution menu] } }
  // A slide with ways of standing a bulb upright holds, for a fractal on which the ways differ, the shapes of each
  // other way as well, under k + 'w' + the way: the same frames, other shapes (and maybe fewer finer choices).
  // The shapes of another way are pared (cslide.pared): they name the fractal's first shapes (under: its k) and
  // leave out every piece those hold byte for byte. Such a block's table has under, the number of bytes of the
  // block it is pared against: the two blocks' bytes are laid one after the other, that block's first.
  // In the tool's build the shapes of another way lie in a file beside the page: SLIDE_SHAPES holds { from: the
  // file's name } for them, and the file ({ block, fine, under }) is read when that way is first asked for.
  // as cslide.kept_shapes and cslide.kept_fine make them: the length of the table (4 bytes), the table (which shapes
  // each frame has), then the numbers of the shapes.
  // A place of space is (x, y, height): x across the picture, y away from the eye, as the slide's pictures have it.
  var SH = window.SLIDE_SHAPES, doc = document;
  var cv = doc.getElementById('pic3d');
  var note = doc.getElementById('note3d'), none = doc.getElementById('none3d');
  var zoomIn = doc.getElementById('v3din'), zoomOut = doc.getElementById('v3dout'), resetButton = doc.getElementById('v3dreset'), pick = doc.getElementById('v3dres');
  if (!SH || !cv) { return; }
  // The shapes are drawn on a canvas of their own, off the page, and each finished picture is copied onto the page's canvas:
  // a 3D canvas standing in a page that is scrolled inside another page was seen to lose its lower edge.
  var glc = doc.createElement('canvas'), pen = null;

  var W = 960, H = 600;                      // the picture's own measure: a unit of space is pxu of these points wide
  var LIGHT = [-0.40, -0.45, 0.80], EYE0 = 38, LIFT = 0.004, NL = String.fromCharCode(10);
  var WALL = [96, 132, 190], EDGE = [104, 134, 186];
  var DEEP = 0.16;                           // a unit of space toward the eye is this much of the card's depth
  var ZOOM_MOST = 120;                       // how many times nearer than the slide's own picture the reader can come
  var GHOST = 0.5;                           // how strong a line or dot shows where a solid hides it, if it is one that is seen through
  var gl = null, prog = null, loc = {}, failed = false;
  var now = { k: null, n: -1, f: -1, base: null };      // k: whose shapes show (a fractal, or a fractal in another way); base: the fractal
  var way = 1;                               // the way of standing a bulb upright that is picked (a slide with ways)
  function idOf(k) { var id = String(k) + 'w' + way; return (way > 1 && SH[id]) ? id : String(k); }
  var blocks = {};                           // k -> promise of { table, bytes, keys: [a key solid's buffers], runs: { r: its patches }, marks: buffers of the marks that show, anch: where the labels point }
  var fines = {}, fineNow = {};              // k and the choice -> the finer solids: the promise of them, and they themselves once unpacked
  var ages = {};                             // k -> how often the shapes of k have been replaced by other shapes (a fractal of the reader's own)
  var level = pick ? Math.max(0, pick.selectedIndex) : 0;     // the choice of the Resolution menu: 0 the solids the slide plays with
  var cam = { az: 0, el: EYE0, zoom: 1, sx: 0, sy: 0, st: 0, own: false };     // own: the reader has rotated or moved it
  var home = null, homes = [], placed = '', due = 0, drag = null, pinch = null, touches = {}, stamp = 0;
  var live = null;                           // a fractal of the reader's own, coarse and at once (see live below): { k, p, n, c, i, view, over, buf }
  var probeOf = null;                        // draws what shows into a pane so that every place says how deep it lies (see spot)
  var fly = null;                            // the eye on its way to a place the reader clicked: { t0, ms, a: [sx, sy, st, zoom] it leaves, b: where it comes to }
  var tap = null;                            // a press that has not moved yet: let go at once, it is a click
  // home: where the frame's own picture looks. A frame may be split into two views side by side (panes), which show
  // the same shapes: homes has one for each, home is the first. What the reader rotates, moves or zooms goes for both.

  function rad(d) { return d * Math.PI / 180; }

  // ------------------------------------------------------------------------------------------------ the numbers
  function inflate(b64) {
    var bin = window.atob(b64), n = bin.length, u = new Uint8Array(n), i;
    for (i = 0; i < n; i++) { u[i] = bin.charCodeAt(i); }
    return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer();
  }
  // under: for a pared block, a function that gives (a promise of) the bytes of the block it is pared against
  function opened(b64, under) {
    return inflate(b64).then(function (buf) {
      var u = new Uint8Array(buf), n = u[0] + u[1] * 256 + u[2] * 65536 + u[3] * 16777216, own = u.subarray(4 + n);
      var B = { table: JSON.parse(new TextDecoder('utf-8').decode(u.subarray(4, 4 + n))), bytes: own, keys: [], runs: {}, marks: null, anch: {} };
      if (B.table.under == null) { return B; }
      if (!under) { throw new Error('pared against nothing'); }
      return under().then(function (low) {
        if (!low || low.length !== B.table.under) { throw new Error('pared against other shapes'); }
        B.bytes = new Uint8Array(low.length + own.length); B.bytes.set(low, 0); B.bytes.set(own, low.length);
        return B;
      });
    });
  }
  // the shapes of k, read from their file beside the page first if they lie there (a file that cannot be read is
  // asked for again at the next call, MOST times at most)
  var asked = {}, tries = {}, MOST = 3;
  function whole(k) {
    var S = SH[k];
    if (!S.from || S.block) { return Promise.resolve(S); }
    if (!asked[k]) {
      if (!/^[A-Za-z0-9.-]+[.]json$/.test(S.from)) { return Promise.reject(new Error('not a file beside the page')); }
      tries[k] = (tries[k] || 0) + 1;
      if (now.k === k) { cv.style.opacity = '0.55'; }
      asked[k] = window.fetch(S.from).then(function (r) { if (!r.ok) { throw new Error('not read'); } return r.json(); }).then(function (J) {
        if (!J || typeof J.block !== 'string') { throw new Error('not shapes'); }
        S.block = J.block; S.fine = J.fine || []; S.under = J.under; return S;
      });
      asked[k].then(null, function () { delete asked[k]; delete blocks[k]; });
    }
    return asked[k];
  }
  // a file of shapes was not read: true if it is asked for again in a moment (false: the picture cannot be shown)
  function again(k) {
    if (!SH[k] || !SH[k].from || SH[k].block || (tries[k] || 0) >= MOST) { return false; }
    window.setTimeout(show, 2500); return true;
  }
  // the fractal's first shapes, which the shapes of k are pared against (null: k's shapes are whole)
  function lower(k) { var u = SH[k] && SH[k].under; return u != null && SH[u] && String(u) !== String(k) ? u : null; }
  function block(k) {
    if (!blocks[k]) {
      blocks[k] = whole(k).then(function (S) {
        var u = lower(k);
        return opened(S.block, u === null ? null : function () { return block(u).then(function (B0) { return B0.bytes; }); });
      });
    }
    return blocks[k];
  }
  // the finer solids of the frame f of fractal k, if the reader has chosen finer ones, the page holds them for this
  // frame and they are unpacked; else null (and they are unpacked now, to be shown as soon as they are there)
  // (shapes that have fewer finer choices than the menu show their finest for the choices beyond it)
  function finer(k, f) {
    var list = SH[k].fine, lv = list ? Math.min(level, list.length) : 0, id = k + ' ' + lv;
    if (lv < 1 || !list[lv - 1] || !list[lv - 1].block) { return null; }
    if (fineNow[id]) { return fineNow[id].table.at[String(f)] ? fineNow[id] : null; }
    if (!fines[id]) { fines[id] = unpackFine(k, id, list[lv - 1].block, lv); }
    return null;
  }
  // (finer solids that are unpacked after the fractal's shapes have become other shapes are not taken: see forget)
  // (finer solids that are pared lie over the first shapes' finer solids of the same choice)
  function unpackFine(k, id, b64, lv) {
    var age = ages[k] || 0, u = lower(k), low = u !== null && SH[u].fine ? SH[u].fine[lv - 1] : null;
    var under = low && low.block ? function () { var had = fineNow[u + ' ' + lv]; return had ? Promise.resolve(had.bytes) : opened(low.block).then(function (B0) { return B0.bytes; }); } : null;
    return opened(b64, under).then(function (B) { if ((ages[k] || 0) !== age) { return null; } fineNow[id] = B; show(); return B; }, function () { return null; });
  }
  // what the card holds of finer solids is given back: of all of them but `keep`
  function release(keep) {
    Object.keys(fineNow).forEach(function (id) {
      var B = fineNow[id];
      if (B === keep || !gl) { return; }
      Object.keys(B.runs).forEach(function (r) {
        var R = B.runs[r]; gl.deleteBuffer(R.c); gl.deleteBuffer(R.i);
        Object.keys(R.vaos).forEach(function (v) { gl.deleteVertexArray(R.vaos[v]); });
      });
      B.keys.forEach(function (K) { if (K) { gl.deleteBuffer(K.p); gl.deleteBuffer(K.n); } });
      B.runs = {}; B.keys = []; B.live = null;
    });
  }
  // the shapes of fractal k are other shapes now (a fractal of the reader's own, worked out for another c): what is
  // unpacked of the old ones, and what the card holds of them, goes
  function forget(k) {
    var ids = [k];
    ages[k] = (ages[k] || 0) + 1;
    Object.keys(fines).forEach(function (id) { if (id.indexOf(k + ' ') === 0) { ids.push(id); } });
    ids.forEach(function (id) {
      var P = id === k ? blocks[k] : fines[id];
      if (id === k) { delete blocks[k]; } else { delete fines[id]; delete fineNow[id]; }
      if (!P) { return; }
      P.then(function (B) {
        if (!B || !gl) { return; }
        Object.keys(B.runs).forEach(function (r) {
          var R = B.runs[r]; gl.deleteBuffer(R.c); gl.deleteBuffer(R.i);
          Object.keys(R.vaos).forEach(function (v) { gl.deleteVertexArray(R.vaos[v]); });
        });
        B.keys.forEach(function (K) { if (K) { gl.deleteBuffer(K.p); gl.deleteBuffer(K.n); } });
        Object.keys(B.marks || {}).forEach(function (m) { var mk = B.marks[m]; drop(mk.hard); drop(mk.soft); drop(mk.round); drop(mk.rims); drop(mk.ghost); drop(mk.ghostRims); });
        B.runs = {}; B.keys = []; B.marks = null; B.live = null;
      }, function () {});
    });
  }
  function bit(bytes, at, i) { return (bytes[at + (i >> 3)] >> (7 - (i & 7))) & 1; }
  // nv whole numbers of space: their low bytes, then their high bytes, each number the difference to the one before
  function plane(B, at, nv, out, stride, off) {
    var v = 0, i, by = B.bytes;
    for (i = 0; i < nv; i++) { v = (v + by[at + i] + by[at + nv + i] * 256) & 65535; out[i * stride + off] = v; }
  }
  function places(B, p) {
    var by = B.bytes, at = p[0], n = p[1], out = new Float32Array(n * 3), i, T = B.table;
    for (i = 0; i < n * 3; i++) { out[i] = (by[at + 2 * i] + by[at + 2 * i + 1] * 256) / T.scale - T.shift; }
    return out;
  }

  // ------------------------------------------------------------------------------------------- shapes to triangles
  // a batch: places, the way each faces, colours (0..255, with how strong: a), and the triangles as numbers of places
  function Batch() { this.p = []; this.n = []; this.c = []; this.i = []; this.count = 0; this.a = 255; }
  Batch.prototype.add = function (x, y, z, nx, ny, nz, col) {
    this.p.push(x, y, z); this.n.push(nx, ny, nz); this.c.push(col[0], col[1], col[2], this.a); return this.count++;
  };
  function norm(a) { var l = Math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  // a round rod along the places P (x, y, height in a row), r thick; dashed: every other stretch of `dash` units is left out
  function rod(bt, P, r, col, dash) {
    var n = P.length / 3, SIDES = 6, i, j, a, d, u, v, prev = null, ring, x, y, z, gone = 0, len, k0;
    for (i = 0; i < n; i++) {
      a = Math.max(0, i - 1); d = Math.min(n - 1, i + 1);
      d = norm([P[d * 3] - P[a * 3], P[d * 3 + 1] - P[a * 3 + 1], P[d * 3 + 2] - P[a * 3 + 2]]);
      u = norm(cross(d, Math.abs(d[2]) < 0.9 ? [0, 0, 1] : [1, 0, 0])); v = cross(d, u);
      x = P[i * 3]; y = P[i * 3 + 1]; z = P[i * 3 + 2]; ring = [];
      for (j = 0; j < SIDES; j++) {
        a = 2 * Math.PI * j / SIDES;
        ring.push(bt.add(x + r * (Math.cos(a) * u[0] + Math.sin(a) * v[0]), y + r * (Math.cos(a) * u[1] + Math.sin(a) * v[1]), z + r * (Math.cos(a) * u[2] + Math.sin(a) * v[2]),
          Math.cos(a) * u[0] + Math.sin(a) * v[0], Math.cos(a) * u[1] + Math.sin(a) * v[1], Math.cos(a) * u[2] + Math.sin(a) * v[2], col));
      }
      if (prev) {
        len = Math.sqrt(Math.pow(x - P[i * 3 - 3], 2) + Math.pow(y - P[i * 3 - 2], 2) + Math.pow(z - P[i * 3 - 1], 2));
        k0 = dash ? Math.floor((gone + len / 2) / dash) : 0; gone += len;
        if (k0 % 2 === 0) {
          for (j = 0; j < SIDES; j++) { bt.i.push(prev[j], prev[(j + 1) % SIDES], ring[j], prev[(j + 1) % SIDES], ring[(j + 1) % SIDES], ring[j]); }
        }
      }
      prev = ring;
    }
  }
  // a dashed straight line needs places along it
  function along(P, step) {
    var out = [], n = P.length / 3, i, j, m, len;
    for (i = 0; i < n - 1; i++) {
      len = Math.sqrt(Math.pow(P[i * 3 + 3] - P[i * 3], 2) + Math.pow(P[i * 3 + 4] - P[i * 3 + 1], 2) + Math.pow(P[i * 3 + 5] - P[i * 3 + 2], 2));
      m = Math.max(1, Math.ceil(len / step));
      for (j = 0; j < m; j++) { out.push(P[i * 3] + (P[i * 3 + 3] - P[i * 3]) * j / m, P[i * 3 + 1] + (P[i * 3 + 4] - P[i * 3 + 1]) * j / m, P[i * 3 + 2] + (P[i * 3 + 5] - P[i * 3 + 2]) * j / m); }
    }
    out.push(P[n * 3 - 3], P[n * 3 - 2], P[n * 3 - 1]);
    return out;
  }
  function ball(bt, c, r, col, fine) {
    var A = fine ? 40 : 16, Bn = fine ? 20 : 10, i, j, a, b, first = bt.count, x, y, z;
    for (j = 0; j <= Bn; j++) {
      b = Math.PI * j / Bn - Math.PI / 2;
      for (i = 0; i <= A; i++) {
        a = 2 * Math.PI * i / A; x = Math.cos(b) * Math.cos(a); y = Math.cos(b) * Math.sin(a); z = Math.sin(b);
        bt.add(c[0] + r * x, c[1] + r * y, c[2] + r * z, x, y, z, col);
      }
    }
    for (j = 0; j < Bn; j++) {
      for (i = 0; i < A; i++) {
        a = first + j * (A + 1) + i;
        bt.i.push(a, a + 1, a + A + 1, a + 1, a + A + 2, a + A + 1);
      }
    }
  }
  // an upright surface over the places P of the plate, from the height lo to hi
  function wall(bt, P, lo, hi, col) {
    var n = P.length / 3, i, a, d, nx, ny, l, prev = -1, at;
    for (i = 0; i < n; i++) {
      a = Math.max(0, i - 1); d = Math.min(n - 1, i + 1);
      nx = -(P[d * 3 + 1] - P[a * 3 + 1]); ny = P[d * 3] - P[a * 3]; l = Math.sqrt(nx * nx + ny * ny) || 1;
      at = bt.add(P[i * 3], P[i * 3 + 1], lo, nx / l, ny / l, 0, col); bt.add(P[i * 3], P[i * 3 + 1], hi, nx / l, ny / l, 0, col);
      if (prev >= 0) { bt.i.push(prev, prev + 1, at, prev + 1, at + 1, at); }
      prev = at;
    }
  }
  // the patch inside the closed line P
  function patch(bt, P, col) {
    var n = P.length / 3, i, c = [0, 0, 0], nn, mid, first;
    for (i = 0; i < n; i++) { c[0] += P[i * 3] / n; c[1] += P[i * 3 + 1] / n; c[2] += P[i * 3 + 2] / n; }
    nn = norm(cross([P[0] - c[0], P[1] - c[1], P[2] - c[2]], [P[Math.floor(n / 4) * 3] - c[0], P[Math.floor(n / 4) * 3 + 1] - c[1], P[Math.floor(n / 4) * 3 + 2] - c[2]]));
    mid = bt.add(c[0], c[1], c[2], nn[0], nn[1], nn[2], col); first = bt.count;
    for (i = 0; i < n; i++) { bt.add(P[i * 3], P[i * 3 + 1], P[i * 3 + 2], nn[0], nn[1], nn[2], col); }
    for (i = 0; i < n - 1; i++) { bt.i.push(mid, first + i, first + i + 1); }
  }

  // ------------------------------------------------------------------------------------------------- to the card
  function buffers(p, n, c, idx) {
    var o = { count: idx.length }, use = gl.STATIC_DRAW;
    o.vao = gl.createVertexArray(); gl.bindVertexArray(o.vao);
    o.p = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, o.p); gl.bufferData(gl.ARRAY_BUFFER, p, use);
    gl.enableVertexAttribArray(loc.p); gl.vertexAttribPointer(loc.p, 3, gl.FLOAT, false, 0, 0);
    o.n = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, o.n); gl.bufferData(gl.ARRAY_BUFFER, n, use);
    gl.enableVertexAttribArray(loc.n); gl.vertexAttribPointer(loc.n, 3, gl.FLOAT, false, 0, 0);
    o.c = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, o.c); gl.bufferData(gl.ARRAY_BUFFER, c, gl.STATIC_DRAW);
    gl.enableVertexAttribArray(loc.c); gl.vertexAttribPointer(loc.c, 4, gl.UNSIGNED_BYTE, true, 0, 0);
    o.i = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, o.i); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, idx, gl.STATIC_DRAW);
    gl.bindVertexArray(null);
    return o;
  }
  function drop(o) {
    if (!o || !gl) { return; }
    gl.deleteBuffer(o.p); gl.deleteBuffer(o.n); gl.deleteBuffer(o.c); gl.deleteBuffer(o.i); gl.deleteVertexArray(o.vao);
  }
  function ofBatch(bt) {
    if (!bt.i.length) { return null; }
    return buffers(new Float32Array(bt.p), new Float32Array(bt.n), new Uint8Array(bt.c), new Uint32Array(bt.i));
  }
  // a run: the solids of one piece that have the same places and patches (m: one of its key solids). Its patches, each
  // a grid square of both sides, and their colours are set up once; a frame's solid is a blend of the run's key solids
  function runOf(B, r, m) {
    var M, by, nr, nc, nv, ns, cols, at, i, j, s, q, v = 0, C, I, Q, a, b, c, d, col, t, base, total = 0, used = 0, first = 0, o, four;
    if (B.runs[r]) { return B.runs[r]; }
    M = B.table.meshes[m]; by = B.bytes; nr = M.nr; nc = M.nc; nv = M.nv; ns = M.sides.length; cols = B.table.colours;
    at = new Int32Array(nr * nc);
    for (i = 0; i < nr * nc; i++) { at[i] = bit(by, M.need, i) ? v++ : -1; }
    for (s = 0; s < ns; s++) { total += M.sides[s].nq; }
    C = new Uint8Array(nv * 4 * ns); I = new Uint32Array(total * 6); Q = new Uint32Array(total * 4);
    for (s = 0; s < ns; s++) {
      base = s * nv;
      if (s === 1) { first = used; }
      for (i = 0; i < nr - 1; i++) {
        for (j = 0; j < nc - 1; j++) {
          q = i * (nc - 1) + j;
          if (!bit(by, M.sides[s].ok, q)) { continue; }
          if (at[i * nc + j] < 0 || at[i * nc + j + 1] < 0 || at[(i + 1) * nc + j] < 0 || at[(i + 1) * nc + j + 1] < 0) { continue; }
          a = base + at[i * nc + j]; b = base + at[i * nc + j + 1]; c = base + at[(i + 1) * nc + j]; d = base + at[(i + 1) * nc + j + 1];
          I[used * 6] = a; I[used * 6 + 1] = b; I[used * 6 + 2] = c; I[used * 6 + 3] = b; I[used * 6 + 4] = d; I[used * 6 + 5] = c;
          Q[used * 4] = a; Q[used * 4 + 1] = b; Q[used * 4 + 2] = c; Q[used * 4 + 3] = d; used++;
          col = cols[by[M.col + q]] || cols[0]; four = [a, b, c, d];
          for (t = 0; t < 4; t++) { v = four[t] * 4; C[v] = col[0]; C[v + 1] = col[1]; C[v + 2] = col[2]; C[v + 3] = 255; }
        }
      }
    }
    if (ns < 2) { first = used; }
    o = { count: used * 6, Q: Q.subarray(0, used * 4), first: first, vaos: {} };
    o.c = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, o.c); gl.bufferData(gl.ARRAY_BUFFER, C, gl.STATIC_DRAW);
    o.i = gl.createBuffer(); gl.bindVertexArray(null); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, o.i); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, I.subarray(0, used * 6), gl.STATIC_DRAW);
    B.runs[r] = o;
    return o;
  }
  // a key solid of the run R: the whole numbers of the places of both its sides (x, y, height in a row), and the way
  // each place faces: as its patches do, taken together; the patches of the lower side face the other way
  function keyOf(B, R, m) {
    var M, nv, K, N, F, Q = R.Q, nq = Q.length / 4, s, q, i, a, b, c, d, x1, y1, z1, x2, y2, z2, nx, ny, nz, l, o;
    if (B.keys[m]) { return B.keys[m]; }
    M = B.table.meshes[m]; nv = M.nv; K = new Uint16Array(nv * 3 * M.sides.length);
    for (s = 0; s < M.sides.length; s++) {
      plane(B, M.sides[s].at, nv, K, 3, s * nv * 3); plane(B, M.sides[s].at + 2 * nv, nv, K, 3, s * nv * 3 + 1); plane(B, M.sides[s].at + 4 * nv, nv, K, 3, s * nv * 3 + 2);
    }
    F = new Float32Array(K.length);
    for (q = 0; q < nq; q++) {
      a = Q[q * 4] * 3; b = Q[q * 4 + 1] * 3; c = Q[q * 4 + 2] * 3; d = Q[q * 4 + 3] * 3;
      x1 = K[d] - K[a]; y1 = K[d + 1] - K[a + 1]; z1 = K[d + 2] - K[a + 2]; x2 = K[c] - K[b]; y2 = K[c + 1] - K[b + 1]; z2 = K[c + 2] - K[b + 2];
      nx = y1 * z2 - z1 * y2; ny = z1 * x2 - x1 * z2; nz = x1 * y2 - y1 * x2;
      if (q >= R.first) { nx = -nx; ny = -ny; nz = -nz; }
      F[a] += nx; F[a + 1] += ny; F[a + 2] += nz; F[b] += nx; F[b + 1] += ny; F[b + 2] += nz;
      F[c] += nx; F[c + 1] += ny; F[c + 2] += nz; F[d] += nx; F[d + 1] += ny; F[d + 2] += nz;
    }
    N = new Int8Array(K.length / 3 * 4);
    for (i = 0; i < K.length / 3; i++) {
      l = Math.sqrt(F[i * 3] * F[i * 3] + F[i * 3 + 1] * F[i * 3 + 1] + F[i * 3 + 2] * F[i * 3 + 2]) || 1;
      N[i * 4] = Math.round(127 * F[i * 3] / l); N[i * 4 + 1] = Math.round(127 * F[i * 3 + 1] / l); N[i * 4 + 2] = Math.round(127 * F[i * 3 + 2] / l);
    }
    o = {};
    o.p = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, o.p); gl.bufferData(gl.ARRAY_BUFFER, K, gl.STATIC_DRAW);
    o.n = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, o.n); gl.bufferData(gl.ARRAY_BUFFER, N, gl.STATIC_DRAW);
    B.keys[m] = o;
    return o;
  }
  // the solid of a frame is the blend of up to four key solids of its run; the card blends them (their weights add up
  // to 1). Which key solids stand in which of the four places is set up once for each such choice
  function blendOf(B, R, keys) {
    var sig = keys.join(' '), vao = R.vaos[sig], j, K;
    if (vao) { return vao; }
    vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    for (j = 0; j < keys.length && j < 4; j++) {
      K = keyOf(B, R, keys[j]);
      gl.bindBuffer(gl.ARRAY_BUFFER, K.p); gl.enableVertexAttribArray(loc.ps[j]); gl.vertexAttribPointer(loc.ps[j], 3, gl.UNSIGNED_SHORT, false, 0, 0);
      gl.bindBuffer(gl.ARRAY_BUFFER, K.n); gl.enableVertexAttribArray(loc.ns[j]); gl.vertexAttribPointer(loc.ns[j], 3, gl.BYTE, true, 4, 0);
    }
    gl.bindBuffer(gl.ARRAY_BUFFER, R.c); gl.enableVertexAttribArray(loc.c); gl.vertexAttribPointer(loc.c, 4, gl.UNSIGNED_BYTE, true, 0, 0);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, R.i);
    gl.bindVertexArray(null);
    R.vaos[sig] = vao;
    return vao;
  }
  // the marks of a frame: lines, dots (solid); upright surfaces, spheres, patches (seen through). One that is coming
  // or going is as faint as in the picture
  function marks(B, set, pxu) {
    var T = B.table, list = T.sets[set], hard = new Batch(), soft = new Batch(), round = new Batch(), rims = new Batch(), u = 1 / pxu, i, it, P, back = 0;
    var ghost = new Batch(), ghostRims = new Batch();      // the lines and dots that are seen through the solids (g), once more
    for (i = 0; i < list.length; i++) {
      it = T.items[list[i]];
      if (it.t === 'm' || it.t === 'n' || !(it.a > 0.02)) { continue; }
      hard.a = soft.a = round.a = rims.a = ghost.a = ghostRims.a = Math.round(255 * Math.min(1, it.a));
      if (it.t === 'l') {
        P = places(B, it.p); if (it.d) { P = along(P, 3 * u); }
        rod(hard, P, 0.5 * it.w * u, it.c, it.d ? 4 * u : 0);
        if (it.g) { rod(ghost, P, 0.5 * it.w * u, it.c, it.d ? 4 * u : 0); }
      }
      else if (it.t === 'd') {
        // a dot with a rim of another colour: a ball of the rim's colour, a little bigger, stands behind it
        ball(hard, it.p, it.r * u, it.c);
        if (it.rim) { ball(rims, it.p, (it.r + 1.3) * u, it.rim); back = Math.max(back, (it.r + 1.3) * u); }
        if (it.g) { ball(ghost, it.p, it.r * u, it.c); if (it.rim) { ball(ghostRims, it.p, (it.r + 1.3) * u, it.rim); } }
      }
      else if (it.t === 'w') {
        P = places(B, it.p); wall(soft, P, it.lo, it.hi, WALL);
        hard.a = Math.round(hard.a * 0.8);
        rod(hard, level3(P, it.hi), 0.45 * u, EDGE, 0); rod(hard, level3(P, it.lo), 0.45 * u, EDGE, 0);
        rod(hard, [P[0], P[1], it.lo, P[0], P[1], it.hi], 0.45 * u, EDGE, 0);
        rod(hard, [P[P.length - 3], P[P.length - 2], it.lo, P[P.length - 3], P[P.length - 2], it.hi], 0.45 * u, EDGE, 0);
      }
      else if (it.t === 'b') { ball(round, it.p, it.r, it.c, true); }
      else if (it.t === 'f') { P = places(B, it.p); patch(soft, P, it.c); rod(hard, P, 0.5 * it.w * u, it.c, 0); }
    }
    return { id: set + ' ' + pxu, hard: ofBatch(hard), soft: ofBatch(soft), round: ofBatch(round), rims: ofBatch(rims), ghost: ofBatch(ghost), ghostRims: ofBatch(ghostRims), back: back };
  }
  // the places P of the plate, all at the height h
  function level3(P, h) {
    var out = [], i;
    for (i = 0; i < P.length; i += 3) { out.push(P[i], P[i + 1], h); }
    return out;
  }

  // -------------------------------------------------------------------------------------------------- the drawing
  function start() {
    var vs, fs, sh;
    if (gl || failed) { return !failed; }
    try { gl = glc.getContext('webgl2', { antialias: true, alpha: false }); pen = cv.getContext('2d'); } catch (e) { gl = null; }
    if (!gl || !pen || typeof DecompressionStream !== 'function') { failed = true; gl = null; return false; }
    // a place is the blend of up to four (p, p1, p2, p3 with the weights wts), given as whole numbers: times whole.x, less whole.y
    vs = ['#version 300 es', 'in vec3 p; in vec3 p1; in vec3 p2; in vec3 p3; in vec3 n; in vec3 n1; in vec3 n2; in vec3 n3; in vec4 c;',
      'uniform mat3 R; uniform vec3 pivot; uniform vec2 size; uniform float lift; uniform vec4 wts; uniform vec2 whole;', 'out vec3 vn; out vec4 vc;',
      'void main() { vec3 at = (wts.x * p + wts.y * p1 + wts.z * p2 + wts.w * p3) * whole.x - vec3(whole.y);',
      '  vec3 q = R * (at - pivot); vn = R * (wts.x * n + wts.y * n1 + wts.z * n2 + wts.w * n3); vc = c;',
      '  gl_Position = vec4(q.x * size.x, q.y * size.y, -q.z * ' + DEEP.toFixed(2) + ' - lift, 1.0); }'].join(NL);
    // probe: in place of its colour a place says how deep it lies (for the labels, see anchors)
    fs = ['#version 300 es', 'precision highp float;', 'in vec3 vn; in vec4 vc;', 'uniform vec3 light; uniform float lz; uniform float alpha; uniform float plain; uniform float probe;', 'out vec4 o;',
      'void main() { if (probe > 0.5) { float d = gl_FragCoord.z * 255.0; o = vec4(floor(d) / 255.0, fract(d), 0.0, 1.0); return; }',
      '  vec3 n = normalize(vn); if (n.z < 0.0) { n = -n; }',
      '  float s = clamp(0.5 + 0.5 * dot(n, light) / lz, 0.38, 1.06);', '  o = vec4(vc.rgb * mix(s, 1.0, plain), alpha * vc.a); }'].join(NL);
    function make(kind, src) {
      var s = gl.createShader(kind); gl.shaderSource(s, src); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { throw new Error(gl.getShaderInfoLog(s)); }
      return s;
    }
    try {
      prog = gl.createProgram(); gl.attachShader(prog, make(gl.VERTEX_SHADER, vs)); gl.attachShader(prog, make(gl.FRAGMENT_SHADER, fs));
      ['p', 'p1', 'p2', 'p3', 'n', 'n1', 'n2', 'n3', 'c'].forEach(function (name, i) { gl.bindAttribLocation(prog, i, name); });
      gl.linkProgram(prog);
      if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) { throw new Error(gl.getProgramInfoLog(prog)); }
    } catch (e) { failed = true; gl = null; return false; }
    sh = ['R', 'pivot', 'size', 'lift', 'light', 'lz', 'alpha', 'plain', 'wts', 'whole', 'probe'];
    sh.forEach(function (name) { loc[name] = gl.getUniformLocation(prog, name); });
    loc.ps = [0, 1, 2, 3]; loc.ns = [4, 5, 6, 7]; loc.p = 0; loc.n = 4; loc.c = 8;
    glc.addEventListener('webglcontextlost', function (e) { e.preventDefault(); blocks = {}; fines = {}; fineNow = {}; if (live) { live.buf = null; } gl = null; prog = null; });
    glc.addEventListener('webglcontextrestored', function () { show(); });
    return true;
  }
  // the rows of the rotation: across the picture, up the picture, toward the eye
  function rows(az, el) {
    var a = rad(az), e = rad(el), ca = Math.cos(a), sa = Math.sin(a), ce = Math.cos(e), se = Math.sin(e);
    return [ca, -sa, 0, sa * se, ca * se, ce, -sa * ce, -ca * ce, se];
  }
  function fit() {
    var r = cv.getBoundingClientRect(), d = Math.min(window.devicePixelRatio || 1, 2), w = Math.max(2, Math.round(r.width * d)), h = Math.max(2, Math.round(r.height * d));
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    if (glc.width !== w || glc.height !== h) { glc.width = w; glc.height = h; }
  }
  // the frame that shows: the one the slide has told, or the last frame of the step
  function frameOf(T) { return (now.f >= 0 && now.f < T.frames.length) ? now.f : T.steps[now.n]; }
  // the eye: the rotation R, the place of space that stands in the picture's middle, how many picture points a unit is
  // h: the pane it is drawn in (its stretch across the picture)
  function aim(R, pivot, s, h) {
    gl.uniformMatrix3fv(loc.R, true, new Float32Array(R));
    gl.uniform3f(loc.pivot, pivot[0], pivot[1], pivot[2]);
    gl.uniform2f(loc.size, s / ((h.x1 - h.x0) / 2), s / (H / 2));
  }
  // the card draws in the pane's stretch of the picture only; false: the stretch is too thin to show anything
  function pane(h) {
    var u = glc.width / W, a = Math.round(h.x0 * u), b = Math.round(h.x1 * u);
    if (b - a < 2) { return false; }
    gl.viewport(a, 0, b - a, glc.height); gl.scissor(a, 0, b - a, glc.height);
    return true;
  }
  // all the shapes of a frame. Bf: its finer solids, if they are to be shown. probe: 0 the picture; 1 and 2 how deep
  // every place lies, without and with the surfaces that are seen through
  function scene(B, f, Bf, probe, h) {
    var T = B.table, list = T.sets[T.frames[f][1]], i, it, run, mk, id, w, ids;
    gl.clearColor(1, 1, 1, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniform1f(loc.probe, probe ? 1 : 0);
    gl.uniform1f(loc.alpha, 1); gl.uniform1f(loc.plain, 0); gl.uniform1f(loc.lift, 0); gl.disable(gl.BLEND); gl.depthMask(true);
    if (Bf) {
      if (Bf.live !== f) { release(null); Bf.live = f; }
      ids = Bf.table.at[String(f)];
      gl.uniform2f(loc.whole, 1 / Bf.table.scale, Bf.table.shift); gl.uniform4f(loc.wts, 1, 0, 0, 0);
      for (i = 0; i < ids.length; i++) {
        run = runOf(Bf, 'x' + ids[i], ids[i]);
        gl.bindVertexArray(blendOf(Bf, run, [ids[i]])); gl.drawElements(gl.TRIANGLES, run.count, gl.UNSIGNED_INT, 0);
      }
    } else {
      gl.uniform2f(loc.whole, 1 / T.scale, T.shift);
      for (i = 0; i < list.length; i++) {
        it = T.items[list[i]];
        if (it.t !== 'm') { continue; }
        run = runOf(B, it.r, it.k[0]); w = it.w;
        gl.bindVertexArray(blendOf(B, run, it.k)); gl.uniform4f(loc.wts, w[0], w[1] || 0, w[2] || 0, w[3] || 0);
        gl.drawElements(gl.TRIANGLES, run.count, gl.UNSIGNED_INT, 0);
      }
    }
    gl.uniform4f(loc.wts, 1, 0, 0, 0); gl.uniform2f(loc.whole, 1, 0);
    // the marks are as thick as the picture has them: made for the pane's measure, and kept while a picture needs them (see swept)
    id = T.frames[f][1] + ' ' + h.pxu;
    if (!B.marks) { B.marks = {}; }
    if (!B.marks[id]) { B.marks[id] = marks(B, T.frames[f][1], h.pxu); }
    mk = B.marks[id]; mk.stamp = stamp;
    if (!probe) { gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); }
    // the rim of a dot: the bigger ball behind it, set back by its own size
    if (mk.rims) { gl.uniform1f(loc.lift, LIFT - DEEP * mk.back); gl.uniform1f(loc.plain, 0.9); gl.bindVertexArray(mk.rims.vao); gl.drawElements(gl.TRIANGLES, mk.rims.count, gl.UNSIGNED_INT, 0); }
    // lines, dots and filled circles are drawn a little toward the eye, so that one lying on a surface is not lost in it
    gl.uniform1f(loc.lift, LIFT);
    if (mk.hard) { gl.uniform1f(loc.plain, 0.75); gl.bindVertexArray(mk.hard.vao); gl.drawElements(gl.TRIANGLES, mk.hard.count, gl.UNSIGNED_INT, 0); }
    // a sphere after them: what stands inside it (its middle, the line to its point) is seen through it
    gl.uniform1f(loc.lift, 0);
    if (mk.round) { gl.uniform1f(loc.plain, 0.1); gl.bindVertexArray(mk.round.vao); gl.drawElements(gl.TRIANGLES, mk.round.count, gl.UNSIGNED_INT, 0); }
    gl.uniform1f(loc.lift, LIFT);
    if (mk.soft && probe !== 1) {
      if (!probe) { gl.depthMask(false); }
      gl.uniform1f(loc.alpha, 0.34); gl.uniform1f(loc.plain, 0.6);
      gl.bindVertexArray(mk.soft.vao); gl.drawElements(gl.TRIANGLES, mk.soft.count, gl.UNSIGNED_INT, 0);
      gl.depthMask(true);
    }
    // what is seen through the solids (an own line under a swollen bulb, a point inside a shape): once more over
    // everything, faint, so that it shows where a solid hides it
    if (!probe && (mk.ghost || mk.ghostRims)) {
      gl.disable(gl.DEPTH_TEST); gl.depthMask(false); gl.uniform1f(loc.alpha, GHOST); gl.uniform1f(loc.lift, LIFT);
      if (mk.ghostRims) { gl.uniform1f(loc.plain, 0.9); gl.bindVertexArray(mk.ghostRims.vao); gl.drawElements(gl.TRIANGLES, mk.ghostRims.count, gl.UNSIGNED_INT, 0); }
      if (mk.ghost) { gl.uniform1f(loc.plain, 0.75); gl.bindVertexArray(mk.ghost.vao); gl.drawElements(gl.TRIANGLES, mk.ghost.count, gl.UNSIGNED_INT, 0); }
      gl.depthMask(true); gl.enable(gl.DEPTH_TEST); gl.uniform1f(loc.alpha, 1);
    }
    gl.disable(gl.BLEND);
    gl.bindVertexArray(null);
  }
  // the marks no pane of the picture just drawn needed are given back
  function swept(B) {
    Object.keys(B.marks || {}).forEach(function (id) {
      var mk = B.marks[id];
      if (mk.stamp === stamp) { return; }
      drop(mk.hard); drop(mk.soft); drop(mk.round); drop(mk.rims); drop(mk.ghost); drop(mk.ghostRims); delete B.marks[id];
    });
  }
  // the pane a label belongs to: the one its line begins in
  function paneOf(it) {
    var i;
    for (i = homes.length - 1; i > 0; i--) { if (it.f[0] >= homes[i].x0) { return i; } }
    return 0;
  }
  // Where the labels of a frame point, as places of space. A label is given for the frame's own picture: the place of
  // the picture its line begins at. The thing that shows there, seen with the picture's own eye, is the place of space
  // the label belongs to (asked of the card: how deep the nearest thing lies there). With it the label goes along
  // when the reader rotates. A label that points at nothing stays in the upright plane through the picture's middle.
  function anchors(B, f) {
    var T = B.table, F = T.frames[f], list = T.sets[F[1]], id = F[0] + ' ' + F[1] + ' ' + (F.length > 2 ? F[2] : ''), out, all = [], u, r, buf, i, it;
    if (B.anch[id]) { return B.anch[id]; }
    out = [];
    for (i = 0; i < list.length; i++) { it = T.items[list[i]]; if (it.t === 'n' && it.a > 0) { out.push(null); all.push([out.length - 1, it, paneOf(it)]); } }
    B.anch = {}; B.anch[id] = out;
    if (!all.length) { return out; }
    u = glc.width / W; r = Math.max(2, Math.round(3 * u)); buf = new Uint8Array((2 * r + 1) * (2 * r + 1) * 4);
    homes.forEach(function (h, hi) {
      var todo = all.filter(function (e) { return e[2] === hi; }), R0 = rows(h.az, h.el), cx = (h.x0 + h.x1) / 2, pass, px, py, best, x, y, j, d, q, lo = Math.round(h.x0 * u), hi2 = Math.round(h.x1 * u);
      if (!todo.length) { return; }
      if (pane(h)) {
        aim(R0, [h.x, h.y, h.t], h.pxu, h);
        for (pass = 1; pass <= 2 && todo.length; pass++) {
          scene(B, f, null, pass, h);
          todo = todo.filter(function (e) {
            it = e[1]; px = Math.round(it.f[0] * u); py = glc.height - 1 - Math.round(it.f[1] * u); best = null;
            if (px - r < lo || py - r < 0 || px + r >= hi2 || py + r >= glc.height) { return true; }
            gl.readPixels(px - r, py - r, 2 * r + 1, 2 * r + 1, gl.RGBA, gl.UNSIGNED_BYTE, buf);
            for (y = -r; y <= r; y++) {
              for (x = -r; x <= r; x++) {
                j = ((y + r) * (2 * r + 1) + (x + r)) * 4;
                if (buf[j + 2] > 127) { continue; }
                d = x * x + y * y;
                if (!best || d < best[0]) { best = [d, (buf[j] + buf[j + 1] / 255) / 255, x, y]; }
              }
            }
            if (!best) { return true; }
            q = [(it.f[0] + best[2] / u - cx) / h.pxu, (H / 2 - it.f[1] + best[3] / u) / h.pxu, -(2 * best[1] - 1) / DEEP];
            out[e[0]] = [h.x + R0[0] * q[0] + R0[3] * q[1] + R0[6] * q[2], h.y + R0[1] * q[0] + R0[4] * q[1] + R0[7] * q[2], h.t + R0[2] * q[0] + R0[5] * q[1] + R0[8] * q[2]];
            return false;
          });
        }
      }
      todo.forEach(function (e) {
        q = [(e[1].f[0] - cx) / h.pxu, (H / 2 - e[1].f[1]) / h.pxu, 0];
        out[e[0]] = [h.x + R0[0] * q[0] + R0[3] * q[1], h.y + R0[1] * q[0] + R0[4] * q[1], h.t + R0[2] * q[0] + R0[5] * q[1]];
      });
    });
    return out;
  }
  // the card is set for a picture: the light, as the frame's own pictures have it -> the eye's rotation
  function lit() {
    var R0, L, lz;
    gl.enable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.enable(gl.SCISSOR_TEST); gl.useProgram(prog);
    R0 = rows(0, EYE0); lz = LIGHT[2] / Math.sqrt(LIGHT[0] * LIGHT[0] + LIGHT[1] * LIGHT[1] + LIGHT[2] * LIGHT[2]);
    L = norm([R0[0] * LIGHT[0] + R0[1] * LIGHT[1] + R0[2] * LIGHT[2], R0[3] * LIGHT[0] + R0[4] * LIGHT[1] + R0[5] * LIGHT[2], R0[6] * LIGHT[0] + R0[7] * LIGHT[1] + R0[8] * LIGHT[2]]);
    gl.uniform3f(loc.light, L[0], L[1], L[2]); gl.uniform1f(loc.lz, lz);
    return rows(cam.az, cam.el);
  }
  // The eye on its way to a place the reader clicked (see spot): each picture takes it a little further, evenly at
  // first and at last, and asks for the next picture until it is there.
  function flying() {
    var t, e;
    if (!fly) { return; }
    t = Math.min(1, (new Date().getTime() - fly.t0) / fly.ms); e = t * t * (3 - 2 * t);
    cam.sx = fly.a[0] + (fly.b[0] - fly.a[0]) * e; cam.sy = fly.a[1] + (fly.b[1] - fly.a[1]) * e; cam.st = fly.a[2] + (fly.b[2] - fly.a[2]) * e;
    cam.zoom = fly.a[3] * Math.pow(fly.b[3] / fly.a[3], e);
    if (t >= 1) { fly = null; } else { show(); }
  }
  // a fractal of the reader's own before its shapes are worked out: the coarse shape the slide's script made of it
  // (live). It is one solid, with no labels; the reader rotates, moves and zooms it as any picture, and what the
  // reader has set stays when another c gives another shape.
  function paintLive() {
    var h = homeOf(live.view), R;
    if (!gl) { return; }
    fit(); stamp++;
    if (!cam.own) { cam.el = h.el; cam.az = h.az; }
    if (placed !== 'live ' + live.k) { cam.zoom = 1; cam.sx = 0; cam.sy = 0; cam.st = 0; fly = null; placed = 'live ' + live.k; }
    home = h; homes = [h];
    if (!live.buf) { live.buf = buffers(live.p, live.n, live.c, live.i); }
    flying();
    probeOf = function () {
      gl.clearColor(1, 1, 1, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      gl.uniform1f(loc.probe, 1); gl.uniform1f(loc.alpha, 1); gl.uniform1f(loc.plain, 0); gl.uniform1f(loc.lift, 0); gl.disable(gl.BLEND); gl.depthMask(true);
      gl.uniform4f(loc.wts, 1, 0, 0, 0); gl.uniform2f(loc.whole, 1, 0);
      gl.bindVertexArray(live.buf.vao); gl.drawElements(gl.TRIANGLES, live.buf.count, gl.UNSIGNED_INT, 0); gl.bindVertexArray(null);
      gl.uniform1f(loc.probe, 0);
    };
    R = lit();
    if (pane(h)) {
      aim(R, [h.x - cam.sx, h.y - cam.sy, h.t - cam.st], h.pxu * cam.zoom, h);
      gl.clearColor(1, 1, 1, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      gl.uniform1f(loc.probe, 0); gl.uniform1f(loc.alpha, 1); gl.uniform1f(loc.plain, 0); gl.uniform1f(loc.lift, 0); gl.disable(gl.BLEND); gl.depthMask(true);
      gl.uniform4f(loc.wts, 1, 0, 0, 0); gl.uniform2f(loc.whole, 1, 0);
      gl.bindVertexArray(live.buf.vao); gl.drawElements(gl.TRIANGLES, live.buf.count, gl.UNSIGNED_INT, 0); gl.bindVertexArray(null);
    }
    gl.disable(gl.SCISSOR_TEST);
    pen.drawImage(glc, 0, 0);
    cv.setAttribute('data-shown', 'live ' + live.k); cv.setAttribute('data-live', String(live.i.length / 3)); cv.setAttribute('data-stood', String(live.stood)); cv.setAttribute('data-names', '0');
    cv.setAttribute('data-fine', '0'); cv.setAttribute('data-panes', '1');
    cv.setAttribute('data-zoom', cam.zoom.toFixed(3));
  }
  function paint(B) {
    var T = B.table, f = frameOf(T), R, Bf, at, u;
    if (!gl || f === undefined) { return; }
    fit(); stamp++;
    flying();
    R = lit();
    at = anchors(B, f);
    Bf = finer(now.k, f);
    if (!Bf && level < 1) { release(null); }
    probeOf = function (h) { scene(B, f, Bf, 1, h); gl.uniform1f(loc.probe, 0); };
    homes.forEach(function (h) {
      if (!pane(h)) { return; }
      aim(R, [h.x - cam.sx, h.y - cam.sy, h.t - cam.st], h.pxu * cam.zoom, h);
      scene(B, f, Bf, 0, h);
    });
    gl.disable(gl.SCISSOR_TEST); swept(B);
    pen.drawImage(glc, 0, 0);
    // between two panes: a thin upright line
    u = cv.width / W; pen.fillStyle = 'rgb(200,205,212)';
    homes.forEach(function (h, i) { if (i > 0 && h.x1 - h.x0 > 1) { pen.fillRect(Math.round(h.x0 * u - u), 0, Math.max(1, Math.round(2 * u)), cv.height); } });
    names(T, T.sets[T.frames[f][1]], at, R);
    cv.setAttribute('data-shown', now.k + ' ' + now.n); cv.setAttribute('data-frame', String(f)); cv.setAttribute('data-fine', Bf ? String(level) : '0'); cv.removeAttribute('data-live'); cv.removeAttribute('data-stood');
    cv.setAttribute('data-panes', String(homes.length));
    cv.setAttribute('data-zoom', cam.zoom.toFixed(3));
  }
  // the labels of the frame: a thin line from the thing (see anchors) to the words, which stand on white as far beside
  // the thing as the frame's own picture has them
  function names(T, list, at, R) {
    var u = cv.width / W, i, it, tw, x, y, size = 24 * u, n = 0, j = 0, a, q, ax, ay, still, s, px, h;
    pen.save();
    pen.font = size + 'px ' + (window.getComputedStyle(doc.body).fontFamily || 'sans-serif'); pen.textBaseline = 'middle';
    for (i = 0; i < list.length; i++) {
      it = T.items[list[i]];
      if (it.t !== 'n' || !(it.a > 0)) { continue; }
      a = at[j++];
      if (!a) { continue; }
      still = it.f[0] === it.o[0] && it.f[1] === it.o[1];      // words that name no place: they stay where the frame has them, with no line
      h = homes[paneOf(it)]; s = h.pxu * cam.zoom; px = [h.x - cam.sx, h.y - cam.sy, h.t - cam.st];
      q = [a[0] - px[0], a[1] - px[1], a[2] - px[2]];
      ax = ((h.x0 + h.x1) / 2 + (R[0] * q[0] + R[1] * q[1] + R[2] * q[2]) * s) * u; ay = (H / 2 - (R[3] * q[0] + R[4] * q[1] + R[5] * q[2]) * s) * u;
      if (still) { ax = it.f[0] * u; ay = it.f[1] * u; }
      tw = pen.measureText(it.x).width;
      x = ax + (it.o[0] - it.f[0]) * u; y = ay + (it.o[1] - it.f[1]) * u;
      x = it.s === 'l' ? x + 6 * u : x - 6 * u - tw;
      // the words stay inside the pane the label belongs to
      x = Math.max(h.x0 * u + 6 * u, Math.min(h.x1 * u - tw - 6 * u, x)); y = Math.max(size * 0.7, Math.min(cv.height - size * 0.7, y));
      pen.globalAlpha = Math.min(1, it.a);
      pen.strokeStyle = 'rgb(110,114,120)'; pen.lineWidth = 1.4 * u;
      if (!still) { pen.beginPath(); pen.moveTo(ax, ay); pen.lineTo(it.s === 'l' ? x - 6 * u : x + tw + 6 * u, y); pen.stroke(); }
      pen.fillStyle = '#fff'; pen.fillRect(x - 4 * u, y - size * 0.62, tw + 8 * u, size * 1.24);
      pen.fillStyle = 'rgb(31,35,40)'; pen.fillText(it.x, x, y);
      n++;
    }
    pen.restore();
    cv.setAttribute('data-names', String(n));
  }
  // where a view of a frame's own picture looks: the place of space that stands in the middle of its pane (the whole
  // picture, or its stretch of it: x0 to x1), its measure, and the eye: el degrees above the plate, az round to the side
  function homeOf(v) {
    var e = rad(v.el), a = rad(v.az || 0), ca = Math.cos(a), sa = Math.sin(a), p = v.pane || [0, W], low = Math.abs(Math.cos(e)) > 0.2;
    var dx = (v.mid[0] - (p[0] + p[1]) / 2) / v.pxu, dy = v.mid[1] - H / 2, back = low ? 0 : dy / v.pxu;
    return { pxu: v.pxu, x: v.xc - dx * ca + back * sa, y: v.yc + dx * sa + back * ca, t: low ? dy / (v.pxu * Math.cos(e)) : 0, el: v.el, az: v.az || 0, x0: p[0], x1: p[1] };
  }
  function draw() {
    due = 0;
    if (failed || now.k === null || now.n < 0) { return; }
    var k = now.k, n = now.n, f = now.f;
    // a fractal of the reader's own has no shapes until they are worked out: till then its picture is the coarse
    // shape made in the page, if there is one (live), or empty
    if (live && live.k === now.base && (live.over || !SH[k])) { if (start()) { paintLive(); } else { fail(); } return; }
    if (!SH[k]) { if (start()) { fit(); pen.clearRect(0, 0, cv.width, cv.height); cv.setAttribute('data-shown', ''); cv.setAttribute('data-names', '0'); cv.removeAttribute('data-live'); cv.removeAttribute('data-stood'); } return; }
    block(k).then(function (B) {
      var T = B.table, at, h, F;
      if (now.k !== k || now.n !== n || now.f !== f) { return; }
      if (!start()) { fail(); return; }
      at = frameOf(T);
      if (at === undefined) { return; }
      F = T.frames[at]; h = homeOf(T.views[F[0]]);
      // the eye follows the slide's own until the reader has rotated; what the reader has moved or zoomed stays through
      // the frames of a step and is given up when another step looks elsewhere
      if (!cam.own) { cam.el = h.el; cam.az = h.az; }
      if (placed !== k + ' ' + n) {
        if (!home || home.pxu !== h.pxu || home.x !== h.x || home.y !== h.y || home.t !== h.t) { cam.zoom = 1; cam.sx = 0; cam.sy = 0; cam.st = 0; fly = null; }
        placed = k + ' ' + n;
      }
      home = h; homes = F.length > 2 ? [h, homeOf(T.views[F[2]])] : [h];
      if (cv.style.opacity) { cv.style.opacity = ''; }
      paint(B);
    }, function () { if (!again(k)) { fail(); } });
  }
  function show() { if (!due) { due = window.requestAnimationFrame ? window.requestAnimationFrame(draw) : window.setTimeout(draw, 16); } }
  function fail() {
    failed = true;
    cv.hidden = true; if (note) { note.hidden = true; } if (none) { none.hidden = false; }
    [zoomIn, zoomOut, resetButton, pick].forEach(function (b) { if (b) { b.disabled = true; } });
  }

  // --------------------------------------------------------------------------------------------- the reader's hand
  // The place of space that shows at a point of the page (the nearest surface there), with the pane it shows in:
  // what shows is drawn once more so that every place says how deep it lies, and the point is read. null: nothing there.
  function spot(x0, y0) {
    var r = cv.getBoundingClientRect(), x = (x0 - r.left) * W / r.width, y = (y0 - r.top) * H / r.height, h = null, i, j, u, rr, buf, R, P, px, py, xx, yy, d, best = null, s, mid, q;
    if (!gl || failed || !probeOf || !homes.length || !(r.width > 0)) { return null; }
    for (i = homes.length - 1; i >= 0; i--) { if (x >= homes[i].x0 && x <= homes[i].x1) { h = homes[i]; break; } }
    if (!h) { return null; }
    u = glc.width / W; rr = Math.max(2, Math.round(5 * u)); buf = new Uint8Array((2 * rr + 1) * (2 * rr + 1) * 4);
    px = Math.round(x * u); py = glc.height - 1 - Math.round(y * u);
    if (px - rr < Math.round(h.x0 * u) || py - rr < 0 || px + rr >= Math.round(h.x1 * u) || py + rr >= glc.height) { return null; }
    R = lit(); P = [h.x - cam.sx, h.y - cam.sy, h.t - cam.st]; s = h.pxu * cam.zoom;
    if (!pane(h)) { gl.disable(gl.SCISSOR_TEST); return null; }
    aim(R, P, s, h); probeOf(h);
    gl.readPixels(px - rr, py - rr, 2 * rr + 1, 2 * rr + 1, gl.RGBA, gl.UNSIGNED_BYTE, buf);
    gl.disable(gl.SCISSOR_TEST);
    for (yy = -rr; yy <= rr; yy++) {
      for (xx = -rr; xx <= rr; xx++) {
        j = ((yy + rr) * (2 * rr + 1) + (xx + rr)) * 4;
        if (buf[j + 2] > 127) { continue; }
        d = xx * xx + yy * yy;
        if (!best || d < best[0]) { best = [d, (buf[j] + buf[j + 1] / 255) / 255, xx, yy]; }
      }
    }
    if (!best) { return null; }
    mid = (h.x0 + h.x1) / 2; q = [(x + best[2] / u - mid) / s, (H / 2 - y + best[3] / u) / s, -(2 * best[1] - 1) / DEEP];
    return { h: h, at: [P[0] + R[0] * q[0] + R[3] * q[1] + R[6] * q[2], P[1] + R[1] * q[0] + R[4] * q[1] + R[7] * q[2], P[2] + R[2] * q[0] + R[5] * q[1] + R[8] * q[2]] };
  }
  // a click on a surface: the eye goes to that place and twice as near (with Shift, or the other button: half as near)
  function clicked(x0, y0, out) {
    var S = spot(x0, y0), z;
    show();
    if (!S) { return; }
    z = Math.max(0.3, Math.min(ZOOM_MOST, cam.zoom * (out ? 0.5 : 2)));
    fly = { t0: new Date().getTime(), ms: 450, a: [cam.sx, cam.sy, cam.st, cam.zoom], b: [S.h.x - S.at[0], S.h.y - S.at[1], S.h.t - S.at[2], z] };
    cam.own = true; cv.setAttribute('data-clicked', S.at.map(function (v) { return v.toFixed(4); }).join(' '));
    show();
  }
  function moved(dx, dy, shift) {
    var r = cv.getBoundingClientRect(), u = (W / r.width) / (home ? home.pxu * cam.zoom : 300), R;
    fly = null;
    if (shift) {
      // the picture is moved: the place in the middle goes the other way, across and up the picture
      R = rows(cam.az, cam.el);
      cam.sx += (R[0] * dx - R[3] * dy) * u; cam.sy += (R[1] * dx - R[4] * dy) * u; cam.st += (R[2] * dx - R[5] * dy) * u;
    } else {
      cam.az = cam.az + dx * 0.4; cam.el = Math.max(-89, Math.min(89, cam.el + dy * 0.4));
    }
    cam.own = true; show();
  }
  function zoom(f) { fly = null; cam.zoom = Math.max(0.3, Math.min(ZOOM_MOST, cam.zoom * f)); cam.own = true; show(); }
  cv.addEventListener('pointerdown', function (e) {
    touches[e.pointerId] = [e.clientX, e.clientY];
    try { cv.setPointerCapture(e.pointerId); } catch (x) {}
    var ids = Object.keys(touches);
    if (ids.length === 2) { pinch = { d: Math.hypot(touches[ids[0]][0] - touches[ids[1]][0], touches[ids[0]][1] - touches[ids[1]][1]) }; drag = null; tap = null; }
    else {
      drag = { x: e.clientX, y: e.clientY, shift: e.shiftKey || e.button === 2 || e.button === 1 };
      // a press is a click until it has moved a little way: only then does it rotate or move the picture
      tap = { id: e.pointerId, x: e.clientX, y: e.clientY, t: new Date().getTime(), out: drag.shift };
    }
    e.preventDefault();
  });
  cv.addEventListener('pointermove', function (e) {
    var ids, d;
    if (!touches[e.pointerId]) { return; }
    touches[e.pointerId] = [e.clientX, e.clientY]; ids = Object.keys(touches);
    if (pinch && ids.length === 2) {
      d = Math.hypot(touches[ids[0]][0] - touches[ids[1]][0], touches[ids[0]][1] - touches[ids[1]][1]);
      if (pinch.d > 0 && d > 0) { zoom(d / pinch.d); }
      pinch.d = d;
    } else if (drag) {
      if (tap) { if (Math.hypot(e.clientX - tap.x, e.clientY - tap.y) < 5) { return; } tap = null; drag.x = e.clientX; drag.y = e.clientY; return; }
      moved(e.clientX - drag.x, e.clientY - drag.y, drag.shift); drag.x = e.clientX; drag.y = e.clientY;
    }
  });
  function up(e) {
    var t = tap;
    delete touches[e.pointerId]; drag = null; tap = null; if (Object.keys(touches).length < 2) { pinch = null; }
    if (t && e.type === 'pointerup' && t.id === e.pointerId && new Date().getTime() - t.t < 600) { clicked(t.x, t.y, t.out); }
  }
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('contextmenu', function (e) { e.preventDefault(); });
  cv.addEventListener('wheel', function (e) { if (e.ctrlKey || e.metaKey || e.shiftKey) { e.preventDefault(); zoom(Math.exp(-e.deltaY * 0.0015)); } }, { passive: false });
  function back() { fly = null; cam.own = false; cam.zoom = 1; cam.sx = 0; cam.sy = 0; cam.st = 0; show(); }
  if (zoomIn) { zoomIn.onclick = function () { zoom(1.3); }; }
  if (zoomOut) { zoomOut.onclick = function () { zoom(1 / 1.3); }; }
  if (resetButton) { resetButton.onclick = back; }
  if (pick) { pick.onchange = function () { level = pick.selectedIndex; cv.setAttribute('data-level', String(level)); show(); }; }
  window.addEventListener('resize', function () { show(); });
  if (note) { note.hidden = false; }
  // The slide's script asks for the shapes of a fractal before it plays it (ready), and tells the fractal, the step
  // and the frame that show whenever they change (follow).
  // A slide with ways: has(k, w) says whether the page holds shapes of their own for fractal k in the way w, and
  // way(w) is told the way that is picked: the frame that shows is drawn anew from that way's shapes.
  // A fractal of the reader's own: put(k, shapes) gives its shapes once they are worked out (as SLIDE_SHAPES holds a
  // fractal's: { block, fine }), or takes them away (null): its picture is empty until they are given.
  // live(k, model, over) gives a coarse shape of it that the page made itself (cslide_script.js, cModel: the places
  // p, the way each faces n, the colours c, the triangles i, view: where the picture looks, and stood: how many
  // bulbs stand upright in it). It shows while the
  // page holds no shapes of k (over: also while it does, as long as the reader moves a slider); null takes it away.
  window.SLIDE_SOURCE = {
    ready: function (k) {
      if (!SH[idOf(k)]) { return Promise.resolve(true); }
      var id = idOf(k);
      return block(id).then(function () { if (!start()) { fail(); } return true; }, function () { if (!again(id)) { fail(); } return true; });
    },
    put: function (k, shapes) {
      k = String(k); forget(k); placed = '';
      if (shapes) { SH[k] = shapes; } else { delete SH[k]; }
      show();
    },
    live: function (k, model, over) {
      if (live) { drop(live.buf); }
      live = model ? { k: String(k), p: model.p, n: model.n, c: model.c, i: model.i, view: model.view, stood: model.stood || 0, over: !!over, buf: null } : null;
      show();
    },
    follow: function (k, n, f) { now.base = String(k); now.k = idOf(k); now.n = n; now.f = (typeof f === 'number') ? f : -1; show(); },
    has: function (k, w) { return !!SH[String(k) + 'w' + w]; },
    way: function (w) { way = w; if (now.base !== null) { now.k = idOf(now.base); show(); } }
  };
}());
