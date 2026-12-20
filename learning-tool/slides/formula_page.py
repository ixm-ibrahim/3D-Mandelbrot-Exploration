# -*- coding: utf-8 -*-
"""formula_page.py : ONE PAGE, one file, that shows formula.py's solid beside the test's, to turn round and compare.

For each fractal the formula (formula.kept) and the test (lie.kept, approach 3, with the lines across) are run on
the same grid of space round the middle bulb (it ends 1.7 from the middle along the Basilica's spine and 1.0 for the
other two, where the tool's own window ends as well: the Rabbit's ears are cut off by it). The page holds the skin of both solids as points (a place of the grid
that is kept and has a neighbour that is not), each with the direction its skin faces and a mark where the other
solid has nothing there, and draws them lit, from any side (WebGL). It also holds the three pages through the middle
bulb (formula.against's pictures) and the numbers of formula.against and formula.against_space.

    python slides/formula_page.py          makes site_formula/formula.html (the test's grids first: minutes, kept in cache)
    python slides/formula_page.py 1        only the Rabbit's grids (0 the Basilica, 1 the Rabbit, 3 Twisted); no page
    python slides/formula_page.py --look   and a look at the page in a headless browser (looks/formula_page.png)
"""
import os, sys, io, json, math, time, zlib, base64
import numpy as np
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import formula as FM

OUT = os.path.join(os.path.dirname(HERE), 'site_formula', 'formula.html')
BOX = {0: (1.70, 0.95, 0.80), 1: (1.00, 1.00, 0.80), 3: (1.00, 1.00, 0.80)}     # half the grid's size along the spine, across, up
STEP = {0: 3.40 / 254, 1: 0.0125, 3: 0.0125}                                        # no side of a grid has more than 255 places


def grids(k):
    """the test's and the formula's solid on one grid -> (test, formula, step, the direction the grid's x runs along
    in the fractal's own plane, the same on the tool's rotated plate). Kept in cache."""
    import base as B, wish as W, lie as LI
    path = os.path.join(B.CACHE, 'formula_page_%d.npz' % k); st = STEP[k]; bx, by, bh = BOX[k]
    xs = np.arange(-bx, bx + 1e-9, st); ys = np.arange(-by, by + 1e-9, st); hs = np.arange(-bh, bh + 1e-9, st)
    if os.path.isfile(path):
        Z = np.load(path)
        if float(Z['step']) == st:
            if 'rule' in Z.files and str(Z['rule']) == RULE: return Z['T'], Z['F'], st, complex(Z['frame']), complex(Z['plate'])
            T = Z['T']; fr = complex(Z['frame']); ep = complex(Z['plate']); name, c = FM.FRACTALS[k]; F = np.zeros_like(T); Y, H = np.meshgrid(ys, hs, indexing='ij')
            for i, x in enumerate(xs): zz = (x + 1j * Y) * fr; F[i] = FM.kept(c, zz.real, zz.imag, H, rounds=60)      # the test's half is kept
            np.savez_compressed(path, T=T, F=F, step=st, frame=fr, plate=ep, rule=RULE); return T, F, st, fr, ep
    G = W.geo(k); z = G['bodies'][G['mid']]['line']; d = z[-1] - z[0]; ep = d / abs(d); mid = (z[0] + z[-1]) / 2
    fr = ep / np.exp(1j * np.deg2rad(B.F[k]['angle'])); name, c = FM.FRACTALS[k]
    T = np.zeros((len(xs), len(ys), len(hs)), bool); F = np.zeros_like(T); Y, H = np.meshgrid(ys, hs, indexing='ij'); t0 = time.time()
    for i, x in enumerate(xs):
        p = mid + (x + 1j * Y) * ep; kp, _n = LI.kept(k, p.ravel(), H.ravel(), way=3, across=True); T[i] = kp.reshape(Y.shape)
        zz = (x + 1j * Y) * fr; F[i] = FM.kept(c, zz.real, zz.imag, H, rounds=60)
        if i % 32 == 0: print('   %s: row %d of %d (%.0f s)' % (name, i, len(xs), time.time() - t0), flush=True)
    np.savez_compressed(path, T=T, F=F, step=st, frame=fr, plate=ep, rule=RULE); return T, F, st, fr, ep


