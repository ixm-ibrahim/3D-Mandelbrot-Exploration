# -*- coding: utf-8 -*-
"""make_sheet.py [frames folder] [--out folder] [--cell 480] : the still sheet three-wishes-sheet.png.

The heading and the line under it on top; three rows (Basilica, Rabbit, Twisted) and five columns (the last frame of
the flat fractal, of the three steps, and of the close look); over each column the first words of its line; the
fractal's name at the left of each row.

The frames folder is s1\\frames unless another is given (see slide_common.py for where the timeline is looked for
and where the result goes). --cell is the width of one picture on the sheet in points of the picture (480: half a frame).

The first four pictures of a row are one view: they are cut to the height they need together (the same cut for all
four, so they stay in register), with a margin. The close look is another view: it gets its own cut. Nothing of a
picture is cut away: a cut is taken only from where the frames are white. The row is as high as the higher of the
two; the lower stands in its middle. A wider gap and a thin frame round it set the close look apart from the steps:
it is a window on the solid, and the frame says where the window ends.
"""
import os, sys, re
import numpy as np
from PIL import Image, ImageDraw
import slide_common as S


def used_rows(im, paper=250):
    """first and last row of the picture that is not white ground"""
    a = np.asarray(im); m = (a.min(axis=2) < paper).any(axis=1); r = np.nonzero(m)[0]
    return (int(r[0]), int(r[-1])) if r.size else None


def cut_together(ims, cw):
    """the pictures cut to the rows they need together, with a margin, and brought to the width cw"""
    W0, H0 = ims[0].size
    spans = [u for u in (used_rows(im) for im in ims) if u is not None]
    top = min(u[0] for u in spans) if spans else 0; bot = max(u[1] for u in spans) if spans else H0 - 1
    pad = int(round(0.045 * H0)); top = max(0, top - pad); bot = min(H0 - 1, bot + pad)
    ch = int(round((bot - top + 1) * cw / float(W0)))
    return [im.crop((0, top, W0, bot + 1)).resize((cw, ch), Image.LANCZOS) for im in ims], ch


def fit_size(texts, bold, top, width):
    """the largest size of the font, not above top, at which none of the texts is wider than width"""
    px = int(round(top))
    while px > 8 and max(S.font(px, bold).getlength(t) for t in texts) > width: px -= 1
    return px


