# 3D Mandelbrot Exploration

A search for the right way to carry the flat rule z → z² + c into three dimensions, and the tool built to look at
every attempt: the **3D Squaring Lab**, one web page that uses no libraries.

The starting point was Kučera, "New Generalizations of Quadratic Julia Sets to 3D" (sphere inversions in place of
squaring). The paper's text is not in this repository.

**[docs/vision.md](docs/vision.md)** says what the finished fractal should look like, how a rule is judged, what has
come closest and what is known not to work. No rule passes yet.

## The lab

`squaring-lab.html` is the built page. It holds:

- an **Approach** list: the 3D rules that were tried and kept, each as its own entry;
- a **Custom approach**: a rule put together on the page from steps (lengths and angles, rotations about any axis,
  sphere inversions, mirrors and folds, quaternions, matrices, adding c, single operations of arithmetic, and
  formulas of one's own). A length is measured straight, the Manhattan way (|x| + |y| + |z|) or by its largest
  part, or in the twin of either of those that leaves the flat cut as it is, and a sphere inversion moves every point, or only the points on one side of its sphere. A rule has three sections: steps taken once before the iterations, the steps of every
  iteration, and steps taken once after the last iteration. A step that moves a point works on the point z, on
  c, or on a point the rule has named, in whichever section it stands, and a change of c lasts for the rest of
  the orbit. A formula has the length and the two angles of every point, written after the point, as in `z.phi` and `c.phi`,
  and its box wraps and grows with its text. A step can name a function of the rule's own, with a name, the
  names of what it is given and a formula, and every step after it can call that function in its formulas. A step can find the middle body's side pinch point for a c, and a point that a step names `colours` is the one the colours follow. A step can be switched off, moved, made another kind where it stands, saved with its settings under a name to be
  added again from the list of steps, or broken down: a
  block into its formulas, a formula into its single operations. Steps that stand next to each other can be
  selected, with a Shift-click for a run or a Ctrl-click one by one, and saved under a name as one step that holds
  them. It is moved, switched, played and added again as one, it can be opened to change the steps inside, and
  breaking it down sets them free. The rule works out the same with it or without. The list of steps can be searched, and its groups shut. A bar under the picture plays the steps,
  iteration by iteration from the first or straight through them all, in the picture itself, at three speeds, with dots that show where the
  steps carry the solid's points and guides for the step on show: its axis, plane, sphere or arrow, and the way
  one ringed dot takes through it. A step that moves no point shows the value it works out for that dot. The
  steps taken once are played at the two ends. A point is thrown out when an iteration is done and it lies beyond
  the bailout radius: the dots and the surface both change then, and not in the middle of a step. The dots and the
  surface can each be drawn fainter. A step that is switched off can still be played, to see what it
  would do where it stands: the rule stays without it. A dot of a Mandelbrot picture is drawn on its own c until its
  first iteration, which only puts it there, is done, so a step that changes c before the iterations moves the
  dots. A step that works on c anywhere else, or on a named point, shows that point of the ringed dot as a
  ring of its own. The play has the choices of the Learn tab: dots, the surface or both; how many dots there are, where they start (a
  full grid, level sheets, shells) and how far out; what their colours say; whose orbits are drawn; and whether
  new dots come in for those thrown out. A rule can be saved under a name and loaded again, and the Mandelbrot
  and the Julia picture stand side by side, or the one that is chosen stands alone.
  Every approach of the list but three can be loaded as steps (`13-custom-rules.js`), each giving that approach's
  own numbers, and its own picture with the bailout radius at 64. Two approaches draw their picture from several
  orbits at once, and their steps follow one of those orbits. The three left out need lines traced from the Julia
  set on show, or the width of its middle body, which steps cannot work out;
- a 3D view and a 2D view (the flat cut), cuts, colours, presets, and export of pictures and 3D models. On a wide
  window the picture's lower and right edges can be dragged to set its size. The camera takes the picture's new
  shape, so nothing is stretched, and the room that is freed goes to the controls, or in the custom approach to
  the steps, which then stand beside the picture;
- **Balls on balls**, a picture made only of slides by whole numbers and sphere inversions. It has no c and is not
  the goal, but its placement and spacing of bodies is the look the 3D basilica should have;
- a **Learn** tab that plays one step of a rule move by move, for one point or for a whole shape.

## The Mandelbulb ray tracer

`mandelbulb-raytracer.html` is a page of its own: one file, no build step and no libraries. Open it from disk. It
ray-traces a 3D fractal on the graphics card (WebGL 2), and it does not share code with the lab.

**The pictures**

- **Mandelbrot**, **Julia**, or both **side by side** (the page opens side by side). The cameras move together
  ("Move both views together", on to begin with) or each on its own.
- The **xy grid** and the **x, y, z axes** with numbers. z is up; the top view (the one the page opens with) looks
  down onto the xy plane with x to the right. Buttons: Top, Side, End, Angled, Reset view (keys T, S, E, A, R).
- Drag turns, Shift-drag or right-drag slides, the wheel zooms, **a click zooms in on the place under it** and
  Shift-click zooms out.
- **c is a yellow dot on the Mandelbrot picture, and the dot is dragged.** "Pick c on the Mandelbrot" shows or hides
  it. While it is held, the solid above its height is taken away, so the flat picture at that height shows and the dot
  stays at its height (the wheel raises or lowers it by the chosen increment). Held still for 3 seconds the view
  grows about it, again and again up to a limit; on letting go a "Reset view" button stands above the pointer for 3
  seconds. Alt-click brings the dot to the pointer.
- Colour **by bulb** (the default): in the Mandelbrot picture the length of the cycle a place settles on; in the
  Julia picture the point of c's cycle a place is drawn to, and for a c that has no cycle (a c off the flat page, a
  c outside the solid) the step at which the place's path comes nearest 0. Also by path, by height, by the way the
  surface faces, plain.
