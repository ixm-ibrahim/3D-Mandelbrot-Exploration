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
  // In the tool's build the finer solids lie in files beside the page as well, cut into tiles (cslide.py, the tiles
  // of the finer solids): SLIDE_SHAPES holds for a fractal, in place of fine, tiles: { from: the name of the list of
  // the fractal's tiles, g1: { a frame a step ends on: [its solids, as numbers of that list] }, g4: the same for the
  // solids of the grid four times as fine }. The list: { files: [names], solids: [[a tile: the number of its file,
  // where its bytes begin there, then its row as cslide.tiles_of gives it, and where the tool's build gives them
  // (build.py, SIDED) the box of its upper side and of its lower side, each by itself]] }. The menu's second choice shows the
  // tiles of g1, all of the frame's; its third the tiles of g4 that lie in what the reader looks at, as soon as
  // those are few enough for the card (TILE_MOST places): while they are read, those that are there show over the
  // second choice's, and until the reader is near enough the second choice's show alone. Where the tiles in view stay
  // too many (solids that lie in one another, a tile that holds two far sides), from ZOOM_NEAR on those of them that
  // a surface of the second choice's tiles hides are left out (veiled), and if they are still too many, those nearest
  // the picture's middle show, as many as the card takes, over the second choice's.
  // as cslide.kept_shapes and cslide.kept_fine make them: the length of the table (4 bytes), the table (which shapes
  // each frame has), then the numbers of the shapes.
  // A place of space is (x, y, height): x across the picture, y away from the eye, as the slide's pictures have it.
  var SH = window.SLIDE_SHAPES, doc = document;
  var cv = doc.getElementById('pic3d');
  var note = doc.getElementById('note3d'), none = doc.getElementById('none3d');
  var zoomIn = doc.getElementById('v3din'), zoomOut = doc.getElementById('v3dout'), resetButton = doc.getElementById('v3dreset'), pick = doc.getElementById('v3dres');
  var fineButton = doc.getElementById('v3dfine'), fineNote = doc.getElementById('fine3d');
  if (!SH || !cv) { return; }
  // The shapes are drawn on a canvas of their own, off the page, and each finished picture is copied onto the page's canvas:
  // a 3D canvas standing in a page that is scrolled inside another page was seen to lose its lower edge.
  var glc = doc.createElement('canvas'), pen = null;

  var W = 960, H = 600;                      // the picture's own measure: a unit of space is pxu of these points wide
  var LIGHT = [-0.40, -0.45, 0.80], EYE0 = 38, LIFT = 0.004, NL = String.fromCharCode(10);
  var WALL = [96, 132, 190], EDGE = [104, 134, 186];
  var DEEP = 0.16;                           // a unit of space toward the eye is this much of the card's depth
  var ZOOM_MOST = 120;                       // how many times nearer than the slide's own picture the reader can come
  var ZOOM_ON = 24;                          // ... and how many times nearer than where a view was sharpened, once it is (see sharp)
  var ZOOM_DEEPEST = 30000;                  // ... at the very most
  var GHOST = 0.5;                           // how strong a line or dot shows where a solid hides it, if it is one that is seen through
  var TILE_MOST = 8000000;                   // the finest solids show once the tiles the reader looks at hold no more places than this
  var ZOOM_NEAR = 8;                         // ... or, from so many times nearer on, those of them nearest the picture's middle that hold so many
  var VEIL = 256;                            // ... and for that the tiles no surface hides are found in a small picture, so many places across (see veiled)
  var VEIL_BACK = 0.006;                     // ... in which a tile less than this far behind the nearest surface still counts as seen (units of space)
  var TILE_KEEP = 14000000;                  // the card keeps at most this many places of tiles (those that show, and those last shown)
  var TILE_WAIT = 140;                       // the tiles the reader looks at are read once the picture has stood still for so many ms
  var TILE_EVEN = { 1: 2, 4: 4 };            // the way a tile's places face is evened out over so many places round each, by the tiles' grid (see built)
  var TILE_UNDER = 0.0012;                   // while the finest tiles are read, those that are there show over the others, which are set back by this much of the card's depth
  var gl = null, prog = null, loc = {}, failed = false;
  var now = { k: null, n: -1, f: -1, base: null };      // k: whose shapes show (a fractal, or a fractal in another way); base: the fractal
  var way = 1;                               // the way of standing a bulb upright that is picked (a slide with ways)
  function idOf(k) { var id = String(k) + 'w' + way; return (way > 1 && SH[id]) ? id : String(k); }
  var blocks = {};                           // k -> promise of { table, bytes, keys: [a key solid's buffers], runs: { r: its patches }, marks: buffers of the marks that show, anch: where the labels point }
  var fines = {}, fineNow = {};              // k and the choice -> the finer solids: the promise of them, and they themselves once unpacked
  var ages = {};                             // k -> how often the shapes of k have been replaced by other shapes (a fractal of the reader's own)
  var level = pick ? Math.max(0, pick.selectedIndex) : 0;     // the choice of the Resolution menu: 0 the solids the slide plays with
  // The menu's choice of the finest grid's tiles (the menu's data-finest: its place among the choices) is offered for
  // the shapes that have such tiles. For another shape of a slide in the tool (another choice of the slide's menus) it
  // is greyed and the choice before it shows; what the reader chose is kept and comes back with a shape that has them.
  // Where another tool holds them (the shape's tiles.away4: that tool's address, ending in this slide and these
  // choices; SLIDE_DATA.away4says: the words of the way there) the choice is marked and not greyed: picking it shows
  // the way there, a link under the menus, and the menu stays on the choice whose picture shows.
  // (The page opens with the choice named at the end of its address: r=2.)
  // A slide that opens on the finest choice by itself (OPENS_WITH) has not been asked for it: where another tool holds
  // them it shows the choice before and no way there, until the reader picks the choice (byReader: the reader, or
  // the page's address, named a choice).
  var byReader = false;
  var finestAt = pick && pick.getAttribute('data-finest') !== null ? Number(pick.getAttribute('data-finest')) : -1, offered = null;
  var finestWord = finestAt >= 1 ? pick.options[finestAt].textContent : '', FOUT = (window.SLIDE_DATA && window.SLIDE_DATA.away4says) || null;
  (function () {
    var m;
    try { m = /[#&]r=([0-9])/.exec(window.location.hash || ''); } catch (e) { m = null; }
    if (m && pick && Number(m[1]) < pick.options.length) { pick.selectedIndex = Number(m[1]); level = Number(m[1]); byReader = true; }
  }());
  var wish = level;
  function away4(k) { var Tk = SH[k] && SH[k].tiles; return FOUT && Tk && !Tk.g4 && Tk.away4 ? String(Tk.away4) : ''; }
  // the way to the tool that holds the finest solids of the shapes k (null: no way shows)
  function finestOut(k) {
    var p = doc.getElementById('finestout'), a, row;
    if (k === null) { if (p) { p.hidden = true; } return; }
    if (!p) {
      p = doc.createElement('p'); p.id = 'finestout'; p.className = 'status'; p.appendChild(doc.createTextNode(''));
      a = doc.createElement('a'); a.target = '_blank'; a.rel = 'noopener'; p.appendChild(a);
      row = pick.parentNode.parentNode; if (row.parentNode.className === 'top') { row = row.parentNode; }
      row.parentNode.insertBefore(p, row.nextSibling);
    }
    p.firstChild.nodeValue = String(FOUT[0]) + ' ';
    a = p.getElementsByTagName('a')[0]; a.href = away4(k); a.textContent = String(FOUT[1]);
    p.hidden = false;
  }
  function offer(k) {
    var Tk = SH[k] && SH[k].tiles, has, out, o;
    // (shapes that lie in a file beside the page bring their tiles with them: until they are read nothing is known)
    if (finestAt < 1 || offered === k || (SH[k] && SH[k].from && !SH[k].block)) { return; }
    offered = k; finestOut(null);
    if (!Tk || !Tk.from) {                       // a page by itself, a fractal of the reader's own (its live view has no shape here at all): no tiles, the menu is as it was made
      o = pick.options[finestAt];
      if (o.disabled || o.textContent !== finestWord) {        // (after a shape whose choice was greyed or led elsewhere)
        o.disabled = false; o.textContent = finestWord; level = wish;
        if (pick.selectedIndex !== level) { pick.selectedIndex = level; }
        cv.setAttribute('data-level', String(level));
      }
      return;
    }
    has = !!Tk.g4; out = !has && away4(k) !== ''; o = pick.options[finestAt];
    o.disabled = !has && !out; o.textContent = out ? finestWord + ' ' + String.fromCharCode(8599) : finestWord;
    level = has || wish < finestAt ? wish : finestAt - 1;
    if (pick.selectedIndex !== level) { pick.selectedIndex = level; }
    cv.setAttribute('data-level', String(level));
    if (out && byReader && wish >= finestAt) { finestOut(k); }
  }
  var cam = { az: 0, el: EYE0, zoom: 1, sx: 0, sy: 0, st: 0, own: false };     // own: the reader has rotated or moved it
  var home = null, homes = [], placed = '', due = 0, drag = null, pinch = null, touches = {}, stamp = 0;
  var live = null;                           // a fractal of the reader's own, coarse and at once (see live below): { k, p, n, c, i, view, over, buf }
  var probeOf = null;                        // draws what shows into a pane so that every place says how deep it lies (see spot)
  var fly = null;                            // the eye on its way to a place the reader clicked: { t0, ms, a: [sx, sy, st, zoom] it leaves, b: where it comes to }
  var tap = null;                            // a press that has not moved yet: let go at once, it is a click
  // A view that is sharpened: the tool the page stands in works the solids out anew for the part of them that shows,
  // from a grid many times as fine (slides/zoom.py, in Python that runs in the tool's page), and that part shows in
  // place of the solids, as tiles, until the reader asks for the slide's own view again or another frame shows.
  var sharp = null;                          // { k, f, tiles, fine, zoom: how near the reader was } while such a part shows
  var sharpAsk = null;                       // what is being worked out: { id, k, f, zoom, said }
  var sharpTool = null;                      // the tool, once it says it has Python: { ask(question) }
  var sharpN = 0, sharpNow = null, sharpWhy = '', deepNow = [0.16, 0], shownF = -1;
  // home: where the frame's own picture looks. A frame may be split into two views side by side (panes), which show
  // the same shapes: homes has one for each, home is the first. What the reader rotates, moves or zooms goes for both.

  function rad(d) { return d * Math.PI / 180; }

  // ------------------------------------------------------------------------------------------------ the numbers
  // The bytes a text stands for. A text that begins with a tilde is written 13 bits to two letters of 91 (the built
  // tool: dense.py, 7.7% shorter than base64); any other is base64 (a slide's page by itself).
  var DENSE91 = null;                  // (build.py looks for this name before it writes a page's blocks the tight way)
  function bytesOf(text) {
    var s, n, u, i, o = 0, acc = 0, nb = 0, L, v;
    if (text.charCodeAt(0) !== 126) {
      s = window.atob(text); n = s.length; u = new Uint8Array(n);
      for (i = 0; i < n; i++) { u[i] = s.charCodeAt(i); }
      return u;
    }
    if (!DENSE91) { DENSE91 = new Uint8Array(128); for (i = 33, v = 0; i < 127; i++) { if (i !== 34 && i !== 60 && i !== 92) { DENSE91[i] = v++; } } }
    L = text.length - 1; u = new Uint8Array(Math.floor(((L >> 1) * 13 + (L & 1) * 6) / 8));
    for (i = 1; i + 1 <= L; i += 2) {
      acc |= (DENSE91[text.charCodeAt(i)] + 91 * DENSE91[text.charCodeAt(i + 1)]) << nb; nb += 13;
      while (nb >= 8) { u[o++] = acc & 255; acc >>>= 8; nb -= 8; }
    }
    if (L & 1) { acc |= DENSE91[text.charCodeAt(L)] << nb; nb += 6; while (nb >= 8) { u[o++] = acc & 255; acc >>>= 8; nb -= 8; } }
    return u;
  }
  function inflate(b64) {
    return new Response(new Blob([bytesOf(b64)]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer();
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
  // the one thing the page reads: a file beside it (its name: letters, digits, points and hyphens, .json or .txt)
  function read(name) {
    if (!/^[A-Za-z0-9.-]+[.](json|txt)$/.test(name)) { return Promise.reject(new Error('not a file beside the page')); }
    return window.fetch(name).then(function (r) { if (!r.ok) { throw new Error('not read'); } return r; });
  }
  function whole(k) {
    var S = SH[k];
    if (!S.from || S.block) { return Promise.resolve(S); }
    if (!asked[k]) {
      tries[k] = (tries[k] || 0) + 1;
      if (now.k === k) { cv.style.opacity = '0.55'; }
      asked[k] = read(S.from).then(function (r) { return r.json(); }).then(function (J) {
        if (!J || typeof J.block !== 'string') { throw new Error('not shapes'); }
        S.block = J.block; S.fine = J.fine || []; S.under = J.under; if (J.tiles) { S.tiles = J.tiles; } return S;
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

  // ---------------------------------------------------------------------------------------------------- the tiles
  // The finer solids of the tool, in files beside the page (see above). stores: the name of a list of tiles -> what
  // is read of it: I its list, tiles: { 'solid tile': a tile }, lists: the tiles of a frame, once found.
  // A tile: row (its row in the list), box (the box of space it lies in), sides (the boxes of its upper and its lower
  // side, where the list gives them: else null), places (how many the card holds for it),
  // state (0 not read, 1 being read, 2 on the card), stamp (the last picture it showed in), and once on the card
  // vao, count (for its upper and its lower side) and the buffers b.
  var stores = {}, askTimer = 0, asking = null;
  function store(name) {
    var S = stores[name];
    if (!S) { S = stores[name] = { I: null, index: null, tiles: {}, lists: {}, tries: 0 }; }
    if (!S.I && !S.index && S.tries < MOST) {
      S.tries++;
      S.index = read(name).then(function (r) { return r.json(); }).then(function (J) {
        if (!J || !J.files || !J.solids) { throw new Error('not tiles'); }
        S.I = J; show();
      });
      S.index.then(null, function () { S.index = null; if (S.tries < MOST) { window.setTimeout(show, 2500); } });
    }
    return S;
  }
  // the tiles of the solids `ids` of a list (found once for a frame: `key`)
  function tilesOf(S, key, ids, grid) {
    var out = S.lists[key], i, j, rows, id, T, r;
    if (out) { return out; }
    out = [];
    for (i = 0; i < ids.length; i++) {
      rows = S.I.solids[ids[i]] || [];
      for (j = 0; j < rows.length; j++) {
        id = ids[i] + ' ' + j; T = S.tiles[id]; r = rows[j];
        // (org: the tile's least place, in whole steps of its scale: see the vertex shader)
        if (!T) { T = S.tiles[id] = { row: r, box: r.slice(8, 14), sides: r.length >= 29 ? [r.slice(17, 23), r.slice(23, 29)] : null, org: [Math.round(r[8] * r[7]), Math.round(r[9] * r[7]), Math.round(r[10] * r[7])], even: TILE_EVEN[grid] || 0, places: r[5] * ((r[6] & 1) ? 1 : 2), state: 0, stamp: 0, fails: 0 }; }
        out.push(T);
      }
    }
    S.lists[key] = out;
    return out;
  }
  function inflated(u) { return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer(); }
  // tiles are read: each file once for all the tiles asked of it, and each tile is put on the card as soon as it is unpacked
  function load(S, list) {
    var by = {};
    list.forEach(function (T) { if (T.state === 0 && T.fails < MOST) { T.state = 1; (by[T.row[0]] = by[T.row[0]] || []).push(T); } });
    Object.keys(by).forEach(function (no) {
      read(String(S.I.files[no])).then(function (r) { return r.text(); }).then(function (text) {
        // (a file of tiles is text: its bytes in base64, or written the tight way)
        var u = bytesOf(text);
        return Promise.all(by[no].map(function (T) {
          return inflated(u.subarray(T.row[1], T.row[1] + T.row[16])).then(function (raw) { if (T.state === 1 && gl) { built(T, new Uint8Array(raw)); } else if (T.state === 1) { T.state = 0; } });
        }));
      }).then(function () { trim(); show(); }, function () {
        var more = false;
        by[no].forEach(function (T) { if (T.state === 1) { T.state = 0; T.fails++; more = more || T.fails < MOST; } });
        if (more) { window.setTimeout(show, 2500); }
      });
    });
  }
  // the tiles of `list` that are not read are asked for: at once, or (wait) when the picture has stood still a moment
  function ask(S, list, wait) {
    var miss = list.filter(function (T) { return T.state === 0 && T.fails < MOST; });
    if (!miss.length) { return; }
    if (!wait) { load(S, miss); return; }
    asking = { S: S, list: miss };
    if (askTimer) { window.clearTimeout(askTimer); }
    askTimer = window.setTimeout(function () { var a = asking; askTimer = 0; asking = null; if (a) { load(a.S, a.list); } }, TILE_WAIT);
  }
  // a tile's bytes -> its buffers on the card (see cslide.py, the tiles of the finer solids)
  function built(T, by) {
    var r = T.row, nr = r[2], nc = r[3], ring = r[4], nv = r[5], fl = r[6], mirror = fl & 1, nq = (nr - 1) * (nc - 1), ns = mirror ? 1 : 2;
    var at = 0, need = 0, ok = [0, 0], col, i, j, s, q, v = 0, a, b, c, d, n, idx, P, P0 = null, N, F, C, I, used, cl, x1, y1, z1, x2, y2, z2, nx, ny, nz, l, draw, four, t, same = false, first = null;
    var top = ring & 1, left = (ring >> 1) & 1, bottom = (ring >> 2) & 1, right = (ring >> 3) & 1;
    var across, down, G, pass, e, u, w, sx, sy, sz;
    at = (nr * nc + 7) >> 3; ok[0] = at; at += (nq + 7) >> 3;
    if (fl & 2) { ok[1] = ok[0]; } else { ok[1] = at; at += (nq + 7) >> 3; }
    col = at; at += nq;
    idx = new Int32Array(nr * nc);
    for (i = 0; i < nr * nc; i++) { idx[i] = bit(by, need, i) ? v++ : -1; }
    if (v !== nv) { throw new Error('a tile that is not whole'); }
    C = new Uint8Array(nv * 4);
    T.vao = []; T.count = []; T.b = [];
    for (s = 0; s < ns; s++) {
      P = new Uint16Array(nv * 3);
      for (i = 0; i < 3; i++) {
        if (s === 1 && i === 2 && (fl & 4)) { for (j = 0; j < nv; j++) { P[j * 3 + 2] = P0[j * 3 + 2]; } continue; }
        n = 0;
        for (j = 0; j < nv; j++) { n = (n + by[at + j] + by[at + nv + j] * 256) & 65535; P[j * 3 + i] = n; }
        at += 2 * nv;
      }
      if (s === 0) { P0 = P; }
      // (where the lower side has the upper side's patches, the one list of them serves both)
      F = new Float32Array(nv * 3); same = s === 1 && (fl & 2); if (!same) { I = new Uint16Array(nq * 6); used = 0; }
      across = new Uint8Array(nr * nc); down = new Uint8Array(nr * nc);          // a grid place and the next one across / down are joined by a patch
      for (i = 0; i < nr - 1; i++) {
        for (j = 0; j < nc - 1; j++) {
          q = i * (nc - 1) + j;
          if (!bit(by, ok[s], q)) { continue; }
          a = idx[i * nc + j]; b = idx[i * nc + j + 1]; c = idx[(i + 1) * nc + j]; d = idx[(i + 1) * nc + j + 1];
          if (a < 0 || b < 0 || c < 0 || d < 0) { continue; }
          // the way a patch faces goes to its four places, also from the patches of the ring, which are not drawn
          x1 = P[d * 3] - P[a * 3]; y1 = P[d * 3 + 1] - P[a * 3 + 1]; z1 = P[d * 3 + 2] - P[a * 3 + 2]; x2 = P[c * 3] - P[b * 3]; y2 = P[c * 3 + 1] - P[b * 3 + 1]; z2 = P[c * 3 + 2] - P[b * 3 + 2];
          nx = y1 * z2 - z1 * y2; ny = z1 * x2 - x1 * z2; nz = x1 * y2 - y1 * x2;
          if (s === 1) { nx = -nx; ny = -ny; nz = -nz; }
          four = [a, b, c, d];
          for (t = 0; t < 4; t++) { F[four[t] * 3] += nx; F[four[t] * 3 + 1] += ny; F[four[t] * 3 + 2] += nz; }
          across[i * nc + j] = 1; across[(i + 1) * nc + j] = 1; down[i * nc + j] = 1; down[i * nc + j + 1] = 1;
          draw = i >= top && i < nr - 1 - bottom && j >= left && j < nc - 1 - right;
          if (!draw || same) { continue; }
          I[used * 6] = a; I[used * 6 + 1] = b; I[used * 6 + 2] = c; I[used * 6 + 3] = b; I[used * 6 + 4] = d; I[used * 6 + 5] = c; used++;
          cl = T.cols[by[col + q]] || T.cols[0];
          for (t = 0; t < 4; t++) { v = four[t] * 4; C[v] = cl[0]; C[v + 1] = cl[1]; C[v + 2] = cl[2]; C[v + 3] = 255; }
        }
      }
      // The places are whole numbers, a few to a grid step, so the way a patch faces is a little off, in a pattern
      // that shows as thin lines where the light grazes a surface. The way a place faces is therefore evened out:
      // some times over, each place takes the mean of itself and the places a patch joins it to.
      for (i = 0; i < nv; i++) {
        l = Math.sqrt(F[i * 3] * F[i * 3] + F[i * 3 + 1] * F[i * 3 + 1] + F[i * 3 + 2] * F[i * 3 + 2]) || 1;
        F[i * 3] /= l; F[i * 3 + 1] /= l; F[i * 3 + 2] /= l;
      }
      for (pass = 0; pass < T.even; pass++) {
        G = new Float32Array(nv * 3);
        for (i = 0; i < nr; i++) {
          for (j = 0; j < nc; j++) {
            e = i * nc + j; v = idx[e];
            if (v < 0) { continue; }
            sx = F[v * 3]; sy = F[v * 3 + 1]; sz = F[v * 3 + 2];
            if (j + 1 < nc && across[e]) { u = idx[e + 1]; sx += F[u * 3]; sy += F[u * 3 + 1]; sz += F[u * 3 + 2]; }
            if (j > 0 && across[e - 1]) { u = idx[e - 1]; sx += F[u * 3]; sy += F[u * 3 + 1]; sz += F[u * 3 + 2]; }
            if (i + 1 < nr && down[e]) { u = idx[e + nc]; sx += F[u * 3]; sy += F[u * 3 + 1]; sz += F[u * 3 + 2]; }
            if (i > 0 && down[e - nc]) { u = idx[e - nc]; sx += F[u * 3]; sy += F[u * 3 + 1]; sz += F[u * 3 + 2]; }
            l = Math.sqrt(sx * sx + sy * sy + sz * sz) || 1;
            G[v * 3] = sx / l; G[v * 3 + 1] = sy / l; G[v * 3 + 2] = sz / l;
          }
        }
        F = G;
      }
      N = new Int8Array(nv * 4);
      for (i = 0; i < nv; i++) { N[i * 4] = Math.round(127 * F[i * 3]); N[i * 4 + 1] = Math.round(127 * F[i * 3 + 1]); N[i * 4 + 2] = Math.round(127 * F[i * 3 + 2]); }
      T.b.push([P, N, same ? null : I.subarray(0, used * 6)]); T.count.push(used * 6);
    }
    // (the colours are the same on both sides; the buffers are made when all the numbers are there)
    c = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, c); gl.bufferData(gl.ARRAY_BUFFER, C, gl.STATIC_DRAW);
    T.b = T.b.map(function (e) {
      var o = {}, vao = gl.createVertexArray();
      gl.bindVertexArray(vao);
      o.p = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, o.p); gl.bufferData(gl.ARRAY_BUFFER, e[0], gl.STATIC_DRAW);
      gl.enableVertexAttribArray(loc.ps[0]); gl.vertexAttribPointer(loc.ps[0], 3, gl.UNSIGNED_SHORT, false, 0, 0);
      o.n = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, o.n); gl.bufferData(gl.ARRAY_BUFFER, e[1], gl.STATIC_DRAW);
      gl.enableVertexAttribArray(loc.ns[0]); gl.vertexAttribPointer(loc.ns[0], 3, gl.BYTE, true, 4, 0);
      gl.bindBuffer(gl.ARRAY_BUFFER, c); gl.enableVertexAttribArray(loc.c); gl.vertexAttribPointer(loc.c, 4, gl.UNSIGNED_BYTE, true, 0, 0);
      if (e[2]) { o.i = first = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, o.i); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, e[2], gl.STATIC_DRAW); }
      else { o.i = null; gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, first); }
      gl.bindVertexArray(null);
      T.vao.push(vao);
      return o;
    });
    T.c = c; T.state = 2; T.stamp = stamp;
  }
  function unbuilt(T) {
    if (T.state !== 2) { return; }
    if (gl) {
      T.b.forEach(function (o) { gl.deleteBuffer(o.p); gl.deleteBuffer(o.n); if (o.i) { gl.deleteBuffer(o.i); } });
      T.vao.forEach(function (v) { gl.deleteVertexArray(v); });
      gl.deleteBuffer(T.c);
    }
    T.b = null; T.vao = null; T.c = null; T.state = 0;
  }
  // the card keeps TILE_KEEP places of tiles at most: of those that did not show in the last picture, the ones that
  // showed longest ago go first
  function trim() {
    var all = [], sum = 0;
    Object.keys(stores).forEach(function (name) {
      var tl = stores[name].tiles;
      Object.keys(tl).forEach(function (id) { if (tl[id].state === 2) { all.push(tl[id]); sum += tl[id].places; } });
    });
    if (sum <= TILE_KEEP) { return; }
    all.sort(function (a, b) { return a.stamp - b.stamp; });
    all.forEach(function (T) { if (sum > TILE_KEEP && T.stamp < stamp) { sum -= T.places; unbuilt(T); } });
  }
  // does the box of space show in a pane of the picture (and a little way round it)?
  function seen(box, R) {
    var hi, h, s, sx, sy, px, py, pz, i, x, y, t, qx, qy, ax, bx, ay, by2, M = 1.1;
    for (hi = 0; hi < homes.length; hi++) {
      h = homes[hi]; s = h.pxu * cam.zoom; sx = s / ((h.x1 - h.x0) / 2); sy = s / (H / 2); px = h.x - cam.sx; py = h.y - cam.sy; pz = h.t - cam.st;
      ax = ay = Infinity; bx = by2 = -Infinity;
      for (i = 0; i < 8; i++) {
        x = box[(i & 1) ? 3 : 0] - px; y = box[(i & 2) ? 4 : 1] - py; t = box[(i & 4) ? 5 : 2] - pz;
        qx = (R[0] * x + R[1] * y + R[2] * t) * sx; qy = (R[3] * x + R[4] * y + R[5] * t) * sy;
        if (qx < ax) { ax = qx; } if (qx > bx) { bx = qx; } if (qy < ay) { ay = qy; } if (qy > by2) { by2 = qy; }
      }
      if (bx >= -M && ax <= M && by2 >= -M && ay <= M) { return true; }
    }
    return false;
  }
  // How near the picture's middle the box of space shows, and how near the eye: [how far its outline is from the
  // middle of the nearest pane, in quarters of the pane's half (whole ones), the depth of its nearest corner].
  function nearness(box, R) {
    var hi, h, s, sx, sy, px, py, pz, i, x, y, t, qx, qy, z, ax, bx, ay, by2, zz, d, best = Infinity, deep = -Infinity;
    for (hi = 0; hi < homes.length; hi++) {
      h = homes[hi]; s = h.pxu * cam.zoom; sx = s / ((h.x1 - h.x0) / 2); sy = s / (H / 2); px = h.x - cam.sx; py = h.y - cam.sy; pz = h.t - cam.st;
      ax = ay = Infinity; bx = by2 = zz = -Infinity;
      for (i = 0; i < 8; i++) {
        x = box[(i & 1) ? 3 : 0] - px; y = box[(i & 2) ? 4 : 1] - py; t = box[(i & 4) ? 5 : 2] - pz;
        qx = (R[0] * x + R[1] * y + R[2] * t) * sx; qy = (R[3] * x + R[4] * y + R[5] * t) * sy; z = R[6] * x + R[7] * y + R[8] * t;
        if (qx < ax) { ax = qx; } if (qx > bx) { bx = qx; } if (qy < ay) { ay = qy; } if (qy > by2) { by2 = qy; } if (z > zz) { zz = z; }
      }
      x = Math.max(ax, -bx, 0); y = Math.max(ay, -by2, 0); d = Math.floor(4 * Math.sqrt(x * x + y * y));
      if (d < best || (d === best && zz > deep)) { best = d; deep = zz; }
    }
    return [best, deep];
  }
  // The boxes a tile shows in: those of its two sides where they are known (a thick solid's two skins lie far apart,
  // and the box that holds both shows in many more views than either), else the one box of both (a mirrored tile
  // lies on both sides of the plate).
  function boxes(T) {
    if (!T.boxes) { T.boxes = T.sides || [T.row[6] & 1 ? [T.box[0], T.box[1], -T.box[5], T.box[3], T.box[4], T.box[5]] : T.box]; }
    return T.boxes;
  }
  function shows(T, R) { var b = boxes(T), i; for (i = 0; i < b.length; i++) { if (seen(b[i], R)) { return true; } } return false; }
  // What hides what: how deep the nearest surface of the tiles `all` (the second choice's, all of them there) lies
  // at every place of a small picture of what the reader looks at: { w, h, z: toward the eye, counted from the
  // picture's middle; -Infinity where nothing is }. Drawn once for an eye and a frame (key). null: no such picture
  // (the picture has more than one pane).
  var veil = null;
  function veiled(key, all, R) {
    var h, w, hh, buf, z, i;
    if (veil && veil.key === key) { return veil; }
    if (!gl || homes.length !== 1) { return null; }
    h = homes[0]; w = VEIL; hh = Math.max(2, Math.round(w * H / (h.x1 - h.x0)));
    if (glc.width < w || glc.height < hh) { return null; }
    gl.viewport(0, 0, w, hh); gl.scissor(0, 0, w, hh);
    aim(R, [h.x - cam.sx, h.y - cam.sy, h.t - cam.st], h.pxu * cam.zoom, h);
    gl.clearColor(1, 1, 1, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniform1f(loc.probe, 1); gl.uniform1f(loc.alpha, 1); gl.uniform1f(loc.plain, 0); gl.uniform1f(loc.lift, 0); gl.disable(gl.BLEND); gl.depthMask(true);
    gl.uniform4f(loc.wts, 1, 0, 0, 0);
    tilesOn(all, null);
    gl.uniform3f(loc.org, 0, 0, 0); gl.uniform2f(loc.whole, 1, 0); gl.bindVertexArray(null); gl.uniform1f(loc.probe, 0);
    buf = new Uint8Array(w * hh * 4); gl.readPixels(0, 0, w, hh, gl.RGBA, gl.UNSIGNED_BYTE, buf);
    z = new Float32Array(w * hh);
    for (i = 0; i < w * hh; i++) { z[i] = buf[i * 4 + 2] > 127 ? -Infinity : deepNow[1] - (2 * (buf[i * 4] + buf[i * 4 + 1] / 255) / 255 - 1) / deepNow[0]; }
    veil = { key: key, w: w, h: hh, z: z };
    return veil;
  }
  // Is the box of space hidden in the picture V: at every place of it that the box shows at (and one place round
  // them), the nearest surface lies nearer the eye than all of the box, by more than VEIL_BACK
  function hidden(box, R, V) {
    var h = homes[0], s = h.pxu * cam.zoom, sx = s / ((h.x1 - h.x0) / 2), sy = s / (H / 2), px = h.x - cam.sx, py = h.y - cam.sy, pz = h.t - cam.st;
    var i, j, x, y, t, qx, qy, z, ax = Infinity, ay = Infinity, bx = -Infinity, by2 = -Infinity, zz = -Infinity, i0, i1, j0, j1;
    for (i = 0; i < 8; i++) {
      x = box[(i & 1) ? 3 : 0] - px; y = box[(i & 2) ? 4 : 1] - py; t = box[(i & 4) ? 5 : 2] - pz;
      qx = (R[0] * x + R[1] * y + R[2] * t) * sx; qy = (R[3] * x + R[4] * y + R[5] * t) * sy; z = R[6] * x + R[7] * y + R[8] * t;
      if (qx < ax) { ax = qx; } if (qx > bx) { bx = qx; } if (qy < ay) { ay = qy; } if (qy > by2) { by2 = qy; } if (z > zz) { zz = z; }
    }
    i0 = Math.max(0, Math.floor((ax + 1) / 2 * V.w) - 1); i1 = Math.min(V.w - 1, Math.floor((bx + 1) / 2 * V.w) + 1);
    j0 = Math.max(0, Math.floor((ay + 1) / 2 * V.h) - 1); j1 = Math.min(V.h - 1, Math.floor((by2 + 1) / 2 * V.h) + 1);
    if (i0 > i1 || j0 > j1) { return false; }
    zz += VEIL_BACK;
    for (j = j0; j <= j1; j++) { for (i = i0; i <= i1; i++) { if (!(V.z[j * V.w + i] > zz)) { return false; } } }
    return true;
  }
  // of the tiles `want`, those nearest the picture's middle (of equally near ones, those nearest the eye) that hold
  // TILE_MOST places together
  function nearest(want, R) {
    var out = [], n = 0, i;
    want.forEach(function (T) {
      var b = boxes(T), j, e; T.near = null;
      for (j = 0; j < b.length; j++) { e = nearness(b[j], R); if (!T.near || e[0] < T.near[0] || (e[0] === T.near[0] && e[1] > T.near[1])) { T.near = e; } }
    });
    want = want.slice().sort(function (a, b) { return a.near[0] - b.near[0] || b.near[1] - a.near[1]; });
    for (i = 0; i < want.length && n + want[i].places <= TILE_MOST; i++) { out.push(want[i]); n += want[i].places; }
    return out;
  }
  // The tiles that show for the frame f of the shapes k, as the reader's choice of the menu and the eye have it:
  // { grid, list } and, while the finest tiles of the part in view are being read (or where only those nearest the
  // picture's middle show), under: the tiles that show behind those of them that are there. null: none (the page's own
  // solids show). What is missing is asked for.
  function tiled(k, f, B, R) {
    var Tk = SH[k] && SH[k].tiles, S, list, all = null, want, n = 0, ready = 0, i, part = false, V, cols = B.table.colours;
    if (!Tk || level < 1 || !Tk.from || (!Tk.g1 && !Tk.g4)) { return null; }
    S = store(Tk.from);
    if (!S.I) { return null; }
    if (Tk.g1 && Tk.g1[f]) {
      all = tilesOf(S, k + ' 1 ' + f, Tk.g1[f], 1);
      all.forEach(function (T) { T.cols = cols; if (T.state === 2) { ready++; T.stamp = stamp; } });
      if (ready < all.length) { ask(S, all, false); all = null; }
    }
    if (level >= 2 && Tk.g4 && Tk.g4[f]) {
      list = tilesOf(S, k + ' 4 ' + f, Tk.g4[f], 4); want = []; ready = 0;
      for (i = 0; i < list.length; i++) { if (shows(list[i], R)) { want.push(list[i]); n += list[i].places; } }
      if (n > TILE_MOST && cam.zoom >= ZOOM_NEAR && all) {
        V = veiled([k, f, cam.zoom, cam.sx, cam.sy, cam.st, glc.width, glc.height].concat(R).join(' '), all, R);
        if (V) {
          n = 0;
          want = want.filter(function (T) {
            var b = boxes(T), j;
            for (j = 0; j < b.length; j++) { if (seen(b[j], R) && !hidden(b[j], R, V)) { n += T.places; return true; } }
            return false;
          });
        }
        if (n > TILE_MOST) { want = nearest(want, R); part = true; n = 0; }
      }
      if (n <= TILE_MOST && want.length) {
        want.forEach(function (T) { T.cols = cols; T.stamp = stamp; if (T.state === 2) { ready++; } });
        if (ready === want.length) { return part ? { grid: 4, list: want, under: all, name: '4 ' + want.length + ' over 1 ' + all.length } : { grid: 4, list: want, name: '4 ' + want.length }; }
        ask(S, want, true);
        if (all && ready) { return { grid: 4, list: want.filter(function (T) { return T.state === 2; }), under: all, name: '1 ' + all.length + ' 4 ' + ready + ' of ' + want.length }; }
      }
    }
    return all ? { grid: 1, list: all, name: '1 ' + all.length } : null;
  }
  // P: for the tiles of a sharpened part, the place of space in the picture's middle. Such tiles are small and the
  // reader is very near: the card's numbers (24 bits) cannot hold a place of space and the picture's middle apart.
  // So the middle is taken off each tile's least place here, where numbers are long, and the card is given the rest.
  function tilesDrawn(TL, P) {
    gl.uniform4f(loc.wts, 1, 0, 0, 0);
    if (TL.under) { gl.uniform1f(loc.lift, -TILE_UNDER); tilesOn(TL.under, null); gl.uniform1f(loc.lift, 0); }
    if (TL.sharp) { gl.uniform3f(loc.pivot, 0, 0, 0); tilesOn(TL.list, P); gl.uniform3f(loc.pivot, P[0], P[1], P[2]); }
    else { tilesOn(TL.list, null); }
    gl.uniform3f(loc.org, 0, 0, 0);
  }
  function tilesOn(list, P) {
    var i, T, r, o;
    for (i = 0; i < list.length; i++) {
      T = list[i]; r = T.row; T.stamp = stamp;
      if (T.state !== 2) { continue; }
      o = P ? [T.org[0] - P[0] * r[7], T.org[1] - P[1] * r[7], T.org[2] - P[2] * r[7]] : T.org;
      gl.uniform2f(loc.whole, 1 / r[7], 0); gl.uniform3f(loc.org, o[0], o[1], o[2]);
      gl.bindVertexArray(T.vao[0]); gl.drawElements(gl.TRIANGLES, T.count[0], gl.UNSIGNED_SHORT, 0);
      if (r[6] & 1) {
        if (P) { gl.uniform3f(loc.org, o[0], o[1], T.org[2] + P[2] * r[7]); }
        gl.uniform3f(loc.flip, 1, 1, -1); gl.drawElements(gl.TRIANGLES, T.count[0], gl.UNSIGNED_SHORT, 0); gl.uniform3f(loc.flip, 1, 1, 1);
      }
      else { gl.bindVertexArray(T.vao[1]); gl.drawElements(gl.TRIANGLES, T.count[1], gl.UNSIGNED_SHORT, 0); }
    }
  }

  // -------------------------------------------------------------------------------------------------- the drawing
  function start() {
    var vs, fs, sh;
    if (gl || failed) { return !failed; }
    try { gl = glc.getContext('webgl2', { antialias: true, alpha: false }); pen = cv.getContext('2d'); } catch (e) { gl = null; }
    if (!gl || !pen || typeof DecompressionStream !== 'function') { failed = true; gl = null; return false; }
    // a place is the blend of up to four (p, p1, p2, p3 with the weights wts), given as whole numbers: times whole.x, less whole.y
    // (a tile's places count from the tile's own least place, org, which is whole steps of the same measure: the sum is
    // exact, so a place two tiles share comes out the same in both; flip turns its heights over for the side that is left out)
    vs = ['#version 300 es', 'in vec3 p; in vec3 p1; in vec3 p2; in vec3 p3; in vec3 n; in vec3 n1; in vec3 n2; in vec3 n3; in vec4 c;',
      'uniform mat3 R; uniform vec3 pivot; uniform vec2 size; uniform float lift; uniform vec4 wts; uniform vec2 whole; uniform vec3 org; uniform vec3 flip; uniform vec2 deep;', 'out vec3 vn; out vec4 vc;',
      'void main() { vec3 at = ((wts.x * p + wts.y * p1 + wts.z * p2 + wts.w * p3 + org) * whole.x - vec3(whole.y)) * flip;',
      '  vec3 q = R * (at - pivot); vn = R * ((wts.x * n + wts.y * n1 + wts.z * n2 + wts.w * n3) * flip); vc = c;',
      // (what lies before or behind all the card's depth holds stays at its near or far end: a dot or a line beside a sharpened part is not cut off)
      '  gl_Position = vec4(q.x * size.x, q.y * size.y, clamp((deep.y - q.z) * deep.x - lift, -1.0, 1.0), 1.0); }'].join(NL);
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
    sh = ['R', 'pivot', 'size', 'lift', 'light', 'lz', 'alpha', 'plain', 'wts', 'whole', 'probe', 'org', 'flip', 'deep'];
    sh.forEach(function (name) { loc[name] = gl.getUniformLocation(prog, name); });
    loc.ps = [0, 1, 2, 3]; loc.ns = [4, 5, 6, 7]; loc.p = 0; loc.n = 4; loc.c = 8;
    glc.addEventListener('webglcontextlost', function (e) {
      e.preventDefault(); blocks = {}; fines = {}; fineNow = {}; if (live) { live.buf = null; }
      Object.keys(stores).forEach(function (name) { var tl = stores[name].tiles; Object.keys(tl).forEach(function (id) { tl[id].state = 0; tl[id].b = null; tl[id].vao = null; tl[id].c = null; }); });
      if (sharp) { sharp.tiles.forEach(function (T) { T.state = 0; T.b = null; T.vao = null; T.c = null; }); sharp = null; sharpNow = null; sharpWhy = ''; if (cam.zoom > ZOOM_MOST) { cam.zoom = ZOOM_MOST; } }
      sharpAsk = null;
      gl = null; prog = null;
    });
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
    var i, j, T, b, lo = Infinity, hi = -Infinity, z, x, y, t;
    gl.uniformMatrix3fv(loc.R, true, new Float32Array(R));
    gl.uniform3f(loc.pivot, pivot[0], pivot[1], pivot[2]);
    gl.uniform2f(loc.size, s / ((h.x1 - h.x0) / 2), s / (H / 2));
    // The card's depth: a unit toward the eye is DEEP of it, counted from the picture's middle. A sharpened part is
    // small and may lie far before or behind that middle: there the depth is laid round the part itself, so that
    // its near and far places stay apart in the card's numbers however near the reader is.
    deepNow = [DEEP, 0];
    if (sharpNow) {
      for (i = 0; i < sharpNow.tiles.length; i++) {
        T = sharpNow.tiles[i]; b = T.box;
        for (j = 0; j < 16; j++) {
          if (j > 7 && !(T.row[6] & 1)) { break; }
          x = b[(j & 1) ? 3 : 0] - pivot[0]; y = b[(j & 2) ? 4 : 1] - pivot[1]; t = (j > 7 ? -1 : 1) * b[(j & 4) ? 5 : 2] - pivot[2];
          z = R[6] * x + R[7] * y + R[8] * t;
          if (z < lo) { lo = z; } if (z > hi) { hi = z; }
        }
      }
      if (hi >= lo) { deepNow = [0.9 / Math.max((hi - lo) / 2, 1e-12), (hi + lo) / 2]; }
    }
    gl.uniform2f(loc.deep, deepNow[0], deepNow[1]);
  }
  // the card draws in the pane's stretch of the picture only; false: the stretch is too thin to show anything
  function pane(h) {
    var u = glc.width / W, a = Math.round(h.x0 * u), b = Math.round(h.x1 * u);
    if (b - a < 2) { return false; }
    gl.viewport(a, 0, b - a, glc.height); gl.scissor(a, 0, b - a, glc.height);
    return true;
  }
  // all the shapes of a frame. Bf: its finer solids, if they are to be shown; TL: tiles to be shown in their place
  // (see tiled). probe: 0 the picture; 1 and 2 how deep every place lies, without and with the surfaces that are seen through
  function scene(B, f, Bf, probe, h, TL) {
    var T = B.table, list = T.sets[T.frames[f][1]], i, it, run, mk, id, w, ids;
    gl.clearColor(1, 1, 1, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniform1f(loc.probe, probe ? 1 : 0);
    gl.uniform1f(loc.alpha, 1); gl.uniform1f(loc.plain, 0); gl.uniform1f(loc.lift, 0); gl.disable(gl.BLEND); gl.depthMask(true);
    if (TL) { tilesDrawn(TL, [h.x - cam.sx, h.y - cam.sy, h.t - cam.st]); }
    else if (Bf) {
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
    if (mk.rims) { gl.uniform1f(loc.lift, LIFT - deepNow[0] * mk.back); gl.uniform1f(loc.plain, 0.9); gl.bindVertexArray(mk.rims.vao); gl.drawElements(gl.TRIANGLES, mk.rims.count, gl.UNSIGNED_INT, 0); }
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
          scene(B, f, null, pass, h, null);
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
            q = [(it.f[0] + best[2] / u - cx) / h.pxu, (H / 2 - it.f[1] + best[3] / u) / h.pxu, deepNow[1] - (2 * best[1] - 1) / deepNow[0]];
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
    gl.uniform3f(loc.light, L[0], L[1], L[2]); gl.uniform1f(loc.lz, lz); gl.uniform3f(loc.org, 0, 0, 0); gl.uniform3f(loc.flip, 1, 1, 1);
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
    if (sharp) { sharpDrop(); }
    sharpAsk = null; sharpNow = null; shownF = -1; sharpShow();
    if (!cam.own) { cam.el = h.el; cam.az = h.az; }
    if (placed !== 'live ' + live.k) { cam.zoom = 1; cam.sx = 0; cam.sy = 0; cam.st = 0; fly = null; placed = 'live ' + live.k; }
    home = h; homes = [h];
    offer('live ' + live.k);                  // (no shape of the page: the menu Resolution is as it was made)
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
    var T = B.table, f = frameOf(T), R, Bf, TL, at, u;
    if (!gl || f === undefined) { return; }
    fit(); stamp++;
    // a sharpened part is of one frame of one fractal: when another shows it is given up
    if (sharp && (sharp.k !== now.k || sharp.f !== f)) { sharpDrop(); }
    if (sharpAsk && (sharpAsk.k !== now.k || sharpAsk.f !== f)) { sharpAsk = null; }
    shownF = f; sharpNow = null;
    flying();
    R = lit();
    at = anchors(B, f);
    sharpNow = sharp;
    offer(now.k);
    // the tiles show only where the slide rests: at the frame a step ends on
    TL = sharp ? { grid: 0, list: sharp.tiles, sharp: true, name: 'sharp ' + sharp.tiles.length + ' x' + sharp.fine } : tiled(now.k, f, B, R);
    Bf = TL ? null : finer(now.k, f);
    if (!Bf && (level < 1 || TL)) { release(null); }
    probeOf = function (h) { scene(B, f, Bf, 1, h, TL); gl.uniform1f(loc.probe, 0); };
    homes.forEach(function (h) {
      if (!pane(h)) { return; }
      aim(R, [h.x - cam.sx, h.y - cam.sy, h.t - cam.st], h.pxu * cam.zoom, h);
      scene(B, f, Bf, 0, h, TL);
    });
    gl.disable(gl.SCISSOR_TEST); swept(B);
    pen.drawImage(glc, 0, 0);
    // between two panes: a thin upright line
    u = cv.width / W; pen.fillStyle = 'rgb(200,205,212)';
    homes.forEach(function (h, i) { if (i > 0 && h.x1 - h.x0 > 1) { pen.fillRect(Math.round(h.x0 * u - u), 0, Math.max(1, Math.round(2 * u)), cv.height); } });
    names(T, T.sets[T.frames[f][1]], at, R);
    cv.setAttribute('data-shown', now.k + ' ' + now.n); cv.setAttribute('data-frame', String(f)); cv.setAttribute('data-fine', Bf ? String(level) : '0'); cv.removeAttribute('data-live'); cv.removeAttribute('data-stood');
    cv.setAttribute('data-tiles', TL ? TL.name : '');
    cv.setAttribute('data-panes', String(homes.length));
    cv.setAttribute('data-zoom', cam.zoom.toFixed(3));
    sharpShow();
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
    [zoomIn, zoomOut, resetButton, pick, fineButton].forEach(function (b) { if (b) { b.disabled = true; } });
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
    mid = (h.x0 + h.x1) / 2; q = [(x + best[2] / u - mid) / s, (H / 2 - y + best[3] / u) / s, deepNow[1] - (2 * best[1] - 1) / deepNow[0]];
    return { h: h, at: [P[0] + R[0] * q[0] + R[3] * q[1] + R[6] * q[2], P[1] + R[1] * q[0] + R[4] * q[1] + R[7] * q[2], P[2] + R[2] * q[0] + R[5] * q[1] + R[8] * q[2]] };
  }
  // a click on a surface: the eye goes to that place and twice as near (with Shift, or the other button: half as near)
  function clicked(x0, y0, out) {
    var S = spot(x0, y0), z;
    show();
    if (!S) { return; }
    z = Math.max(0.3, Math.min(Math.max(zoomMost(), cam.zoom), cam.zoom * (out ? 0.5 : 2)));
    fly = { t0: new Date().getTime(), ms: 450, a: [cam.sx, cam.sy, cam.st, cam.zoom], b: [S.h.x - S.at[0], S.h.y - S.at[1], S.h.t - S.at[2], z] };
    cam.own = true; sharpWhy = ''; cv.setAttribute('data-clicked', S.at.map(function (v) { return v.toFixed(8); }).join(' '));
    show();
  }
  function moved(dx, dy, shift) {
    var r = cv.getBoundingClientRect(), u = (W / r.width) / (home ? home.pxu * cam.zoom : 300), R;
    fly = null; sharpWhy = '';
    if (shift) {
      // the picture is moved: the place in the middle goes the other way, across and up the picture
      R = rows(cam.az, cam.el);
      cam.sx += (R[0] * dx - R[3] * dy) * u; cam.sy += (R[1] * dx - R[4] * dy) * u; cam.st += (R[2] * dx - R[5] * dy) * u;
    } else {
      cam.az = cam.az + dx * 0.4; cam.el = Math.max(-89, Math.min(89, cam.el + dy * 0.4));
    }
    cam.own = true; show();
  }
  function zoom(f) { fly = null; sharpWhy = ''; cam.zoom = Math.max(0.3, Math.min(Math.max(zoomMost(), cam.zoom), cam.zoom * f)); cam.own = true; show(); }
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
  function back() { fly = null; cam.own = false; cam.zoom = 1; cam.sx = 0; cam.sy = 0; cam.st = 0; sharpAsk = null; sharpWhy = ''; sharpDrop(); show(); }

  // ------------------------------------------------------------------------------------------ a view that is sharpened
  function zoomMost() { return sharp ? Math.min(ZOOM_DEEPEST, Math.max(ZOOM_MOST, sharp.zoom * ZOOM_ON)) : ZOOM_MOST; }
  // the part is given up: the frame's own solids show again, and the reader is no nearer than those bear
  function sharpDrop() {
    if (!sharp) { return; }
    sharp.tiles.forEach(unbuilt); sharp = null; sharpNow = null; sharpWhy = '';
    if (cam.zoom > ZOOM_MOST) { cam.zoom = ZOOM_MOST; }
    if (fly && fly.b[3] > ZOOM_MOST) { fly.b[3] = ZOOM_MOST; }
  }
  // can the picture that shows be sharpened? (the tool has Python, and the fractal is one the slide's programs work out finer)
  function sharpCan() {
    return !!(sharpTool && fineButton && gl && !failed && now.base !== null && shownF >= 0 && SH[now.k] &&
      (' ' + (fineButton.getAttribute('data-k') || '') + ' ').indexOf(' ' + now.base + ' ') >= 0);
  }
  // the button, and the line under the picture that says what is being worked out or what shows
  function sharpShow() {
    var t = '';
    if (!fineButton) { return; }
    fineButton.hidden = !sharpCan(); fineButton.disabled = !!sharpAsk;
    if (!fineNote) { return; }
    if (sharpAsk) { t = (fineNote.getAttribute('data-busy') || '') + (sharpAsk.said ? ': ' + sharpAsk.said : '') + ' ' + String.fromCharCode(8230); }
    else if (sharpWhy) { t = sharpWhy; }
    else if (sharp) { t = (fineNote.getAttribute('data-done') || '').replace('@N@', String(sharp.fine)); }
    if (fineNote.textContent !== t) { fineNote.textContent = t; }
    fineNote.hidden = !t || fineButton.hidden;
    cv.setAttribute('data-sharp', sharpAsk ? 'asked' : sharp ? String(sharp.fine) : sharpWhy ? 'no' : '');
  }
  function sharpen() {
    var R, a;
    if (!sharpCan() || sharpAsk) { return; }
    R = rows(cam.az, cam.el); fly = null;
    a = sharpAsk = { id: ++sharpN, k: now.k, f: shownF, zoom: cam.zoom, said: '' }; sharpWhy = '';
    sharpTool.ask({ ask: 1, id: a.id, slide: fineButton.getAttribute('data-slide') || '', k: now.base, frame: shownF, way: way,
      views: homes.map(function (h) {
        var s = h.pxu * cam.zoom;
        return { R: R.slice(0, 6), pivot: [h.x - cam.sx, h.y - cam.sy, h.t - cam.st], size: [s / ((h.x1 - h.x0) / 2), s / (H / 2)], pxu: s * glc.width / W };
      }) });
    sharpShow();
  }
  if (fineButton) { fineButton.onclick = sharpen; }
  // what the tool answers: said (a line of the work), made (the part: { fine, rows: a row for every tile as
  // cslide.tiles_of gives it, data: the tiles' bytes, base64 }), failed (why not)
  window.SLIDE_ZOOM = {
    on: function (tool) { sharpTool = tool; sharpShow(); },
    said: function (text) { if (sharpAsk) { sharpAsk.said = String(text).split('|')[0]; sharpShow(); } },
    made: function (id, data) {
      var a = sharpAsk, list = [], u, off = 0;
      if (!a || a.id !== id) { return; }
      function no() { list.forEach(unbuilt); if (sharpAsk === a) { sharpAsk = null; sharpWhy = fineNote ? fineNote.getAttribute('data-fail') || '' : ''; sharpShow(); } }
      if (!data || !data.rows || !data.rows.length || typeof data.data !== 'string' || !gl) { no(); return; }
      block(a.k).then(function (B) {
        u = bytesOf(data.data);
        return Promise.all(data.rows.map(function (row) {
          var r = [0, off].concat(row), T = { row: r, box: r.slice(8, 14), org: [Math.round(r[8] * r[7]), Math.round(r[9] * r[7]), Math.round(r[10] * r[7])], even: 2, places: r[5] * ((r[6] & 1) ? 1 : 2), state: 1, stamp: 0, fails: 0, cols: B.table.colours };
          off += r[16]; list.push(T);
          return inflated(u.subarray(r[1], r[1] + r[16])).then(function (raw) { if (gl && sharpAsk === a) { built(T, new Uint8Array(raw)); } });
        }));
      }).then(function () {
        if (sharpAsk !== a || !gl || list.some(function (T) { return T.state !== 2; })) { no(); return; }
        sharpAsk = null; if (sharp) { sharp.tiles.forEach(unbuilt); }
        sharp = { k: a.k, f: a.f, tiles: list, fine: +data.fine || 1, zoom: a.zoom }; sharpWhy = '';
        cam.own = true; show();
      }, no);
    },
    failed: function (id, why) { if (sharpAsk && sharpAsk.id === id) { sharpAsk = null; sharpWhy = String(why || (fineNote ? fineNote.getAttribute('data-fail') : '') || ''); sharpShow(); } }
  };
  if (zoomIn) { zoomIn.onclick = function () { zoom(1.3); }; }
  if (zoomOut) { zoomOut.onclick = function () { zoom(1 / 1.3); }; }
  if (resetButton) { resetButton.onclick = back; }
  if (pick) {
    pick.onchange = function () {
      if (pick.selectedIndex === finestAt && away4(now.k) !== '') { finestOut(now.k); pick.selectedIndex = level; return; }
      finestOut(null); wish = level = pick.selectedIndex; byReader = true; cv.setAttribute('data-level', String(level)); show();
    };
  }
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