RULE = 'spine2'                      # the formula's rule the kept grids were made with (formula.ARM_END and the end rule of fold): another name makes the formula's grids anew
FINER = {0: 3, 1: 3, 3: 2}           # the skins are taken from a grid this many times as fine, worked out near the skin alone (Twisted: the formula's skin has five times the others' points)
BAND = 2                             # ... within this many places of the coarse grid from the coarse skin


def finer(k):
    """both solids on a grid FINER times as fine: a place near a solid's skin is asked anew, every other place takes
    the answer of the coarse place it lies in -> (test, formula, the fine step). Kept in cache: the test's in one
    file, the formula's in another that carries the formula's rule in its name."""
    import base as B, wish as W, lie as LI
    T, F, st, fr, ep = grids(k); R = FINER[k]; out = []; t0 = time.time()
    both = os.path.join(B.CACHE, 'formula_page_fine_%d_%d_%d.npz' % (k, R, BAND))             # (how the two were kept before)
    paths = (os.path.join(B.CACHE, 'formula_page_fine_T_%d_%d_%d.npz' % (k, R, BAND)), os.path.join(B.CACHE, 'formula_page_fine_F_%d_%d_%d_%s.npz' % (k, R, BAND, RULE)))
    bx, by, bh = BOX[k]; name, c = FM.FRACTALS[k]
    off = (np.arange(R) - (R - 1) / 2.0) * st / R; o = np.stack(np.meshgrid(off, off, off, indexing='ij'), -1).reshape(-1, 3)
    for V, which, path in ((T, 'test', paths[0]), (F, 'formula', paths[1])):
        if os.path.isfile(path): out.append(np.load(path)['V']); continue
        if which == 'test' and os.path.isfile(both): V3 = np.load(both)['T']; np.savez_compressed(path, V=V3); out.append(V3); continue
        if which == 'test': G = W.geo(k); z = G['bodies'][G['mid']]['line']; mid = (z[0] + z[-1]) / 2
        band = ndi.binary_dilation(V, iterations=BAND) & ~ndi.binary_erosion(V, iterations=BAND, border_value=1); ix, iy, ih = np.nonzero(band)
        V3 = np.repeat(np.repeat(np.repeat(V, R, 0), R, 1), R, 2); res = np.zeros((len(ix), R ** 3), bool)
        for a in range(0, len(ix), 12000):
            sl = slice(a, a + 12000)
            x = (-bx + ix[sl] * st)[:, None] + o[None, :, 0]; y = (-by + iy[sl] * st)[:, None] + o[None, :, 1]; h = (-bh + ih[sl] * st)[:, None] + o[None, :, 2]
            if which == 'test': kp, _n = LI.kept(k, (mid + (x + 1j * y) * ep).ravel(), h.ravel(), way=3, across=True)
            else: zz = (x + 1j * y) * fr; kp = FM.kept(c, zz.real, zz.imag, h, rounds=60)
            res[sl] = np.asarray(kp).reshape(x.shape)
        j = np.arange(R); J = np.stack(np.meshgrid(j, j, j, indexing='ij'), -1).reshape(-1, 3)
        for n in range(R ** 3): V3[ix * R + J[n, 0], iy * R + J[n, 1], ih * R + J[n, 2]] = res[:, n]
        np.savez_compressed(path, V=V3); out.append(V3); print('   %s: the %s finer near its skin, %d places asked (%.0f s)' % (name, which, res.size, time.time() - t0), flush=True)
    return out[0], out[1], st / R


def skin(V, other, near=4):
    """the skin of the solid V as points -> (how many, bytes as text): for each point its three places of the grid
    (two bytes each, the low one first), a mark (1: the other solid has nothing there or near it) and the direction
    the skin faces (three signed bytes); one row after another, packed"""
    f = ndi.gaussian_filter(V.astype(np.float32), 1.6); edge = V & ~ndi.binary_erosion(V, border_value=1); I = np.nonzero(edge); g = []
    for ax in range(3):
        lo = list(I); hi = list(I); lo[ax] = np.maximum(I[ax] - 1, 0); hi[ax] = np.minimum(I[ax] + 1, V.shape[ax] - 1); g.append(f[tuple(hi)] - f[tuple(lo)])
    g = np.stack(g, 0); g = -g / (np.sqrt((g * g).sum(0)) + 1e-9); far = ~ndi.binary_dilation(other, iterations=near)[I]
    rows = []
    for a in I: a = a.astype(np.uint16); rows += [(a & 255).astype(np.uint8), (a >> 8).astype(np.uint8)]
    rows += [far.astype(np.uint8)] + [np.round(g[j] * 127).astype(np.int8).view(np.uint8) for j in range(3)]
    return len(I[0]), base64.b64encode(zlib.compress(b''.join(r.tobytes() for r in rows), 9)).decode('ascii')


