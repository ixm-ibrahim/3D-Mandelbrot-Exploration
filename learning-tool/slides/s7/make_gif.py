# -*- coding: utf-8 -*-
"""make_gif.py [frames folder] [--out folder] [--only k] [--dither ordered|none] [--colours n] [--no-name]
   : <NAME>-basilica.gif, <NAME>-rabbit.gif, <NAME>-twisted.gif (NAME from slide_common.py)

One animated picture per fractal: the heading in a strip on top, the frames 640 wide (as high as their own shape
asks: the size is the timeline's), and in a strip below the list's word with the entry that plays and, under it,
the line of the step that plays. One whole play as on the page (slide_common.schedule): the steps 0 to 5 with the
list's first entry, then the steps 2 to 5 of each next entry; every frame for one beat of the timeline's fps, a
frame in which a hop comes in for the timeline's slow stay, the last frame of a step for its hold. Then the picture
begins anew, for ever.
The frames folder is frames\\ beside this file unless another is given (slide_common.py says where the timeline is
looked for and where the results go). --only 0, 1 or 3 makes one fractal. The stays are the timeline's own, as on
the page. --colours n: n colours found over the coloured points instead of 211 (a smaller file).
The strips of the three fractals are equally high: the letters' size and the rows are found over the lines of all
three.

The fractal's name is written small into a corner of the picture (--no-name leaves it out): into a corner that is
white ground in every frame if there is one. If the drawing comes into every corner at some time, the corner it
covers least is taken and the name stands on a small white plate, the same in every frame.

How the colours are reduced (a GIF has 256)
  - One table of colours for the whole run of a fractal, so a skin keeps its colour from frame to frame.
  - 16 of them are the steps from white to the text's ink; one stands for "as the frame before"; the others are
    found from the fractal's own frames: 211 by sorting a sample of all coloured points into groups (k-means), 24 more
    from the points those 211 fit worst (the thin blended rims of the bulbs). The sample takes other points from
    one frame than from the next, so it depends on the sequence the frames are handed over in. That sequence is a
    fixed one of its own (table_run: the first steps, then each pick's frames, the picks in TABLE_SEQ by their
    keys), not the play's: the table, and with it every point of every frame, stays the same when the list's order
    changes.
  - Every point takes the nearest colour of the table, found exactly. Before that a fixed fine pattern of plus and
    minus (the same in every frame, at most half a step of the table up or down) is added inside the picture: where
    a shade lies between two colours of the table the two are mixed point by point, and no stripes of equal colour
    form. --dither none leaves the pattern out.
  - A frame stores only the points that differ from the frame before.
The file is written block by block here (the compressed points of each frame come from PIL) and is then opened again
and compared, frame by frame and point by point, with what was meant.
"""
import os, sys, io, struct, time
import numpy as np
from PIL import Image, ImageDraw
from scipy.spatial import cKDTree
from scipy.cluster.vq import kmeans2
import slide_common as S

PIC_W = 640              # the width of the animated picture; the height follows from the frames' shape
MARGIN = 18
AIM_MB = 6.0
N_RAMP = 16             # white ... ink, for the text
N_MAIN = 211            # colours found over all coloured points
N_RIM = 24              # colours found over the points the others fit worst
T_INDEX = 255           # "as the frame before"
BAYER8 = np.array([[0, 32, 8, 40, 2, 34, 10, 42], [48, 16, 56, 24, 50, 18, 58, 26], [12, 44, 4, 36, 14, 46, 6, 38], [60, 28, 52, 20, 62, 30, 54, 22],
                   [3, 35, 11, 43, 1, 33, 9, 41], [51, 19, 59, 27, 49, 17, 57, 25], [15, 47, 7, 39, 13, 45, 5, 37], [63, 31, 55, 23, 61, 29, 53, 21]], np.float32)


def pic_size(size):
    """the picture inside the animated picture for frames of the given size: PIC_W wide, the height in proportion"""
    return (PIC_W, int(round(PIC_W * size[1] / float(size[0]))))


def ramp():
    a = np.array(S.PAPER, np.float32); b = np.array(S.INK, np.float32)
    return np.array([np.rint(a + (b - a) * i / (N_RAMP - 1.0)) for i in range(N_RAMP)], np.uint8)


