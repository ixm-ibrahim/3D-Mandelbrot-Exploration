# more.py : the pieces slides 4, 5 and 6 share

`slide\more.py` goes with `base.py` (read `BASE.md` first: frames, views, `strong`, drawn points). It holds what the
three slides have in common: the edge distance, the numbers of each fractal, the picture of one point with its
see-through sphere and its rim in two colours, the height gauge, the labels and where they find white ground, the
kept part lifted as a sheet, the line round the flat fractal. Nothing here knows about steps or frame numbers.

    import os, sys
    HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))     # from s4\, s5\, s6\
    import base as B
    import more as M

    k = 1; n = M.N[k]; z0 = B.F[k]['spot']; v = M.view(k)      # the start of every frame of slides 4 and 5
    img = B.frame()
    M.point_picture(img, v, k, n['high'], labels=('verdict', 'stays', 'flies'))
    B.finish(img, 'f_000.png')

Run `python more.py` to draw the trial pictures of every piece for the three fractals into `morework\` and to make
the checks; what it prints is kept in `morework\more_check.txt` (21 seconds; `python more.py 1 3` only these
fractals). `morework\example.py` holds every example of this file as it stands here and runs
(`python morework\example.py 1` writes `morework\tmp\e_1_<name>.png`); `python morework\look_examples.py` puts those
pictures side by side.

## What is shown

A point in space stands `h` units above its spot `z0`. Its sphere has the spot as its middle, so it meets the flat
plane in the circle of size `h` round the spot. The point is **kept** when every place of that circle's rim lies in
the flat fractal, **discarded** when any place lies outside. The **edge distance** of a flat place is how far it is
to the nearest place outside the flat fractal: a point is kept exactly up to the edge distance of its spot.

## The numbers

- `M.RED = (212, 64, 58)`: what flies off, what is discarded. What stays and what is kept: base's ink (`B.INK`).
- `M.SEE = 0.36`: the see-through sphere is base's ball at this strength with nothing under the plate.
- `M.N[k]`, the numbers of fractal `k`, all by one rule (`E` is the edge distance of the fractal's spot):

      key       rule                                    0 Basilica         1 Rabbit            3 Twisted
      'E'       edge distance of B.F[k]['spot']         0.25931            0.19476             0.11577
      'low'     0.42 * E     a low point (kept)         0.10891            0.08180             0.04862
      'high'    1.55 * E     a higher point (discarded) 0.40193            0.30188             0.17944
      'top'     1.9 * E      upper end of gauge, slider 0.49269            0.37005             0.21996
      'steps'   the slider's positions are 0..30        30                 30                  30
      'last'    the highest position that is kept       15                 15                  15
      'peak'    the biggest edge distance that is shown 0.46894            0.34603             0.18153
      'peak_at' the flat place where it is              (0.0003, 0.0000)   (0.0014, -0.0009)   (0.0870, -0.0438)
      'five'    peak * (0.17, 0.36, 0.55, 0.74, 0.93)   0.07972 0.16882    0.05882 0.12457     0.03086 0.06535
                                                        0.25792 0.34701    0.19032 0.25606     0.09984 0.13433
                                                        0.43611            0.32181             0.16883

  `M.N` is filled when a fractal is first asked for: write `M.N[k]`, not `M.N.get(k)`. `'peak_at'` is a complex
  number, a place of the fractal's own plane like `B.F[k]['spot']`. It lies in the middle bulb, never in the fading
  end, and on every one of the five sheets.
- The slider: position `j` is the height `top * j / 30` (`M.slider_height(k, j)`). For the three fractals the
  positions 0..15 are kept and 16..30 discarded; position 15 is 0.950 E high, position 16 is 1.013 E.
- On the picture (`M.view(k)`): 328.00 / 381.09 / 380.04 points to a unit across, and a unit of height is
  258.5 / 300.3 / 299.5 points. The sphere at 'top' is 324 / 282 / 167 points wide. The five sheets stand
  21 44 67 90 113 / 18 37 57 77 97 / 9 20 30 40 51 points above the plate.
- The view of slides 4 and 5: the window's middle at **(446, 310)** for the three fractals (see The view).
- The gauge: its track stands at 914 across, from 220 (the height 'top') down to 460 (height 0); the knob is 21
  points wide; the word "height" stands above it, 880 to 948 across. The part of the frame from 879 across to the
  right edge belongs to the gauge; the plate's fading end stops there and no label's words come nearer than 20
  points to it.
- The edge distance is measured on base's grid (`B.shape(k)`: 2362 x 1312, 2121 x 1144, 2054 x 1189 places; one
  place is 1/656, 1/762.2, 1/760.1 unit), to the nearest grid square that is not in the flat fractal. So it fits
  `B.is_inside` to the last grid place: a point whose height is the edge distance of its spot is kept, one a fifth of
  a grid place higher is discarded. It is worked out once per fractal (1.5 seconds) and kept in `cache\edge_<k>.npz`
  (about 1 MB each); it is worked out again by itself when base's row of the fractal changes. With the cache there,
  the edge distance and `M.N[k]` are ready after 0.3 s in a new process.
- Time for one call, in thousandths of a second (Basilica / Rabbit / Twisted where they differ): sphere at 'top'
  115 to 175 / 120 to 130 / 20 to 25 (it grows with the sphere), rim 35 to 90 / 50 to 80 / 25, plate, point's dot,
  gauge, a label whose place is known, faint plate: 6 to 25 each; the whole point picture at 'top' with three labels
  250 to 415 / 260 to 340 / 105 to 160 (the first time at a height it also finds the labels' places: 0.3 to 0.8 s
  with `B.finish`); a sheet 20 to 40, at a height not drawn before 80 to 160; the outline 7 to 17 (the first time 90
  to 150); `M.white_place` 50 to 110; `M.share`, `M.is_kept`, `M.edge_at` about 1; `M.kept` 2 to 5; `B.finish` 25 to
  75. Every frame stays well under one second.

## The view

    M.view(k, el=38)       the view of slides 4 and 5: base's slide-3 placing moved left by as much as the gauge
                           needs. One rule: the window's right end stands at 879, where the gauge's part of the
                           frame begins, and the window's middle 10 points lower than in slide 3. The three windows
                           are equally wide (866 points), so the middle is (446, 310) for all three.

    v = M.view(k)

Every piece below also works in any other view (`B.View(k, el, mid)`, as slide 6 has its own). Only the gauge and
the gauge's part of the frame are fixed places of the frame.

## The pieces: numbers

**`M.edge(k)`** the edge distance of every place of base's grid, in units, 0 outside the flat fractal. A grid
`[down, across]` like `B.shape(k)['inside']`, on the plate as it lies in the picture (the Rabbit's and Twisted's
plates are rotated; see The grid below). Over each spot the 3D shape is as high as this.

    E_grid = M.edge(k)

**`M.edge_at(k, z)`** the edge distance of the flat place z (a place of the fractal's own plane; one, or an array):
exact for the place itself, 0 when it is not in the flat fractal. About a thousandth of a second a place: for many
places read `M.edge(k)` instead.

    e = M.edge_at(k, z0)                                 # the same number as n['E']
    e3 = M.edge_at(k, [z0, n['peak_at'], 2 + 2j])        # the spot's, the biggest that is shown, 0 (outside)

**`M.share(k, z0, h)`** the share of the rim of the circle of size h round z0 that lies in the flat fractal (1 all
of it, 0 none). **`M.is_kept(k, z0, h)`** True when every place of that rim lies in it. z0 may be any flat place.

    s = M.share(k, z0, n['high'])                        # 0.5542 / 0.1070 / 0.5448; at 'top' 0.5251 / 0.2953 / 0.3222
    kp = M.is_kept(k, z0, n['low'])                      # True

**`M.kept(k, h)`** the places of base's grid that are kept at height h: in the flat fractal and their edge distance
not less than h (a grid of True and False; at h = 0 the flat fractal itself).

    part = M.kept(k, n['five'][0])

**`M.slider_height(k, j)`** the height of the slider's position j.

    h12 = M.slider_height(k, 12)

**`M.grid_place(k, z)`** -> (across, down), where the flat place z lies on base's grid (not rounded);
**`M.plane_place(k, across, down)`** the flat place of a grid place.

    across, down = M.grid_place(k, n['peak_at'])
    back = M.plane_place(k, across, down)

### The grid

Grid place (across, down) is a small square of the plate; `M.plane_place(k, across, down)` is its middle as a place
of the fractal's own plane and `v.xy(M.plane_place(k, across, down), up)` its place in a frame. The part of the grid
that is shown is 1732 x 1128 places for the three fractals: one grid place is one drawn point of the plate seen from
straight above.

    C = B._crop(k)
    shown = E_grid[C['iy0']:C['iy0'] + C['PH'], C['ix0']:C['ix0'] + C['PW']]      # its biggest value is n['peak']

`C['ramp']` says for every column of the shown part how much of the plate is there (1; going to 0 over the fading
end). `B.shape(k)['num']` is the colour number of every grid place, `B.COLOURS` the colours.

## The pieces: the circle's rim

**`M.rim(img, v, z0, h, strong=1.0)`** the rim of the circle of size h round the flat place z0, 4.8 points wide: ink
where it lies in the flat fractal, red where it lies outside, place by place along the rim (neighbouring places are
half a grid place apart). A circle of a few points comes in softly, as base's ring does. `strong=0.32` is a faint
copy left where the rim started.

    M.rim(img, v, z0, h)

**`M.rim_parts(k, z0, h, n=None)`** -> (z, stays): the same rim as numbers. `z`: its places, the first at the
circle's right end on the picture, counted on towards the back and round; `stays`: for each place whether it lies in
the flat fractal. `n`: how many places (by default so many that neighbours are half a grid place apart, at least
720; 4064 / 3552 / 2104 at 'top').

**`M.rim_line(img, v, z, stays, strong=1.0, closed=True, longest=None)`** a rim drawn from its places, wherever
they have moved to: the flat places z joined in their order by the same line, each bit ink where `stays` says so and
red where not. A place that is not a number, or lies far outside the frame, breaks the line there. `longest`: a bit
between two neighbours longer than this many points is left out. `M.rim` is `M.rim_line` of `M.rim_parts`.

    z, stays = M.rim_parts(k, z0, h)
    M.rim_line(img, v, B.moved(k, z, sq=0.6, mv=0.0, about=z0), stays)      # 60 % through the square move of the first iteration

Every bit keeps the colour it started with, because `stays` is taken once, at the start.

## The pieces: the picture of one point

**`M.point_picture(img, v, k, h, labels=(), gauge=True, judged=True)`** the whole picture of one point at height h
over the fractal's spot, in this order: plate, see-through sphere, rim, the dashed line, the spot, the point (its
rim red when it is discarded), the labels, the gauge. At h = 0 it is the plate with the spot alone and the point's
dot lying on it.
`labels`: any of `'verdict'` ("kept" or "discarded", at the point), `'stays'`, `'flies'` ("stays", "flies off", at
the rim); a list of names, or `{name: strength}` to let labels come in. A label with nothing to name is not drawn
("flies off" at a kept point; both rim labels at h = 0).
`gauge=False` leaves the gauge out. `judged=False`: the point's rim stays ink also when the point is discarded (for
frames in which that is not said yet).

    M.point_picture(img, v, k, n['high'], labels=('verdict', 'stays', 'flies'))
    M.point_picture(img, v, k, M.slider_height(k, 12), labels=('verdict',))                             # a slider position
    M.point_picture(img, v, k, n['low'] + (n['high'] - n['low']) * B.ease(t), judged=False)             # on the way up
    M.point_picture(img, v, k, n['high'], labels={'stays': 0.5, 'flies': 0.5}, judged=False)            # the rim labels half in

It is made of these pieces, which a frame may also call one by one:

    B.plate(img, v)
    M.sphere(img, v, z0, h)
    M.rim(img, v, z0, h)
    B.line_down(img, v, z0, h, ink=M.LINE_INK, trim=(B.R_POINT, B.R_SPOT))
    B.spot(img, v, z0)
    M.point_dot(img, v, z0, h, kept=M.is_kept(k, z0, h))
    M.named(img, v, k, h, 'verdict')
    M.gauge(img, k, h)

**`M.sphere(img, v, z0, h, strong=1.0)`** the see-through sphere of size h round the flat place z0 (base's ball at
`M.SEE`, nothing under the plate).

**`M.point_dot(img, v, z, up, kept=True, strong=1.0)`** the point in space as base draws it, its rim ink when
`kept`, red when not. Drawn with `kept=False` and a growing `strong` over the ink one, the red rim comes in.

**`M.point_parts(img, v, k, h, strong=1.0, judged=True)`** what stands on the plate in the point's picture, all at
one strength: sphere, rim, dashed line, spot, point. No plate, no labels, no gauge. For letting the whole of it go:

    B.plate(img, v, 1 - (1 - M.FAINT_PLATE) * t)               # the plate on its way to the faint plate (t from 0 to 1)
    M.point_parts(img, v, k, n['top'], strong=1 - t)
    M.named(img, v, k, n['top'], 'verdict', strong=1 - t)
    M.gauge(img, k, n['top'], strong=1 - t)

**`M.gauge(img, k, h, strong=1.0)`** the drawn height gauge near the frame's right edge: an upright track from
height 0 (below) to `M.N[k]['top']` (above), filled up to the knob, the knob at h, five short marks, the word
"height" above it. It is the same for every view.

    M.gauge(img, k, h)

## The pieces: labels

All labels are base's (`B.label`): a thin grey line from the thing to the words, the words on white ground.

**`M.named(img, v, k, h, name, strong=1.0)`** one label of the point's picture at height h: `'verdict'`, `'stays'`
or `'flies'`. **`M.label_place(k, v, h, name)`** -> where it stands: None when there is nothing to name, or
`{'text', 'frm', 'to', 'side'}` (drawn points; `frm` on the thing, the words at `to`), ready for
`B.label(img, L['frm'], L['to'], L['text'], L['side'])`.

    M.named(img, v, k, h, 'verdict')

The one rule by which they are placed, the same for every fractal and view:

- A label's words may stand where the frame is white and stays white for 6 points around (the plate, the sphere and
  its rim, the dots and the dashed line count as taken), at least 8 points inside the frame's edges and 20 points
  left of the gauge's part of the frame. The words of two labels never touch.
- The line is the shortest that reaches such a place and is at least 36 points long; the words stand on the side
  away from the line.
- `'verdict'`: the words stand at **one place for every height**, so they do not hop while the point moves: the
  white ground nearest to the point at 'top', clear of the biggest sphere. Only the line changes; it starts at the
  point's dot. With `M.view(k)` the words stand at 671..781 across, 96..126 down (Basilica, they begin there),
  65..175, 168..198 (Rabbit, they end there), 71..181, 207..237 (Twisted, they end there). The line is 51 / 58 / 46
  points long at 'top' and 177 / 157 / 101 at height 0.
- `'stays'`, `'flies'`: the line starts on the rim, in the middle half of the longest dark (red) stretch or of one at
  least half as long; a part of the line that crosses the sphere's picture counts three times as long. Their places
  are found anew for each height, so they hop from height to height: show them only while the point stands still.

**`M.white_place(img, anchors, text, taken=(), gauge=True)`** for a label of a slide's own: where the words `text`
have white ground in the frame **as it is drawn so far**, by the same rule. `anchors`: the places the line may start
at, one (x, y) or a list, drawn points (what `v.at` and `v.pts` give). `taken`: labels found before (what this piece
or `M.label_place` gave), whose words these must not touch. `gauge=False` when the frame has no gauge. -> None, or
`{'text', 'frm', 'to', 'side', 'anchor'}`. Find a label's place once, on the frame in which the things it must
keep clear of are whole, and use that place in every frame; do not find it anew per frame.

    L = M.white_place(img, v.at(n['peak_at'], n['five'][-1]), 'the last that is kept')      # the line ends on the top sheet
    B.label(img, L['frm'], L['to'], L['text'], L['side'])

## The pieces: what is kept at a height

**`M.faint_plate(img, v, strong=1.0)`** base's plate at 0.42 (`M.FAINT_PLATE`): the plate under the lifted sheets.

**`M.sheet(img, v, k, h, strong=1.0, under=True)`** the kept part at height h (the places whose edge distance is
not less than h), lifted to its height and drawn like the plate: bulb colours, the thin dark underside, a thin ink
line round it. It stands straight above its own places; at a height of a fraction of a grid place it lies on the
plate without a shift. Parts smaller than a speck (160 drawn points seen from above) are left out. Above
`M.N[k]['peak']` nothing is drawn. The fading end fades as the plate's does. `under=False` leaves the dark
underside out (the sheet as the flat upper side of something that stands under it). Any height of the eye.

    M.faint_plate(img, v)
    for f in n['five']: M.sheet(img, v, k, f)              # the stack of five, lowest first

Sheets are drawn lowest first; a higher one covers what is behind it. The rising sheet with the copies it has left:

    h = 0.45 * n['peak']
    M.faint_plate(img, v)
    for f in n['five']:
        if f <= h: M.sheet(img, v, k, f)
    M.sheet(img, v, k, h)

Without the underside, and from a higher eye (`v6` and `v60` are views of a slide's own, see Frames out of the pieces):

    M.sheet(img, v6, k, n['five'][1], under=False)
    v60 = B.View(k, 60, (480, 345)); img = B.frame()
    for f in n['five']: M.sheet(img, v60, k, f)

**`M.outline(img, v, k, strong=1.0)`** a thin ink line round the whole flat fractal, drawn on the plate (round
every part that is not a speck). Draw the plate first.

    M.point_picture(img, v, k, 0.0)
    M.outline(img, v, k)

A label for it on white ground, its line starting on the outline: a circle a little bigger than the biggest that
fits leaves the flat fractal at the edge of the middle bulb, and those places are the anchors.

    z, stays = M.rim_parts(k, n['peak_at'], n['peak'] + 2 * B.shape(k)['step'])
    L = M.white_place(img, v.pts(z[~stays]), 'kept on the flat plane: the flat fractal')
    B.label(img, L['frm'], L['to'], L['text'], L['side'])

## Frames out of the pieces

A moving rim with a faint copy where it started (the point, the spot and the dashed line stay):

    img = B.frame(); h = n['low']
    B.plate(img, v)
    M.rim(img, v, z0, h, strong=0.32)
    z, stays = M.rim_parts(k, z0, h)
    M.rim_line(img, v, B.moved(k, z, sq=0.6, mv=0.0, about=z0), stays)
    B.line_down(img, v, z0, h, ink=M.LINE_INK, trim=(B.R_POINT, B.R_SPOT)); B.spot(img, v, z0); M.point_dot(img, v, z0, h)
    M.gauge(img, k, h)

A rim after several iterations, what has flown off left out (a flat place farther than 2 from the fractal's middle
has flown off). Take more places than the default, because the rim stretches; `longest` leaves out a bit that has
been pulled apart:

    z, stays = M.rim_parts(k, z0, h, n=20000)
    w = z.copy()
    for _ in range(3): w = w * w + B.F[k]['c']
    w[np.abs(w) > 2] = np.nan
    M.rim_line(img, v, w, stays, longest=30)

Step 0 of slide 6 in a view of its own, the top sheet half gone:

    v6 = B.View(k, B.EYE_LOW, (480, 345)); img = B.frame()
    M.faint_plate(img, v6)
    for i, f in enumerate(n['five']): M.sheet(img, v6, k, f, strong=0.5 if i == 4 else 1.0)

## What the checks gave (`python more.py`, the three fractals)

- **The sphere at 'top' and every label fit; the factor 1.9 stays.** The sphere's picture: 494..818 across from 132
  down, its rim down to 393 (Basilica); 81..363, 199, 427 (Rabbit); 139..306, 239, 374 (Twisted). With the point and
  the three labels the picture covers 481..854 across, 100..455 down; 67..386, 172..470; 73..374, 211..423. All
  inside the frame of 960 x 600 and left of the gauge (879).
- **'low' is kept, 'high' is discarded** for the three fractals; the verdict at the 31 slider positions is the same
  as the comparison of the height with the edge distance; kept positions are 0..15 without a gap. Between 0.97 E and
  1.03 E (601 heights) the verdict changes once, within a fifth of a grid place above E.
- **The rim's red begins where the rim leaves the plate's colours.** Along the rim at 'high' and 'top', the places
  drawn in a colour that does not fit the plate under them make runs of at most 2.5 / 3.5 / 2.5 drawn points
  (the rim is 9 drawn points wide).
- **A sheet at a quarter of a grid place lies on the plate without a shift** (lifted 0 drawn points). What changes
  beside its thin line: patches of at most 152 / 81 / 152 drawn points, where the sheet's dark underside covers
  specks in front of an edge.
- **Times**: see The numbers. Nothing was seen moving: these are single frames.

## Where this differs from what was asked, and what to know

- Added pieces, each because two or three slides would otherwise draw the same thing twice: `M.rim_parts` and
  `M.rim_line` (the two halves of `M.rim`; a rim that moves keeps the colours of its start), `M.sphere`,
  `M.point_dot`, `M.point_parts` (what `M.point_picture` is made of; for frames built by hand and for letting the
  whole of it go), `M.named`, `M.label_place`, `M.white_place` (a label alone, at a strength; a slide's own labels
  on white ground by the same rule), `M.slider_height`, `M.grid_place`, `M.plane_place`.
- `M.point_picture` has `judged` and takes `labels` also as `{name: strength}`; `M.sheet` has `under`.
- The words "kept" / "discarded" stand at one place for every height. At low heights their line is long (177 points
  for the Basilica at height 0) and crosses the plate.
- The edge distance is measured to the nearest grid square outside, not to the nearest grid place outside less half
  a place: the first is exact, the second is off by up to a fifth of a grid place along slanted edges.
- A point a little above the edge distance has only a short red bit on its rim: at slider position 16 it is 2.5 /
  1.9 / 1.2 % of the rim, and Twisted's lies about half a point outside the bulb, so "discarded" is said while the
  red can hardly be seen.
- Twisted is small: its sphere at 'top' is 167 points wide, its low circle 37 points (the rim is 4.8), and its five
  sheets stand only 10 points apart, so the stack reads as terraces rather than as separate sheets. Its outline is
  busy along the ragged edge.
- The Rabbit's rim at 'high' is 89 % red: "stays" names a short dark bit there.
- Where short dark and red bits follow each other closely, the rim shows small notches when enlarged 8 times.
- A label's line may cross a bulb on its way to white ground; only the words keep clear.
- `B.moved(..., about=...)` counts the angle on from one place. A rim that winds round the fractal's middle (after
  the first iterations) tears during the square move; at the end of the move it is right again. `longest` hides the
  torn bit. Give `about` whenever the places hold a place that is not a number.
- The labels' places and the sheets are remembered within a process (about the last 64 label places and the last
  17 sheets); a new process finds them again.