def png64(path):
    return 'data:image/png;base64,' + base64.b64encode(open(path, 'rb').read()).decode('ascii')


def page():
    data = {}
    for k, (name, c) in FM.FRACTALS.items():
        _T, _F, _st, fr, ep = grids(k); T, F, st = finer(k); nT, bT = skin(T, F, FINER[k] + 1); nF, bF = skin(F, T, FINER[k] + 1); e = FM.spine_dir(c); r = FM.root(c)
        a = FM.against(k); b = FM.against_space(k); L, A, q = FM.measures(c); P = FM.spine(c)
        bent = 'is straight' if P is None else 'is bent: it lies up to %.3f off that direction, and the root is %.4f from 0' % (np.abs((P * np.conj(e)).imag).max(), abs(r))
        data[str(k)] = {'name': name, 'c': '%g %s %gi' % (c.real, '+' if c.imag >= 0 else '-', abs(c.imag)), 'dims': list(T.shape), 'step': st,
                        'turn': math.atan2(ep.imag, ep.real), 'test': {'n': nT, 'b': bT}, 'formula': {'n': nF, 'b': bF},
                        'e': '%.2f' % math.degrees(math.atan2(e.imag, e.real)), 'L': '%.4f' % L, 'A': '%.4f' % A, 'q': q, 'period': FM.period(c), 'bent': bent,
                        'pages': ['%.3f' % v for v in a], 'space': ['%.3f' % v for v in b],
                        'cuts': png64(os.path.join(FM.LOOKS, 'formula_against_%d.png' % k))}
        print('%-9s skin: the test %d points, the formula %d' % (name, nT, nF), flush=True)
    html = PAGE.replace('/*DATA*/', json.dumps(data, separators=(',', ':')))
    os.makedirs(os.path.dirname(OUT), exist_ok=True); open(OUT, 'w', encoding='utf-8').write(html)
    print('%s  %.2f MB' % (OUT, os.path.getsize(OUT) / 1e6)); return OUT


PAGE = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Part C: the test as one formula for space</title>
<style>
:root{--ink:#1f2328;--grey:#6e7278;--line:#d9dce0;--blue:#3a7acc;--red:#d4482e;--paper:#fff;--soft:#f5f6f7}
*{box-sizing:border-box}body{margin:0;font:16px/1.5 "Segoe UI",Arial,"DejaVu Sans",sans-serif;color:var(--ink);background:var(--paper)}
main{max-width:1000px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:25px;line-height:1.25;margin:6px 0 4px}h2{font-size:18px;margin:30px 0 8px}
.status{color:var(--grey);margin:0 0 14px}.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}
.sep{width:1px;height:26px;background:var(--line);margin:0 4px}
button{font:inherit;padding:6px 13px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink);cursor:pointer}
button:hover{background:var(--soft)}button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
#stage{position:relative;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fafafa;touch-action:none}
canvas{display:block;width:100%;height:auto;aspect-ratio:16/10;cursor:grab}canvas:active{cursor:grabbing}
#note{position:absolute;left:12px;bottom:10px;color:var(--grey);font-size:14px;pointer-events:none}
#key{position:absolute;right:12px;top:10px;font-size:14px;background:rgba(255,255,255,.85);padding:4px 9px;border-radius:6px}
#key i{display:inline-block;width:11px;height:11px;border-radius:2px;margin:0 5px 0 10px;vertical-align:-1px}
#line{min-height:3em;margin:10px 0 0}
pre{background:var(--soft);border:1px solid var(--line);border-radius:8px;padding:12px 14px;overflow-x:auto;font:14px/1.5 Consolas,"DejaVu Sans Mono",monospace}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:right}
th:first-child,td:first-child{text-align:left}th{font-weight:600;color:var(--grey);font-size:14px;vertical-align:bottom}tr.on td{background:var(--soft);font-weight:600}
.wrap{overflow-x:auto}#cuts{width:100%;height:auto;border:1px solid var(--line);border-radius:8px;display:block}
.cap{color:var(--grey);font-size:14px;margin:6px 0 0}li{margin:6px 0}
</style></head><body><main>
<p class="status">Part C, after slides 7 and 8</p>
<h1>The test as one formula for space</h1>
<p class="status">A formula: one step, repeated on the point itself. It looks up no bulb. Measured against the test of slides 7 and 8.</p>
<div class="row" id="fr"></div>
<div class="row" id="md"></div>
<div id="stage"><canvas id="cv" width="1600" height="1000"></canvas><div id="key"></div><div id="note">Drag to turn. Wheel or pinch to zoom.</div></div>
<p class="cap">The grid of space ends 1.0 from the middle bulb's middle for the Rabbit and Twisted (1.7 along the Basilica's spine): a flat face at the side of the picture is where it ends, not a part of the shape.</p>
<div class="row"><button id="reset">Reset view</button><button id="top">From above</button><button id="sidev">From the side</button><span class="cap" id="count"></span></div>
<p id="line"></p>

