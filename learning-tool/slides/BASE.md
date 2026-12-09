# base.py : the pieces every frame of the two slides is built from

`slide\base.py` holds the three fractals and every piece that is drawn. A frame is made by calling pieces one after
the other on one picture; what is called later lies on top. Nothing here knows about steps or frame numbers.

    import sys; sys.path.insert(0, r'...\slide')      # from s2\ or s3\: os.path.join(HERE, '..')
    import base as B

    img = B.frame()                    # empty frame, white, drawn at twice the size (1920 x 1200, RGBA)
    v = B.view2(0)                     # where things go in the picture: the Basilica, slide 2's view
    B.plate(img, v)
    B.spot(img, v, B.F[0]['spot'])
    B.finish(img, r'...\f_000.png')    # made smaller to 960 x 600 (RGB) and saved; returns the small picture

Run `python base.py` to draw `looks\base_0.png`, `base_1.png`, `base_3.png` (the six pictures of the two stills per
fractal, upper row slide 2, lower row slide 3). `python base.py 1 --time` draws one fractal and times every piece.
`basework\example.py` holds every example of this file as it stands here and runs (`python basework\example.py 1`).

## The numbers

- **Frame: 960 x 600**, every frame of both slides and all fractals (`B.SIZE`). Drawn at twice the size (`B.SS = 2`).
  With this size the Basilica is drawn at the stills' own scale (328 picture points to a unit; its window is
  866 x 564 points, the size of one picture of a still).
- The lowered eye: `B.EYE_LOW = 38` degrees above the plate. Straight above: 90.
- One table at the top of base.py, `B.FRACTALS` (also `B.F`), one row per fractal `k` in `B.K_ALL = (0, 1, 3)`:

      k  name      c                      colours  points/unit  angle  window (across from..to, deep from..to)   fades        spot            height  higher  cut
      0  Basilica  -1                     2        328.00       0      -1.72..0.92,     -0.86..0.86               right 0.26   (0.24, 0.08)    0.20    0.46    0.60
      1  Rabbit    -0.122561+0.744862i    3        381.09       230    -1.3613..0.9111, -0.74..0.74               right 0.223  (0.62, -0.54)   0.18    0.414   0.54
      3  Twisted   0.255+0.555i           4        380.04       240    -1.3199..0.9588, -0.742..0.742             right 0.2237 (0.43, -0.64)   0.10    0.23    0.30

  Read them as `B.F[k]['spot']` (a complex number), `['height']`, `['higher']`, `['cut']`, `['c']`, `['name']`.
  `spot` is a place of the fractal's own plane (before the plate is rotated); every piece takes places of that kind.
  On the picture: the circle is 131 / 137 / 76 points wide, the moved circle 40 / 201 / 110 at its narrowest.
- The spot, its height, the angle and the window of the Rabbit and Twisted come from `basework\search.py`
  (what it printed: `basework\search_result.txt`; the rule stands at the top of the script). In both the circle lies
  in a big bulb beside the middle bulb and one iteration takes it into the middle bulb, where it is bigger.
- Bulb colours (`B.COLOURS`): grey (193, 188, 177), green (26, 144, 106), pink (197, 104, 140), brown (166, 117, 76).
  Ink (31, 35, 40). The sphere (58, 122, 204).
- The fractal's shape is worked out once (10 to 15 seconds) and kept in `cache\flat_<k>.npz`; it is worked out again
  by itself when its row in the table changes. With the cache there, loading takes 0.1 s.
- Time for one call, in thousandths of a second on a quiet machine: plate 11 (45 at a height of the eye not seen
  before), solid 220 (0.8 s the first time in a process), ball 20, every other piece about 8, finish 25 without
  saving. A whole frame stays under half a second.

## Views

Every piece takes the picture and a view. A view says which fractal, how high the eye is and where the window's
middle stands in the frame. That place is the same for every height of the eye, so the plate's middle stays put
while the eye comes down.

    B.view2(k)             slide 2: the lowered eye; the window's middle stands lower in the frame, so that the solid
                           and the strokes above it have room (the same view for every frame of slide 2)
    B.view3(k, el=38)      slide 3: el = 90 from straight above, 38 the lowered eye, anything between on the way down;
                           the window's middle is the frame's middle (480, 300)
    B.View(k, el, mid)     any other placing: mid = (x, y) of the window's middle in the finished frame

    v.at(z, up=0)          one place: the flat place z (complex), `up` units above the plate -> (x, y) in DRAWN points
    v.pts(z, up=0)         the same for an array of places -> list of (x, y), ready for ImageDraw
    v.xy(z, up=0)          the same as two arrays
    v.on_plate(a)          the step of length 1 that points at angle a ACROSS THE PICTURE (0 right, pi/2 to the back),
                           as a step of the fractal's own plane (needed because the Rabbit's and Twisted's plates are
                           rotated): z0 + h * v.on_plate(0) is the circle's rightmost place on the picture
    v.u                    drawn points to a unit;  v.pxu  finished points to a unit