- A **cut** across x, y or z. A cut face is drawn flat: one brightness and a dark line along its edge, so it cannot
  be mistaken for the lit surface.
- Every slider of a place (c, the quaternion's slice, a formula's numbers) has an **increment** beside it.
- While the dot is held the **Julia picture is cut flat as well**, at the height of the cut across z if one is set,
  else at 0, so both flat pictures are seen while c moves.
- The two **panels** (settings, formula) are dragged by their title to any edge of the window; a blue bar shows where
  a panel will land, and several panels share an edge. A panel is **made wider or narrower by its inner edge**; it
  keeps one size for each edge it has stood at, and the pictures keep a least size. The line between the two
  pictures is dragged as well, and "One above the other" (View) stacks them. Double-click an edge for its first size.
- Each picture has a **Reset view** button of its own (both pictures follow while the cameras are linked).
- A section opens and shuts **gradually**, and a thin **bar** on a picture runs while its shader is compiled, while
  the lines of a c are drawn and while the picture is drawn; the page does not stand still for any of the three.
- The row "Save picture, Copy link, Reset everything" stays at the foot of the settings. "Copy link" gives an
  address that opens the page with the same settings, formula, panels, sizes and view.

**The formula is a list of nodes**

The formula panel shows the chosen formula as numbered nodes in three lists: before the iterations, every iteration,
and after the last iteration (the three open with a click; they are shut to begin with, and so is every group). The
numbers are the order they run in. On top of the panel stand the **formula list** and the **list of known Julia
sets**, the same two as in the settings. The formula list has three parts: existing formulas (Custom stands with
them), attempts we are working on (Inflated), attempts we have discarded (Blank, Version 1, Version 2, Balloons
from c's bulb); "Filed under" moves an attempt from one of its two parts to the other.

- A node is **one operation**: `out = a (op) b`. The operations: the arithmetic, the usual functions, yes-or-no
  (less than, and, or, not, pick), and those of points (dot, cross, unit, a point from parts). A node shows its own
  math and, under it, a note in full on what that node itself makes. A number is typed in the node that uses it.
- A name that another node made is underlined with dots: a click on it opens the list at the node that made it (the
  last one before, or in an iteration the last one of the round before).
- The variables: `z`, `c`, `p` (the place of the picture), `k` (the Julia picture's c), and any name written into a
  node's "out" field, which makes a variable of its own. A part of a point is read or written: `z.x`, `z.y`, `z.z`,
  `z.w`, `z.magnitude`, `z.rho`, `z.theta`, `z.phi`, `z.polar`. `i` is the iteration, `julia` is 1 in the Julia picture.
- A **slider** node is a named number with its range and increment. Moving it does not compile anything.
- A **group** node is a named step made of nodes ("Raise the point to the power"). Choose nodes by their number
  badges (Shift: a run) and press "Merge into one node"; Split takes a group apart. A node flagged inside a group
  shows while the group is closed (the node that holds a number that is changed often), and a closed group says how
  many nodes are inside it: "this is 1 of the 7 nodes in this group: show all".
- **Complex arithmetic** (square, multiply, divide, power, conjugate, exponential) are groups of plain nodes.
- A **custom math** node is a box of lines `name = expression`, any operation, any variable. The formulas the page
  brings do not use it: they are plain nodes in groups.
- A node is dragged by its number to any place of any list or group. A node shows its essential fields; "⋯" (or "All
  options") shows the rest: the operation, every operand, the note, move, delete.
- The **player** at the top of the panel runs the picture through the iterations, from 0 to the most.
- The formulas: the Mandelbulb (power; burning ship and tricorn are two nodes to switch on), the Mandelbulb with its
  angle from the z axis, **the Mandelbulb at power 2 in plain arithmetic** (below), the quaternion z·z + c,
  **Custom**, which is a box of GLSL in place of nodes, **Inflated** (below), and the discarded Blank (only z + c),
  **Version 1**, **Version 2** and **Balloons from c's bulb** (below).

**The Mandelbulb at power 2 in plain arithmetic** is the Mandelbulb with no angle in it, 18 nodes in the three steps
of Version 1, so that the two are read side by side: the point is turned about the z axis onto the upright half page
(rho, h), it is squared there as rho + i·h, and it is turned back by twice its angle (the direction (x, y)/rho,
squared). In one line: x + i·y ← (x + i·y)² · (1 − h²/rho²), h ← 2·rho·h. Version 1 beside the flat page is
x + i·y ← (x + i·y)², h ← 2·rho·h + h·|h|: the same to the first order of the height. Checked against the Mandelbulb
with angles on 8 planes of 240 × 240 places (Julia −1, Rabbit, and the Mandelbrot picture): 46, 71 and 123 places
differ of 27,829, 14,544 and 15,824 kept, all at the rim.

**Inflated** is z·z + c with a height: one formula for both pictures, with only the start different (Mandelbrot:
z = 0, c = the place, its height too; Julia: z = the place, c = the picked c). 22 nodes an iteration, of ×, +, − and
√, in four steps: t is worked out (a group of 12 nodes), the flat part is squared, the height is multiplied by t, c
is added. No test, no fold, no table, nothing looked up, no number to set, and no node asks which picture it is in.

- **The formula.** x + i·y ← (x + i·y)² + c, h ← h·t + (the height of c), with t = √(2·a + (r − a)²). a = |x + i·y|
  is how far the shadow of the point is from 0, r = √(a² + h²) how far the point is from 0 in space. The flat part
  goes as the flat formula says, whatever the height.
- **For c = 0 the solid is exactly the ball of radius 1** (c = 0 is "Disc (0)" in the list of Julia sets). On that
  ball r is 1, so t² is 2·a + (1 − a)² = 1 + a², and a point of the ball lands on the ball: h²·(1 + a²) + a⁴ is 1
  when h² is 1 − a².
- **Every edge comes down to 0, so the bulbs stand apart.** At a small height t is √(2·a), the square root of how
  much the step stretches the page there (2·a). A small height at an edge is carried away as the page is, only
  slower, and leaves. Basilica, by the rule in plain numbers, 300 rounds: 0.705 high over 0, 0.497 over −1, 0.006
  where those two bulbs meet. The Rabbit is 0.61 high, c = (0.28, 0.53) 0.56.
- **What that settles.** The shadow of the solid and its cut at height 0 are the flat fractal, in both pictures
  (the Mandelbulb has material round its cut). A higher place leaves sooner, since the height after a round grows
  with the height before it: one top over every place, no overhang.
- **Its Mandelbrot picture.** Over c = 0 the height goes h ← h·|h| + (the height of the place), the flat formula on
  the real line: the solid is exactly a quarter high there, as the flat Mandelbrot set ends at a quarter. 0.10 over
  0.2, 0.054 over −0.5, 0.002 where the heart and the disc meet, 0.073 over −1, 0.039 over the Rabbit's c.
- **Its flaw: a small bulb is taller than it is wide.** The height over the middle of a bulb is the square root of
  the bulb's size (its conformal radius, which for a round bulb is its radius). Bulbs of the Basilica, size and
  height: 0.496 and 0.705 (the bulb round 0), 0.246 and 0.497 (round −1), 0.087 and 0.295 (round 1.414), 0.068 and
  0.260 (round 0.644·i), 0.028 and 0.167 (round 1.554): the square roots are 0.704, 0.496, 0.295, 0.261, 0.167. The
  square root of a small number is more than the number. Away from the middles the square of the height is 0.90 of
  the size in the mean on the Basilica (0.87 on the Rabbit, 0.84 for c = (0.28, 0.53)), never under 0.81.
  The cause: a ball over a disc of radius S is √(2·S·e) high at a place e inside the rim. The rule reads its point
  and not the bulb the point is in, so it has no S. The ball for c = 0 fixes S at 1 for every bulb: each bulb is
  topped as the rim of the ball of radius 1 is.
- **No rule of this kind mends that and keeps the ball.** Take a place 1 from 0 with a very small height. For c = 0
  that is the rim of the ball: a step moves the shadow twice as far in from the rim, and √(2·e) is then √2 times
  what it was, so the height has to grow √2 times. For c = −1 the place −1, as far from 0, is the middle of a bulb
  that the step lays onto the bulb round 0 and enlarges 2 times round that middle: in proportion the height has to
  grow 2 times. The same distance from 0 and the same height, and two factors asked for. A rule that reads the
  point alone has one.
- **Its two neighbours**, each one node away. t = √(2·a² + h²) squares the distance of the point from 0 in space:
  the ball for c = 0, and every other solid stands with upright walls and is not pinched where bulbs meet (Basilica
  0.67 over 0, 0.45 over −1, 0.49 where they meet). t = √(4·a² + h²) stretches a small height as much as the page:
  a dome on every bulb, as high over the middle as the bulb is large (Basilica 0.496 and 0.246, 0 where the bulbs
  meet; at 3,419 random places of the bulb round 0 the height is 0.985 of the conformal radius in the mean), all
  bulbs in proportion, and for c = 0 the dome is h = 1 − a², with a rim that slopes 2 to 1 where the ball's is
  upright. The height of Inflated is close to the square root of that dome's.
- **A point on top** over the middle of a bulb the orbit passes 0 in, as over 0 in the Mandelbrot picture: √(2·a)
  has a corner at a = 0. For c = 0 the corner is not there (r is 1 on the ball).
- **Drawn by walking to the solid** in both pictures: no estimate knows its height.

**Balloons from c's bulb (looked up, not iterated)**, discarded, is what Inflated was before: a balloon on every bulb
of the Mandelbrot set, exact, but not by z·z + c started at 0. The height is not iterated: it is set once against a
ball that a search finds (one operation before the iterations), and a round only squares the result (h ← h·|h|).
With the same nodes started the Julia way the flat Julia set stands as a slab.

- **A bulb is tested whole.** A place cannot be tested by the disc under it exactly: a circle squared and moved is no
  circle, and to carry its true shape takes twice the numbers every round (16 million after 24). But every bulb of the
  Mandelbrot set has a measure of its own in which it is exactly a round disc of radius 1: mu(c), how much one turn
  of c's cycle shrinks what lies beside it (the product of 2·z over the cycle). mu is 0 at the bulb's middle and 1
  long all along its edge. A round disc blown up is a ball, so the height h over c lies in the ball of c's bulb when
  |mu|² + (h·|dmu/dc|)² ≤ 1, |dmu/dc| being how many times larger the bulb's measure is than the picture's at c.
- **The operation "bulb"** finds mu without waiting for the cycle (a path closes in on it slowly near an edge): the
  lengths at which the path of 0 comes nearer 0 than ever before are tried in turn, Newton's method finds the point
  of a cycle of that length, and the first cycle that shrinks is c's. It also gives how far the ball's surface is at
  least, which the formula hands to the walk along a ray as the number `gap`, and the point of c's cycle nearest 0:
  in the Mandelbrot picture the flat part starts there and not at 0 (a group of its own, for the colours only), so
  the colours tell the bulbs apart right up to their edges. Cycles as long as the iterations are found: with 24, of
  36,356 places of a grid that stay for 20,000 rounds 36,234 lie in a bulb it finds, and none it finds leaves. In
  single precision the heights differ by 0.000004 at most.
- **Its Mandelbrot picture: a balloon on every bulb.** Every place is a c of its own, so the ball changes from place
  to place. The disc at −1 has mu = 4·(c + 1): its balloon is exactly the ball of radius a quarter. The heart has
  mu = 1 − √(1 − 4c): half high over 0 and 0.65 at its highest, at c = −0.31. The bulbs of cycle 3 are 0.094 high,
  of cycle 4 0.059, of cycle 5 0.039. Every edge comes down to 0 as a ball's does. Against the rule in plain numbers,
  from above: all 1,702 places over a bulb are met, 99 in 100 within 0.001 of the rule's height (a quarter of a
  pixel), the worst 0.0023; zoomed in five times on the bulbs of the top, 2,711 of 2,712, 99 in 100 within 0.0004.
- **Its Julia picture: a slab.** c is one c for the whole picture, so every place of the flat Julia set is set against
  the same ball at the same spot, and only the height tells places apart: the flat Julia set stands with upright
  walls, as thick as the Mandelbrot picture's balloon is high over that c (c = 0: 0.5, a drum and not a ball; the
  Basilica 0.25; the Rabbit 0.094; a c in no bulb: nothing). So the Mandelbrot picture is the map of the Julia
  pictures, of how thick each is. What a balloon on a bulb of a Julia set needs is where in that bulb a place lies,
  and the formula never asks it: mu says where c lies in its bulb of the Mandelbrot set.
- **Drawn by walking to the solid** in both pictures: the slab's walls are upright, and no estimate knows the
  height of a balloon.

**Version 1** is the rule of `learning-tool/site_formula/clean.html` (tag `formula-v1`) as nodes: the point lies down
beside the nearest of three pages, it is squared and the height with it, and a point laid down beyond a line's end
stands up again.

- **The lines of c are worked out for every c**, by the earlier page's own code (carried into this page, run in a
  worker): the spine, straight or bent, where the spine and the arm end, the opening, and for a c off the real line
  the map of the partings. The node "The lines of c" gives them as read-only numbers (`ex`, `ey`, `L`, `A`, `qcos`,
  `qsin`, `line`, `ends`, `parted`, `reach`, `lim`, `same`), and four nodes read c's tables: to the spine's own
  coordinates and back, beyond which parting a place lies, the opening at a place. Everything else is plain nodes.
