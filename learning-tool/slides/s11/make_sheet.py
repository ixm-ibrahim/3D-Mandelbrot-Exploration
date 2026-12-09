# -*- coding: utf-8 -*-
"""make_sheet.py [frames folder] [--out folder] [--cell 480] : the still sheet <NAME>-sheet.png (NAME from slide_common.py).

The heading and the line under it on top; three rows (Basilica, Rabbit, Twisted) and six columns (the last frame of
step 0 and of each of the five steps); the fractal's name at the left of each row.

Each picture's line stands above it, its beginning bold. The lines of the steps 0, 1, 2, 3 and 5 are the same for the
three fractals: each stands once, over its column. Step 4's line is the fractal's own: the first row's stands over
the column with the others, the second and the third row's stand straight above their own picture, between the rows.

The frames folder is frames\\ beside this file unless another is given (see slide_common.py for where the timeline is
looked for and where the result goes). --cell is the width of one picture on the sheet in points of the picture
(480: half a frame).

The six pictures of a row are cut to the height they need together (the same cut for all six, so they stay in
register), with a margin. Nothing of a picture is cut away: a cut is taken only from where the frames are white.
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
    (what it is, the text, x, y, size of the font, the width it was broken to or None, the line height)."""
    rows = []
    for k, name, word in S.FRACTALS:
        T = S.load_timeline(frames_dir, k); last = {s['n']: S.open_frame(T['paths'][s['last']]) for s in T['stages']}
        cells, ch = cut_together([last[n] for n in S.STAGES], cw)
        rows.append((name, cells, ch, T['lines']))
    u = cw / 480.0
    # The sheet is shown much smaller than it is (a thread is 360 to 700 points wide), so the text is large: a
    # picture's line is broken to the width of the picture and takes the rows it needs.
    col_px = int(round(30 * u)); f_bold = S.font(col_px, True); f_plain = S.font(col_px)
    name_px = int(round(36 * u)); f_row = S.font(name_px, True); f_under = S.font(name_px)
    m = round(40 * u); gap = round(26 * u); row_gap = round(30 * u)
    rule = (214, 214, 210); rule_w = max(1, round(1.5 * u))
    name_w = int(max(f_row.getlength(r[0]) for r in rows)) + round(34 * u)
    x0 = m + name_w; xs = {n: x0 + j * (cw + gap) for j, n in enumerate(S.STAGES)}
    Wt = x0 + len(S.STAGES) * cw + (len(S.STAGES) - 1) * gap + m; wide = Wt - 2 * m
    head_px = fit_size([S.HEADING], True, 72 * u, wide); f_head = S.font(head_px, True)
    under = [S.UNDER]
    if len(S.wrap_rich([(S.UNDER, f_under)], wide)) > 1:    # too long for one row: each of its sentences begins a row of its own
        under = re.split(r'(?<=[.!?]) +', S.UNDER)
    under_rows = sum(len(S.wrap_rich([(t, f_under)], wide)) for t in under)

    def broken(text): return S.wrap_rich([(S.line_parts(text)[0], f_bold), (S.line_parts(text)[1], f_plain)], cw)
    lh_head = round(head_px * 1.27); lh_under = round(name_px * 1.36); lh_col = round(col_px * 1.34)
    col_lines = {n: broken(rows[0][3][n]) for n in S.STAGES}                    # over the columns: the first row's lines
    own = [{n: broken(r[3][n]) for n in S.BY_FRACTAL} for r in rows]            # the lines that are a fractal's own
    for n in S.STAGES:
        if n not in S.BY_FRACTAL and any(r[3][n] != rows[0][3][n] for r in rows): raise SystemExit('the line of step %d differs from fractal to fractal, which is not provided for' % n)
    col_h = max(len(v) for v in col_lines.values()) * lh_col + round(16 * u)
    band = [0] + [max(len(own[i][n]) for n in S.BY_FRACTAL) * lh_col + round(16 * u) for i in range(1, len(rows))]     # above the rows after the first
    y_head = m - round(head_px * 0.18); y_under = y_head + lh_head + round(6 * u)
    y_cols = y_under + under_rows * lh_under + round(34 * u); y = y_cols + col_h
    Ht = y + sum(r[2] for r in rows) + sum(band) + row_gap * (len(rows) - 1) + m
    sheet = Image.new('RGB', (Wt, Ht), S.PAPER); dr = ImageDraw.Draw(sheet); texts = []

    def put(what, text, x, y, px, bold, width=None, lh=0):
        """one piece of text: on one row at (x, y), or broken to the width from (x, y) down; gives the rows it took"""
        f = S.font(px, bold); texts.append((what, text, x, y, px, width, lh))
        if width is None: dr.text((x, y), text, fill=S.INK, font=f); return 1
        lines = S.wrap_rich([(text, f)], width); S.draw_rich(dr, lines, x, y, lh); return len(lines)

    put('heading', S.HEADING, m, y_head, head_px, True)
    yy = y_under
    for j, t in enumerate(under): yy += lh_under * put('under %d' % j, t, m, yy, name_px, False, wide, lh_under)
    for n in S.STAGES:
        # every line ends on the same height, just above the pictures: a short line is not left hanging far above its picture
        y_line = y_cols + (max(len(v) for v in col_lines.values()) - len(col_lines[n])) * lh_col
        S.draw_rich(dr, col_lines[n], xs[n], y_line, lh_col); texts.append(('column %d' % n, rows[0][3][n], xs[n], y_line, col_px, cw, lh_col))
    places = []
    for i, (name, cells, ch, lines) in enumerate(rows):
        if i > 0:
            dr.line([(m, y - row_gap // 2), (Wt - m, y - row_gap // 2)], fill=rule, width=rule_w)
            for n in S.BY_FRACTAL:
                y_line = y + band[i] - round(16 * u) - len(own[i][n]) * lh_col
                S.draw_rich(dr, own[i][n], xs[n], y_line, lh_col); texts.append(('row %d, step %d' % (i, n), lines[n], xs[n], y_line, col_px, cw, lh_col))
            y += band[i]
        for n, c in zip(S.STAGES, cells): sheet.paste(c, (xs[n], y)); places.append((name, n, xs[n], y, cw, ch))
        box = f_row.getbbox(name); put('row %d' % i, name, m, y + (ch - (box[3] + box[1])) / 2.0, name_px, True)
        y += ch + row_gap
    info = {'size': (Wt, Ht), 'texts': texts, 'pictures': places, 'head_px': head_px, 'col_px': col_px, 'name_px': name_px,
            'col_rows': {n: len(v) for n, v in col_lines.items()}, 'rows': [(r[0], r[2]) for r in rows], 'bands': band}
    return sheet, info


def main(argv):
    frames_dir, out_dir, flags, opts = S.parse_args(argv, valued=('--out', '--cell'), known=())
    sheet, info = compose(frames_dir, int(opts.get('--cell', 480))); Wt, Ht = info['size']
    name = S.NAME + '-sheet.png'; path = os.path.join(out_dir, name); sheet.save(path, optimize=True)
    print('%s  %d x %d  %.2f MB  rows %s' % (name, Wt, Ht, S.mb(path), ', '.join('%s %d high' % r for r in info['rows'])), flush=True)
    print("  text: heading %d high, the pictures' lines %d (%s rows over the columns), the names and the line under the heading %d; shown 700 wide the pictures' lines are %.0f high, shown 360 wide %.0f" % (
        info['head_px'], info['col_px'], ', '.join(str(info['col_rows'][n]) for n in S.STAGES), info['name_px'], info['col_px'] * 700.0 / Wt, info['col_px'] * 360.0 / Wt), flush=True)
    print("  step 4's line is the fractal's own: the first row's over the column, the others above their own picture (%s points of room above the rows)" % ', '.join(str(b) for b in info['bands'][1:]), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
