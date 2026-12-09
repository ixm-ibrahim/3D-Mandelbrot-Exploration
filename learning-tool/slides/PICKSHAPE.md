# pickshape.py : after a reset, the 3D shape each pick gives

`slide\pickshape.py` goes with `base.py`, `more.py` and `picks.py` (read `BASE.md`, `MORE.md` and the head of
`picks.py` first). For each of the five picks of `picks.PICKS` and each fractal (0 Basilica, 1 Rabbit, 3 Twisted) it
holds the counted shape (every point in space that is kept under the pick's rule) and two finished pictures of it:
the shape above the plate seen from 38 degrees, and the shape cut through the fractal's middle and seen from the
side. Nothing here knows about steps or frame numbers.

    import os, sys
    HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))     # from s7\
    import pickshape as PS

    k = 1; pick = 'far'
    im = PS.solid(k, pick)          # 960 x 600, RGB, ready to show or to fade to
    im = PS.side(k, pick)           # 960 x 600, RGB
    t = PS.top(pick, k)             # (0.3240, (0.0005+0.0001j)); None when the shape is cut off

Run `python pickshape.py` to make everything that is not kept yet: the count of the 15 pairs, the 30 pictures, the
two sheets and the checks (`shapes7\picks-solid-sheet.png`, `shapes7\picks-side-sheet.png`, `shapes7\check.txt`).
`--fresh` counts and draws anew, `--redraw` draws anew and keeps the count, `--count` only counts, `--procs n` sets
how many processes work (5 unless given), `--only 0,3` draws only these fractals' pictures (no sheets, no checks).

## What is shown