def find_colours(pics, seed=7, N_MAIN=N_MAIN):
    """the table's colours for the pictures themselves: N_MAIN over all coloured points, N_RIM over the worst fitted"""
    rng = np.random.RandomState(seed)
    px = np.concatenate([p.reshape(-1, 3)[i % 3::3] for i, p in enumerate(pics)])
    px = px[px.min(axis=1) < 250]                                            # white ground is in the ramp already
    if px.shape[0] == 0: return np.zeros((0, 3), np.uint8)
    if px.shape[0] > 500000: px = px[rng.choice(px.shape[0], 500000, replace=False)]
    side = int(np.ceil(np.sqrt(px.shape[0]))); pad = np.concatenate([px, px[:side * side - px.shape[0]]])
    start = Image.fromarray(pad.reshape(side, side, 3), 'RGB').quantize(N_MAIN, method=Image.Quantize.MEDIANCUT).getpalette()
    start = np.unique(np.array(start[:3 * N_MAIN], np.float32).reshape(-1, 3), axis=0)
    data = px.astype(np.float32)
    main, lab = kmeans2(data, start, iter=8, minit='matrix', seed=rng)
    main = main[np.unique(lab)]
    d, _ = cKDTree(main).query(data)
    worst = data[d >= np.percentile(d, 97.0)]
    if worst.shape[0] > N_RIM:
        rim, lab2 = kmeans2(worst, N_RIM, iter=12, minit='++', seed=rng); rim = rim[np.unique(lab2)]
    else: rim = worst
    return np.unique(np.clip(np.rint(np.concatenate([main, rim])), 0, 255).astype(np.uint8), axis=0)


TABLE_SEQ = ('top', 'peak', 'far', 'side', 'near')      # the sequence (by key) in which the picks' frames go into the search for the table's colours


def table_run(T, pics):
    """the frames in the sequence in which the table's colours are looked for: the steps that are the same for every
    entry, then each pick's frames, the picks in TABLE_SEQ (found by their keys, whatever the list's order is)"""
    keys = [q['key'] for q in T['picks']]
    if sorted(keys) != sorted(TABLE_SEQ): raise SystemExit('the timeline\'s picks %s are not the picks of TABLE_SEQ %s' % (keys, list(TABLE_SEQ)))
    out = [pics[i] for s in T['stages'] for i in range(s['first'], s['last'] + 1)]
    for key in TABLE_SEQ:
        st = T['picks'][keys.index(key)]['stages']
        out += [pics[i] for i in range(st[0]['first'], st[-1]['last'] + 1)]
    if len(out) != len(pics): raise SystemExit('the frames for the table are %d, the play has %d' % (len(out), len(pics)))
    return out


def make_table(pics, n_main=N_MAIN):
    cols = np.concatenate([ramp(), find_colours(pics, N_MAIN=n_main)])
    used = cols.shape[0]
    if used > T_INDEX: raise SystemExit('too many colours: %d' % used)
    table = np.full((256, 3), 255, np.uint8); table[:used] = cols
    return table, used