- A c that is moved has **straightened lines at once** (half a millisecond) and its own lines some 0.2 to 0.5 s later;
  the picture says "drawing c's lines…" in between. The last four c are kept.
- Checked: for the Basilica, San Marco and the Rabbit the page keeps the same places as the earlier page's own shader
  (3 cuts of 160 × 160, 0 places differ), and for eight c (straight spine, bent spine with partings, no lines) the
  same places as a port of the earlier rule (9 slices each, at most 1 place of 90,000 or more differs).
- **Its Mandelbrot picture.** c is flat in this rule, so a place of space cannot be a c. A place belongs to the solid
  if it lies in the Julia solid of the c straight under it: on the flat page that is the Mandelbrot set. Each place
  needs the lines of its own c, and a shader cannot hold the tables of a million c, so the picture reads
  **straightened lines** from a table of 1024 × 1024 places of the plane (a chord for the spine, cones in place of
  the partings, one opening a side). Over the cardioid (no lines) the picture is the rule itself; over the bulbs it is
  near it: along 19 columns over bulbs a fifth of the kept places differ from the Julia solid's, least in the middle
  of a bulb and most at its edge. Switch the group "The Mandelbrot picture" off for the other reading: 0 followed
  with the place as c, its height added every round.
- A link saved with the earlier Version 1 (four sliders for the lines) opens with this one.

