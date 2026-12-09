# -*- coding: utf-8 -*-
"""standin_frames.py [--size 960x620] : made-up frames to try the makers on while the real frames are not there.

Writes standin\\<k>\\f_000.png ... and standin\\timeline_<k>.json beside this file (k = 0, 1, 3), in the form the real
frames and timelines have: four parts, part 0 one frame, the others 22, 30 and 34 frames. Every frame says in large
letters that it is a stand-in, which fractal, which frame and which part; a disc moves over a plate so that
neighbouring frames differ as real ones do. Nothing here is shown to a reader.

    python standin_frames.py
    python make_page.py standin      (and make_gif.py, make_sheet.py, try_page.py: the results go into standin\\)
"""
import os, sys, json, math
from PIL import Image, ImageDraw
import slide_common as S

HERE = os.path.dirname(os.path.abspath(__file__))
COUNTS = (1, 22, 30, 34)
COLOURS = {0: (29, 148, 110), 1: (200, 120, 40), 3: (90, 110, 200)}
PLATE = (190, 186, 174)


def frame(k, i, n, t, size):
    """frame i of fractal k: part n, t from 0 to 1 through the part"""
    W, H = size; s = 2; im = Image.new('RGB', (W * s, H * s), S.PAPER); dr = ImageDraw.Draw(im)
    cx, cy = W * s // 2, int(H * s * 0.56); rx, ry = int(W * s * 0.40), int(H * s * 0.27)
    dr.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=PLATE)
    e = 0.5 - 0.5 * math.cos(math.pi * t); a = math.pi * (0.15 + 0.5 * n + 0.5 * e)
    x = cx + 0.62 * rx * math.cos(a); y = cy - 0.62 * ry * math.sin(a); r = int((26 + 14 * n + 18 * e) * s)
    dr.ellipse([x - r, y - r, x + r, y + r], fill=COLOURS[k], outline=S.INK, width=2 * s)
    dr.text((30 * s, 22 * s), 'STAND-IN  %s  fractal %d  frame %d  part %d' % (S.NAME, k, i, n), fill=S.INK, font=S.font(26 * s, True))
    dr.text((cx - 60 * s, cy - 40 * s), '%d' % i, fill=(255, 255, 255), font=S.font(80 * s, True))
    return im.resize((W, H), Image.LANCZOS)


def main(argv):
    size = (960, 620)
    if '--size' in argv: size = tuple(int(v) for v in argv[argv.index('--size') + 1].lower().split('x'))
    out = os.path.join(HERE, 'standin')
    for k, name, word in S.FRACTALS:
        d = os.path.join(out, str(k)); os.makedirs(d, exist_ok=True)
        names = []; stages = []; i = 0
        for n, c in zip(S.STAGES, COUNTS):
            stages.append({'n': n, 'first': i, 'last': i + c - 1})
            for j in range(c):
                nm = 'f_%03d.png' % i; frame(k, i, n, (j + 1.0) / c, size).save(os.path.join(d, nm)); names.append(nm); i += 1
        T = {'size': list(size), 'fps': 12, 'frames': names, 'stages': stages, 'hold_ms': {str(n): S.HOLD_MS[n] for n in S.STAGES}}
        with open(os.path.join(out, 'timeline_%d.json' % k), 'w', encoding='utf-8') as fh: json.dump(T, fh)
        print('stand-in frames of fractal %d: %d of %d x %d in %s' % (k, i, size[0], size[1], d), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