<h2>The step</h2>
<p>The test looks up every bulb's three lines. The formula names the middle bulb's alone (the bulb that holds 0): one step of z&middot;z + c takes every bulb onto the next bulb of its chain with its lines, one to one, and folds only the middle bulb double. So a point that is followed forward comes to those three lines by itself.</p>
<pre id="step"></pre>
<p class="cap" id="nums"></p>

<h2>Measured against the test</h2>
<p>Of the places the test or the formula keeps, the share both keep: on the three pages through the middle bulb's middle, and in space.</p>
<div class="wrap"><table id="tab"></table></div>

<h2>The three pages through the middle bulb</h2>
<img id="cuts" alt="The flat page, the upright page and the page across: grey where the test and the formula both keep a place, blue the test alone, red the formula alone">
<p class="cap">The flat page, the upright page over the spine, the page across. Grey: both keep the place. Blue: the test alone. Red: the formula alone.</p>

<h2>Where the two differ, and why</h2>
<ul>
<li><b>The 45 bulb of a line across comes twice.</b> The low half of a quarter is the flat page rotated about the arm, the high half the upright page rotated about the upright. They fit only if the flat bulb's 45 bulb hangs at 45 degrees. The Basilica's hangs at 48.55 degrees from the spine, so it comes at 41.45 and at 48.55 degrees above the arm. The test shows one because the tool moves both onto the middle between them, which is chosen, not derived.</li>
<li><b>A bulb that hangs on the end of a line, off the line, comes out smaller.</b> A quarter is made where the middle bulb is under the point, and beyond an end of a straight line in the one bulb that stands in line with it (the Basilica: there the upright page is the flat page, place for place). The Rabbit's bulbs hang on each end 60 degrees off the line, three to an end. Over them the point gets no quarter; part B's step carries it, and part B's body over a bulb is lower than the bulb stood upright (the blue rims of the page across).</li>
<li><b>The skin between the three lines is not bare.</b> The formula's body has lobes there (the red of "Both"): 12 to 19 hundredths of the test's volume besides the test. A step without a jump cannot leave them out: next to a bulb's 45 bulb the step is one to one onto the surroundings of the next bulb's 90 bulb, where that bulb's line across rises.</li>
<li><b>Twisted's spine is bent, and the fold is made about it as it is.</b> Twisted's c is not the centre of its bulb of the Mandelbrot set: 0 does not come back to 0, and the spine leaves 0 at 133 degrees, where the direction that 0's path alone gives (conj(D)) points to 78 and the root lies at 93. The spine is found from c alone, as the straight line of the bulb laid out as a round disc; it lies within 0.0002 of the spine the tool draws by warmth. Folded about the straight line along conj(D), the formula and the test share 0.557 of what either keeps; about the straight line along the spine's direction at 0, 0.625; about the bent spine, 0.739. The tool's own two ways of rotating (approaches 1 and 3) share 0.785 there.</li>
<li><b>The line across is taken square to the spine.</b> That is the arm where c is the centre of its bulb of the set. Twisted's own arm crosses its spine at 38 degrees (the tool's lines), and the formula does not follow it.</li>
</ul>
<p class="cap">The formula and the measuring: <code>learning-tool/slides/formula.py</code>. This page: <code>learning-tool/slides/formula_page.py</code>.</p>
</main>
<script>
"use strict";
const DATA=/*DATA*/;
const ORDER=["0","1","3"], MODES=[["formula","The formula"],["test","The test"],["both","Both: where they differ"]];
const LINES={formula:"The formula's solid: every point of space followed by the one step. The vertical bulbs and the lines across are there without a bulb being looked up.",
  test:"The test's solid (slides 7 and 8): part B's test, and a point that fails it is rotated a quarter about a line of the bulb under it and asked again. Each bulb's lines are looked up.",
  both:"Both solids in one place. Red: skin of the formula's solid where the test has nothing. Blue: skin of the test's solid where the formula has nothing. Plain: where they agree."};
