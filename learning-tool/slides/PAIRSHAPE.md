# pairshape.py : two points and a reset, the 3D shape each pair gives, and twelve options drawn alike

`slide\pairshape.py` goes with `base.py`, `more.py`, `picks.py`, `pairs.py` and `pickshape.py` (read `PICKSHAPE.md`
and the head of `pairs.py` first). For each of the six pairs of `pairs.PAIRS` and each fractal (0 Basilica, 1 Rabbit,
3 Twisted) it holds the counted shape (every point in space that is kept under the pair's rule). For each of twelve
options (the whole circle, the five picks, the six pairs) it gives three finished pictures and the facts the slides'
sentences are chosen by. Nothing here knows about steps or frame numbers.

    import os, sys
    HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))     # from s8\
    import pairshape as PQ

    k = 1
    PQ.OPTIONS                         # ('circle', 'far', 'top', 'peak', 'side', 'near', 'sides', 'ends', 'sides0', 'ends0', 'cross', 'along')
    im = PQ.picture(k, 10, 'solid')    # 960 x 600, RGB; the option by its number 0..11 or by its key
    im = PQ.picture(k, 'cross', 'side')
    im = PQ.picture(k, 0, 'above')
    f = PQ.facts(k, 10)                # {'top': 0.361, 'outside': 0.0, 'gaps': 0.0, 'bare': 0.0093, 'volume': 1.339, 'bodies': [...], ...}
    im, boxes = PQ.twelve(k, 'solid')  # the twelve options as small pictures, and the twelve cells' boxes

