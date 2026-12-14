# -*- coding: utf-8 -*-
# try_tool.py : the built tool (site\index.html) in headless Chrome, through the project's own tools/shot.py (read, not
# changed; no bytecode written beside it). It opens the page from a small local server on this machine (so that the
# frames and their pages are served as on the real place), goes through the parts and the slides of parts A, B, C and D,
# and photographs. What the page logs as a problem is printed.
#   python try_tool.py [width height] [--py DIR]     -> shots\t19_<width>_*.png
# --py DIR: for a build in which the reader hands Python over (build.py --py-given --py-js DIR): Pyodide's five files
# are taken from DIR and handed to the page as a reader would; without it that build's box is looked at and no more.
import os, re, sys, time, json, threading, functools, http.server, socketserver
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import shot
SITE = os.path.join(HERE, 'site'); OUT = os.path.join(HERE, 'shots'); os.makedirs(OUT, exist_ok=True)
PYDIR = sys.argv[sys.argv.index('--py') + 1] if '--py' in sys.argv else None
if PYDIR: i = sys.argv.index('--py'); del sys.argv[i:i + 2]
W = int(sys.argv[1]) if len(sys.argv) > 2 else 1200
H = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
NS = len([f for f in os.listdir(os.path.join(SITE, 'b')) if f.startswith('slide-') and f.endswith('.html')])
NA = len([f for f in os.listdir(os.path.join(SITE, 'a')) if f.startswith('slide-') and f.endswith('.html')]) if os.path.isdir(os.path.join(SITE, 'a')) else 0     # 0: part A is not told as slides
NC = len([f for f in os.listdir(os.path.join(SITE, 'c')) if f.startswith('slide-') and f.endswith('.html')]) if os.path.isdir(os.path.join(SITE, 'c')) else 0     # 0: part C is not told as slides
ND = len([f for f in os.listdir(os.path.join(SITE, 'd')) if f.startswith('slide-') and f.endswith('.html')]) if os.path.isdir(os.path.join(SITE, 'd')) else 0     # 0: part D is not told as slides


class Quiet(http.server.SimpleHTTPRequestHandler):
    # pages are sent as UTF-8, as the real place sends them
    extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map, **{'.html': 'text/html; charset=utf-8'})
    def log_message(self, *a): pass


srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=SITE))
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = 'http://127.0.0.1:%d/index.html' % port
t0 = time.time(); bad = 0
FR = "var f=window.__ltslides.frame();"


def state(page):
    return json.loads(page.js("var s=window.__ltslides.state();" + FR +
                              "return JSON.stringify({s:s,src:f?f.getAttribute('src'):null,h:f?f.style.height:null,"
                              "body:document.getElementById('ybody').style.display,bs:document.getElementById('bs').hidden,"
                              "n:document.getElementById('bsn').textContent,next:document.getElementById('bsf').textContent,"
                              "frames:document.querySelectorAll('#bsw iframe').length,seen:document.querySelectorAll('#bsw .bsh.on').length,"
                              "wide:document.documentElement.scrollWidth,win:window.innerWidth,hash:location.hash,"
                              "pressed:[].map.call(document.querySelectorAll('#ytabs button[aria-pressed=\"true\"]'),function(b){return b.id}).join(',')})"))


def inner(page, code):
    # run code inside the shown slide's frame (same place of origin on the local server)
    return page.js(FR + "if(!f)return 'no frame';var d=f.contentDocument,w=f.contentWindow;" + code)


def inner_wait(page, code, timeout=60):
    # wait until code, run inside the shown slide's frame, gives something true
    return page.wait("(function(){" + FR + "if(!f)return false;var d=f.contentDocument,w=f.contentWindow;" + code + "})()", timeout=timeout)


def shown(page, timeout=60):
    # the wanted slide has loaded and stands in view
    page.wait("(function(){var s=window.__ltslides.state();return s.on&&s.ready&&!s.wait})()", timeout=timeout)


# what the slide's picture shows: is it in view, which fractal is pressed, and the colours at 35 places of the picture
SIG = ("var c=d.querySelector('.picture canvas')||d.querySelector('canvas'),x=c.getContext('2d'),s=[],i,j,p;"
       "for(i=1;i<8;i++)for(j=1;j<6;j++){p=x.getImageData(Math.floor(c.width*i/8),Math.floor(c.height*j/6),1,1).data;s.push(p[0]+p[1]*3+p[2]*7+p[3]*11)}"
       "var b=d.querySelector('#fractals button[aria-pressed=\"true\"]');"
       "return (c.style.visibility||'in view')+'|'+(b?b.textContent:'none')+'|'+s.join(',')")


def step_now(page):
    return inner(page, "var b=d.querySelector('#stages button[aria-pressed=\"true\"]');return b?b.getAttribute('data-n'):'none'")