Drawn points are finished points times `B.SS`. Offsets written by hand are given as `n * B.SS`.

    el = 90 + (B.EYE_LOW - 90) * B.ease(t)        # the eye on its way down, slow at both ends (t from 0 to 1)
    v = B.view3(k, el)

`B.ease(t)` is the slow-at-both-ends curve (0 -> 0, 1 -> 1).

## The pieces

`strong` is how much of a piece is there: 1 all of it, 0 nothing (for fading in and out). Every piece has it.

**`B.plate(img, v, strong=1.0)`** the flat fractal as a thin plate, each bulb in its colour, the fading end going
white. From straight above it is the flat picture; as the eye comes down its dark rim shows under it.

**`B.solid(img, v, height, strong=1.0)`** the flat fractal pushed straight up to `height` units: 0 is its upper side
alone, `B.F[k]['cut']` the still's solid. Walls shaded by the way they face, each in the colour of its bulb, a thin
dark line round the cut (the line comes in over the first 6 points of the rise). It stands on the plate's upper
side and does not draw the plate. For a rise without a jump draw the plate under it and let the plate go:

    t = 0.45                                                  # share of the rise
    B.plate(img, v, strong=max(0.0, 1 - t / 0.3))             # the plate's dark rim fades while the walls grow
    B.solid(img, v, B.F[k]['cut'] * t)

At `t = 0` this is the plate itself, at `t = 1` the still's picture 3 without its strokes.

**`B.strokes(img, v, strong=1.0, height=None)`** the short strokes with arrowheads above the solid (above the cut
unless `height` says where the solid's upper side is).

**`B.point(img, v, z, up, strong=1.0, ink=1.0)`** a point in space, `up` units above the flat place z: white dot,
dark rim. `ink` is how dark the rim is: 1 dark, 0.48 the still's faint points (the dot stays white and covers what is
behind it; `strong` makes the whole dot see-through and is for fading it away).

**`B.spot(img, v, z, strong=1.0, ink=1.0)`** a flat point: dark dot, white rim. `ink=0.4` for the faint dot left
where the spot started.

**`B.line_down(img, v, z, top, bottom=0.0, strong=1.0, ink=1.0, light=False, trim=(0, 0), dash=None)`** the dashed
line straight above the flat place z from `top` units up down to `bottom` units up. The dashes are counted from the
plate, so they stand still on the picture while either end of the line moves. `ink=0.48` the still's faint line.
`light=True`: pale with short dashes, as seen through the sphere. `trim`: finished points left free at the upper and
lower end (`trim=(B.R_POINT, B.R_SPOT)` ends the line at the rims of the two dots).

    B.line_down(img, v, z0, h, h * (1 - t))       # slide 2, step 1: grown the share t of the way down from the point
    B.line_down(img, v, z0, up)                   # ... then from the plate up to the rising second point