**Version 2** is Version 1 written short, for every c: 79 plain nodes an iteration where Version 1 has 193.

- A point lies down by two **folds**, and a fold is a quarter turn that is made or not. Of y and the height, the larger
  is the second part of a number and the smaller goes on (a fold about the spine). Of x and what went on, the larger
  is the first part and the smaller is the thickness s (a fold about what stands across). The number is squared, and
  s ← s·(2·|a + i·b| + |s|).
- **x and y are measured from c's own lines**, as Version 1 measures them: along the spine of the middle bulb and to
  its left. The rule needs two things of c that no arithmetic on a point gives: where the spine lies (it is bent for
  most c), and where the middle bulb ends and its neighbours begin. So a fold is kept only where c's lines let it:
  by the partings where c has them (the point and its new place are looked up, and the new place must measure back to
  where it was laid), else by the cone at the end of the line the fold turns about.
- Left out of Version 1: the opening of the quarter, the standing up again, and of its checks on the partings the two
  places on the way, the reach and the limit of the map.
- **Checked against Version 1 place by place** (32 levels of 160 × 160, 40 rounds) for fourteen c: the Rabbit,
  (0.28, 0.53), (−0.504, 0.563), (−1.1, 0.1), (−0.9, 0.2), (−0.2, 0.75), (−0.05, 0.8), (−0.1565, 1.0323), (0, 0.7),
  −1, −0.75, −1.31, −1.754878 and 0.2. Against Version 1 without its opening 0.0% of the solid differs for thirteen of
  them and 0.3% for (−0.504, 0.563). Against the whole of Version 1 it differs by the opening alone: nothing to 8.2%.