let cur="0", mode="formula", view={az:0,el:0.66,zoom:1}, bufs={}, gl, prog, loc={}, pending=false;
const cv=document.getElementById("cv");
function el(t,a,txt){const e=document.createElement(t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;}
async function inflate(b64){const bin=atob(b64),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);
  const s=new Blob([u]).stream().pipeThrough(new DecompressionStream("deflate"));return new Uint8Array(await new Response(s).arrayBuffer());}
async function load(k,which){const key=k+which;if(bufs[key])return bufs[key];const d=DATA[k][which],raw=await inflate(d.b),n=d.n,out=new Uint8Array(n*12);
  for(let i=0;i<n;i++){const o=i*12;for(let j=0;j<10;j++)out[o+j]=raw[j*n+i];}
  const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,out,gl.STATIC_DRAW);return bufs[key]={b:b,n:n};}
function setup(){gl=cv.getContext("webgl",{antialias:false,alpha:false});if(!gl){document.getElementById("note").textContent="This browser does not draw the picture (no WebGL). The pages and the numbers below are whole.";return false;}
  const vs="attribute vec3 p;attribute float fl;attribute vec3 nr;uniform mat3 R;uniform vec3 mid;uniform vec3 sc;uniform float ps;uniform float tint;uniform vec3 mark;varying vec3 col;"+
   "void main(){vec3 w=(p-mid)*sc.z;vec3 v=R*vec3(w.x,w.z,w.y);gl_Position=vec4(v.x*sc.x,v.y*sc.y,-v.z*0.3,1.0);gl_PointSize=ps;"+
   "vec3 n=R*vec3(nr.x,nr.z,nr.y);float l=0.30+0.70*max(0.0,dot(normalize(n),normalize(vec3(-0.35,0.80,0.50))));"+
   "vec3 base=mix(vec3(0.80,0.77,0.70),mark,tint*fl);col=base*l;}";
  const fs="precision mediump float;varying vec3 col;void main(){gl_FragColor=vec4(col,1.0);}";
  function sh(t,s){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o));return o;}
  prog=gl.createProgram();gl.attachShader(prog,sh(gl.VERTEX_SHADER,vs));gl.attachShader(prog,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(prog);gl.useProgram(prog);
  for(const n of ["R","mid","sc","ps","tint","mark"])loc[n]=gl.getUniformLocation(prog,n);loc.p=gl.getAttribLocation(prog,"p");loc.fl=gl.getAttribLocation(prog,"fl");loc.nr=gl.getAttribLocation(prog,"nr");
  gl.enable(gl.DEPTH_TEST);gl.clearColor(0.98,0.98,0.98,1);return true;}