A point in space is **kept** when it never flies off under its pick's rule (`picks.kept`: in 300 iterations its spot
never farther than 4 from the fractal's middle, its height never over 1000). The shape of a pick is all kept points.
Over most spots the kept heights are one unbroken stretch from the plate up to an upper end; the shape is then that
high there. Two picks (the old top, the warped circle's nearest point) are kept at every height the picture shows:
their shape goes on above the picture and is **cut off** at `PS.CUT[k]`.

## The numbers

- `PS.CUT[k]`, the height where a shape that goes on is cut off: **1.65** times the highest place of the shape
  without a reset (`M.N[k]['peak']`): 0.77375 / 0.57095 / 0.29953. With 1.5 one shape that has a top would not fit:
  Twisted's for the warped sphere's highest place reaches 0.2931, that is 1.6148 times. 1.65 is the smallest factor
  in steps of 0.05 that fits all.
- The highest kept point of each shape, `PS.top(pick, k)` (height, over which flat place):

      pick     its words                              0 Basilica        1 Rabbit           3 Twisted
      'far'    the warped circle's furthest point     0.4531            0.3240             0.1074
      'top'    the old top                            None (cut off)    None               None
      'peak'   the warped sphere's highest place      0.4302            0.3560             0.2931
                                                      (0.0003, 0.0000)  (-0.0020, 0.0031)  (-0.0135, 0.0197)
      'side'   a point at the side                    0.4963            0.3766             0.2221
      'near'   the warped circle's nearest point      None (cut off)    None               None

  The shapes of 'far' and 'side' are highest over the grid spot nearest the fractal's middle. On the cut through the
  middle (`PS.top_on_cut(pick, k)`) the highest place is the same to 0.0001, except Twisted's 'peak': 0.2869 on the
  cut, 0.0063 lower than the shape's 0.2931. Twisted's 0.2931 lies on a part that is kept above a gap; the part
  that is unbroken from the plate reaches 0.2583.
- The view of the solid, `PS.view(k)`: the lowered eye (38 degrees), the window's middle at **(480, 396) / (480, 382)
  / (480, 341)**, placed by one rule: a block `CUT[k]` high over the whole flat fractal, with the plate's rim under
  it, has as much room above as below (38 / 53 / 83 points). A unit of height is 258.5 / 300.3 / 299.5 points.
- The cut, `PS.side_scale(k)`: **310.18 / 381.09 / 380.04** points to a unit, across and up alike; the flat plane at
  300 points down (the frame's middle), the window's middle at 480 across. The rule: base's scale, or smaller where
  a shape `CUT[k]` high would leave less than 60 points above and below (only the Basilica: base's is 328.00).
- The times, on 5 processes: the count of the 15 pairs 162 s (three runs: 166, 179, 162; 782 s of work in all, the
  warped sphere's highest place takes most of it); the 30 pictures 9 s (34 s of work, 1.8 s the longest);
  `python pickshape.py --fresh`, everything from nothing: 175 s; `python pickshape.py` with everything kept: 3 s
  (the sheets and the checks). A second call of `PS.solid` or `PS.side` reads the kept picture: no time.

## The count

    C = PS.count('peak', 3)

The grid is the shown part of base's grid, the grid of slide 6's solid: 1128 rows by 1732 spots, row 0 at the back,
one spot per drawn point of the plate (`PS.win(k)` gives it: `'ins'`, `'num'`, `'edge'`, `'row_mid'`, `'step'`).
`PS.spots(k, down, across)` gives the flat places. Kept in `cache\pick7_<pick>_<k>.npz`; counted when it is not there.

    key              what
    'flat'           the spot itself (height 0) is kept
    'whole'          kept at every counted height up to CUT[k]: the shape goes on there
    'high'           the upper end of the unbroken stretch of kept heights from the plate (CUT[k] where 'whole')
    'broken'         the kept heights are not one unbroken stretch: something is kept above a height that is not
    'topmost'        the highest kept height over the spot
    'mesh'           the heights judged one by one for 'peak' and 'near': 201 / 173 / 91 heights, 0.00387 / 0.00332 /
                     0.00333 apart (one finished point of the solid's picture)
    'broken_spots'   [n, 2] (down, across) of the broken spots, and 'broken_cols' [n, bits] their whole columns of
                     the mesh: np.unpackbits(C['broken_cols'], axis=1)[:, :len(C['mesh'])]
    'cut', 'cut_n'   the cut through the middle, every drawn point judged: np.unpackbits(C['cut'], axis=1)[:, :cut_n]
                     is [across, up]; its heights are PS.cut_heights(k)
    'best'           (1, height, place.real, place.imag) of the highest kept point; 'cut_best' the same on the cut
    'outside_kept'   how many judged places are kept over spots outside the flat fractal

How each pick is counted:

- **the old top**: the new height is 2 x (the spot's distance) x the height, so one run of the spot gives the
  greatest number its height is ever multiplied by; the point is kept below 1000 / that number. Exact.
- **the warped circle's furthest point, a point at the side**: a higher point over the same spot is higher after
  every iteration, so the kept heights are one unbroken stretch; its upper end is found by 13 halvings of 0..CUT
  (to 0.0001 or finer), each trial judged by `picks.kept`.
- **the warped sphere's highest place, the warped circle's nearest point**: nothing is taken for granted: every
  height of the mesh is judged, then the upper end of the unbroken stretch is found by 5 halvings of one step of the
  mesh (to 0.00012 or finer). The nearest point is worked out by a faster way that gives what `picks.kept` gives
  (checked place for place).

What the count found, beside the heights above:

- the furthest point lies above the shape without a reset by more than a grid step nowhere (volume 0.869 / 0.779 /
  0.412 times that shape's); a point at the side lies under it by more than a grid step over 0 / 1 / 88 spots, at
  most by 0.0021 (volume 1.529 / 1.537 / 1.561 times).
- the old top: 2463 / 7189 / 15131 spots (0.46 / 1.04 / 2.50 %) are **not** kept at every counted height. All lie
  at the very edge (at most 0.71 / 0.71 / 1.58 grid steps from it): there the height passes 1000 on the way and
  comes back, and `picks.kept` judges at every iteration. The pictures draw them as counted: hairline notches.
- the warped sphere's highest place: 16 / 511 / 38833 broken spots (0.00 / 0.07 / 6.41 % of the spots). On Twisted,
  what is kept above a gap adds 1.77 % to the volume; one judged place is kept over a spot outside the flat fractal.
- the warped circle's nearest point: kept at every counted height over every spot; no broken spots.

## The solid

    im = PS.solid(3, 'peak')        # kept in cache\pick7_solid_peak_3.png

The shape stands on base's plate and is found as slide 6 finds its solid: for every place of the frame, the first
row of the grid from the front whose upper side stands at or above the line of sight. Bulb colours, faces shaded by
the way they face (the light from the front left and above), a thin darker line round the outline and where a nearer
part stands in front of a farther one; drawn at twice the size and made smaller, nothing softened.

- Where the shape rises by more than 4 grid steps from one row to the next it is an upright wall: drawn down to its
  foot, shaded by the way it faces, in the colour of the bulb 46 grid steps inside it.
- A shape that goes on above `CUT[k]`: its walls go pale over the upper 17 % of `CUT[k]`, down to 30 % of their
  colour, and its level upper side at `CUT[k]` is drawn in the plain bulb colours at 30 %. It is pale, not
  see-through.
- The warped sphere's highest place: over the broken spots the unbroken part is drawn as the surface, and every
  kept height of the mesh above the gap is drawn too, at 80 % of its bulb's colour, where no nearer part hides it
  (8 / 1639 / 57515 drawn points).
- Labels: `no top` (the old top) from the level upper side, at least 14 points inside it; `cut off here` (both
  shapes that go on) from the upper outline; `0.43 high` (the three shapes with a top) from the highest kept point.
  Each is the shortest line of at least 36 points to white ground (`M.white_place`), none on another.

## The cut

    im = PS.side(3, 'peak')         # kept in cache\pick7_side_peak_3.png

The row of the grid through the fractal's middle, every drawn point judged by `picks.kept`: filled in the bulb
colours where kept, the same under the flat plane as in a mirror, a thin ink line round it, the flat plane as a thin
ink line from 22 to 938 across. On it the shape without a reset on the same cut: a blue line (37, 99, 235),
2.2 points wide, above and below the plane, with 1.3 points of white beside it where it runs over the shape.

- A shape that goes on is cut off at `CUT[k]`: its fill goes white over the upper 17 % of `CUT[k]`, above and below.
- A part lower or narrower than 3.2 points gets no ink line round it, and a gap narrower than that gets none either
  (the fill shows both truly).
- Labels: `no top` from the soft upper edge over the highest place of the shape without a reset; `cut off here`
  from the soft upper edge; `0.43 high` from the highest kept point on the cut; `the flat plane` at slide 6's place
  (from its line 40 points from the left edge to 18 right and 74 below) where the ground is white there, else the
  shortest line from a free stretch of its line; `the shape of slide 6` from the blue line under the plane.

`PS.note(kind, pick, k)` (kind `'solid'` or `'side'`) gives what is kept beside each picture in
`cache\pick7_<kind>_<pick>_<k>.json`: every label's text, line and words' box in finished points, and `'missing'`,
the texts that found no white ground (none for the 30 pictures).

## The sheets and the checks

    sheet, path = PS.sheet('solid')     # shapes7\picks-solid-sheet.png
    ok = PS.checks()                    # prints, writes shapes7\check.txt

A sheet has five rows (the picks in the list's order, `picks.PICKS`: the furthest point, the old top, the highest
place, a point at the side, the nearest point; each row's name, `PS.row_name(pick)`, is the pick's number in that
order and `picks.WORD[pick]`, over its three pictures) by three columns
(Basilica, Rabbit, Twisted), each cell the whole finished picture, 689 wide; 2199 wide in all, the lettering of
slide 6's sheet (heading at most 103 high and fitted to the width, a long heading broken at its sentences; names 52).
Everything kept of a pick (its count, its two pictures, their notes) is kept under the pick's key, so it stays
good when the order of the list changes; only the sheets and the order of the checks' lines follow the order.
The sample of the checks is drawn pick after pick in one fixed sequence of keys (`PS.SAMPLE_SEQ`), so each pick
keeps its sample whatever the list's order is.
The checks: the cut-off height against every shape with a top; the highest places against the numbers known
before; the old top at every height and nowhere outside; the furthest point and a point at the side against the
shape without a reset; the broken spots; the highest place on the cut; a sample judged once more by `picks.kept`;
every label there, inside the frame and none on another; the view and the times.