- **On the real line** the spine is the real line, nothing ends a fold, and the two folds are five mirrors: |x|, |y|,
  |h|, and the planes |y| = |h| and |x| = |what went on|. Then mirror, mirror, square is the whole rule.
- The first Version 2 had no lines of c: its pages stood on the real line whatever c was, and for the Rabbit it kept
  three times the places of Version 1, a lump. Straight lines in c's direction with cones are right in the middle of
  a bulb (Rabbit: 3.8% from Version 1) and wrong towards its edge ((−0.9, 0.2): 106%), where the spine bends.
- Its Mandelbrot picture is read as Version 1's, with the same table of straightened lines: a place is tested in the
  Julia solid of the c straight under it. With that group off, 0 is followed with the place as c.
- A link saved with the first Version 2 opens with this one.

**How much work a picture is** (Quality)

- **Points**: the pictures that show have a set number of points together (0.6 million to begin with), however large
  the window is, and each is stretched to fit. The work of a picture goes with its points, so a large window or a
  sharp screen is no slower than a small one. "As many as the screen has" follows the window as before.
- **The sharp picture is drawn twice**: first with one ray a point, so all of it is there in a fifth of the time,
  then with the rays of "Smoothing". The line under the picture says "drawing" and then "smoothing".
- **The picture that shows while the view moves** is fitted to the time it takes: one that was too slow is made
  smaller at once, by as much as it was too slow (down to a sixteenth of the side), and it grows again when it is in
  time. Zoomed far in, every ray meets the solid and every point is more work; the small picture then gets smaller
  and the view still moves.