def walk(page, letter, last):
    # from the first slide of the open part on, slide by slide with Next: the fractal has to come along, the next
    # slide has to be loaded ahead, and a slide that was loaded ahead has to play from its start when it is shown
    global bad
    for n in range(2, last + 1):
        early = page.wait("window.__ltslides.state().pool['%d'] === 'waiting'" % n, timeout=40)
        if not early: bad += 1; print('  FAULT: slide %d was not loaded ahead: %s' % (n, state(page)['s']['pool']))
        if n > 2: time.sleep(1.5)       # a reader stays at least this long on a slide
        page.js("window.__c0 = performance.now(); document.getElementById('bsf').click(); return 1")
        sig0 = inner(page, SIG)
        at_once = state(page)
        time.sleep(0.5); s_early = step_now(page); sig1 = inner(page, SIG)
        # a slide whose opening step is more than one picture (part C's slide 2) moves in that half second: there the
        # picture has to be in view and of the chosen fractal at once, and has to have moved on
        moves = inner(page, "try{var D=w.SLIDE_DATA,T=D.set[D.order[0]].stages[0];return T.last>T.first?1:0}catch(e){return 0}") == 1
        same = (sig0.split('|')[:2] == sig1.split('|')[:2] and sig0 != sig1) if moves else sig0 == sig1
        print('   the picture at once: %s | after 0.5 s: %s | %s: %s' % (sig0.split('|')[:2], sig1.split('|')[:2], 'the opening moves, on the same fractal' if moves else 'the same picture', same))
        if not same: bad += 1; print('  FAULT: slide %d did not show its first picture on the chosen fractal at once' % n)
        time.sleep(5.5); s_late = step_now(page)
        st = state(page)
        got = inner(page, "var b=d.querySelector('#fractals button[aria-pressed=\"true\"]');return d.title+' | pressed '+(b?b.textContent:'none')+' | main '+Math.ceil(d.querySelector('main').getBoundingClientRect().height)+' | frame '+w.innerHeight+' | wide '+d.documentElement.scrollWidth+' of '+w.innerWidth")
        # what kind of slide it is, read from its page: one with steps plays by itself (unless the tool leaves it to
        # the reader: data-auto 0, a slide with a menu of what is shown); one without fractal buttons
        # shows one shape whatever the fractal
        plays = inner(page, "return d.querySelectorAll('#stages button[data-n]').length") > 1 and inner(page, "return d.documentElement.getAttribute('data-auto')") != '0'; one_shape = inner(page, "return d.getElementById('fractals')?0:1") == 1
        # a slide that has no button for the chosen fractal (some of part A are of one fractal only) keeps its own
        has_rabbit = inner(page, "return d.querySelector('#fractals button[data-k=\"1\"]')?1:0") == 1
        print('slide %d | %s | %s | height %s | ahead %s, in view at once %s | step after 0.5 s: %s, after 6 s: %s | loaded now %s | %s'
              % (n, st['n'], st['src'], st['h'], early, at_once['s']['ready'] and not at_once['s']['wait'], s_early, s_late, st['s']['pool'], got))
        if st['s']['cur'] != n or ('pressed Rabbit' not in got and has_rabbit): bad += 1; print('  FAULT: wrong slide or the fractal did not come along')
        if not has_rabbit and st['s']['fractal'] != '1': bad += 1; print('  FAULT: the tool lost the chosen fractal on a slide with one shape')
        if early and not (at_once['s']['ready'] and not at_once['s']['wait']): bad += 1; print('  FAULT: a slide loaded ahead was not in view at once')
        if plays and (s_early not in ('0', '1') or s_late in ('0', 'none')): bad += 1; print('  FAULT: the slide did not play from its start')
        if not plays and sig1 != inner(page, SIG): bad += 1; print('  FAULT: a slide that waits for the reader changed its picture by itself')
        if st['seen'] != 1: bad += 1; print('  FAULT: %d slides in view' % st['seen'])
        if st['frames'] > 3: bad += 1; print('  FAULT: %d slides are loaded at once' % st['frames'])
        if st['wide'] > st['win'] + 1: bad += 1; print('  FAULT: the page is wider than the window: %s > %s' % (st['wide'], st['win']))
        page.shot(os.path.join(OUT, 't19_%d_%s%02d.png' % (W, letter, n)))


