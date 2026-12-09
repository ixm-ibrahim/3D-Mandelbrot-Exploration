# -*- coding: utf-8 -*-
"""alive.py : what the slides of part A share. Their pictures are not drawn here and not recorded: the frame page
(frame.html, one folder up) holds an engine that draws part A's steps live, and a slide of part A carries that engine
inside its own page. The slide's player (cslide_script.js) says which frame shows; alive.js sets the engine to what
that frame is (which of the engine's steps, which fractal, the values of the step's sliders, the slice), and the
engine draws it. So every picture of part A can be rotated by hand, moved nearer and drawn at a higher resolution.

A slide of part A is a folder beside this file (a1 ... a9) with

    slide_common.py     its fixed words as cslide.py wants them, LIVE = True, and STEP: the engine's step it shows
                        (its id in frame.html, 'a_fractal' ... 'a_wish', or 'a_rabbit_pages' which is added here)
    frames.py           PARTS, BOARD, and setting(k, i) -> what the engine is set to for frame i of fractal k:
                        {'v': [the values of the step's sliders], 'slice': the slice along the flat plane shows,
                         'id': another step of the engine than STEP (a slide may go through two)}

    python cslide.py a2          the slide's page is made (nothing is drawn for it, so this takes a second)

What is taken of the frame page: its script from the beginning up to the end of part A (the engine, the shared files,
the pools of steps, part A), not the later parts and not their pictures. Eight places of it are changed (PATCHES): the
size the engine draws at was fixed and can now be set (LT.quality), a frame can be set from outside (LT.drive), and
the Rabbit gets a step with 36 pages. A place that is not found exactly once stops the run: the frame page changed.
"""
import os, sys, json, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

FRAME_PAGE = os.path.join(HERE, '..', 'frame.html')
SIZE = (680, 380)                    # the engine's picture, in its own units
# the Resolution menu: (its word, how many places of the picture the engine draws per unit, how much denser a flat page is drawn)
LEVELS = (('Standard', 2, 1), ('High', 3, 1.5), ('Highest', 4, 2))
HINT = 'Drag to rotate. Double-click a place to zoom in on it.'

_BEGIN = "(function(){\nconst PF='y'"
_END = '// ---- part_b_help.js'
_TAIL = 'try{(function(){\n'

# the Rabbit's 36 pages: the pool's step with one page after another rotated into its place, named as part A names things
_RABBIT_PAGES = ("pick(POOL.a,'revolved',{id:'a_rabbit_pages',v:[28,32,150,340,195],h:'',y:'',c:'',ci:1,ap:0,on:null,l:[],"
                 "s:[['Pages drawn',0,360,360,1,x=>Math.min(36,1+Math.floor(x/10))]],"
                 "d(){aAx(2);if(v[0]<360)return;const a=175*RD;"
                 "aTag('the first page',[.62,-.56,0],[1.95,-1,0],'left');"
                 "aTag('the last page',[-.62,.56*Math.cos(a),.56*Math.sin(a)],[-1.35,-1.25,0],'center',14)}}),\n\n")

PATCHES = (
    # the size the engine draws at, and what is as big as the picture, can be set anew
    ("const KQ=2,IW=W*KQ,IH=H*KQ;", "let KQ=2,QD=1,IW=W*KQ,IH=H*KQ;"),
    ("g=$('b').getContext('2d'),img=ga.createImageData(IW,IH),D=img.data,zb=new Float32Array(IW*IH);",
     "g=$('b').getContext('2d');let img=ga.createImageData(IW,IH),D=img.data,zb=new Float32Array(IW*IH);"),
    ("const RBO=[0,0,0],gb=new Uint8Array(IW*IH*4),gd=new Float32Array(IW*IH),gm=new Uint8Array(IW*IH),gtx={},",
     "let gb=new Uint8Array(IW*IH*4),gd=new Float32Array(IW*IH),gm=new Uint8Array(IW*IH);const RBO=[0,0,0],gtx={},"),
    ("g.setTransform(2,0,0,2,0,0);g.clearRect(0,0,W,H);", "g.setTransform(KQ,0,0,KQ,0,0);g.clearRect(0,0,W,H);"),
    # a flat page is drawn from more places when the picture is finer
    ("function page(key,kind,F,deg,colf,x0,x1,r0,r1,MW,MH,ax,ay){if(cache[key])return cache[key];",
     "function page(key,kind,F,deg,colf,x0,x1,r0,r1,MW,MH,ax,ay){if(QD!=1){key+='|'+QD;MW=Math.round(MW*QD);MH=Math.round(MH*QD)}if(cache[key])return cache[key];"),
    # while a finer picture is rotated by hand its solid is drawn coarser, as the engine does on a slow machine
    ("lo=quick()&&(gt>70||!!j.cam)", "lo=quick()&&(gt>70||KQ>2||!!j.cam)"),
    # the Rabbit's 36 pages
    ("pick(POOL.a,'rings',{id:'a_rings',", _RABBIT_PAGES + "pick(POOL.a,'rings',{id:'a_rings',"),
    # LT.quality(q, d): draw q places per unit, flat pages d times denser (the next draw shows it).
    # LT.drive(id, k, values, slice, moving): the step with that id, the fractal k, the sliders at those values, the
    # slice along the flat plane, and drawn coarse while it moves. Another step of the same slide keeps the eye
    # where the reader's hand left it.
    ("setPart(PG.start);TB[1]=performance.now();LT.booted=1;",
     "LT.quality=(q,d)=>{if(q==KQ&&d==QD)return 0;KQ=q;QD=d;IW=W*KQ;IH=H*KQ;[$('a'),$('b')].forEach(c=>{c.width=IW;c.height=IH});"
     "img=ga.createImageData(IW,IH);D=img.data;zb=new Float32Array(IW*IH);gb=new Uint8Array(IW*IH*4);gd=new Float32Array(IW*IH);gm=new Uint8Array(IW*IH);"
     "if(GL){GL.canvas.width=IW;GL.canvas.height=IH}return 1};"
     "LT.drive=(id,k,vv,cut,mv)=>{const i=S.findIndex(s=>s.id==id);if(i<0)return 0;QUIET=1;try{"
     "if(i!=n){const m=VMV[0],c=[yaw,pit,sc,cx,cy,pv];go(i);if(m){yaw=c[0];pit=c[1];sc=c[2];cx=c[3];cy=c[4];pv=c[5];VMV[0]=1}}"
     "if(ci!=k&&S[n].ci==null&&cok(k)==k){ci=k;tog();apb();if(typeof S[n].v=='function')sv()}"
     "vv.forEach((x,j)=>{if(j<v.length&&x!=null)v[j]=x});fl=cut&&!S[n].nf?1:0;sld=mv?1:0;clearTimeout(stm);flb();out();cap()}"
     "catch(e){stepFail(e)}finally{QUIET=0}draw();return 1};"
     "setPart(PG.start);TB[1]=performance.now();LT.booted=1;"),
)