**`B.moved(k, z, sq=1.0, mv=1.0, about=None)`** where the flat place z (one or an array) is at a moment of one
iteration: first the square move (`sq` from 0 to 1 with `mv` 0), then the move by c (`mv` from 0 to 1 with `sq` 1).
`B.moved(k, z)` is z after one iteration, `B.moved(k, z, 0, 0)` is z. `about`: for the places of a circle, its middle
(the angle is then counted on from the middle's angle without a jump). For a single place leave it out.

    B.spot(img, v, B.moved(k, z0, sq=0.5, mv=0.0))            # the spot half way through the square move

**`B.circle(img, v, z0, size, sq=0.0, mv=0.0, strong=1.0)`** the circle round the flat place z0 as a patch of the
plane: four quarters painted alternately lighter and darker, and its rim; at the moment (`sq`, `mv`) of the
iteration. On any view (from above, tilted, between). `strong=0.32` is the still's faint copy left at the start.

    B.circle(img, v, z0, h, strong=0.32)          # the faint copy where it started
    B.circle(img, v, z0, h, sq=1.0, mv=0.5)       # the circle half way through the move by c

On its way the circle leaves the fractal and crosses white ground (it stays inside the frame for all three
fractals, also from straight above; the search made sure). During the square move the Rabbit's circle grows to 1.6
times its width and swings over the green bulb at the back; Twisted's swings round the back of the middle bulb.

**`B.ball(img, v, z0, size, strong=1.0, under=1.0)`** the sphere round the flat place z0, any size (also a few
points). `strong=1, under=1`: the still's picture 2 (the half under the plate faint, with a dashed outline).
`strong=0.20, under=0`: the still's faint sphere of picture 3. Between them: let both go evenly. What is seen through
the sphere is drawn after it, over it:

    s = 0.35 * h                                              # the point has risen to 35 % of its height
    B.ball(img, v, z0, s); B.ring(img, v, z0, s)
    B.line_down(img, v, z0, s, light=True, trim=(B.R_POINT, B.R_SPOT))
    B.spot(img, v, z0); B.point(img, v, z0, s)

Below about 12 points of height the point's dot and the spot's dot overlap and hide the sphere; that is the point
rising out of the spot.

**`B.ring(img, v, z0, size, strong=1.0)`** the circle where the sphere meets the plate, drawn over the sphere: the
far half dashed and pale, the near half dark. (The same circle as `B.circle(img, v, z0, size)`'s rim.)

**`B.arrow(img, v, a, b, strong=1.0, grown=1.0)`** a straight arrow on the plate from the flat place a to the flat
place b; `grown` is the share of its length drawn from a.

**`B.arrow_ends(k, what)`** -> (a, b), the ends of the still's arrow for the fractal's spot and height:
`'spot'` from the spot to the spot after one iteration (slide 2), `'circle'` from the circle's rim to the moved
circle's rim (slide 3).

    a, b = B.arrow_ends(k, 'circle'); B.arrow(img, v, a, b, grown=0.5)

**`B.named(img, v, name, strong=1.0)`** one of the stills' labels, placed for the view's fractal:

    's2.point'  the point            's2.higher' a higher point        's2.under'  the spot under both
    's2.spot'   the spot             's2.after'  the spot after one iteration
    's3.before' before               's3.after1' after one iteration (picture 1, from above)
    's3.point'  the point            's3.sphere' its sphere            's3.circle' the circle
    's3.after3' after one iteration (picture 3, the lowered eye)

`B.STILL_LABELS[(slide, picture)]` lists the names of each picture. A label stands where the thing it names is in
the step's last frame (the point at its height, the circle before or after the whole iteration), so show it only
then. The places are the stills' for the Basilica; for the Rabbit and Twisted they were moved to white ground
(`B.LABELS_OF`).

**`B.label(img, frm, to, text, side='l', strong=1.0)`** any label in the stills' lettering: a thin grey line from
the drawn place `frm` to the drawn place `to`, the text beside `to` (`'l'`: it begins there, `'r'`: it ends there).

**`B.s2_picture(img, v, n, labels=True)`**, **`B.s3_picture(img, v, n, labels=True)`** the whole picture n (1, 2, 3)
of a still = **the last frame of step n**, built from the pieces above in the stills' order. Read them in base.py
for the order of the pieces. Views: `B.view2(k)` for slide 2; `B.view3(k, 90)` for picture 1 of slide 3,
`B.view3(k)` for its pictures 2 and 3.

    img = B.frame(); B.s3_picture(img, B.view3(k), 2); B.finish(img, path)

Also there: `B.rim(v, z0, size, n)` (places on the circle, counted by their direction across the picture),
`B.moved_width(k, z0, size)`, `B.is_inside(k, z)`, `B.shape(k)` (the grid: where the fractal is, the colour number of
every bulb), `B.stroke_places(k)`, `B.faint(colour, strong)`, `B.font(px, bold)`, `B.R_POINT`, `B.R_SPOT` (the dots'
sizes in finished points), `B.INK`, `B.WHITE`, `B.GREY`, `B.LIGHT`.

## Step 0 of each slide

    slide 2, step 0:   B.plate(img, v); B.point(img, v, z0, h); B.named(img, v, 's2.point')        with v = B.view2(k)
    slide 3, step 0:   B.plate(img, v); B.circle(img, v, z0, h)                                    with v = B.view3(k, 90)

## Where this differs from the stills, and what to know

- The label "the spot after one iteration" (slide 2) ends above the moved spot, a little to its right, instead of
  to its left: at the still's place its first letters would lie outside the 960 points of the frame.
- In the still's picture 2 of slide 2 both spots are dark; `B.s2_picture(img, v, 2)` draws them so. A faint dot at
  the start is `B.spot(img, v, z0, ink=0.4)`.
- The fading end of the plate seen from straight above fades a little faster than in the still's picture 1 (the
  same fading as the tilted plate's, so that nothing changes while the eye comes down).
- Twisted's bulbs are narrow: its circle is 76 points wide (the Basilica's 131), its point stands 30 points above
  the spot and the higher point 69. All of it reads, but it is small.
- The plate, the solid and the fading work for an end that fades to the left or right only.