function size(){const r=cv.getBoundingClientRect(),d=Math.min(2,window.devicePixelRatio||1),w=Math.max(320,Math.round(r.width*d)),h=Math.round(w*0.625);
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}}
function ask(){if(!pending){pending=true;requestAnimationFrame(()=>{pending=false;draw();});}}
async function draw(){if(!gl)return;size();const D=DATA[cur],k=cur,m=mode;
  const sets=m==="both"?[["formula",[0.83,0.28,0.18]],["test",[0.23,0.48,0.80]]]:[[m,[0.83,0.28,0.18]]];
  const got=[];for(const s of sets)got.push(await load(k,s[0]));if(k!==cur||m!==mode)return;
  gl.viewport(0,0,cv.width,cv.height);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  const a=view.az+D.turn,ca=Math.cos(a),sa=Math.sin(a),ce=Math.cos(view.el),se=Math.sin(view.el);
  // world (x, up, y) -> view: turn about the upright, then tip the eye up by el
  const R=[ca,-sa*se,-sa*ce, 0,ce,-se, sa,ca*se,ca*ce];
  const half=D.dims[0]*D.step/2, u=view.zoom/(half*1.05), asp=cv.width/cv.height;
  gl.uniformMatrix3fv(loc.R,false,new Float32Array(R));gl.uniform3f(loc.mid,(D.dims[0]-1)/2,(D.dims[1]-1)/2,(D.dims[2]-1)/2);
  gl.uniform3f(loc.sc,u,u*asp,D.step);gl.uniform1f(loc.ps,Math.max(1.5,D.step*u*cv.width/2*1.8));
  got.forEach((g,i)=>{gl.bindBuffer(gl.ARRAY_BUFFER,g.b);gl.enableVertexAttribArray(loc.p);gl.vertexAttribPointer(loc.p,3,gl.UNSIGNED_SHORT,false,12,0);
    gl.enableVertexAttribArray(loc.fl);gl.vertexAttribPointer(loc.fl,1,gl.UNSIGNED_BYTE,false,12,6);
    gl.enableVertexAttribArray(loc.nr);gl.vertexAttribPointer(loc.nr,3,gl.BYTE,true,12,7);
    gl.uniform1f(loc.tint,m==="both"?1:0);gl.uniform3fv(loc.mark,new Float32Array(sets[i][1]));gl.drawArrays(gl.POINTS,0,g.n);});
  document.getElementById("count").textContent=got.map((g,i)=>(sets[i][0]==="test"?"the test ":"the formula ")+g.n.toLocaleString("en")+" points of skin").join(", ");}
function press(box,val){for(const b of box.children)if(b.tagName==="BUTTON")b.setAttribute("aria-pressed",b.dataset.v===val?"true":"false");}
function show(){const D=DATA[cur];press(document.getElementById("fr"),cur);press(document.getElementById("md"),mode);
  document.getElementById("line").textContent=LINES[mode];
  const key=document.getElementById("key");key.style.display=mode==="both"?"":"none";key.innerHTML='<i style="background:#d4482e"></i>the formula alone<i style="background:#3a7acc"></i>the test alone';
  document.getElementById("cuts").src=D.cuts;
  document.getElementById("nums").textContent="For "+(D.name==="Twisted"?"":"the ")+D.name+" (c = "+D.c+", a cycle of "+D.period+"): the spine leaves 0 at "+D.e+" degrees and "+D.bent+". L = "+D.L+", A = "+D.A+", q = "+D.q+". All of it comes from the path of 0 under z·z + c.";
  for(const r of document.querySelectorAll("#tab tr[data-k]"))r.className=r.dataset.k===cur?"on":"";ask();}