Run `python pairshape.py` to make everything that is not kept yet: the count of the 18 pairs of pair and fractal, the
108 pictures, and into `shapes8\` the facts (`facts8.json`), the three sheets, the nine pictures of the twelve
options and the checks (`check.txt`, `check-circle.png`, `check-picks-above.png`). `--fresh` counts and draws anew,
`--redraw` draws anew and keeps the count, `--count` only counts, `--procs n` sets how many processes work (5 unless
given), `--only 0,3` draws only these fractals' pictures (no facts, no sheets, no checks).

## The twelve options

    number  key       what it is                                                     its count
    0       'circle'  the whole circle, never reset: the shape of slides 4 to 6      none needed: as high as the spot is far from the flat fractal's edge
    1..5    'far', 'top', 'peak', 'side', 'near'    the five picks of slide 7        pickshape's (PS.count)
    6..11   'sides', 'ends', 'sides0', 'ends0', 'cross', 'along'    the six pairs    here (PQ.count)

A number is an option's place in `PQ.OPTIONS` (`('circle',) + picks.PICKS + pairs.PAIRS`, the order of the lists)
and nothing else: it moves when the order of a list changes. So a number is good for showing (the cells of
`twelve` show 1 to 12) and for asking (`PQ.picture(k, 10, ...)`), never for keeping or comparing: whatever belongs
to an option (a sentence, a kept picture, a counted fact) is kept and compared under the option's key. The kept
pictures and counts in `cache\` are named by key; `shapes8\facts8.json` is keyed by number and carries the keys in
their order beside the facts (`json['options']`).

A point in space is **kept** when it never flies off under its option's rule (`pairs.kept`: in 300 iterations its
spot never farther than 4 from the fractal's middle, its height never over 1000). A shape that is kept at
`PS.CUT[k]` somewhere goes on above the picture and is **cut off** there (0.77375 / 0.57095 / 0.29953).

## The numbers

- The highest kept point of the six pairs (Basilica / Rabbit / Twisted). Seventeen of the eighteen shapes are kept
  at the cut-off somewhere; one has a top:

      number  pairs.WORD                                                          0 Basilica   1 Rabbit    3 Twisted
      6       the two side points, found again after each reset                   cut off      cut off     cut off
      7       the furthest and the nearest point, found again after each reset    cut off      cut off     cut off
      8       the two side points, their line kept from the start                 cut off      cut off     cut off
      9       the furthest and the nearest point, their line kept from the start  cut off      cut off     cut off
      10      the two points across the direction of c                            cut off      0.3610      cut off
      11      the two points along the direction of c                             cut off      cut off     cut off

  The Basilica's number 10 reaches the cut-off only in a needle over its middle, 41 spots of the grid (0.011
  across): over the middle `pairs.kept` keeps heights up to 0.785. Everything else of it ends under 0.71.
- The facts of all 36 pairs of option and fractal: `shapes8\check.txt`, part 9, and `shapes8\facts8.json`.
- The view of the solid and the scale of the cut are pickshape's (`PS.view(k)`, `PS.side_scale(k)`); the view from
  above is base's (`B.view3(k, 90)`).
- The times: the count of the 18 pairs 939 s on 4 processes (3738 s of work in all; the Twisted takes 2194 s of it);
  the 108 pictures 54 s on 5 processes (234 s of work, 10.1 s the longest); `python pairshape.py` with everything
  kept: 40 s (the facts, the sheets, the checks). A second call of `PQ.picture` reads the kept picture.

## The count

    C = PQ.count('cross', 0)

The grid is pickshape's (`PS.win(k)`): 1128 rows by 1732 spots, row 0 at the back, every spot of it, in the flat
fractal or not. Over each spot 161 heights are judged one by one, from the plate to `PS.CUT[k]`, evenly apart
(0.00484 / 0.00357 / 0.00187): nothing is taken for granted. Where a kept height lies under one that is not kept,
the upper end between the two is found by 5 halvings. The numbers are those of `pairs.step`, got in the same order,
so a verdict is `pairs.kept`'s to the last digit; one way out early: a point whose spot and height are the same, to
the last digit, as 12 iterations before walks an exact loop and is kept. Kept in `cache\pair8_<pair>_<k>.npz`
(118 MB for the 18).

    key              what
    'mesh'           the 161 heights
    'kept'           every place, kept or not: np.unpackbits(C['kept'][row], axis=-1)[..., :161] is [across, up]
    'some'           something is kept over the spot at a height of the mesh above the plate
    'flat'           the spot itself (height 0) is kept         'on'   kept at CUT[k]: the shape goes on there
    'whole'          kept at every height of the mesh
    'broken'         the kept heights are not one unbroken stretch from the plate
    'topmost'        the highest kept height over the spot (CUT[k] where 'on')
    'high'           the upper end of the unbroken stretch of kept heights from the plate
    'vol'            how much height is kept over the spot in all
    'top_row', 'top_col', 'top_j', 'top_part', 'top_ptr'    every upper end: over the spot (row, col) the height
                     mesh[top_j] is kept and the next is not; the stretch ends top_part / 255 of a step above it
    'cut', 'cut_n'   the cut through the middle, every drawn point judged: np.unpackbits(C['cut'], axis=1)[:, :cut_n]
                     is [across, up]; its heights are PS.cut_heights(k) (508 / 435 / 228 of them)
    'best'           (1, height, place.real, place.imag) of the highest kept point (zeros where the shape goes on);
                     'cut_best' the same on the cut

The grid is not widened: nothing is kept over its outermost 8 rows at the back and the front or its outermost 8
columns at the left (the kept rows end 17 rows or more inside, the kept columns 15 or more). At the right the plate
fades out of the picture, as in every picture of these slides; what stands there is the left end's twin (each rule
gives the same shape after a half rotation about the middle).

## The pictures

    im = PQ.picture(3, 'ends0', 'solid')            # kept in cache\pair8_solid_ends0_3.png
    im = PQ.picture(3, 'ends0', 'solid', plain=True)    # the same without labels and key: cache\pair8_solid_ends0_3_plain.png

- **'solid'**: for the five picks `PS.solid(k, pick)` itself. For the whole circle: pickshape's way of drawing a
  shape that is so high over each spot (the same picture as slide 6's solid, the window standing where pickshape's
  stands). For the six pairs: drawn from every kept place, front to back: for every place of the frame the first
  kept place on the line of sight. A kept stretch over a spot is a box as wide and deep as the spot; a part that
  hangs above a gap shows as hanging. Bulb colours; what is kept over a spot outside the flat fractal is one grey
  (128, 138, 152). Faces shaded by the way they face (pickshape's light), a thin darker line round the outline and
  where a nearer part stands 8 rows or more in front of a farther one; where the shape goes on it goes pale over
  the upper 17 % of `CUT[k]`, and its level side at `CUT[k]` is drawn in the plain colours at 30 %.
- **'side'**: for the five picks `PS.side(k, pick)` itself. For the whole circle and the six pairs drawn the same
  way: the cut filled where kept, place by place, the same under the flat plane as in a mirror, the flat plane a
  thin ink line; for the pairs the shape of slide 6 as the blue line (none for the whole circle).
- **'above'**, for all twelve: base's view from straight above. Every spot over which something is kept in its
  bulb's colour (the grey outside the flat fractal), the darker the higher its highest kept height: at 0 the colour
  at 40 % on white, half way to `CUT[k]` the colour itself, at `CUT[k]` the colour times 0.38; one rule for every
  colour, option and fractal. Nothing kept: white. Over it the flat fractal's edge as a thin ink line
  (`M.outline`). The key: a strip of each colour from pale to dark, lettered `low` and `high`, at the first of the
  frame's corners (lower left, upper left, lower right, upper right) that is free in all twelve pictures of the
  fractal: lower left for the Basilica (24, 546), upper right for the Rabbit and the Twisted (715, 24).
- Labels, pickshape's words and ways: solid `cut off here` (from the upper outline) or `0.36 high` (from the highest
  kept point); side the same on the cut, and `the flat plane`, `the shape of slide 6` (not for the whole circle);
  above: the key only. `PQ.note(k, option, view)` gives what is kept beside each picture (every label's text and
  words' box in finished points; for the key: `'key'` (left, top, wide, high)).

## The facts

    f = PQ.facts(0, 10)        # also in shapes8\facts8.json: json['facts'][str(k)][str(number)]
    f = PQ.facts(0, 'cross')   # the same by key; in the file: json['facts'][str(k)][str(json['options'].index('cross'))]

Counted over the spots of the window's grid.

    key         what
    'top'       the highest kept height, or None when the shape is kept at CUT[k] somewhere
    'outside'   of the spots with something kept, the share that lies outside the flat fractal
    'gaps'      of the spots with something kept, the share whose kept heights are not one unbroken stretch from the plate
    'bare'      of the flat fractal's spots, the share with nothing kept above them at any judged height above the plate
    'volume'    the kept volume under CUT[k], as a multiple of the whole circle's
    'bodies'    on the cut through the middle, a list, one dict for each body (see below)
    'at_cut'    more than was asked: of the spots with something kept, the share kept at CUT[k]
    'low'       more than was asked: of the flat fractal's spots, the share whose highest kept height is under
                CUT[k] / 160
    'bodies_left_out'   more than was asked: how many bodies run out of the picture's end and are not listed

The bodies (`PQ.stretches(k)`): the unbroken runs of spots of the middle row that lie in the flat fractal and at
least one grid step from its edge, wider than 0.1. (The Basilica's middle row runs through the points where two
bodies meet, so its flat cut is one unbroken run; a spot nearer than a grid step to the edge parts it there.) A body
that runs out of the picture's end is left out: one for the Basilica and the Rabbit, none for the Twisted. That
leaves 3 / 2 / 3 bodies.

    'ends'      its two ends, units along the cut from the fractal's middle        'cols'   the window's columns
    'top'       the highest kept height over it        'goes_on'   kept at the cut's highest height
    'waist'     the height of the waist, or None       'bulb_top'  the highest kept height above the waist, or None
    'waist_wide', 'bulb_wide', 'bulb_widest_at', 'bulb_points'    where there is a waist: the kept width there, the
                greatest width above it, its height, and that width in finished points of the picture from the side
    'waist_at', 'bulb_at'    the two places in the picture from the side, finished points (PQ.side_xy)
    'as_written'    None, or what the rule finds with no test of size or joining (see below)

The rule of the waist: the kept width at each height of the cut (the kept length inside the body's ends) is followed
up from the plate to the first height where it is under 60 % of the greatest width above it; the waist is the
narrowest place under that greatest width. Three things are added to the rule as it was asked, after looking at
what it marked (`shapes8\bodies_<k>.png`): only kept places joined to the plate count (a gap smaller than
pickshape's speck, 3.2 finished points, does not part them); the greatest width above the waist is at least that
speck; and the widths are followed only up to the middle of the faded upper edge (0.915 x `CUT[k]`). Without them
the rule marks crumbs that float above a body and blades that pass the cut-off. `'as_written'` keeps the rule's
finding without the three.

## The twelve, the sheets and the checks

    im, boxes = PQ.twelve(1, 'above')      # python pairshape.py also writes shapes8\twelve-above-1.png
    sheet, path = PQ.sheet('side')         # shapes8\pairs-side-sheet.png
    ok = PQ.checks()                       # prints, writes shapes8\check.txt

`twelve`: four across, three down, in `PQ.OPTIONS`' order; each cell 240 x 200 holds the option's picture without
labels and key at a quarter of its size (240 x 150, from 34 under the cell's upper edge) and the option's number 1
to 12 in its upper left corner. `boxes[i]` is `[left, top, right, bottom]` of cell i, 2 points inside the cell.

A sheet has six rows (the pairs in the list's order, each named `1. ` to `6. ` and `pairs.WORD`) by three columns
(Basilica, Rabbit, Twisted), each cell the whole finished picture, 689 wide; 2199 wide in all, laid out and
lettered as pickshape's sheets.

The checks: the worked case; the highest heights and the shares against the rough count before; the whole circle's
solid against slide 6's frame; the five picks from above against their solids; a sample judged once more by
`pairs.kept`; the grid wide enough; every label there, inside the frame and none on another; the key's place; the
facts as a table; the times.