with shot.open_page(url, size=(W, H), theme='light') as page:
    page.wait("document.readyState === 'complete' && window.__lt && window.__lt.booted", timeout=90)
    time.sleep(2)
    st = state(page); print('opened: part A |', st); page.shot(os.path.join(OUT, 't19_%d_a.png' % W))
    if NA and (st['bs'] or st['body'] != 'none' or st['s']['part'] != 'a' or st['s']['cur'] != 1 or not (st['src'] or '').startswith('a/slide-01')):
        bad += 1; print('  FAULT: part A does not open on its first slide')
    page.js("document.getElementById('ytab-b').click(); return 1")
    wait_note = page.js("var q=document.getElementById('bsq');return (q.hidden?'hidden':'shown')+' | '+q.textContent")
    shown(page); time.sleep(3)
    st = state(page); print('part B | the note right after the click: %s |' % wait_note, st)
    if st['bs'] or st['body'] != 'none' or not st['s']['frame'] or st['seen'] != 1: bad += 1; print('  FAULT: the viewer is not shown')
    page.shot(os.path.join(OUT, 't19_%d_b01.png' % W))
    # choose the Rabbit inside slide 1, then go on slide by slide: the fractal has to come along, the next slide has
    # to be loaded ahead, and a slide that was loaded ahead has to play from its start when it is shown
    print('  inside slide 1:', inner(page, "var b=d.querySelector('#fractals button[data-k=\"1\"]');b.click();return d.title+' | pressed '+d.querySelector('#fractals button[aria-pressed=\"true\"]').textContent"))
    # slide 2 was loaded ahead on the Basilica: it has to change to the Rabbit while it waits
    time.sleep(2)
    held = page.js("var f=window.__ltslides.frameOf(2);if(!f)return 'not loaded';var b=f.contentDocument.querySelector('#fractals button[aria-pressed=\"true\"]');return b?b.textContent:'none'")
    print('  slide 2, waiting, is on:', held)
    if held != 'Rabbit': bad += 1; print('  FAULT: the waiting slide did not change its fractal')
    walk(page, 'b', NS)
    print('last slide, the button says:', state(page)['next'])
    # a slide far from the shown one is not loaded: the note says so until it is there
    page.js("window.__ltslides.open(1, 0); return 1"); shown(page); time.sleep(1)
    page.js("document.querySelector('#bsl button[data-s=\"5\"]').click(); return 1")
    note = page.js("var q=document.getElementById('bsq');return (q.hidden?'hidden':'shown')+' | '+q.textContent+' | in view '+document.querySelectorAll('#bsw .bsh.on').length")
    shown(page); time.sleep(4)
    st = state(page); print('from slide 1 to slide 5 by its button | the note right after the click: %s | then %s, step %s, loaded %s' % (note, st['n'], step_now(page), st['s']['pool']))
    if st['s']['cur'] != 5 or st['seen'] != 1 or st['s']['wait']: bad += 1; print('  FAULT: slide 5 is not shown')
    # a slide's own list, if it has one (slide 7): change it from inside
    page.js("window.__ltslides.open(7, 0); return 1"); shown(page); time.sleep(6)
    print('  slide 7 list:', inner(page, "var s=d.querySelector('select');if(!s)return 'none';s.value='3';s.dispatchEvent(new w.Event('change',{bubbles:true}));return s.options.length+' entries'"))
    time.sleep(8); page.shot(os.path.join(OUT, 't19_%d_b07_entry4.png' % W))
    # Back: the slide just left is shown again and plays from its start
    page.js("document.querySelector('#bsl button[data-s=\"2\"]').click(); return 1"); shown(page); time.sleep(3)
    page.js("document.getElementById('bsf').click(); return 1"); shown(page); time.sleep(7)
    page.js("document.getElementById('bsk2').click(); return 1"); shown(page); time.sleep(0.5); s_early = step_now(page); time.sleep(5); s_late = step_now(page)
    st = state(page); print('button 2, Next, Back | %s %s | step after 0.5 s: %s, after 5.5 s: %s | loaded %s' % (st['n'], st['src'], s_early, s_late, st['s']['pool']))
    if st['s']['cur'] != 2 or s_late in ('0', 'none'): bad += 1; print('  FAULT: Back did not lead to slide 2 playing')
    page.js("document.getElementById('bsk').click(); return 1"); shown(page); time.sleep(3)
    st = state(page)
    if st['s']['cur'] != 1: bad += 1; print('  FAULT: Back did not lead to slide 1')
    page.js("window.__ltslides.open(%d, 0); return 1" % NS); shown(page); time.sleep(3)
    page.js("document.getElementById('bsf3').click(); return 1"); time.sleep(4)
    if NC:
        # part C is told as slides too: it opens on its first slide, with its own list of buttons and the fractal chosen in part B
        shown(page); time.sleep(3)
        st = state(page); print('Next on the last slide of part B |', st)
        lst = page.js("var n=document.getElementById('bsl');return n.getAttribute('aria-label')+' | '+n.querySelectorAll('button').length+' buttons'")
        got = inner(page, "var b=d.querySelector('#fractals button[aria-pressed=\"true\"]');return d.title+' | pressed '+(b?b.textContent:'none')")
        print('  part C | %s | %s | %s' % (lst, st['n'], got))
        if (st['pressed'] != 'ytab-d' or st['bs'] or st['body'] != 'none' or st['s']['part'] != 'd' or st['s']['cur'] != 1 or st['seen'] != 1
                or not (st['src'] or '').startswith('c/slide-01') or lst != 'The slides of part C | %d buttons' % NC or 'pressed Rabbit' not in got):
            bad += 1; print('  FAULT: part C does not open on its first slide as it should')
        page.shot(os.path.join(OUT, 't19_%d_c01.png' % W))
        if os.path.isfile(os.path.join(SITE, 'c', 't1.json')):
            # the finer solids of part C lie in tiles beside the pages (build.py): at the end of a step High shows the
            # tiles of the whole frame, and Highest those of the part in view once the reader has come near enough
            TILES = "var c=d.getElementById('pic3d');return c?(c.getAttribute('data-tiles')||''):'no picture'"
            PICK = "var s=d.getElementById('v3dres');s.selectedIndex=%d;s.dispatchEvent(new w.Event('change'));return s.options[s.selectedIndex].textContent"
            inner(page, "var b=d.querySelectorAll('#stages button[data-n]');b[b.length-1].click();return 1"); time.sleep(1)
            inner_wait(page, "var p=d.getElementById('play');return !p||p.getAttribute('data-going')!=='1'", timeout=90); time.sleep(1)
            t1 = time.time(); w1 = inner(page, PICK % 1); ok1 = inner_wait(page, "return /^1 [1-9]/.test(d.getElementById('pic3d').getAttribute('data-tiles')||'')", timeout=90); g1 = inner(page, TILES); s1 = time.time() - t1
            print('  the tiles | %s: %s after %.1f s' % (w1, g1, s1)); page.shot(os.path.join(OUT, 't19_%d_c01_tiles.png' % W))
            if not ok1: bad += 1; print('  FAULT: the tiles of the finer solids do not show as they should')
            inner(page, PICK % 0); inner(page, "d.getElementById('v3dreset').click();d.querySelector('#stages button[data-n]').click();return 1"); time.sleep(2)
            # slide 2 has a finer grid than High's: the tiles of the finest grid show once the reader has come near (its third step button)
            page.js("document.querySelector('#bsl button[data-s=\"2\"]').click(); return 1"); shown(page); time.sleep(3)
            inner(page, "d.querySelectorAll('#stages button[data-n]')[2].click();return 1"); time.sleep(1)
            inner_wait(page, "var p=d.getElementById('play');return !p||p.getAttribute('data-going')!=='1'", timeout=90); time.sleep(1)
            w2 = inner(page, PICK % 2); okf = inner_wait(page, "return /^1 [1-9]/.test(d.getElementById('pic3d').getAttribute('data-tiles')||'')", timeout=90); far = inner(page, TILES)
            inner(page, "for(var i=0;i<9;i++)d.getElementById('v3din').click();return 1")
            t1 = time.time(); ok4 = inner_wait(page, "return /^4 [1-9]/.test(d.getElementById('pic3d').getAttribute('data-tiles')||'')", timeout=120); g4 = inner(page, TILES); s4 = time.time() - t1
            print('  the tiles, slide 2 | %s from afar: %s; near: %s after %.1f s' % (w2, far, g4, s4))
            page.shot(os.path.join(OUT, 't19_%d_c02_tiles.png' % W))
            if not okf or not ok4: bad += 1; print('  FAULT: the tiles of the finest grid do not show as they should')
            inner(page, PICK % 0); inner(page, "d.getElementById('v3dreset').click();d.querySelector('#stages button[data-n]').click();return 1"); time.sleep(1)
            page.js("window.__ltslides.open(1, 0); return 1"); shown(page); time.sleep(2)
        walk(page, 'c', NC)
        print('last slide of part C, the button says:', state(page)['next'])
        page.js("document.getElementById('bsf3').click(); return 1"); time.sleep(4)
        if ND:
            # part D is told as slides too: it opens on its first slide, with the fractal chosen before; after its last
            # slide Next leads to part E, which the frame page tells
            shown(page); time.sleep(3); st = state(page)
            got = inner(page, "var b=d.querySelector('#fractals button[aria-pressed=\"true\"]');return d.title+' | pressed '+(b?b.textContent:'none')")
            print('Next on the last slide of part C | %s | %s | %s' % (st['n'], st['src'], got))
            if (st['pressed'] != 'ytab-e' or st['bs'] or st['s']['part'] != 'e' or st['s']['cur'] != 1 or st['seen'] != 1
                    or not (st['src'] or '').startswith('d/slide-01') or 'pressed Rabbit' not in got):
                bad += 1; print('  FAULT: part D does not open on its first slide as it should')
            walk(page, 'd', ND)
            print('last slide of part D, the button says:', state(page)['next'])
            page.js("document.getElementById('bsf3').click(); return 1"); time.sleep(4)
            st = state(page); print('Next on the last slide of part D |', st)
            if st['pressed'] != 'ytab-f' or not st['bs'] or st['body'] == 'none' or st['s']['frame'] or st['frames']: bad += 1; print('  FAULT: part E is not open as it should be')
            page.shot(os.path.join(OUT, 't19_%d_e.png' % W))
        else:
            st = state(page); print('Next on the last slide of part C |', st)
            if st['pressed'] != 'ytab-e' or not st['bs'] or st['body'] == 'none' or st['s']['frame'] or st['frames']: bad += 1; print('  FAULT: part D is not open as it should be')
            page.shot(os.path.join(OUT, 't19_%d_d.png' % W))
    else:
        st = state(page); print('Next on the last slide |', st)
        if st['pressed'] != 'ytab-d' or not st['bs'] or st['body'] == 'none' or st['s']['frame'] or st['frames']: bad += 1; print('  FAULT: part C is not open as it should be')
        page.shot(os.path.join(OUT, 't19_%d_c.png' % W))
    # the other parts still open, and the parts told as slides again remember their slides
    for key in (() if ND else ('e',)) + ('f', 'g') + (() if NA else ('a',)):
        page.js("document.getElementById('ytab-%s').click(); return 1" % key); time.sleep(2.5)
        st = state(page)
        head = page.js("return document.getElementById('yh').textContent.slice(0,70)+' | '+document.getElementById('yn').textContent")
        print('part %s | %s | panel shown: %s | %s' % (key, st['pressed'], st['body'] != 'none' and st['bs'], head))
        if st['body'] == 'none' or not st['bs']: bad += 1; print('  FAULT: the shared panel is not back')
    page.shot(os.path.join(OUT, 't19_%d_a_again.png' % W))
    page.js("document.getElementById('ytab-b').click(); return 1"); shown(page); time.sleep(4)
    st = state(page); print('part B again |', st['n'], st['src'], st['hash'], st['s']['pool'])
    if st['s']['cur'] != NS or not (st['src'] or '').startswith('b/slide-%02d' % NS): bad += 1; print('  FAULT: part B did not come back on the slide it was left on')
    page.shot(os.path.join(OUT, 't19_%d_b_again.png' % W))
    if NC:
        # straight from part B to part C by its tab: part B's slides go, part C comes back on the slide it was left on
        page.js("document.getElementById('ytab-d').click(); return 1"); shown(page); time.sleep(4)
        st = state(page); print('part C again |', st['n'], st['src'], st['hash'], st['s']['pool'], '| frames', st['frames'])
        if st['s']['part'] != 'd' or st['s']['cur'] != NC or not (st['src'] or '').startswith('c/slide-%02d' % NC) or st['seen'] != 1 or st['frames'] > 3:
            bad += 1; print('  FAULT: part C did not come back on the slide it was left on')
        page.shot(os.path.join(OUT, 't19_%d_c_again.png' % W))
        # a slide with the Way menu (the ways of standing a bulb upright): the menu stands on the tool's bar, the way
        # picked there shows another shape on the Twisted fractal and goes along to the next slide that has the menu;
        # every fractal has its own shapes of every way (on the Basilica the three are the same shape, which is the
        # check of the ways). Of a page over 20 MiB the tool's build keeps the shapes of ways 2 and 3 in files beside the
        # page, which the page reads when the way is first shown; a smaller page keeps them inside and reads no file
        WAYS = "var b=d.getElementById('waypick'),l=d.querySelector('#waylines p.on');return (b?'choice '+b.options[b.selectedIndex].textContent.slice(0,1):'none')+' | '+(l?l.textContent.slice(0,11):'none')"
        ON_BAR = "var b=document.querySelectorAll('select[data-g=\"ways\"]');return b.length+' on the bar with '+(b.length?b[0].options.length:0)+' choices, '+[].filter.call(b,function(x){return x.disabled}).length+' at rest, '+document.querySelectorAll('button[data-g=\"ways\"]').length+' buttons'"
        PICK = "var b=document.querySelector('select[data-g=\"ways\"]');b.selectedIndex=%d;b.dispatchEvent(new Event('change',{bubbles:true}));return 1"
        CW = 2                                                                 # part C's first slide with the menu "Vertical bulbs": slide 1 is the wish
        page.js("window.__ltslides.open(%d, 0); return 1" % CW); shown(page); time.sleep(2)
        if not inner(page, "return d.querySelectorAll('#waypick').length"): bad += 1; print('  FAULT: slide %d of part C has no Way menu' % CW)
        else:
            inner(page, "d.querySelector('#fractals button[data-k=\"3\"]').click(); return 1"); time.sleep(3)
            inner(page, "d.querySelector('#stages button[data-n=\"2\"]').click(); return 1"); time.sleep(12)
            on_bar = page.js(ON_BAR)
            page.js(PICK % 0); time.sleep(2.5); sig1 = inner(page, SIG); got1 = inner(page, WAYS)
            page.js(PICK % 1); time.sleep(2.5); sig2 = inner(page, SIG); got2 = inner(page, WAYS)
            st = state(page); page.shot(os.path.join(OUT, 't19_%d_c%02d_way2.png' % (W, CW)))
            READ = "return [w.SLIDE_SHAPES['3w2']&&w.SLIDE_SHAPES['3w2'].from||'in the page',d.getElementById('pic3d').getAttribute('data-shown'),w.performance.getEntriesByType('resource').map(function(e){return e.name.split('/').pop()}).filter(function(n){return /w[0-9]+[.]json$/.test(n)}).join(',')].join(' | ')"
            read = inner(page, READ)
            print('slide %d of part C, Twisted | %s | way 1: %s | way 2: %s | another picture: %s | the tool holds way %s' % (CW, on_bar, got1, got2, sig1 != sig2, st['s']['way']))
            print('  the shapes of way 2: their file, what the picture shows, the files read | %s' % read)
            if on_bar != '1 on the bar with 3 choices, 0 at rest, 0 buttons' or not got1.startswith('choice 1 | Approach 1.') or not got2.startswith('choice 2 | Approach 2.') or sig1 == sig2 or st['s']['way'] != '2':
                bad += 1; print('  FAULT: the Way menu does not pick the way')
            r = read.split(' | ')
            if not r[1].startswith('3w2 ') or (r[2] != '' if r[0] == 'in the page' else (r[0] != 'slide-%02d.3w2.json' % CW or r[0] not in r[2] or 'w3.json' in r[2])):
                bad += 1; print('  FAULT: the shapes of way 2 were not read from their file beside the page, when the way was picked and no sooner')
            # the bar at the bottom: the steps, and under them Back and Next; at the bottom of the window while the slide
            # goes on below it, under the slide where the slide ends above it
            low = page.js("var s=document.getElementById('bsw').getBoundingClientRect();window.scrollBy(0,s.top-120);"
                          "var r=document.getElementById('bsr').getBoundingClientRect(),f=document.getElementById('bsk2').getBoundingClientRect(),g=document.getElementById('bsf3').getBoundingClientRect(),"
                          "w=document.getElementById('bsw').getBoundingClientRect();"
                          "return [Math.round(r.top),Math.round(r.bottom),Math.round(f.top),Math.round(f.bottom),Math.round(g.bottom),window.innerHeight,Math.round(w.bottom),Math.round(f.left),Math.round(g.left)]")
            print('  the bottom bar | steps %d to %d | Back %d to %d | Next ends at %d | window %d | the slide ends at %d' % tuple(low[:7]))
            if not (low[1] <= low[2] + 1 and low[3] <= low[5] + 1 and low[4] <= low[5] + 1 and low[0] > 0 and low[7] < low[8]
                    and (low[3] >= low[5] - 12 if low[6] > low[5] - 60 else low[0] <= low[6] + 30)):
                bad += 1; print('  FAULT: Back and Next do not stay at the bottom, under the steps')
            page.wait("window.__ltslides.state().pool['3'] === 'waiting'", timeout=40)
            page.js("document.getElementById('bsf').click(); return 1"); shown(page); time.sleep(3)
            st = state(page); got3 = inner(page, WAYS); fr = inner(page, "var b=d.querySelector('#fractals button[aria-pressed=\"true\"]');return b?b.textContent:'none'")
            print('  Next | %s | %s | %s' % (st['n'], fr, got3))
            if st['s']['cur'] != CW + 1 or fr != 'Twisted' or not got3.startswith('choice 2 | Approach 2.'): bad += 1; print('  FAULT: the way picked did not go along to the next slide')
            inner(page, "d.querySelector('#fractals button[data-k=\"0\"]').click(); return 1"); time.sleep(4)
            on_bar = page.js(ON_BAR)
            got0 = inner(page, WAYS); shown0 = inner(page, "return d.getElementById('pic3d').getAttribute('data-shown')"); print('  on the Basilica | %s | %s | the picture shows %s' % (on_bar, got0, shown0))
            if on_bar != '1 on the bar with 3 choices, 0 at rest, 0 buttons' or not got0.startswith('choice 2 | Approach 2.') or not str(shown0).startswith('0w2 '):
                bad += 1; print('  FAULT: the Way menu does not show way 2 worked out for the Basilica')
            page.shot(os.path.join(OUT, 't19_%d_c%02d_basilica.png' % (W, CW + 1)))
            # Custom on a slide of part C: the coarse shape the page makes itself holds the bulbs stood upright
            if os.path.isdir(os.path.join(SITE, 'py')):
                nb = page.js("var b=[].filter.call(document.querySelectorAll('#bst button'),function(x){return x.textContent==='Custom'&&x.style.display!=='none'});if(b.length)b[0].click();return b.length"); time.sleep(3)
                lv = json.loads(inner(page, "var c=d.getElementById('pic3d'),n=d.getElementById('cnote');return JSON.stringify({live:c.getAttribute('data-live'),stood:c.getAttribute('data-stood'),note:n?n.textContent:null})"))
                print('  Custom on slide %d of part C | on the bar: %s | %s' % (CW + 1, nb, lv))
                page.shot(os.path.join(OUT, 't19_%d_c%02d_custom.png' % (W, CW + 1)))
                if nb != 1 or not lv['live'] or not int(lv['stood'] or 0) or 'stood upright' not in (lv['note'] or ''): bad += 1; print('  FAULT: the coarse shape of a slide of part C does not hold the bulbs stood upright')
            # as it was for what follows: the Rabbit, way 1, the last slide
            inner(page, "d.querySelector('#fractals button[data-k=\"3\"]').click(); return 1"); time.sleep(2)
            # on the way there, a slide whose shapes of way 2 do lie in a file beside the page: opened in way 2, it
            # reads that file and not way 3's
            far = sorted(f for f in os.listdir(os.path.join(SITE, 'c')) if f.startswith('slide-') and f.endswith('.3w2.json'))
            if far:
                page.js("window.__ltslides.open(%d, 0); return 1" % int(far[0][6:8])); shown(page)
                ok = inner_wait(page, "return /^3w2 /.test(d.getElementById('pic3d').getAttribute('data-shown')||'')", timeout=60); r = inner(page, READ).split(' | ')
                print('  slide %d of part C in way 2: the file of its shapes, what the picture shows, the files read | %s' % (int(far[0][6:8]), ' | '.join(r)))
                if not ok or r[0] != far[0] or far[0] not in r[2] or 'w3.json' in r[2]:
                    bad += 1; print('  FAULT: the shapes of way 2 were not read from their file beside the page')
            # the slide with two menus (how a bulb is stood upright, and how the flat fractal is inflated): both stand on
            # the tool's bar, every pair of choices has its own shapes (numbered (second choice - 1) * 3 + way), read
            # from a file beside the page when the pair is first shown; the way picked before goes along (way 2 here)
            mix = sorted(set(int(f[6:8]) for f in os.listdir(os.path.join(SITE, 'c')) if re.match(r'slide-\d\d\.3w([4-9]|\d\d)\.json$', f)))
            if mix:
                PICK2 = "var b=document.querySelectorAll('select[data-g=\"ways\"]')[1];b.selectedIndex=%d;b.dispatchEvent(new Event('change',{bubbles:true}));return 1"
                SHOWN = "return d.getElementById('pic3d').getAttribute('data-shown')"
                page.js("window.__ltslides.open(%d, 0); return 1" % mix[0]); shown(page)
                ok = inner_wait(page, "return /^3w2 /.test(d.getElementById('pic3d').getAttribute('data-shown')||'')", timeout=60); time.sleep(8)
                two = page.js("var b=document.querySelectorAll('select[data-g=\"ways\"]');return b.length+' menus on the bar, with '+[].map.call(b,function(x){return x.options.length}).join(' and ')+' choices'")
                s2 = inner(page, SIG)
                page.js(PICK2 % 2); ok8 = inner_wait(page, "return /^3w8 /.test(d.getElementById('pic3d').getAttribute('data-shown')||'')", timeout=60); time.sleep(2); s8 = inner(page, SIG)
                page.js(PICK % 0); ok7 = inner_wait(page, "return /^3w7 /.test(d.getElementById('pic3d').getAttribute('data-shown')||'')", timeout=60); time.sleep(2); s7 = inner(page, SIG)
                st = state(page); page.shot(os.path.join(OUT, 't19_%d_c_mix.png' % W))
                print('  slide %d of part C, Twisted | %s | opened in way 2: %s | third inflation: %s | then way 1: %s | three pictures: %s | the tool holds way %s'
                      % (mix[0], two, bool(ok), bool(ok8), bool(ok7), len(set((s2, s8, s7))) == 3, st['s']['way']))
                if two != '2 menus on the bar, with 3 and 6 choices' or not (ok and ok8 and ok7) or len(set((s2, s8, s7))) != 3 or st['s']['way'] != '1':
                    bad += 1; print('  FAULT: the two menus do not pick the shapes of their pair of choices')
                page.js(PICK2 % 0); time.sleep(1)
            page.js(PICK % 0); time.sleep(1)
            inner(page, "d.querySelector('#fractals button[data-k=\"1\"]').click(); return 1"); time.sleep(2)
            page.js("window.__ltslides.open(%d, 0); return 1" % NC); shown(page); time.sleep(2)
    if NA:
        # part A is told as slides too: from its first slide on, with the Rabbit chosen in part B
        page.js("document.getElementById('ytab-a').click(); return 1"); shown(page); time.sleep(4)
        st = state(page); print('part A |', st['n'], st['src'], st['hash'], st['s']['pool'])
        if st['s']['part'] != 'a' or st['s']['cur'] != 1 or not (st['src'] or '').startswith('a/slide-01') or st['seen'] != 1: bad += 1; print('  FAULT: part A did not open on its first slide')
        walk(page, 'a', NA)
        print('last slide of part A, the button says:', state(page)['next'])
        page.js("document.getElementById('bsf3').click(); return 1"); shown(page); time.sleep(4)
        st = state(page); print('Next on the last slide of part A |', st['pressed'], st['n'], st['src'])
        if st['pressed'] != 'ytab-b' or st['s']['part'] != 'b': bad += 1; print('  FAULT: part B is not open after part A')
    if os.path.isdir(os.path.join(SITE, 'py')):
        # A fractal of the reader's own (the Custom button of a slide in space): the button stands on the tool's bar; with
        # it pressed the slide shows the row for c and, at once, a coarse shape of the fractal that the page makes
        # itself (the picture's data-live), and its steps rest; a c whose fractal is dust has an empty picture and
        # cannot be worked out; Work out has the tool's own Python work the slide out, and the slide's own picture shows;
        # the next slide asks for the same c by itself; a slide that is opened again has its shapes at once.
        CUST = ("var s=w.SLIDE_DATA.set['4'],n=d.getElementById('cnote'),g=d.getElementById('cgo'),r=d.getElementById('custom'),b=d.querySelector('#fractals button[aria-pressed=\"true\"]');"
                "return JSON.stringify({has:!!s,row:r?!r.hidden:null,go:g?!g.disabled:null,note:n?n.textContent:null,pressed:b?b.textContent:'none',live:d.getElementById('pic3d').getAttribute('data-live'),stood:d.getElementById('pic3d').getAttribute('data-stood'),"
                "rest:[].filter.call(d.querySelectorAll('#stages button'),function(x){return x.disabled}).length})")
        cust = lambda: json.loads(inner(page, CUST))
        HAS = "(function(){var f=window.__ltslides.frame();return !!(f&&f.contentWindow.SLIDE_DATA&&f.contentWindow.SLIDE_DATA.set['4'])})()"
        if state(page)['s']['part'] != 'b': page.js("document.getElementById('ytab-b').click(); return 1"); shown(page); time.sleep(2)
        page.js("window.__ltslides.open(2, 0); return 1"); shown(page); time.sleep(4)
        blank = inner(page, SIG).split('|')[2]
        on_bar = page.js("var b=[].filter.call(document.querySelectorAll('#bst button'),function(x){return x.textContent==='Custom'&&x.style.display!=='none'});if(b.length)b[0].click();return b.length")
        time.sleep(1.5); c0 = cust(); empty = inner(page, SIG).split('|')[2]
        print('Custom on slide 2 of part B | on the bar: %s | %s' % (on_bar, c0))
        if on_bar != 1 or c0['pressed'] != 'Custom' or not c0['row'] or c0['has'] or not c0['go'] or not c0['rest'] or not c0['live'] or len(set(empty.split(','))) < 2:
            bad += 1; print('  FAULT: the Custom button does not show the row for c over a coarse shape of the fractal')
        if c0['stood'] != '0' or 'stood upright' in (c0['note'] or ''): bad += 1; print('  FAULT: the coarse shape of a slide of part B holds bulbs stood upright')
        if state(page)['s'].get('python') == 'given':
            # a build in which the reader hands Python over: the box stands above the slide; Work out without Python
            # says what to do; a file that is none of the five is not taken; with all five the box says so
            BOX = "var p=document.getElementById('bsp'),s=window.__ltslides.state();return JSON.stringify({box:!p.hidden,list:!document.getElementById('bspo').hidden,note:document.getElementById('bspn').textContent,links:p.querySelectorAll('a').length,files:s.files,handed:s.handed})"
            b0 = json.loads(page.js(BOX)); inner(page, "d.getElementById('cgo').click(); return 1"); time.sleep(1); c9 = cust()
            print('  the box for Python | %s | Work out without it: %s' % (b0, c9['note']))
            if not b0['box'] or not b0['list'] or b0['links'] != 5 or b0['handed'] or 'hand its five files' not in (c9['note'] or ''):
                bad += 1; print('  FAULT: the box for Python does not show, or Work out does not say that Python is missing')
            if not PYDIR:
                print('  not tried further: no --py DIR to take Pyodide\'s five files from')
                inner(page, "d.querySelector('#fractals button[data-k=\"1\"]').click(); return 1"); time.sleep(2)
                raise SystemExit('faults: %d; took %.0f s (the handing over was not tried)' % (bad, time.time() - t0))
            sys.path.insert(0, HERE); import pyrun_given
            def hand(names):
                o = page.call('Runtime.evaluate', expression="document.getElementById('bspf')")['result']['objectId']
                page.call('DOM.setFileInputFiles', files=[os.path.abspath(os.path.join(PYDIR, n)) for n in names], objectId=o); time.sleep(2.5)
                return json.loads(page.js(BOX))
            five = [f['name'] for f in pyrun_given.GIVEN['files']]
            b1 = hand(['pyodide-lock.json']); b2 = hand(five[:2]); b3 = hand(five[2:])
            print('  a file that is none of the five: %s | two of them: %s | all five: %s' % (b1['note'], b2['note'][:20], b3))
            if b1['files'] or 'Not taken: pyodide-lock.json' not in b1['note'] or b2['files'] != 2 or not b3['handed'] or b3['list'] or not b3['box']:
                bad += 1; print('  FAULT: the box does not take the five files, and only them')
        SETC = "var a=d.getElementById('cxn'),b=d.getElementById('cyn');a.value='%s';a.dispatchEvent(new w.Event('change'));b.value='%s';b.dispatchEvent(new w.Event('change'));return 1"
        inner(page, SETC % ('0.5', '0.5')); time.sleep(0.5); c1 = cust(); empty = inner(page, SIG).split('|')[2]
        print('  c = 0.5 + 0.5i | %s' % c1)
        if c1['go'] or 'dust' not in (c1['note'] or '') or c1['live'] or len(set(empty.split(','))) != 1: bad += 1; print('  FAULT: a c whose fractal is dust can be asked for, or has a picture')
        # a slider that is being moved: the coarse shape follows before the slider is let go
        inner(page, "var a=d.getElementById('cx');a.value='-1';a.dispatchEvent(new w.Event('input'));a=d.getElementById('cy');a.value='0';a.dispatchEvent(new w.Event('input'));return 1"); time.sleep(0.5); c5 = cust()
        print('  the sliders moved to -1 and 0, not let go | %s' % {k: c5[k] for k in ('live', 'note')})
        if not c5['live']: bad += 1; print('  FAULT: the coarse shape does not follow a slider that is being moved')
        inner(page, SETC % ('-0.123', '0.745')); time.sleep(0.5)
        t1 = time.time(); inner(page, "d.getElementById('cgo').click(); return 1"); time.sleep(2); c2 = cust()
        made = page.wait(HAS, timeout=300); took = time.time() - t1; time.sleep(4); c3 = cust(); sig = inner(page, SIG); st = state(page)
        print('  c = -0.123 + 0.745i, Work out | while it works: %s | worked out: %s after %.0f s | %s | the tool: %s' % (c2['note'], made, took, c3, {k: st['s'].get(k) for k in ('fractal', 'cust', 'jobs', 'kept')}))
        page.shot(os.path.join(OUT, 't19_%d_b02_custom.png' % W))
        if (not made or not c3['has'] or c3['rest'] or c3['live'] or 'Worked out for c = ' not in (c3['note'] or '') or len(set(sig.split('|')[2].split(','))) < 2
                or st['s'].get('fractal') != '4' or not (st['s'].get('cust') or {}).get('go')):
            bad += 1; print('  FAULT: the slide was not worked out for the c that was set')
        if not c2['note'].startswith('Working it out:'): bad += 1; print('  FAULT: the row does not say that the slide is being worked out')
        # Next: slide 3 opens on the same c and asks for it by itself
        page.wait("window.__ltslides.state().pool['3'] === 'waiting'", timeout=40)
        t1 = time.time(); page.js("document.getElementById('bsf').click(); return 1"); shown(page)
        made = page.wait(HAS, timeout=300); took = time.time() - t1; time.sleep(3); c4 = cust(); st = state(page)
        print('  Next | %s | worked out: %s after %.0f s | %s' % (st['n'], made, took, c4))
        page.shot(os.path.join(OUT, 't19_%d_b03_custom.png' % W))
        if st['s']['cur'] != 3 or not made or c4['pressed'] != 'Custom' or not c4['has']: bad += 1; print('  FAULT: the next slide did not ask for the same c by itself')
        # Back: slide 2 has its shapes still, or has them from the tool at once
        t1 = time.time(); page.js("document.getElementById('bsk').click(); return 1"); shown(page); made = page.wait(HAS, timeout=20); took = time.time() - t1
        print('  Back | worked out: %s after %.1f s | the tool keeps %s' % (made, took, state(page)['s'].get('kept')))
        if not made: bad += 1; print('  FAULT: a slide that was worked out before does not have its shapes at once')
        # as it was: the Rabbit
        inner(page, "d.querySelector('#fractals button[data-k=\"1\"]').click(); return 1"); time.sleep(2)
        if state(page)['s']['fractal'] != '1': bad += 1; print('  FAULT: the tool did not go back to the Rabbit')
    print('problems:', page.problems)
    if page.problems: bad += 1
srv.shutdown()
print('faults: %d; took %.0f s' % (bad, time.time() - t0))