def compose(frames_dir, cw=480):
    """-> (the sheet, what was put where). The second is for those who check: 'texts' lists every piece of text as
    (what it is, the text, x, y, size of the font, bold or not, the width it was broken to or None, the line height)."""
    grow = [n for n in S.STAGES if n != S.CLOSE]            # the columns of one view; the close look comes last
    rows = []
    for k, name, word in S.FRACTALS:
        T = S.load_timeline(frames_dir, k); last = {s['n']: S.open_frame(T['paths'][s['last']]) for s in T['stages']}
        cells, ch = cut_together([last[n] for n in grow], cw)
        close, cc = cut_together([last[S.CLOSE]], cw)
        rows.append((name, cells, ch, close[0], cc, max(ch, cc)))
    u = cw / 480.0
    # The text is as large as the columns allow: the sheet is shown much smaller than it is (a thread is 360 to 700
    # points wide). The words over the columns take the largest size at which the longest of them still fits its
    # column; the names of the rows and the line under the heading have that size too.
    col_px = fit_size([S.STAGE_SHORT[n] for n in S.STAGES], True, 58 * u, 0.94 * cw)
    f_col = S.font(col_px, True); f_row = S.font(col_px, True); f_under = S.font(col_px)
    m = round(40 * u); gap = round(14 * u); row_gap = round(30 * u); gap_close = round(40 * u)
    rule = (214, 214, 210); rule_w = max(1, round(1.5 * u)); frame = (176, 178, 176); frame_w = max(2, round(2 * u))
    name_w = int(max(f_row.getlength(r[0]) for r in rows)) + round(34 * u)
    x0 = m + name_w; xs = {n: x0 + j * (cw + gap) for j, n in enumerate(grow)}
    xs[S.CLOSE] = x0 + len(grow) * cw + (len(grow) - 1) * gap + gap_close
    Wt = xs[S.CLOSE] + cw + frame_w + m; wide = Wt - 2 * m
    head_px = fit_size([S.HEADING], True, 88 * u, wide); f_head = S.font(head_px, True)
    under = [S.UNDER]
    if len(S.wrap_rich([(S.UNDER, f_under)], wide)) > 1:    # too long for one row: each of its sentences begins a row of its own
        under = re.split(r'(?<=[.!?]) +', S.UNDER)
    under_rows = sum(len(S.wrap_rich([(t, f_under)], wide)) for t in under)
    lh_head = round(head_px * 1.27); lh_under = round(col_px * 1.36); col_h = round(col_px * 1.56)
    head_rows = len(S.wrap_rich([(S.HEADING, f_head)], wide))
    y_head = m - round(head_px * 0.18); y_under = y_head + head_rows * lh_head + round(6 * u)
    y_cols = y_under + under_rows * lh_under + round(34 * u); y = y_cols + col_h
    Ht = y + sum(r[5] for r in rows) + row_gap * (len(rows) - 1) + frame_w + m
    sheet = Image.new('RGB', (Wt, Ht), S.PAPER); dr = ImageDraw.Draw(sheet); texts = []

    def put(what, text, x, y, px, bold, width=None, lh=0):
        """one piece of text: on one row at (x, y), or broken to the width from (x, y) down; gives the rows it took"""
        f = S.font(px, bold); texts.append((what, text, x, y, px, bold, width, lh))
        if width is None: dr.text((x, y), text, fill=S.INK, font=f); return 1
        lines = S.wrap_rich([(text, f)], width); S.draw_rich(dr, lines, x, y, lh); return len(lines)

    put('heading', S.HEADING, m, y_head, head_px, True, wide, lh_head)
    yy = y_under
    for j, t in enumerate(under): yy += lh_under * put('under %d' % j, t, m, yy, col_px, False, wide, lh_under)
    for n in S.STAGES:
        t = S.STAGE_SHORT[n]; put('column %d' % n, t, xs[n] + (cw - f_col.getlength(t)) / 2.0, y_cols, col_px, True)
    places = []
    for i, (name, cells, ch, close, cc, rh) in enumerate(rows):
        if i > 0: dr.line([(m, y - row_gap // 2), (Wt - m, y - row_gap // 2)], fill=rule, width=rule_w)
        for n, c in zip(grow, cells): sheet.paste(c, (xs[n], y + (rh - ch) // 2)); places.append((name, n, xs[n], y + (rh - ch) // 2, cw, ch))
        # the close look is a window on the solid: a thin frame round it says where the window ends
        cx, cy = xs[S.CLOSE], y + (rh - cc) // 2
        sheet.paste(close, (cx, cy)); places.append((name, S.CLOSE, cx, cy, cw, cc))
        dr.rectangle([cx - frame_w, cy - frame_w, cx + cw + frame_w - 1, cy + cc + frame_w - 1], outline=frame, width=frame_w)
        box = f_row.getbbox(name); put('row %d' % i, name, m, y + (rh - (box[3] + box[1])) / 2.0, col_px, True)
        y += rh + row_gap
    info = {'size': (Wt, Ht), 'texts': texts, 'pictures': places, 'head_px': head_px, 'col_px': col_px,
            'rows': [(r[0], r[5], r[2], r[4]) for r in rows]}
    return sheet, info


def main(argv):
    frames_dir, out_dir, flags, opts = S.parse_args(argv, valued=('--out', '--cell'), known=())
    sheet, info = compose(frames_dir, int(opts.get('--cell', 480))); Wt, Ht = info['size']
    path = os.path.join(out_dir, 'three-wishes-sheet.png'); sheet.save(path, optimize=True)
    print('three-wishes-sheet.png  %d x %d  %.2f MB  rows %s' % (Wt, Ht, S.mb(path), ', '.join('%s %d high (the steps %d, the close look %d)' % r for r in info['rows'])), flush=True)
    print('  text: heading %d high, the other text %d; shown 700 wide that is %.0f and %.0f, shown 360 wide %.0f and %.0f' % (
        info['head_px'], info['col_px'], info['head_px'] * 700.0 / Wt, info['col_px'] * 700.0 / Wt, info['head_px'] * 360.0 / Wt, info['col_px'] * 360.0 / Wt), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
