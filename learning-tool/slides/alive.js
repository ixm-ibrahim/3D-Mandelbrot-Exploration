(function () {
  'use strict';
  // alive.js : the picture of a slide of part A. The page carries the frame page's engine (alive.py), which draws
  // part A's steps live; this script sets it to the frame the slide's player (cslide_script.js) shows.
  //   SLIDE_LIVE: { steps: [the engine's steps the slide goes through], levels: [[places per unit, how dense a flat page]],
  //                 set: { k: [for each frame: the step's number, 1 when the slice shows, the sliders' values] } }
  // A frame in the middle of a motion is drawn coarse and at the first level, so that the motion runs; the frame a
  // step ends on, and a frame the slide rests on for a moment, is drawn at the level the Resolution menu says.
  var doc = document, LIVE = window.SLIDE_LIVE, DATA = window.SLIDE_DATA, LT = window.__lt || {};
  var pic = doc.getElementById('yb'), menu = doc.getElementById('v3dres');
  var own = { v3dout: 'yzo', v3din: 'yzi', v3dreset: 'yz' };
  var now = { k: null, f: 0 }, level = 0, timer = 0;

  function ends(k, f) {
    var st = DATA.set[k].stages, i;
    for (i = 0; i < st.length; i++) { if (st[i].last === f) { return true; } }
    return false;
  }
  function draw(rest) {
    if (now.k === null || !LT.drive) { return; }
    var st = LIVE.set[now.k][now.f], q = LIVE.levels[rest ? level : 0];
    LT.quality(q[0], q[1]);
    LT.drive(LIVE.steps[st[0]], +now.k, st.slice(2), st[1], rest ? 0 : 1);
    pic.setAttribute('data-shown', '1'); pic.setAttribute('data-frame', String(now.f));
    pic.setAttribute('data-level', String(rest ? level : 0)); pic.setAttribute('data-step', LIVE.steps[st[0]]);
  }
  function show() {
    var rest = ends(now.k, now.f);
    clearTimeout(timer); draw(rest);
    if (!rest) { timer = setTimeout(function () { draw(true); }, 300); }
  }
  Object.keys(own).forEach(function (id) {
    var b = doc.getElementById(id);
    if (b) { b.onclick = function () { doc.getElementById(own[id]).click(); }; }
  });
  if (menu) { menu.onchange = function () { level = menu.selectedIndex; if (now.k !== null) { show(); } }; }

  window.SLIDE_SOURCE = {
    ready: function () {
      return new Promise(function (done) {
        var t0 = Date.now();
        (function wait() { if (LT.ready || Date.now() - t0 > 12000) { done(); } else { setTimeout(wait, 40); } }());
      });
    },
    follow: function (k, n, f) { now.k = String(k); now.f = f; show(); }
  };
}());