_engine = None


def engine():
    """the engine's script for a slide of part A (see the head of this file)"""
    global _engine
    if _engine is None:
        with open(FRAME_PAGE, encoding='utf-8') as fh: s = fh.read()
        if s.count(_BEGIN) != 1 or s.count(_END) != 1: raise SystemExit('frame.html: the beginning of its script or the end of its part A was not found')
        body = s[s.index(_BEGIN):s.index(_END)]
        if not body.endswith(_TAIL): raise SystemExit('frame.html: part A does not end as expected')
        body = body[:-len(_TAIL)] + 'boot();\n})();'
        for old, new in PATCHES:
            if body.count(old) != 1: raise SystemExit('frame.html: a place alive.py changes is there %d times: %s' % (body.count(old), old[:70]))
            body = body.replace(old, new)
        if '</script' in body.lower(): raise SystemExit('frame.html: the engine holds the end of a script')
        _engine = body
    return _engine


# what the engine expects to find in its page, without a word in it and not shown: the engine writes its own page's
# texts and controls there, and the slide shows none of them. Its two canvases are the slide's picture (PICTURE).
MARKUP = """<div id="live" hidden>
<h2 id="ysr"></h2><nav id="ytabs"></nav>
<button id="yk"></button><span id="yn"></span><button id="yf"></button>
<span id="yt"><button id="yt0"></button><button id="yt1"></button><button id="yt2"></button><button id="yt3"></button></span>
<button id="yx"></button><div id="yap"><span></span></div><p id="yah"></p>
<p id="yh" style="color:#18201d"></p><p id="yy"></p><p id="yc" style="color:#56625d"></p>
<span id="yhi"></span><button id="yzo"></button><button id="yzi"></button><button id="yz"></button>
<div id="yvw"><label id="yvml"><span id="yvmt"></span><select id="yvm"></select></label><label><select id="ycs"><option value="0"></option><option value="1"></option></select></label>
<button id="ytl"></button><button id="yq"></button><span id="ym"></span></div>
<div id="yl"></div><div id="ys"></div>
</div>
"""
PICTURE = """<div class="picture space">
<canvas id="ya" width="1360" height="760"></canvas>
<canvas id="yb" width="1360" height="760" role="img" aria-labelledby="lines"></canvas>
<p id="note3d">@HINT@</p>
<p id="yw" class="wait"></p>
</div>
""" + MARKUP


def settings(S, F, k):
    """-> (the engine's steps the slide goes through, [for each frame of fractal k: the step's number among them,
    1 when the slice shows, the sliders' values])"""
    ids = []; out = []
    for i in range(F.BOARD.n):
        st = F.setting(k, i); sid = st.get('id', S.STEP)
        if sid not in ids: ids.append(sid)
        out.append([ids.index(sid), 1 if st.get('slice') else 0] + [v for v in st.get('v', [])])
    return ids, out


def source(S, F):
    """the scripts of a slide of part A that stand before the slide's player: what each frame is, the engine, and
    (alive.js, put in by cslide.py) what sets the engine to a frame"""
    ids = []; sets = {}
    for k, name, word in S.FRACTALS:
        mine, rows = settings(S, F, k)
        for j, sid in enumerate(mine):
            if sid not in ids: ids.append(sid)
        sets[str(k)] = [[ids.index(mine[r[0]])] + r[1:] for r in rows]
    live = {'steps': ids, 'levels': [[q, d] for word, q, d in LEVELS], 'set': sets}
    return ('<script>\nvar SLIDE_LIVE = %s;\nwindow.__ltpage = { start: "a" };\n</script>\n<script id="live-engine">\n%s\n</script>\n'
            % (json.dumps(live, separators=(',', ':')), engine()))


def picture():
    return PICTURE.replace('@HINT@', html.escape(HINT))
