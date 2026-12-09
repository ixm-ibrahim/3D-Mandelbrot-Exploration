# -*- coding: utf-8 -*-
"""arec.py : what the slides of part A share. Their pictures are not drawn here: the frame page (frame.html, one
folder up) draws part A's ten steps live, and a slide of part A is a run of such pictures, taken with arecord.js
(node with Playwright) and shown by cslide.py's page like any slide of part C, without a 3D view.

A slide of part A is a folder beside this file (a1 ... a10) with

    slide_common.py     its fixed words as cslide.py wants them, and STEP: the step of the frame page it shows (1 to 10)
    frames.py           PARTS, and setting(k, i) -> what the frame page is set to for frame i of fractal k:
                        {'v': [the values of the step's sliders], 'slice': the slice along the flat plane shows},
                        or {'mix': (a setting, another, how far from the one to the other)}: the two pictures blended

    python cslide.py a2          the pictures are taken, unless those that are there were taken with these very
                                 settings from this very frame page; then the slide is made like any other

The shots are kept in <slide>\\rec\\<k>\\ (1360 x 760 each, on white); a frame is a shot made smaller to the frame's
width, standing in the middle of the white frame.
"""
import os, sys, json, hashlib, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from PIL import Image
import base as B

FRAME_PAGE = os.path.join(HERE, '..', 'frame.html')
RECORDER = os.path.join(HERE, 'arecord.js')
VERSION = 'arec 1'


def _flat(st):
    """the settings a frame needs shots of: one, or the two of a blend"""
    return [st['mix'][0], st['mix'][1]] if 'mix' in st else [st]


class Rec:
    """the shots of one slide: Rec(folder, step, board, setting)"""
    def __init__(self, folder, step, board, setting):
        self.folder = folder; self.step = int(step); self.board = board; self.setting = setting; self._plans = {}

    def plan(self, k):
        """-> (the different settings among the frames of fractal k, in the order they come; {setting as json: its number})"""
        if k not in self._plans:
            uniq = []; index = {}
            for i in range(self.board.n):
                for st in _flat(self.setting(k, i)):
                    s = json.dumps(st, sort_keys=True)
                    if s not in index: index[s] = len(uniq); uniq.append(st)
            self._plans[k] = (uniq, index)
        return self._plans[k]

    def _path(self, k, j): return os.path.join(self.folder, 'rec', str(k), 'r_%03d.png' % j)

    def prepare(self, k):
        """the shots of fractal k are taken, unless they are there and were taken with these settings from this frame page"""
        uniq, index = self.plan(k); out = os.path.join(self.folder, 'rec')
        with open(FRAME_PAGE, 'rb') as fh: page_sig = hashlib.sha1(fh.read()).hexdigest()
        shots = [dict(st, file='%d/r_%03d.png' % (k, j), step=self.step, k=k) for j, st in enumerate(uniq)]
        sig = json.dumps({'version': VERSION, 'page': page_sig, 'shots': shots}, sort_keys=True); sig_path = os.path.join(out, 'taken_%d.json' % k)
        if os.path.isfile(sig_path) and all(os.path.isfile(self._path(k, j)) for j in range(len(uniq))):
            with open(sig_path, encoding='utf-8') as fh:
                if fh.read() == sig: return
        os.makedirs(os.path.join(out, str(k)), exist_ok=True); plan_path = os.path.join(out, 'plan_%d.json' % k)
        with open(plan_path, 'w', encoding='utf-8', newline='\n') as fh: json.dump({'page': os.path.abspath(FRAME_PAGE), 'out': out, 'shots': shots}, fh)
        print('   %s: %d shots of step %d of the frame page' % (B.F[k]['name'], len(shots), self.step), flush=True)
        done = subprocess.run(['node', RECORDER, plan_path], cwd=HERE, capture_output=True, text=True)
        tail = (done.stdout or '').strip().splitlines()[-1:] or ['']
        if done.returncode != 0 or 'page errors: []' not in tail[0]: raise SystemExit('the shots were not taken: %s %s' % (tail[0], (done.stderr or '')[-600:]))
        with open(sig_path, 'w', encoding='utf-8', newline='\n') as fh: fh.write(sig)

    def _shot(self, k, st):
        uniq, index = self.plan(k); im = Image.open(self._path(k, index[json.dumps(st, sort_keys=True)])).convert('RGB')
        w = B.SIZE[0]; h = int(round(im.size[1] * w / float(im.size[0]))); im = im.resize((w, h), Image.LANCZOS)
        out = Image.new('RGB', B.SIZE, B.WHITE); out.paste(im, (0, (B.SIZE[1] - h) // 2))
        return out

    def draw(self, k, i):
        """frame i of fractal k, at the finished size (RGBA)"""
        st = self.setting(k, i)
        if 'mix' in st:
            a, b, t = st['mix']; im = Image.blend(self._shot(k, a), self._shot(k, b), float(t))
        else: im = self._shot(k, st)
        return im.convert('RGBA')
