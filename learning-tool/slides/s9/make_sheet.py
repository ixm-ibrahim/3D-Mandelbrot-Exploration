# -*- coding: utf-8 -*-
"""make_sheet.py [frames folder] [--out folder] [--cell 620] [--only k] : the still sheets <NAME>-sheet-basilica.png,
<NAME>-sheet-rabbit.png, <NAME>-sheet-twisted.png (NAME from slide_common.py).

One sheet for each fractal: the heading and the fractal's name on top; twelve rows, one for each option, and three
columns, the three views of its shape; over each column the word of its view's button; over each row the option's
number and the first part of its line (the option's name), bold, on as many lines as it needs.

The frames folder is frames\\ beside this file unless another is given (see slide_common.py for where the set of a
fractal is looked for and where the results go). --cell is the width of one picture on the sheet in points of the
picture (620: with it the sheet is about 2030 wide). --only 0, 1 or 3 makes one fractal's sheet.

The three pictures of a row are cut to the height they need together (the same cut for all three), with a margin.
Nothing of a picture is cut away: a cut is taken only from where the frames are white.
"""
import os, sys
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


def row_name(i, line):
    """a row's name: the option's number and the first part of its line"""
    return '%d. %s' % (i + 1, S.first_part(line))


def compose(frames_dir, k, name, cw=620):
    """-> (the sheet of fractal k, what was put where). The second is for those who check: 'texts' lists every piece
    of text as (what it is, the text, x, y, size of the font)."""
    T = S.load_set(frames_dir, k); nv = len(S.VIEWS); u = cw / 480.0
    # The sheet is shown much smaller than it is (a thread is 360 to 700 points wide), so the text is large.
    col_px = int(round(30 * u)); name_px = int(round(34 * u)); f_row = S.font(name_px, True)
    m = round(40 * u); gap = round(26 * u); row_gap = round(34 * u)
    rule = (214, 214, 210); rule_w = max(1, round(1.5 * u))
    xs = [m + j * (cw + gap) for j in range(nv)]
    Wt = m + nv * cw + (nv - 1) * gap + m; wide = Wt - 2 * m
    lh_name = round(name_px * 1.30)
    rows = []
    for i in range(len(S.OPTIONS)):
        cells, ch = cut_together([S.open_frame(T['paths'][S.frame_index(i, v)]) for v in range(nv)], cw)
        text = row_name(i, T['lines'][i]); rows.append((text, S.wrap_rich([(text, f_row)], wide), cells, ch))
    head_px = fit_size([S.HEADING], True, 72 * u, wide)
    lh_head = round(head_px * 1.27); lh_big = round(name_px * 1.36); lh_col = round(col_px * 1.34)
    y_head = m - round(head_px * 0.18); y_name = y_head + lh_head + round(6 * u)
    y_cols = y_name + lh_big + round(30 * u); y = y_cols + lh_col + round(18 * u)
    Ht = y + sum(len(r[1]) * lh_name + round(6 * u) + r[3] for r in rows) + row_gap * (len(rows) - 1) + m
    sheet = Image.new('RGB', (Wt, Ht), S.PAPER); dr = ImageDraw.Draw(sheet); texts = []

    def put(what, text, x, y, px, bold):
        dr.text((x, y), text, fill=S.INK, font=S.font(px, bold)); texts.append((what, text, x, y, px))

    put('heading', S.HEADING, m, y_head, head_px, True)
    put('fractal', name, m, y_name, name_px, False)
    for j in range(nv): put('column %d' % j, S.VIEW_BUTTON[j], xs[j], y_cols, col_px, True)
    places = []
    for i, (text, lines, cells, ch) in enumerate(rows):
        if i > 0: dr.line([(m, y - row_gap // 2), (Wt - m, y - row_gap // 2)], fill=rule, width=rule_w)
        S.draw_rich(dr, lines, m, y, lh_name); texts.append(('row %d' % i, text, m, y, name_px)); y += len(lines) * lh_name + round(6 * u)
        for j, c in enumerate(cells): sheet.paste(c, (xs[j], y)); places.append((i, j, xs[j], y, cw, ch))
        y += ch + row_gap
    info = {'size': (Wt, Ht), 'texts': texts, 'pictures': places, 'head_px': head_px, 'col_px': col_px, 'name_px': name_px,
            'rows': [(r[0], len(r[1]), r[3]) for r in rows]}
    return sheet, info


def main(argv):
    frames_dir, out_dir, flags, opts = S.parse_args(argv, valued=('--out', '--cell', '--only'), known=())
    only = int(opts['--only']) if '--only' in opts else None
    for k, name, word in S.FRACTALS:
        if only is not None and k != only: continue
        sheet, info = compose(frames_dir, k, name, int(opts.get('--cell', 620))); Wt, Ht = info['size']
        fn = '%s-sheet-%s.png' % (S.NAME, word); path = os.path.join(out_dir, fn); sheet.save(path, optimize=True)
        print('%s  %d x %d  %.2f MB  rows %s high; the names of %d rows take two lines' % (fn, Wt, Ht, S.mb(path), ', '.join(str(r[2]) for r in info['rows']), sum(1 for r in info['rows'] if r[1] > 1)), flush=True)
        print("  text: heading %d high, the columns' words %d, the fractal's name and the rows' names %d; shown 700 wide the rows' names are %.0f high, shown 360 wide %.0f" % (
            info['head_px'], info['col_px'], info['name_px'], info['name_px'] * 700.0 / Wt, info['name_px'] * 360.0 / Wt), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
