(function () {
  // The 3D view of a slide: the shapes of the frame that shows, to be rotated by hand, also while the slide plays.
  // SLIDE_SHAPES: { k: { block: base64 of the deflated bytes } } as cslide.kept_shapes makes them: the length of the
  // table (4 bytes), the table (which shapes each frame has), then the numbers of the shapes.
  // A place of space is (x, y, height): x across the picture, y away from the eye, as the slide's pictures have it.
  var SH = window.SLIDE_SHAPES, doc = document;
  var toggle = doc.getElementById('v3d'), cv = doc.getElementById('pic3d'), flat = doc.getElementById('pic');
  var note = doc.getElementById('note3d'), none = doc.getElementById('none3d');
  var zoomIn = doc.getElementById('v3din'), zoomOut = doc.getElementById('v3dout'), resetButton = doc.getElementById('v3dreset');
  if (!SH || !toggle || !cv) { return; }
  // The shapes are drawn on a canvas of their own, off the page, and each finished picture is copied onto the page's canvas:
  // a 3D canvas standing in a page that is scrolled inside another page was seen to lose its lower edge.
  var glc = doc.createElement('canvas'), pen = null;

  var W = 960, H = 600;                      // the picture's own measure: a unit of space is pxu of these points wide
  var LIGHT = [-0.40, -0.45, 0.80], EYE0 = 38, LIFT = 0.004, NL = String.fromCharCode(10);
  var WALL = [96, 132, 190];
  var gl = null, prog = null, loc = {}, failed = false;
  var on = false, now = { k: null, n: -1, f: -1 }, wanted = null;
  var blocks = {};                           // k -> promise of { table, bytes, keys: [a key solid's buffers], runs: { r: its patches }, marks: buffers of the marks that show }
  var cam = { az: 0, el: EYE0, zoom: 1, sx: 0, sy: 0, st: 0, own: false };     // own: the reader has rotated or moved it
  var home = null, placed = '', due = 0, drag = null, pinch = null, touches = {};

  function rad(d) { return d * Math.PI / 180; }

  // ------------------------------------------------------------------------------------------------ the numbers
  function inflate(b64) {
    var bin = window.atob(b64), n = bin.length, u = new Uint8Array(n), i;
    for (i = 0; i < n; i++) { u[i] = bin.charCodeAt(i); }
    return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer();
  }
  function block(k) {
    if (!blocks[k]) {
      blocks[k] = inflate(SH[k].block).then(function (buf) {
        var u = new Uint8Array(buf), n = u[0] + u[1] * 256 + u[2] * 65536 + u[3] * 16777216;
        return { table: JSON.parse(new TextDecoder('utf-8').decode(u.subarray(4, 4 + n))), bytes: u.subarray(4 + n), keys: [], runs: {}, marks: null };
      });
    }
    return blocks[k];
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
    var T = B.table, list = T.sets[set], hard = new Batch(), soft = new Batch(), round = new Batch(), u = 1 / pxu, i, it, P;
    for (i = 0; i < list.length; i++) {
      it = T.items[list[i]];
      if (it.t === 'm' || it.t === 'n' || !(it.a > 0.02)) { continue; }
      hard.a = soft.a = round.a = Math.round(255 * Math.min(1, it.a));
      if (it.t === 'l') { P = places(B, it.p); if (it.d) { P = along(P, 3 * u); } rod(hard, P, 0.5 * it.w * u, it.c, it.d ? 4 * u : 0); }
      else if (it.t === 'd') { ball(hard, it.p, it.r * u, it.c); if (it.rim) { rod(hard, ringOf(it.p, it.r * u), 1.1 * u, it.rim, 0); } }
      else if (it.t === 'w') { wall(soft, places(B, it.p), it.lo, it.hi, WALL); }
      else if (it.t === 'b') { ball(round, it.p, it.r, it.c, true); }
      else if (it.t === 'f') { P = places(B, it.p); patch(soft, P, it.c); rod(hard, P, 0.5 * it.w * u, it.c, 0); }
    }
    return { id: set + ' ' + pxu, hard: ofBatch(hard), soft: ofBatch(soft), round: ofBatch(round) };
  }
  // a small level ring round a dot that has a rim of another colour
  function ringOf(c, r) {
    var out = [], i, a;
    for (i = 0; i <= 24; i++) { a = 2 * Math.PI * i / 24; out.push(c[0] + r * Math.cos(a), c[1] + r * Math.sin(a), c[2]); }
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
      '  gl_Position = vec4(q.x * size.x, q.y * size.y, -q.z * 0.16 - lift, 1.0); }'].join(NL);
    fs = ['#version 300 es', 'precision mediump float;', 'in vec3 vn; in vec4 vc;', 'uniform vec3 light; uniform float lz; uniform float alpha; uniform float plain;', 'out vec4 o;',
      'void main() { vec3 n = normalize(vn); if (n.z < 0.0) { n = -n; }',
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
    sh = ['R', 'pivot', 'size', 'lift', 'light', 'lz', 'alpha', 'plain', 'wts', 'whole'];
    sh.forEach(function (name) { loc[name] = gl.getUniformLocation(prog, name); });
    loc.ps = [0, 1, 2, 3]; loc.ns = [4, 5, 6, 7]; loc.p = 0; loc.n = 4; loc.c = 8;
    glc.addEventListener('webglcontextlost', function (e) { e.preventDefault(); blocks = {}; gl = null; prog = null; });
    glc.addEventListener('webglcontextrestored', function () { if (on) { show(); } });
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
  function paint(B) {
    var T = B.table, f = frameOf(T), F, list, R, R0, L, s, i, it, run, mk, lz, id, w;
    if (!gl || f === undefined) { return; }
    F = T.frames[f]; list = T.sets[F[1]];
    fit(); gl.viewport(0, 0, glc.width, glc.height); gl.clearColor(1, 1, 1, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.useProgram(prog);
    R = rows(cam.az, cam.el); R0 = rows(0, EYE0); lz = LIGHT[2] / Math.sqrt(LIGHT[0] * LIGHT[0] + LIGHT[1] * LIGHT[1] + LIGHT[2] * LIGHT[2]);
    L = norm([R0[0] * LIGHT[0] + R0[1] * LIGHT[1] + R0[2] * LIGHT[2], R0[3] * LIGHT[0] + R0[4] * LIGHT[1] + R0[5] * LIGHT[2], R0[6] * LIGHT[0] + R0[7] * LIGHT[1] + R0[8] * LIGHT[2]]);
    s = home.pxu * cam.zoom;
    gl.uniformMatrix3fv(loc.R, true, new Float32Array(R));
    gl.uniform3f(loc.pivot, home.x - cam.sx, home.y - cam.sy, home.t - cam.st);
    gl.uniform2f(loc.size, s / (W / 2), s / (H / 2));
    gl.uniform3f(loc.light, L[0], L[1], L[2]); gl.uniform1f(loc.lz, lz);
    gl.uniform1f(loc.alpha, 1); gl.uniform1f(loc.plain, 0); gl.uniform1f(loc.lift, 0); gl.disable(gl.BLEND); gl.depthMask(true);
    gl.uniform2f(loc.whole, 1 / T.scale, T.shift);
    for (i = 0; i < list.length; i++) {
      it = T.items[list[i]];
      if (it.t !== 'm') { continue; }
      run = runOf(B, it.r, it.k[0]); w = it.w;
      gl.bindVertexArray(blendOf(B, run, it.k)); gl.uniform4f(loc.wts, w[0], w[1] || 0, w[2] || 0, w[3] || 0);
      gl.drawElements(gl.TRIANGLES, run.count, gl.UNSIGNED_INT, 0);
    }
    gl.uniform4f(loc.wts, 1, 0, 0, 0); gl.uniform2f(loc.whole, 1, 0);
    id = F[1] + ' ' + home.pxu;
    if (!B.marks || B.marks.id !== id) {
      if (B.marks) { drop(B.marks.hard); drop(B.marks.soft); drop(B.marks.round); }
      B.marks = marks(B, F[1], home.pxu);
    }
    mk = B.marks;
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    // lines, dots and filled circles are drawn a little toward the eye, so that one lying on a surface is not lost in it
    gl.uniform1f(loc.lift, LIFT);
    if (mk.hard) { gl.uniform1f(loc.plain, 0.75); gl.bindVertexArray(mk.hard.vao); gl.drawElements(gl.TRIANGLES, mk.hard.count, gl.UNSIGNED_INT, 0); }
    // a sphere after them: what stands inside it (its middle, the line to its point) is seen through it
    gl.uniform1f(loc.lift, 0);
    if (mk.round) { gl.uniform1f(loc.plain, 0.1); gl.bindVertexArray(mk.round.vao); gl.drawElements(gl.TRIANGLES, mk.round.count, gl.UNSIGNED_INT, 0); }
    gl.uniform1f(loc.lift, LIFT);
    if (mk.soft) {
      gl.depthMask(false);
      gl.uniform1f(loc.alpha, 0.34); gl.uniform1f(loc.plain, 0.6);
      gl.bindVertexArray(mk.soft.vao); gl.drawElements(gl.TRIANGLES, mk.soft.count, gl.UNSIGNED_INT, 0);
      gl.depthMask(true);
    }
    gl.disable(gl.BLEND);
    gl.bindVertexArray(null);
    pen.drawImage(glc, 0, 0);
    names(T, list);
    cv.setAttribute('data-shown', now.k + ' ' + now.n); cv.setAttribute('data-frame', String(f));
  }
  // the labels of the frame, as its picture has them: a thin line to the thing and the words on white beside the
  // line's end. They are placed for the picture's own eye, so they show only while the reader has not rotated, moved or zoomed
  function names(T, list) {
    var u = cv.width / W, i, it, tw, x, size = 24 * u, n = 0;
    if (cam.own || cam.zoom !== 1 || cam.sx !== 0 || cam.sy !== 0 || cam.st !== 0) { cv.setAttribute('data-names', '0'); return; }
    pen.save();
    pen.font = size + 'px ' + (window.getComputedStyle(doc.body).fontFamily || 'sans-serif'); pen.textBaseline = 'middle';
    for (i = 0; i < list.length; i++) {
      it = T.items[list[i]];
      if (it.t !== 'n' || !(it.a > 0)) { continue; }
      pen.globalAlpha = Math.min(1, it.a);
      pen.strokeStyle = 'rgb(110,114,120)'; pen.lineWidth = 1.4 * u;
      pen.beginPath(); pen.moveTo(it.f[0] * u, it.f[1] * u); pen.lineTo(it.o[0] * u, it.o[1] * u); pen.stroke();
      tw = pen.measureText(it.x).width; x = it.s === 'l' ? it.o[0] * u + 6 * u : it.o[0] * u - 6 * u - tw;
      pen.fillStyle = '#fff'; pen.fillRect(x - 4 * u, it.o[1] * u - size * 0.62, tw + 8 * u, size * 1.24);
      pen.fillStyle = 'rgb(31,35,40)'; pen.fillText(it.x, x, it.o[1] * u);
      n++;
    }
    pen.restore();
    cv.setAttribute('data-names', String(n));
  }
  // where a frame's own picture looks: the place of space that stands in the middle of the picture, and its measure
  function homeOf(v) {
    var e = rad(v.el), dx = v.mid[0] - W / 2, dy = v.mid[1] - H / 2, t = Math.abs(Math.cos(e)) > 0.2 ? dy / (v.pxu * Math.cos(e)) : 0;
    return { pxu: v.pxu, x: v.xc - dx / v.pxu, y: Math.abs(Math.cos(e)) > 0.2 ? v.yc : v.yc + dy / v.pxu, t: t, el: v.el };
  }
  function draw() {
    due = 0;
    if (!on || now.k === null || now.n < 0) { return; }
    var k = now.k, n = now.n, f = now.f;
    block(k).then(function (B) {
      var T = B.table, at, h;
      if (!on || now.k !== k || now.n !== n || now.f !== f) { return; }
      if (!start()) { fail(); return; }
      at = frameOf(T);
      if (at === undefined) { return; }
      h = homeOf(T.views[T.frames[at][0]]);
      // the eye follows the slide's own until the reader has rotated; what the reader has moved or zoomed stays through
      // the frames of a step and is given up when another step looks elsewhere
      if (!cam.own) { cam.el = h.el; cam.az = 0; }
      if (placed !== k + ' ' + n) {
        if (!home || home.pxu !== h.pxu || home.x !== h.x || home.y !== h.y || home.t !== h.t) { cam.zoom = 1; cam.sx = 0; cam.sy = 0; cam.st = 0; }
        placed = k + ' ' + n;
      }
      home = h;
      paint(B);
    }, fail);
  }
  function show() { if (!due) { due = window.requestAnimationFrame ? window.requestAnimationFrame(draw) : window.setTimeout(draw, 16); } }
  function fail() {
    failed = true; on = false; toggle.setAttribute('aria-pressed', 'false'); toggle.disabled = true;
    cv.hidden = true; if (note) { note.hidden = true; } if (none) { none.hidden = false; } tools(false);
    if (flat) { flat.style.visibility = ''; }
  }
  function tools(there) {
    [zoomIn, zoomOut, resetButton].forEach(function (b) { if (b) { b.hidden = !there; } });
  }
  function setOn(to) {
    on = to && !failed;
    toggle.setAttribute('aria-pressed', on ? 'true' : 'false');
    cv.hidden = !on; if (note) { note.hidden = !on; } tools(on);
    if (flat) { flat.style.visibility = on ? 'hidden' : ''; }
    if (on) { show(); }
  }

  // --------------------------------------------------------------------------------------------- the reader's hand
  function moved(dx, dy, shift) {
    var r = cv.getBoundingClientRect(), u = (W / r.width) / (home ? home.pxu * cam.zoom : 300), R;
    if (shift) {
      // the picture is moved: the place in the middle goes the other way, across and up the picture
      R = rows(cam.az, cam.el);
      cam.sx += (R[0] * dx - R[3] * dy) * u; cam.sy += (R[1] * dx - R[4] * dy) * u; cam.st += (R[2] * dx - R[5] * dy) * u;
    } else {
      cam.az = cam.az + dx * 0.4; cam.el = Math.max(-89, Math.min(89, cam.el + dy * 0.4));
    }
    cam.own = true; show();
  }
  function zoom(f) { cam.zoom = Math.max(0.3, Math.min(40, cam.zoom * f)); cam.own = true; show(); }
  cv.addEventListener('pointerdown', function (e) {
    touches[e.pointerId] = [e.clientX, e.clientY];
    try { cv.setPointerCapture(e.pointerId); } catch (x) {}
    var ids = Object.keys(touches);
    if (ids.length === 2) { pinch = { d: Math.hypot(touches[ids[0]][0] - touches[ids[1]][0], touches[ids[0]][1] - touches[ids[1]][1]) }; drag = null; }
    else { drag = { x: e.clientX, y: e.clientY, shift: e.shiftKey || e.button === 2 || e.button === 1 }; }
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
    } else if (drag) { moved(e.clientX - drag.x, e.clientY - drag.y, drag.shift); drag.x = e.clientX; drag.y = e.clientY; }
  });
  function up(e) { delete touches[e.pointerId]; drag = null; if (Object.keys(touches).length < 2) { pinch = null; } }
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('contextmenu', function (e) { e.preventDefault(); });
  cv.addEventListener('dblclick', function () { back(); });
  cv.addEventListener('wheel', function (e) { if (e.ctrlKey || e.metaKey || e.shiftKey) { e.preventDefault(); zoom(Math.exp(-e.deltaY * 0.0015)); } }, { passive: false });
  function back() { cam.own = false; cam.zoom = 1; cam.sx = 0; cam.sy = 0; cam.st = 0; show(); }
  toggle.onclick = function () { setOn(!on); };
  if (zoomIn) { zoomIn.onclick = function () { zoom(1.3); }; }
  if (zoomOut) { zoomOut.onclick = function () { zoom(1 / 1.3); }; }
  if (resetButton) { resetButton.onclick = back; }
  window.addEventListener('resize', function () { if (on) { show(); } });
  // the 3D view follows the picture: the fractal, the step and the frame that show
  if (typeof window.SLIDE_FOLLOW === 'function') {
    window.SLIDE_FOLLOW(function (k, n, f) { now.k = String(k); now.n = n; now.f = (typeof f === 'number') ? f : -1; if (on) { show(); } });
  }
  tools(false);
}());
