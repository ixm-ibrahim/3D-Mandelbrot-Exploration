# -*- coding: utf-8 -*-
"""clean_page.py : VERSION 1 OF THE FORMULA FOR SPACE, AND SQUARES OF SPACE BESIDE IT, ON A PAGE OF THEIR OWN (site_formula/clean.html).

The start of the work on the formula anew. The page holds one rule, version 1 (formula.version(1): the rule as it
stood at the tag formula-v1; 0 of 40,000 points differ for each of eight c), and nothing of the versions after it:
no box Rule, no notes on them, no test of the tool beside it. What it keeps of formula_page.py is the ray-traced
picture (formula_rt.js, its rule 1) and the controls: the four fractals, the Mandelbrot solid, a c of the reader's
own with sliders that are followed as they move, the iterations, the colours, the axes, the view.

Beside version 1 the box Rule holds squares of space (SQUARES; formula_rt.js rules 21 to 25; ?v=1 opens version 1): one
formula p <- square(p) + c for every c, with c a point of space (the box c height). Each squares |p| (c = 0 is a ball) and is
z z on the flat page. They are in the page alone: formula.py has no such rule, and --check is of version 1.

A fractal's lines are c's own (formula.py's spine, arm and ends of the middle bulb; for a c of the reader's own
formula_c.js works them out, FC.lines). A c without lines (one bulb alone, or dust) is folded about the real line.

    python slides/clean_page.py            makes site_formula/clean.html
    python slides/clean_page.py --check    and the page's rule against formula.version(1), cut by cut, and its controls
"""
import os, sys, json, math, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import formula as FM
import formula_page as FP

OUT = os.path.join(os.path.dirname(HERE), 'site_formula', 'clean.html')
RULE = 'v1'                           # the name the reach of a solid is kept under (formula_page.reach)
# key, name, c, the angle the plate is rotated by (degrees, as the slides rotate it), what the page says of it
FRACTALS = (
    ('basilica', 'Basilica', -1 + 0j, 0.0, 'c = -1. A cycle of 2: two bulbs meet at each end of the middle bulb, and the spine is the real line.'),
    ('rabbit', 'Rabbit', FM.FRACTALS[1][1], 230.0, 'c = -0.122561 + 0.744862i. A cycle of 3: three bulbs meet at each end. c is the centre of its bulb of the Mandelbrot set.'),
    ('twisted', 'Twisted', FM.FRACTALS[3][1], 240.0, 'c = 0.255 + 0.555i. A cycle of 4: four bulbs meet at each end. c is not the centre of its bulb of the Mandelbrot set: every bulb leans one way round, and the spine is bent.'),
    ('sanmarco', 'San Marco', -0.75 + 0j, 0.0, 'c = -0.75: where the Basilica\'s bulb of the Mandelbrot set touches the big one. Two bulbs meet at each end and the spine is straight.'),
)
MAND = {'name': 'Mandelbrot', 'mand': 1, 'cuts': None,
        'about': 'The Mandelbrot solid: every point of space is taken as c = (x + y i, h) itself, and the path of 0 under step 2 is followed. A point is kept if 0 never leaves. '
                 'Step 1 is not in it: its lines belong to one c\'s middle bulb, and here every point has its own c. The flat page is the Mandelbrot set.',
        'rt': dict(FP.MAND['rt'])}
# the squares of space the page shows beside version 1 (formula_rt.js rules 21 to 24): key -> name, the rule in words
SQUARES = {
    25: ('four pages on the spine', "THE SQUARE OF FOUR PAGES, its pages standing on the middle bulb's spine. One number is taken from c: the direction e in which the spine leaves 0.\n"
                                    "     p is turned by 1/e (the spine comes to lie on the real line),  squared as below,  and turned by e·e.     On the flat page that is z·z.\n\n"
                                    "The square. A direction is the number zeta = tan(half the angle from the real line) · e^(i · the place round the real line).\n"
                                    "     zeta <- 2 zeta / (1 - zeta^4),      |p| <- |p|·|p|\n"
                                    "before that the length s of zeta is set so that the flat and the upright page come out as z·z:  2 s / (1 - s^4) = tan(the angle from the real line),\n"
                                    "and beside a page the place round the real line is drawn towards the page or away from it, so that the square stretches as much across a page as along it.\n"
                                    "Four pages go through the real line: the flat one, the upright one, and the two between them at 45 degrees. On the flat and the upright\n"
                                    "page the square is z·z. Nothing is torn anywhere: the pages between are folded."),
    22: ('four pages on the real line', "THE SQUARE OF FOUR PAGES, its pages standing on the real line, for every c alike (nothing is taken from c).\n\n"
                                        "A direction is the number zeta = tan(half the angle from the real line) · e^(i · the place round the real line).\n"
                                        "     zeta <- 2 zeta / (1 - zeta^4),      |p| <- |p|·|p|\n"
                                        "before that the length s of zeta is set so that the flat and the upright page come out as z·z:  2 s / (1 - s^4) = tan(the angle from the real line),\n"
                                        "and beside a page the place round the real line is drawn towards the page or away from it, so that the square stretches as much across a page as along it."),
    21: ('quaternion', "THE QUATERNION'S SQUARE, kept to the three directions 1, i, j:\n     (x, y, h) <- (x·x - y·y - h·h,  2 x y,  2 x h)\n"
                       "The angle from the real line is doubled, the place round the real line stays. Every page through the real line is z·z,\nand the whole page across the real line is squeezed onto the real line."),
    23: ('both angles doubled', "BOTH ANGLES OF THE BALL DOUBLED: round the line straight up, and up from the flat page:\n     z <- z·z · (|z|·|z| - h·h) / (|z|·|z|),      h <- 2 |z| h"),
    24: ('two flat squares', "TWO FLAT SQUARES (the bicomplex number's square). The point is two flat numbers, a = x + (y - h) i and b = x + (y + h) i, and so is c.\n"
                             "     a <- a·a + c's a,      b <- b·b + c's b\nThe point is kept if both stay: it lies in the flat fractal moved up by h and in the one moved down by h."),
}
WORDS = dict(FP.CUSTOM_WORDS, cannot='This browser cannot make the picture: it needs WebGL 2 with pictures of decimal numbers.')


