(function () {
  // SLIDE_DATA: { order: [k], size: [w, h], views: 3, first: o, fade: ms, boxes: [[left, top, right, bottom]],
  //               set: { k: { mime, frames: [base64] } } }
  // The slide has one shape (order holds its one number) and views * options + 1 frames. Frame views * o + v is
  // option o (numbered from 0, in the lists' order) in view v (0 .. views - 1). The last frame holds all the shapes
  // as small pictures; boxes says where each option's cell lies in it. View number `views` is the view of all the
  // shapes. The first list chooses the option, the second list a second option beside it (its empty entry: none).
  // Nothing plays: the page shows what was chosen last, and goes over to it evenly.
  var DATA = SLIDE_DATA;
  var doc = document;
  var canvas = doc.getElementById('pic');
  var ctx = canvas && canvas.getContext ? canvas.getContext('2d') : null;
  var linesA = doc.getElementById('lines'), linesB = doc.getElementById('lines2');
  var pA = linesA.getElementsByTagName('p'), pB = linesB.getElementsByTagName('p');
  var viewButtons = doc.getElementById('views').getElementsByTagName('button');
  var list = doc.getElementById('option'), list2 = doc.getElementById('second');
  var order = DATA.order, W = DATA.size[0], H = DATA.size[1];
  var OPTIONS = DATA.boxes.length;
  var VIEWS = DATA.views;
  var ALL = VIEWS;         // the number of the view of all the shapes
  var FADE = DATA.fade;    // a change of picture goes over evenly in this time
  var LONGEST = 250;       // the longest step of the screen's clock that counts in full; a longer one is a pause
  var GUARD = 1500;        // a loaded frame whose decoding does not answer is taken as ready after this long
  var INK = '#1f2328', PAPER = '#ffffff';
  var FACE = 'px system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif';
  var LETTER = 24;         // two shapes side by side: the size of the lettering above each, in points of the picture
  var ROW = 31;            // ... its rows are this far apart
  var EDGE = 20;           // ... it keeps this far from the left and right edge of its half
  var FOOT = 8;            // ... its last row stands this far above its shape's picture
  var DROP = 26;           // ... the two pictures stand this far under the middle, to leave room for the lettering
  var DARK = 4, THIN = 2;  // all the shapes: how wide the frame round the chosen cell is, and round the second one

  var chosen = order[0];   // the one shape of this slide
  var option = DATA.first; // the option the first list shows
  var second = -1;         // the option the second list shows; -1: none
  var view = 0;            // the view of the pressed view button
  var shown = null;        // what the picture shows or is going over to: { o, s, v }
  var command = 0;         // counts what was asked for; an older asking gives way to a newer one
  var ready = null;        // a promise that holds when every frame is decoded
  var pictures = null;     // the decoded frames
  var lastT = -1, timer = 0;
  var fading = false, fadeAt = 0;
  var before = null, after = null, beforeCtx = null, afterCtx = null;      // two pictures kept aside for going over evenly

  function nextFrame(f) {
    if (window.requestAnimationFrame) { return window.requestAnimationFrame(f); }
    return window.setTimeout(function () { f(new Date().getTime()); }, 16);
  }

  function spare() {
    var c = null, g = null;
    try { c = doc.createElement('canvas'); c.width = W; c.height = H; g = c.getContext('2d'); } catch (e) { g = null; }
    return g ? { c: c, g: g } : null;
  }
  (function () {
    var a = ctx && FADE > 0 ? spare() : null, b = a ? spare() : null;
    if (a && b) { before = a.c; beforeCtx = a.g; after = b.c; afterCtx = b.g; }
  }());

  // every frame is loaded and decoded before any of them is shown
  function decodeOne(set, i, into) {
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
      into[i] = im;
      im.src = 'data:' + set.mime + ';base64,' + set.frames[i];
    });
  }
  function ensure() {
    var set, into, jobs, i;
    if (ready) { return ready; }
    set = DATA.set[chosen]; into = []; jobs = [];
    for (i = 0; i < set.frames.length; i++) { jobs.push(decodeOne(set, i, into)); }
    ready = Promise.all(jobs).then(function () { pictures = into; return into; });
    return ready;
  }

  // a frame is put on a picture at a place; a frame that cannot be drawn leaves its place white
  function lay(g, f, x, y, w, h) {
    var im = pictures ? pictures[f] : null;
    if (!im || !im.complete || !im.naturalWidth) { return; }
    try { g.drawImage(im, x, y, w, h); } catch (e) { }
  }
  function ring(g, b, wide) {
    g.lineWidth = wide; g.strokeStyle = INK;
    g.strokeRect(b[0], b[1], b[2] - b[0], b[3] - b[1]);
  }
  // one of two shapes side by side: its picture at half size from x0 on, and above it its number and its entry's
  // words, broken into rows that fit the half
  function half(g, o, v, x0) {
    var w = W / 2, h = H / 2, y0 = (H - h) / 2 + DROP;
    var words = String(list.options[o].text).split(' '), parts = [{ t: (o + 1) + '.', bold: true }];
    var rows = [], row = [], x = 0, i, j, wide, gap, y;
    lay(g, VIEWS * o + v, x0, y0, w, h);
    for (i = 0; i < words.length; i++) { if (words[i] !== '') { parts.push({ t: words[i], bold: false }); } }
    g.font = LETTER + FACE; gap = g.measureText(' ').width;
    for (i = 0; i < parts.length; i++) {
      g.font = (parts[i].bold ? 'bold ' : '') + LETTER + FACE;
      wide = g.measureText(parts[i].t).width;
      if (row.length && x + gap + wide > w - 2 * EDGE) { rows.push(row); row = []; x = 0; }
      if (row.length) { x += gap; }
      parts[i].x = x; row.push(parts[i]); x += wide;
    }
    rows.push(row);
    g.fillStyle = INK; g.textBaseline = 'alphabetic';
    y = y0 - FOOT - (rows.length - 1) * ROW;
    for (j = 0; j < rows.length; j++) {
      for (i = 0; i < rows[j].length; i++) {
        g.font = (rows[j][i].bold ? 'bold ' : '') + LETTER + FACE;
        g.fillText(rows[j][i].t, x0 + EDGE + rows[j][i].x, y + j * ROW);
      }
    }
  }
  // the whole picture for a state: one shape, two shapes side by side, or all the shapes with the chosen ones framed
  function compose(g, st) {
    g.globalAlpha = 1;
    g.fillStyle = PAPER; g.fillRect(0, 0, W, H);
    if (st.v === ALL) {
      lay(g, VIEWS * OPTIONS, 0, 0, W, H);
      if (st.s >= 0 && st.s !== st.o) { ring(g, DATA.boxes[st.s], THIN); }
      ring(g, DATA.boxes[st.o], DARK);
    } else if (st.s < 0) {
      lay(g, VIEWS * st.o + st.v, 0, 0, W, H);
    } else {
      half(g, st.o, st.v, 0);
      half(g, st.s, st.v, W / 2);
    }
  }
  function mix(a) {
    try {
      ctx.globalAlpha = 1;
      if (a < 1) { ctx.drawImage(before, 0, 0, W, H); ctx.globalAlpha = a; }
      ctx.drawImage(after, 0, 0, W, H);
      ctx.globalAlpha = 1;
    } catch (e) { }
  }
  // the picture goes over to the state's picture; the very first picture is put up at once
  function paint(st) {
    var first = shown === null;
    shown = st;
    if (!ctx) { return; }
    if (first || !after) { compose(ctx, st); fading = false; return; }
    try { beforeCtx.globalAlpha = 1; beforeCtx.drawImage(canvas, 0, 0, W, H); } catch (e) { }
    compose(afterCtx, st);
    fading = true; fadeAt = 0;
    if (!timer) { lastT = -1; timer = nextFrame(tick); }
  }

  // which line shows: the line of the option, or the one line of the view of all the shapes. While a second option
  // is chosen the second line's place stays on the page in every view (in the view of all the shapes it is empty),
  // so that a view button never moves the buttons under the lines.
  function fits(el, st, o) {
    if (el.getAttribute('data-all') !== null) { return st.v === ALL; }
    if (st.v === ALL) { return false; }
    return el.getAttribute('data-o') === String(o);
  }
  function markLines(st) {
    var two = st.s >= 0 && st.v !== ALL, i;
    for (i = 0; i < pA.length; i++) { pA[i].className = fits(pA[i], st, st.o) ? 'on' : ''; }
    for (i = 0; i < pB.length; i++) { pB[i].className = (two && fits(pB[i], st, st.s)) ? 'on' : ''; }
    linesA.setAttribute('data-view', String(st.v));
    linesB.setAttribute('data-view', String(st.v));
    linesB.className = st.s >= 0 ? 'lines' : 'lines off';
    canvas.className = st.v === ALL ? 'cells' : '';
  }
  function markView(v) {
    var i;
    for (i = 0; i < viewButtons.length; i++) {
      viewButtons[i].setAttribute('aria-pressed', viewButtons[i].getAttribute('data-v') === String(v) ? 'true' : 'false');
    }
  }
  function setLists() {
    var a = String(option), b = second < 0 ? '' : String(second);
    if (list.value !== a) { list.value = a; }
    if (list2.value !== b) { list2.value = b; }
  }
  // a list's entry as a whole number inside its range, whatever its field holds
  function listed(el, least) {
    var p = parseInt(el.value, 10);
    if (!(p >= least)) { p = least; }
    if (p > OPTIONS - 1) { p = OPTIONS - 1; }
    return p;
  }

  function tick(t) {
    var d = 0, a;
    timer = 0;
    if (lastT >= 0) {
      d = Math.max(t - lastT, 0);
      if (d > LONGEST) { d = LONGEST; }      // after a pause: on from where it was
    }
    lastT = t;
    if (fading) {
      fadeAt += d; a = fadeAt / FADE;
      if (a >= 1) { a = 1; fading = false; }
      mix(a);
    }
    if (fading) { timer = nextFrame(tick); }
  }
  // after a change: the pressed button and the lists follow at once, the line and the picture as soon as the
  // frames are decoded (the picture before stays until then)
  function show() {
    var mine = ++command;
    markView(view); setLists();
    ensure().then(function () {
      var st;
      if (mine !== command) { return; }
      st = { o: option, s: second, v: view };
      markLines(st);
      paint(st);
    });
  }
  // a click on the picture while all the shapes show: the shape of the cell under it is chosen and shown alone
  function onPicture(e) {
    var r, x, y, i, b, dx, dy, d, best = -1, least = 0;
    if (!shown || shown.v !== ALL || view !== ALL) { return; }
    e = e || window.event;
    r = canvas.getBoundingClientRect();
    if (!e || !r || !(r.width > 0) || !(r.height > 0)) { return; }
    x = (e.clientX - r.left) * W / r.width; y = (e.clientY - r.top) * H / r.height;
    for (i = 0; i < OPTIONS; i++) {
      b = DATA.boxes[i]; dx = x - (b[0] + b[2]) / 2; dy = y - (b[1] + b[3]) / 2; d = dx * dx + dy * dy;
      if (best < 0 || d < least) { best = i; least = d; }
    }
    option = best; view = 0;
    show();
  }
  function onView(v) { return function () { view = v; show(); }; }
  (function () {
    var i, b;
    for (i = 0; i < viewButtons.length; i++) { b = viewButtons[i]; b.onclick = onView(parseInt(b.getAttribute('data-v'), 10)); }
    list.onchange = function () { option = listed(list, 0); show(); };
    list2.onchange = function () { second = listed(list2, -1); show(); };
    canvas.onclick = onPicture;
  }());
  if (doc.addEventListener) {
    doc.addEventListener('visibilitychange', function () { if (!doc.hidden && shown && ctx && !fading) { compose(ctx, shown); } }, false);
  }

  show();
}());
