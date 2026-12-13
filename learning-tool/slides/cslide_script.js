(function () {
  // SLIDE_DATA: { order: [k], size: [w, h], still: [n], set: { k: { mime, fps, stages: [{n, first, last}], hold: [ms per part], frames: [base64] } } }
  // The parts are numbered from 0 (the opening picture, one frame) to the last step. still: the parts whose button shows one frame.
  // A slide whose picture is its shapes in space has no frames in its data: window.SLIDE_SOURCE (cslide_view.js) draws
  // the frame that shows. ready(k) holds when the shapes of fractal k are there, follow(k, n, f) is told what shows.
  // A slide with ways of standing a bulb upright has a menu of them (#waypick, in the row #ways) and a line for each
  // (#waylines): the way that is picked is told to SLIDE_SOURCE, which draws that way's shapes of the same frame.
  // A slide whose steps hold for every fractal offers one more, of the reader's own (DATA.custom: its number k, the
  // slide's folder, the c it opens with, the box c stays in, the words): c = x + y i, set in the row #custom. Its shapes
  // are not in the page. The tool the page stands in works them out when asked (window.SLIDE_CUSTOM.on is called with
  // what asks it) and gives them back (made); until then the steps rest, and the picture shows a coarse shape of the
  // fractal that this script makes at once, with no tool (cModel; DATA.custom.live: how many places across, while a
  // slider moves and at rest; DATA.custom.colours: the bulbs' colours). A page that stands alone shows that shape too.
  var DATA = SLIDE_DATA;
  var SOURCE = window.SLIDE_SOURCE || null;
  var doc = document;
  var canvas = doc.getElementById('pic');
  var ctx = canvas && canvas.getContext ? canvas.getContext('2d') : null;
  var lines = doc.getElementById('lines').getElementsByTagName('p');
  var fractalButtons = doc.getElementById('fractals').getElementsByTagName('button');
  var stageButtons = doc.getElementById('stages').getElementsByTagName('button');
  var playButton = doc.getElementById('play');
  var wayPick = doc.getElementById('waypick'), wayChoices = wayPick ? wayPick.options : [];
  var wayLines = doc.getElementById('waylines') ? doc.getElementById('waylines').getElementsByTagName('p') : [];
  // A slide may have a second menu beside it (#way2pick, with a line for each of its choices in #way2lines), whose
  // choice does not depend on the first's: the shapes of each pair of choices are kept under one number (pairOf).
  // In a tool that holds only some of the second menu's choices (the tool's build deals a big slide out to two
  // places), DATA.away2 says where each other choice stands, { choice: the address of the tool that holds it, ending
  // in this slide and that choice }, and DATA.away2says the words of the way there. Such a choice is marked in the
  // menu; picking it shows the way there, a link under the menus, and the menu goes back to the choice whose picture
  // shows. The page opens with the choice named at the end of its address (w2=5) if it is held here, else with the
  // first one that is.
  var way2Pick = doc.getElementById('way2pick'), AWAY2 = DATA.away2 || null;
  function held2(n) { return !AWAY2 || AWAY2[String(n)] == null; }
  var way2 = (function () {
    var i, m, v, first = 0;
    if (!way2Pick) { return 1; }
    try { m = /[#&]w2=([0-9]+)/.exec(window.location.hash || ''); } catch (e) { m = null; }
    for (i = 0; i < way2Pick.options.length; i++) {
      v = way2Pick.options[i].value;
      if (!held2(v)) { continue; }
      if (m && v === m[1]) { return parseInt(v, 10); }
      if (!first) { first = parseInt(v, 10); }
    }
    return first || 1;
  }());
  var way2Lines = doc.getElementById('way2lines') ? doc.getElementById('way2lines').getElementsByTagName('p') : [];
  // A slide whose lines hold counted numbers has lines of its own for a fractal and for a choice of its menu
  // (SLIDE_DATA.lines: { '<k>' or '<k>w<way>': { step: [its first words, the rest] } }): they stand in place of the
  // fixed lines of the page (fixedLines: those, kept as they were).
  var fixedLines = [];
  var order = DATA.order;
  var CU = DATA.custom || null, CK = CU ? String(CU.k) : null;
  var cRow = doc.getElementById('custom'), cGo = doc.getElementById('cgo'), cNote = doc.getElementById('cnote'), cWait = doc.getElementById('cwait');
  var cBar = doc.getElementById('cbar');
  var cPrev = doc.getElementById('cprev'), cIn = { x: doc.getElementById('cx'), y: doc.getElementById('cy'), xn: doc.getElementById('cxn'), yn: doc.getElementById('cyn') };
  // tool: what asks the tool; key: the c and the way the shapes that are here were worked out for; asked: the ones asked for;
  // go: the tool says this c is in use (the reader had it worked out), so it is asked for without a press; heard: the c the tool said last
  var cust = { tool: null, x: CU ? CU.x : 0, y: CU ? CU.y : 0, state: 'idle', key: '', asked: '', said: '', share: -1, upto: 0, left: 0, heardAt: 0, bar: 0, why: '', t0: 0, clock: 0, go: false, inside: true, heard: '', live: false, stood: false, moved: false, peek: true };
  var HEAD = 0.08;         // the bar of the working out: this much of it is Python loading, which says nothing of how far it is
  var SLOW = 4;            // and a browser takes about this many times the seconds the work says it still takes
  var LEAD = 350;          // a button that plays its part: how long the end of the part before is shown before the part begins
  var LONGEST = 250;       // the longest step of the screen's clock that counts in full; a longer one is a pause
  var GUARD = 1500;        // a loaded frame whose decoding does not answer is taken as ready after this long
  var DONE = '#1f2328', LEFT = '#68717d';      // the button of the part that plays: the time gone, the time left

  var chosen = order[0];                    // the fractal of the pressed fractal button
  var shown = { k: null, f: -1, n: -1 };    // what is on the picture now: fractal, frame, and the part whose line shows
  var command = 0;                          // counts what was asked for; an older asking gives way to a newer one
  var ready = {};                           // k -> promise that holds when every frame of k is decoded
  var pictures = {};                        // k -> the decoded frames of k
  var seq = null, pos = 0, acc = 0, lastT = -1, timer = 0, playing = null;
  var filled = null;                        // the button that shows how far its part has played
  var playWord = playButton ? playButton.textContent : '';
  var watchers = [];                        // what else follows the part and the frame that show (the 3D view)
  // the way that is picked: the one named at the end of the page's address (w=2), else the first
  var way = (function () {
    var i, m;
    try { m = /[#&]w=([0-9])/.exec(window.location.hash || ''); } catch (e) { m = null; }
    for (i = 0; m && i < wayChoices.length; i++) { if (wayChoices[i].value === m[1]) { return parseInt(m[1], 10); } }
    return 1;
  }());

  function nextFrame(f) {
    if (window.requestAnimationFrame) { return window.requestAnimationFrame(f); }
    return window.setTimeout(function () { f(new Date().getTime()); }, 16);
  }
  function cancelFrame(id) {
    if (window.cancelAnimationFrame) { window.cancelAnimationFrame(id); } else { window.clearTimeout(id); }
  }

  // every frame of a fractal is loaded and decoded before any of them is played
  function decodeOne(set, i, list) {
    return new Promise(function (resolve) {
      var im = new Image(), done = false;
      function finish() { if (!done) { done = true; resolve(im); } }
      im.onload = function () {
        if (typeof im.decode === 'function') {
          window.setTimeout(finish, GUARD);
          try { im.decode().then(finish, finish); } catch (e) { finish(); }
        } else { finish(); }
      };
      im.onerror = finish;
      list[i] = im;
      im.src = 'data:' + set.mime + ';base64,' + set.frames[i];
    });
  }
  function ensure(k) {
    var set, list, jobs, i;
    if (ready[k]) { return ready[k]; }
    set = DATA.set[k]; list = []; jobs = [];
    if (set.frames) { for (i = 0; i < set.frames.length; i++) { jobs.push(decodeOne(set, i, list)); } }
    if (SOURCE) { jobs.push(SOURCE.ready(k)); }
    ready[k] = Promise.all(jobs).then(function () { pictures[k] = list; return list; });
    return ready[k];
  }

  // a frame is drawn over the one before; a frame that cannot be drawn leaves the one before in place
  function show(k, f) {
    var list = pictures[k], im = list ? list[f] : null;
    if (DATA.set[k].frames) {
      if (!ctx || !im || !im.complete || !im.naturalWidth) { return false; }
      try { ctx.drawImage(im, 0, 0, canvas.width, canvas.height); } catch (e) { return false; }
    }
    shown.k = k; shown.f = f;
    if (shown.n >= 0) { told(); }
    return true;
  }
  function told() {
    var i, k = shown.k === null ? chosen : shown.k;
    if (SOURCE) { try { SOURCE.follow(k, shown.n, shown.f); } catch (e) {} }
    for (i = 0; i < watchers.length; i++) { try { watchers[i](k, shown.n, shown.f); } catch (e) {} }
  }
  function mark(n) {
    var i;
    if (shown.n === n) { return false; }
    shown.n = n;
    for (i = 0; i < lines.length; i++) { lines[i].className = (lines[i].getAttribute('data-n') === String(n)) ? 'on' : ''; }
    for (i = 0; i < stageButtons.length; i++) {
      if (stageButtons[i].getAttribute('data-n') !== null) {
        stageButtons[i].setAttribute('aria-pressed', stageButtons[i].getAttribute('data-n') === String(n) ? 'true' : 'false');
      }
    }
    told();
    return true;
  }
  function markFractal(k) {
    var i;
    for (i = 0; i < fractalButtons.length; i++) {
      fractalButtons[i].setAttribute('aria-pressed', fractalButtons[i].getAttribute('data-k') === String(k) ? 'true' : 'false');
    }
    markWay();
    cShow();
  }
  // do the ways give other shapes on fractal k? (the page holds shapes of their own for it then)
  function differs(k) {
    var i, w;
    if (k === CK) { return wayChoices.length > 1; }      // the reader's own fractal is worked out in the way that is picked
    for (i = 0; i < wayChoices.length; i++) {
      // (with a second menu the shapes of a pair lie under the pair's number, and a tool may hold some of that
      // menu's choices only: the ways are asked about with the choice of it that is picked)
      w = parseInt(wayChoices[i].value, 10) + (way2Pick ? (way2 - 1) * wayChoices.length : 0);
      if (w > 1 && SOURCE && SOURCE.has && SOURCE.has(k, w)) { return true; }
    }
    return false;
  }
  // the menu's choice of the way that is picked, and its line; on a fractal on which the ways give the same the menu
  // rests and the line that says so shows (data-w 0)
  function markWay() {
    var i, d = differs(chosen), want = d ? String(way) : '0';
    if (wayPick) {
      if (wayPick.value !== String(way)) { wayPick.value = String(way); }
      wayPick.disabled = !d;
    }
    for (i = 0; i < wayLines.length; i++) { wayLines[i].className = (wayLines[i].getAttribute('data-w') === want) ? 'on' : ''; }
    ownLines(d);
  }
  function ownLines(d) {
    var i, b, p, L;
    if (!DATA.lines) { return; }
    if (!fixedLines.length) {
      for (i = 0; i < lines.length; i++) { b = lines[i].getElementsByTagName('b')[0]; fixedLines.push([b ? b.textContent : '', b && b.nextSibling ? b.nextSibling.nodeValue : '']); }
    }
    L = DATA.lines[String(chosen) + (d && String(way) !== '1' ? 'w' + way : '')];
    for (i = 0; i < lines.length; i++) {
      p = (L && L[lines[i].getAttribute('data-n')]) || fixedLines[i];
      if (lines[i].lineShown === p) { continue; }
      lines[i].lineShown = p;
      while (lines[i].firstChild) { lines[i].removeChild(lines[i].firstChild); }
      b = doc.createElement('b'); b.textContent = p[0]; lines[i].appendChild(b); lines[i].appendChild(doc.createTextNode(p[1]));
    }
  }
  // the number the shapes of the two menus' choices are kept under (cslide.py, pair_ways); with one menu: the way
  function pairOf() { return way2Pick ? (way2 - 1) * wayChoices.length + way : way; }
  function markWay2() {
    var i;
    for (i = 0; i < way2Lines.length; i++) { way2Lines[i].className = (way2Lines[i].getAttribute('data-w2') === String(way2)) ? 'on' : ''; }
  }
  function setWay2(n) {
    way2 = parseInt(n, 10) || 1;
    markWay2();
    if (SOURCE && SOURCE.way) { SOURCE.way(pairOf()); }
  }
  // the way to a choice that stands in another tool (null: none shows): a line above the picture, under the rows of
  // buttons (the tool shows those rows in its own bar and not here), with a link if it is known where the choice stands
  function wayOut(n) {
    var p = doc.getElementById('way2out'), says = DATA.away2says || ['', ''], row, a, i, o, word = '';
    if (n === null) { if (p) { p.hidden = true; } return; }
    if (!p) {
      p = doc.createElement('p'); p.id = 'way2out'; p.className = 'status'; p.appendChild(doc.createTextNode(''));
      a = doc.createElement('a'); a.target = '_blank'; a.rel = 'noopener'; p.appendChild(a);
      row = doc.getElementById('ways'); if (row.parentNode.className === 'top') { row = row.parentNode; }
      row.parentNode.insertBefore(p, row.nextSibling);
    }
    for (i = 0; i < way2Pick.options.length; i++) { o = way2Pick.options[i]; if (o.value === String(n)) { word = o.getAttribute('data-word') || o.textContent; } }
    p.firstChild.nodeValue = String(says[0]).replace('%s', word) + ' ';
    a = p.getElementsByTagName('a')[0]; a.hidden = !AWAY2[String(n)];
    if (AWAY2[String(n)]) { a.href = AWAY2[String(n)]; a.textContent = String(says[1]); }
    p.hidden = false;
  }
  function pickWay2() {
    if (!held2(way2Pick.value)) { wayOut(way2Pick.value); way2Pick.value = String(way2); return; }
    wayOut(null); setWay2(way2Pick.value);
  }
  // (the tool tells the way with everything it says to a slide: a way that is picked already changes nothing)
  function setWay(w, first) {
    var i, known = false;
    w = parseInt(w, 10);
    for (i = 0; i < wayChoices.length; i++) { if (wayChoices[i].value === String(w)) { known = true; } }
    if (!known || (w === way && !first)) { return; }
    way = w;
    if (SOURCE && SOURCE.way) { SOURCE.way(pairOf()); }
    markWay();
    // the reader's own fractal was worked out in the way before: it is asked for in this one
    if (CK !== null && !first) { cust.state = 'idle'; cust.asked = ''; cClock(false); if (cust.key || DATA.set[CK]) { cDrop(); } cShow(); cAuto(); }
  }

  // ------------------------------------------------------------------------------- a fractal of the reader's own
  function cKey() { return cust.x + ',' + cust.y + ',' + way; }
  function cHas() { return CK !== null && !!DATA.set[CK] && cust.key === cKey(); }
  // the reader's own fractal is chosen and not worked out: nothing can play
  function cResting() { return CK !== null && chosen === CK && !cHas(); }
  function cName() {
    var m = String.fromCharCode(8722);
    return 'c = ' + (cust.x < 0 ? m : '') + Math.abs(cust.x).toFixed(4) + (cust.y < 0 ? ' ' + m + ' ' : ' + ') + Math.abs(cust.y).toFixed(4) + 'i';
  }
  // --------------------------------------------------------------- a fractal of the reader's own, at once and coarse
  // The flat fractal of c = cx + cy i as a shape of space, worked out here in the page with no Python: every place
  // of a coarse grid that stays when it is squared and moved by c over and over, as high above the plane (and as
  // deep under it) as the place is far from the fractal's edge: the shape part B's rule of the circle gives.
  // across: how many places of the grid lie across the fractal. pal: the bulbs' colours ([r, g, b] each).
  // stood (a slide of part C): the shape also holds the bulbs stood upright about their spines, as part C's first
  // slide places them by hand (cStood finds them; in way 1 of standing a bulb upright).
  // -> null (the path of 0 flies off: dust), or { p, n, c, i: the triangles as cslide_view.js takes a batch,
  //    view: where the picture looks, period: how many bulbs the path of 0 goes round (0: none found), places,
  //    stood: how many bulbs stand upright in it (0: none, or none asked for), upright: the triangles of those }
  // The plate is rotated as custom.py rotates it: the fractal's long axis across the picture, c towards the eye.
  // ------------------------------------------------------------- the bulbs of the coarse shape, stood upright
  // What part C's first slide places by hand, found here in the page on the coarse grid E of cModel:
  //   1. the middle bulb: the places joined to the place of 0 that have its colour
  //   2. its root: steps back that stay in the middle bulb come to the one point of its edge that p steps bring
  //      back to itself
  //   3. its spine: the middle bulb is warmed at 0 while its edge is held cold; the spine is the way from the root
  //      up the warmth to 0, and its mirror image through 0
  //   4. every other bulb and its spine: a step back from a bulb gives the two bulbs that land on it, spines and all
  //   5. the bulb of every place: its steps on to the middle bulb, followed back from bulb to bulb
  //   6. who hangs on whom: a bulb hangs by the first end of its spine, at an end of another bulb's spine or on its side
  //   7. the chain: the middle bulb and every bulb reached from it end to end. Each of these stands upright about
  //      its spine, with everything that hangs on its sides (which keeps its shape)
  // -> null (not found), or { who: the bulb of every place (-1: none), at(b, rx, ry): how a place of bulb b stands
  //    upright -> null (it does not), or [the place of the spine it stands over (x, y), the direction to the spine's
  //    left (x, y), how far to the left of the spine it lies, which side goes up (1 the left, -1 the right), the
  //    number of the stiff piece it is part of], count: how many bulbs stand upright }
  function cStood(E) {
    var cx = E.cx, cy = E.cy, p = E.p, cyc = E.cyc, ca = E.ca, sa = E.sa, X0 = E.X0, Y0 = E.Y0, cell = E.cell, nx = E.nx, ny = E.ny, ins = E.ins, col = E.col, N = nx * ny;
    var i, j, k, n, t, x, y, a, b, q, d, e;
    if (!p) { return null; }
    function sq(ax, ay) {
      var m = Math.sqrt(ax * ax + ay * ay), u = Math.sqrt((m + ax) / 2), v = Math.sqrt(Math.max(0, (m - ax) / 2));
      return ay < 0 ? [u, -v] : [u, v];
    }
    // 1. the middle bulb
    var mid = new Uint8Array(N), beside = new Uint8Array(N), todo = [], count = 0, a0 = nx, a1 = -1, b0 = ny, b1 = -1;
    a = Math.floor(-X0 / cell); b = Math.floor(-Y0 / cell);
    if (a < 1 || b < 1 || a >= nx - 1 || b >= ny - 1 || !ins[b * nx + a] || col[b * nx + a] !== 0) { return null; }
    k = b * nx + a; mid[k] = 1; todo.push(k);
    while (todo.length) {
      k = todo.pop(); i = k % nx; j = (k - i) / nx; count++;
      if (i < a0) { a0 = i; } if (i > a1) { a1 = i; } if (j < b0) { b0 = j; } if (j > b1) { b1 = j; }
      beside[k] = 1;
      if (i > 0) { beside[k - 1] = 1; if (!mid[k - 1] && ins[k - 1] && col[k - 1] === 0) { mid[k - 1] = 1; todo.push(k - 1); } }
      if (i < nx - 1) { beside[k + 1] = 1; if (!mid[k + 1] && ins[k + 1] && col[k + 1] === 0) { mid[k + 1] = 1; todo.push(k + 1); } }
      if (j > 0) { beside[k - nx] = 1; if (!mid[k - nx] && ins[k - nx] && col[k - nx] === 0) { mid[k - nx] = 1; todo.push(k - nx); } }
      if (j < ny - 1) { beside[k + nx] = 1; if (!mid[k + nx] && ins[k + nx] && col[k + nx] === 0) { mid[k + nx] = 1; todo.push(k + nx); } }
    }
    if (count < 12) { return null; }
    function inMid(zx, zy) {
      var rx = zx * ca - zy * sa, ry = zx * sa + zy * ca, u = Math.floor((rx - X0) / cell), v = Math.floor((ry - Y0) / cell);
      return u >= 0 && v >= 0 && u < nx && v < ny && beside[v * nx + u] === 1;
    }
    // 2. the root of the middle bulb: p steps back from a place of the middle bulb, each into the bulb of the cycle
    //    before (on the side of that bulb's point of the cycle), the last on the side the steps began on
    function backIn(bx, by) {
      var zx = bx, zy = by, s, m;
      for (m = p - 1; m >= 0; m--) {
        s = sq(zx - cx, zy - cy); zx = s[0]; zy = s[1];
        if (m > 0 ? (zx * cyc[2 * m] + zy * cyc[2 * m + 1] < 0) : (zx * bx + zy * by < 0)) { zx = -zx; zy = -zy; }
      }
      return [zx, zy];
    }
    var roots = [], best, bk, r = null, s, dirs = 8, rx, ry;
    // p steps from (zx, zy) come back to it: the point is made exact (Newton's way). -> the point, or null
    function exact(zx, zy) {
      var m, w, ux, uy, dx, dy, ex, ey, fx, fy, den, x0 = zx, y0 = zy;
      for (w = 0; w < 30; w++) {
        ux = zx; uy = zy; dx = 1; dy = 0;
        for (m = 0; m < p; m++) { ex = 2 * (ux * dx - uy * dy); ey = 2 * (ux * dy + uy * dx); dx = ex; dy = ey; ex = ux * ux - uy * uy + cx; uy = 2 * ux * uy + cy; ux = ex; }
        fx = ux - zx; fy = uy - zy; dx -= 1; den = dx * dx + dy * dy;
        if (!(den > 1e-24)) { return null; }
        ex = (fx * dx + fy * dy) / den; ey = (fy * dx - fx * dy) / den; zx -= ex; zy -= ey;
        if (!(Math.abs(zx - x0) + Math.abs(zy - y0) < 0.2)) { return null; }
        if (Math.abs(ex) + Math.abs(ey) < 1e-13) { return [zx, zy]; }
      }
      return null;
    }
    // a cycle of one bulb, or of two: the root is the point that one step brings back to itself, known outright
    // (of the two such points, for one bulb the one that pushes off, for two bulbs the one they meet at). A longer
    // cycle whose bulbs all meet at that point: the same.
    s = sq(1 - 4 * cx, -4 * cy);
    if (p === 1) { r = [0.5 + s[0] / 2, s[1] / 2, dirs]; }
    else if (p === 2 || inMid(0.5 - s[0] / 2, -s[1] / 2)) { r = [0.5 - s[0] / 2, -s[1] / 2, dirs]; }
    else if (p % 2 === 0) {
      // and a cycle of an even number of bulbs whose middle bulb touches a point that two steps bring back to itself
      s = sq(-3 - 4 * cx, -4 * cy);
      if (inMid(-0.5 + s[0] / 2, s[1] / 2)) { r = [-0.5 + s[0] / 2, s[1] / 2, dirs]; }
      else if (inMid(-0.5 - s[0] / 2, -s[1] / 2)) { r = [-0.5 - s[0] / 2, -s[1] / 2, dirs]; }
    }
    for (q = 0; q < dirs && !r; q++) {
      best = -1e9; bk = -1; x = Math.cos(q * 2 * Math.PI / dirs); y = Math.sin(q * 2 * Math.PI / dirs);
      for (j = b0; j <= b1; j++) { for (i = a0; i <= a1; i++) { if (mid[j * nx + i]) { d = (X0 + (i + 0.5) * cell) * x + (Y0 + (j + 0.5) * cell) * y; if (d > best) { best = d; bk = j * nx + i; } } } }
      i = bk % nx; j = (bk - i) / nx; rx = 0.6 * (X0 + (i + 0.5) * cell); ry = 0.6 * (Y0 + (j + 0.5) * cell);
      s = [rx * ca + ry * sa, -rx * sa + ry * ca];
      if (s[0] * s[0] + s[1] * s[1] < 1e-12) { continue; }
      for (n = 0; n < 240; n++) { s = backIn(s[0], s[1]); }
      t = backIn(s[0], s[1]);
      if (Math.abs(t[0] - s[0]) + Math.abs(t[1] - s[1]) > 1e-7) { s = exact(s[0], s[1]); if (!s) { continue; } }
      x = s[0]; y = s[1];
      for (n = 0; n < p; n++) { t = x * x - y * y + cx; y = 2 * x * y + cy; x = t; }
      if (Math.abs(x - s[0]) + Math.abs(y - s[1]) > 1e-5 || Math.abs(s[0] - cyc[0]) + Math.abs(s[1] - cyc[1]) < 1e-6) { continue; }
      for (n = 0; n < roots.length; n++) { if (Math.abs(roots[n][0] - s[0]) + Math.abs(roots[n][1] - s[1]) < 1e-5) { roots[n][2]++; break; } }
      if (n === roots.length) { roots.push([s[0], s[1], 1]); }
    }
    for (n = 0; n < roots.length; n++) { if (!r || roots[n][2] > r[2]) { r = roots[n]; } }
    if (!r) { return null; }
    // a c without an i-part: the fractal is its own mirror image in the x-axis, so the root lies on that axis and
    // the spine of the middle bulb along it
    var level = Math.abs(cy) < 1e-12 && Math.abs(sa) < 1e-12 && Math.abs(r[1]) < 1e-9;
    // 3. the spine of the middle bulb: the warmth on a grid of its own (every `st`-th place), then the way up it
    var st = Math.max(1, Math.ceil(Math.max(a1 - a0 + 1, b1 - b0 + 1) / 80)), Ww = Math.floor((a1 - a0) / st) + 3, Hw = Math.floor((b1 - b0) / st) + 3;
    var wm = new Uint8Array(Ww * Hw), wu = new Float64Array(Ww * Hw), src, om, sweeps, arm = [];
    for (j = 1; j < Hw - 1; j++) { for (i = 1; i < Ww - 1; i++) { a = a0 + (i - 1) * st; b = b0 + (j - 1) * st; if (a < nx && b < ny && mid[b * nx + a]) { wm[j * Ww + i] = 1; } } }
    function toWarm(px, py) { return [((px - X0) / cell - 0.5 - a0) / st + 1, ((py - Y0) / cell - 0.5 - b0) / st + 1]; }
    function fromWarm(gx, gy) { return [X0 + (a0 + (gx - 1) * st + 0.5) * cell, Y0 + (b0 + (gy - 1) * st + 0.5) * cell]; }
    s = toWarm(0, 0); i = Math.round(s[0]); j = Math.round(s[1]);
    if (i < 1 || j < 1 || i >= Ww - 1 || j >= Hw - 1) { return null; }
    src = j * Ww + i; wm[src] = 1;
    om = 2 / (1 + Math.sin(Math.PI / Math.max(Ww, Hw))); sweeps = Math.min(400, Math.max(60, 3 * Math.max(Ww, Hw)));
    for (n = 0; n < sweeps; n++) {
      for (k = Ww; k < Ww * (Hw - 1); k++) { if (wm[k]) { wu[k] += om * ((wu[k - 1] + wu[k + 1] + wu[k - Ww] + wu[k + Ww] + (k === src ? 1 : 0)) / 4 - wu[k]); } }
    }
    function slope(gx, gy) {
      var u = Math.floor(gx), v = Math.floor(gy), fx = gx - u, fy = gy - v, sx = 0, sy = 0, m, w2, uu, vv, kk;
      for (m = 0; m < 4; m++) {
        uu = u + (m & 1); vv = v + (m >> 1); w2 = ((m & 1) ? fx : 1 - fx) * ((m >> 1) ? fy : 1 - fy);
        if (uu < 1 || vv < 1 || uu >= Ww - 1 || vv >= Hw - 1) { continue; }
        kk = vv * Ww + uu; sx += w2 * (wu[kk + 1] - wu[kk - 1]); sy += w2 * (wu[kk + Ww] - wu[kk - Ww]);
      }
      return [sx, sy];
    }
    (function () {
      var g0 = toWarm(r[0] * ca - r[1] * sa, r[0] * sa + r[1] * ca), radii = [2, 3.5, 5, 7, 10], m, u, v, top = 0, at = null, g1, g2, l, gx, gy, sx = src % Ww, sy = (src - src % Ww) / Ww, most;
      for (m = 0; m < radii.length && !at; m++) {
        for (v = Math.max(1, Math.floor(g0[1] - radii[m])); v <= Math.min(Hw - 2, Math.ceil(g0[1] + radii[m])); v++) {
          for (u = Math.max(1, Math.floor(g0[0] - radii[m])); u <= Math.min(Ww - 2, Math.ceil(g0[0] + radii[m])); u++) {
            if (wm[v * Ww + u] && wu[v * Ww + u] > top && (u - g0[0]) * (u - g0[0]) + (v - g0[1]) * (v - g0[1]) <= radii[m] * radii[m]) { top = wu[v * Ww + u]; at = [u, v]; }
          }
        }
      }
      arm.push(g0);
      if (at && !level) {
        gx = at[0]; gy = at[1]; arm.push([gx, gy]); most = 8 * (Ww + Hw);
        for (m = 0; m < most; m++) {
          if ((gx - sx) * (gx - sx) + (gy - sy) * (gy - sy) < 1.5) { break; }
          g1 = slope(gx, gy); l = Math.sqrt(g1[0] * g1[0] + g1[1] * g1[1]);
          if (!(l > 0)) { m = most; break; }
          g2 = slope(gx + 0.25 * g1[0] / l, gy + 0.25 * g1[1] / l); l = Math.sqrt(g2[0] * g2[0] + g2[1] * g2[1]);
          if (!(l > 0)) { g2 = g1; l = Math.sqrt(g1[0] * g1[0] + g1[1] * g1[1]); }
          gx += 0.5 * g2[0] / l; gy += 0.5 * g2[1] / l; arm.push([gx, gy]);
        }
        if (m >= most) { arm = [g0]; }
      }
      arm.push([sx, sy]);
    }());
    // the arm as NA places evenly apart, from the root to 0, not rotated; the spine: the arm and its mirror image
    var NA = 24, NS = 2 * NA - 1, sp0 = new Float64Array(2 * NS), run = [0], total, want;
    for (n = 0; n < arm.length; n++) { s = fromWarm(arm[n][0], arm[n][1]); arm[n] = [s[0] * ca + s[1] * sa, -s[0] * sa + s[1] * ca]; }
    arm[0] = [r[0], r[1]]; arm[arm.length - 1] = [0, 0];
    for (n = 1; n < arm.length; n++) { run.push(run[n - 1] + Math.sqrt((arm[n][0] - arm[n - 1][0]) * (arm[n][0] - arm[n - 1][0]) + (arm[n][1] - arm[n - 1][1]) * (arm[n][1] - arm[n - 1][1]))); }
    total = run[run.length - 1];
    if (!(total > 0)) { return null; }
    for (n = 0, q = 0; n < NA; n++) {
      want = total * n / (NA - 1);
      while (q < arm.length - 2 && run[q + 1] < want) { q++; }
      t = run[q + 1] > run[q] ? (want - run[q]) / (run[q + 1] - run[q]) : 0;
      x = arm[q][0] + t * (arm[q + 1][0] - arm[q][0]); y = arm[q][1] + t * (arm[q + 1][1] - arm[q][1]);
      sp0[2 * n] = x; sp0[2 * n + 1] = y; sp0[2 * (NS - 1 - n)] = -x; sp0[2 * (NS - 1 - n) + 1] = -y;
    }
    sp0[2 * (NA - 1)] = 0; sp0[2 * (NA - 1) + 1] = 0;
    // the way up the warmth begins beside the root, not in it, and the first stretch of the arm bends by that much:
    // it is laid straight (places past the spine's ends are seen from the direction the spine ends in)
    for (n = 1; n < 4; n++) {
      sp0[2 * n] = sp0[0] + (sp0[8] - sp0[0]) * n / 4; sp0[2 * n + 1] = sp0[1] + (sp0[9] - sp0[1]) * n / 4;
      sp0[2 * (NS - 1 - n)] = -sp0[2 * n]; sp0[2 * (NS - 1 - n) + 1] = -sp0[2 * n + 1];
    }
    // the two arms meet at 0 without a bend: the places between the ends are evened out a little (three rounds)
    for (q = 0; q < 3 && !level; q++) {
      for (n = 1, x = sp0[0], y = sp0[1]; n < NS - 1; n++) {
        a = (x + 2 * sp0[2 * n] + sp0[2 * n + 2]) / 4; b = (y + 2 * sp0[2 * n + 1] + sp0[2 * n + 3]) / 4;
        x = sp0[2 * n]; y = sp0[2 * n + 1]; sp0[2 * n] = a; sp0[2 * n + 1] = b;
      }
    }
    sp0[2 * (NA - 1)] = 0; sp0[2 * (NA - 1) + 1] = 0;
    // 4. the bulbs, each with its spine (not rotated), how long that is, how many steps take the bulb onto the
    //    middle bulb, which bulb of the cycle it is (-1: none), and the two bulbs that land on it (the second is the
    //    mirror image of the first)
    var SP = [sp0], LEN = [], DEP = [0], CYC = [0], KID = [-1], SHORT = 1.0 * cell, MOST = 6000;
    function lengthOf(z) { var m, l = 0; for (m = 2; m < z.length; m += 2) { l += Math.sqrt((z[m] - z[m - 2]) * (z[m] - z[m - 2]) + (z[m + 1] - z[m - 1]) * (z[m + 1] - z[m - 1])); } return l; }
    function gapTo(z, sign, px, py) { var m, l = 1e18, u; for (m = 0; m < z.length; m += 4) { u = (sign * z[m] - px) * (sign * z[m] - px) + (sign * z[m + 1] - py) * (sign * z[m + 1] - py); if (u < l) { l = u; } } return l; }
    LEN.push(lengthOf(sp0));
    for (q = 0; q < SP.length && SP.length < MOST; q++) {
      if (CYC[q] === 1 % p || DEP[q] >= 48) { continue; }
      var z = SP[q], w = new Float64Array(2 * NS), w2 = new Float64Array(2 * NS), before, own, l;
      for (n = 0; n < NS; n++) {
        s = sq(z[2 * n] - cx, z[2 * n + 1] - cy);
        if (n && (s[0] - w[2 * n - 2]) * (s[0] - w[2 * n - 2]) + (s[1] - w[2 * n - 1]) * (s[1] - w[2 * n - 1]) > (s[0] + w[2 * n - 2]) * (s[0] + w[2 * n - 2]) + (s[1] + w[2 * n - 1]) * (s[1] + w[2 * n - 1])) { s[0] = -s[0]; s[1] = -s[1]; }
        w[2 * n] = s[0]; w[2 * n + 1] = s[1]; w2[2 * n] = -s[0]; w2[2 * n + 1] = -s[1];
      }
      l = lengthOf(w);
      if (l < SHORT) { continue; }
      before = CYC[q] < 0 ? -1 : (CYC[q] + p - 1) % p; own = -1;
      if (before >= 0) { own = gapTo(w, 1, cyc[2 * before], cyc[2 * before + 1]) <= gapTo(w, -1, cyc[2 * before], cyc[2 * before + 1]) ? 0 : 1; }
      KID[q] = SP.length;
      SP.push(w); LEN.push(l); DEP.push(DEP[q] + 1); CYC.push(own === 0 ? before : -1); KID.push(-1);
      SP.push(w2); LEN.push(l); DEP.push(DEP[q] + 1); CYC.push(own === 1 ? before : -1); KID.push(-1);
    }
    var M = SP.length;
    // 5. the bulb of every place
    var who = new Int32Array(N), px = new Float64Array(64), py = new Float64Array(64), node, hit, DEEP = 60;
    for (k = 0; k < N; k++) {
      who[k] = -1;
      if (!ins[k]) { continue; }
      if (mid[k]) { who[k] = 0; continue; }
      i = k % nx; j = (k - i) / nx; rx = X0 + (i + 0.5) * cell; ry = Y0 + (j + 0.5) * cell; x = rx * ca + ry * sa; y = -rx * sa + ry * ca;
      hit = -1;
      for (n = 0; n <= DEEP; n++) {
        px[n] = x; py[n] = y;
        if (n > 0 && (n - col[k]) % p === 0 && inMid(x, y)) { hit = n; break; }
        t = x * x - y * y + cx; y = 2 * x * y + cy; x = t;
      }
      if (hit < 0) { continue; }
      node = 0;
      for (n = hit - 1; n >= 0 && node >= 0; n--) {
        a = KID[node];
        if (a < 0) { node = -1; break; }
        node = gapTo(SP[a], 1, px[n], py[n]) <= gapTo(SP[a], -1, px[n], py[n]) ? a : a + 1;
      }
      if (node > 0) {
        d = Math.sqrt(gapTo(SP[node], 1, px[0], py[0]));
        if (d <= 0.8 * LEN[node] + 2 * cell) { who[k] = node; }
      }
    }
    // 6. who hangs on whom. PAR: the bulb a bulb hangs on (-1: none found); HOW: 0 at the beginning of that bulb's
    //    spine, 1 at its end, 2 on its side
    var PAR = new Int32Array(M), HOW = new Int8Array(M), ends = {}, key, u, v, seen, cand, bestN, bestL;
    function keyOf(zx, zy, du, dv) { return (Math.round(zx * 1e5) + du) + ',' + (Math.round(zy * 1e5) + dv); }
    for (q = 0; q < M; q++) { ends[keyOf(SP[q][2 * NS - 2], SP[q][2 * NS - 1], 0, 0)] = q; }
    for (q = 1; q < M; q++) {
      PAR[q] = -1; x = SP[q][0]; y = SP[q][1];
      if (Math.abs(x - r[0]) + Math.abs(y - r[1]) < 1e-6) { PAR[q] = 0; HOW[q] = 0; continue; }
      for (u = -1; u <= 1 && PAR[q] < 0; u++) { for (v = -1; v <= 1; v++) { a = ends[keyOf(x, y, u, v)]; if (a !== undefined && a !== q) { PAR[q] = a; HOW[q] = 1; break; } } }
      if (PAR[q] >= 0) { continue; }
      rx = x * ca - y * sa; ry = x * sa + y * ca; i = Math.floor((rx - X0) / cell); j = Math.floor((ry - Y0) / cell); seen = {}; cand = -1; bestN = 0; bestL = 0;
      for (v = Math.max(0, j - 2); v <= Math.min(ny - 1, j + 2); v++) {
        for (u = Math.max(0, i - 2); u <= Math.min(nx - 1, i + 2); u++) {
          a = who[v * nx + u];
          if (a < 0 || a === q || Math.abs(SP[a][0] - x) + Math.abs(SP[a][1] - y) < 1e-4) { continue; }
          seen[a] = (seen[a] || 0) + 1;
          if (seen[a] > bestN || (seen[a] === bestN && LEN[a] > bestL)) { bestN = seen[a]; bestL = LEN[a]; cand = a; }
        }
      }
      if (cand >= 0) { PAR[q] = cand; HOW[q] = 2; }
    }
    PAR[0] = -1;
    // 7. the chain, and what stands upright with each of its bulbs
    var kids = [], chain = [0], upOf = new Int8Array(M), inChain = new Uint8Array(M), FAM = new Int32Array(M), PIECE = new Int32Array(M), frames = [], plate = {}, LEAST = 2.5 * cell, stoodN = 0;
    for (q = 0; q < M; q++) { kids.push(null); FAM[q] = -1; PIECE[q] = -1; }
    for (q = 1; q < M; q++) { if (PAR[q] >= 0) { if (!kids[PAR[q]]) { kids[PAR[q]] = []; } kids[PAR[q]].push(q); } }
    upOf[0] = 1; inChain[0] = 1;
    for (n = 0; n < chain.length; n++) {
      b = chain[n];
      for (q = 0; kids[b] && q < kids[b].length; q++) {
        a = kids[b][q];
        if (HOW[a] !== 2 && !inChain[a]) { inChain[a] = 1; upOf[a] = upOf[b] * (HOW[a] === 1 ? 1 : -1); chain.push(a); }
      }
    }
    // a bulb's spine on the rotated plate (P), with the directions along it at its places (T), and the line the
    // bulb is laid by (E, with its directions F): the spine with its bends evened out until none is sharper than
    // the bulb is wide there, so that no place of the bulb is torn from its neighbours when the bulb stands up
    function along(P) {
      var T = new Float64Array(2 * NS), m, m0, m1, l2;
      for (m = 0; m < NS; m++) {
        m0 = Math.max(0, m - 1); m1 = Math.min(NS - 1, m + 1); l2 = Math.sqrt((P[2 * m1] - P[2 * m0]) * (P[2 * m1] - P[2 * m0]) + (P[2 * m1 + 1] - P[2 * m0 + 1]) * (P[2 * m1 + 1] - P[2 * m0 + 1])) || 1;
        T[2 * m] = (P[2 * m1] - P[2 * m0]) / l2; T[2 * m + 1] = (P[2 * m1 + 1] - P[2 * m0 + 1]) / l2;
      }
      return T;
    }
    function plateOf(bb) {
      var zz = SP[bb], P = new Float64Array(2 * NS), Ee, m, round, ok, ax, ay, bx, by, l2, wide, seg = LEN[bb] / (NS - 1), pass, ux, uy, vx, vy;
      for (m = 0; m < NS; m++) { P[2 * m] = zz[2 * m] * ca - zz[2 * m + 1] * sa; P[2 * m + 1] = zz[2 * m] * sa + zz[2 * m + 1] * ca; }
      Ee = new Float64Array(P);
      // a cycle of one bulb: the bulb is the whole fractal, far wider than a bulb of a longer cycle is beside its
      // spine, and it is laid by the straight line between the spine's ends
      if (p === 1) { for (m = 0; m < NS; m++) { Ee[2 * m] = P[0] + (P[2 * NS - 2] - P[0]) * m / (NS - 1); Ee[2 * m + 1] = P[1] + (P[2 * NS - 1] - P[1]) * m / (NS - 1); } }
      for (round = 0; round < 60 && p > 1; round++) {
        ok = true;
        for (m = 1; m < NS - 1 && ok; m++) {
          ax = Ee[2 * m] - Ee[2 * m - 2]; ay = Ee[2 * m + 1] - Ee[2 * m - 1]; bx = Ee[2 * m + 2] - Ee[2 * m]; by = Ee[2 * m + 3] - Ee[2 * m + 1];
          l2 = 0.5 * (Math.sqrt(ax * ax + ay * ay) + Math.sqrt(bx * bx + by * by)); wide = Math.min(0.45 * LEN[bb], seg * Math.min(m, NS - 1 - m));
          if (Math.abs(Math.atan2(ax * by - ay * bx, ax * bx + ay * by)) * wide > 0.9 * l2) { ok = false; }
        }
        if (ok) { break; }
        for (pass = 0; pass < 4; pass++) {
          for (m = 1, ux = Ee[0], uy = Ee[1]; m < NS - 1; m++) {
            vx = (ux + 2 * Ee[2 * m] + Ee[2 * m + 2]) / 4; vy = (uy + 2 * Ee[2 * m + 1] + Ee[2 * m + 3]) / 4;
            ux = Ee[2 * m]; uy = Ee[2 * m + 1]; Ee[2 * m] = vx; Ee[2 * m + 1] = vy;
          }
        }
      }
      return { P: P, T: along(P), E: Ee, F: along(Ee) };
    }
    // a place seen from the line a bulb is laid by: the nearest place of that line (carried on straight past its
    // ends if `past`). -> [the place of the spine that goes with it (x, y), the direction to the spine's left there
    // (x, y), how far to the left of the line the place lies, the place of the line (x, y), the direction to the
    // line's left there (x, y)]
    function chart(L, qx, qy, past) {
      var P = L.P, T = L.T, Ee = L.E, F = L.F, m, ex, ey, l2, f, dx, dy, dd, bestD = 1e18, bm = 0, bf = 0, tx, ty, l3, fx, fy, g;
      for (m = 0; m < NS - 1; m++) {
        ex = Ee[2 * m + 2] - Ee[2 * m]; ey = Ee[2 * m + 3] - Ee[2 * m + 1]; l2 = ex * ex + ey * ey;
        if (!(l2 > 0)) { continue; }
        f = ((qx - Ee[2 * m]) * ex + (qy - Ee[2 * m + 1]) * ey) / l2;
        if (!(past && m === 0) && f < 0) { f = 0; }
        if (!(past && m === NS - 2) && f > 1) { f = 1; }
        dx = qx - Ee[2 * m] - f * ex; dy = qy - Ee[2 * m + 1] - f * ey; dd = dx * dx + dy * dy;
        if (dd < bestD) { bestD = dd; bm = m; bf = f; }
      }
      g = Math.min(1, Math.max(0, bf));
      fx = F[2 * bm] * (1 - g) + F[2 * bm + 2] * g; fy = F[2 * bm + 1] * (1 - g) + F[2 * bm + 3] * g; l3 = Math.sqrt(fx * fx + fy * fy) || 1; fx /= l3; fy /= l3;
      ex = Ee[2 * bm] + bf * (Ee[2 * bm + 2] - Ee[2 * bm]); ey = Ee[2 * bm + 1] + bf * (Ee[2 * bm + 3] - Ee[2 * bm + 1]);
      tx = T[2 * bm] * (1 - g) + T[2 * bm + 2] * g; ty = T[2 * bm + 1] * (1 - g) + T[2 * bm + 3] * g; l3 = Math.sqrt(tx * tx + ty * ty) || 1; tx /= l3; ty /= l3;
      return [P[2 * bm] + bf * (P[2 * bm + 2] - P[2 * bm]), P[2 * bm + 1] + bf * (P[2 * bm + 3] - P[2 * bm + 1]), -ty, tx, (qx - ex) * -fy + (qy - ey) * fx, ex, ey, -fy, fx];
    }
    for (n = 0; n < chain.length; n++) {
      b = chain[n];
      if (LEN[b] < LEAST) { continue; }
      FAM[b] = b; plate[b] = plateOf(b); stoodN++;
      for (q = 0; kids[b] && q < kids[b].length; q++) {
        a = kids[b][q];
        if (HOW[a] !== 2) { continue; }
        x = SP[a][0]; y = SP[a][1]; s = chart(plate[b], x * ca - y * sa, x * sa + y * ca, false);
        frames.push(s[0], s[1], s[2], s[3], s[5], s[6], s[7], s[8]); todo = [a];
        while (todo.length) {
          e = todo.pop();
          if (inChain[e] || FAM[e] >= 0) { continue; }
          FAM[e] = b; PIECE[e] = frames.length / 8 - 1;
          for (i = 0; kids[e] && i < kids[e].length; i++) { todo.push(kids[e][i]); }
        }
      }
    }
    // a place whose bulb was not found, or whose bulb hangs on nothing that was found, goes with the nearest place
    // whose bulb stands upright: on this coarse grid the small bulbs are not told apart (nor always joined), and
    // they would lie flat beside the bulbs that stand
    var line = new Int32Array(N), head = 0, tail = 0, near, got = new Int32Array(N);
    for (k = 0; k < N; k++) { if (who[k] >= 0 && FAM[who[k]] >= 0) { got[k] = who[k]; line[tail++] = k; } else { got[k] = -2; } }
    while (head < tail) {
      k = line[head++]; i = k % nx; j = (k - i) / nx;
      for (n = 0; n < 4; n++) {
        near = n === 0 ? (i > 0 ? k - 1 : -1) : n === 1 ? (i < nx - 1 ? k + 1 : -1) : n === 2 ? (j > 0 ? k - nx : -1) : (j < ny - 1 ? k + nx : -1);
        if (near >= 0 && got[near] === -2) { got[near] = got[k]; line[tail++] = near; }
      }
    }
    for (k = 0; k < N; k++) { who[k] = ins[k] && got[k] >= 0 ? got[k] : -1; }
    return {
      who: who, count: stoodN,
      at: function (bb, qx, qy) {
        var f = bb >= 0 ? FAM[bb] : -1, m, c2, far2, gx, gy, hx2, hy2;
        if (f < 0) { return null; }
        m = PIECE[bb];
        if (m < 0) { c2 = chart(plate[f], qx, qy, true); return [c2[0], c2[1], c2[2], c2[3], c2[4], upOf[f], f * 4096]; }
        // a stiff piece: where it lies beside the line it is laid by, it stands beside the spine
        gx = frames[8 * m + 6]; gy = frames[8 * m + 7]; hx2 = frames[8 * m + 2]; hy2 = frames[8 * m + 3];
        far2 = (qx - frames[8 * m + 4]) * gy + (qy - frames[8 * m + 5]) * -gx;
        return [frames[8 * m] + far2 * hy2, frames[8 * m + 1] + far2 * -hx2, hx2, hy2, (qx - frames[8 * m + 4]) * gx + (qy - frames[8 * m + 5]) * gy, upOf[f], f * 4096 + m + 1];
      }
    };
  }
  function cModel(cx, cy, across, pal, stood) {
    var x = 0, y = 0, t, n, i, j, k, p = 0, zx, zy, cyc = [], M, ca = 1, sa = 0, look, steps = 0;
    // the cycle the path of 0 settles on, if it has settled: its points, the first the one the path comes to every p steps.
    // Where one cycle is about to give way to another the path settles slowly: it is followed further before it is given up.
    var LOOKS = [3000, 20000, 200000], NEAR = [1e-6, 1e-6, 3e-6];
    for (look = 0; look < LOOKS.length && !p; look++) {
      for (n = 0; n < LOOKS[look]; n++) { t = x * x - y * y + cx; y = 2 * x * y + cy; x = t; if (x * x + y * y > 16) { return null; } }
      steps += LOOKS[look]; zx = x; zy = y;
      for (n = 1; n <= 64; n++) { t = x * x - y * y + cx; y = 2 * x * y + cy; x = t; if (Math.abs(x - zx) + Math.abs(y - zy) < NEAR[look]) { p = n; break; } }
      x = zx; y = zy;
    }
    if (p) {
      for (n = 0; n < (p - steps % p) % p; n++) { t = x * x - y * y + cx; y = 2 * x * y + cy; x = t; }
      for (n = 0; n < p; n++) { cyc.push(x, y); t = x * x - y * y + cx; y = 2 * x * y + cy; x = t; }
    }
    M = p ? p * Math.ceil(200 / p) : 200;
    // a first look, coarser still: where the fractal lies and which way it is long
    var g = 0.04, m = 101, sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0, cnt = 0, pts = [], a, rot, rots, X0, X1, Y0, Y1, rx, ry, half;
    for (j = 0; j < m; j++) {
      for (i = 0; i < m; i++) {
        x = -2 + i * g; y = -2 + j * g; zx = x; zy = y;
        for (n = 0; n < 120; n++) { t = x * x - y * y + cx; y = 2 * x * y + cy; x = t; if (x * x + y * y > 16) { break; } }
        if (n >= 120) { pts.push(zx, zy); sx += zx; sy += zy; cnt++; }
      }
    }
    if (cnt < 12) { return null; }
    sx /= cnt; sy /= cnt;
    for (i = 0; i < cnt; i++) { x = pts[2 * i] - sx; y = pts[2 * i + 1] - sy; sxx += x * x; syy += y * y; sxy += x * y; }
    sxx /= cnt; syy /= cnt; sxy /= cnt; rot = 0;
    if (Math.abs(cy) >= 1e-9 && !(Math.abs(sxx - syy) < 1e-4 * (sxx + syy) && Math.abs(sxy) < 1e-4 * (sxx + syy))) {
      a = 0.5 * Math.atan2(2 * sxy, sxx - syy) * 180 / Math.PI; rots = [((-a) % 360 + 360) % 360, ((180 - a) % 360 + 360) % 360]; rot = Math.round(rots[0]);
      for (i = 0; i < 2; i++) { t = rots[i] * Math.PI / 180; if (cx * Math.sin(t) + cy * Math.cos(t) <= 0) { rot = Math.round(rots[i]); break; } }
    }
    ca = Math.cos(rot * Math.PI / 180); sa = Math.sin(rot * Math.PI / 180);
    X0 = 1e9; X1 = -1e9; Y0 = 1e9; Y1 = -1e9;
    for (i = 0; i < cnt; i++) {
      rx = pts[2 * i] * ca - pts[2 * i + 1] * sa; ry = pts[2 * i] * sa + pts[2 * i + 1] * ca;
      if (rx < X0) { X0 = rx; } if (rx > X1) { X1 = rx; } if (ry < Y0) { Y0 = ry; } if (ry > Y1) { Y1 = ry; }
    }
    X0 -= 0.06 + g; X1 += 0.06 + g; half = Math.max(Math.abs(Y0), Math.abs(Y1)) + 0.06 + g; Y0 = -half; Y1 = half;
    // the grid on the rotated plate: which places stay, and for the bulb each lies in how many steps take it onto
    // the bulb that holds 0, counted round the cycle (the bulb's colour follows from that number: hue)
    var cell = (X1 - X0) / across, nx = across, ny = Math.max(2, Math.ceil((Y1 - Y0) / cell)), N = nx * ny;
    var ins = new Uint8Array(N), col = new Uint8Array(N), far = new Float32Array(N), d, best, q;
    for (j = 0; j < ny; j++) {
      for (i = 0; i < nx; i++) {
        rx = X0 + (i + 0.5) * cell; ry = Y0 + (j + 0.5) * cell; x = rx * ca + ry * sa; y = -rx * sa + ry * ca;
        for (n = 0; n < M; n++) { t = x * x - y * y + cx; y = 2 * x * y + cy; x = t; if (x * x + y * y > 16) { break; } }
        if (n < M) { continue; }
        k = j * nx + i; ins[k] = 1;
        if (p > 1) {
          best = 1e9; q = 0;
          for (n = 0; n < p; n++) { d = (x - cyc[2 * n]) * (x - cyc[2 * n]) + (y - cyc[2 * n + 1]) * (y - cyc[2 * n + 1]); if (d < best) { best = d; q = n; } }
          col[k] = (p - q) % p;
        }
      }
    }
    // how far each place is from the nearest place that does not stay (in grid steps, squared): two sweeps
    var INF = 1e12, f = new Float64Array(Math.max(nx, ny)), dd = new Float64Array(Math.max(nx, ny)), v = new Int32Array(Math.max(nx, ny)), z = new Float64Array(Math.max(nx, ny) + 1), sq = new Float64Array(N);
    function sweep(len) {
      var kk = 0, qq, s;
      v[0] = 0; z[0] = -INF; z[1] = INF;
      for (qq = 1; qq < len; qq++) {
        do { s = ((f[qq] + qq * qq) - (f[v[kk]] + v[kk] * v[kk])) / (2 * qq - 2 * v[kk]); } while (s <= z[kk] && --kk >= 0);
        kk++; v[kk] = qq; z[kk] = s; z[kk + 1] = INF;
      }
      kk = 0;
      for (qq = 0; qq < len; qq++) { while (z[kk + 1] < qq) { kk++; } dd[qq] = (qq - v[kk]) * (qq - v[kk]) + f[v[kk]]; }
    }
    for (i = 0; i < nx; i++) {
      for (j = 0; j < ny; j++) { f[j] = ins[j * nx + i] ? INF : 0; }
      sweep(ny);
      for (j = 0; j < ny; j++) { sq[j * nx + i] = dd[j]; }
    }
    for (j = 0; j < ny; j++) {
      for (i = 0; i < nx; i++) { f[i] = sq[j * nx + i]; }
      sweep(nx);
      for (i = 0; i < nx; i++) { far[j * nx + i] = ins[j * nx + i] ? Math.max(0, Math.sqrt(dd[i]) - 0.5) * cell : 0; }
    }
    // the shape: a place of the grid that stays, or lies beside one, is a corner; above and below
    var at = new Int32Array(N), P = [], Nn = [], C = [], I = [], count = 0, hx, hy, l, c3, b, i0, i1, j0, j1, places = 0, k2, grey = pal[0];
    // a bulb's colour is the slides' own: the number of the cycle's bulb its places come to, which is the steps onto the middle bulb counted back round the cycle
    function hue(kk) { return pal[(p > 1 ? (p - col[kk]) % p : 0) % pal.length]; }
    for (k = 0; k < N; k++) { at[k] = -1; }
    for (j = 0; j < ny; j++) {
      for (i = 0; i < nx; i++) {
        k = j * nx + i; b = ins[k]; c3 = b ? hue(k) : null;
        if (b) { places++; }
        if (!b) {
          for (j0 = Math.max(0, j - 1); j0 <= Math.min(ny - 1, j + 1) && !c3; j0++) {
            for (i0 = Math.max(0, i - 1); i0 <= Math.min(nx - 1, i + 1); i0++) { k2 = j0 * nx + i0; if (ins[k2]) { c3 = hue(k2); break; } }
          }
          if (!c3) { continue; }
        }
        i0 = Math.max(0, i - 1); i1 = Math.min(nx - 1, i + 1); j0 = Math.max(0, j - 1); j1 = Math.min(ny - 1, j + 1);
        hx = (far[j * nx + i1] - far[j * nx + i0]) / ((i1 - i0) * cell); hy = (far[j1 * nx + i] - far[j0 * nx + i]) / ((j1 - j0) * cell);
        l = Math.sqrt(hx * hx + hy * hy + 1); rx = X0 + (i + 0.5) * cell; ry = Y0 + (j + 0.5) * cell;
        at[k] = count; count += 2;
        P.push(rx, ry, far[k], rx, ry, -far[k]); Nn.push(-hx / l, -hy / l, 1 / l, -hx / l, -hy / l, -1 / l);
        C.push(c3[0], c3[1], c3[2], 255, c3[0], c3[1], c3[2], 255);
      }
    }
    for (j = 0; j < ny - 1; j++) {
      for (i = 0; i < nx - 1; i++) {
        k = j * nx + i; i0 = at[k]; i1 = at[k + 1]; j0 = at[k + nx]; j1 = at[k + nx + 1];
        if (i0 < 0 || i1 < 0 || j0 < 0 || j1 < 0 || !(ins[k] || ins[k + 1] || ins[k + nx] || ins[k + nx + 1])) { continue; }
        I.push(i0, i1, j1, i0, j1, j0, i0 + 1, j1 + 1, i1 + 1, i0 + 1, j0 + 1, j1 + 1);
      }
    }
    if (!I.length) { return null; }
    // where the picture looks: the places that stay, with room about them (taken from this grid, not from the first
    // look, whose places are far apart: the picture would change its size in steps as c moves)
    var V0 = 1e9, V1 = -1e9, VH = 0;
    for (j = 0; j < ny; j++) {
      for (i = 0; i < nx; i++) {
        if (!ins[j * nx + i]) { continue; }
        rx = X0 + (i + 0.5) * cell; ry = Math.abs(Y0 + (j + 0.5) * cell);
        if (rx < V0) { V0 = rx; } if (rx > V1) { V1 = rx; } if (ry > VH) { VH = ry; }
      }
    }
    V0 -= 0.12; V1 += 0.12; VH += 0.12;
    // the bulbs stood upright (part C): every place that stands upright with a bulb of the chain is there a second
    // time, rotated a quarter round that bulb's spine: over the place of the spine it lay beside, as high as it lay
    // to the spine's left, and as thick there as it is high on the plate
    var S = stood ? cStood({ cx: cx, cy: cy, p: p, cyc: cyc, ca: ca, sa: sa, X0: X0, Y0: Y0, cell: cell, nx: nx, ny: ny, ins: ins, col: col }) : null;
    var high = 0, flatN = I.length, A, at2, id2, h, tx, ty, an, at3, e0, e1, e2, e3, lim, src;
    if (S) {
      at2 = new Int32Array(N); id2 = new Int32Array(N); lim = 9 * cell * cell;
      for (k = 0; k < N; k++) {
        at2[k] = -1;
        if (at[k] < 0) { continue; }
        i = k % nx; j = (k - i) / nx; src = ins[k] ? S.who[k] : -1;
        if (!ins[k]) {
          for (j0 = Math.max(0, j - 1); j0 <= Math.min(ny - 1, j + 1) && src < 0; j0++) {
            for (i0 = Math.max(0, i - 1); i0 <= Math.min(nx - 1, i + 1); i0++) { k2 = j0 * nx + i0; if (ins[k2] && S.who[k2] >= 0) { src = S.who[k2]; break; } }
          }
        }
        rx = X0 + (i + 0.5) * cell; ry = Y0 + (j + 0.5) * cell; A = S.at(src, rx, ry);
        if (!A) { continue; }
        h = far[k]; b = at[k]; tx = A[3]; ty = -A[2];
        at3 = Nn[3 * b] * tx + Nn[3 * b + 1] * ty; an = Nn[3 * b] * A[2] + Nn[3 * b + 1] * A[3];
        at2[k] = count; id2[k] = A[6]; count += 2;
        P.push(A[0] - A[5] * h * A[2], A[1] - A[5] * h * A[3], A[5] * A[4], A[0] + A[5] * h * A[2], A[1] + A[5] * h * A[3], A[5] * A[4]);
        Nn.push(at3 * tx - A[5] * Nn[3 * b + 2] * A[2], at3 * ty - A[5] * Nn[3 * b + 2] * A[3], A[5] * an, at3 * tx + A[5] * Nn[3 * b + 2] * A[2], at3 * ty + A[5] * Nn[3 * b + 2] * A[3], A[5] * an);
        C.push(C[4 * b], C[4 * b + 1], C[4 * b + 2], 255, C[4 * b], C[4 * b + 1], C[4 * b + 2], 255);
        if (Math.abs(A[4]) + h > high) { high = Math.abs(A[4]) + h; }
      }
      // a square of the grid stands upright if its four corners do, as one piece, and it is not torn on the way
      function apart(u, v) { return (P[3 * u] - P[3 * v]) * (P[3 * u] - P[3 * v]) + (P[3 * u + 1] - P[3 * v + 1]) * (P[3 * u + 1] - P[3 * v + 1]) + (P[3 * u + 2] - P[3 * v + 2]) * (P[3 * u + 2] - P[3 * v + 2]) > lim; }
      for (j = 0; j < ny - 1; j++) {
        for (i = 0; i < nx - 1; i++) {
          k = j * nx + i; e0 = at2[k]; e1 = at2[k + 1]; e2 = at2[k + nx]; e3 = at2[k + nx + 1];
          if (e0 < 0 || e1 < 0 || e2 < 0 || e3 < 0 || id2[k] !== id2[k + 1] || id2[k] !== id2[k + nx] || id2[k] !== id2[k + nx + 1]) { continue; }
          if (!(ins[k] || ins[k + 1] || ins[k + nx] || ins[k + nx + 1])) { continue; }
          if (apart(e0, e1) || apart(e1, e3) || apart(e3, e2) || apart(e2, e0) || apart(e0 + 1, e1 + 1) || apart(e1 + 1, e3 + 1) || apart(e3 + 1, e2 + 1) || apart(e2 + 1, e0 + 1)) { continue; }
          I.push(e0, e1, e3, e0, e3, e2, e0 + 1, e3 + 1, e1 + 1, e0 + 1, e2 + 1, e3 + 1);
        }
      }
    }
    return { p: new Float32Array(P), n: new Float32Array(Nn), c: new Uint8Array(C), i: new Uint32Array(I), period: p, places: places, rot: rot,
             stood: S ? S.count : 0, upright: (I.length - flatN) / 3,
             view: { pxu: Math.min(866 / (V1 - V0), 430 / (2 * VH), 500 / (2 * VH * 0.62 + 2 * high * 0.79)), xc: (V0 + V1) / 2, yc: 0, mid: [480, 300], el: 38, az: 0 } };
  }
  // the coarse shape of c = x + y i goes to the picture (once for all that is asked before the page next draws).
  // moving: a slider is being moved: fewer places, and the shape shows also over the shapes worked out for the c before
  var liveDue = 0, liveAsk = null;
  function cLive(x, y, moving) {
    if (CK === null || !SOURCE || !SOURCE.live || !CU.live) { return; }
    liveAsk = [x, y, moving];
    if (liveDue) { return; }
    liveDue = window.setTimeout(function () {
      var a = liveAsk, m = chosen === CK ? cModel(a[0], a[1], CU.live[a[2] ? 0 : 1], CU.colours, !!CU.stood) : null;
      liveDue = 0; SOURCE.live(CK, m, a[2]);
      if (cust.stood !== !!(m && m.stood)) { cust.stood = !!(m && m.stood); cShow(); }
      if (cust.live !== !!m) { cust.live = !!m; cShow(); }
    }, 0);
  }
  // what the row says, and which buttons rest
  function cShow() {
    var i, off, t, W, far;
    if (CK === null) { return; }
    W = CU.words; off = cResting();
    if (cRow) { cRow.hidden = chosen !== CK; }
    for (i = 0; i < stageButtons.length; i++) { stageButtons[i].disabled = off; }
    if (cGo) { cGo.disabled = !cust.tool || !cust.inside || cust.state === 'asked' || cHas(); }
    if (cust.moved ? !cust.peek : !cust.inside) { t = W.dust; }           // a slider that is being moved: the c it passes
    else if (cust.state === 'asked') { t = W.working + (cust.said ? ' ' + cust.said : '') + ' (' + Math.round((new Date().getTime() - cust.t0) / 1000) + ' s)'; }
    else if (cust.state === 'failed') { t = cust.why; }
    else if (cHas()) { t = W.done.split('@').join(cName()); }
    // (the sentence on the coarse shape: the flat fractal alone, with its bulbs stood upright, or with none found to stand)
    else { t = (cust.tool ? W.idle : W.alone).split('@').join(W.coarse[CU.stood ? (cust.stood ? 1 : 2) : 0]); }
    if (cNote && cNote.textContent !== t) { cNote.textContent = t; }
    if (cBar) {
      i = cust.state === 'asked' && chosen === CK;
      if (cBar.hidden !== !i) { cBar.hidden = !i; }
      if (i) { far = Math.round(cFar() * 1000) / 10; cBar.firstChild.style.width = far + '%'; cBar.setAttribute('aria-valuenow', String(Math.round(far))); }
    }
    // the words also stand over the picture while it is empty; over the coarse shape they would hide it
    if (cWait) { i = off && !cust.live; if (cWait.textContent !== (i ? t : '')) { cWait.textContent = i ? t : ''; } cWait.hidden = !i; }
  }
  // how far the working out has come, 0 to 1: what the work said last, moved on by the time since (towards the end of
  // the part it is in, which it nears and does not reach); before the work says anything, Python loads. Never back.
  function cFar() {
    var now = new Date().getTime(), s;
    if (cust.share < 0) { s = HEAD * (1 - Math.exp((cust.t0 - now) / 8000)); }
    else {
      s = cust.share;
      if (cust.upto > s && cust.left > 0) { s += (cust.upto - s) * 0.9 * (1 - Math.exp((cust.heardAt - now) / (cust.left * SLOW * 1000))); }
      s = HEAD + (1 - HEAD) * s;
    }
    if (s > cust.bar) { cust.bar = s; }
    return Math.min(0.99, cust.bar);
  }
  // while the tool works, the row counts the seconds and the bar moves
  function cClock(going) {
    if (cust.clock) { window.clearInterval(cust.clock); cust.clock = 0; }
    if (going) { cust.clock = window.setInterval(cShow, 250); }
  }
  // the shapes of the reader's own fractal go (they are of another c, or of another way): its picture is empty
  function cDrop() {
    if (DATA.set[CK]) { delete DATA.set[CK]; }
    delete ready[CK]; delete pictures[CK]; cust.key = '';
    if (SOURCE && SOURCE.put) { SOURCE.put(CK, null); }
    if (chosen === CK) { command++; halt(); shown.k = CK; shown.f = -1; progress(); word(); told(); }
  }
  function cAsk() {
    if (CK === null || !cust.tool || !cust.inside || cHas() || (cust.state === 'asked' && cust.asked === cKey())) { return; }
    cust.state = 'asked'; cust.asked = cKey(); cust.said = ''; cust.why = ''; cust.t0 = new Date().getTime(); cust.go = true;
    cust.share = -1; cust.upto = 0; cust.left = 0; cust.bar = 0;
    cClock(true); cShow();
    cust.tool.ask(CU.slide, cust.x, cust.y, way);
  }
  // asked without a press: on the slide that is shown, for a c the reader had worked out on a slide before
  function cAuto() {
    if (CK === null || chosen !== CK || !cust.tool || !cust.go || cust.tool.held() || cust.state === 'failed') { return; }
    cAsk();
  }
  // the flat fractal of c = cx + cy i, small: the places that stay when they are squared and moved by c over and over
  // are dark. -> does the path of 0 stay? (a c whose path flies off gives dust, which has no bulbs)
  function cDraw(cx, cy) {
    var g, im, w, h, px, py, x = 0, y = 0, t, n, i, v, stays = true;
    for (n = 0; n < 600; n++) { t = x * x - y * y + cx; y = 2 * x * y + cy; x = t; if (x * x + y * y > 16) { stays = false; break; } }
    if (!cPrev || !cPrev.getContext) { return stays; }
    g = cPrev.getContext('2d'); w = cPrev.width; h = cPrev.height; im = g.createImageData(w, h);
    for (py = 0; py < h; py++) {
      for (px = 0; px < w; px++) {
        x = (px + 0.5 - w / 2) * 3.6 / w; y = (h / 2 - py - 0.5) * 3.6 / w;
        for (n = 0; n < 90; n++) { t = x * x - y * y + cx; y = 2 * x * y + cy; x = t; if (x * x + y * y > 16) { break; } }
        v = n >= 90 ? 38 : 255 - Math.min(84, n * 4);
        i = (py * w + px) * 4; im.data[i] = v; im.data[i + 1] = v; im.data[i + 2] = n >= 90 ? 46 : v; im.data[i + 3] = 255;
      }
    }
    g.putImageData(im, 0, 0);
    return stays;
  }
  function cFields(x, y) {
    if (cIn.x) { cIn.x.value = String(x); } if (cIn.xn) { cIn.xn.value = String(x); }
    if (cIn.y) { cIn.y.value = String(y); } if (cIn.yn) { cIn.yn.value = String(y); }
  }
  function cBox(v, lo, hi, was) { v = parseFloat(v); return isNaN(v) ? was : Math.max(lo, Math.min(hi, Math.round(v * 1e6) / 1e6)); }
  // another c: what was worked out is of the c before. mine: the reader set it here (the tool is told)
  function cSet(x, y, mine) {
    x = cBox(x, CU.box[0], CU.box[1], cust.x); y = cBox(y, CU.box[2], CU.box[3], cust.y);
    if (x !== cust.x || y !== cust.y) {
      cust.x = x; cust.y = y; cust.state = 'idle'; cust.asked = ''; cust.go = false; cClock(false);
      if (cust.key || DATA.set[CK]) { cDrop(); }
      if (mine && cust.tool) { cust.tool.set(x, y); }
    }
    cust.moved = false; cFields(x, y); cust.inside = cDraw(x, y); cShow(); cLive(x, y, false);
  }
  // a slider that is being moved: the small picture, the number and the coarse shape follow, c is set when the slider is let go
  function cPeek() {
    var x = cBox(cIn.x.value, CU.box[0], CU.box[1], cust.x), y = cBox(cIn.y.value, CU.box[2], CU.box[3], cust.y);
    if (cIn.xn) { cIn.xn.value = String(x); } if (cIn.yn) { cIn.yn.value = String(y); }
    cust.moved = true; cust.peek = cDraw(x, y); cShow(); cLive(x, y, true);
  }

  // the button of the part that plays fills from the left as the part's time goes by; data-p says how far (0 to 1)
  function fill(n, p) {
    var i, b = null;
    for (i = 0; i < stageButtons.length; i++) { if (stageButtons[i].getAttribute('data-n') === String(n)) { b = stageButtons[i]; } }
    if (filled && filled !== b) { filled.style.backgroundImage = ''; filled.removeAttribute('data-p'); }
    filled = (b && p < 1) ? b : null;
    if (b && p < 1) {
      b.style.backgroundImage = 'linear-gradient(to right, ' + DONE + ' ' + (p * 100).toFixed(1) + '%, ' + LEFT + ' ' + (p * 100).toFixed(1) + '%)';
      b.setAttribute('data-p', p.toFixed(3));
    } else if (b) { b.style.backgroundImage = ''; b.removeAttribute('data-p'); }
  }
  function progress() {
    var e;
    if (!seq) { fill(-1, 1); return; }
    e = seq[pos];
    fill(e.n, e.all > 0 ? Math.min(1, (e.t0 + Math.min(acc, e.ms)) / e.all) : 1);
  }
  // the play button says what a press on it does now
  function word() {
    if (!playButton) { return; }
    playButton.textContent = (seq && timer) ? (playButton.getAttribute('data-pause') || 'Pause') : playWord;
    playButton.setAttribute('data-going', (seq && timer) ? '1' : '0');
  }

  // the frames of the parts n0 to n1 in order: each for one beat, the last frame of a part for its hold
  function steps(k, n0, n1) {
    var set = DATA.set[k], beat = 1000 / set.fps, out = [], n, i, st;
    for (n = n0; n <= n1; n++) {
      st = set.stages[n];
      for (i = st.first; i <= st.last; i++) { out.push({ f: i, n: n, ms: i === st.last ? set.hold[n] : beat }); }
    }
    return out;
  }
  // for every entry of a list that plays: the time of its part's entries before it (t0) and of them all (all).
  // The time of the list's last entry does not count: nothing comes after it.
  function timed(list) {
    var tot = {}, i, e;
    for (i = 0; i < list.length; i++) { e = list[i]; e.t0 = tot[e.n] || 0; tot[e.n] = e.t0 + (i < list.length - 1 ? e.ms : 0); }
    for (i = 0; i < list.length; i++) { list[i].all = tot[list[i].n]; }
    return list;
  }
  function isStill(n) {
    var i;
    for (i = 0; i < DATA.still.length; i++) { if (DATA.still[i] === n) { return true; } }
    return false;
  }

  function halt() {
    if (timer) { cancelFrame(timer); timer = 0; }
    seq = null;
  }
  // when nothing plays, the frames of the fractals not yet seen are decoded, one fractal after the other
  function rest() {
    var i;
    for (i = 0; i < order.length; i++) {
      if (!ready[order[i]]) { ensure(order[i]).then(function () { if (!timer) { rest(); } }); return; }
    }
  }
  function ended() { seq = null; progress(); word(); rest(); }
  function tick(t) {
    var moved = false, d;
    timer = 0;
    if (!seq) { return; }
    if (lastT >= 0) {
      d = Math.max(t - lastT, 0);
      if (d > LONGEST) { d = Math.min(seq[pos].ms, LONGEST); }      // after a pause: on from where it was, one frame at most
      acc += d;
    }
    lastT = t;
    while (pos < seq.length - 1 && acc >= seq[pos].ms) { acc -= seq[pos].ms; pos++; moved = true; }
    if (moved) { show(playing, seq[pos].f); mark(seq[pos].n); }
    if (pos < seq.length - 1) { progress(); timer = nextFrame(tick); } else { ended(); }
  }
  // plays the list on fractal k and stays on its last frame; the picture before stays until the frames of k are decoded
  function run(k, list) {
    var mine;
    if (!DATA.set[k]) { return; }
    mine = ++command;
    halt();
    chosen = k; markFractal(k);
    ensure(k).then(function () {
      if (mine !== command) { return; }
      seq = timed(list); pos = 0; acc = 0; lastT = -1; playing = k;
      show(k, seq[0].f); if (!mark(seq[0].n)) { told(); }
      if (seq.length > 1) { timer = nextFrame(tick); progress(); word(); } else { ended(); }
    });
  }
  // a pause keeps the place in what plays; going on takes it up there
  function pause() { if (seq && timer) { cancelFrame(timer); timer = 0; word(); rest(); } }
  function goOn() { if (seq && !timer) { lastT = -1; timer = nextFrame(tick); word(); } }

  // from part 0 through every part to the end of the last, and it stays there
  function playAll(k) { run(k, steps(k, 0, DATA.set[k].stages.length - 1)); }
  // on from the frame that shows through every part after it; from the very end, or with nothing shown yet, from part 0
  function playOn(k) {
    var set = DATA.set[k], last = set.stages.length - 1, n = shown.n, f = shown.f;
    if (shown.k !== k || n < 0 || n > last || f < set.stages[n].first || f >= set.stages[last].last) { playAll(k); return; }
    if (f >= set.stages[n].last) { run(k, steps(k, n + 1, last)); return; }
    run(k, steps(k, n, last).slice(f - set.stages[n].first));
  }
  function playStage(k, n) {
    var set = DATA.set[k], before;
    if (isStill(n)) { run(k, [{ f: set.stages[n].last, n: n, ms: 0 }]); return; }
    if (n < 1) { run(k, steps(k, n, n)); return; }               // a first part that plays: from its own first frame
    before = set.stages[n - 1].last;
    run(k, [{ f: before, n: n, ms: (shown.k === k && shown.f === before) ? 1000 / set.fps : LEAD }].concat(steps(k, n, n)));
  }
  // another fractal: the same part, as far into it; it plays on if the picture was playing, and rests if it rested
  function toFractal(k) {
    var set, was, n, last, going, off, list;
    // the reader's own fractal, not worked out: its picture is empty, and it is asked for if the tool says its c is in use
    if (k === CK && !cHas()) { command++; halt(); chosen = k; markFractal(k); shown.k = k; shown.f = -1; progress(); word(); told(); cLive(cust.x, cust.y, false); cAuto(); return; }
    set = DATA.set[k]; was = shown.k !== null ? DATA.set[shown.k] : null; n = shown.n; last = set.stages.length - 1; going = !!(seq && timer);
    if (!was || n < 0 || n > last || !was.stages[n]) { playAll(k); return; }
    off = Math.min(Math.max(shown.f - was.stages[n].first, 0), set.stages[n].last - set.stages[n].first);
    list = steps(k, n, last).slice(off);
    if (going && list.length > 1) { run(k, list); } else { run(k, [{ f: set.stages[n].first + off, n: n, ms: 0 }]); }
  }
  // A press that carries data-anew (the tool sets it when a slide that waited is shown) plays from the first picture.
  function onPlay() {
    if (cResting()) { playButton.removeAttribute('data-anew'); return; }
    if (playButton.getAttribute('data-anew')) { playButton.removeAttribute('data-anew'); playAll(chosen); return; }
    if (seq && timer) { pause(); } else if (seq) { goOn(); } else { playOn(chosen); }
  }

  function onFractal(k) { return function () { toFractal(k); }; }
  function onStage(n) { return function () { if (!cResting()) { playStage(chosen, n); } }; }
  (function () {
    var i, b;
    for (i = 0; i < fractalButtons.length; i++) { b = fractalButtons[i]; b.onclick = onFractal(b.getAttribute('data-k')); }
    if (wayPick) { wayPick.onchange = function () { setWay(wayPick.value); }; }
    if (way2Pick) {
      for (i = 0; AWAY2 && i < way2Pick.options.length; i++) {
        b = way2Pick.options[i];
        if (!held2(b.value)) { b.setAttribute('data-word', b.textContent); b.textContent = b.textContent + ' ' + String.fromCharCode(8599); }
      }
      way2Pick.value = String(way2); markWay2(); way2Pick.onchange = pickWay2;
    }
    for (i = 0; i < stageButtons.length; i++) {
      b = stageButtons[i];
      if (b.getAttribute('data-n') !== null) { b.onclick = onStage(parseInt(b.getAttribute('data-n'), 10)); }
      else { b.onclick = onPlay; }
    }
  }());
  if (doc.addEventListener) {
    doc.addEventListener('visibilitychange', function () { if (!doc.hidden && shown.k !== null) { show(shown.k, shown.f); } }, false);
  }
  // what else follows the picture: f(k, n) is called with the fractal and the part that show, whenever they change
  window.SLIDE_FOLLOW = function (f) { watchers.push(f); if (shown.n >= 0) { f(shown.k === null ? chosen : shown.k, shown.n, shown.f); } };
  // a slide with ways: the tool tells the way the reader picked on another slide
  window.SLIDE_WAY = setWay;
  if (wayPick) { setWay(way, true); }
  if (CK !== null) {
    (function () {
      var i;
      if (cIn.x && cIn.y) {
        cIn.x.oninput = cPeek; cIn.y.oninput = cPeek;
        cIn.x.onchange = function () { cSet(cIn.x.value, cust.y, true); }; cIn.y.onchange = function () { cSet(cust.x, cIn.y.value, true); };
        // a slider let go where it was taken up tells no change: a moment later, if no change came, the picture is
        // again that of the c that is set
        cIn.x.onpointerup = cIn.y.onpointerup = cIn.x.onkeyup = cIn.y.onkeyup = cIn.x.onblur = cIn.y.onblur = function () {
          window.setTimeout(function () { if (cust.moved) { cSet(cust.x, cust.y, false); } }, 60);
        };
      }
      if (cIn.xn) { cIn.xn.onchange = function () { cSet(cIn.xn.value, cust.y, true); }; }
      if (cIn.yn) { cIn.yn.onchange = function () { cSet(cust.x, cIn.yn.value, true); }; }
      if (cGo) { cGo.onclick = cAsk; }
      cFields(cust.x, cust.y); cust.inside = cDraw(cust.x, cust.y); cShow();
      // the coarse shape needs no tool: a page that can draw it offers the reader's own fractal also when it stands alone
      if (SOURCE && SOURCE.live && CU.live) {
        for (i = 0; i < fractalButtons.length; i++) { if (fractalButtons[i].getAttribute('data-k') === CK) { fractalButtons[i].hidden = false; } }
      }
      // tool: { ask(slide, x, y, way), set(x, y), held() -> is this slide waiting, not shown }
      window.SLIDE_CUSTOM = {
        on: function (tool) {
          cust.tool = tool;
          for (i = 0; i < fractalButtons.length; i++) { if (fractalButtons[i].getAttribute('data-k') === CK) { fractalButtons[i].hidden = false; } }
          cShow();
        },
        // the c the tool holds, whenever the tool says anything: a c it has not said before is taken
        take: function (x, y, go) {
          var t = x + ',' + y;
          if (t !== cust.heard) { cust.heard = t; cSet(x, y, false); }
          if (x === cust.x && y === cust.y) { cust.go = !!go; }
          cAuto();
        },
        // what the work says: words, and after them, each behind a bar, how far it has come (0 to 1), how far it
        // will have come when this part ends, and the seconds the part still takes where it was measured
        said: function (text) {
          var p = String(text).split('|'), a = parseFloat(p[1]), b = parseFloat(p[2]), c = parseFloat(p[3]);
          if (cust.state !== 'asked') { return; }
          cust.said = p[0];
          if (a >= 0 && a <= 1) { cFar(); cust.share = a; cust.upto = b >= a && b <= 1 ? b : a; cust.left = c > 0 ? c : 0; cust.heardAt = new Date().getTime(); }
          cShow();
        },
        made: function (x, y, w, data) {
          if (x + ',' + y + ',' + w !== cKey() || !data || !data.set || !data.shapes) { return; }
          delete ready[CK]; delete pictures[CK];
          DATA.set[CK] = data.set; if (SOURCE && SOURCE.put) { SOURCE.put(CK, data.shapes); }
          cust.key = cKey(); cust.state = 'made'; cClock(false); cShow();
          if (chosen !== CK) { return; }
          if (cust.tool && cust.tool.held()) { run(CK, [{ f: data.set.stages[0].first, n: 0, ms: 0 }]); } else { playAll(CK); }
        },
        failed: function (x, y, w, why) {
          if (x + ',' + y + ',' + w !== cust.asked || cust.state !== 'asked') { return; }
          cust.state = 'failed'; cust.why = String(why); cClock(false); cShow();
        },
        shown: cAuto
      };
    }());
  }

  // a slide that waits for the reader (its menu says what is shown) rests on its first picture; any other plays
  if (DATA.rest) { run(chosen, [{ f: DATA.set[chosen].stages[0].first, n: 0, ms: 0 }]); } else { playAll(chosen); }
}());