- Measured on one view zoomed far in, both pictures, in a window of 1920 × 1080, drawn on the processor (so the
  seconds are the work): before, 1.68 million points and 336 s to the one sharp picture. Now 0.6 million points, the
  whole picture after 29 s and smoothed after 138 s, and the same on a screen with twice the points a side (where it
  was 6.7 million points before).

**How a ray finds the surface** (Quality, "Surface found")

- By the stretch along the radius: the usual Mandelbulb distance estimate, measured for any formula (every iteration
  is done for the place and for the place pushed a thousandth outward). Fast.
- By three neighbours: the full estimate. Twice the work, and it shows the tears of a formula.
- By walking to the solid itself: no estimate is trusted; a ray stops where a path first stays. Versions 1 and 2
  need this, since the rule tears space and an estimate is wrong beside a tear, and so does Inflated, whose height
  is no distance an estimate knows (the discarded Balloons from c's bulb says itself how long a step may be, in the
  number `gap`). More steps a ray.
- "As the formula needs" (the default) takes the walk for Inflated, Version 1, Version 2 and Balloons from c's bulb,
  and the radius elsewhere.

## Building and checking

    python build.py          # joins src/ into squaring-lab.html and dist/preview.html
    python tools/smoke.py    # draws every approach as a Julia set and as a Mandelbrot set; fails on any page error