def facts(c):
    """what the page says of a fractal's lines: c's own"""
    c = complex(c); e = FM.spine_dir(c); r = FM.root(c); L, A, q = FM.measures(c); P = FM.spine(c)
    bent = 'is straight' if P is None else 'is bent: it lies up to %.3f off that direction, and the root is %.4f from 0' % (np.abs((P * np.conj(e)).imag).max(), abs(r))
    return {'c': '%g %s %gi' % (c.real, '+' if c.imag >= 0 else '-', abs(c.imag)), 'e': '%.2f' % math.degrees(math.atan2(e.imag, e.real)), 'L': '%.4f' % L, 'A': '%.4f' % A, 'q': int(q),
            'period': int(FM.period(c)), 'bent': bent}


def data():
    FM.version(1); FP.RULE = RULE; out = {}; order = []
    for key, name, c, ang, about in FRACTALS:
        turn = math.radians(ang); d = facts(c); r = FP.rt(c, turn, own=True); r.update(FP.reach(c, turn))            # (own: c's own lines, as version 1 has them)
        d.update(name=name, about=about, cuts=None, rt=r); out[key] = d; order.append(key); print('%-10s L %s  A %s  q %d  reach %s' % (name, d['L'], d['A'], d['q'], r['box']), flush=True)
    out['mand'] = dict(MAND); return out, order


def page():
    D, order = data()
    js, fc = (open(os.path.join(HERE, f), encoding='utf-8').read() for f in ('formula_rt.js', 'formula_c.js'))
    if '</script' in js.lower() + fc.lower(): raise SystemExit('a script of the page holds the end of a script')
    cu = FP.custom(); cu['words'] = WORDS
    html = PAGE.replace('/*RULES*/', ''.join('<option value="%d">square: %s</option>' % (k, v[0]) for k, v in SQUARES.items())).replace(
        '/*RULESJS*/', json.dumps({str(k): {'name': v[0], 'text': v[1]} for k, v in SQUARES.items()})).replace('/*RT*/', js).replace('/*FC*/', fc).replace('/*ROW*/', FP.custom_row()).replace('/*CUSTOM*/', json.dumps(cu))
    html = html.replace('/*ORDER*/', json.dumps(order)).replace('/*DATA*/', json.dumps(D, separators=(',', ':')))
    os.makedirs(os.path.dirname(OUT), exist_ok=True); open(OUT, 'w', encoding='utf-8').write(html)
    print('%s  %.2f MB' % (OUT, os.path.getsize(OUT) / 1e6)); return OUT