class Mapper:
    """every point to the nearest colour of the table (exact); inside the picture a fixed pattern is added first"""
    def __init__(self, table, used, dither):
        self.table = table; self.used = used; self.tree = cKDTree(table[:used].astype(np.float32)); self.text_tree = cKDTree(table[:N_RAMP].astype(np.float32))
        pic = table[N_RAMP:used].astype(np.float32)
        if pic.shape[0] > 1:
            d, _ = cKDTree(pic).query(pic, k=2); self.step = float(np.median(d[:, 1]))
        else: self.step = 0.0
        self.amp = self.step / np.sqrt(3.0) if dither == 'ordered' else 0.0     # the pattern runs from -amp/2 to +amp/2 on each of r, g, b
        self.pattern = None

    def nearest(self, rgb):
        """rgb float [n, 3] -> index [n] of the nearest colour of the table"""
        return self.tree.query(rgb.astype(np.float32))[1].astype(np.uint8)

    def plain(self, im):
        """a strip of text: every point to the nearest of the steps from white to ink"""
        a = np.asarray(im.convert('RGB')); h, w = a.shape[:2]
        u, inv = np.unique(a.reshape(-1, 3), axis=0, return_inverse=True)
        return self.text_tree.query(u.astype(np.float32))[1].astype(np.uint8)[inv.reshape(-1)].reshape(h, w)

    def picture(self, a):
        h, w = a.shape[:2]
        if self.amp <= 0:
            u, inv = np.unique(a.reshape(-1, 3), axis=0, return_inverse=True)
            return self.nearest(u)[inv.reshape(-1)].reshape(h, w)
        if self.pattern is None or self.pattern.shape != (h, w):
            t = (BAYER8 + 0.5) / 64.0 - 0.5; self.pattern = np.tile(t, (h // 8 + 1, w // 8 + 1))[:h, :w] * self.amp
        f = a.astype(np.float32); ground = a.min(axis=2) >= 250                   # white ground stays white
        f = f + self.pattern[:, :, None]
        idx = self.nearest(f.reshape(-1, 3)).reshape(h, w); idx[ground] = 0
        return idx


def lzw_of(idx, table_bytes):
    """the compressed points of one frame (the block a GIF stores), made by PIL"""
    h, w = idx.shape; im = Image.frombytes('P', (w, h), np.ascontiguousarray(idx).tobytes()); im.putpalette(table_bytes)
    buf = io.BytesIO(); im.save(buf, 'GIF', optimize=False, interlace=False); b = buf.getvalue()
    if b[:3] != b'GIF': raise SystemExit('PIL gave no GIF')
    p = 13
    if b[10] & 0x80: p += 3 * (2 << (b[10] & 7))
    while True:
        c = b[p]
        if c == 0x21:
            p += 2
            while b[p]: p += 1 + b[p]
            p += 1
        elif c == 0x2C:
            x, y, ww, hh, fl = struct.unpack('<HHHHB', b[p + 1:p + 10]); p += 10
            if (ww, hh) != (w, h) or fl & 0x40: raise SystemExit('PIL wrote the frame in another way than expected')
            if fl & 0x80: p += 3 * (2 << (fl & 7))
            start = p
            if b[p] != 8: raise SystemExit('PIL wrote the points with %d bits, 8 expected' % b[p])
            p += 1
            while b[p]: p += 1 + b[p]
            return b[start:p + 1]
        else: raise SystemExit('unexpected block in what PIL wrote')


def write_gif(path, frames_idx, delays_cs, table):
    """frames_idx: whole frames as indices [h, w]; each stored as what differs from the one before. Gives the frames written (whole, delay)."""
    h, w = frames_idx[0].shape; tb = table.tobytes(); out = bytearray(b'GIF89a')
    out += struct.pack('<HHBBB', w, h, 0xF7, 0, 0) + tb
    out += b'\x21\xFF\x0BNETSCAPE2.0\x03\x01\x00\x00\x00'                       # loops for ever
    blocks = []; prev = None
    for idx, d in zip(frames_idx, delays_cs):
        if prev is None: blocks.append([0, 0, idx, False, d])
        else:
            ch = idx != prev
            if not ch.any(): blocks[-1][4] += d; continue                        # the same as the frame before: that one stays longer
            ys = np.nonzero(ch.any(axis=1))[0]; xs = np.nonzero(ch.any(axis=0))[0]; y0, y1, x0, x1 = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1
            sub = np.where(ch[y0:y1, x0:x1], idx[y0:y1, x0:x1], T_INDEX).astype(np.uint8)
            blocks.append([int(x0), int(y0), sub, True, d])
        prev = idx
    for x0, y0, sub, see_through, d in blocks:
        out += b'\x21\xF9\x04' + bytes([(1 << 2) | (1 if see_through else 0)]) + struct.pack('<H', min(int(d), 65535)) + bytes([T_INDEX if see_through else 0]) + b'\x00'
        out += b'\x2C' + struct.pack('<HHHHB', x0, y0, sub.shape[1], sub.shape[0], 0) + lzw_of(sub, tb)
    out += b'\x3B'
    with open(path, 'wb') as fh: fh.write(out)
    return [b[4] for b in blocks]


def verify(path, frames_idx, delays_cs, written_delays, table):
    """opens the file again: every stored frame must be, point for point, the frame that was meant"""
    im = Image.open(path); n = getattr(im, 'n_frames', 1)
    if n != len(written_delays): return 'the file holds %d frames, %d were written' % (n, len(written_delays))
    if im.info.get('loop') != 0: return 'the file does not say "loop for ever"'
    want = []; prev = None
    for idx in frames_idx:                                                         # the frames that were stored (repeats were joined)
        if prev is None or (idx != prev).any(): want.append(idx)
        prev = idx
    for i in range(n):
        im.seek(i); got = np.asarray(im.convert('RGB'))
        if not np.array_equal(got, table[want[i]]): return 'frame %d of the file differs from what was meant in %d points' % (i, int((got != table[want[i]]).any(axis=2).sum()))
        if int(im.info.get('duration', 0)) != written_delays[i] * 10: return 'frame %d stays %s ms, meant %d' % (i, im.info.get('duration'), written_delays[i] * 10)
    if sum(written_delays) != sum(delays_cs): return 'the run lasts %d hundredths, meant %d' % (sum(written_delays), sum(delays_cs))
    return None


def fit_font(parts_of, sizes, width, max_lines):
    """the largest size at which every text breaks into at most max_lines lines; parts_of(size) -> list of lists of (text, font)"""
    for px in sizes:
        wrapped = [S.wrap_rich(p, width) for p in parts_of(px)]
        if max(len(wl) for wl in wrapped) <= max_lines: return px, wrapped
    return sizes[-1], wrapped


def fit_rows(parts_of, sizes, width, rows):
    """fit_font with the fewest rows of `rows` at which one of the sizes fits (the last of `rows` if none does)"""
    for r in rows:
        px, wrapped = fit_font(parts_of, sizes, width, r)
        if max(len(wl) for wl in wrapped) <= r: break
    return px, wrapped


def strips(T):
    """the (step, entry number) of every strip under the picture that one whole play of the timeline T shows"""
    out = []
    for i, n, p, ms in S.schedule(T):
        if (n, p) not in out: out.append((n, p))
    return out


def layout(T, TL):
    """the strip on top (the heading, on one row if it fits at a readable size, else on two) and one strip for each
    step and entry of the play for below the picture: the list's word with the entry (the word bold), under it the
    step's line (its beginning bold). All strips are as high as the longest line of the three fractals TL needs."""
    width = PIC_W - 2 * MARGIN
    head_px, head = fit_rows(lambda px: [[(S.HEADING, S.font(px, True))]], range(26, 18, -1), width, (1, 2))
    def parts(Tx, px): return [[(S.line_parts(Tx['lines'][n][p])[0], S.font(px, True)), (S.line_parts(Tx['lines'][n][p])[1], S.font(px))] for n, p in strips(Tx)]
    line_px, every = fit_rows(lambda px: [q for Tx in TL for q in parts(Tx, px)], range(22, 16, -1), width, (2, 3, 4, 5))
    rows = max(len(wl) for wl in every); lines = [S.wrap_rich(q, width) for q in parts(T, line_px)]
    lh_head = int(round(head_px * 1.27)); top_h = int(round(head_px * 0.68)) + len(head[0]) * lh_head
    lh = int(round(line_px * 1.36)); bot_h = (rows + 1) * lh + int(round(line_px * 1.1))
    top = Image.new('RGB', (PIC_W, top_h), S.PAPER); S.draw_rich(ImageDraw.Draw(top), head[0], MARGIN, int(round(head_px * 0.40)), lh_head)
    bottoms = {}
    for j, (n, p) in enumerate(strips(T)):
        b = Image.new('RGB', (PIC_W, bot_h), S.PAPER); dr = ImageDraw.Draw(b)
        entry = S.wrap_rich([(S.LIST_WORD, S.font(line_px, True)), (S.ENTRIES[p], S.font(line_px))], width)
        if len(entry) != 1: raise SystemExit('the list\'s word with the entry %r does not fit on one row' % S.ENTRIES[p])
        S.draw_rich(dr, entry, MARGIN, int(round(line_px * 0.18)), lh)
        S.draw_rich(dr, lines[j], MARGIN, int(round(line_px * 0.18)) + lh + int(round(line_px * 0.2)), lh); bottoms[(n, p)] = b
    return {'top': top, 'bottoms': bottoms, 'head_px': head_px, 'head_rows': len(head[0]), 'line_px': line_px, 'rows': rows}


def name_place(pics, name, px=19):
    """where the fractal's name goes: (x, y, font, plate). A corner of the picture that is white ground in every frame
    is taken as it is (plate None). If there is none, the corner the drawing covers least over the whole run is taken,
    with the box of a white plate that is drawn under the name in every frame."""
    f = S.font(px); box = f.getbbox(name); w = box[2] + 4; h = box[3] + 6; H, W = pics[0].shape[:2]
    covered = np.zeros((H, W), np.int64)
    for p in pics: covered += p.min(axis=2) < 250
    best = None
    for x, y in ((MARGIN, 6), (W - MARGIN - w, 6), (MARGIN, H - h - 6), (W - MARGIN - w, H - h - 6)):
        c = covered[max(0, y - 6):y + h + 6, max(0, x - 10):x + w + 10]
        if not c.any(): return (x, y, f, None)
        if best is None or int(c.sum()) < best[0]: best = (int(c.sum()), x, y)
    x, y = best[1], best[2]
    return (x, y, f, (x - 9, y - 2, x + w + 5, y + h + 1))


def build(frames_dir, out_dir, k, name, word, dither='ordered', with_name=True, quiet=False, colours=None):
    t0 = time.time(); TL = [S.load_timeline(frames_dir, kk) for kk, _, _ in S.FRACTALS]; T = [Tx for Tx in TL if Tx['k'] == k][0]; L = layout(T, TL)
    pic = pic_size(T['size']); pics = [np.asarray(S.open_frame(p, pic)) for p in T['paths']]
    place = name_place(pics, name) if with_name else None
    if place is not None:
        ink = tuple(int(round(S.PAPER[i] + (S.INK[i] - S.PAPER[i]) * 0.70)) for i in range(3)); drawn = []
        for p in pics:
            im = Image.fromarray(p); dr = ImageDraw.Draw(im)
            if place[3] is not None: dr.rounded_rectangle(place[3], radius=7, fill=S.PAPER)
            dr.text((place[0], place[1]), name, fill=ink, font=place[2]); drawn.append(np.asarray(im))
        pics = drawn
    table, used = make_table(table_run(T, pics), colours or N_MAIN); M = Mapper(table, used, dither)
    top = M.plain(L['top']); bottoms = {key: M.plain(b) for key, b in L['bottoms'].items()}
    sched = S.schedule(T); frames = []; delays = []; owed = 0.0
    memo = {}
    for i, n, p, ms in sched:
        if i not in memo: memo[i] = M.picture(pics[i])
        frames.append(np.concatenate([top, memo[i], bottoms[(n, p)]], axis=0))
        cs = int(round((ms + owed) / 10.0)); cs = max(cs, 2); owed = ms + owed - cs * 10.0; delays.append(cs)
    path = os.path.join(out_dir, '%s-%s.gif' % (S.NAME, word))
    written = write_gif(path, frames, delays, table)
    fault = verify(path, frames, delays, written, table)
    how = 'left out' if place is None else ('in a corner' if place[3] is None else 'in a corner on a white plate (the drawing comes into every corner)')
    info = {'path': path, 'mb': S.mb(path), 'size': (frames[0].shape[1], frames[0].shape[0]), 'frames': len(written), 'colours': used, 'seconds': sum(delays) / 100.0,
            'pic': pic, 'step': M.step, 'amp': M.amp, 'head_px': L['head_px'], 'line_px': L['line_px'], 'rows': L['rows'], 'name': how, 'place': place, 'fault': fault,
            'took': time.time() - t0}
    if not quiet:
        print(S.NAME + '-%s.gif  %.2f MB  %d x %d  %d frames  %.1f s a round  %d colours  text %d and %d high  name %s  (%.0f s)' % (
            word, info['mb'], info['size'][0], info['size'][1], info['frames'], info['seconds'], used, L['head_px'], L['line_px'], how, info['took']), flush=True)
        if fault: print('  FAULT: ' + fault, flush=True)
        else: print('  opened again: every frame is point for point what was meant; loops for ever', flush=True)
        if info['mb'] > AIM_MB: print('  OVER the aim of %g MB' % AIM_MB, flush=True)
    return info


def main(argv):
    frames_dir, out_dir, flags, opts = S.parse_args(argv, valued=('--out', '--only', '--dither', '--colours'), known=('--no-name',))
    dither = opts.get('--dither', 'ordered')
    if dither not in ('ordered', 'none'): raise SystemExit('--dither is ordered or none')
    colours = int(opts['--colours']) if '--colours' in opts else None
    if colours is not None and not (8 <= colours <= N_MAIN): raise SystemExit('--colours is a number from 8 to %d' % N_MAIN)
    only = int(opts['--only']) if '--only' in opts else None; bad = 0
    for k, name, word in S.FRACTALS:
        if only is not None and k != only: continue
        info = build(frames_dir, out_dir, k, name, word, dither, '--no-name' not in flags, colours=colours)
        if info['fault']: bad = 1
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