function build(){const fr=document.getElementById("fr"),md=document.getElementById("md");
  for(const k of ORDER){const b=el("button",{"data-v":k},DATA[k].name);b.onclick=()=>{cur=k;show();};fr.appendChild(b);}
  for(const m of MODES){const b=el("button",{"data-v":m[0]},m[1]);b.onclick=()=>{mode=m[0];show();};md.appendChild(b);}
  document.getElementById("step").textContent=
   "x: how far along the spine from 0 the spine's place nearest to z is (towards the root +)\n"+
   "y: how far z is from the spine, to its left +          h: up\n"+
   "The spine is the middle bulb's own straight line. In the plane it is bent, unless c is on the\n"+
   "real line: there x + iy = z · conj(e).\n\n"+
   "1. The point lies down. The smallest of |x|, |y|, |h| says beside which page it stands:\n"+
   "     |h| smallest   the flat page      it stays\n"+
   "     |y| smallest   the upright page   (x, y, h) <- (x, -h, y)    a quarter about the spine\n"+
   "     |x| smallest   the page across\n"+
   "                    |y| >= |h|         (x, y, h) <- (h, y, -x)    a quarter about the arm\n"+
   "                    |h| >  |y|         (x, y, h) <- (y, -h, -x)   about the upright, then the spine\n"+
   "   Its new flat place z is the spine's place x along it, and y to the left of it.\n"+
   "   A quarter is made only between the ends of its line (|x| < L, |y| < A, |h| < A) and within\n"+
   "   180/q degrees of the line, seen from the nearer end. Beyond an end it goes on into a bulb\n"+
   "   standing in line with it (q even), within the same 180/q degrees: about the upright, and\n"+
   "   about a straight spine and its arm.\n"+
   "   A point that gets no quarter stays: another bulb is under it, and step 2 takes it on.\n\n"+
   "2. One step of part B's formula (the furthest point):\n"+
   "     z <- z · z + c\n"+
   "     h <- h · (2 |z| + |h|)\n\n"+
   "3. Only a point laid down about a straight spine or its arm beyond that line's end stands up\n"+
   "   again, a quarter about the line step 2 has laid the spine onto: steps 1 to 3 together are\n"+
   "   part B's step taken on the page the point stands beside.\n\n"+
   "A point is kept if it never leaves the ball of radius 4. On the flat page (h = 0) this is z·z + c.\n"+
   "For a c on the real line whose bulbs meet two at a time it is z·z + c on the upright page too.";
  const t=document.getElementById("tab"),h=el("tr");for(const w of ["","flat page","upright page","page across","space: both of either","of the test's places kept","kept besides, as a share of the test's"])h.appendChild(el("th",{},w));t.appendChild(h);
  for(const k of ORDER){const D=DATA[k],r=el("tr",{"data-k":k});r.appendChild(el("td",{},D.name));for(const v of D.pages.concat(D.space))r.appendChild(el("td",{},v));t.appendChild(r);}
  let drag=null;const pts=new Map();
  cv.addEventListener("pointerdown",e=>{cv.setPointerCapture(e.pointerId);pts.set(e.pointerId,[e.clientX,e.clientY]);drag=pts.size===2?{d:dist(),z:view.zoom}:null;});
  cv.addEventListener("pointermove",e=>{if(!pts.has(e.pointerId))return;const q=pts.get(e.pointerId),dx=e.clientX-q[0],dy=e.clientY-q[1];pts.set(e.pointerId,[e.clientX,e.clientY]);
    if(pts.size===1){view.az-=dx*0.008;view.el=Math.max(-1.55,Math.min(1.55,view.el+dy*0.008));}else if(drag){view.zoom=Math.max(0.5,Math.min(12,drag.z*dist()/drag.d));}ask();});
  const up=e=>{pts.delete(e.pointerId);drag=null;};cv.addEventListener("pointerup",up);cv.addEventListener("pointercancel",up);
  function dist(){const a=[...pts.values()];return Math.hypot(a[0][0]-a[1][0],a[0][1]-a[1][1])||1;}
  cv.addEventListener("wheel",e=>{e.preventDefault();view.zoom=Math.max(0.5,Math.min(12,view.zoom*Math.exp(-e.deltaY*0.0015)));ask();},{passive:false});
  document.getElementById("reset").onclick=()=>{view={az:0,el:0.66,zoom:1};ask();};
  document.getElementById("top").onclick=()=>{view.az=0;view.el=1.55;ask();};document.getElementById("sidev").onclick=()=>{view.az=0;view.el=0.0;ask();};
  window.addEventListener("resize",ask);}
build();if(typeof DecompressionStream==="undefined"){document.getElementById("note").textContent="This browser is too old to unpack the picture. The pages and the numbers below are whole.";}else{setup();}show();
</script></body></html>
'''


if __name__ == '__main__':
    only = [int(a) for a in sys.argv[1:] if a.lstrip('-').isdigit()]
    if only:
        for k in only: finer(k)
    else:
        path = page()
        if '--look' in sys.argv:
            import subprocess
            js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});"
                  "const p=await b.newPage({viewport:{width:1100,height:900}});const errs=[];p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));"
                  "await p.goto('file://%s');await p.waitForTimeout(2500);await p.screenshot({path:'%s'});"
                  "for(const [i,sel] of [['1','#fr button:nth-child(2)'],['2','#md button:nth-child(3)'],['3','#md button:nth-child(2)']]){await p.click(sel);await p.waitForTimeout(2000);await p.screenshot({path:'%s'.replace('.png','_'+i+'.png')});}"
                  "await p.screenshot({path:'%s'.replace('.png','_whole.png'),fullPage:true});console.log('problems:',JSON.stringify(errs));await b.close();})();") % (
                      path, os.path.join(FM.LOOKS, 'formula_page.png'), os.path.join(FM.LOOKS, 'formula_page.png'), os.path.join(FM.LOOKS, 'formula_page.png'))
            print(subprocess.run(['node', '-e', js], capture_output=True, text=True, cwd=HERE))