PAGE = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Version 1 clean page</title>
<meta name="claude:search" content="An interactive page for version 1 of a formula that extends the Julia sets of z squared plus c, and the Mandelbrot set, into three dimensions. Pick the Basilica, the Rabbit, Twisted, San Marco, the Mandelbrot solid or any c of your own (disconnected ones too) and turn and zoom the ray-traced solid; sliders are followed live, with an iterations box, colours by bulb, by page or by path, and axes with a grid. Below the picture: three cuts through the solid and the rule written out. A 3D fractal explorer, a clean starting point with one rule and no later versions.">
<style>
:root{--ink:#1f2328;--grey:#6e7278;--line:#d9dce0;--blue:#3a7acc;--paper:#fff;--soft:#f5f6f7}
*{box-sizing:border-box}body{margin:0;font:16px/1.5 "Segoe UI",Arial,"DejaVu Sans",sans-serif;color:var(--ink);background:var(--paper)}
main{max-width:1000px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:25px;line-height:1.25;margin:6px 0 4px}h2{font-size:18px;margin:30px 0 8px}
.status{color:var(--grey);margin:0 0 14px}.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}
.sep{width:1px;height:26px;background:var(--line);margin:0 4px}[hidden]{display:none!important}
button,select{font:inherit;padding:6px 13px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink);cursor:pointer}
select{padding:6px 8px}
button:hover{background:var(--soft)}button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
button:disabled{color:#b3b6ba;cursor:default;background:var(--paper)}
button:focus-visible,select:focus-visible,input:focus-visible{outline:2px solid var(--blue);outline-offset:1px}
/* the menus stay at the top of the page while it is scrolled */
#bar{position:sticky;top:0;z-index:5;background:var(--paper);margin:0 -16px;padding:6px 16px 6px;border-bottom:1px solid var(--line);font-size:14px}
#bar .row{margin:5px 0;gap:6px}#bar button,#bar select{padding:4px 9px}#bar .sep{height:22px;margin:0 2px}
#bar .lab{color:var(--grey)}
@media (max-height:640px),(max-width:640px){#bar{position:static}}
.num{display:inline-flex;align-items:center;gap:3px}
.num input,.custom input[type=number]{font:inherit;width:6.6em;padding:4px 6px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink);-moz-appearance:textfield;appearance:textfield}
.num input{width:4.6em}
input[type=number]::-webkit-outer-spin-button,input[type=number]::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
button.st{padding:4px 0!important;width:28px;text-align:center}
.custom{display:flex;flex-wrap:wrap;gap:4px 12px;align-items:center;margin:5px 0;padding:6px 8px;border:1px solid var(--line);border-radius:8px;background:var(--soft)}
.custom canvas{flex:0 0 auto;width:98px;height:70px;aspect-ratio:auto;cursor:default;border:1px solid var(--line);border-radius:6px;background:#fff}
.custom .cset{display:flex;flex:1 1 300px;flex-wrap:wrap;gap:6px 14px;align-items:center}.custom .pick{display:inline-flex;align-items:center;gap:4px}
.custom input{font:inherit;margin:0}.custom input[type=range]{width:190px;margin:0 4px}
.custom p{flex:1 1 100%;margin:0;color:#3a424b}
#cwait{position:absolute;left:0;top:0;right:0;bottom:0;margin:0;display:flex;align-items:center;justify-content:center;text-align:center;padding:20px 12%;background:#fafafa;font-size:17px}
#stage{position:relative;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fafafa;touch-action:none;margin:10px auto 0;max-width:max(420px,calc((100vh - var(--bar,150px) - 20px)*1.6))}
canvas{display:block;width:100%;height:auto;aspect-ratio:16/10;cursor:grab}canvas:active{cursor:grabbing}
#note{position:absolute;left:10px;bottom:8px;max-width:calc(100% - 20px);color:var(--grey);font-size:14px;pointer-events:none;background:rgba(250,250,250,.82);padding:1px 7px;border-radius:5px}
#key{position:absolute;right:12px;top:10px;font-size:14px;background:rgba(255,255,255,.85);padding:4px 9px;border-radius:6px;max-width:60%}
#key i{display:inline-block;width:11px;height:11px;border-radius:2px;margin:0 5px 0 10px;vertical-align:-1px}#key span{white-space:nowrap}
#about{margin:8px 0 0;min-height:3em}
pre{background:var(--soft);border:1px solid var(--line);border-radius:8px;padding:12px 14px;overflow-x:auto;font:14px/1.5 Consolas,"DejaVu Sans Mono",monospace}
#cuts{width:100%;height:auto;border:1px solid var(--line);border-radius:8px;display:block}
.cap{color:var(--grey);font-size:14px;margin:6px 0 0}
</style></head><body><main>
<h1>A formula for space: version 1, and squares of space</h1>
<p class="status" id="status"></p>
<div id="bar">
<div class="row"><span id="fr" class="row" style="margin:0"></span></div>
/*ROW*/<div class="row" id="opts">
<label class="lab" for="ver">Rule</label><select id="ver"><option value="1">version 1</option>/*RULES*/</select><label class="lab" for="ch" id="chlab">c height</label><input type="number" id="ch" step="0.05" value="0" style="width:5.5em" aria-label="The height of c, a point of space"><span class="sep"></span>
<span class="lab" id="itlab">Iterations</span><span class="num" role="group" aria-labelledby="itlab"><button type="button" class="st" id="itm" aria-label="Fewer iterations">&minus;</button><input type="number" id="it" min="1" max="5000" step="any" value="80" aria-label="Iterations: how many steps a point is followed"><button type="button" class="st" id="itp" aria-label="More iterations">+</button></span>
<span class="sep"></span><label class="lab" for="colour">Colour</label><select id="colour"><option value="0">plain</option><option value="1">by bulb</option><option value="2">by page</option><option value="3">by path</option></select>
<span class="sep"></span><button id="axes" aria-pressed="false">Axes and grid</button><span class="sep"></span>
<button id="reset">Reset view</button><button id="top">From above</button><button id="sidev">From the side</button>
<button id="zin">Zoom in</button><button id="zout">Zoom out</button><button id="mid">To the middle bulb</button>
</div>
</div>
<p class="cap" id="about"></p>
<div id="stage"><canvas id="rt" width="800" height="500"></canvas><div id="key"></div><div id="note"></div><p id="cwait" hidden></p></div>
<p class="cap"><span id="rtstate"></span> <span id="tint"></span></p>

<h2>The three pages through 0</h2>
<img id="cuts" alt="The flat page, the upright page and the page across">
<p class="cap" id="cutcap"></p>

<h2>The rule</h2>
<p>The flat formula z&middot;z + c takes every bulb of the fractal onto the next bulb of its chain, one to one, and folds only the middle bulb (the one that holds 0) double. So the rule names the middle bulb's three lines alone: the spine (through 0 to the root, where the bulb hangs on the next), the arm (across the spine at 0) and the upright (straight up at 0). A point that is followed forward comes to them by itself.</p>
<pre id="step"></pre>
<p class="cap" id="nums"></p>
<p class="cap">The rule and its lines: <code>learning-tool/slides/formula.py</code>, <code>formula.version(1)</code>. This page: <code>learning-tool/slides/clean_page.py</code>; the rule for the picture: <code>formula_rt.js</code> (rule 1); the lines of a c of your own: <code>formula_c.js</code>.</p>
</main>
<script>
/*RT*/
</script>
<script id="fcsrc">
/*FC*/
</script>
<script>
"use strict";
const DATA=/*DATA*/, ORDER=/*ORDER*/, CU=/*CUSTOM*/;
const NOTE="Drag to turn about the middle of the picture (after Reset view: about 0). Wheel, pinch or double-click: zoom in on the place under the pointer (shift-double-click: out). Shift-drag or right-drag: move.";
const TINTS=["","Colour: each bulb of the flat fractal has its own; a point that is laid down takes the colour of the bulb it is laid onto, so an upright bulb and its flat twin share one.",
  "Colour by the first quarter a point is given.","Colour by how near to 0 the point's path comes."];
const Q=new URLSearchParams(location.search);
// the squares of space: one formula for every c, and c a point of space. Each squares |p|, and is z z on the flat page.
const RULES=/*RULESJS*/;
function ruleShow(){const R=RULES[verSel];
  $("status").textContent=R?"A square of space ("+R.name+"): p <- square(p) + c, the same for every c, and c a point of space. No lines are taken from the fractal."
    :"Version 1. One step, repeated on the point itself: the point is laid down beside one of three pages, then squared.";
  $("step").textContent=R?R.text+"\n\nA point p = (x, y, h) is kept if it never leaves the ball of radius 4 under  p <- square(p) + c,  c = (c's x, c's y, c height).\nThe Mandelbrot solid of this rule: the point is c, and 0 is followed.":RULE1;
  $("ch").hidden=$("chlab").hidden=!R;}
let cur=DATA[Q.get("f")]&&Q.get("f")!=="typed"?Q.get("f"):ORDER[0], rtOK=null, wait=false;
let steps=80, dustAdd=5, axes=false, colour=0, verSel=RULES[Q.get("v")]?parseInt(Q.get("v"),10):Q.get("v")==="1"?1:25, cH=parseFloat(Q.get("h"))||0, RULE1="";      // steps: the iterations of a fractal that has an inside; dustAdd: for dust, how many more than 0 takes to leave
const rc=document.getElementById("rt"), $=id=>document.getElementById(id);
function el(t,a,txt){const e=document.createElement(t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;}
function press(box,val){for(const b of box.children)if(b.tagName==="BUTTON")b.setAttribute("aria-pressed",b.dataset.v===val?"true":"false");}
function rtState(s){window.RTSTATE=s;const z=s.zoom;$("rtstate").textContent="Seen "+(z>=100?Math.round(z):z>=10?z.toFixed(1):z.toFixed(2))+" times as large"+(s.end?" (as far in as the numbers go)":"")+(s.done?".":s.coarse?", coarse picture.":", sharpening.");}
// a button that is held goes on: once, and after a moment ten times a second (a key on it: once)
function hold(b,fn){let t=0,i=0;const stop=()=>{clearTimeout(t);clearInterval(i);t=i=0;};
  b.addEventListener("pointerdown",e=>{if(e.button!==0||b.disabled)return;stop();fn();t=setTimeout(()=>{i=setInterval(fn,100);},420);});
  for(const n of ["pointerup","pointerleave","pointercancel","blur"])b.addEventListener(n,stop);b.addEventListener("click",e=>{if(e.detail===0)fn();});}
// ---------------------------------------------------------------- the iterations: how many steps a point is followed
// A fractal that falls to dust keeps no point for ever: 0 itself leaves after D.esc steps. For it the count is D.esc
// and a few more (dustAdd), so it follows c; what is typed for such a c is kept as that "few more".
function effSteps(){const D=DATA[cur];return D&&D.typed&&D.esc>0?Math.max(2,Math.min(5000,D.esc+dustAdd)):steps;}
function itSet(n){n=Math.round(parseFloat(n));if(isNaN(n)){$("it").value=String(effSteps());return;}n=Math.max(1,Math.min(5000,n));const D=DATA[cur];
  if(D&&D.typed&&D.esc>0)dustAdd=n-D.esc;else steps=n;$("it").value=String(effSteps());if(rtOK){RT.rounds(effSteps());D.cuts=null;cutShow();cutsLater();}}
function itStep(dir){const n=effSteps(),g=dir>0?n:n-1,k=g<20?1:g<200?10:g<2000?100:500;itSet(n+dir*k);}
// ---------------------------------------------------------------- a c of the reader's own
// own: the row is open (the button Custom is pressed). cust: its c = x + y i; key: the c that DATA.typed was worked out
// for; state: idle, asked (the working out is under way), failed (why); esc: after how many steps 0 leaves (0: it
// stays); inc: what one press of - or + adds. job: a c is being worked out; the c the row has when the answer
// comes is asked next, so a slider that is dragged is followed as fast as the working out goes.
let own=false, fcw=null, fcurl=null, fcn=0, waiting=null, job=null, cutT=0;
const cust={x:CU.c[0],y:CU.c[1],key:"",state:"idle",why:"",esc:0,inc:0.1};
function cKey(){return cust.x+","+cust.y;}
function cHas(){return !!DATA.typed&&cust.key===cKey()&&rtOK!==false;}
function cBox(v,lo,hi,was){v=parseFloat(v);return isNaN(v)?was:Math.max(lo,Math.min(hi,Math.round(v*1e9)/1e9));}
function cFields(x,y){$("cx").value=String(x);$("cxn").value=String(x);$("cy").value=String(y);$("cyn").value=String(y);}
function escOf(cx,cy){let x=0,y=0,t;for(let n=1;n<=4000;n++){t=x*x-y*y+cx;y=2*x*y+cy;x=t;if(x*x+y*y>16)return n;}return 0;}
// the flat fractal of c = cx + cy i, small: the places that stay are dark
function cDraw(cx,cy){const pv=$("cprev"),g=pv.getContext("2d"),w=pv.width,h=pv.height,im=g.createImageData(w,h);let x,y,t,n;
  for(let py=0;py<h;py++)for(let px=0;px<w;px++){x=(px+0.5-w/2)*3.6/w;y=(h/2-py-0.5)*3.6/w;
    for(n=0;n<90;n++){t=x*x-y*y+cx;y=2*x*y+cy;x=t;if(x*x+y*y>16)break;}
    const v=n>=90?38:255-Math.min(84,n*4),i=(py*w+px)*4;im.data[i]=v;im.data[i+1]=v;im.data[i+2]=n>=90?46:v;im.data[i+3]=255;}
  g.putImageData(im,0,0);}
// what the row says, and the words over the picture while the page has no picture to show
function cShow(){const W=CU.words,T=DATA.typed;let t;
  if(rtOK===false)t=W.cannot;
  else if(cust.state==="failed")t=cust.why;
  else if(cust.esc>0)t=W.dust.split("@").join(String(cust.esc));
  else if(cHas()&&T.period===0)t=W.thin;
  else if(!T)t=W.working;
  else t=W.idle;
  $("custom").hidden=!own;$("cnote").textContent=t;
  const off=rtOK===false||(own&&!T);$("cwait").hidden=!off;$("cwait").textContent=off?t:"";return off;}
// the lines of c (FC.lines: c's own) on a thread of its own, so the page does not stand still (where a page cannot have one: here, a moment later)
function derive(c,done){const n=++fcn,here=()=>{let r=null;try{r=FC.lines(c);}catch(e){console.error(e);}return r;};
  if(fcw===null){try{if(!fcurl)fcurl=URL.createObjectURL(new Blob([$("fcsrc").textContent,
      "\nonmessage=function(e){var r=null;try{r=FC.lines(e.data.c);}catch(x){}postMessage({n:e.data.n,r:r});};"],{type:"text/javascript"}));fcw=new Worker(fcurl);
    const lost=()=>{const w=waiting;waiting=null;if(fcw)fcw.terminate();fcw=false;if(w){clearTimeout(w.t);w.done(w.here());}};
    fcw.onmessage=e=>{const w=waiting;if(w&&e.data.n===w.n){clearTimeout(w.t);waiting=null;w.done(e.data.r);}};fcw.onerror=lost;fcw.lost=lost;}catch(e){fcw=false;}}
  if(fcw){waiting={n:n,done:done,here:here,t:setTimeout(()=>{if(waiting&&waiting.n===n)fcw.lost();},45000)};fcw.postMessage({n:n,c:c});}
  else setTimeout(()=>{if(n===fcn)done(here());},30);}
// the row's c is worked out and shown (now: at once and here, for --check). The picture of the c before stays until then.
function cAsk(now){if(rtOK===false){show();return;}
  if(cHas()){cur="typed";show();return;}
  if(job){cShow();return;}
  const key=cKey(),c=[cust.x,cust.y],sw=own&&!!DATA.typed&&cur!=="typed";job=key;cust.state="asked";
  if(sw)cur="typed";if(sw||!DATA.typed)show();else cShow();        // (Custom pressed anew: the picture of the c before, or the words, until this c is worked out)
  const got=r=>{job=null;
    if(!r||!r.ok){if(key===cKey()){cust.state="failed";cust.why=r&&r.why?r.why:CU.words.threw;}}
    else{if(rtOK)RT.forget("typed");const f=r.facts,bent=f.bent.indexOf("is bent")===0,esc=escOf(c[0],c[1]);
      DATA.typed=Object.assign({name:"c = "+f.c,typed:1,cuts:null,rt:r.rt,esc:esc,
        about:"c = "+f.c+": "+(f.period>1?"a cycle of "+f.period+(f.q>1?", "+f.q+" bulbs meet at each end":", the middle bulb hangs on no other bulb of its cycle")+"; the spine is "+(bent?"bent":"straight")+
            ". Worked out by this page from c alone"+(r.rt.piece||(!bent&&f.q%2===0)?"":" (the lines that part the middle bulb from what hangs on its ends were not found: a quarter ends at straight lines instead)")+"."
          :f.period===1?"a cycle of 1: one bulb alone, no chain of bulbs, so nothing ends a line. The quarter is made everywhere, about the real line."
          :esc>0?"0 leaves after "+esc+" steps. The fractal is disconnected and has no bulbs. The quarter is made everywhere, about the real line: the picture shows the points kept for the count under Iterations."
          :"0 stays, but settles on no cycle of at most 64 points. No lines are found: the quarter is made everywhere, about the real line.")},f);
      cust.key=key;if(key===cKey())cust.state="idle";if(own)cur="typed";}
    show();if(own&&key!==cKey()&&cust.state!=="failed")cAsk(now);};
  if(now){let r=null;try{r=FC.lines(c);}catch(e){console.error(e);}got(r);}else derive(c,got);}
// another c in the row: the small picture at once, the big one as soon as the c is worked out
function cSet(x,y,now){const B=CU.box;x=cBox(x,B[0],B[1],cust.x);y=cBox(y,B[2],B[3],cust.y);
  if(x!==cust.x||y!==cust.y||cust.state==="failed"){cust.x=x;cust.y=y;cust.state="idle";cust.why="";}
  cFields(x,y);cDraw(x,y);cust.esc=escOf(x,y);if(own)cAsk(now);else cShow();}
// a c given as one text (the page's address: ?c=-0.5044+0.5628i; --check): into the row, and worked out
function typed(text,now){const c=FC.parse(text);own=true;
  if(!c){cust.state="failed";cust.why=CU.words.unread;show();return false;}
  cSet(c[0],c[1],now);return now?cHas():true;}
// ---------------------------------------------------------------- the three pages through 0, asked of the page's own rule -> a picture
function pagesOf(d,rounds){const n=360,gap=6,lim=d.mand?2.1:d.hasL?Math.max(0.25,Math.min(1.2,2.2*d.L)):1.6,c=el("canvas",{width:3*n+2*gap,height:n}),g=c.getContext("2d");g.fillStyle="#fff";g.fillRect(0,0,c.width,n);
  for(let pl=0;pl<3;pl++){const u=RT.cut(pl,lim,n,d.e,rounds),im=g.createImageData(n,n);
    for(let y=0;y<n;y++)for(let x=0;x<n;x++){const v=u[(n-1-y)*n+x]?40:245,o=4*(y*n+x);im.data[o]=im.data[o+1]=im.data[o+2]=v;im.data[o+3]=255;}g.putImageData(im,pl*(n+gap),0);}
  return {src:c.toDataURL("image/png"),wide:String(parseFloat((2*lim).toFixed(2)))};}
// ... made when the picture has stood still for a moment (a slider that is dragged does not wait for them)
function cutsLater(){clearTimeout(cutT);cutT=setTimeout(()=>{const D=DATA[cur];if(!D||D.cuts||!rtOK||!RT.able())return;
  if(job||(D.typed&&own&&!cHas())){cutsLater();return;}
  const n=effSteps(),pg=pagesOf(D.rt,n);D.cuts=pg.src;D.wide=pg.wide;D.cutN=n;cutShow();},350);}
function cutShow(){const D=DATA[cur],im=$("cuts");if(D.cuts)im.src=D.cuts;im.style.opacity=D.cuts?"1":"0.3";
  $("cutcap").textContent=!D.cuts?"The three pages of this picture are made when it has stood still for a moment.":
    (D.mand?"The flat page (the Mandelbrot set itself), the upright page over the real line, the page across through 0.":
     D.rt.lone?"The flat page (the fractal itself), the upright page over the real line, the page across through 0.":
     "The flat page (the fractal itself, the spine from left to right), the upright page over the spine, the page across (square to the spine at 0).")+
    " Each "+D.wide+" wide, "+D.cutN+" steps. Dark: the rule keeps the place.";}
// what the colours of the picture say
function keyShow(){const key=$("key"),sw=(c,t)=>'<span><i style="background:'+c+'"></i>'+t+'</span>';let h="";
  if(colour===2)h+=sw("#ccc4b3","no quarter")+sw("#5c94db","from beside the upright page")+sw("#e68f4d","from beside the page across");
  if(axes)h+=(h?"<br>":"")+sw("#d43d29","the real line")+sw("#29943f","the line of i")+sw("#336bdb","up");
  key.style.display=h?"":"none";key.innerHTML=h;}
function show(){const D=DATA[cur];
  if(rtOK===null){if(!wait){wait=true;press($("fr"),own?"typed":cur);$("rtstate").textContent="Getting the graphics card ready. ";
    setTimeout(()=>{rtOK=RT.init(rc,rtState);if(rtOK){if(Q.get("rs"))RT.scale(parseFloat(Q.get("rs")));RT.version(verSel);RT.height(cH);RT.turn(true);RT.colour(colour);RT.axes(axes);}wait=false;show();},40);}return;}
  const off=cShow();
  press($("fr"),own?"typed":cur);$("it").value=String(effSteps());$("mid").hidden=!D.rt.hasL;$("note").textContent=rtOK?NOTE:"";
  for(const id of ["ver","ch","it","itm","itp","colour","axes","reset","top","sidev","zin","zout","mid"])$(id).disabled=!rtOK;
  $("about").textContent=off?"":D.about;$("tint").textContent=colour?TINTS[colour]:"";if(!rtOK)$("rtstate").textContent="";
  $("nums").textContent=D.mand?"The Mandelbrot solid takes no lines: every point of space is its own c, and step 2 alone is repeated on 0.":
    "For "+(D.typed?D.name:D.name+" (c = "+D.c+")")+
    (D.rt.lone?(D.period===1?", a cycle of 1":"")+": no lines are taken from it. Step 1 is made about the real line, everywhere.":
    ", a cycle of "+D.period+": the spine leaves 0 at "+D.e+" degrees and "+D.bent+". L = "+D.L+", A = "+D.A+", q = "+D.q+". All of it comes from the path of 0 under z·z + c.");
  if(D.cuts&&D.cutN!==effSteps())D.cuts=null;
  if(rtOK&&!off){RT.rounds(effSteps());RT.show(cur,D.rt);RT.start();}else if(rtOK)RT.stop();       // (under the words nothing is drawn anew)
  keyShow();cutShow();if(rtOK&&!off&&!D.cuts)cutsLater();
  document.documentElement.style.setProperty("--bar",$("bar").offsetHeight+"px");}
function build(){const fr=$("fr");
  ORDER.forEach(k=>{const b=el("button",{"data-v":k},DATA[k].name);b.onclick=()=>{own=false;cur=k;show();};fr.appendChild(b);});
  {const b=el("button",{"data-v":"mand",title:"The Mandelbrot solid: every point of space is c itself"},DATA.mand.name);b.onclick=()=>{own=false;cur="mand";show();};fr.appendChild(b);}
  {const b=el("button",{"data-v":"typed",title:"A Julia set of your own: set c"},CU.name);b.onclick=()=>{own=true;if(cust.state==="failed")cust.state="idle";cSet(cust.x,cust.y);};fr.appendChild(b);
   const X=$("cx"),Y=$("cy"),XN=$("cxn"),YN=$("cyn"),by=d=>Math.round((d*cust.inc)*1e9)/1e9;
   X.oninput=X.onchange=()=>cSet(X.value,cust.y);Y.oninput=Y.onchange=()=>cSet(cust.x,Y.value);       // a slider that is dragged is followed as it goes
   XN.onchange=()=>cSet(XN.value,cust.y);YN.onchange=()=>cSet(cust.x,YN.value);
   const keys=(f,go)=>f.addEventListener("keydown",e=>{if(e.key==="ArrowUp"||e.key==="ArrowDown"){e.preventDefault();go(e.key==="ArrowUp"?1:-1);}});
   keys(XN,d=>cSet(cust.x+by(d),cust.y));keys(YN,d=>cSet(cust.x,cust.y+by(d)));
   hold($("cxm"),()=>cSet(cust.x+by(-1),cust.y));hold($("cxp"),()=>cSet(cust.x+by(1),cust.y));hold($("cym"),()=>cSet(cust.x,cust.y+by(-1)));hold($("cyp"),()=>cSet(cust.x,cust.y+by(1)));
   $("cstep").onchange=()=>{cust.inc=parseFloat($("cstep").value)||0.1;};cust.inc=parseFloat($("cstep").value)||0.1;
   cFields(cust.x,cust.y);cDraw(cust.x,cust.y);cust.esc=escOf(cust.x,cust.y);}
  {const it=$("it");it.onchange=()=>itSet(it.value);it.addEventListener("keydown",e=>{if(e.key==="ArrowUp"||e.key==="ArrowDown"){e.preventDefault();itStep(e.key==="ArrowUp"?1:-1);}});
   hold($("itm"),()=>itStep(-1));hold($("itp"),()=>itStep(1));if(Q.get("n"))steps=Math.max(1,Math.min(5000,parseInt(Q.get("n"),10)||80));}
  {const vs=$("ver"),hs=$("ch");vs.value=String(verSel);hs.value=String(cH);
   vs.onchange=()=>{verSel=parseInt(vs.value,10);for(const k in DATA)DATA[k].cuts=null;ruleShow();if(rtOK){RT.version(verSel);RT.reset();}show();};
   hs.onchange=()=>{cH=Math.max(-2,Math.min(2,parseFloat(hs.value)||0));for(const k in DATA)DATA[k].cuts=null;if(rtOK)RT.height(cH);show();};}
  {const cs=$("colour");if(/^[0-3]$/.test(Q.get("col")||""))cs.value=Q.get("col");colour=parseInt(cs.value,10);cs.onchange=()=>{colour=parseInt(cs.value,10);if(rtOK)RT.colour(colour);show();};
   const ax=$("axes");axes=Q.get("axes")==="1";ax.setAttribute("aria-pressed",String(axes));ax.onclick=()=>{axes=!axes;ax.setAttribute("aria-pressed",String(axes));if(rtOK)RT.axes(axes);keyShow();};}
  $("step").textContent=
   "x: how far along the spine from 0 the spine's place nearest to z is (towards the root +)\n"+
   "y: how far z is from the spine, to its left +          h: up\n"+
   "The spine is the middle bulb's own straight line. In the plane it is bent, unless c is on the\n"+
   "real line: there x + iy = z · conj(e), e the spine's direction.\n\n"+
   "1. The point lies down. The smallest of |x|, |y|, |h| says beside which page it stands:\n"+
   "     |h| smallest   the flat page      it stays\n"+
   "     |y| smallest   the upright page   (x, y, h) <- (x, -h, y)    a quarter about the spine\n"+
   "     |x| smallest   the page across\n"+
   "                    |y| >= |h|         (x, y, h) <- (h, y, -x)    a quarter about the arm\n"+
   "                    |h| >  |y|         (x, y, h) <- (y, -h, -x)   about the upright, then the spine\n"+
   "   Its new flat place z is the spine's place x along it, and y to the left of it.\n"+
   "   Beside the page across the quarter is opened: phi, the angle between the new place and the\n"+
   "   arm, becomes phi - D · t·t·(3 - 2t) · (1 - |h| / |x|), t = phi / 45 (x, h: the new ones).\n"+
   "   D is the angle that puts the bulb half way round from the arm's end to the spine's end on\n"+
   "   the diagonal: 45 less the angle at which it hangs. Beyond that bulb's place D follows the\n"+
   "   bulb, where a bulb stands in line there (two or four bulbs meet at an end): for each distance\n"+
   "   from 0, 45 less the angle at which the bulb's own spine lies at that distance (the places\n"+
   "   one round takes onto the arm's line), 20 at most. So that spine lies on the diagonal.\n\n"+
   "   WHERE A QUARTER ENDS. From each of the bulb's four ends (the root, the far end, the arm's\n"+
   "   two ends) lines run out between the bulbs that meet there and cross no bulb. They part the\n"+
   "   plane: the middle bulb's own piece, and what hangs on each end. A quarter is made if the\n"+
   "   point's own flat place, the place it is laid onto and the way to that place lie\n"+
   "     about the spine               beyond neither end of the spine\n"+
   "     about the arm, the upright    beyond none of the four ends\n"+
   "   and if the place it is laid onto is measured back as that same place (x and y again).\n"+
   "   Two bulbs at each end of a straight spine (the Basilica, San Marco): nothing hangs off the\n"+
   "   line there. The quarter is made everywhere, and beyond an end it goes on into the bulb that\n"+
   "   stands in line: about the upright, and about the spine and the arm.\n"+
   "   A point that gets no quarter stays: another bulb is under it, and step 2 takes it on.\n\n"+
   "   A c WITHOUT LINES. A c whose middle bulb is alone (a cycle of 1) has no chain of bulbs, and\n"+
   "   a c whose fractal is dust (0 leaves) has no bulb: nothing ends a line. The quarter is made\n"+
   "   everywhere, about the real line (x + iy = z).\n\n"+
   "2. One step of the flat formula, and the height with it:\n"+
   "     z <- z · z + c\n"+
   "     h <- h · (2 |z| + |h|)          (|z|: before this step)\n\n"+
   "3. Only a point laid down about a straight spine or its arm beyond that line's end stands up\n"+
   "   again, a quarter about the line step 2 has laid the spine onto.\n\n"+
   "A point is kept if it never leaves the ball of radius 4. On the flat page (h = 0) this is z·z + c.\n"+
   "For a c on the real line whose bulbs meet two at a time it is z·z + c on the upright page too.\n\n"+
   "THE MANDELBROT SOLID (the button; not a part of version 1's rule). A point (x + y i, h) of\n"+
   "space is taken as c. 0 is followed by step 2 alone:  z <- z · z + (x + y i),\n"+
   "h <- h · (2 |z| + |h|) + h of the point. The point is kept if 0 never leaves.";
  RULE1=$("step").textContent;ruleShow();
  $("reset").onclick=()=>RT.reset();$("top").onclick=()=>RT.look(0,1.55);$("sidev").onclick=()=>RT.look(0,0);
  $("zin").onclick=()=>RT.zoom(0.5);$("zout").onclick=()=>RT.zoom(2);$("mid").onclick=()=>RT.middle();
  window.addEventListener("resize",()=>{document.documentElement.style.setProperty("--bar",$("bar").offsetHeight+"px");});}
build();show();
window.PAGE={go:function(k){own=false;cur=k;show();},typed:function(t){return typed(t,true);},steps:effSteps,
  row:function(){return {own:own,has:cHas(),state:cust.state,c:[cust.x,cust.y],esc:cust.esc,inc:cust.inc,thread:!!fcw,name:DATA.typed?DATA.typed.name:"",shown:DATA.typed?DATA.typed.rt.c:null};}};
if(Q.get("c"))typed(Q.get("c"));
</script></body></html>
'''


# ---------------------------------------------------------------- --check
# c of the reader's own that the check types into the row: lines of every kind, one bulb alone, dust
TYPED = (('Cycle of 4, real c', '-1.3107'), ('Airplane', '-1.754878'), ('Twisted\'s centre', '0.2819 + 0.5301i'), ('Rabbit off centre', '-0.1 + 0.75i'), ('Five bulbs', '-0.5044 + 0.5628i'),
         ('One bulb alone', '0.1 + 0.2i'), ('The ball', '0'), ('Dust', '0.5 + 0.5i'), ('Dust beside the Basilica', '-0.75 + 0.3i'))


def check(path, n=240, R=60):
    """the page's rule against formula.version(1): for the four fractals, nine c typed into the row and the
    Mandelbrot solid, four cuts through 0 of n by n places (the flat page, x and height, y and height, one that
    leans), of the places either keeps the share both keep; then the controls are worked once."""
    FM.version(1)
    cuts = "(lim,n,R)=>{const r=[];for(let k=0;k<4;k++)r.push(Array.from(RT.cut(k,lim,n,[1,0],R)).join(''));return r;}"
    js = (FP._BROWSER % (1100, 900)) + "await p.goto('file://%s?rs=0.5&v=1');await p.waitForFunction(()=>window.RTSTATE&&RT.able(),null,{timeout:300000});const cuts=%s;const out={};" % (path, cuts)
    js += "for(const k of ORDER_.concat(['mand'])){out[k]=await p.evaluate(a=>{PAGE.go(a[0]);const d=DATA[a[0]].rt,lim=d.mand?2.1:1.3;return {lim:lim,cuts:(%s)(lim,a[1],a[2])};},[k,%d,%d]);}" % (cuts, n, R)
    js = js.replace('ORDER_', json.dumps([f[0] for f in FRACTALS]))
    js += "out.typed=[];for(const t of %s){out.typed.push(await p.evaluate(a=>{const ok=PAGE.typed(a[0]);const T=DATA.typed,d=T.rt,lim=d.hasL?Math.max(0.3,Math.min(1.3,2.4*d.L)):1.5,R=Math.min(a[2],PAGE.steps());return {ok:ok,name:T.name,esc:T.esc,R:R,lone:!!d.lone,lim:lim,cuts:(%s)(lim,a[1],R)};},[t,%d,%d]));}" % (
        json.dumps([t[1] for t in TYPED]), cuts, n, R)
    # the controls, once each
    js += "const tried=[];const done=async()=>{await p.waitForTimeout(300);await p.waitForFunction(()=>window.RTSTATE&&window.RTSTATE.done,null,{timeout:600000});};"
    js += "for(const k of %s.concat(['mand'])){await p.click('#fr button[data-v=\"'+k+'\"]');await done();tried.push(k);}" % json.dumps([f[0] for f in FRACTALS])
    js += "await p.click('#fr button[data-v=\"typed\"]');await p.waitForFunction(()=>PAGE.row().has,null,{timeout:120000});await done();tried.push('custom '+(await p.evaluate(()=>PAGE.row().name)));"
    js += "await p.fill('#cxn','-0.5');await p.press('#cxn','Enter');await p.waitForFunction(()=>PAGE.row().has,null,{timeout:120000});await done();tried.push('typed x '+(await p.evaluate(()=>PAGE.row().name)));"
    js += "await p.focus('#cyn');await p.keyboard.press('ArrowUp');await p.waitForFunction(()=>PAGE.row().has,null,{timeout:120000});await done();tried.push('arrow y '+(await p.evaluate(()=>PAGE.row().name)));"
    js += "await p.click('#cxp');await p.waitForFunction(()=>PAGE.row().has,null,{timeout:120000});await done();tried.push('+ x '+(await p.evaluate(()=>PAGE.row().name)));"
    js += "await p.fill('#cxn','0.5');await p.press('#cxn','Enter');await p.waitForFunction(()=>PAGE.row().has,null,{timeout:120000});await done();tried.push('dust '+(await p.evaluate(()=>PAGE.row().esc+' steps, shown with '+PAGE.steps())));"
    js += "await p.click('#fr button[data-v=\"basilica\"]');await done();await p.click('#itp');await done();tried.push('iterations '+(await p.evaluate(()=>PAGE.steps())));await p.click('#itm');await done();"
    js += "for(const v of ['1','2','3','0']){await p.selectOption('#colour',v);await done();tried.push('colour '+v);}await p.click('#axes');await done();tried.push('axes');await p.click('#axes');"
    js += "for(const b of ['top','sidev','zin','zout','mid','reset']){await p.click('#'+b);await done();tried.push(b);}"
    js += "await p.waitForFunction(()=>!!DATA.basilica.cuts,null,{timeout:120000});tried.push('cuts '+(await p.evaluate(()=>document.getElementById('cutcap').textContent.slice(-60))));"
    js += "console.log(JSON.stringify({out:out,tried:tried,errs:errs}));await b.close();})();"
    got = json.loads(FP._node(js, 1700)); out = got['out']; worst = 1.0

    def shares(ask, r):
        lim = r['lim']; s = np.linspace(-lim, lim, n); A, Bb = np.meshgrid(s, s); O = np.zeros_like(A); row = []
        planes = [(A, Bb, O), (A, O, Bb), (O, A, Bb), tuple(A * u + Bb * v + 0.07 * k for u, v, k in zip((0.8, 0.6, 0.0), (-0.36, 0.48, 0.8), (0.48, -0.64, 0.6)))]
        for k, (X, Y, H) in enumerate(planes):
            G = np.array(list(r['cuts'][k]), int).reshape(n, n).astype(bool); P = ask(X, Y, H); row.append(float((G & P).sum()) / max(1, int((G | P).sum())))
        return row
    print('the page\'s rule against formula.version(1), %d by %d places a cut, of the places either keeps the share both keep. problems: %s' % (n, n, got['errs']))
    for key, name, c, ang, about in FRACTALS:
        row = shares(lambda X, Y, H: FM.kept(c, X, Y, H, rounds=R), out[key]); worst = min(worst, min(row)); print('  %-26s flat %.4f  x and height %.4f  y and height %.4f  leaning %.4f' % ((name,) + tuple(row)), flush=True)
    for (name, text), r in zip(TYPED, out['typed']):
        c = complex(text.replace(' ', '').replace('i', 'j')); row = shares(lambda X, Y, H: FM.kept(c, X, Y, H, rounds=r['R']), r); worst = min(worst, min(row))
        print('  %-26s flat %.4f  x and height %.4f  y and height %.4f  leaning %.4f   %s%s, %d steps' % ((name,) + tuple(row) + (r['name'], ': no lines' if r['lone'] else '', r['R'])), flush=True)
    row = shares(lambda X, Y, H: FM.mandel(X, Y, H, rounds=R), out['mand']); worst = min(worst, min(row)); print('  %-26s flat %.4f  x and height %.4f  y and height %.4f  leaning %.4f' % (('The Mandelbrot solid',) + tuple(row)))
    print('the least share: %.4f' % worst); print('the controls, each once: ' + '; '.join(got['tried'])); return worst


if __name__ == '__main__':
    path = page()
    if '--check' in sys.argv: check(path)