`squaring-lab.html` is the page as it is published: the host supplies the document around it. To open the lab from
disk, use `dist/preview.html`, the same page inside a complete document.

`tools/compare.py` draws a fixed set of views before and after a change and lists the ones that differ. The page
draws the same picture every time, so any difference is a real change.

`tools/shot.py` drives the page from the command line or from Python: it runs JavaScript in it, waits for the
picture, and saves screenshots. The tools need Chrome or Edge and nothing else.

## Layout

| Path | What it is |
| --- | --- |
| `src/` | The lab's source: `head.html`, `body.html`, `css/*.css`, `js/*.js` |
| `build.py` | Joins `src/` into one page |
| `squaring-lab.html` | The built page |
| `docs/` | `vision.md`: the goal, the tests, and the state of the search. `img/`: its pictures |
| `tools/` | `smoke.py`, `compare.py` and `shot.py` |
| `mandelbulb-raytracer.html` | The Mandelbulb ray tracer: a page of its own, written by hand, not built from `src/` |
| `learning-tool/` | The scripts that build the learning tool, a page that tells step by step how a flat fractal is grown into a 3D shape. Its own `README.md` says what is there and how to build it |

All JavaScript files are joined into one function scope in file-name order, so the number at the front of a file
name is its place in the page. Only `90-boot.js` runs code when the page loads. Each 3D rule is one entry in
`src/js/10-approaches.js`. `09-lines.js` finds, for the Julia set on show, the line through the middle of each of
its bodies, for the two entries that fold about such lines, and the middle body's two pinch points from c alone, for
the entry that folds between them. From those the entry that lays its line square to the middle body's side pinch
points finds that line (`twSideAt` in `10-approaches.js`), and so does the custom approach's `side( )`. The entry that lays its line along the long way of the set finds it by measuring (`twLongAt`), and the custom approach's `longway( )` gives the same line. The entry that folds the bulb on top alone traces, for the Julia set on show, the two outside rays that end on the next body's far pinch point (`twWakeAt`), and the custom approach's `beyond( )` and `curves( )` read the same rays. For the same set it measures how far the two skins miss each other behind the change of sign (`twSeamAt`), which the custom approach's `seam( )` gives too. With a c that has a height, an orbit of that entry in a Julia picture takes a share of the height that falls step by step (`twBudHigh`, and the shader text `GL_TWINSBUD_HIGH`); the custom approach keeps the same share as a number of its rule, and its `julia( )` says whether a c is the one c of a Julia picture. The entry that is the formula alone finds and measures nothing: its line stands at half the angle of c plus 90°, worked out from c in its shader text (`GL_TWINSALONE`) and in `twAloneAngle`. The entry that lays the top on the far tip works its direction out from c as well, by following the middle point 0 until it comes back to the middle body (`twTipAngle`, and `GL_TRIP` in the shader), and the custom approach's `roundtrip( )` gives the same direction. Three more entries square as that one does, each about a direction of its own: towards the nearer fixed point of the flat rule (`twNearAngle`, and the custom approach's `nearfixed( )`), at half the angle of c plus 90°, and along the x-axis. One entry lays its two points side by side across a line at half the angle of c plus 90°, and has a dial that rotates that line by hand (`twHandAxis`, and `GL_TWINSHAND` in the shader). The custom approach is the one entry whose rule is written on the page: `12-custom.js`
reads its steps into shader text and into the same rule in JavaScript, and `82-custom-ui.js` is its panel.

This is version 1.56. Each version is tagged, as `v1.56`.
