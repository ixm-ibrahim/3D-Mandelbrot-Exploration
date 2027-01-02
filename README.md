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
- **The dot moves in one of two planes**, swapped by the button beside "Pick c on the Mandelbrot": "Plane: flat
  (x, y)" changes c's x and y at c's own z, "Plane: upright (x, z)" changes c's x and z at c's own y (the solid is
  then taken away in front of that plane, and the wheel moves c across it). **"Swap y and z of c"** (Julia) lays a
  c of the flat page onto the upright page and back: the Rabbit's c becomes the upright Rabbit's.
- **While a cut is set, the dot moves in the plane of the cut** (since 1 January 2027; the user: "can you have it
  that dragging the c dot goes on the plane that is sliced by the 'cut' section?"). Across x: c's y and z change
  and c's x is the cut's place; across y: x and z; across z: x and y. The dot moves over the cut face, the button
  reads "Plane: the cut across y", the set cut stays as it is while the dot is held, and the wheel moves the dot
  and the cut together. With no cut the two planes above hold (`dotPlane()`).
- Colour **by bulb** (the default): in the Mandelbrot picture the length of the cycle a place settles on; in the
  Julia picture the point of c's cycle a place is drawn to, and for a c that has no cycle (a c off the flat page, a
  c outside the solid) the step at which the place's path comes nearest 0. Also by path, by height, by the way the
  surface faces, plain.
- A **cut** across x, y or z, chosen by four buttons (Nothing, Across x, Across y, Across z). A cut face is drawn flat: one brightness and a dark line along its edge, so it cannot
  be mistaken for the lit surface. Across x and across z the solid beyond the plane goes (towards +x, towards +z).
  **Across y the near side goes** (towards −y, where the side view and the first view look from), since 1 January
  2027, so the upright picture shows without turning the view; "Take the other side away" swaps the side.
- Every slider of a place (c, the quaternion's slice, a formula's numbers) has an **increment** beside it.
- While the dot is held and no cut is set, the **Julia picture is cut as well**, in the plane the dot moves in, at
  0, so both pictures are seen while c moves. With a cut set, both pictures keep that cut.
- The two **panels** (settings, formula) are dragged by their title to any edge of the window; a blue bar shows where
  a panel will land, and several panels share an edge. A panel is **made wider or narrower by its inner edge**; it
  keeps one size for each edge it has stood at, and the pictures keep a least size. The line between the two
  pictures is dragged as well, and "One above the other" (View) stacks them. Double-click an edge for its first size.
- Each picture has a **Reset view** button of its own (both pictures follow while the cameras are linked).
- A section opens and shuts **gradually**, and a thin **bar** on a picture runs while its shader is compiled, while
  the lines of a c are drawn and while the picture is drawn; the page does not stand still for any of the three.
- The row "Save picture, Copy link, Reset everything" stays at the foot of the settings. "Copy link" gives an
  address that opens the page with the same settings, formula, panels, sizes and view.
- **On a phone**, in a window as narrow as one, or in a window that is taller than it is wide, the two panels do
  not fit beside the pictures. The pictures stand
  on top, and a bar of three tabs at the bottom (Pictures, Settings, Formula) shows one panel at a time under them, or
  none. The tab of the panel that shows puts it away. The handle on top of the panel is dragged to give the panel more
  or less of the height. With the phone on its side the panel stands beside the pictures. The pictures stand one above
  the other or side by side, whichever draws them larger. Where the panels stand on a wide screen is left as it is.
- **With fingers:** one finger turns, two fingers slide and pinch to zoom, and **two quick taps zoom in** (one tap
  alone does nothing: a finger touches by chance). The dot is dragged as with a mouse, from a little beside it too.
  **A finger that rests on the Mandelbrot picture** for a little over half a second brings the dot under it and then carries it:
  it stands for Alt-click. The wheel has no finger for it; the sliders of c do that work. Buttons, boxes and fields
  are larger where the screen is pressed with a finger.
- A phone starts with **0.3 million points** (Quality → Points) in place of 0.6 million, because the chip that draws
  is smaller. The sharp picture comes in pieces, and how long one piece took sets the size of the next (see "No
  single draw is long" under "How much work a picture is").

**The formula is a list of nodes**

The formula panel shows the chosen formula as numbered nodes in three lists: before the iterations, every iteration,
and after the last iteration (the three open with a click; they are shut to begin with, and so is every group). The
numbers are the order they run in. On top of the panel stand the **formula list** and the **list of known Julia
sets**, the same two as in the settings. In both places the formula list is let down by a click on the formula's
name and goes again when a formula is picked. Since 30 December it is let down **over the page**: it is drawn above
the panels and the pictures and takes no room in the panel, it is as wide as the button and as tall as the window
allows, and it opens upward where there is too little room below. A click anywhere else, Escape, or a second click
on the name puts it away. The formula list has three parts, inside the list, and each opens and shuts with a click:
existing formulas (shut to begin with; Custom stands with them), attempts we are working on (open to begin with;
since 1 January 2027 the nine the user named: Inflated, Inflated on two pages, steps 3, 9, 10, 12, 18 and 19 of
Inflated on two pages made symmetrical, and Inflated with a quarter-turned copy; step 22, added later that day,
stands under step 19, step 23 under step 22, step 24 under step 23, step 25 under step 24, step 26 under
step 25, step 27, added on 2 January, under step 26, step 28, added later that day, under step 27, and steps
29 and 30, added after that, under step 28; since the end of 2 January, on the user's word, twelve entries:
Inflated, Inflated on two pages, steps 3, 9, 10, 12, 18, 19, 22, 26 and 27, and Inflated with a quarter-turned
copy, with steps 23 to 25 and 28 to 31 among the discarded; step 32, added later on 2 January in a new session,
stands under step 27 and is the thirteenth),
attempts we have discarded
(shut to begin with; since 1 January in groups, each a container of its own inside this part that opens and shuts
with a click and is shut to begin with: **Inflated on two pages: its other steps and versions** (steps 1, 2, 4 to 8,
11, 13 to 17, 20 and 21 of Inflated on two pages made symmetrical, and Inflated on two pages without a tear),
**Inflated with vertical bulbs, and the rules built on it** (Inflated with vertical bulbs, Inflated on three pages,
Inflated with standing bodies, both steps of Inflated in each bulb's own frame, Inflated with a turned height),
**A height that pushes back or has a direction** (Height pushes back along x, Height with a direction of its own,
Round height with a direction, Round on both pages, Square with a quarter turn) and **The first attempts** (Blank,
Version 1, Version 2, Balloons from c's bulb, Inflated with heights turned round));
"Filed under" moves an attempt from one of its two parts to the other; a discarded attempt goes into its group (a
fifth group, for Inflated and Inflated with a quarter-turned copy, shows only when one of the two is filed there). In the list of known Julia sets Twisted stands above San Marco, and "Disconnected" is
c = (0.3, 0.6), which lies outside the flat Mandelbrot set (0 leaves at step 16).

- A node is **one operation**: `out = a (op) b`. The operations: the arithmetic, the usual functions, yes-or-no
  (less than, and, or, not, pick), and those of points (dot, cross, unit, a point from parts). A node shows its own
  math and, under it, a note in full on what that node itself makes. A number is typed in the node that uses it.
- A name that another node made is underlined with dots: a click on it opens the list at the node that made it (the
  last one before, or in an iteration the last one of the round before).
- The variables: `z`, `c`, `p` (the place of the picture), `k` (the Julia picture's c), and any name written into a
  node's "out" field, which makes a variable of its own. A part of a point is read or written: `z.x`, `z.y`, `z.z`,
  `z.w`, `z.magnitude`, `z.rho`, `z.theta`, `z.phi`, `z.polar`. `i` is the iteration, `julia` is 1 in the Julia picture,
  `run` is 1 in the second run of a formula that is run twice.
- A **slider** node is a named number with its range and increment. Moving it does not compile anything.
- A **group** node is a named step made of nodes ("Raise the point to the power"). Choose nodes by their number
  badges (Shift: a run) and press "Merge into one node"; Split takes a group apart. Every group, a group inside a
  group too, opens and shuts on its own with a click and is shut to begin with; a shut group says how many nodes are
  inside it.
- **Complex arithmetic** (square, multiply, divide, power, conjugate, exponential) are groups of plain nodes.
- A **custom math** node is a box of lines `name = expression`, any operation, any variable. The formulas the page
  brings do not use it: they are plain nodes in groups.
- A **Run twice** node (under "more" in the list of nodes to add) has every place asked twice, from the start to
  the last iteration: the number `run` is 0 the first time and 1 the second, and plain nodes that read it make the two
  runs differ. The place is in the solid where either run stays. Where the two runs start alike the second is not
  done.
- A node is dragged by its number to any place of any list or group. A node shows its essential fields; "⋯" (or "All
  options") shows the rest: the operation, every operand, the note, move, delete.
- The **player** at the top of the panel runs the picture through the iterations, from 0 to the most.
- The formulas: the Mandelbulb (power; burning ship and tricorn are two nodes to switch on), the Mandelbulb with its
  angle from the z axis, **the Mandelbulb at power 2 in plain arithmetic** (below), the quaternion z·z + c, the
  **Hopfbrot**, **Roundy**, **David Makin's 4D variation**, **Squarry** and the **Bristorbrot** (below),
  **Custom**, which is a box of GLSL in place of nodes, **Inflated**, **Inflated on two pages**, **Inflated with
  vertical bulbs**, **Inflated on three pages**, **Inflated with standing bodies**, **Inflated with a
  quarter-turned copy**, **Height pushes back along x**, **Height with a direction of its own**, **Round height with a direction**, **Round on both pages**
  and **Square with a quarter turn** (below), and the discarded Blank (only z + c), **Version 1**, **Version 2**, **Balloons
  from c's bulb** and **Inflated with heights turned round** (below).

**The Mandelbulb at power 2 in plain arithmetic** is the Mandelbulb with no angle in it, 18 nodes in the three steps
of Version 1, so that the two are read side by side: the point is turned about the z axis onto the upright half page
(rho, h), it is squared there as rho + i·h, and it is turned back by twice its angle (the direction (x, y)/rho,
squared). In one line: x + i·y ← (x + i·y)² · (1 − h²/rho²), h ← 2·rho·h. Version 1 beside the flat page is
x + i·y ← (x + i·y)², h ← 2·rho·h + h·|h|: the same to the first order of the height. Checked against the Mandelbulb
with angles on 8 planes of 240 × 240 places (Julia −1, Rabbit, and the Mandelbrot picture): 46, 71 and 123 places
differ of 27,829, 14,544 and 15,824 kept, all at the rim.

**Five formulas from elsewhere**, each as plain nodes; the first four have four numbers, (x, y, z, w): the
picture is the cut through them at a fourth number set by the slider "slice", and "c4" is the fourth part of the
Julia picture's c.

- **Roundy**: (x² − y² − z² − w², 2·(x·y + z·w), 2·(x·z + y·w), 2·(x·w + y·z)). **David Makin's 4D variation**: the
  same with 2·(x·z − y·w) third. **Squarry**: Roundy with 2·(x·w − y·z) fourth. **Bristorbrot** (Doug Bristor),
  three numbers: (x² − y² − z², y·(2·x − z), z·(2·x + y)). All four as written on Paul Nylander's page
  "Hypercomplex Fractals" (bugman123.com/Hypercomplex).
- **Hopfbrot**, power 2. That page describes it and gives no formula; the one here is from Oliver Knill, "The
  Hopfbrot" (arXiv 2305.17848, section 1.3). The point is two complex numbers A = x + i·y and B = z + i·w, and
  A ← (A/|A|)²·(|A|² − |B|²), B ← (B/|B|)²·2·|A|·|B|. With w = 0 its Julia picture is the Mandelbulb's at power 2.
- Squarry is drawn by walking (three neighbours), the others by the stretch along the radius.

**Inflated** is z·z + c with a height: one formula for both pictures, with only the start different (Mandelbrot:
z = 0, c = the place, its height too; Julia: z = the place, c = the picked c). 23 nodes an iteration, of ×, +, −, ÷
and √: m and r are worked out (a group of 9 nodes), the flat part is squared, the flat part is multiplied by m, the
height by 2·r·m, c is added. No test, no fold, no table, nothing looked up, and no node asks which picture it is in.

- **The square of a point (x, y, h).** a = |x + i·y| is how far the shadow of the point on the flat page is from 0,
  r = √(a² + h²) how far the point is from 0 in space, and m = (a² + h²) ÷ (a² + 2·h²): 1 on the page, ½ straight
  above 0. Then x + i·y ← (x + i·y)²·m and h ← 2·r·h·m, and c is added. The flat part is the flat square, pulled in
  the more the higher the point is.
- **In other numbers it is the plainest rule there is.** Write a point as its distance r from 0 and one complex
  number for its direction, ζ = (x + i·y) ÷ (r − h): the page is the circle |ζ| = 1, straight down is 0, straight
  up is ∞. Then Inflated is r ← r², ζ ← ζ². Checked on 200,000 random points: the two differ by 2 parts in 100
  million at most. On paper: a smooth step on ζ that keeps every angle and is the flat square on the circle
  |ζ| = 1 can only be ζ² (or ζ² with up and down swapped). So Inflated is the one rule of this kind, and a rule
  with standing bulbs has to give up keeping angles somewhere off the page, or carry more numbers.
- **For c = 0 the solid is exactly the ball of radius 1** (c = 0 is "Disc (0)" in the list of Julia sets). The
  square squares the distance of the point from 0 in space: (a²·m)² + (2·r·h·m)² is m²·(a² + 2·h²)², which is r⁴.
  By the rule in plain numbers: 1.0000 high over 0, 0.8000 over 0.6, 0.4359 over 0.9.
- **A bulb carries a balloon in proportion to its width.** Near the page m is 1 and r is a, so the height grows
  2·a times: as much as the square stretches the page there. A small ball that stands on the page lands as a ball.
  Bulbs of the Basilica, the radius of the widest disc that fits in the bulb and the height over its middle: 0.469
  and 0.511 (the bulb round 0), 0.237 and 0.262 (round −1), 0.083 and 0.093 (round 1.414), 0.067 and 0.074 (round
  0.644·i), 0.026 and 0.030 (round 1.554): 1.09 to 1.15 radii, where a ball is 1. Where two bulbs meet the solid
  comes down to 0. The Rabbit is 0.40 high over 0 and 0.16 over c.
- **The top goes to the top.** Straight above 0 the square sends (0, 0, h) to (0, 0, h·|h|). The Mandelbulb's
  square folds the top over to the far side instead; its tears and the material round its cut come from there.
- **The outline is the flat fractal by measure, not by build.** On the page (h = 0) the square is the flat square,
  so the cut at height 0 is the flat fractal. Above the page the flat part reads the height, so nothing promises
  that the shadow of the solid is the flat fractal too. Measured: of 361,632 places outside the Basilica 312 have
  solid above them, none farther than 0.001 from the flat set; of 584,280 outside the Rabbit 810, none farther
  than 0.002. They lie in the narrow clefts of the outline, which a balloon bridges. 22 of 53,434 places of the
  Basilica (122 of 71,201 of the Rabbit) have a gap in the solid above them.
- **Its Mandelbrot picture is flat.** A quarter high over 0, on a heart of radius 0.5: straight above c = 0 the
  height goes h ← h·|h| + (the height of the place), the flat formula on the line to the right of 0, where the
  flat Mandelbrot set ends at a quarter too. 0.20 over 0.2 and over −0.25, 0.10 over −0.5, 0.026 where the heart and
  the disc meet, 0.042 over −1 (the disc has radius 0.25), 0.018 over the Rabbit's c. Any square that sends the top
  to the top and squares the distance from 0 gives that quarter. The Julia balloons do not need the top to go to
  the top. Tried off the page: with the sign of the height turned at every step (h ← −2·r·h·m) the solid of a c on
  the page is the same (0 of 5,360 cells of the Basilica's differ, 0 of 3,236 of the Rabbit's), and the Mandelbrot
  picture is 1.10 high over 0, 0.130 over −1 and 0.247 over the bulb on top of the heart, whose radius is 0.094:
  too tall where this one is flat.
- **The rules it replaces left the flat part alone** and only made a height, h ← h·t. t = √(2·a + (r − a)²): the ball
  for c = 0 and every bulb pinched apart, but the height over a bulb is the square root of its size (Basilica 0.704,
  0.496, 0.295, 0.260, 0.167 over the five bulbs above: 1.5 to 6.4 radii), so a small bulb is taller than it is
  wide. t = √(2·a² + h²): the ball, and every other solid with upright walls (Basilica 0.67 over 0, 0.45 over −1,
  0.49 where they meet). t = √(4·a² + h²): a dome on every bulb in proportion, and for c = 0 the dome h = 1 − a²,
  no ball. With the flat part left alone the ball and the proportion shut each other out: 0.03 inside its rim the
  ball is 0.24 high, and a step has to multiply that height by 1.39; a bulb of the Basilica has a place as far from
  0 and as high on its balloon, and there the step has to multiply it by about 1.9.
- **Drawn by walking to the solid** in both pictures: no estimate knows its height.

**Inflated on two pages** is z·z + c with the flat fractal on two pages at once: the flat page (h = 0) and the
upright page (y = 0), which is the flat page turned a quarter about the x axis. One formula for both pictures, with
only the start different. 29 nodes an iteration, of ×, +, −, ÷ and √: r and the turn t (a group of 9 nodes), the
square (10), k (8), every part times k, c is added. No test, no fold, no table, and no node asks which picture it is
in.

- **The square of a point (x, y, h).** r = √(x² + y² + h²) is how far the point is from 0, and the turn is
  t = y·h ÷ r. Then x ← x² − y² − h², y ← 2·(x·y − t·h), h ← 2·(x·h + t·y), every part times
  k = r² ÷ √(r⁴ + 4·t²·(y² + h²)), and c is added.
- **On each page it is the flat square.** On the flat page h = 0, so t = 0 and k = 1: (x² − y², 2·x·y, 0). On the
  upright page y = 0, so t = 0 and k = 1: (x² − h², 0, 2·x·h). Measured with the rule in plain numbers: the cut of
  the Basilica's solid along the flat page and the cut along the upright page differ from the flat Basilica at 0 of
  160,000 places each; the two cuts of the Mandelbrot picture differ from the flat Mandelbrot set at 0 of 160,000
  each. The Rabbit's cut along the flat page is the flat Rabbit (0 of 160,000); its cut along the upright page is
  not (15,420 differ): the Rabbit's c has a y part, and adding it lifts a point off the upright page every round.
- **For c = 0 the solid is the ball of radius 1.** k sets the distance of the new point from 0 to r², the square of
  what it was.
- **Without the turn it is the quaternion square, and a bulb is a ring.** With t = 0 everywhere the rule is the
  quaternion's: the one square made of ×, + and − alone that is the flat square on both pages and squares the
  distance from 0. It grows a step off a page 2·x times, where the page itself grows 2·|x + i·y| times: nothing at
  all where x = 0. The Basilica's bulb at 0.644 on the y axis reaches 0.067 from its middle along the page; in the
  quaternion's solid it reaches 0.451 off the page, round the x axis as a ring. The turn swings the part (y, h)
  about the x axis, and at x = 0 it gives a step off either page the growth the page has there. The same bulb then
  reaches 0.068 off the page: a ball.
- **Every balloon is round, and bulbs stand on it.** Basilica, how far the solid reaches from the middle of a bulb
  along y, along h, and half way between the two: 0.245, 0.245, 0.234 (the bulb round −1); 0.087, 0.087, 0.084
  (round 1.414); 0.472 half way between for the bulb round 0, where the widest disc that fits in the flat bulb has
  radius 0.469. The bulb round 0 carries four bulbs round its middle: the flat page's at 0.644 on the y axis, front
  and back, and the upright page's at 0.644 on the h axis, top and bottom (over 0 the solid is 0.786 high, as far as
  the flat Basilica reaches along its upright axis). Seen from above, 15 of 7,234 places outside the flat Basilica
  have solid above them.
- **One direction on each page does not inflate. A square that is smooth along the x axis cannot avoid that; a
  square that is not smooth there can (see "What else was tried").** A square that is the flat square on both pages
  sends a small ball at +x to +x as it is. If it is smooth at −x it sends a small ball there to +x turned inside
  out: each page asks for a half turn within itself there, and the one smooth way to do both is to send every
  direction to its opposite. Somewhere between the two it must squash: this square turns 39,800 of 79,600
  directions inside out and the rest not. Here: how much a step off the page grows, over how much the
  page grows there, by the direction on the page from +x. Flat page: 1 at 0°, 1.25 at 60°, 1 at 90°, 0.25 at 120°,
  0 at 128°, −1 at 180°. Upright page: 1 at 0°, 0 at 52°, −1 at 90°, −1.25 at 120°, −1 at 180°. A bulb in the
  direction of the 0 is not a ball.
- **Not the same for a point and the point opposite it.** On the pages the square of −z is the square of z; off
  them the turn makes them differ. The Basilica's solid is therefore not quite the same left and right: 298 of 9,927
  cells of a grid differ from their mirror.
- **Its Mandelbrot picture has the flat Mandelbrot set on both pages, and a rough heart between them.** The bulb on
  top of the heart is there four times and not as a ring: at x = −0.12 the solid reaches 0.882 from the x axis
  along y and along h, and 0.660 half way between (the quaternion: 0.882 all round). The disc round −1 is a ball:
  0.288, 0.288, 0.284. The heart is not: at x = 0.2 it reaches 0.546 on the pages and 0.684 between them, and
  between the pages its skin is wisps. On a cut across the x axis at x = 0.2, 18 of 100 places of the solid have
  settled on no cycle of up to 40 points after 600 rounds (5 of 100 on a page), and seen from above 375 of 7,864
  places outside the flat Mandelbrot set have solid above them. Away from the pages the square is not the flat
  square of anything, so the orbit of 0 there has no reason to settle the way it does on a page.
- **A third page, as the Mandelbulb has it, needs a tear.** The Mandelbulb at power 2 shows the flat Basilica on all
  three planes through two axes (its three cuts differ from the flat Basilica at 0 of 90,000 places each, the cut
  across turned a quarter). Adding c pushes points off the page across, so that page holds no fractal of its own:
  it shows one because a single square lays it onto the upright page. That cannot be done whole. The flat page asks
  that (0, 1, 0) goes to (−1, 0, 0), the upright page that (0, 0, 1) goes to (−1, 0, 0) too, and a square on the
  page across doubles the quarter turn between those two points into a half turn, which ends at (+1, 0, 0). The
  Mandelbulb sends the points beside its upright axis to both: (0.001, 0, 0.7) to x = −0.49 and (0, 0.001, 0.7)
  to x = +0.49.
- **What else was tried, in plain numbers only.** A mix of two Inflated squares, one for each page, weighted by
  which page is nearer: fins half way between the pages (that cut of the Basilica has area 4.25 where the flat
  Basilica has 1.41). The quaternion with its growth off the page sharpened: a ring round every balloon. A turn
  that is also 0 half way between the pages, t = y·h·(y² − h²) ÷ ((y² + h²)·r): those two planes become pages too,
  and the bulb round 0 carries eight bulbs.
- **Tried: a square with no direction that does not inflate.** It is not smooth along the negative half of the x
  axis: it winds a small ring round that half three times round it, as Inflated winds a ring round its upright
  axis twice. It is the flat square on both pages, it turns none of 79,600 directions inside out, and a step off a
  page grows as much as the page does (1.000 at 30°, 60°, 90°, 120°, 150° and 170° on both pages). The Basilica's
  bulb at 0.644 reaches 0.067 along its page and 0.065 off it. Its Mandelbrot picture is two thin plates that
  cross: at x = −0.12 it reaches 0.882 on a page and 0.238 half way between (this square: 0.660), and the disc
  round −1 0.287 and 0.042 (this square: 0.283). Its twin, with the line on the positive half of the x axis, turns
  every direction inside out alike, and a step off a page lands on the other side of the page: the same bulbs in
  the Basilica, and a Mandelbrot picture that is too thick in places and thin in others (0.882 and 1.069 at
  x = −0.12; 0.287 and 0.130 for the disc round −1; 0.765 over the bulb on top of the heart, whose radius is
  0.094). In the squares tried, the heights that c adds pile up round a cycle when a step off the page keeps its
  side all the way round, and cancel when it changes side an odd number of times. This square does some of each,
  and the direction that does not inflate is where it changes from one to the other.
- **Drawn by walking to the solid** in both pictures: no estimate knows how far it is.

**Inflated on two pages, made symmetrical** is Inflated on two pages with seven things changed: which way its turn
goes, the line its square is done about, its height, which is a pair with a hidden number, the size of its
turn, a second line near 0 for a c on a bulb of the ball round −1, the plane the line lies in, and which way the
nearer page leans as seen along the line. Added on 29
December, at the user's request, to show what makes the solids of Inflated on two pages lopsided; changed later that
day, after the user saw that its first form kept the wrong half of the Basilica; changed once more, for the solids
off the x axis; and twice more that day, for the Mandelbrot picture. It stands right under Inflated on two pages in
the list. The fifth, sixth and seventh change are of 30 December. Pictures: `docs/img/two-pages-symmetrical.jpg` (the Basilica; its
Rabbit is the entry before the second change), `docs/img/two-pages-own-line.jpg` (off the x axis, before and after
the second change), `docs/img/two-pages-pair.jpg` (the Mandelbrot picture, before the third change and now),
`docs/img/two-pages-pair-julia.jpg` (the Julia pictures now), `docs/img/two-pages-near-line.jpg` (three bulbs on
the ball round −1, before and after the fifth change), `docs/img/two-pages-line-in-space.jpg` (the Mandelbrot
picture before and after the sixth change), `docs/img/two-pages-skin.png` (a map of the heart's skin),
`docs/img/two-pages-lean.jpg` (the Mandelbrot picture before and after the seventh change) and
`docs/img/two-pages-skin-lean.png` (the map of the skin before and after it).

- **Every step of it is an approach of its own.** Since 30 December, at the user's request, no approach in the
  tool is changed in place: a change is a new approach, right under the one it was made from, and the old one
  stays until the user says it can go. The seven changes this entry had been through were taken apart again the
  same day. It now stands in the list eight times, as **Inflated on two pages, made symmetrical, step 1** to
  **step 8**, each with a few words on what changed. Step 1 is the first form; step N + 1 is the entry after what
  the notes below call its Nth change; step 8 is the entry these notes describe as it is now. `docs/img/two-pages-steps.jpg` shows the Basilica, the Rabbit
  and the Mandelbrot picture (from the side and along the x axis, 80 rounds) for all eight. **Step 9**, added later
  the same day, has notes of its own under these.

  | Step | What changed against the step before | Where it shows |
  |---|---|---|
  | 1 | The way of the turn follows the side of 0 the point is on and the page c is nearer to | Every Julia solid has the half turn the flat set has. Basilica: stretched bulbs on top on both sides |
  | 2 | The page in the turn's way is the one the point and c together are nearer to | Basilica and San Marco: round bulbs on top and round the waist, left and right |
  | 3 | Everything is measured from c's own line, in the page c is nearer to | Rabbit, Twisted, periods 4 and 5: separate bodies laid out as the flat sets |
  | 4 | The height is a pair with a hidden number, turned at every step by the angle of the flat part | Mandelbrot: a round heart, bulbs that are balls where they were fins |
  | 5 | A smaller turn, growing evenly with the angle from the nearer page | Mandelbrot: bulbs as tall as wide. Julia: rounder, fuller bodies |
  | 6 | A second line near 0 for a c on a bulb of the ball round −1 | Those bulbs: discs with bulbs where they were cushions; their Julia solids separate bodies |
  | 7 | The line lies in c's own plane | Mandelbrot: the four grooves in the heart are gone; thin plates at the heart's front |
  | 8 | The nearer page leans as it is seen along the line | Mandelbrot: the plates are gone, the heart's front is round |
  | 9 | The turn keeps one way: it no longer changes way across the line or between the pages | Mandelbrot at 3 rounds: no seams. Julia: streaks on the bodies |

  Each of steps 1 to 7 is the program of the entry as it stood in the repository after that step, word for word.
  Checked on 30 December: six pictures of each (four Julia, two Mandelbrot) against the tool as it was at that
  step's commit, 0 pixels apart in all 42. A switched-off node in a step that says "the entry as it was before"
  means the step before it. **Inflated on two pages, without a tear** is built from step 8's nodes with step 6's
  line.

- **Since 1 January 2027 only steps 3, 9, 10, 12, 18 and 19 stand with the attempts we are working on.** The user,
  1 January: "there are too many approaches in the 'attempts we are working on section', let's just keep what we're
  currently on and discard the rest". Steps 1, 2, 4, 11, 13 to 17, 20 and 21 went to the discarded attempts, where
  steps 5 to 8 already stood; all of them are in the group "Inflated on two pages: its other steps and versions".
  Their programs are unchanged and can still be picked. Step 22 was added under step 19 later that day, step 23 under step 22, step 24 under step 23, step 25 under step 24, and step 26 under step 25. Step 27 was added under step 26 on 2 January, step 28 under step 27 later that day, and steps 29 and 30 under step 28 after that. Step 30 went to the discarded attempts later on 2 January (the user: "ok step 30 seems wrong then, replace it"), and step 31 stood under step 29 in its place. At the end of 2 January steps 23, 24, 25, 28, 29 and 31 went to the discarded attempts as well (the user: "ok I'm going to clear the context again, you've been veering off track lately. move steps 28-31 and 23-25 to the discarded section"). The working list holds Inflated, Inflated on two pages, steps 3, 9, 10, 12, 18, 19, 22, 26 and 27, and Inflated with a quarter-turned copy. Step 32 was added under step 27 later on 2 January, in a new session; the next step goes under step 32 and is step 33.
- **The Airplane and the Dendrite are nearly empty, and that is the rule, not the drawing.** The user, 1 January:
  "I can barely see fractals like the dendrite and airplane, is this expected?" Yes. Counted on a grid of 48³ places
  at 24 rounds: 8 of 110 592 stay for the Airplane and none for the Dendrite, the same under every compiler of
  `tools/chip-check` and in steps 10, 18 and 19 as in plain Inflated. The flat Dendrite has no inside at all, and
  the flat Airplane's bodies are thin; step 19's Airplane is the same string of beads as plain Inflated's.

- **Steps 5 to 8 stand with the discarded attempts.** Moved late on 30 December, with the user's yes: the user
  had expected them to be discarded, "since they were not making progress". Each of the four mended the shape
  of something that was already there (the size of the bulbs on the pages, the bulbs on the ball round −1, the
  heart's grooves, the plates step 7 itself brought). None added a bulb where one was missing, none took a seam
  away, and none helped the Julia pictures of a c between the pages. The seams are not what sets them apart:
  those came in with steps 1 and 2. Their programs are unchanged and can still be picked. Step 9 stays with the
  attempts we are working on; it is built from step 8's nodes, so in that list it now stands under step 4. Two
  things found on the way hold for any new rule: how tall a bulb is against its width follows how much a step
  off a page grows against the page (step 5), and the point c's rule leaves alone has to stay put in space for
  every c (step 7). Steps 6 and 8 mend this rule's own line and are of no use outside it. Not tested: step 9's
  change made to step 4.

- **What was lopsided, and the one term that does it.** The square of Inflated on two pages is
  (x² − y² − h², 2·(x·y − t·h), 2·(x·h + t·y)) with the turn t = y·h ÷ r. The parts x², x·y and x·h are the same
  for a point and for the point opposite it, (−x, −y, −h). The parts t·h and t·y are not: t is the same for the
  two, h and y are not. So off the pages a point and its opposite land in different places, where the flat square
  sends them to one place, and the solid does not have the half turn that every flat Julia set has. The same term
  has a hand: with y and h changed round it is the turn the other way, so a fractal standing up is not the fractal
  lying down, turned. Measured on a grid of 96 × 96 × 96 places: the Basilica differs from itself turned half round
  in 3.0% of its cells, the Rabbit in 57%, and the Rabbit standing differs from the Rabbit lying, turned, in 75%.
- **Which half is the good one.** Write the turn as t = hand · y·h ÷ r, hand +1 or −1, and let θ be the angle of a
  place on a page from +x. Beside the flat page a small height grows, at the square, by cos θ + hand · sin² θ
  times what the page grows by; beside the upright page a small step sideways grows by cos θ − hand · sin² θ. Where
  the two parts have the same sign the amount is between 1 and 1.25: the step off the page keeps up with the page,
  and round bulbs stand there. Where they have opposite signs it is less than 1 and passes through 0 (at 52° or
  128°): the bulbs there are drawn out. So the good hand beside the flat page is the sign of x, and beside the
  upright page it is the opposite. Inflated on two pages has hand +1 everywhere, which is good on half of each
  page. On its Basilica seen from above (the tops of the bodies, beside the upright page) the left half has the
  round bulbs and the right half the stretched ones; seen from the side (the waists, beside the flat page) it is
  the other way round.
- **The first change: the hand.** hand = (the side of 0 the point is on) · (the page the point is nearer to). With
  the side of 0 in it, t changes sign from a point to its opposite, and the two land in one place. With the nearer
  page in it, the turn goes the good way beside both pages, on both sides of 0.
- **What the hand costs.** It jumps where the side of 0 changes and halfway between the pages, and off the pages
  the square is torn along those places. A tear does not show where the solid is its own mirror image across it.
  For a c on the x axis that holds for every tear, and nothing shows: the Basilica and San Marco have the round
  bulbs on top and round the waist, left and right, and no stretched ones. For a c off the x axis, with everything
  measured from the x axis, it does not hold. The tear at x = 0 runs through the middle of the bodies and frays
  them (the Rabbit), and the tear between the pages shreds them unless the hand is read from c's page instead of
  the point's, which brings the stretched bulbs back. Twisted and period 4 were lumps, period 5 was shredded.
- **The second change: the line.** Everything is measured from c's own line in place of the x axis: the line through
  0 and the point that z·z + c leaves alone (of the two such points, the one nearer 0: for a c in a bulb on the
  heart it is where the bodies of c's cycle meet). It is worked out once, from c, with a square root. The point is turned so that this line lies along the x axis,
  squared as before, and turned back by twice as much, since a square doubles every turn. On the flat page the
  two turns cancel: the cut along the page is the flat fractal exactly, as before.
- **Why that line.** Two reasons, both from the flat set. The tear across the line now cuts the middle body
  across its waist, through the two places where the next smaller bodies join it, and passes between the big
  bodies on either side; with the x axis it cut through the body that c is in. Measured for the Rabbit: seen from
  0 those two places lie at 31° and 211°, and the point c leaves alone at 120°, a quarter turn from them to within
  a degree. And the flat square, with c added, sends this line exactly onto the line from c through
  the point c leaves alone, which is the next body's own line, so what is true of the middle body about its line is
  carried to every other body. Each body is then roughly its own mirror image across the tears, as the Basilica's
  bodies are exactly, and the hand can follow the point's own page off the x axis too.
- **A c with a height.** Until the sixth change the line lay in the page c is nearer to, flat or upright; since
  then it lies in c's own plane (below). The square is done with y and h changed round where c is nearer the
  upright page. The two pages are treated alike. Of the two ways along the
  line, the rule takes the one away from the point c leaves alone; in the Julia picture of a flat c the two ways
  give the same solid.
- **The third change: the height is a pair.** Off its page the point has two numbers where it had one: the height
  (for a line in the upright page, the sideways part) and a hidden number that starts at 0. The square uses the
  size of the pair where it used the height, so what it does to the flat part, and how large the height gets, is
  as before. What is new is the pair's direction: at every step the pair is multiplied by the flat part of the
  point, as two numbers are, and set to the size the square gives it. That turns it by the angle of the flat part,
  which is how the flat square turns a small step beside a point. c is added as before, its height to the pair's
  first number; nothing is added to the hidden number.
- **What the pair leaves alone.** The flat part of the new point depends on the height only through its size. So
  for a c with no height the direction of the pair is never used, and the Julia picture is the same solid with and
  without it. Checked in the tool on ten pictures (Basilica from three sides, Rabbit lying and standing, Twisted,
  period 4, period 5, San Marco + 0.1, Kokopelli): at most 0.8% of the pixels differ, as loose specks on the edges.
- **Why the single height made fins.** With one number for the height, going once round c's cycle brings a small
  height back mirrored against the flat part when the cycle has an odd number of points, and unmirrored when it
  has an even number. A loop that mirrors does not make a round body: the bulbs of period 3 and 5 were half as
  tall as they are wide, the bulb of period 4 twice as tall as wide, and the heart was a square seen along the x
  axis. The estimate from the mirrored loop for period 3 is a height of 0.051; measured, 0.049. With the pair the
  height comes back from a loop turned as a flat step is, for every period.
- **The fourth change: the size of the turn.** Beside a page the turn decides how much a small step off the page
  grows against the page itself. With t = hand·b·w ÷ r, the turn of Inflated on two pages, the step grows up to a
  quarter more than the page. Round c's cycle that adds up, so c's height counts for more the longer the cycle
  is, and the bulb is flatter. The entry's turn is now hand · s · ε ÷ (r + |a|): s is the square of the point's
  distance from the line, ε the angle between the point and the page it is nearer to, seen along the line, and a
  the point's part along the line. Beside a page that is hand·b·w ÷ (r + |a|), the size at which the step grows
  exactly as much as the page. Between the pages the turn grows evenly with the angle, where the product b·w
  swells in the middle.
- **Measured, height over width of a bulb of the Mandelbrot picture** (width across the bulb on the flat page, both
  from the bulb's centre), for period 3, period 4 and period 5 (the bulb 2/5). Single height, the larger turn:
  0.54, 2.03, 0.53. The pair, the larger turn: 0.85, 0.77, 0.68. The pair, ÷ (r + |a|) with the product b·w: 1.02,
  1.03, 1.02. The pair, the even turn at the larger size: 0.82, 0.75, 0.67. The entry: 1.00, 1.00, 1.00. Above the
  centre of the bulb of period 3 the pair has a bulb of period 12 standing on it.
- **What the new turn does to the Julia pictures.** The Rabbit's bodies and those of period 4 are rounder and
  fuller, with fewer creases. The Basilica keeps its outline and its round bulbs on top and round the waist; the
  bulbs between its pages are smaller and rounder. With ÷ (r + |a|) and the plain product b·w those bulbs were more
  numerous and drawn out, which is why that form was not taken. Period 5 has a little more loose dust. On a grid
  of 72 × 72 × 72 places: the Basilica differs in 0 cells from itself turned half round, mirrored in the flat
  page, and with y and h changed round; the Rabbit in 0 cells from itself turned half round, and standing from
  lying, turned; Twisted in 0 cells from itself turned half round.
- **What the Mandelbrot picture shows now.** The heart is a round ball: at x = −0.12 it reaches 0.61, 0.61 and
  0.61 at 15°, 30° and 45° from the flat page. The disc round −1 is a ball with bulbs. The bulbs of period 3, 4 and 5
  are balls with a tip bulb and small bulbs on them, on the flat page and on the upright page alike: seen along
  the x axis the bulb of period 3 shows four times round the heart. Cut along a page tilted 10° to 44° about the x
  axis, the heart is whole and has no bulbs: the bulbs stand on the two pages only. Before the sixth change the
  heart had a groove halfway between them. The skin is rough at 24 rounds and cleaner at 80.
- **The fifth change: a second line near 0** (30 December). The line of the second change is the middle body's own
  line because the point c leaves alone is where the bodies of c's cycle meet. That holds for a c in a bulb on the
  heart. For a c in a bulb on the ball round −1 the bodies meet somewhere else: at the two points that c's rule
  swaps (each goes to the other in one step). The middle body lies between the nearer of the two and the point
  opposite it, so its own line goes through 0 and that nearer point: half of −1 + the square root of −3 − 4·c. At
  the centre of the bulb at a third of the way round that ball (c = −1.138 + 0.2403·i) this line points 51.0° below
  the x axis; the direction found by search is 50.2°, and the entry's first line is 42° away from it.
- **Why near 0 only.** The solid of such a c is a Basilica whose bodies have each been pinched into smaller ones.
  The small bodies round 0 follow the second line; the row of pinched bodies, out to ±1.6 along x, still follows
  the first. With the second line at every distance from 0 the far parts are spun about the wrong line: the bulb at
  a third came out as clean bodies with streaked bulbs, the bulb at a quarter as a cloud 3 across, and the
  Mandelbrot picture had a flat wall beside the ball round −1. So the line is handed over: wt = 1 ÷ (1 + (d² ÷ zt)²),
  d the point's distance from 0 and zt the nearer swapped point's distance times that of the point c leaves
  alone, is the share of the second line. Handing over at the swapped point's own distance is too early: both
  solids are shredded.
- **Where the second line is used.** Where the swapped pair no longer holds (a point beside it is pushed away:
  m2 = 4·|c + 1| above 1) and still holds better than the point c leaves alone (m2 below m1 = twice that point's
  distance from 0). That is a collar round the ball round −1, out to −1.39 on the x axis and to about 0.32 above
  −1; it holds the bulbs on that ball and the ball of period 4. Everywhere else the entry is as it was: all
  thirteen named Julia sets, the Rabbit standing and period 5 are the same picture pixel for pixel.
- **A line that changes with the point leaves the pages alone.** The point is turned to the line, squared, and
  turned back by twice as much. On a page the height is 0, the turn t is 0, and the two turns cancel whatever the
  line is: the cut along each page is the flat fractal exactly, as before.
- **What the fifth change does.** Julia pictures at the centres of the bulbs at a third, a quarter and two fifths of
  the way round the ball round −1, and the first of them standing up: separate bodies laid out as the flat sets,
  where the entry drew shredded clouds. The bulb at a fifth is a little better and still frayed. Mandelbrot
  picture: cut upright along their own line, the bulbs at a third and a quarter are round discs with a tip bulb
  and bulbs on the rim; they were squashed cushions with seams. Above the ball next to nothing is added (27 cells of
  19,075 at most), and 1% to 6% of the cells are taken off its side toward the heart at heights 0.05 to 0.20.
- **What it does not do.** A bulb on the bulb of period 3, or on any bulb but the ball round −1, meets its
  neighbours at a point of a longer cycle, and no short formula gives that point: there the line still has to come
  out of the run. The line jumps at the rim of the ball round −1. A c away from the centre of one of these bulbs
  (−1.125 + 0.26·i) is still shredded. And the rule now reads two points from c and holds a test.
- **The sixth change: the line lies in c's own plane** (30 December; `docs/img/two-pages-line-in-space.jpg`). Until
  then the line was worked out from the part of c in its nearer page, and the rest of c was added to the pair at
  every step. For a c halfway between the pages that rest is as large as the part the line was read from. Now the
  line is the line through 0 and the point c leaves alone in space. That point lies in the plane through the x axis
  and c, and so does the line. The point is turned to the line inside that plane, squared, and turned back by twice
  as much. The two pages keep their places: with (kv, kw) the direction of c's sideways part seen from its nearer
  page, the point's part across the line inside c's plane and its part off that plane are turned back by that tilt,
  and those are b and o. The hand and the turn still tell the flat and the upright page from the planes between.
  The point c leaves alone is then left alone by this rule too, for every c (worked through on the processor: it
  moves by 2·10⁻⁹ in a step), and c has no part off its own plane to add.
- **What the sixth change leaves alone.** For a c on a page the tilt is 0 and every number is as before. Checked in
  the tool on 20 Julia pictures (the thirteen named sets, the Rabbit standing, period 5, a bulb on the ball round
  −1 lying and standing, 0.2 + 0.3·i, the Rabbit mirrored, period 4 standing): 0 or 2 pixels of 166,920 differ from
  the tool before. With the first switched-off node on, the Mandelbrot picture is the old one (0 and 2 pixels).
- **What it does to the Mandelbrot picture.** How far the heart reaches from the x axis, on a page and at tilts of
  15°, 30° and 44°: at x = −0.12 it was 0.646, 0.609, 0.605, 0.611 and is 0.646, 0.620, 0.615, 0.615; at x = −0.55
  it was 0.469, 0.395, 0.392, 0.407 and is 0.469, 0.427, 0.420, 0.421; at x = 0.20 it was 0.540, 0.491, 0.473,
  0.413 and is 0.540, 0.506, 0.511, 0.513. Across the heart's front at x = 0.28, of the 452 places that belong to
  the heart on a page, 389, 357 and 93 belonged to it at the three tilts; now 421, 424 and 431 do. Seen along the x
  axis the heart is a round disc where it had four deep grooves. The heart is still a twentieth to a tenth short
  between the pages: the cycle holds there, and the run of 0 does not reach it (next point but one).
- **What it cost, until the seventh change.** Two things showed in the pictures. Thin plates stood out from the
  front of the heart on the diagonals: 4% outside the skin the run of 0 still settled on a single point out to 20°
  of the way round the heart's edge on a diagonal, where on a page it does so to 11°. And thin coloured bands lay
  on the heart's skin, running from each bulb on a page toward the diagonals (the next points say what both are;
  the seventh change, further down, took the plates away).
- **What the plates are** (measured after the user asked about them; a first explanation written here, that the
  run settles on the other of the two points c leaves alone, was wrong). The run of 0 settles on a third resting
  point that the flat rule does not have: close to the heart's own, with a hidden number that is not 0. At 18°
  round the heart's edge on a diagonal, 4% outside the skin: the heart's own point is 0.4945 + 0.1607·i in c's
  plane, the flat rule's other point 0.5055 − 0.1607·i, and the run settles at 0.4607 + 0.1292·i with 0.006 off
  the plane and 0.058 in the hidden number. That point is 0.482 from 0, and a step beside it grows by 0.965 and
  1.00. At 30° and 10% outside: 0.463 from 0, hidden number 0.12, growth 0.93 and 0.98. At 45° and 20% outside:
  0.447 from 0, hidden number 0.15, growth 0.89 and 0.90. In this rule the new point is as far from 0 as the
  square of the old distance, so a resting point nearer to 0 than a half holds, and a step beside it grows by
  about twice its distance. The flat rule has such a point only for a c inside the heart. With a hidden number
  there are more: a resting point off c's line has a part off the nearer page, the pair's turning lays that part
  into the hidden number, and near the heart's front the pair comes back from a step almost unturned and
  unshrunk, so what is laid there stays.
- **The heart's skin, measured** (30 December; the rule worked through on the processor). Take a place on the flat
  heart's edge and spin it about the x axis by any angle. The four numbers that say how a small step beside the
  cycle point grows in one step all have size 1.000 there, at every tilt tried: the skin of the heart is the flat
  heart spun about the x axis, exactly. The step turns by two angles. Where the flat step turns by 120° they are
  120.0° and 120.0° on a page, 117.6° and 122.6° at a tilt of 5°, 113.1° and 128.0° at 15°, 107.4° and 137.1° at
  30°, 103.2° and 146.4° at 44°. Where it turns by 90°: 86.6° and 93.6°, 80.4° and 101.6°, 72.8° and 114.9°, 67.3°
  and 128.8°. By 72°: 68.1° and 76.2°, 61.2° and 85.5°, 53.0° and 101.4°, 47.5° and 118.1°. By 144°: 142.5° and
  145.6°, 139.7° and 148.9°, 136.1° and 154.4°, 133.4° and 160.0°.
- **Why the bulbs stand on the two pages only** (`docs/img/two-pages-skin.png`). A bulb of period q is born on the
  skin where a small step comes back to itself after q steps: where its angle is a whole number of q-ths of a turn.
  On a page both angles are the flat angle, so both fit where the flat bulb stands. Off the page they move apart,
  one each way, and at that ring of the heart neither fits. Mapped 4% outside the skin, at every tilt: the bulb of
  period 3 reaches 5° to either side of its page, about as far as it reaches along the page, which is why it is a
  ball; from there to the next page the run of 0 leaves, at every place from 30° to 170° round the heart's edge.
  Where one of the two angles fits and the other does not (two lines on the skin that leave each page bulb as a V,
  one toward the front and one toward the back) a cycle holds in a thin layer only: those are the coloured bands.
  The same coupling that pulls the two angles apart carries the run of 0 out of c's own plane at its second step
  (at x = −0.12, 30° of tilt, 0.63 from the x axis: 0.09 off the plane and 0.13 into the hidden number, from a
  first step of 0.24), and the run misses the cycle in the outer twentieth of the heart.
- **Tried for bulbs between the pages, and not kept** (maps of the skin; the first also as a solid at 80 rounds).
  *The pair turned further at every step, by twice, four and eight times c's tilt.* One of the two angles then
  stays at the flat angle (twice: 119.4° to 120.0° from 0° to 35° of tilt) and the bulb of period 3 no longer ends
  5° from its page: it runs on to 40° (twice) or 22° (four times). As a solid it is a band round the heart, on the
  way to a ring. The plates at the heart's front are gone with it. Eight times: a plate of the heart along the
  whole diagonal. So the entry's own turning of the pair is the one that keeps a bulb shortest round the heart:
  with it the two angles leave the flat angle equally fast. *The whole point turned about c's line at every step,
  by once, twice and four times c's tilt.* The two angles move apart faster, one toward 0 and one toward half a
  turn, and the heart and the ball round −1 grow out between the pages as wide wedges while the bulbs on the pages
  get thinner. *What c adds where the hand asks which page is nearer, taken from c's whole distance from its
  line:* no change to speak of. *The pair's turning given to the part of the point off c's own plane, in place of
  the part off the nearer page* (the same rule for a c on a page): the two angles are the flat angle at every
  tilt and the plates at the heart's front are gone, the run of 0 settling on one point out to 11° at every tilt;
  and the bulbs of period 3 and 4 run from page to page as rings, those of period 5 and 6 as tapering bands with
  a blob on the diagonal. The plates and the bulbs that stand apart come from one thing: the part of the point
  that the pair's turning lays into the hidden number. (Too broad, as the seventh change showed: the bulbs stand
  apart because the two angles differ off the pages, and the plates stood where the two angles differed at the
  heart's front for a reason of their own, the lean of the page. They went without the bulbs changing.) *The same, by shares that follow how far c's line is turned
  from the x axis* (its sine, and its square): the bulbs on the pages keep their size; the plates are hardly
  smaller with the sine and about half as far out with the square, and neither takes them away.
- **What that says about the next step** (worked out on paper on 30 December before the seventh change, not
  tested then; the test with the leans doubled, further down, found a second way). In this rule a round bulb
  stands where the two angles agree. They agree along whole pages because one number pulls them apart, the tilt,
  and one number is 0 along a line on the skin. A bulb between the pages needs the two angles to agree at a single
  place of the skin, and that takes two numbers that are 0 together there. The second way: a bulb can also stand
  where the two angles differ and both fit its period.
- **One step beside the heart's resting point, written out** (30 December). On the skin the step is made of four
  turns done one after the other: (1) b and o are read off the point's part across the line and its part off c's
  plane, by the lean of the page; (2) the flat part gets half a turn and the pair is turned by the flat angle;
  (3) the result is set back by the lean; (4) the part in c's plane is turned by the flat angle plus half a turn.
  Written as four small tables of numbers and multiplied, this gives the two angles of the table above to a tenth
  of a degree at all 25 places compared, and it gives them for any other choice of the two leans before a map is
  drawn. On a page both leans are 0 and the two half turns cancel. With the full tilt for both leans, as the entry
  had it, the two half turns are done about directions that are twice the tilt apart wherever the line points back
  along the x axis, and that is the heart's front: a turn by twice the tilt is left over there, however close c is
  to the x axis. At 10° round the heart's edge the two angles were 6.2° and 16.2° at a tilt of 5°, 3.1° and 33.0°
  at 15°, 1.7° and 61.5° at 30°, 1.2° and 88.9° at 44°. A step that comes back turned by 1° to 3° nearly comes
  back unturned, and beside such a place a rule has extra resting points: the plates.
- **The seventh change: the page leans as it is seen along the line** (30 December; `docs/img/two-pages-lean.jpg`,
  `docs/img/two-pages-skin-lean.png`). b is meant to run across the line along the page c is nearer to. Seen along
  the line, that page leans against c's plane by the full tilt of c's plane where the line lies along the x axis,
  by nothing where the line stands square to the x axis, and by the full tilt the other way where the line points
  back. In numbers: the tilt (as cw ÷ cv) times the x part of the line's direction. The entry took the full tilt
  whichever way the line pointed. Now b and o are read with the page's own lean; the result is set back by the full
  tilt as before. The two angles then close up at both ends of the heart. At 10° round the edge: 9.6° and 10.4°,
  8.6° and 11.2°, 7.1° and 12.2°, 5.5° and 13.0° at the four tilts. At 90°: 87.5° and 92.5°, 82.5° and 97.5°,
  75.0° and 105.0°, 68.0° and 112.0°. At 120°: 117.9° and 122.2°, 113.7° and 126.7°, 108.0° and 133.9°, 103.4° and
  141.4°. At 144° they are as before to a degree.
- **What the seventh change does.** The plates are gone. 4% outside the skin the run of 0 settled on a single
  point out to 10.8° round the heart's edge on a page and to 18.5°, 23.0°, 18.8° and 17.5° at tilts of 5°, 15°, 30°
  and 44°; now to 10.8°, 10.8°, 10.8°, 10.5° and 10.0°. As a solid at 80 rounds the heart's front is round, and
  seen along the x axis the star with four points at its middle is gone. The bulbs on the pages keep their places
  and sizes: the bulb of period 3 runs from 115.8° to 124.2° round the edge before and after, and reaches 7.75°
  off its page before and 8.5° after. For a c on a page the lean is 0 and nothing changes: ten Julia pictures (the
  Basilica, the Rabbit lying and standing, Twisted, San Marco, periods 4 and 5, a bulb on the ball round −1, and
  0.2 + 0.3·i lying and standing) are the same in every one of 192,000 pixels. With the last switched-off node of
  the group of the line on, two views of the Mandelbrot picture are the old ones in every pixel.
- **What the seventh change leaves.** The heart is as far short between the pages as before (at x = −0.12 it
  reaches 0.644 on a page and 0.624, 0.615 and 0.614 at 15°, 30° and 44°; at x = −0.55, 0.465 and 0.428, 0.419 and
  0.420). The bulbs stand on the two pages only. The Julia pictures of a c between the pages are no better: the
  Rabbit tilted by 20° and by 45° is dust before and after, which fits the Mandelbrot picture, where no bulb
  stands at those places; a c inside the heart tilted by 20° or 45° is a crumpled lump before and after.
- **Other leans, tried on the map and not kept.** *The result set back by the page's own lean at the doubled
  line too* (the most even-handed choice; also drawn as a solid): no plates either; a patch at the heart's front
  between the pages where the run of 0 neither leaves nor settles, a little more speckle at the front, and one
  small bulb between the pages on the heart's side. *The result set back by no lean:* the plates are back, and
  the bulb of period 4 runs from page to page as a ring. The written-out step says why: where the line stands
  square to the x axis both leans are then 0 at every tilt, the two angles agree all the way round, and nothing
  tells the pages from the planes between. *The result set back by the full tilt the other way:* plates, and the
  ball round −1 grows a wide wedge up the back of the heart. *The line taken the other way round and nothing else
  changed:* no plates, and the same wedge at the back: that choice is right at the front and wrong at the back,
  as the entry was right at the back and wrong at the front. *The lean jumping from the full tilt one way to the
  full tilt the other where the line stands square to the x axis:* the same map as the entry now has, with a jump
  in the rule that the page's own lean does not need.
- **A bulb between the pages, in a test** (30 December; maps of the skin, not a rule). The written-out step says
  where both angles fit one period at once. With the leans as built the angles are at most 22° either side of the
  flat angle, and the smallest period with such a place between the pages is 9; nothing showed at the place worked
  out for period 10 (72° and 108°, at 90° round the edge and a tilt of 36°) in a map with cells of 0.05° by 0.1°,
  drawn 1%, 2% and 4% outside the skin. With both leans doubled (a test: the rule is then wrong on the diagonals) the
  places worked out were 104.5° round the edge at a tilt of 37.5° for period 5 (72° and 144°), 90° at 30° for
  period 6 (60° and 120°), 78.5° at 26.5° for period 7. At the first a body of period 5 stands, about 3° by 3.5° on
  the skin 1% outside it (from 102° to 105° round the edge, at tilts of 33° to 37°), with patches of period 10,
  15, 20 and 25 in it; it is still there 4% outside the skin and not on the map at 10%, as the bulb of period 5
  on a page. At the other two places nothing stands. So a body can stand between the
  pages where the two angles differ, and the one found is the one whose two angles are each the double of the
  other (72° doubled is 144°; 144° doubled is 288°, which is 72° the other way round). Whether that is the reason
  is a guess.
- **Both angles fitting is not enough** (30 December, measured on step 8). From the written-out step, 33 places
  between the pages were worked out where both angles fit one period, for periods 9 to 16 (for example 80° and
  120° for period 9, at 99° round the edge and a tilt of 40.5°; 90° and 120° for period 12, at 104.5° and 31°).
  The run of 0 was followed for 4,000 rounds at every quarter of a degree of the skin between a tilt of 2° and
  44°, 1.5% outside it. At none of the 33 places does it settle on a cycle of that period. What it settles on is
  the bulbs of the two pages and nothing else: of 87,360 places 86,543 leave, 371 neither leave nor settle, and
  the rest lie within about 5° of a page.
- **Why the heart is bare between the pages, on paper** (30 December; the measurement above and the test with the
  leans doubled agree with it, and nothing else was tested). (1) A bulb of period 3 stands where both angles are a
  third of a turn, one of period 4 where both are a quarter. Both angles the same means: on a page. So in a rule
  with one flat part and one turning pair, bulbs of period 3 and 4 stand on the pages and nowhere else, and the
  bodies between the pages begin at period 5. (2) On a page the rule is the flat square, and a bulb is born there
  as the flat bulb is: round and full. Off the pages the rule is not a flat square of anything, and a cycle is
  born as a thin sliver that widens only slowly with the distance from the skin, the more slowly the longer the
  cycle. Period 5 is the one exception at its place between the pages, because there each of its two angles is
  twice the other. (3) Two angles that each go once round make a pattern on the skin of a ring. The heart's skin
  is the skin of a ball, and the one does not lie on the other without a seam or a pinched place. Going from
  the flat page to the upright page at one place of the edge, one of the two angles has to pass through no turn
  at all or through half a turn. No turn at all is where a second resting point splits off: the plates of
  step 7. Half a turn is where the ball round −1 begins: the wedges of that ball up the back of the heart in the
  maps. Step 8 has neither because its rule jumps on the diagonal: that jump is the seam.
- **Two ways to more bulbs between the pages, tried and not kept** (30 December, pictures only). (1) Step 8 with
  its turn sized so that the angle about the line doubles at every distance from the line, which sends a point
  halfway between the pages onto a page. As built, the turn stretches that angle by r ÷ |a| beside a page, hardly
  at all near the line and without bound far from it. Doubling everywhere smears every bulb round the line: the
  Basilica and San Marco are stacks of rings, and the heart of the Mandelbrot picture is covered with patches of
  other periods with no bulb standing on it. (2) Two flat runs side by side, with every place read as two flat
  points at its own distance from 0, turned opposite ways by the angle of its height. Both pages are the flat
  picture exactly. Between them the Mandelbrot picture is striped shells and bars round a hollowed heart, and the
  Julia bodies have corners: a run that stays where the other leaves gives a bar, as in the square of two complex
  numbers.
- **Why the heart was dented between the pages, before the sixth change** (30 December, measured at x = −0.12). The heart's cycle is there:
  carried outward from a neighbouring place it holds to 0.645 from the x axis at tilts of 5°, 15°, 30° and 44° from
  the flat page, the same as on the page. The run that starts at 0 stops reaching it at 0.605 to 0.62: c's height
  is added to the pair at every step, the pair grows from loop to loop (0.16 to 0.45 in 15 steps in the run
  traced) while the flat part is still circling in, and the point leaves. Started on c's own flat cycle, which is
  a test and not a rule, the heart is full at every tilt and still has no bulbs between the pages.
- **Why no bulb is born there.** At the heart's cycle point a small step grows by four numbers that come as two
  pairs of one size. On a page both pairs turn by the same angle each step: 119.7° where it was measured. Lifted
  off the page they turn by 117.0° and 122.3° (tilt 5°), 111.3° and 127.4° (15°), 102.3° and 134.9° (30°), 93.9°
  and 142.0° (44°): apart by 0.69 to 0.72 of the cycle point's own lift, each way. A bulb's cycle is born where a
  pair has made a whole number of turns, and it holds only if the other pair agrees. They agree on the pages.
  Turning the pair the other way gives the same numbers; not turning it loses the cycle at 0.46 at a tilt of 5°.
- **The heart across, before the sixth change** (cuts of y against h at one x). At x = −0.12 it is round. At x = −0.55 it is a diamond: c's
  height and c's sideways part add up, where a ball needs their squares to add up, as in two flat runs side by
  side. At x = 0.28 it is two lobes with a groove along the diagonal that reaches in to the x axis: the flat heart's
  cusp, carried up between the pages. The sixth change took the groove and most of the diamond away.
- **An extra turn of the pair, tried and not kept, before the sixth change.** Nothing done to the pair's direction changes a Julia picture
  of a flat c, so this is free to try. With one fixed extra turn at every step, for every c: a bulb stands upright
  only where its period times the turn is a whole number of turns (a third of a turn: period 3 upright and taller,
  period 4 a leaning wedge; a quarter and a half: the other way round), and the heart's dent moves round the heart
  with the turn. With the turn growing with c's tilt from its nearer page: once the tilt, a round heart at five
  places cut; twice, a bulb of period 4 standing on the diagonal, with the back of the heart and the ball round −1
  dented; four and eight times, notches and petals. With none beside a page and an eighth of a turn on the
  diagonal the cuts are the best of all: round heart, no groove, the bulbs on the pages unchanged. As a solid at
  80 rounds that heart carries flat plates and bands of other periods and a seam on the diagonal, so it was not
  built in.
- **A Julia picture whose c has a height** changes with the pair. The Rabbit with 0.05 added to c's height was two
  sets of bodies laid over each other; it is one set of clean bodies. A Rabbit c turned 45° about the x axis was
  shredded dust; it is empty, since that c is now outside the Mandelbrot solid (no bulb stands there). Since the
  sixth change, at 32 rounds: −1 with 0.1 sideways and 0.1 up gives the Basilica's bodies a little cleaner, with
  fewer loose bits; 0.2 with 0.2121 sideways and 0.2121 up gives a rounder ball, still crumpled and cut by flat
  steps; the Rabbit's c turned 45° or 20° about the x axis gives an empty picture, as before.
- **Measured on the same grid.** A c on the x axis: 0 cells differ from the entry as it was (Basilica, San Marco),
  and the Basilica is the same after a quarter turn about the x axis. Rabbit and Twisted: 0 cells differ from the
  solid turned half round, 0 from its mirror image in the flat page, and 0 between standing and lying, turned.
  Twisted fills 2,436 cells where the lump filled 59,880.
- **What the pictures show.** The Rabbit, Twisted, period 4 and period 5 are separate bodies laid out as the flat
  sets, with round bulbs on top and round the waist and smaller bodies between them. Seen from above the bodies
  are lemons with pointed ends, as the Basilica's are. Kokopelli is a string of small beads, the same as in
  Inflated: its bodies are that small in the flat set.
- **What is left.** Creases on the bodies off the x axis, most on the middle one: the bodies are their own mirror
  images only roughly. Loose dust round period 5. Between the pages the bulbs are ovals, on the Basilica too. A c
  on the heart's edge (the Siegel disc) is a cloud. Halfway between the pages the roles of the two pages change
  over: the Mandelbrot heart has a thin seam there, and its disc round −1 has wedges
  of other periods. Thin coloured bands lie on the heart's skin, fewer since the seventh change. The heart is a twentieth to a tenth short between
  the pages. In the Mandelbrot picture the bulbs stand on the two pages only. Its skin is rough. A bulb on a bulb has its own line
  only on the ball round −1. And the rule reads a line from c, which no entry before it in the two-pages family
  did; since the fifth change it reads two points from c and holds a test.
- **A c inside the heart, off the x axis: surveyed, not fixed** (30 December; `docs/img/two-pages-heart-inside.jpg`).
  Sixteen Julia solids were drawn for a c away from the centres of bulbs. A c off the x axis in the ball round −1
  gives round bodies with bulbs. A c off-centre in a bulb on the heart gives separate bodies, rougher toward the
  bulb's rim. A c inside the heart and off the x axis gives one crumpled lump cut by flat steps: that is the worst
  of the three, and the heart is most of the picture.
  - *Why.* The rule has two tears, and each is hidden only by a symmetry. The tear across the line is hidden where
    the flat body is its own mirror image in the line. The tear between the pages is hidden where one step carries
    the line onto itself. Both hold together only for a c on the x axis. For a c at the centre of a bulb the first
    holds for the middle body, which is why those solids are nearly clean. Inside the heart there is one body, and
    the line through the point c leaves alone is not its mirror line. Measured on ten flat sets: the body has two
    best mirror lines, square to each other; one lies within 1° to 16° of the direction of the square root of c
    (the body's short axis), and the entry's line is 7° to 44° away from the nearer of the two.
  - *Tested: the line along the square root of c, for a c inside the heart.* Turning the line by steps
    (c = 0.2 + 0.3·i): the flat steps on the body grow with the angle between the line and the mirror line and are
    smallest at 20° to 28°, where the root of c points. Julia pictures in the right half of the heart
    (0.2 + 0.3·i, 0.1 + 0.5·i): clean egg-shaped bodies in place of the cut lumps. In the left half
    (−0.3 + 0.3·i, −0.5 + 0.3·i): larger bodies, creased like leaves. On the x axis at c = −0.5 it is worse: the
    entry draws a clean spindle with bumps there, the root line a crumpled lump. Mandelbrot picture, cut across the
    x axis at four places: the heart is square, with wedges of periods 2 and 3 along the diagonal and wide areas
    that never settle, where the entry's heart is round. The run of 0 settles on the point c leaves alone, and only
    a line through that point leaves it at rest. Not built in.
  - *What it says about the next step.* The Julia picture wants the body's mirror line and the Mandelbrot picture
    wants the line through the cycle; inside the heart these are two lines. One line read from c cannot serve both.
- **Why a tear, and not a smooth change.** In three numbers, take any square that is smooth and sends a point and
  its opposite to one place. A small height beside the flat page then grows by an amount that changes sign from a
  place to the place opposite it, so on every circle round 0 there is a place where the height does not grow at
  all. With mirror images kept, that place is the y axis: the bulbs there are drawn out into rings round the x
  axis, which is the quaternion. Tried: the hand going smoothly through 0 in a narrow band at x = 0 gives rings on
  the Basilica and ringed lumps for the Rabbit. Inflated on two pages avoids the rings by treating a point and its
  opposite differently; this entry avoids them with the tear. A square that is smooth, symmetrical and has no such
  place needs the height to be a pair, which is what the entries with hidden numbers do.
- **The six nodes that are switched off.** Before the iterations, last node of the group: the page leaning by the
  full tilt whichever way the line points, the entry as it was before the seventh change. Second node of the
  group: the line back in the
  page c is nearer to, with the rest of c added as a height, the entry as it was before the sixth change. Fourth
  node: the line back on the
  x axis for every c, the entry as it was before the second change, with c counting 4 times beside the point. The
  Rabbit is then frayed and Twisted a lump. Sixth node of that group: one line at every distance from 0, the
  entry as it was before the fifth change. In the group of the pair: the single height back, the entry as it was
  before the third change. In the group of the turn: the larger turn t = hand·b·w ÷ r back, the entry as it was
  before the fourth change, and the Julia pictures as `docs/img/two-pages-own-line.jpg` shows them.
- **How much c counts beside the point.** Where the hand asks which page the point is nearer to, half of this is
  added: the square of c's distance from its own line, less the square of c's part off its page. It is 0 for a c on
  the x axis. Tried with the line in place: 0, a half, 1 and 2. With 1 and 2 stretched streaks come back on the
  middle body; 0 has a few more creases than a half. With the hand read from c's page alone the bodies are clean
  and their bulbs stretched.
- **The entry's first form** had the second factor of the hand read from c alone, with the line on the x axis:
  round bulbs round the waist of every body of the Basilica and stretched ones on top, on both sides. It is no
  longer a node. With the line on the x axis and the hand as now, the number of "What decides between a lump and
  separate bodies" was 1.34 for the Rabbit lying and standing, where Inflated on two pages has 0.28 lying and 1.34
  standing.
- **Tried and not kept, with the line on the x axis:** the sign of x alone (the Rabbit lying is separate bodies,
  the Rabbit standing a lump: the hand is right for one page only); the second factor fading smoothly to 0 halfway
  between the pages (lumps for the Rabbit both ways). Two more, both with the good growth beside the page and no
  turn. One pushes the sideways part toward its mirror image in the plane halfway between the pages: good beside
  both pages with only the tear at x = 0; the Basilica is clean with fewer bulbs on its skin, the Rabbit a lump.
  The other leaves the sideways part as the flat square has it and lets only the height's sign jump at x = 0, which
  a solid lying on the flat page cannot show: no frayed edge anywhere, and the Rabbit and Twisted are lumps. All
  three have the same growth beside the flat page; only the one with the turn keeps the Rabbit's bodies apart.
- **Tried and not kept, for the Mandelbrot picture, with the single height** (cuts only). The line taken the other
  way round, where a loop never mirrors the height: c's heights then add up all the way round a cycle and count
  nearly three times as much as a flat step of c (5.76 against 2.02 where it was measured), which gives flat
  cushions with standing bulbs and a heart with four points. The same with the height changing sign at the plane
  through the point c leaves alone: the bulb of period 4 breaks. The same with c's height counted by how far the
  new point has turned from the bulb's own direction: the bulbs of period 3 and 4 are round discs with bulbs on
  the rim, and the heart still has four points.
- **Tried and not kept, with c's own line:** the line taken the other way round (the same Julia solids for a flat
  c; the Mandelbrot picture is thin plates, a star with four points seen along the x axis). The turn in three
  other forms, before the fourth change took the fourth: ÷ (r + |a|) with the plain product b·w (the Rabbit's
  bodies rounder and fuller, the bulbs between the Basilica's pages more numerous and drawn out); growing evenly
  with the angle at the larger size (smaller and rounder bulbs on the Basilica, a rougher Rabbit, bulbs of the
  Mandelbrot picture as flat as with the larger turn); and the larger turn itself, now the switched-off node.
- **Drawn by walking to the solid** in both pictures.

**Inflated on two pages, made symmetrical, step 9** is step 8 with one node changed: the hand of the turn is −1
everywhere. Added late on 30 December, right under step 8, after the user asked for the seams that show in the
Mandelbrot picture from 3 rounds on to be fixed. Pictures: `docs/img/two-pages-seams.jpg` (step 8 against step 9 at
3 and at 80 rounds, each switch of step 9, and the Julia pictures) and `docs/img/seam-free-rules.jpg` (five other
rules without a tear, drawn outside the tool).

- **Where the seams come from.** Steps 1 to 8 multiply the turn t by hand = sign(a) · sign(b² − w² + cpage). Each
  sign is a jump in the square: the first across the plane through 0 square to c's line (a = 0), in since step 1;
  the second across the surface on which the point is as near one page as the other, in since step 2. At 3 rounds
  the Mandelbrot picture is the surface on which the third point of the run of 0 is a set distance from 0, so a
  jump in the square is a step in the surface. Drawn at 3 rounds with one sign at a time: the second sign alone
  draws the polygon of seams on the side of the body, the first alone the line down its back, and with neither no
  step is left. The seams did not come in at step 4 or 5. Step 5 shows more of them than step 8; which of the
  changes of steps 6 to 8 took the others away was not taken apart. Inflated and Inflated on two pages have neither
  sign and no seam.
- **What each sign is for.** Beside the flat page the size of the pair is multiplied by 2·|a + t·b ÷ w|, and t is
  hand·b·w ÷ (r + |a|) there. With hand = +1 that is 2·r, as much as the page grows, on the whole side of 0 where a
  is above 0; on the other side it falls to 0 at 60° from the line and comes back. With hand = −1 it is the other
  way round. sign(a) takes the right hand on each side, and the plane between the two sides is the tear. The same
  holds beside the page square to the line with b and w changed round, and there the right hand is the opposite
  one: that is sign(b² − w²). Drawn at 40 rounds with one sign left out: without the second, the Basilica has round
  bulbs seen from the side and streaks seen from above. Without the first, and with hand = +1, the bulbs along both
  pages of the Mandelbrot picture are drawn out into striped bands. So neither seam can be smoothed away inside
  this rule: each is the line along which two good halves are stitched.
- **Why hand = −1.** a is below 0 on the side of 0 where the point lies that c's rule leaves alone. With hand = −1
  the Mandelbrot picture at 80 rounds is step 8's to the eye: the same heart with small bulbs on its skin, the same
  bulbs on the two pages, the same ball round −1, and seen along the x axis the same disc. With hand = +1 it has the
  striped bands. The pictures say that the run of 0 spends its rounds on that side of 0; the run itself was not
  traced.
- **What it costs.** A start of the Julia picture lies on either side of 0, so half of every Julia solid has the
  hand that is wrong for it. The Basilica and the Rabbit are step 8's bodies with streaks on them: bulbs drawn out
  along the body, most on the middle body.
- **The two switched-off nodes**, both in the group of the hand. The first puts the change of way across c's line
  back: the streaks on the Julia bodies go, and the line down the back of the Mandelbrot picture at 3 rounds comes
  back. The second puts the change of way between the pages back: the polygon of seams comes back. With both
  switched on the entry is step 8, pixel for pixel (checked on four pictures).
- **Left over at 3 rounds:** one crease on the diagonals between the pages, seen along the x axis. It is where the
  page c is nearer to changes. With the turn kept one way the two pages are no longer treated alike, and the rule
  takes the nearer page as the good one.
- **Why a rule of this kind has a seam, a crease, a pinch or a ring**, worked out on paper; the rules drawn agree.
  Take a rule on three numbers that reads only the size of the height, sends a point and the point opposite it to
  one place, and is the flat square on both pages. Look at what it does to directions. The half ball of directions
  above the flat page, with opposite directions taken as one, is a disc. Its rim (the flat page) has to go once
  round the rim. Its middle (straight up) has to go to the direction of −x, which lies on the rim, because the
  upright page is the flat square too. A disc cannot be laid onto a disc with its rim on the rim and its middle on
  the rim as well, unless the map tears (the seams of steps 1 to 8), folds (creases), winds three times round −x (the
  heart is then pinched to a star with four points), or squashes a ring of directions onto one (rings; in Inflated
  on two pages the stretched bulbs at 128° on the flat page). These four are faults this list already had.
- **The same thing seen beside the flat page.** A small height has to grow by 2·r all the way round 0, forward in
  front of 0 (the upright page: 2·x·h with x above 0) and backward behind it. One real number goes from forward to
  backward only by a jump or through 0. A pair does it by turning: the pair times 2·(x + i·y) has the size 2·r
  everywhere and no jump. That is the square of two complex numbers, (z₁, z₂) → (z₁² − z₂², 2·z₁·z₂), beside both
  pages. Step 4 already turns its pair this way, but its square reads only the pair's size, so the jump stayed in
  the part of the turn that goes back into the flat part.
- **In four numbers the skeleton is forced**, on paper. A square on four numbers that sends a point and its opposite
  to one place, with no tear, no fold and nothing squashed, is a map of the ball of directions in four numbers onto
  itself that is two to one over the directions taken in pairs. The only such map of the least degree is branched
  along two linked circles, which is what the square of two complex numbers is. With the two pages and their mirror
  images kept, the two circles meet the picture on the two diagonals across the x axis, the places where the tears
  of steps 1 to 8 cross. What that square lacks is known (corners, stacked discs): away from the pages it stretches
  by different amounts in different directions, and near its two circles without bound.
- **A number of a size and two angles.** Inside the two complex numbers lie the points whose two halves have one
  size: r·(cos α·cos β, sin α·cos β, cos α·sin β, sin α·sin β), with tan α = y ÷ x and tan β = h ÷ x. Both pages
  are among them. Two of them multiply by multiplying the sizes and adding the angles, and the product is one of
  them again; the square doubles both angles and stretches by 2·r in every direction, with no tear, fold or branch.
  Two of them do not add to one of them, and their directions lie on the skin of a ring (two angles), not of a
  ball. Every rule on three numbers above is this square seen through some way of laying a ball on a ring, and the
  seam, the crease, the pinch and the squashed ring are the ways that can fail. This is the note of 30 December on
  two angles and the skin of a ball, from the other side.
- **Drawn outside the tool, without a tear**, each on the x axis with a single height unless said
  (`docs/img/seam-free-rules.jpg`). (1) A turn that winds three times round −x: smooth at 3 rounds but for four
  creases that meet at the back; at 40 rounds the heart is a star with four points seen along the x axis; the
  Basilica has round bulbs on top, round the waist and between the pages; the Rabbit is a lump. (2) The square of
  two complex numbers with its length set, with its two sizes shared, and with both sizes set alike: smooth at 3
  rounds, striped lumps at 40, a Basilica of stacked discs. (3) Inflated with the direction its heights run to
  pushed off the height axis: smooth at 3 and at 40 rounds, bulbs round the waist only. (4) The half ball of
  directions doubled the way a square of paper is folded, which is the flat square on both pages and stretches by
  2 in every direction: no steps at 3 rounds but a faceted body; rough at 40; the Basilica has round bulbs on top,
  round the waist and between the pages, with creases on the big body; the Rabbit is shredded. (5) The square of
  the size-and-two-angles number, c added in four numbers and the sum set back onto such a number: a smooth pillow
  at 3 rounds, a striped diamond at 40, a Basilica of rings.

**Why step 9 has no bulbs between its pages**, measured late on 30 December after the user's "the new approach
seems great. Now figure out why there aren't surface bulbs that we expect". Read as: the bare skin between the two
rows of bulbs in the Mandelbrot picture. Sheet: `docs/img/step9-between-pages.png`. Every number below comes from
the tool's own nodes run on the processor (checked: each of the twelve entries used is the flat square on both
pages to 1e-15, and step 9 with both switches on is step 8 exactly).

- **What the picture holds.** Cut by planes through the x axis and coloured by the period the run of 0 settles
  to, step 9's Mandelbrot solid is the whole flat set at 0° and at 90°, and at 15° to 75° only the heart and the
  ball round −1. Those two are bodies of revolution. Every bulb of period 3 or more stands on a page.
- **A bulb is a ball round a place where the run of 0 comes back to 0.** The rule stretches by about twice the
  distance from 0 every way, so a cycle holds only while one of its points is near 0: for the bulb of period 3,
  nearer than 0.19. Followed from the flat middle c = (−0.122561, 0.744862) turned about the x axis, that cycle is
  there at every tilt up to 45°. Its growth number rises by 0.089 a degree and passes 1 at 11.2°. The run of 0
  misses 0 after 3 rounds by 0.083 at 5°, 0.162 at 10°, 0.230 at 15°, 0.285 at 20°, which is 1.27 × c's distance
  from the page; inside the page it misses by 2.02 × the distance from the middle. So the bulb reaches 0.094
  from its middle in the page and 0.15 off it.
- **Not the turn.** With the turn at 1, 0.5, 0.25, 0.1 and 0 times its size the bulb of period 3 ends at 11.2°,
  11.8°, 12.1°, 12.2° and 12.4° off the page. The guess that the turn cuts a ring down to a ball was wrong.
- **A census of those places.** The places c where the run of 0 is back at 0 after 3, 4 and 5 rounds, in the
  quarter of space from tilt 0° to 90° and away from the x axis (every local minimum of the miss on a grid of
  200 × 96 × 46, refined in all three numbers; a finer grid finds more of the smallest). On the two pages every
  entry but Inflated has 2, 4 and 12, the flat set's own. Between the pages:

  | Entry | 3 rounds | 4 rounds | 5 rounds | nearest miss |
  |---|---|---|---|---|
  | Inflated | 0 | 0 | 0 | none below 0.25 |
  | Inflated on two pages | 0 | 1 (11.7°) | 4 (15°, 29°, 52°, 67°) | |
  | Symmetrical, step 1 | 0 | 0 | 6 | |
  | step 2 | 0 | 0 | 4 | 0.033 |
  | step 3 (the line read from c) | 0 | 0 | 0 | 0.039 |
  | step 4 (the height a pair) | 0 | 0 | 0 | 0.227 |
  | steps 5 to 9, and without a tear | 0 | 0 | 0 | none below 0.24 |

- **A bulb stands at every such place**, with the period of the rounds (29 places looked at in two rules). In
  Inflated on two pages the one of period 4 is 0.07 long, 0.08 out and 0.18 across; those of period 5 are 0.01 to
  0.04 wide and two to four times as far across.
- **Two things take the places away**, found by switching inside step 9. Its node "the height alone, without the
  hidden number" and its node "the line is the x axis for every c":

  | Step 9 | 3 rounds | 4 rounds | 5 rounds |
  |---|---|---|---|
  | as built | 0 | 0 | 0 |
  | the height alone | 0 | 0 | 0 (nearest miss 0.005) |
  | the line on the x axis | 0 | 0 | 0 (nearest miss 0.020) |
  | the height alone, the line's direction on the x axis, c's plane still read | 0 | 0 | 2 |
  | the height alone, the line read from c, c's plane not read | 0 | 0 | 2 |
  | the height alone and the line on the x axis | 1 (49.8°) | 4 | 11 |
  | the same with the larger turn | 1 | 2 | 12 |
  | the same with both changes of way | 2 | 5 | 13 |

  The place of period 3 at 49.8° lies at x = −0.369, 0.735 from the x axis, and its bulb is 0.16 long, 0.13 out
  and 0.23 across: the size of the bulb on the page. It is no turned copy of the flat middle.
- **Why the hidden number does it**, on paper; every entry with a hidden number agrees (steps 4 to 9, without a
  tear, and the two complex numbers with shared sizes: none between the pages). To be back at 0 every number of
  the point has to be 0. With a hidden number that is four numbers, and c has three to choose from. On a page the
  hidden number stays 0 by itself. Off the pages it does not.
- **Why reading the square from c does it** was not traced. What is seen: with the line read from c, the run of 0
  of a tilted c stays near the flat run of the c with the same x and the same distance from the x axis, in c's own
  plane (at 10°, after 3 rounds, 0.027 from it in the plane and 0.165 off the plane). So the only places where it
  comes near 0 are the flat set's own middles turned round the x axis, and there it misses by its part off the
  plane. Between the pages step 9 is the flat picture spun round the x axis with all but the heart and the ball
  round −1 faded out.
- **What the two things were for.** With the height alone and the line on the x axis the heart is no ball and the
  solid is a rough striped lump (second half of the sheet), as steps 1 and 2 were. Steps 3, 4 and 7 cured that and
  took every bulb between the pages away in the same stroke.
- **Not the number of square roots**, a guess that was counted and did not hold. Mean number of square roots of a
  direction, and how many times the square wraps the directions: the quaternion's square 2.00 and 0; Inflated 2.00
  and 2; Inflated on two pages 2.39 and 0; step 8 3.25 (torn); step 9 2.44 and 2; the square folded like paper
  3.99 and 2; the Mandelbulb at power 2 4.00 and 0; the size-and-two-angles square laid into three numbers 3.91
  and 0. The last has the most places between the pages of any rule counted (1, 4 and 24 against 2, 4 and 12 on
  the pages; most of its bulbs are specks under 0.006 and its heart is cut by a wedge of period 2). The two before
  it have four square roots and no place between the pages.
- **What follows**, not tested as a rule. Bulbs between the pages have come only from a square that is one fixed
  square on three numbers: nothing in it read from c, and no hidden number. Open: such a square whose heart is
  still a ball.

**A step 10 that was tried and not kept**, 31 December, after the user's "did you fix the issue in a new approach or
no?". No: nothing was added to the tool. Sheet: `docs/img/step10-test.png` (cuts of step 9 three ways, and three
solids at 80 rounds). The test corrected two points of the section above.

- **The test.** Step 9's square read two ways and mixed by the point's distance from 0: read from c near 0 (which
  makes the heart a ball), and with the line on the x axis far from 0 (where a bulb's cycle spends its rounds); the
  height alone in both, so three numbers. With z' = wt·A(z) + (1 − wt)·B(z), wt = 1 ÷ (1 + (|z|² ÷ 0.8)³). Built
  into the tool as nodes and checked against the processor rule to 2e-15, then taken out again.
- **On the processor it looked right.** Between the pages the run of 0 is back at 0 at 2, 6 and 14 places after
  3, 4 and 5 rounds (2, 4 and 12 on the pages); the bulb of period 3 at 22.7° is 0.19 long, 0.14 out and 0.23
  across; cuts at eight tilts after 600 rounds show a round heart with bulbs on it.
- **As a solid it is a rough striped lump**, at 24, 80 and 300 rounds, with step 9's clean heart gone. Maps of
  which places are still inside after 80 and after 300 rounds, at ten tilts, say why. The bulb of period 3 is
  there at every tilt from 0° to about 30° and slides toward the heart's front as the tilt grows: a band round the
  heart, not a row of bulbs. Near 45° the heart's front is a thick fringe of places that leave slowly. The Rabbit
  and the Rabbit standing are shredded, because far from 0 the line is the x axis; the Basilica is step 9's.
- **First correction: the switch "the line is the x axis" does more than that for a tilted c.** In steps 8 and 9
  that node sets the line and the plane but leaves the page's lean, so the point is turned about the x axis by
  c's tilt before every square. The rows "the line on the x axis" of the table above were measured with that turn
  in. A square that reads nothing from c at all (the turn taken out too) has 0, 1 and 4 places between the pages,
  like Inflated on two pages. The 1, 4 and 11 came from the turn. So "What follows" above does not hold as
  written: the places came from a turn that follows c's tilt, which is the way already known to draw bulbs out
  into bands (the caution on turning by an amount read from c's tilt).
- **Second correction: a bulb does not need a place where the run of 0 comes back to 0.** Step 9 with its node
  "the height alone" switched on has no such place between the pages (census above), and yet every bulb is there
  at every tilt: full on the pages, a flat cap between them (second row of the sheet). With the page's lean taken
  as the full tilt as well, the caps are nearly full bulbs at every tilt (third row): the flat set spun about the x
  axis. A place where the run of 0 comes back marks the middle of a bulb that is a ball. A bulb that runs round
  the heart as a band has none.
- **What that says about step 9.** Its hidden number is what cuts each bulb's band down to a ball on the page.
  Without the hidden number every bulb runs round the heart; with it a bulb ends 11° off its page. So the bare skin
  between the pages is not a place where bulbs failed to appear. It is where the bands were cut away.
- **Also tried: the diagonals as pages.** The turn of step 9 is 0 on the two pages. With sin(4·angle) ÷ 4 in place
  of the angle from the nearer page it is 0 halfway between them too, with no tear and no crease. As a fixed
  square on the x axis with the height alone: the whole flat set stands on the diagonals as well (the census finds
  its middles at 45.0°), the bulbs are slivers at 11°, 22.5° and 34°, and the heart is round in cuts after 300
  rounds; the solid at 80 rounds is a speckled, striped lump, and the Rabbit is shredded. With step 9's own
  reading from c and the height alone it gives the bands again. With the pair it changes nothing between the
  pages, because the hidden number is fed wherever the point is off the page it is measured from.
- **Open.** Balls between the pages need the hidden number, or whatever takes its place, to let go at single
  places between the pages, and not along whole pages. Measuring the height from the nearest of more pages would
  do that by folding, which the user has turned down.

**Inflated on two pages, made symmetrical, step 10** is step 9 with the tilt of c's plane read another way. Added
on 31 December, right under step 9, after the user's "just keep going". Picture: `docs/img/step10-diagonals.jpg`
(step 9 against step 10: the Mandelbrot solid at 80 rounds from two sides, at 3 rounds, and one Julia solid).

- **Why step 9's skin is bare, in one line.** Step 9 leans the page against c's own plane by the tilt of that
  plane from the page c is nearer to. Wherever the lean is not 0 the point is off the page it is measured from, the
  hidden number is fed, and the bulb's cycle breaks: a bulb of period 3 is gone 11° off its page (the section on
  the step 10 that was not kept, above). The lean is 0 on the two pages and nowhere else.
- **What was changed.** With ta = atan(tq) the tilt as an angle, the lean is read as tf = sin(4·ta) ÷ 4. te =
  tan(tf) stands where step 9 has tq in the two lines that lay the lean (ti = ur·te before the run, ti = (lean·ur +
  1 − lean)·te at every step), and (cos tf, sin tf) where it has (kv, kw) in the first turn back after the square
  (nt, nn). The reading of the point into c's plane and the last turn back into space keep the tilt itself. Beside
  a page tf is ta. On a diagonal it is 0 again: a c there is squared flat in its own plane, and the run of 0 never
  leaves that plane.
- **Checked on the processor.** For a c on a page step 10 is step 9 exactly (5000 points, difference 0). For a c
  on a diagonal and a start in c's plane it is the flat square to 1.6e-15. The program in the tool agrees with the
  rule that was tested to 8e-10 (the tested rule had 4 + 1e-9 for the 4). Step 9 in the tool is unchanged.
- **The Mandelbrot solid.** At 80 rounds: step 9's clean heart with eight rows of bulbs, four on the pages and four
  on the diagonals, each row the flat picture's own (seen along the x axis: eight groups where step 9 has four).
  Cuts at nine tilts after 300 rounds: the bulb of period 3 is whole at 0°, 45° and 90°, squashed at 5° and 40°, a
  sliver at 11° and 34° and gone from 17° to 28°, so the rows are rows of balls. The heart is round at every tilt.
  At 24 rounds the same, frayed. At 3 rounds it is smooth from both sides, and the crease that step 9 has on the
  diagonals is gone: tf passes through 0 there, where step 9's tilt jumps from one page's to the other's.
- **The Julia solids.** For a c on a page they are step 9's, pixel for pixel but for the text in the corner
  (Basilica, Rabbit, Rabbit standing). For a c on a diagonal the solid is the flat c's solid turned an eighth of a
  turn: the Rabbit at 45° is separate bodies, where step 9 draws two specks, because that c is outside step 9's
  Mandelbrot solid. A Rabbit at 22.5° is shredded in both.
- **Its two switched-off nodes.** "tf = ta" is step 9. "tf = sin(8·ta) ÷ 8" makes eight planes pages: the small
  bulbs stand in sixteen rows, and the larger ones, which are wider than the gap between two rows, run together
  into beaded bands round the heart. Still smooth at 3 rounds.
- **What it does not do.** The skin between two rows is still bare, about 23° to each side of a row. The number of
  pages is chosen: four is the most that keeps the bulbs of period 3 apart. The Julia solids of a flat c do not
  change at all: their bodies carry bulbs on two pages as before.
- **Tried on the way, by changing step 9's nodes in the tool for one picture, and not kept.**
  1. *The point's own turn 0 on the diagonals too* (eps = sin(4·angle) ÷ 4 with the change above). The Basilica has
     eight bulbs round each body seen along the x axis, on ribbed bodies; the Mandelbrot heart gets lobes with dark
     creases between them.
  2. *A bulb at single places: no lean where c's tilt fits its own inner angle.* θ is the angle of the point c's
     rule leaves alone, in c's plane (cos 2θ = u2r), φ the tilt. The lean was made 0 on the two pages and where
     cos 2φ = cos 2θ, or, alike for both pages, where cos 4φ = cos 4θ. Three forms: f ÷ √(f′² + 16·f²) with f =
     ½·sin 2φ·(cos 2θ − cos 2φ); arches of a sine, or of a rounded triangle, between neighbouring zeros; and the
     smooth ½·S·(1 − S²·T² ÷ (T⁴ + ε⁴)) with S = sin 2φ, T = sin 2θ, sharpened and capped. On the processor each
     kind of bulb stands at its own tilts: period 3 at 60° (30° and 60° in the form alike for both pages), period 5
     at 36° and at 72°, with a round heart. As solids at 80 rounds: a clean heart with bulbs at many places, in the
     second form a crown of twelve bulbs of period 3. The faults: at 3 rounds a lens of creases, or a fan of facets
     and a line along the flat page, where two zeros come together; and the bulbs of period 3 are 30° apart, lean
     over and run together through slivers (the smooth form: one band from 25° to 65°). θ changes by about 6° to
     each side inside the bulb of period 3, so the place with no lean slides across the bulb.
- **Learnt from them.** Two places with no lean give two balls only if they are far enough apart: a smooth lean
  that grows as fast as the tilt beside each of them reaches (their distance ÷ π) between them, and a bulb of
  period 3 needs 11°. For period 3 that is about an eighth of a turn. Smaller bulbs could stand closer, but no
  smooth quantity read from c knows how large the bulb at c is.

**A way to name the bulbs of a Julia solid**, 31 December, made for the user's comment on step 10 ("there has to
be a better way to name/identify bulbs"). A bulb on a body is named by the page it stands on and its angle round
the body, measured from the body's end toward +x: `xz` is the upright page (the tool's side view), `xy` the flat
page (the view from above); 0° is the +x end, 90° the bulb on top, 180° the −x end. The user's bulb is **xz 45**.
Picture: `docs/img/basilica-45-bulbs.png` (step 10's Basilica from the side and from above, the eight bulbs at 45°,
135°, 225° and 315° circled: green where the bulb is a ball, red where it is not).

**Inflated on two pages, made symmetrical, step 11** is step 10 with the way of the turn following the point
again. Added on 31 December, right under step 10, for the user's first comment of that day: of the bulbs halfway
between the bulb on top and the place where two bodies meet, the one toward +x on the upright page is the right
one, and all should be like it. Pictures: `docs/img/step11-basilica.jpg` (the Basilica of steps 10 and 11 from the
side and from above) and `docs/img/step11-seams.jpg` (the Mandelbrot solid of both at 4 and 6 rounds).

- **What the user saw, in the names above.** In step 10's Basilica xz 45 and xz 315 are balls and xz 135 and xz 225
  are flattened (wide ovals seen from above). On the flat page it is the other way round: xy 135 and xy 225 are
  balls, xy 45 and xy 315 are stretched up and down. The view from below is the view from above.
- **Why.** Beside a page the turn makes a small step off the page grow as much as the page does (2·r where the
  flat square grows by 2·r), and a bulb on the page is then a ball. With the turn t = hand·τ, τ = s·eps ÷ (r + |a|),
  the off-page part beside the flat page grows by 2·|a + hand·(r − |a|)| and the part across the line beside the
  upright page by 2·|a − hand·(r − |a|)|. That is 2·r only for hand = sign(a) beside the flat page and for
  hand = −sign(a) beside the upright page. Steps 9 and 10 have hand = −1 everywhere: right beside the flat page
  behind 0 (x < 0 on the Basilica) and beside the upright page in front of 0 (x > 0). That is the user's bulb, and
  it is why the Basilica is not the same left and right although its c lies on the x axis.
- **What was changed.** hand = sign(a)·sign(page) with page = b² − w² + cpage: the side of 0 the point is on,
  times the page it is nearer to. That is step 8's hand; everything else is step 10. Each of the two signs has a
  switched-off node that takes it out (ha = −1, hp = 1); with both switched on the entry is step 10.
- **A model that made the search quick.** For a c on its own line only three sizes count: a, B = |b| and W, the
  size of the pair. Step 8's rule on them is (B + i·W) → 2·(|a| + i·σ·τ)·(B + i·W) with σ = sign(B − W), and then
  the two sizes taken positive; step 9's is 2·(a − i·τ)·(B + i·W). Drawn from the sizes alone, both give the
  entries' own Basilicas.
- **What it draws.** Basilica: the same left and right, the same from the side and from above, every one of the
  eight bulbs a ball, small round bulbs all over the skin, a few chevron marks on the diagonals (step 8's picture).
  San Marco: the same. Rabbit lying, standing, and at 45°: separate round bodies with fewer streaks than step 10.
  A Rabbit at 20°: shredded, as in step 10. A c on the heart's edge (−0.5 + 0.5·i): a cloud, as in step 10.
  Mandelbrot at 80 rounds: step 10's heart and its eight rows; the ball round −1 is rougher and has more loose
  dust. At 24 rounds: rough, as step 10.
- **What it costs.** The rule is torn where the hand changes. At 3 rounds the Mandelbrot solid is smooth to the eye
  from four sides (one very faint line from one of them). At 4 rounds one curved seam and one S-shaped seam show, at 6 rounds rings of creases at the front;
  each of the two changes of way brings one family (switched on one at a time). They are fainter than step 8's,
  whose solid is cracked like a shell at 4 rounds; why was not traced. Step 10 has none.
- **Tried first, to get the balls without a tear, on the Basilica from the sizes alone** (none is in the tool):
  1. *Both sizes only grow* (nB = 2·B·√(a² + W²), nW = 2·W·√(a² + B²), and the same with sums). All eight bulbs
     are balls, the solid is symmetrical, and the skin between the pages is bare.
  2. *The hand as the cosine of an angle that follows the place* (cos 2φ, and two sharper forms). Bare skin; the
     small bulbs come back only as the form gets as sharp as the tear.
  3. *The turn 0 on the diagonals* (τ ∝ sin 4φ). Eight bulbs round each body seen along the x axis; the bodies
     ribbed with rings.
  4. *The change between the pages made smooth over a narrow or a wide band.* Bulbs all over, and thin blades on
     the diagonals seen along the x axis.
  5. *One way everywhere, the size of the turn following the page* (τ = eps·(r + a·cos 2φ): right growth beside
     both pages on both sides of 0, no change of way). The 45° bulbs are balls; the skin is swirled and scratched
     all over.
  6. *No change of way across the line, the turn's size taken with the sign of a* ((r − a) in place of r − |a|,
     and its mirror image). Faceted bodies with few or no skin bulbs.
  7. *The same without a turn at all* (b′ = 2·b·(a + (r − a)·o² ÷ s), o′ = 2·o·(a + (r − a)·b² ÷ s), which winds
     three times round the line behind 0; its mirror image; both made even). Swirled lumps that fill the view.
  8. *In the tool: a hidden partner for b*, turned by the angle of (a, w), so that the change across the line is
     a turn and not a jump. The Basilica is step 8's to the eye. The Mandelbrot solid at 4 rounds has deeper creases than
     step 11, and the ball round −1 is frayed at 80 rounds.
- **Learnt from them.** The small bulbs on the skin between the pages come from surfaces that the turn swings
  exactly onto a page (nB = 0 or nW = 0), near a = 0. A rule in which both sizes only grow has none and a bare
  skin. A hidden direction in place of a sign makes such a surface a line, and the skin bulbs go with it. So the
  skin bulbs need signs, and a rule on signs that is right beside both pages on both sides of 0 changes way
  somewhere: either a tear (seams), or a narrow band (blades), or a wide one (ribs, rings).

**Inflated on two pages, made symmetrical, step 12** is step 11 with more pages where the bulbs are smaller.
Added on 31 December, right under step 11, for the user's second comment of that day: no bulbs between the rows on
the Mandelbrot heart, where the Julia solids are covered with them. Picture: `docs/img/step12-rows.jpg` (steps 10,
11 and 12 at 80 rounds, from an angle and along the x axis).

- **The fix of step 11 did not help here.** Step 11's Mandelbrot skin is as bare between the rows as step 10's.
- **Why there is room.** A bulb is cut away where the page leans by as much as the bulb is wide, seen from the x
  axis: 11° for the bulb of period 3. For a bulb of period q on the heart that half width is about
  1 ÷ (2·q²·sin²u·cos u) radians with u = π·p ÷ q: 8.5° for period 3, 5° for period 4, 4° for period 5, and it
  tends to 2.9° toward the cusp. Small bulbs can stand closer together than large ones.
- **What was changed.** The tilt is read as a mix of four waves, w4, w8, w12 and w16, for 4, 8, 12 and 16 pages:
  wN = asin(0.98·sin(N·ta)) ÷ (0.98·N), a rounded triangle that is 0 on its pages, grows as fast as ta beside
  them and reaches 1.4 ÷ N between two pages (a sine reaches 1 ÷ N, which is why step 10's switch for eight pages
  lets the larger bulbs run together). Which wave counts follows th, the angle of the point c's rule leaves alone
  in degrees (a bulb of period q stands on the heart where th = 360 ÷ q): w4 above 112.5, w8 from 109.8 down to
  67, w12 from 66.2 down to 49.6, w16 below 49. Each change-over is a smooth step in a narrow range of th that
  lies between two bulbs. Three switched-off nodes: four pages by a sine (step 11), eight pages everywhere, and
  the tilt itself (step 9's reading).
- **Tried first, by changing step 10's node for one picture.** The rounded triangle for 8 pages everywhere: the
  bulbs of period 4 and 5 are separate balls in sixteen rows, the bulbs of period 3 a crown of sixteen that touch.
  For 12 pages everywhere: period 5 separate, period 4 a ring of beads, period 3 a band. A first mix that changed
  over halfway between two bulbs of the heart (pages = 4·(360 ÷ th − 2), from 4 to 16): the wanted rows, with
  thin arcs on the diagonals where a change-over crosses a bulb, and the bulbs of period 5 nearly
  touching in twenty-four places.
- **What it draws.** Mandelbrot at 80 rounds, seen along the x axis: the bulbs of period 3 at eight places, those
  of periods 4 and 5 at sixteen, periods 6 and 7 at twenty-four, the smaller ones at thirty-two, separate
  balls as far as the picture shows; the front half of the heart is covered with rings of bulbs. From the side and from above the solid is
  the same. At 3 rounds: smooth from the side, a faint fan of spokes seen along the x axis. Julia: every
  picture of a c on a page or on a diagonal is step 11's, pixel for pixel (Basilica, Rabbit, Rabbit at 45°).
- **What it does not do.** The skin beside the bulbs of period 3 and behind them is still bare: only a bulb of
  period 3 could stand there, and a second one between two rows touches its neighbours. The rows are still rows:
  each carries the flat picture's own bulbs, and no smaller bulb stands between two large ones at one place of
  the heart, as on a Julia body. The numbers of pages and the four change-overs are chosen by hand. A Julia solid
  of a c between two rows (Rabbit at 20°) is a few specks. The seams of step 11 at 4 rounds are its own too.

**Inflated on two pages, made symmetrical, step 13** is step 10 without the turn. Added on 31 December, under
step 12, for the user's comment on steps 11 and 12: the bulb on top of the Rabbit's middle body (xz 90, see
`docs/bulb-names.md`) is right in step 10 and "doubled and mirrored" in step 12, the same on Twisted; and the
seams have to go at every number of rounds, not only at 3. Picture: `docs/img/step13-top-bulb.jpg` (the Rabbit's
and Twisted's top bulb in steps 10, 12 and 13, the Basilica of steps 10 and 13, step 13's Mandelbrot solid at 4, 6
and 80 rounds).

- **Why step 12's top bulb is doubled.** Steps 11 and 12 turn one way in front of 0 and the other way behind it
  (hand = sign(a)·…). Beside the upright page the part across the line then grows by 2·r·sign(a): it jumps at
  a = 0, and the bulb on top of the middle body stands exactly there. Its front half and its back half are sent to
  mirror images of each other. On the Basilica the solid is its own mirror image across that plane and nothing
  shows; on the Rabbit and Twisted it is not.
- **What cannot be had together, and why** (worked out on paper; the switch sm = sign(a) below agrees). Call mb the amount b is multiplied by beside the upright page
  (b′ = 2·b·mb). A ball on that page needs |mb| = r. If the rule sends a point and the point opposite it to one
  place, mb at the mirror place is −mb. So going over the top from the front end of the line to the back end, mb
  changes sign: it jumps (a tear: steps 8, 11, 12) or passes through 0 (no ball there). With the 0 at the top
  there is no bulb on top (Inflated: mb = a). A rule with a whole bulb on top therefore has its 0 somewhere else
  on the upright page and is not the same in front of 0 and behind it: **a Basilica that is exactly the same left
  and right and a whole bulb on top exclude each other while b is one number with a sign.** The height has no
  such place: it is a pair, and only its size counts.
  *Wrong as it stands, found at the end of 31 December (step 14):* the argument takes for granted that the bulb
  on top gets its width from b. For a c on the x axis it can get it from the pair, and then the two go together.
  What the argument does show is narrower: such a rule has no single bulb on top of a body whose c lies off the x
  axis.
- **Tried on the way** (changes to step 10's node for one picture; none is in the tool):
  1. *A hidden partner for b*, so that b is a pair too (b′ = 2·(a + i·W)·b, o′ = 2·(a + i·B)·o). Basilica clean
     and symmetrical with bare skin. Rabbit: the bulb on top shrinks to a nub; Twisted: a loose bead over the
     body. The partner takes the part of b that the bulb needs.
  2. *One way everywhere, the turn's size right beside both pages on both sides of 0* (τ = eps·(r + a·cos 2φ)).
     The Rabbit's top bulb is one bulb. Its bodies are faceted with sharp creases, the Basilica ribbed and
     swirled seen along the x axis. Cause, on paper: near the line itself the rule then turns points beside the
     flat page one way and points beside the upright page the other, so it cannot be differentiated at the line,
     and every place that is sent to the line is creased.
  3. *Step 10's turn with the right size beside each page and a change-over between them* (beside the flat page
     at 60° from the front end of the line, beside the upright page at 120°), wide, medium and narrow. Narrow:
     Basilica nearly the same left and right with all eight 45° bulbs balls, the Rabbit's top bulb whole, and a
     groove in the Mandelbrot solid at 4 rounds. The groove comes from the change-over beside the flat page alone;
     the one beside the upright page draws none.
  4. *No turn, the height multiplied by 2·√(a² + b²) everywhere.* Clean Basilica, smooth Mandelbrot solid, and the
     Rabbit's top bulb a nub: right above the top the flat square folds the height over (2·|a|·w), and this
     amount is 2·|b|·w there, so the place round the top is sent into a wedge and not onto a full neighbourhood.
  5. *Step 13 itself with its change-over moved toward the back end of the line* (a ÷ r = −0.7 in place of −0.5),
     *and with the height amount 2·√(a² + |b|³ ÷ √s)*, both for Twisted's curled middle body. Moved: Twisted has
     more loose sheets. Other amount: Twisted and the Rabbit's top bulb are much the same. Neither was kept.
- **What step 13 is.** With a, b, w as in step 8 (along the line, across it, the size of the pair), s = b² + w²
  and r² = a² + s:
  a′ = a² − s, b′ = 2·b·mb with mb = (a·b² + sm·r·w²) ÷ s, w′ = w·gain with gain = 2·√(a² + b⁴ ÷ s),
  and the result set to length r² as before. Beside the flat page mb is a and gain is 2·r; beside the upright page
  mb is sm·r and gain is 2·|a|. sm is +1 from the front end of the line over the top and −1 at the back end, and
  goes from one to the other in a narrow range round 120° (a ÷ r from −0.4 to −0.6), by a sine. Nothing is turned,
  nothing jumps. c's line, the tilt read as sin(4·tilt) ÷ 4 and the turning of the pair are step 10's.
- **Why 120°.** It is where step 10's mb passes through 0, and it was kept. On paper it is also the one direction
  on the upright page, off the line, that the flat square sends back to itself (twice 120° is 240°, which is 120°
  again when only the size of the height counts). Other places were not tried, so this is not tested.
- **Switched-off nodes.** sm falling evenly from the top to the back end (step 10's wide change-over: the bulbs
  on the upright page behind the top are flattened into discs); sm = sign(a) (the jump at the top: the Basilica is
  exactly symmetrical and the Rabbit's top bulb is doubled and mirrored, which is the user's fault of step 12
  reproduced by one line); gain = 2·√(a² + b²) (the nub of try 4).
- **What it draws.** Rabbit: separate round bodies with a smooth skin; on top of the middle body one bulb with
  one smaller bulb beside it, not mirrored, with fewer small bulbs on it than step 10's; a dotted line of small
  bulbs up each body along the upright page. Rabbit standing and at 45°: the same solid turned. Basilica and San
  Marco: nearly the same left and right and from the side and from above, the eight 45° bulbs balls, the skin
  smooth, with one dotted line of small bulbs across each quarter of a body and nothing else between the pages.
  Period 4: separate round bodies. Twisted: separate bodies with twisted ridges; one bulb on top of the middle
  body, and the body under it curled. A Rabbit at 20° (c between a page and a diagonal): curled sheets, as bad as
  step 10. Mandelbrot at 3, 4, 5, 6, 8, 10 and 12 rounds, from one to four sides each: no seam; the pictures at 8 to 12
  rounds are step 10's to the eye. At 24 rounds the front of the heart has more ripples than step 10's. At 80
  rounds: step 10's heart and eight rows, the bulbs of period 3 cleaner, and a thin thread from one bulb of period
  3 to the next round the heart.
- **What it does not do.** The skin of a Julia body between the pages is bare but for the one dotted line: no
  bulb at yz 45, and none on either side of it. The bulbs near xz 120 are squeezed. The Basilica is not exactly
  the same left and right. Twisted's bodies are not round. The Mandelbrot solid has bulbs in rows only, as step
  10.
- **Learnt from it.** The turn was never needed for a ball: what a ball needs is the right amount beside each
  page, and two amounts mixed by shares give it without a jump. The small bulbs on a body's skin all come from
  places where one of the two amounts passes through 0; step 13 has one such sheet (from the flat page at the top
  to the upright page at 120°), and on paper its one dotted line of bulbs lies on it.

**Inflated on two pages, made symmetrical, step 14** has a new square for a c near the x axis and is step 10 for
a c well off it. Added at the end of 31 December, under step 13, for the user's comment on step 13: the small
bulbs on the Basilica's skin are not the same on both sides, the bulbs on its top bulb (xz 90) are not complete,
the skin is too bare, and the place yz 45 is open. Picture: `docs/img/step14-basilica.jpg` (the Basilica of steps
10, 13 and 14 from the side, its top bulb close up, and the view along the x axis).

- **Why the Basilica of steps 9, 10 and 13 is lopsided.** The flat square sends z and −z to one place. In the
  sizes the rule reads (a along the line, b across it, w the size of the pair) that is: (a, b, w) and (−a, −b, w)
  give the same a′, b′ and w′. Together with the mirror in the line (b′ changes sign with b) it makes b′ change
  sign with a, and a′ and w′ the same for a and −a: the solid of a c on the x axis is then the same left and
  right. Step 10's one-way turn does not do this, and step 13's b′ = 2·b·mb has mb = r near the top on both sides
  of 0, where it would have to change sign.
- **What follows from it.** If b′ changes sign with a, b′ is 0 on the whole plane a = 0: the plane through 0
  square to the line (the yz plane) is sent into the upright page. The bulb on top of a body cannot get its width
  from b′ then. Try 4 under step 13 shows what happens if the pair simply grows by 2·ϱ (ϱ = √(a² + b²), the size
  of the flat part): round the top (b′, w′) = w₀·ϱ·(sin 2φ, 2), a wedge, and the bulb is a nub (φ: the angle of
  the flat part, w₀: the height of the top).
- **The sheet.** Here the pair is multiplied by 2·ϱ·pf with pf = 1 − 2·(b ÷ ϱ)²·(w ÷ r)². pf is 1 on both pages
  and beside the line. Round the top it is cos 2φ, so (b′, w′) = w₀·ϱ·(sin 2φ, 2·cos 2φ): the angle about the
  height is doubled and the place round the top is sent onto a full neighbourhood. pf is 0 on a sheet from the top
  (at φ = 45°) down to the diagonal between the pages in the yz plane (yz 45) and back up (φ = 135°), and below 0
  inside it. The pair keeps its sign through the sheet (it comes out the other way round), so nothing is torn. On
  the yz plane the direction of the new point swings 26° up from the back end of the line, comes back to it at
  yz 45, swings 26° the other way and comes back again at the top. So three places of that plane are sent to the
  back end of the line: the bulb on the flat page (xy 90), a bulb at yz 45, and the bulb on top (xz 90).
- **What the new square is.** With s = b² + w², r² = a² + s and ϱ² = a² + b²:
  a′ = a² − s, b′ = 2·a·b·pb·pg, w′ = w·2·ϱ·pf, the result set to length r²;
  pb = (b² + (r ÷ ϱ)·w²) ÷ s (1 beside the flat page, r ÷ ϱ beside the upright one, where it makes a step off that
  page grow by 2·r); pg = 1 + sin²(2φ)·(w ÷ r)⁴ (1 on both pages, 2 at the top between them: it keeps the bulb on
  top round); pf as above. Nothing in it is read from c. It cannot be differentiated on the height axis of c's
  frame (a = b = 0), where the angle φ is doubled as by a cone; that is a line, and it showed no seam.
- **Why it is not used for every c.** A rule that reads only the size of the pair and sends a point and its
  opposite to one place gives every solid a half turn about the height. The bulb on top of a body stands on the
  axis of that half turn. For a c on the x axis the place it is sent to (the far end of the next body) lies on the
  line and is its own mirror image, and the bulb is whole. For the Rabbit that place lies off the line, and the
  four places round the top that are sent to it make a whorl of arms; the same whorl is on every body. Turning
  c's line by up to 30° either way did not cure it.
- **The hand-over.** ca = (c's distance from the x axis)² ÷ |c|², the square of the sine of c's angle off the x
  axis. hs rises smoothly from 0 at ca = 0.003 (3°) to 1 at ca = 0.03 (10°). b′ and the pair's amount are
  hs·(step 10's) + (1 − hs)·(the new square's), and the result is set to length r². Step 10's pair amount counts
  by its size, as in step 10; the new square's keeps its sign. The two angles are chosen by hand. Basilica, San
  Marco and the Airplane have hs = 0; Rabbit, Twisted, Kokopelli and the Dendrite have hs = 1.
- **Tried on the way** (none is in the tool):
  1. *The square of a size and two angles, laid evenly on the ball* (in ζ = (b + i·w) ÷ (r + |a|) it is
     ζ′ = 2·ζ·(1 + |ζ|²) ÷ (1 − ζ⁴) times √((1 + ζ⁴) ÷ (1 + |ζ|⁴)), with the angle about the line corrected so that
     a step off either page grows as much as the page). Exact on both pages to sixteen places, the growth right
     at eight angles. Every direction has four that are sent to it, and yz 45 is sent to the front end of the
     line: the Basilica has a needle on each diagonal, about a thirtieth as thick as it is long, and thorns round
     the rim. Its skin is covered with small bulbs and it is exactly the same left and right. The Rabbit is hairy.
  2. *The same with the stretch changed so that yz 45 is sent to the back end of the line.* Eight equal bulbs
     round the waist and no needle; the bodies ribbed with rings, the Rabbit's top a crumpled cap.
  3. *The new square without the sheet* (pf = 1; a switch in the entry). Basilica clean, exactly the same left
     and right, bare between the pages. Rabbit clean, with a nub on top.
  4. *A sheet that is a loop round yz 45 and does not reach the top* (pf = 1 − K·4·b²·w² ÷ (s·r²), K = 2 and 3).
     Basilica: bulbs all over, one on either side of each diagonal. Rabbit: a banded lump.
  5. *The hand-over later, from 15° to 30°.* The front of the Mandelbrot heart has less loose dust than step
     10's. A c a little off the x axis (−1 + 0.2i, 11°) is then drawn by the new square alone: bodies with flaps,
     the bulb on top drawn out, where step 10 draws round bodies. Not kept.
  6. *The hand read from how far c lies off its own line; the hand-over at 0° to 51° and at 39° to 60°; the pair
     counted by its size in the mix.* The last leaves a ring round the front of the Mandelbrot heart.
- **Switched-off nodes.** hs = 0 (the new square for every c: the Rabbit swirled, the Mandelbrot heart blotchy);
  hs = 1 (step 10); pg = 1 (the bulb on top of the Basilica a star with four points seen from above); pf = 1 (no
  sheet: try 3).
- **What it draws.** Basilica and San Marco: exactly the same left and right, and the same from the side and from
  above. The bulb on top is round with bulbs all round it, more than step 10's; it is squarer than step 10's and
  stands on a wide foot. Along the x axis eight bulbs of one size stand round each body, on the two pages and on
  the diagonals, with rings of small bulbs between. A c 3° off the x axis (−1 + 0.05i): the same solid, leaning a
  little. Rabbit, Twisted: step 10's pictures (the Rabbit from the side: 243 of 426 360 pixels differ).
  Mandelbrot at 3, 4 and 6 rounds: no seam. At 24 and 80 rounds: step 10's heart and eight rows, with step 10's
  loose dust at the heart's front.
- **What it does not do.** One square for every c. Anything new for a c more than 10° off the x axis. Bulbs
  between the rows of the Mandelbrot heart. A c between 3° and 10° off the x axis is drawn by a mix; one such c
  was looked at (−1 + 0.105i: bodies like step 10's with more bulbs and a rougher skin).
- **Learnt from it.** The asymmetry of the Basilica was one missing property of the square, not a detail of the
  turn. A bulb between the pages comes from a sheet on which the pair passes through 0, and the sheet can be put
  where the bulb is wanted. The half turn about the height is what stands between this square and a c off the x
  axis: it comes from reading only the size of the pair.

**Inflated on two pages, made symmetrical, step 15** is one square for every c. Added on 31 December, under step
14, for the user's comment on step 14 ("this doesn't sound like an elegant solution"): step 14 picks between two
squares by where c lies. Picture: `docs/img/step15-one-square.jpg` (steps 10, 14 and 15: the Basilica and the
Rabbit from the side, the top of the Rabbit's middle body close up, the Mandelbrot solid along the x axis).

- **What the square is.** Step 14's new square without its sheet and without the hand-over. With s = b² + w²,
  r² = a² + s and ϱ² = a² + b²: a′ = a² − s, b′ = 2·a·b·pb·pg, the pair times 2·ϱ and turned by the angle of the
  flat part (as two complex numbers are multiplied), the result set to length r². pb and pg as in step 14. Step
  10's turn, its hand and step 14's hs are not in the program. For every c, a point and the point opposite it go
  to one place.
- **What is still read from c.** Its own line and plane (steps 3 and 7), the lean of the page (step 8), the second
  line near 0 (step 6) and the tilt (step 10). The square is the same square for every c; the frame it is done in
  is not. With the frame on the x axis for every c (try 1) the Rabbit is a lump.
- **Why one square cannot simply be step 14's with the sheet.** A square that sends a point and its opposite to
  one place, and whose solid for a flat c is its own mirror image in the flat page, gives every solid a half turn
  about the height through 0. The bulb on top of the middle body stands on that axis, so it is its own image
  after a half turn. At the top a step sideways (δb) cannot go to the sideways part: the mirror in the flat page
  says it is the same at the top and at the bottom, the half turn says it has the opposite sign, so it is 0. It
  goes into the hidden number. Step 10 sends it to the sideways part (b′ = −2·h₀·δb), which is why its top bulb is
  a faithful copy of the next body's end bulb, and why it does not send a point and its opposite to one place.
  So with the solid of a flat c the same above and below the flat page, one square gives either a solid that is
  the same after a half turn for every c (and for a c on the x axis the same left and right), or step 10's bulb
  on top. Step 14 used one kind near the x axis and the other elsewhere.
- **Tried on the way** (none is in the tool):
  1. *The same square with nothing read from c* (the frame on the x axis, no lean, no tilt, no second line).
     Basilica as step 15. Rabbit lying, standing and at 45°, Twisted: striped lumps that fill the view.
     Mandelbrot: coloured patches on one side at 4 rounds, a striped barrel at 24 and 80 rounds, rings seen along
     the x axis. On paper: the height pushes the point back along the frame's line (the −w² in a′), and that line
     has to be the body's own, or the top of the Rabbit's middle body is sent toward the place where the three
     bodies meet.
  2. *The product of the pair's two parts taken out of the sideways part* (b′ = 2·(a·b ∓ o·g), both signs, pb and
     pg left out; o and g are the pair's two parts). On a c on the x axis this is the square of a number with
     four parts 1, I, J, K in which I² = J² = K² = −1, I·J = K, J·K = −I, K·I = −J and the order does not matter,
     with the length set. Basilica: step 15's, a little smoother. Rabbit: clean separate bodies, a nub on top.
     Mandelbrot at 24 rounds: more frayed than step 15; at 80 rounds the same heart and eight rows.
- **Switched-off node.** pf = 1 − 2·(b ÷ ϱ)²·(w ÷ r)²: step 14's sheet. A c on the x axis then gets step 14's
  solid; a c off the x axis is swirled.
- **What it draws.** Basilica and San Marco: exactly the same left and right; bulbs on the two pages, all balls;
  a drop-shaped bulb on top; thin lens-shaped marks on the skin, rings of them seen along the x axis; no bulb at
  yz 45 and no small bulbs between the pages. Rabbit, Rabbit standing, period 4: clean separate round bodies, a
  dotted seam of small bulbs up each body, none of step 10's streaks; on top of the Rabbit's middle body a small
  forked nub where step 10 has a bulb with a smaller one beside it. Twisted: clean separate bodies with ridges.
  Mandelbrot at 3, 4 and 6 rounds: step 14's pictures, no seam. At 24 rounds cleaner than step 14. At 80 rounds
  the heart and eight rows of steps 10 and 14, without their loose dust at the heart's front.
- **What it does not do.** Bulbs between the pages, a bulb at yz 45 and bulbs round the bulb on top, which step
  14 has for a c on the x axis. Step 10's bulb on top of a body off the x axis, and step 10's small bulbs on the
  skin. Bulbs between the rows of the Mandelbrot heart. A square in a frame that is not read from c.
- **Open.** A sheet that puts bulbs on the skin for every c: step 14's doubles the angle about the height round
  the top, and that is a whorl when the place the top is sent to lies off the line. And the choice above: a solid
  that is the same after a half turn, or step 10's bulb on top. A third kind was only worked out on paper: a
  square that sends a point and its opposite to one place and is not its own mirror image in the flat page, so
  that the bulb under a body is the bulb on top turned upside down and round. In three numbers with one sign for
  the sideways part it still has one place on each half of the upright page where a step off the page does not
  grow.

**Inflated on two pages, made symmetrical, step 16** is one square for every c that keeps step 10's bulb on top.
Added on 31 December, under step 15, for the user's answer to step 15 ("No that's not it": a bulb on top that is its
own image after a half turn is not wanted). Picture: `docs/img/step16-top-bulb.jpg` (steps 10, 15 and 16: the
Basilica and the Rabbit from the side, the top of the Rabbit's middle body close up, the Mandelbrot solid along
the x axis).

- **What was given up, and what was kept.** Step 15's paper result: a square that sends a point and its opposite
  to one place, and whose solid for a flat c is its own mirror image in the flat page, puts a step sideways at the
  top of a body into the hidden number. Step 10 keeps the mirror and gives up "a point and its opposite to one
  place". Step 16 does the other thing: it keeps that and gives up the mirror, by reading the height with its
  sign (o, the first part of the pair) where steps 4 to 15 read only the pair's size.
- **The square.** With w² = o² + g², r² = a² + b² + w², λ = (π ÷ 2)·w² ÷ r²:
  ms = a·cos λ + o·sin λ, mh = o·cos λ − a·sin λ (the pair (a, o) turned back by λ);
  a′ = a² − b² − w², b′ = 2·b·ms, o′ = 2·(a·o − b·g), g′ = 2·(a·g + b·mh), the result set to length r².
  The pair is carried as before (turned by the angle of the flat part as the tool keeps it); what is new in it is
  2·b·(mh − o), added to its second part. pb, pg, the sheet and every hand of the earlier steps are not in it.
- **Why it does what was asked.** On the flat page λ = 0, ms = a, mh = o: the flat square, with the pair turning
  beside it as in step 15. Round the upright page (b small, g = 0, a = r·cos θ, o = r·sin θ) a step sideways δb
  goes to (b′, g′) = 2·r·(cos(θ − λ), sin(θ − λ))·δb: it grows 2·r times at every θ, and θ − λ is 0 at xz 0, xz 45
  and xz 90, 90° at xz 135 and 180° at xz 180. So no place on the upright page has a step that does not grow, and
  at the top a step along the line goes to the height and a step sideways to the sideways part: the place round
  the top is a turned copy of the place it is sent to, as in step 10. a and o change sign with the point, so ms
  and mh do, and every part of the result is the same for a point and its opposite.
- **What it draws.** Rabbit: on top of the middle body one bulb with a smaller one beside it on a short stalk, as
  in step 10, and the same pair turned upside down and round underneath; clean separate round bodies with small
  bulbs, without step 10's streaks. Rabbit standing, period 4: clean separate bodies with bulbs. Twisted: step
  15's bodies with a cluster of bulbs on top of the middle body, where step 10 draws arcs and rings. Basilica and
  San Marco: a round bulb on top with bulbs round it, a ball at each of xz 45, 135, 225 and 315, small bulbs and
  lens-shaped marks on the skin. Mandelbrot at 3, 4 and 6 rounds: no seam. At 80 rounds the heart and eight rows
  of steps 10 and 15, with thin arcs between the bulbs of period 3 that step 15 does not have.
- **What it costs.** The solid of a flat c is not its own mirror image in the flat page: what is under a body is
  what is on top of it turned upside down and round. The Basilica is the same after a half turn about the y axis
  (upper left as lower right), not left and right as in a mirror: its bulbs stand at the same places on both
  sides, the marks on its skin do not. The Basilica seen from above is not the Basilica seen from the side. The
  skin is barer than step 10's. The square is still done in a frame read from c.
- **Tried with it** (not in the tool): λ from o² in place of w² (the same solids with more loose flakes on the
  Rabbit's skin); ms and mh with o's sign the other way (the mirror image of every solid in the flat page).
- **Open.** A Basilica that is the same left and right in a mirror, with this bulb on top: on paper the mirror
  needs the step sideways at the top to go to the hidden number, so it needs something that is not a mirror of
  the three numbers alone. Bulbs between the rows of the Mandelbrot heart. A frame that is not read from c.

**Inflated on two pages, made symmetrical, step 17** is one square for every c with both things at once: step
10's bulb on top of a body, and a Basilica that is its own mirror image left and right. Added on 31 December,
under step 16, built on step 13, for the user's comment on step 16 ("er I feel like we're back at the step 10 vs
step 12 issue from before"): every step from 10 to 16 had one of the two and paid with the other. Picture:
`docs/img/step17-both.jpg` (steps 10, 12 and 17: the Basilica and the Rabbit from the side, the top of the
Rabbit's middle body close up, the Mandelbrot solid along the x axis).

- **Why the two kept trading places.** Write X for the mirror that swaps the two sides of 0 along the line
  (a → −a). The flat square sends a place and its X image to two places that are mirror images in the line
  (b′ = 2·a·b changes sign with a). A Basilica is its own mirror image in the line, so it is its own X image too.
  A rule that does this everywhere has b′ = 0 on the whole plane a = 0, the plane through 0 square to the line,
  and the bulb on top of a body stands in that plane: a step sideways there goes nowhere, or into the hidden
  number (steps 14 and 15: a nub; steps 11 and 12: the sign of a jumps there, a doubled bulb). A rule that sends a
  step sideways at the top to the sideways part cannot change sign with a there, and steps 10, 13 and 16 each
  gave up the flat square's symmetry everywhere to get it. Step 16's note called the two "not had together".
- **The way through.** The two wishes are about two different places. The top bulb needs the sign kept near the
  height axis. The mirror needs, at every place, one of two things: the sign changes with a (a place and its X
  image go to mirror images in the line), or the sign does not change with a at all (the two go to one place).
  Either gives a Basilica that is its own X image. So the rule may do the second round the height axis and the
  first everywhere else, if the two halves meet where the part across the line is 0.
- **The square.** Step 13's, with one group changed. With ϱ² = a² + b², s = b² + w², r² = a² + s and t = ϱ ÷ r
  (0 on the height axis, 1 on the flat page):
  K = sin²((π ÷ 2)·clamp((t − ½) ÷ 0.1, −1, 1)): 0 at t = ½, 1 for t ≤ 0.4 and for t ≥ 0.6;
  inside the cone t < ½ (within 30° of the height axis): mb = r·K;
  outside it: mb = a·pb·K with pb = (b² + (r ÷ ϱ)·w²) ÷ s (step 15's: 1 beside the flat page, r ÷ ϱ beside the
  upright one);
  a′ = a² − s, b′ = 2·b·mb, the pair times 2·sqrt(a² + b⁴ ÷ s), the result set to length r² (all step 13's).
  mb is 0 on the cone with slope 0 from both sides, so b′ and its first derivatives are continuous there: no
  jump, no kink.
- **What each half does.** Outside the cone, beside the flat page mb = a: the flat square. Beside the upright
  page outside the cone mb = a·r ÷ |a| = ±r: a step sideways grows by 2·r, the amount at which a bulb standing
  there is a ball, forward in front of 0 and backward behind it. Inside the cone mb = r on both sides of 0: a step
  sideways at the top grows by 2·r and stays sideways, and a step along the line goes to the height (a′ and the
  pair are step 13's), so the place round the top is a turned copy of the place it is sent to, as in step 10.
- **The symmetries, checked.** Nothing in the square reads the sign of b except b′ itself, and nothing reads the
  pair except by its size. For a c on the x axis the solid is therefore its own mirror image in the line and in
  the flat page, and by the argument above in X: left and right, front and back, top and bottom. Measured on the
  outline of the Basilica from the side: 114 of 151 000 pixels differ from the mirror image (step 10: 2 712). For
  a c off the x axis the line is not a mirror line of the solid, and nothing turns the bulb on top onto itself.
- **The price.** Where the cone meets the upright page a step sideways does not grow: at 60° and 120° from the
  front end of the line (xz 60, xz 120, xz 240, xz 300), over about 6° each way. Round the top bulb of the
  Basilica that shows as a thin collar under the bulb and, seen from above, a crescent on either side of it where
  a bulb is flattened. On paper any one square with both properties has such a place between the front end and
  the top: on the surface where the two halves meet, the half that keeps the sign says mb is the same at a place
  and at its X image, the half that changes it says the two are opposite, so mb is 0 there (or it jumps, as in
  steps 11 and 12), and that surface lies between the top and both ends of the line. The cone at 30° is sent onto
  itself by the square on the upright page (60° → 120° → 240° → 120°), so the place is not spread over the skin.
- **What it draws.** Basilica and San Marco: the same left and right and top and bottom, seen from the side and
  seen from above (the two views are not the same picture: the marks on the skin differ); balls at
  xz 45, 135, 225 and 315 and at the same places of the flat page; a drop-shaped bulb on top with a tip bulb and
  small bulbs on it; a dotted line of small bulbs along the flat page and up the upright page, lens-shaped marks
  on the skin. Rabbit: on top of the middle body one bulb with a smaller one beside it on a common stalk, as in
  step 10, and its mirror image underneath; clean separate bodies with small bulbs, no streaks. Rabbit standing:
  the same solid turned. Period 4: clean separate bodies. Twisted: separate bodies with ridges, a cluster of
  bulbs on top, some curled sheets. Mandelbrot at 3 and 4 rounds: smooth. At 5, 6, 8 and 12 rounds: step 10's and
  step 13's pictures to the eye. At 24 rounds a frayed heart with bulbs; at 80 rounds the heart and eight rows.
- **Switched-off nodes.** (1) No cone (mb = a·pb everywhere): a point and its opposite go to one place
  everywhere, and the bulb on top of a body shrinks to a nub, as in step 15. (2) K falling to 0 over a range three
  times as wide: the bulbs on the upright page between the front end and the top are flattened.
- **Tried on the way** (not in the tool; on step 16's program): three squares that keep one rule everywhere and
  read the hidden number with its sign, so that the step sideways at the top goes into the hidden number and
  comes back. (1) a′ = a² − s, b′ = 2·a·b, the pair as the product of two complex numbers, length set: Basilica
  the same left and right with a striped top bulb; Rabbit's top a small nub. (2) b′ = 2·b·(a + g),
  o′ = 2·(a·o − b·g) − 2·o·g, g′ = 2·(a·g + b·o): Basilica the same left and right but not top and bottom;
  Rabbit's top a wavy nub. (3) a′ = a² − b² − o² + g², b′ = 2·b·(a + g), o′ = 2·o·(a − g): striped flames in
  every view. In all three the two halves of the top bulb lie one in the visible numbers and one in the hidden
  number, and the picture cuts between them.
- **What it does not do.** The skin is as bare as step 13's: one dotted line of small bulbs per page, none
  between the pages, no bulb at yz 45. Bulbs between the rows of the Mandelbrot heart. The square is still done
  in a frame read from c. The cone's angle (30°) and the width of K are chosen by hand.

**Inflated on two pages, made symmetrical, step 18** is step 17 with bulbs back on the skin and on the bulb on
top. Added on 1 January, under step 17, for the user's comment on step 17 ("Step 17 still seems like it has
missing bulbs, and it seems way empty compared to steps 10 and 12"). Picture: `docs/img/step18-bulbs.jpg` (steps
10, 17 and 18: the Basilica from the side, its bulb on top close up, the Rabbit from the side, the top of the
Rabbit's middle body close up).

- **Why step 17 is bare.** A bulb stands on a body's skin where the square sends the place exactly onto a page at
  the foot of a bulb: the bulb on the page is then copied to that place, whole. A place is sent onto the upright
  page where b′ = 0, so where mb = 0, and onto the flat page where the pair's amount (gain) is 0. In step 17 mb is
  0 on the plane a = 0 outside the cone, which lands on the arc of the upright page from xz 142 to xz 180, where
  the bulbs are small, and on the cone, which it touches without crossing; gain is 0 nowhere off the height axis.
  That is two surfaces beside the pages themselves.
- **On paper.** In a square with a′ = a² − s a circle round the line goes to a circle round the line, so the
  square is a map of the roll angle φ (about the line, from the flat page) on each circle. Without a tear and
  without a fold, and with both pages kept, that map is one to one on each circle, and the whole square sends
  exactly two places to each direction, as the flat square does. Nothing is sent onto a page but the pages. The
  rules here with a full skin each send more: steps 11 and 12 by their tear, the even two-angle square by four
  places to each direction (and needles), step 18 by a pleat.
- **First change: a tongue between the pages.** Outside the cone
  mb = a·pb·K·(1 − λ·sin²(2φ)), sin²(2φ) = 4·b²·w² ÷ s² (0 on both pages, 1 halfway between them),
  λ = 1.2·(1 − |a| ÷ r) ÷ (|a| ÷ r + 0.3): 4 on the plane a = 0, 1 where |a| = 0.41·r (66° from the line), 0 at
  the ends of the line. Where λ·sin²(2φ) = 1 the part across the line is 0: a tongue-shaped surface on each side
  of the diagonal, from the plane a = 0 out to 66° from the line, where its two sides join. It is sent onto the
  arc of the upright page from xz 132 to xz 180, which holds the bulb xz 135. Inside the tongue mb has the other
  sign: the point goes through the upright page and out on the far side, so at the page nothing is folded and a
  bulb copied from it is whole. The swing turns round twice inside the tongue, so the skin is pleated there, off
  the page. mb still changes sign with a, so a point and its opposite still go to one place outside the cone.
- **Second change: the height round the top.** gain = 2·sqrt(a² + E·b⁴ ÷ s), E = 0.01 + 0.99·S((t − 0.25) ÷ 0.15),
  S the smooth step from 0 to 1 and t = ϱ ÷ r as in step 17: E is 0.01 within 14° of the height axis and 1 from
  24° on, before the cone's K begins to fall.
  Inside the cone the square is (a, b, w) → (a² − s, 2·b·r, gain·w): a step along the line goes to the height
  and a step sideways stays sideways. The plane a = 0 is where the height ought to be 0 afterwards: it is the
  place that belongs on the flat page. With step 13's gain it is not: at a = 0, w′ ÷ b′ = sin χ·cos χ, χ the
  angle from the height axis, so the place lands above the flat page by that angle. For the Basilica the bulb on
  top stands on the height axis from 0.522 to 0.712 and is the copy of the body between −1.507 and −1.272 on
  the line; that body's bulbs on the flat page stand from b′ = 0.092 to 0.126 and are about 9° wide seen from
  the line; the side of the bulb on top is at χ = 8° and lands 8° above them. They were missed, and so were the
  bulbs at the tips of the Rabbit's two bulbs on top (χ = 10° to 14°). With E = 0.01 the place lands a tenth as
  far off.
- **Why E is back to 1 before the cone.** On the cone mb = 0. If gain were 0 there as well, the circle where the
  cone meets the plane a = 0 would be sent onto the line itself, and a second bulb as large as the bulb on top
  would stand there (yz 60 and yz 120). Tried: the second switched-off node of the group.
- **What is kept.** On both pages, and at the ends of the line, the rule is step 17's. Inside the cone gain and
  mb are still the same for a and −a, outside it mb still changes sign with a, and nothing reads the sign of b
  but b′: the solid of a c on the x axis is its own mirror image left and right, front and back, top and bottom.
  Counted on the Basilica from the side, by a rougher mask than step 17's count (every coloured pixel against
  its mirror image, of 152 000): step 10 3 096, step 17 486, step 18 626.
- **What it draws.** Basilica and San Marco: the same left and right and top and bottom; small bulbs and short
  dashes over the whole skin, between the pages too, in rings seen along the x axis; the bulb on top (xz 90)
  with bulbs all round its sides, a tip bulb, and a column of small bulbs up the body to its foot; balls at xz
  45, 135, 225 and 315. Rabbit: on top of the middle body one bulb with a smaller one beside it, each with small
  bulbs at its tip, mirrored underneath; small bulbs of the other two colours over all three bodies; no
  streaks. Rabbit standing: the same solid turned. Period 4: clean separate bodies with small bulbs. Twisted:
  separate bodies with ridges and curved fins on the middle body, a cluster of bulbs on top. Mandelbrot: smooth
  at 3 rounds; at 4, 5 and 6 rounds step 17's shapes; no seam at 8 and 12 rounds; at 80 rounds the heart and
  eight rows, the skin between the rows as bare as before.
- **Switched-off nodes.** (1) λ = 0: no tongue, step 17's skin. (2) λ = 2.4·(1 − |a| ÷ r) ÷ (|a| ÷ r + 0.6), a
  tongue that reaches to 58° from the line: the Rabbit and Twisted get fewer and larger bulbs, drawn out into
  ovals, the Basilica fewer. (3) E = 1: step 17's amount for the height; the bulb on top loses the bulbs on its
  sides off the upright page. (4) E = 0.01 all the way to the cone: a second, striped bulb as large as the bulb
  on top at yz 60 and yz 120, and a blade there on the Rabbit.
- **Tried on the way** (not in the tool; patches on step 17, 24 rounds). Write A = a ÷ r, β = b² ÷ s, ω = w² ÷ s.
  (1) gain through 0 on a teardrop from yz 45, or from yz 30, to the top: large bulbs on the Basilica's
  diagonals, a lemon-shaped body, the Rabbit a banded lump. (2) mb through 0 on a belt near yz 35 for |A| < 0.5,
  even in a: clean solids, the skin no richer; with (1) added, the Rabbit banded. (3) Step 12's turn with both
  tears closed smoothly: a dusty, shredded Basilica. (4) A square with five sheets,
  mb ∝ A·β + ω − (1 − A)·sin²(2φ) and gain ∝ β + A·ω − (1 − A)·sin²(2φ), in four forms (torn at a = 0; even
  inside the cone; even inside the cone and in the tongue; smooth through a = 0 without a mirror): the Basilica
  covered with real bulbs, eight large ones on the diagonals; the Rabbit shredded, swirled or banded every
  time. The same mb with step 13's gain: the Rabbit clean. So it is the sheet of the height that ruins a solid
  off the x axis, and a sheet of mb that is safe. (5) The tongue with other sizes and reaches (eight): all keep
  the mirror, the clean Rabbit and its bulb on top; a wider one draws rings on the Basilica and ridges on the
  Rabbit, a longer one gives fewer, larger, oval bulbs.
- **What it does not do.** The skin bulbs are fewer than step 12's and many are dashes, not dots. The collar
  under the bulb on top (step 17's price) is still there. No bulb at yz 45. Bulbs between the rows of the
  Mandelbrot heart. The square is still done in a frame read from c. The tongue's size and reach and the two
  angles of E are chosen by hand.

**Inflated on two pages, made symmetrical, step 19** is step 18 with round bulbs on the skin where step 18 has
dashes. Added on 1 January, under step 18, for the user's comment on the report of step 18 ("Ok keep going, if
this approach isn't complete, why are you stopping halfway"). Picture: `docs/img/step19-20.jpg` (steps 12, 18 and
19: the Basilica and the Rabbit in a three-quarter view; the Basilica's bulb on top close up in steps 18 and 19;
step 19's San Marco from the side; the Mandelbrot solid at 80 rounds in steps 19 and 20).

- **Why step 18's bulbs are dashes.** A bulb is copied to a place where b′ = 0 there (the place is sent onto the
  upright page), and the copy is round where the square stretches the skin about as much across that surface as
  along it. In step 18 mb is 0 on two surfaces that cross: the plane a = 0 (outside the cone), because mb ∝ a,
  and the tongue, because mb ∝ 1 − λ·sin²(2φ). Where they cross, b′ = 2·b·mb has no slope in any direction: the
  square stretches one way only there, and what is copied nearby is drawn out into a dash.
- **First change: no tongue.** λ = 0. The plane a = 0 is then the only surface between the pages on which mb is
  0, and it is crossed at a slope everywhere (mb ∝ a).
- **Second change: a fold in a band round the plane a = 0.** a′ = a² − s·(1 − F),
  F = H·(1.00995 − sqrt(cos²(2φ) + 0.02)), cos(2φ) = (b² − w²) ÷ s, H = S((0.55 − |a| ÷ r) ÷ 0.25) with S the
  smooth step: H is 1 within 17° of the plane a = 0 and 0 beyond 33°. F is 0 on both pages (the constant is
  sqrt(1.02)), rises in a straight line with φ to 0.87 at the diagonal and is rounded there over about 4°. On the
  plane a = 0 outside the cone the point is sent to b′ = 0, a′ = −s·sqrt(cos²(2φ) + 0.02),
  w′ = 2·w·b²·sqrt(E) ÷ sqrt(s): from the back end of the line (φ = 0, xy 90) up the upright page to xz 101 at
  the diagonal and back to xz 154 at the cone. Step 18 sends the same quarter circle from xz 180 to xz 142. The
  new arc holds the bulb xz 135 and the flank of the bulb xz 90, so a copy of each stands on either side of the
  diagonal (near yz 24 and yz 58). At φ = 20° the square stretches 1.9 across the plane and 1.8 along it:
  the copies are round.
- **Why a band.** With F at every place along the line (H = 1, a switched-off node) the Basilica is covered with
  bulbs and the Rabbit is swirled bands: within 45° of the ends of the line a′ is off by up to 0.3·s, and the
  other bodies of a cycle, which hang at the ends, are sheared. Inside the band the Rabbit's bodies stay whole.
- **Why the fold is nearly a crease.** With F = H·sin²(2φ), flat at the diagonal, the image turns back slowly and
  the bulbs copied near the diagonal are drawn out along φ into ribs (a switched-off node). With the rounding
  0.002 in place of 0.02 the two copies beside the diagonal run together into a forked cluster.
- **Third change: the cone.** ins = (t < 0.42), K = |t − 0.42| ÷ 0.1 capped at 1: the cone is 25° wide where
  step 18's is 30°, and K falls to 0 in a straight line. On the rim mb = 0, so the rim is sent onto the upright
  page; across the rim b′ changes by about 17·b for each unit of t and along it by less than 1, so whatever the
  rim is sent to is copied squeezed about ten to one: a crescent. Step 18's rim is sent onto the arc xz 120 to
  xz 157 (with the fold: xz 120 to xz 140), the middle of the bulb xz 135: the long arcs round the foot of the
  bulb on top. The rim at 25° is sent onto xz 130 to xz 154, nearer to the back end, where the bulbs are
  smaller. At 20° no crescent is left, loose flakes hang beside the bulb on top and the Rabbit's two bulbs on
  top get ragged lobes: K is 1 only within 14° of the height axis then.
- **What is kept.** Both pages, the ends of the line, E round the top and step 17's rule inside the cone. a′,
  gain and |mb| are the same for a and −a, so the solid of a c on the x axis is its own mirror image left and
  right, front and back, top and bottom. Counted on the Basilica from the side at 608 × 441 (every coloured
  pixel against its mirror image): step 18 156 of 94 400, step 19 270 of 94 500.
- **What it draws.** Basilica and San Marco: round bulbs on the skin in place of dashes, one on either side of
  each diagonal seen along the x axis; on San Marco round bulbs of several sizes over the whole middle body; the
  bulb on top (xz 90) with bulbs all round it and a few short crescents at its foot; balls at xz 45, 135, 225
  and 315. Rabbit: on top of the middle body one bulb with a smaller one beside it, separate bodies, curved arcs
  on the skin. Rabbit standing: the same solid turned. Period 4: clean separate bodies. Twisted: separate
  bodies with ripples. Mandelbrot: smooth at 3 rounds, no seam at 4, 5, 6, 8 and 12 rounds; at 80 rounds the
  heart and eight rows.
- **Switched-off nodes.** (1) step 18's cone of 30°. (2) a cone of 20°. (3) step 18's K, which touches 0 with no
  slope: a thin collar in place of the crescents. (4) the tongue back: dashes beside the round bulbs. (5) F = 0:
  step 18's a′. (6) F = H·sin²(2φ): ribs. (7) F without H: the Basilica covered and faceted, the Rabbit and
  Twisted swirled bands.
- **Tried on the way** (not in the tool; patches on step 18, 24 rounds). (1) K in a straight line alone: much as
  step 18. (2) That and λ = 0: clean, bare. (3) That with a′ = a² − (b⁴ + w⁴) ÷ s everywhere: a clean Basilica
  with round bulbs on the pages and in a column up the plane a = 0, the skin between sparse; with the tongue
  kept the dashes stay; with gain = 2·sqrt(a² + E·b²) as well, bare. (4) a′ = a² − (b² − w²)² ÷ s everywhere:
  the Basilica covered with bulbs, faceted; the Rabbit swirled bands. (5) a′ = a² − s + k·s·sin²(2φ)·H with H
  ending at |a| ÷ r = 0.55, 0.40 and 0.70 and k = 1, and k = 0.5 and 1.5 at 0.55 and 0.40: the Rabbit whole
  every time; ribs at 0.55, round bulbs and a drawn-out bulb at yz 45 at 0.40, bare at k = 0.5, ribs and
  ripples at k = 1.5. (6) Step 19's F with H ending at 0.70: crescents back on the Basilica, more ripples on the
  Rabbit. (7) mb crossed behind 0 and creased in front at the rim: no gain to be seen. (8) A count on the
  processor, from the square's map of directions followed by the half turn a body makes on its way back, of
  how much skin lies under a copied bulb: its texture matched steps 10 to 18, its numbers did not rank the
  candidates as the pictures did.
- **What it does not do.** Its bulbs are fewer and larger than step 18's dashes and far fewer than step 12's
  fine dots. On the Rabbit the marks are arcs. A few crescents are left at the foot of the bulb on top. No bulb
  exactly at yz 45. The square is still done in a frame read from c. The band (0.30 to 0.55), the rounding
  (0.02) and the cone's angle are chosen by hand.

**Inflated on two pages, made symmetrical, step 20** is step 19 with step 12's reading of the tilt. Added on
1 January, under step 19. Picture: `docs/img/step19-20.jpg`, bottom row.

- **Why.** Steps 13 to 19 were built on step 10 and read the tilt as sin(4·ta) ÷ 4: four pages for every bulb,
  eight rows on the Mandelbrot heart with bare skin between. Step 12's reading (four, eight, twelve or sixteen
  pages by the angle of the point c's rule leaves alone, and a lean that rises almost in a straight line) is a
  group of its own in the first step and does not touch the square, so it is taken over as it stands.
- **What it draws.** Mandelbrot at 80 rounds, along the x axis: bulbs of period 3 at eight places, periods 4 and
  5 at sixteen, 6 and 7 at twenty-four, smaller ones at thirty-two, all separate balls; the front half of the
  heart covered with rings of bulbs. At 3 rounds a faint fan along the x axis, at 4 rounds a faint curved line
  on the side of the heart, nothing at 5, 6, 8 and 12. Every Julia picture of a c on a page or a diagonal is
  step 19's.
- **What it does not do.** The skin beside and behind the bulbs of period 3 is bare. The rows are still rows.
  The numbers of pages and the places where they change are step 12's, chosen by hand.

**Inflated on two pages, made symmetrical, step 21** is step 20 with more pages behind the bulbs of period 3 as
well. Added on 1 January, under step 20. Picture: `docs/img/step21-back.jpg` (steps 20 and 21 at 80 rounds, from
behind and along the x axis from the back).

- **Why.** Step 12's reading counts its pages by th, the angle of the point c's rule leaves alone, from the cusp
  (th = 0) up to the bulbs of period 3 (th = 120), and keeps four pages from there to the back (th = 180). The
  bulbs on the back half of the heart are as small as those on the front half: period 5 at th = 144, period 7
  at 154, period 8 at 135, period 9 at 160.
- **What was added.** tf = step 20's + U4·(w16 − w4) + U5·(w8 − w16) + U6·(w12 − w16). U4 is 1 for th between 129
  and 162.5 (sixteen pages), U5 for th between 141.2 and 146.8 (eight, for the bulb of period 5), U6 for th
  between 152.5 and 156.5 (twelve, for the bulb of period 7); each changes over a degree or two, between two
  bulbs. From th = 164.5 on there are four pages as before.
- **Why it stops at 164.5.** The bulbs on the ball round −1 are read by the same angle as the smallest bulbs at
  the back of the heart: for the bulb of period 4 on top of that ball th is 170. With sixteen pages there (a
  switched-off node) the ball's bulbs run together into striped bands round it.
- **What it draws.** Mandelbrot at 80 rounds: step 20's front half; the back half of the heart covered with
  rings of bulbs; the ball round −1 as in step 20. At 3, 4, 6 and 12 rounds: step 20's pictures. Every Julia
  picture of a c on a page or a diagonal is step 19's.
- **What it does not do.** The skin beside the bulbs of period 3 is bare. The ball round −1 carries eight rows.
  The numbers of pages and the places where they change are chosen by hand.

**Inflated on two pages, made symmetrical, step 22** is step 19's square with the part of c off the page added
as a plain height. Added on 1 January, under step 19 (steps 20 and 21 stand with the discarded attempts). Pictures:
`docs/img/step22-round-bulbs.jpg` (steps 19 and 22 at 80 rounds: the bulb of period 3 on top seen from above, the
solid along the x axis, the whole solid) and `docs/img/step22-switches.jpg` (its two switches).

- **What it is for.** The user, 1 January: "the rotated bulbs on the mandelbrot seem wrong a little, like they seem
  stretched out or a little long than expected". Measured, they are: a bulb of the Mandelbrot solid is 1.5 to 2.2
  times as long round the heart as along it.
- **The measurement.** A bulb's half widths through its centre after 300 rounds: along the x axis (both ways),
  outward from the heart, and round the heart (`meas.cpp`, on the tool's own shader text). The flat bulb of
  period 3 has the radius 0.094. The rows on the flat page, the diagonal and the upright page give the same
  numbers.

  | | period 3 | period 4 | period 5 (2/5) | period 5 (1/5) |
  |---|---|---|---|---|
  | along x, every step from 5 on | 0.098 / 0.093 | 0.046 / 0.0435 | 0.039 | 0.024 |
  | round the heart, steps 10, 18 and 19 | 0.171 | 0.069 | 0.084 | 0.037 |
  | round the heart, step 12 | 0.151 | | | |
  | round the heart, step 8 | 0.150 | 0.0655 | 0.0795 | |
  | round the heart, step 7 | 0.130 | 0.046 | 0.0655 | |
  | round the heart, steps 5 and 6 | 0.0945 | 0.046 | 0.0395 | |
  | round the heart, step 4 | 0.090 | | | |
  | round the heart, step 22 | 0.1165 | 0.054 | 0.0435 | 0.029 |
  | round the heart, step 23 | 0.121 | 0.054 | 0.041 | 0.029 |
  | round the heart, step 24 | 0.105 | 0.0475 | 0.037 | 0.025 |
  | round the heart, step 25 | 0.105 | 0.048 | 0.0375 | 0.023 |
  | round the heart, step 26 | 0.1035 | 0.048 | 0.039 | 0.025 |
  | round the heart, step 27 | 0.093 | 0.047 | 0.037 | 0.025 |
  | round the heart, step 28 | 0.093 | 0.0475 | 0.037 | 0.025 |
  | round the heart, step 29 | 0.093 | 0.0465 | 0.0405 | 0.025 |
  | round the heart, step 30 | 0.093 | 0.047 | 0.0405 | 0.025 |
  | round the heart, step 31 | 0.097 | 0.0475 | 0.042 | 0.0245 |
  | round the heart, step 32 | 0.092 | 0.0475 | 0.0375 | 0.0255 |

  Step 3 has fins (0.049) and towers (0.088), Inflated 0.018. At 24 rounds step 19's bulb of period 3 is 0.12
  along x, 0.16 outward and 0.21 round the heart; at 80 rounds 0.10, 0.14 and 0.17.
- **Where the length came in.** In steps 5 and 6 the bulbs are balls. Steps 7 and 8 made them long. Up to step 6
  the line lies in the page c is nearer to and the part of c off that page is added to the height at every step.
  The pair (o, g) then follows η′ = 2·ζ·η + c_h (ζ the flat part of the point as a complex number), the same
  law as a flat change of c: z_p comes back to 0 displaced by |dz_p/dc|·sqrt(|δc|² + c_h²), the same for a step
  of c off the page as for one along it, and the bulb is a ball. From step 7 on the line lies in c's own plane
  and c has no part off it; what stands in for a height of c is the lean of the page against that plane, read
  from c where the point is measured (atan(ur·tan(tf))) and where the result is set back (tf). Written out
  for a small tilt ε, the rule is the flat-page rule plus ε·V(z), a push that changes with the point where a
  height of c is the same push at every step. How thick a bulb comes out round the heart is then a weighted sum
  of V along c's cycle: a number of the readings, different for every bulb, and not a property of the square.
- **The test.** Step 19 and step 10 with the old switch of the line group turned on (the line in the nearer page,
  the rest of c a plain height; nothing else changed). Round the heart: step 10's square 0.095, 0.0465, 0.0395,
  0.0255 (balls); step 19's square 0.1085, 0.0525, 0.043, 0.0285 (an eighth to a fifth thicker than balls). Bulbs
  on the two pages only. At 3 rounds a crease on the diagonals, where the nearer page changes; at 80 rounds four
  grooves in the heart there (step 19's square) or a squarish heart with four striped patches (step 10's).
- **What was changed.** The jump from one page to the other is replaced by a turn. (ca, sa) = (c.y, c.z) ÷
  sqrt(c.y² + c.z²) is the tilt of c's plane as a direction, fw = sa·ca·(ca² − sa²) = sin(4·tilt) ÷ 4, and
  ψ = tilt − fw. Before the square the point is turned about the x axis by −ψ, after it by +ψ. In the turned
  picture q = 1 and tq = 0: the line lies in the flat page and is worked out from (c.x, cv), cv = |c⊥|·cos(fw),
  and nothing leans. The rest of c, cw = |c⊥|·sin(fw), is added to the height by the + c at every step. In one
  line: F_c = R(ψ)·G_{R(−ψ)c}·R(−ψ), where G_c′ is the rule with its line in the flat page and + c′ plain. The
  solid drawn is G's own Mandelbrot solid, its slice within 14° of the flat page (fw ≤ ¼), laid round the x axis.
  dψ/dtilt is 0 on the two pages and 2 on the diagonals, so d(fw)/dtilt is +1 and −1 there: a c beside a page or a
  diagonal has the plain height it would have, or its mirror image, and the flat picture stands on all four
  planes, as in step 10.
- **What it draws.** Mandelbrot at 80 rounds: a round heart, the ball round −1, and eight rows of bulbs that are
  close to balls (table). From above, the bulb of period 3 on top is 0.19 by 0.23 where step 19's is 0.19 by 0.34.
  At 3, 4 and 6 rounds the solid is smooth; seen along the x axis at 4 rounds it is a rounded octagon. At 24 and
  at 80 rounds the front of the heart shows faint rings. **Every Julia picture of a c on a page is step 19's,
  pixel for pixel** (Basilica from the side and in a three-quarter view, Rabbit, Rabbit standing, Twisted,
  period 4: 0 of 128 136 pixels differ); a c on a diagonal: 20 pixels. The chip check says OK.
- **Why 0.1165 and not 0.094.** Two causes. fw falls behind the tilt by 6% at the bulb's edge (tilt 0.148 rad),
  which makes the bulb 7% longer: 0.1085 → 0.1165. The rest is the square: with the plain height alone step 19's
  square gives 0.1085 where step 10's gives 0.095. Steps 13 to 19 changed what a point near the height axis is
  multiplied by (the cone, E), and the run of 0 of a c lifted off the page comes back near 0 mostly as height.
- **What kind of step it is.** The square is step 19's, untouched. Only what the rule reads from c changed, so the
  Mandelbrot picture changes and no Julia picture of a c on a page. What it buys: the thickness of a Mandelbrot
  bulb is now a picture of how much the square makes a step off the page grow. A change to the square near the
  height axis shows in both pictures.
- **Switched-off nodes.** (1) fw = sa·ca = sin(2·tilt) ÷ 2: the two pages only; four rows of balls, and between
  the pages G's solid out to 29°: a round heart with four shallow folds on the diagonals. (2) Nothing turned
  (cp = 1, sp = 0, the line from the flat part of c, c.z a plain height): G's own solid. Its flat page carries the
  same balls; on the upright page the heart comes to an edge with a frayed crest and no bulbs, and at 3 rounds a
  dent shows there. So the bulbs on the upright page and the diagonals of every step are the flat page's bulbs,
  laid there by a reading of c: the square's own upright page does not draw them. (Put right under step 23: cut
  exactly on that page the bulbs are there, with no thickness.) (3) Step 19's reading.
- **What it does not do.** The skin between the rows is as bare as before. The rows on the diagonals and on the
  upright page are still put there by ψ, which is read from c. The bulbs are a quarter thicker than balls. A Julia
  picture of a c between a page and a diagonal is as rough as step 19's, and different.

**Inflated on two pages, made symmetrical, step 23** is step 22 with a new square, the folded square. Added on
1 January, under step 22. With the discarded attempts since the end of 2 January, on the user's word ("move steps 28-31 and 23-25 to the
discarded section"). Picture: `docs/img/step23-folded-square.jpg` (steps 22 and 23: the Basilica along the x
axis, its bulb on top, San Marco, the Rabbit's bulb on top, the Mandelbrot solid at 80 rounds).

- **What it is for.** The user, 1 January: "stretched/warped surface bulbs (while maintaining the good vertical
  bulbs and bulbs on bulbs)", and a little later: "the yz bulbs aren't perfect [...] they seem stretched too".
- **Why a copied bulb is stretched.** A bulb on a body's skin is a copy of what stands where the square sends that
  place. The copy is round where the square stretches the skin by the same amount every way there (where it is
  conformal on the ball of directions). Steps 13 to 22 mix two rules by shares; each of the two is conformal, the
  mix is not.
- **The two round rules, written out.** a is the part along the line, b the part across it, w the size of the
  height pair, r² = a² + b² + w². Each gives a point r² from 0:
  - the flat rule, G1: (a² − b², 2·a·b, 2·r·w) · r² ÷ (r² + w²). On the flat page (w = 0) it is the flat square.
  - the upright rule, G2: (a² − w², 2·r·b, 2·a·w) · r² ÷ (r² + b²). On the upright page (b = 0) it is the flat
    square.
  A step off its own page grows by 2·r in both, as much as the page.
- **One coordinate in which they differ by a shift.** s = b² + w², ζ = (|a|·w + i·r·|b|) ÷ s, ω = ζ². The upright
  page is ω ≥ 0 (0 the top, ∞ the ends of the line); the flat page is ω ≤ −1; the plane through 0 square to the
  line is −1 ≤ ω ≤ 0, with ω + 1 the squared sine of the angle from the flat page. For the new direction take
  Y = X + i·V with N = |Y|: a′ = r²·(N − 1) ÷ (N + 1), |b′| = r²·sqrt(2·(N − X)) ÷ (N + 1),
  w′ = r²·sqrt(2·(N + X)) ÷ (N + 1). Y = 0 is the back end of the line, Y = tan²(β ÷ 2) the upright page at the
  angle β from the back end, Y < 0 the flat page. Then **G2 is Y = ω and G1 is Y = ω + 1.** ω and Y are conformal
  coordinates of the two balls, so a shift of ω, or its mirror image, sends small circles to small circles.
- **The fold.** Y = ω + shift, shift = clip(fd − 2·Re ω, 0, 1), fd = 0.04. That is G2 where Re ω ≥ fd ÷ 2, G1
  where Re ω ≤ fd ÷ 2 − ½, and between them X = fd − Re ω, V = Im ω: the mirror image in the line Re ω = fd ÷ 2.
  The rule is continuous along both creases and conformal off them. Next to the ends of the line the two creases
  are the diagonals between the pages. The strip is sent to fd ÷ 2 ≤ X ≤ fd ÷ 2 + ½, so that part of the next
  body (on its upright page: from its back end up to the foot of its bulb on top, which begins at Y ≈ 0.54 on the
  Basilica) is copied three times, and everything else once.
- **The cone.** Round the height axis G1 changes the sign of b′ behind 0 (b′ = 2·a·b) and G2 keeps it
  (b′ = 2·r·b). Step 10's bulb on top needs the second, the flat page the first, and the two can meet only where
  b′ is 0 and the place is sent onto the upright page (a crossing onto the flat page is a tear). Inside |ω| < rc
  = 0.1 (about 18° from the height axis): shift = u²·clip(fd − 2·rc·cos(arg ω), 0, 1) with
  u = clip((|ω| − rg) ÷ (rc − rg), 0, 1) and rg = 0.03, which is G2 alone inside |ω| < rg and the fold's own value
  on the rim; V is multiplied by kp = min(|sqrt|ω| − sqrt(rc)| ÷ 0.04, 1), which is 0 on the rim; and
  0.08·4·u·(1 − u)·sin²(arg ζ) is added to V, which keeps the plane through 0 square to the line off Y = 0. The
  sign of b′ is sign(b) inside the cone and sign(a·b) outside. The cone is the one place that is not conformal.
- **How it is worked out.** From the point's direction alone. With ah = |a| ÷ r, (bh, wh) = (|b|, w) ÷ sqrt(s) and
  sh = s ÷ r², the node carries zr + i·zi = ah·wh + i·bh, whose square is ω·sh, and every later number times sh.
  No size is squared twice. The first writing (|a|·w + i·r·|b| and s² as they stand) did not pass the chip check:
  next to the line s² fell below what a number can hold, a rearranging compiler kept some of the products and
  lost others, and a point 1e-10 above the line was sent 60° away from it.
- **What it draws.** Basilica: the same left and right and top and bottom; small round bulbs in dotted rows on
  the skin, a few round ones of middle size round the foot of the bulb on top, none of step 22's ovals, dashes
  and crescents; the bulb on top (xz 90) with bulbs all round it; seen along the x axis a body is a little
  eight-sided. San Marco: round bulbs of several sizes all over the skin, where step 22 has arcs and crescents.
  Rabbit: on top of the middle body one bulb with a smaller one beside it, as in steps 10 and 22; separate
  bodies; small round bulbs and a few short marks on the skin. Rabbit standing: the same solid turned. Period 4
  and Twisted: separate bodies with round bulbs. Mandelbrot: smooth at 3 rounds with a few coloured specks, no
  seam at 4 and 6, at 80 rounds the round heart and eight rows of bulbs, and a band (below). The chip check says
  OK.
- **The measurement** (`tools/bulb-measure/measure.sh infl2s23`, 300 rounds; the same on the flat page, the
  diagonal and the upright page). Period 3: 0.098 and 0.093 along the x axis, 0.0935 outward, 0.121 round the
  heart. Period 4: 0.046 and 0.0435, 0.045, 0.054. Period 5 (2/5): 0.039, 0.043, 0.041. Period 5 (1/5): 0.024,
  0.0275, 0.029. Much as step 22.
- **The band.** At 80 rounds a thin band in the colour of period 3 joins the bulbs of period 3 round the heart,
  and thin layers in other colours lie beside each row. `tools/period-map/map.sh infl2s23 <dir>` maps it: at
  x = −0.1226, from the flat page to the diagonal, a layer of period 3 about 0.01 thick lies about 0.03 above the
  heart's skin all the way; step 22 has none. Its cycle at the tilt 22.5°, 0.652 from the x axis, is
  (0.018, 0.260, −0.140, −0.092), (−0.520, 0.395, 0.238, 0.251), (−0.178, 0.631, 0.282, −0.065): the bulb's own
  cycle, with a height pair 0.2 to 0.3 long. Measured from c's line the three points have w > |b|
  (ω = −0.06 + 0.99·i, 0.38 + 6.6·i, 0.26 + 2.9·i), so two of them are squared by G2 and one in the strip.
  Mapped with one thing changed: G2 everywhere outside the cone, a thick ring of period 3 round the
  heart; G1 everywhere outside the cone, no band and pinched bulbs; the fold at Re ω = −0.2, 0.12 and 0.3, or the
  strip taken out (a tear), the band stays, and at 0.3 lumps stand in it between the rows; G1 taking over where
  |ω| is above 4 to 12, 8 to 24 or 16 to 48, the band stays; one number for the height, no heart between the
  pages.
- **The square's own solid, cut exactly on its pages** (step 22's second switch, mapped on the half planes at the
  tilts 0°, 45° and 90°; steps 22 and 23 alike). On the flat page: the flat picture. On the upright page: the flat
  picture as well, with its bulbs, but for the front of the heart, which is cut off and frayed right of about
  x = ¼, where c's line leaves the x axis. On the diagonal: the heart and the ball round −1, no bulb. So the crest the solid shows on its upright
  page is the flat picture's bulbs without thickness. A guess at why, not tested: the sign of a height sits in
  the pair, and the pair is turned by the angle of (a, b); on the upright page that angle is 0 or π, and a little
  beside the page, near the height axis, it is anything.
- **Switched-off nodes.** (1) fd = 0.24: the crease is sent to X = 0.62, into the largest bulb of the upright
  page, and the cut is copied onto every skin as flaps and ovals. (2) fd = 0.08, rc = 0.2, rg = 0.06: a cone of
  about 24°; its rim is sent across larger bulbs of the upright page and long flaps lie round the foot of the
  bulb on top. (3) Step 22's square: step 22, pixel for pixel (Basilica from the side, the Rabbit's bulb on top,
  the Mandelbrot solid at 80 rounds: no pixel of the picture differs).
- **What kind of step it is.** It changes the square. Both pictures change, and every Julia picture is new.
- **What it does not do.** No large bulb stands between the pages: the bulb on top of the next body lies above
  the strip that is copied three times, and with the fold moved up to take it in, its mirrored copy lands on the
  upright page itself. The band. The skin between the rows of the Mandelbrot solid is as bare of bulbs as before.
  The fold's place, the cone's size, the width of its rim and the size of its hump are chosen by hand.

**Inflated on two pages, made symmetrical, step 24** is step 23 with the height of the new point lifted between
the pages. Added on 1 January, under step 23. With the discarded attempts since the end of 2 January, on the user's word ("move steps 28-31 and 23-25 to the
discarded section"). Picture: `docs/img/step24-no-band.jpg` (steps 23 and 24: the
Mandelbrot solid at 80 rounds from three sides, the Basilica from the side and along the x axis, San Marco, the
Rabbit and its bulb on top).

- **What it is for.** The band step 23 put round the Mandelbrot heart. The user, 1 January, on the report of step
  23, which named the band and the bare skin of the Mandelbrot solid as what comes next: "Ok keep going".
- **Where the band lives.** Mapped at x = −0.1226 from the flat page to the diagonal, 400 rounds, with single
  parts of step 23's square exchanged for step 22's. Step 22's gain (what the height is multiplied by) on the
  folded na and nb: no band. Step 22's nb alone, or its na alone: the band stays. Then step 22's gain in one
  region at a time: in the region of G2 (Re ω ≥ fd ÷ 2, outside the cone), no band; in the strip, in the cone, in
  both, the band stays. At the band's cycle points in that region, (a, b, w) = (−0.665, 0.176, 0.201) and
  (−0.627, −0.240, 0.308), G2's height is 2·a·w·r² ÷ (r² + b²) and step 22's is 2·w·sqrt(a² + b⁴ ÷ s): 9 % and
  16 % more.
- **The lift.** With the new direction (na, nb, w·gain) ÷ r² of step 23, e1 = nb² ÷ r⁴ and e2 = w²·gain² ÷ r⁴ are
  the shares of the part across the line and of the height (with na² ÷ r⁴ they add up to 1; in the node:
  e1 = 2·nmx·sh ÷ dq², e2 = 2·npx·sh ÷ dq²). Step 24: **gain → gain·(1 + e1·e2)**, and then kk sets the point
  back to r² from 0. e1·e2 is 0 on both pages, grows as the square of the distance from a page, and is ¼ at most,
  for a new direction on the diagonal between the pages and square to the line. At the two cycle points it is
  0.05 and 0.14. It is a function of the new direction alone: step 24's square is step 23's followed by one smooth
  map of the ball of directions that leaves both pages where they are, to first order as well. So both pages are
  the flat square exactly, as before, and what the square copies onto a skin from a page keeps its shape.
- **Why it is read from the new direction.** The first writing (the third switch) lifted the height in the region
  of G2 only: gain·(1 + 2.5·ug²·(3 − 2·ug)·uc·b² ÷ r²), ug rising from the fold's crease over 0.15 in Re ω, uc
  from the rim of the cone. No band, and every Julia picture step 23's but for thin lines on San Marco's skin; the
  Mandelbrot picture at 3 and at 4 rounds had S-shaped creases. They are the fold's creases, which step 23
  already shows as faint lines there: the two sides of a crease are mirror images, and that is why they are
  faint. A lift on one side takes the mirror away. Edges twice and three times as wide and edges that begin with
  no second derivative (four variants, each with no band in the map) left the creases as they were: where the
  point of the second round stands steep, a small patch of c covers the whole edge. A function of the new
  direction is the same on both sides of a crease by itself. Counted on the pictures at 3 and 4 rounds (pixels
  where the shading changes sharply, of about 36 000 and 24 000): step 23, 682 and 397; the first writing, 787
  and 578; step 24, 695 and 431.
- **How strong.** gain·(1 + gb·e1·e2), mapped as above: gb = 0.3, the band stays, thinner; 0.6, a stub from each
  bulb of period 3 a third of the way to the next row; 1, no band, a sliver at the foot of the bulb; 1.5 and
  more, nothing. At 2, 3 and 5 the Mandelbrot picture at 4 rounds ripples more and more. gb = 1 is in the step.
- **What it draws.** Mandelbrot at 80 rounds: the round heart and eight rows of bulbs, no band between the rows,
  almost none of step 23's coloured layers beside them, a thin layer of period 2 on the back of the heart next
  to the ball round −1. Smooth at 3 rounds, one faint curved line at 4, none at 6 and 12.
  `tools/period-map/map.sh infl2s24 <dir>`: nothing of period 3 between the two bulbs, a sliver that does not
  settle at the foot of each; the flat page, the diagonal and the upright page are the flat picture. Basilica: the
  same left and right and top and bottom, from the side and from above alike; small round bulbs in dotted rows;
  the bulb on top (xz 90) with bulbs all round it. San Marco: round bulbs of several sizes all over the skin.
  Rabbit: one bulb with a smaller one beside it on top of the middle body; separate bodies. Rabbit standing: the
  same solid turned. Period 4 and Twisted: separate bodies with round bulbs. The chip check says OK.
- **The measurement** (`tools/bulb-measure/measure.sh infl2s24`, 300 rounds; the same on the flat page, the
  diagonal and the upright page). Period 3: 0.098 and 0.093 along the x axis, 0.0935 outward, 0.105 round the
  heart. Period 4: 0.046 and 0.0435, 0.045, 0.0475. Period 5 (2/5): 0.039, 0.043, 0.037. Period 5 (1/5): 0.024,
  0.0275, 0.025. Round the heart a bulb is now within a tenth of its size along the x axis; in step 23 the bulb
  of period 3 was a quarter longer.
- **Switched-off nodes.** (1) Step 23's gain: step 23, pixel for pixel (the Mandelbrot solid at 80 rounds, the
  Basilica from the side, the Rabbit's bulb on top). (2) gb = 1.5: no sliver at the foot of a bulb either; the
  bodies of a Julia solid more pointed, more of San Marco's bulbs oval. (3) The first writing, above. (4) Step
  22's square: step 22, pixel for pixel.
- **Tried for the same end and not kept.** Step 22's gain everywhere: no band; the Basilica's bodies lozenges,
  San Marco's skin bulbs open rings, the Rabbit's bodies pointed. The length of the new point times
  1 + κ·sin²(2·tilt)·s ÷ r²: at κ = 0.4 no band in the map, at −0.15 a thicker one; in the tool at 0.3 the Julia
  bodies are diamond-shaped and faceted, bulbs are lost, and the band still shows at 80 rounds. The pair turned
  by the angle of the new flat part in place of the old: everywhere, each bulb a ring round the heart; in the
  strip only, the band's colour goes and a layer that does not settle stays; in the region of G2 or in the cone,
  a bulb torn or spiked.
- **The square's own solid round the heart** (step 22's second switch; x = −0.1226, every tilt from the flat page
  to the upright one). Step 23: a sheet of period 3 from the ball on the flat page up to 17°. Steps 22 and 23:
  from 70° to 88° the heart's skin is eaten by period 2, and the bulb on the upright page is a sliver.
- **On paper, not tested.** (1) The band is a bar of the square of two complex numbers. Beside the upright page
  G2 is close to it, with the pair as the second number; there a c with a height h behaves as the two flat
  numbers c + i·h and c − i·h, each run by itself, and the cycle holds where one is in a bulb and the other in
  the heart. The lift ties the two runs together. (2) Why the skin between two rows is bare: a row stands where
  the turned flat page holds c; between two rows c is up to 14° off that page (sin(4·tilt) ÷ 4), and the solid
  there is the square's own solid that near its flat page. A bulb on a Julia body is a copy the square makes of a
  page; between two rows nothing is copied, because what lays a page there is read from c and not done by the
  square. (3) The next thing to try for that: the turn ψ about the x axis read from the point and not from c, so
  that the eight pages belong to the square.
- **What kind of step it is.** It changes the square. Both pictures change. Every Julia solid keeps its bodies and
  bulbs and changes their shapes a little: 5 to 20 % of the pixels of a view differ clearly from step 23's (the
  Basilica least, San Marco and Twisted most).
- **What it does not do.** Bulbs on the skin of the Mandelbrot solid between the rows. Julia bodies are a little
  more pointed where two meet than step 23's, and a few of San Marco's skin bulbs are a little oval: away from the
  pages the square is no longer conformal, by a quarter at most. gb is chosen by hand.

**Inflated on two pages, made symmetrical, step 25** is step 24 with no cone round the height axis and the fold at
Re ω = 0. Added on 1 January, under step 24. With the discarded attempts since the end of 2 January, on the user's word ("move steps 28-31 and 23-25 to the
discarded section"). Picture: `docs/img/step25-no-numbers.jpg` (steps 24 and 25: the
Rabbit from the side, the top of its middle body close up, Twisted, the Basilica, San Marco, the Mandelbrot solid
at 80 rounds).

- **What it is for.** The user, 1 January, on step 24: "now some bulbs look cut off (like the vertical bulbs in
  the rabbit) and others missing (like the vertical bulbs in the twisted), and lots of surface bulbs are still
  warped/stretched. And idk if I'm understanding it right, but you framing some constant as a hand-picked value
  to change seems counter-intuitive".
- **The numbers that were chosen by hand.** Steps 23 and 24 carry six: fd = 0.04 (the fold), rc = 0.1 and
  rg = 0.03 (the cone), 0.04 (the width of its rim, in kp), 0.08 (the hump beside it, hh) and gb = 1 (the lift).
  The first five are one device. The cone exists for one thing, step 10's pair of bulbs on top of the Rabbit's
  middle body, and fd was set where the cone's rim did least harm.
- **What cut the bulbs.** The rim of the cone, |ω| = rc, about 18° from the height axis. On it kp = 0: the part
  across the line of the new point is 0, and a step off the upright page does not grow where the rim meets that
  page. The feet of the Rabbit's two bulbs on top stand on the rim. Twisted's small bulbs on top are flattened by
  the lift as well.
- **The rule.** With ω and Y as in step 23: **Y = ω + clip(−2·Re ω, 0, 1)**, and the sign of b′ is
  sign(a·b) everywhere. That is G2 (Y = ω) where Re ω ≥ 0, G1 (Y = ω + 1) where Re ω ≤ −½, and between them
  Y = −conj(ω), the mirror image in the line Re ω = 0. kp = 1, hh = 0, ins = 0. The lift is step 24's.
- **Why the fold lies at 0, and nowhere else.** Write the fold's first crease as Re ω = p. (1) The upright page
  is ω ≥ 0 and has to lie in G2's region, or the page is not the flat square: p ≤ 0. The flat page is ω ≤ −1 and
  has to lie in G1's region: p ≥ −½. (2) On the flat page b′ = 2·a·b: its sign changes behind 0. The sign can
  change without a jump only where b′ = 0, which is where Y is real and 0 or more (the new point on the upright
  page). It changes on the plane a = 0, which is −1 ≤ ω ≤ 0. For p < 0 the part p < ω ≤ 0 of that plane, next to
  the top, is in G2's region and is sent to Y = ω < 0: the flat page, where b′ is not 0. So either the sign
  changes there (a tear), or it is kept there and changed farther out, along a rim where b′ has to be squeezed to
  0 (the cone). For p = 0 the plane is sent to Y = −ω for −½ ≤ ω ≤ 0 and to Y = ω + 1 below: Y ≥ 0 all the way.
  So p = 0 follows from four demands: both pages the flat square exactly, the rule conformal off the creases, no
  tear, and nothing read but ω. Steps 23 and 24 had p = 0.02 and mended the upright page inside the cone.
- **What the rule does round the top, and why the Rabbit has a nub there.** Next to the top
  ζ ≈ (|a| + i·|b|) ÷ w, so arg ω = 2·atan(|b| ÷ |a|), and Re ω ≥ 0 where |b| ≤ |a|: the first crease leaves the
  top along the two diagonals of the (a, b) plane. Y then has Re Y ≥ 0 and Im Y ≥ 0, and the new direction's
  angle from the upright page is arg(Y) ÷ 2, between 0° and 45°. Each of the eight sectors round the top is laid
  onto the 45° beside the upright page at the back end of the line, with the sign of b′ = sign(a·b): the quarter
  of the next body's far end that lies within 45° of the upright page, four times over. A point and the point
  opposite it go to one place. For the Basilica the next body (round −1) carries one bulb straight on at its far
  end: inside the quarter, copied whole. For the Rabbit the top of the middle body is sent along the ray from c at
  59.9°; the far end of the body round c is the pinch (−0.0437, 0.8932), at 62.0° from c, 0.006 off that ray.
  Three bodies meet at every pinch of the Rabbit, so the two bodies beyond that pinch stand at about ±60° from
  straight on, side by side in the flat page: 90° from the upright page, outside the quarter. Four half copies of
  what lies between them make the nub. Step 10's pair on top is those two bodies, copied by a rule that keeps the
  sign of b′ behind 0 round the top (G2 in a full neighbourhood of the top lays it once onto the whole far end).
- **So the three faults are three ends of one choice.** Keeping the sign of b′ behind 0 round the top and
  changing it on the flat page needs a rim between the two on which b′ passes through 0. No place for the rim
  follows from the rule. No rim: a nub (steps 15 and 25). A wide, soft rim: the square is not conformal over a
  wide region and the skin bulbs are stretched (steps 13 to 22). A narrow rim: conformal nearly everywhere, and
  what stands on the rim is cut (steps 23 and 24).
- **What it draws.** Basilica and San Marco: step 24's solids, a little cleaner; the same left and right and top
  and bottom; round bulbs on the skin; the bulb on top (xz 90) whole, with bulbs all round it. Rabbit, Rabbit
  standing, Twisted, period 4: clean separate bodies, pointed where two meet, rows of small round bulbs, nothing
  cut; a small nub on top of each body. Mandelbrot at 80 rounds: the round heart and eight rows, no band. At 3 and
  at 4 rounds step 24's pictures: smooth at 3, one faint curved line at 4, no S-shaped crease.
  `tools/period-map/map.sh infl2s25 <dir>`: nothing of period 3 between the two bulbs, a little that does not
  settle at their feet; the flat page, the diagonal and the upright page are the flat picture. The chip check says
  OK. No node error in nine pictures.
- **The measurement** (`tools/bulb-measure/measure.sh infl2s25`, 300 rounds; the same on the flat page, the
  diagonal and the upright page). Period 3: 0.098 and 0.093 along the x axis, 0.0935 outward, 0.105 round the
  heart. Period 4: 0.046 and 0.0435, 0.045, 0.048. Period 5 (2/5): 0.039, 0.043, 0.0375. Period 5 (1/5): 0.024,
  0.0275, 0.023. As step 24.
- **Switched-off nodes.** (1) Step 24's fold and cone (fd, rc, rg, kp, hh as in step 24; the node sets ins, so the
  sign of b′ follows): step 24, with the pair back on top of the Rabbit's bodies and cut by the rim. (2) No lift:
  the bodies of a Julia solid rounder where two meet, a small cluster of bulbs on top of the Rabbit's middle
  body; in the Mandelbrot picture at 80 rounds the band from each bulb of period 3 to the next is back. (3) Step
  22's square.
- **The one number left.** gain·(1 + gb·e1·e2) with gb = 1. Written without a strength, its form is still a
  choice: it trades the band round the Mandelbrot heart (gb below about 0.6) against Julia bodies that are
  pointed where two meet and skin bulbs that are a little oval (gb above 1). Not derived.
- **Tried for the same end and not kept** (maps at x = −0.1226, 400 rounds; pictures in the tool by patch; none
  with a lift). (1) The sign of b′ kept behind 0 on one side of a crease and changed on the other, a tear along
  that crease: for p = 0 at the first crease (kept in G2's region), and for p = −¼ and p = −½ at the second
  crease (kept in G2's region and in the strip). No band in any of the three maps, so
  the band of step 23 goes with the sign of b′ beside the upright page. Basilica clean (the tear is hidden where
  the solid is its own mirror image). Rabbit: frayed bodies and loose flakes. Mandelbrot: seams at 4 rounds,
  rough at 80. (2) p = −¼ with the sign changed smoothly: behind 0, b′ times cos(arg(ω + ½)), an angle that
  turns from 0 to π round ω = −½, the place on the plane a = 0 that is sent to the back end of the line
  (yz 45); the same for p = −½ with cos(arg(ω + 1)). Maps: each bulb of period 3 pinched to a wedge, a thin band. In the tool: needles on the
  Rabbit and the Basilica, the Mandelbrot solid a striped barrel. (3) p = 0 with b′ behind 0 times 2·w² ÷ s − 1,
  the point's shares between the pages. Map: pinched bulbs, a thin band. Rabbit: tent-shaped bodies. Mandelbrot:
  a striped barrel.
- **On paper, not tested.** (1) Doubling the ball of directions about each of its three axes, in ω: about the
  height axis ω′ = ω² ÷ (4·(ω + 1)), about the sideways axis ω′ = (ω − 1)² ÷ (4·ω), about the line
  ω′ = 4·ω·(ω + 1). (2) A square that sets the new point r² from 0 and sends two directions to each direction
  cannot stretch the ball by 2 everywhere: its mean squared stretch is 2, so where it stretches by 2 on the
  pages it stretches by about 1 halfway between them. A bulb copied at yz 45 is then about twice as wide round
  the body as it is tall, under any rule of this family. A conformal map of the ball is not yet an even stretch
  in space. Four directions to each direction would give that, and the rule with four grew needles. (3) The next
  thing to try for the pair on top: a hidden partner for b, used only where the sign of b′ changes, so that
  (b′, partner) turns through the change as a pair and nothing is squeezed. The earlier try with a partner
  turned it everywhere, and the whole step sideways at the top went into the partner: a nub.
- **What kind of step it is.** It changes the square. Both pictures change.
- **What it does not do.** The pair of bulbs on top of a body where three or more bodies meet (Rabbit, Twisted,
  period 4): the cut bulbs are not mended, they are gone with the cone. Bulbs on the skin of the Mandelbrot
  solid between the rows. A derivation of the lift. A frame not read from c.

**Inflated on two pages, made symmetrical, step 26** is step 25 with a hidden partner for the part across the
line, a turn of the two behind 0, and the fold at Re ω = −¼. Added on 1 January, under step 25. Picture:
`docs/img/step26-turned-pair.jpg` (steps 24, 25 and 26: the top of the Rabbit's middle body from the side, the
Rabbit, Twisted, San Marco, the Mandelbrot solid at 80 rounds).

- **What it is for.** The same message as step 25. Step 25 took the cut bulbs away with what cut them. Step 26
  is for whole bulbs on top of the Rabbit's and Twisted's bodies with no rim and no number chosen by hand.
- **The rule.** The part across the line is a pair (b, bp); bp starts at 0 and c adds nothing to it. Only its
  size B = √(b² + bp²) goes into ω, which is step 23's ω with B for |b|. **Y = ω + clip(−½ − 2·Re ω, 0, 1)**:
  G2 (Y = ω) where Re ω ≥ −¼, G1 (Y = ω + 1) where Re ω ≤ −¾, and Y = −½ − conj(ω) between. The new size B′
  comes from Y as before. In front of 0 the pair keeps its direction: (b′, bp′) = B′·(b, bp) ÷ B. Behind 0 it is
  turned by Θ: (b′, bp′) = B′·R(Θ)·(b, bp) ÷ B, with Θh = arg[(e + i·ζ) ÷ (e − i·ζ)], e = 1 ÷ √2, ζ² = ω, and
  Θ = (π ÷ 2)·(1 − cos Θh). The height's hidden number and bp are kept as two numbers of the path; z.w holds
  √(g² + bp²) so that the test for having left counts both. The lift is step 24's.
- **What Θ is on the edges of the octant.** On the plane a = 0 between the top and yz 45 (−½ < ω ≤ 0): 0, the
  same as in front of 0, so nothing jumps there. On the flat page (ω ≤ −1): π, the flat square's change of sign.
  On the plane a = 0 between yz 45 and the waist: π, where B′ = 0 and the turn is free. On the upright page
  (ω ≥ 0, B′ = 0): Θh = 2·atan(ζ ÷ e), from 0 at the top to π at the back end of the line. Θ winds once round
  ω = −½ (ζ = i·e), the place yz 45 on the plane a = 0, which the fold sends to Y = 0, the line itself, so B′ = 0
  at the centre of the winding. For a c on its own line (Basilica, San Marco) the solid does not change when
  (b, bp) is turned, and Θ does nothing.
- **Why the fold lies at −¼.** Step 25's argument for p = 0 rested on b′ having one sign: the sign can change only
  where b′ = 0. With the pair it can change where B′ is not 0, by turning, so every −½ ≤ p ≤ 0 is open. The
  exchange of the two pages is ω → −1 − conj(ω); it takes the fold at p to the fold at −½ − p. p = −¼ is the one
  fold it leaves as it is. p = 0 and p = −½ are each other's images.
- **What the fold does to the plane a = 0** (−1 ≤ ω ≤ 0, ω = −sin² of the angle from the top). From the top to 30°:
  Y = ω, out along the flat page from the back end of the line to Y = −¼ (126.9° from the front end). 30° to 45°:
  back to Y = 0. 45° to 60°: out along the upright page to Y = ¼. 60° to the waist: back to Y = 0. Next to the
  top G2 holds in a full neighbourhood (Re ω > −¼ is within 30° of the top), with Θ = 0: the top is laid once
  onto the whole far end of the next body, with the sign of b kept. That is the whole pair.
- **Why a sliver stands at yz 45.** Next to ω = −½, Y = −conj(ω + ½): Y passes through 0 linearly. The new
  direction's angle δ from the back end of the line has |Y| = tan²(δ ÷ 2), so δ goes as the square root of the
  distance from yz 45: what lies within δ of straight on at the far end of the next body is copied to within
  δ² ÷ 4 of yz 45 (40° to 7°). The far end, with everything that stands beyond it, is copied there squeezed
  across and at full length: a needle. Every copy of that place carries one, which is what lies on San Marco's
  skin where steps 24 and 25 have round bulbs.
- **One change of kind between the top and the waist, in any fold.** On the plane a = 0, Y starts at 0 at the top
  and is at 0 again at the waist. For the pair on top it has to leave the top along Y < 0 (G2 next to the top).
  For the flat page to be the flat square next to the waist it has to arrive along Y > 0 (G1 next to the waist).
  So it passes 0 between: at ω = 2p. Passing 0 at a place that is not a corner of the octant is the collapse
  above. p = 0 puts it at the top (the top is folded, a nub: step 25). p = −½ puts it at the waist (the strip then
  touches the flat page at the sideways axis, and Θ has to wind there). In between: a sliver at
  sin²(angle from the top) = −2p. A rule that is not conformal makes the change on a rim instead (steps 23 and
  24, cut bulbs) or over a wide region (steps 13 to 22, stretched bulbs).
- **What it draws.** Rabbit: on top of the middle body one whole bulb with a smaller whole one beside it (step
  24: the larger one a plate; step 25: a nub); a thin sliver at each yz 45 place of every body; needle marks on
  the skin. Rabbit standing: the same solid turned. Twisted: a cluster of bulbs on top, loose fragments. Period 4:
  separate bodies with bulbs on top. Basilica: the same left and right, the bulb on top whole; seen along the x
  axis a sliver on each of the four diagonals and an eight-sided body. San Marco: the round bulbs of steps 24
  and 25 gone from the skin, needle marks in their place. Mandelbrot at 80 rounds: step 25's picture, the round
  heart and eight rows, no band. At 3 and 4 rounds step 25's pictures. `tools/period-map/map.sh infl2s26 <dir>`:
  nothing of period 3 between the two bulbs, a little that does not settle at their sides; the three pages are
  the flat picture. The chip check says OK. No node error in twelve pictures.
- **The measurement** (`tools/bulb-measure/measure.sh infl2s26`, 300 rounds; the same on the flat page, the
  diagonal and the upright page). Period 3: 0.098 and 0.093 along the x axis, 0.0935 outward, 0.1035 round the
  heart. Period 4: 0.046 and 0.0435, 0.045, 0.048. Period 5 (2/5): 0.039 and 0.0385, 0.043, 0.039. Period 5
  (1/5): 0.024 and 0.0235, 0.0275, 0.025. As steps 24 and 25.
- **Switched-off nodes.** (1) The fold at 0, as in step 25: the Rabbit's top a nub again, Twisted clean, no
  slivers; with (3) as well this is step 25. (2) The turn not flattened, Θ = Θh: the Rabbit's bodies ridged, the
  pair still on top; rings on the Mandelbrot heart at 80 rounds and a thin line across it. (3) No turn, Θ = π
  behind 0: a tear next to the top, where the plane a = 0 is sent to the flat page; spikes all over the Rabbit's
  skin and a doubled cluster on top. (4) No lift: by patch, in the map, a grey layer at the feet of the
  Mandelbrot's bulbs.
- **What is chosen.** Θ = (π ÷ 2)·(1 − cos Θh) in place of Θh. Both are 0 and π at the same places and wind
  round the same point; the first stays near 0 and near π for longer, so that next to the flat page bp′ is of
  second order in the height. It trades the ridges and rings of switch (2) against a quicker change near the
  middle of the turn. The lift is step 24's, not derived.
- **Tried for the same end and not kept** (maps at x = −0.1226, 400 rounds; pictures in the tool by patch).
  (1) p = −½ with Θ wound round the sideways axis (e = 1), flattened: the whole pair on top of the Rabbit, no
  sliver, a clean Basilica with a large bulb on top; debris on Twisted; in the map a grey layer on the heart that
  does not settle, with and without the lift; at 80 rounds a rough heart with patches of period 3. Θ not
  flattened: ribbed bodies, bulbs cut on one side in the map. Θ flatter still, two forms: a thinner grey layer,
  hints of a band. (2) p = 0 with the same Θ: Twisted clean, the top a nub, the band back without the lift.
  (3) p = −¼ with e = 1: bulbs on top, ripples on the Rabbit, a rippled Mandelbrot heart and a ragged ball round
  −1. (4) Θ = arg(ω + ½) for p = −¼ and Θ = arg(ω + 1) for p = −½, which are 0 all along the upright page behind 0: the bulbs of
  period 3 pinched to thin wedges. (5) Step 26's rule with Θ flatter still: the same top, more debris on Twisted.
- **What kind of step it is.** It changes the square. Both pictures change.
- **What it does not do.** Round bulbs on the skin together with the whole pair on top: the skin is worse than
  step 25's. Bulbs on the skin of the Mandelbrot solid between the rows. A derivation of the lift. A frame not
  read from c.
- **On paper, not tested.** Every rule that reads only the sizes B and w of the two pairs is a map of the octant,
  and the argument above holds for it. A rule that reads the direction of a pair as well is not: the change of
  kind could then be made in the hidden numbers. That is the next thing to try.

**Inflated on two pages, made symmetrical, step 27** is step 26 with the fold at Re ω = −½ and a turn read
from one angle of the point. Added on 2 January, under step 26. Picture: `docs/img/step27-round-bulbs.jpg`
(steps 26 and 27: the Rabbit from the side of its line, the top of its middle body, the Rabbit, the Basilica
along the x axis, San Marco, Twisted, the Mandelbrot solid at 80 rounds; step 27's Twisted and period 4 at 60
rounds).

- **What it is for.** The user, on steps 25 and 26: "Ooh this is a really good attempt, vertical bulbs look good
  now, but now the xz and yz bulbs (see the rabbit and twisted) need to be fixed". Read as: the bulbs on top
  (xz 90) are right; the bulbs near xz 45, 135, 225 and 315, which step 26 draws as thin leaves, and the slivers
  at the yz 45 places are to mend.
- **Where step 26's leaves come from.** Its fold sends ω = −½ (yz 45 on the plane a = 0) to Y = 0, and next to
  that place the new direction goes as the square root of the distance (the entry above). The far end of the
  next body is copied there thin across and at full height. The bulbs near xz 45 of the Rabbit's middle body are
  copies, three steps on, of what stands round the top, slivers included. A second cause: step 26's Θ is 177.4°
  and 174° at the tops of the Rabbit's other two bodies, not π, so the pair is copied there at a hidden distance
  (bp′ = B′·sin Θ) and the solid is only 0.05 to 0.1 thick in the hidden direction. With Θ made π there (Θ
  flattened three and five times, by patch) a whole pair stands on each of those bodies in the model, and in the
  tool every sliver is copied whole as well: spikes all over.
- **The rule.** **Y = ω + clip(−1 − 2·Re ω, 0, 1)**: G2 (Y = ω) where Re ω ≥ −½, G1 (Y = ω + 1) where
  Re ω ≤ −1, and Y = −1 − conj(ω) between. Behind 0 the pair (b, bp) is turned by Θ, read from
  λ = atan(|a| ÷ w), the angle between the height axis and the point as it is seen along the b axis:
  **Θ = π·sin²(2λ) for λ ≤ 45°, Θ = π for λ ≥ 45°**. In front of 0 the pair keeps its direction. Everything else
  is step 26's: the pair across the line, the two hidden numbers, the lift.
- **The same turn in ζ.** 1 − |ζ|² = (w² − a²) ÷ s and 2·Re ζ = 2·|a|·w ÷ s, so
  arg(1 − |ζ|² + 2i·Re ζ) = arg[(1 + i·ζ)·(1 + i·conj ζ)] = arg[(w + i·|a|)²] = 2λ. This is step 26's Θh with
  e = 1 in place of 1 ÷ √2: it winds round ζ = i, the waist (the b axis), and is 0 on the plane a = 0 (ζ on the
  imaginary axis below i), π on the flat page (above i) and 2·(angle from the top) on the upright page. The
  surface λ = 45° is |ζ| = 1, which is |a| = w: it runs from the waist up to xz 135.
- **What the fold does to the plane a = 0** (−1 ≤ ω ≤ 0, ω = −sin² of the angle from the top). From the top to
  45°: Y = ω, out along the flat page from the back end of the line to Y = −½ (a′ = −r² ÷ 3: 70.5° from the back
  end, 109.5° from the front end). From 45° to the waist: Y = −1 − ω, back to Y = 0. Y < 0 on the whole open
  arc, so B′ ≠ 0 there and Θ has to be 0 on it, as it is. Y = 0 only at the two corners of the octant, ω = 0 and
  ω = −1.
- **Why nothing is squeezed.** At the top G2 holds in a full neighbourhood with Θ of second order in the
  distance: the whole pair, as in step 26. At the waist ω + 1 = (w + i·|a|)² to first order, so with G1
  (w < |a|·B ÷ r) the new (w′, B′) goes as (w, |a|), and in the strip as (|a|, w): the root undoes the square,
  and the rule there is a fold of the quarter plane along its diagonal, linear on both sides. On the open arc
  the crease Re ω = −½ is a plain mirror. So the direction map has no square root place off the two pages, and a
  bulb that is copied onto the plane a = 0 is copied whole. Next to the plane a = 0, w′ goes as |a|: front and
  back of the plane both land on the upper side of the flat page, so the copy of a bulb of the flat page is its
  upper half and the mirror image of that half, a whole bulb again.
- **Why the turn has to be exactly π beside the flat page.** With step 26's profile at e = 1
  (Θ = (π ÷ 2)·(1 − cos 2λ) for all λ, tried on 1 January) Θ at 20° off the line beside the upright page behind
  0 is 157°, and next to the flat page it is π only to second order in the height. The map then showed a layer
  on the heart that does not settle. With Θ = π for all λ ≥ 45° the layer is gone between the rows. G1's region
  Re ω ≤ −1 is w·r ≤ |a|·B, which lies inside λ ≥ 45°, so the whole region of the flat rule has the flat
  square's own change of sign.
- **What it draws.** Rabbit: one whole bulb with a smaller whole one beside it on top of the middle body; round
  bulbs at the yz places and beside xz 45 and xz 135; no sliver at yz 45; a faint line over each body along the
  crease. Rabbit standing: the same solid turned. Basilica: the same left and right, the bulb on top whole; seen
  along the x axis no slivers on the diagonals (small loose pieces in that picture: 12, step 26: 336). San Marco:
  round bulbs of several sizes on the skin (small loose pieces: 5, step 26: 60). Period 4: separate bodies with
  round bulbs. Twisted: rounder bulbs on ridged bodies. Mandelbrot at 80 rounds: the round heart and eight rows;
  at 3 and 4 rounds step 26's pictures, with no new crease. `tools/period-map/map.sh infl2s27 <dir>`: nothing of
  period 3 between the two bulbs; at the foot of each bulb a patch that does not settle, wider than step 26's;
  the three pages are the flat picture. The chip check says OK.
- **The measurement** (`tools/bulb-measure/measure.sh infl2s27`, 300 rounds; the same on the flat page, the
  diagonal and the upright page). Period 3: 0.098 and 0.093 along the x axis, 0.0935 outward, 0.093 round the
  heart. Period 4: 0.046 and 0.0435, 0.045, 0.047. Period 5 (2/5): 0.039 and 0.0385, 0.043, 0.037. Period 5
  (1/5): 0.024 and 0.0235, 0.0275, 0.025. The bulb of period 3 is as long round the heart as along the x axis
  for the first time since step 6.
- **What it costs: flecks.** Round Twisted and period 4 small loose pieces hang in the air. Counted in one view
  of Twisted (three-quarter view, pieces under 60 pixels): 259 at 24 rounds, 227 at 40, 263 at 60; step 26: 19.
  Period 4: 1217 at 24 rounds, 597 at 60; step 26: 22 and 83. The Rabbit: 37 (step 26: 57).
- **What the flecks are.** Followed through the rule in the numpy model (a grid of 110³ places round Twisted,
  the loose pieces farther than 0.8 from 0): many lie next to the plane a = 0 near ω = −0.4 to −0.5 (yz 40 to
  45) at r ≈ 1.2, and one step sends them onto the flat page at 1.27 from 0, on the flat fractal's far arm. The
  plane a = 0 is laid onto the flat page as far round as 70.5° from the back end of the image sphere (centre c,
  radius r²). Seen from c the far tip β of the flat fractal lies in the direction β², the back end in the
  direction −α², so the angle between them is |2·arg(β ÷ α) − 180°|: Twisted 59.9°, period 4 55.9°, Rabbit
  101.1°, Basilica and San Marco 180°. Inside 70.5° the tip is copied into the air above the body; step 26's
  arc reaches 53.1° and misses it. With Θ = π everywhere (a tear) the model has as many.
- **Switched-off nodes.** (1) Step 26's fold: short spikes all over the Rabbit's skin. (2) Step 26's turn: the
  Rabbit's bulbs ragged, thin lines across the Mandelbrot heart. With (1) and (2): step 26, pixel for pixel
  (checked on the Rabbit). (3) No turn: a tear along the whole plane a = 0; not drawn. (4) No lift: in the map,
  the band back from each bulb of period 3 to the next.
- **What is chosen.** The place of the fold is not: p = −½ is the end of the range −½ ≤ p ≤ 0, and the image of
  step 25's p = 0 under the exchange of the two pages. The profile π·sin²(2λ) is: any rise from 0 at λ = 0 to π
  at λ = 45° without a kink would do. A rise kept to 22.5° ≤ λ ≤ 45° (a smooth step, by patch) gives the same
  solids and the same map, with the round bulbs on the Rabbit's skin cut a little more. The lift is step 24's,
  not derived.
- **Tried for the same end and not kept** (in the tool by patch). (1) Step 26 with Θ flattened three and five
  times: fuller bulbs near xz 45 and xz 60 on the Rabbit, many more spikes, Twisted as before. (2) Step 26 with
  the turn kept to the fold's strip (Θ from the shift and from tanh of Im ω, none on the upright page behind
  0): fans of fins where the bodies meet.
- **What kind of step it is.** It changes the square. Both pictures change.
- **What it does not do.** Twisted and period 4 without flecks; Twisted without ridges. Bulbs on the skin of the
  Mandelbrot solid between the rows. A derivation of the lift. A frame not read from c.
- **On paper, not tested.** The round bulbs at the yz places and the flecks are the same copy at two distances
  from 0, because the rule reads the direction of a point and not its distance. To keep the one and lose the
  other inside this family the copy made far from 0 would have to go into the hidden numbers.

**Inflated on two pages, made symmetrical, step 28** is step 27 with a further turn of the pair across the line
into its hidden partner on and beside the plane a = 0. Added on 2 January, under step 27. With the discarded attempts since the end of 2 January, on the user's word ("move steps 28-31 and 23-25 to the
discarded section"). Picture:
`docs/img/step28-no-flecks.jpg` (steps 27 and 28: Twisted, period 4, the top of the Rabbit's middle body, the
Mandelbrot solid at 80 rounds).

- **What it is for.** The user, on the report of step 27: "Ok so it seems like you still have things to fix".
  Read as: mend what that report listed as open. Step 28 takes the first of them, the loose flecks in the air
  round Twisted and period 4.
- **How many flecks there were.** A count of loose pieces (`loose.py` in the scratch folder: connected patches of
  colour in a picture that do not touch the largest one). Twisted, three-quarter view, 456 by 321: step 27 has
  277 pieces on 2370 pixels, the largest 890; at 2.3 times that size it has 1451 on 14848, an arc of small bodies
  above the solid. Step 26: 10 pieces on 21 pixels, and 24 on 184. Period 4: step 27 989 on 5784, step 26 5 on 5.
- **Why a rule that reads the direction cannot mend it.** The plane a = 0 is laid onto the next body's flat page
  out to 70.5° from its far end (the entry above). The round bulbs at the yz places and the flecks are both in
  that image: a bulb on the skin of the image body, and a piece of the flat fractal's arm beyond −α, in another
  sector of the flat set. Seen from c both are 0.10 to 0.12 wide as angles; only the pair on top is wider
  (0.33). The rule is the same on every ray from 0, so nothing it reads tells the two apart.
- **Why moving folds does not mend it (on paper).** Both pages exact and the same stretch every way leave a map
  of ω that is made of mirrors. With one mirrored strip the two creases are the lines Re ω = p and Re ω = p − ½,
  −½ ≤ p ≤ 0: step 25 is p = 0, step 26 p = −¼, step 27 p = −½. Zigzags of four and more such creases reach
  53.1° or more with four and less with more, never past step 27's 70.5°, and a zigzag that touches Y = 0 inside
  the arc has a sliver there. Whatever a zigzag reaches it copies near and far alike. Creases that are not lines
  Re ω = const run out to the ends of the line and facet the bodies.
- **The rule.** Step 27's, with the pair (b, bp) turned by **Θ + Θx behind 0 and by Θx in front of 0**:
  **Θx = xq·(1 − xq)·wgx**, with **xq = clip(−Re ω, 0, 1)** and **wgx = [arg ω − arg(ω + 1)] ÷ π**. On the
  plane a = 0, ω = −sin²φ (φ the angle from the top), so xq = sin²φ: 0 at the top, ½ at yz 45, 1 at the waist.
  wgx is the angle under which the stretch −1 ≤ ω ≤ 0 is seen from ω, as a share of π: 1 on that stretch (the
  plane a = 0), 0 on the rest of the real axis (ω ≥ 0 is the upright page, ω ≤ −1 the flat page), harmonic
  between. So Θx is 0 on both pages, at the top and at the waist, and ¼ radian (14.3°) at yz 45. In the program
  ω is carried times sh = τ²: `xq = min(max(0 − xd, 0), sh) ÷ sh`, `wgx = (atan2(fv, xd) − atan2(fv, xd + sh)) ÷ π`
  with 1e-30 added to fv, so that both are numbers at ω = 0, at ω = −1 and at the point 0.
- **Why in front of 0 and behind it alike.** The plane a = 0 is where front and back meet, and Θ is 0 on it. A
  further turn on one side only would be a tear along the whole plane.
- **Why wgx.** Next to the line |ω| = 1 ÷ τ² is large, and the strip −1 < Re ω < 0 is a sheet whose width goes
  to nothing. xq·(1 − xq) alone is at full size inside that sheet. With wgx the turn falls there as
  sin(arg ω) ÷ |ω|. Without a fade (Θx = (π ÷ 2)·sin²(π·xq), by patch) the Mandelbrot picture has new curved
  creases at 3 and 4 rounds and a rougher heart at 80.
- **What the turn does to a copy (on paper; the counts agree).** A place on the plane a = 0 is sent to the flat
  page with bp′ = B′·sin Θx, at most 0.247·B′. That place is in the solid if the flat set, which is the solid
  at bp = 0, still holds at that hidden distance. Round the bodies of the cycle a hidden part shrinks from step
  to step (the cycle's multiplier is 0 at a centre), so a bulb on the skin is thick in the hidden direction.
  Along a far arm the point still has to travel through places where the rule expands before it comes to a
  body, and the hidden part grows with it: the arm is thin in the hidden direction and is cut away.
- **What it draws.** Loose pieces, step 27 against step 28, 456 by 321 (pieces / pixels):

  | View | Step 27 | Step 28 |
  |---|---|---|
  | Twisted, three-quarter | 277 / 2370 | 26 / 28 |
  | Twisted, from the side of its line | 316 / 1202 | 127 / 208 |
  | Period 4, three-quarter | 989 / 5784 | 271 / 558 |
  | Rabbit, three-quarter | 10 / 30 | 14 / 97 |
  | Rabbit, from the side of its line | 26 / 126 | 20 / 70 |
  | Basilica, side | 34 / 526 | 24 / 508 |
  | San Marco, side | 3 / 3 | 1 / 1 |
  | Siegel disc | 65 / 580 | 49 / 387 |
  | Disconnected | 140 / 1700 | 61 / 1315 |
  | c off the plane | 336 / 1920 | 115 / 414 |
  | Mandelbrot, 80 rounds, three views | 16, 16, 7 pieces | 22, 16, 6 pieces |

  Twisted: separate bodies with round bulbs, nothing in the air. Period 4: the same with a fine dust close to
  the bodies. Rabbit: one whole bulb with a smaller whole one beside it on top of the middle body; the larger
  round bulbs at the yz places and beside xz 45 and xz 135 stay, about half of the small ones go. Rabbit
  standing: the same solid turned. Basilica, San Marco, Cauliflower, Kokopelli: step 27's solids to the eye.
  Mandelbrot: at 3 and 4 rounds step 27's pictures (225 to 829 of 135 000 pixels differ, with the corner text),
  at 80 rounds the round heart, eight rows and the speckled ball round −1.
  `tools/period-map/map.sh infl2s28 <dir>`: step 27's maps, nothing of period 3 between the two bulbs, the same
  patch at the foot of each bulb, the three pages the flat picture. The chip check says OK.
- **The measurement** (`tools/bulb-measure/measure.sh infl2s28`, 300 rounds; the same on the flat page, the
  diagonal and the upright page). Period 3: 0.098 and 0.093 along the x axis, 0.0935 outward, 0.093 round the
  heart. Period 4: 0.046 and 0.0435, 0.045, 0.0475. Period 5 (2/5): 0.039 and 0.0385, 0.043, 0.037. Period 5
  (1/5): 0.024 and 0.0235, 0.0275, 0.025. Step 27's numbers.
- **What it costs.** About half of the small round bulbs between the pages of the Rabbit's middle body. Period
  4's fine dust. Step 27's other open points are as they were: Twisted's ridges, the faint line over each body
  along the crease, the speckled ball round −1.
- **What is chosen.** How far the copy is turned. Θx = 0 is step 27. Θx = (π ÷ 2)·sin²(π·xq)·wgx, a quarter
  turn at yz 45, sends the copy wholly into the hidden partner there: Twisted 4 loose pieces, period 4 23, and
  the skin between the pages of the Rabbit nearly bare. Between the two, by patch with the shape sin²(π·xq)·wgx:
  π ÷ 16 at yz 45 leaves a loose body of 277 pixels over Twisted (44 pieces; period 4 549); π ÷ 8 gives 14 and
  345 with about 5 of 8 bulbs in one view of the Rabbit left; π ÷ 4 gives 48 and 253 with 2 or 3 left.
  xq·(1 − xq) is the product of the two shares of the way from the top to the waist, the same form as the lift
  (e1·e2), and carries no strength; that the product is read as an angle in radians is the choice.
  0.25·sin²(π·xq)·wgx, the same size without a kink at Re ω = 0 and −1, draws the same pictures (28 and 273).
- **Switched-off nodes.** (1) A quarter turn at the diagonal (above). (2) No further turn: step 27, pixel for
  pixel (checked on Twisted, the Rabbit and the Mandelbrot solid at 4 rounds with the corner text cut off; a
  first writing that set Θx = 0 and still ran the turn was not).
- **Tried for the same end and not kept** (in the tool by patch, on step 27). (1) Θx = (π ÷ 2)·sin²(π·xq) with no
  fade, and the same with π and with −π ÷ 2: Twisted 24 loose pieces and period 4 88 for the quarter turn either
  way; creases in the Mandelbrot picture at 3 and 4 rounds; the half turn frays the Rabbit. (2) The quarter turn
  times τ², times τ⁴, and times wgx: Twisted 7, 5 and 4 pieces, period 4 26, 16 and 23, the Mandelbrot picture at
  3 and 4 rounds step 27's, the Rabbit's skin between the pages nearly bare in all three.
- **A c of period 5 and 6** (centres of the 1/5 and 1/6 bulbs, (0.3791, 0.3359) at 40 rounds and
  (0.3889, 0.2165) at 48; neither is a named set). Step 25: clean separate bodies (12 and 96 loose pieces).
  Step 26: bodies with loose bodies round them (629 and 439). Steps 27 and 28: a cloud that fills the view. The
  quarter turn: bodies in a haze (718 and 138). Plain Inflated: a lump. Step 10: a striped mess. Step 19: loose
  flecks (339 and 1102). On paper: seen from c the far tip β lies 22° from the back end for the 1/5 bulb and 0°
  for the 1/6 bulb, inside the directions of the fan of bulbs on top (the Rabbit: 101°, Twisted 59.9°, period 4
  55.9°), so a rule that copies the whole fan onto the top copies the arm to β with it.
- **Version 2 beside it.** The discarded Version 2, the look the user named as the vision, draws Twisted, period
  4, the 1/5 bulb's c, the Rabbit and the Basilica as clean separate faceted bodies with no loose piece and only
  small bulbs on top. Loose pieces are a fault, not the look.
- **The square's own Mandelbrot solid** (step 22's switch for nothing turned, on step 27): the row of bulbs on
  the flat page; bulbs with a thickness on the upright page, where steps 22 and 23 have a frayed crest; bare
  skin from about 10° to 50° off the flat page; a dented, speckled region from about 50° to 80°.
- **What kind of step it is.** It changes the square. Both pictures change. For a c on the x axis the Julia
  solids are step 27's to the eye.
- **What it does not do.** Bulbs on the skin of the Mandelbrot solid between the rows. A c of period 5 or 6
  without a cloud. Twisted without ridges. A derivation of Θx's size and of the lift. A frame not read from c.

**Inflated on two pages, made symmetrical, step 29** is step 28 with its fold fading toward the two ends of the
line. Added on 2 January, under step 28. With the discarded attempts since the end of 2 January, on the user's word ("move steps 28-31 and 23-25 to the
discarded section"). Picture: `docs/img/step29-30-third-page.jpg` (steps 28, 29 and 30: the
Rabbit from the side, one of its side bodies from above, the skin of its middle body close up, Twisted, the
Basilica).

- **What it is for.** The user, on the report of step 28: "Ok really good, continue fixing (there are also
  stretched and missing bulbs on the rabbit)". Read as two things on the Rabbit, neither confirmed. Stretched:
  the bulbs on top of the two side bodies, which step 28 draws as ragged capsules with lines over the body, and
  the flat ovals between the pages of the middle body. Missing: the bare skin between the pages. Step 29 takes
  the lines and the raggedness; step 30 takes the ovals and the bare skin.
- **Why the capsules.** Step 27's fold is Y = ω + shift with shift = clip(−1 − 2·Re ω, 0, 1): the upright rule
  for Re ω ≥ −½, the flat rule for Re ω ≤ −1, the mirror image in the strip between. Next to the line
  Re ω = cos 2φ ÷ sin²θ (θ the angle from the line, φ the angle round it from the upright page), so the strip
  −1 < Re ω < −½ is the sheet −sin²θ < cos 2φ < −sin²θ ÷ 2: it hugs the diagonal between the pages and is about
  sin²θ ÷ 4 radians thick. The Rabbit's two side bodies hang 20° off the line, where the sheet is 1.7° thick.
  It cuts through what stands on top of them: the foot of a bulb is under the flat page's rule, its head under
  the upright page's, a mirrored slab between. The bulb is a tall capsule and the crease is a line over the
  body.
- **The rule.** **shift = clip(−1 − 2·Re ω, 0, ep) + (1 − ep)·rk**, with **rk = clip(½ − cos 2φ, 0, 1)** and
  **ep = q·(2 − q), q = min(tan²θ ÷ 2, 1)**. The fold keeps the part ep of its shift; the rest is laid between
  the pages by the ramp rk, which is as wide next to the line as anywhere: 0 within 30° of the upright page
  (cos 2φ ≥ ½), 1 within 30° of the flat page (cos 2φ ≤ −½). So next to each page the rule is that page's own
  round rule for every ep, and both pages are the flat square exactly. ep is 1 where a² ≤ ⅓ (the point more
  than 54.7° from the line), so round the plane a = 0 the rule is step 28's exactly; it falls to 0 at the
  line's ends and begins to fall without a kink. In the program `qe = min(0.5·sh ÷ ah², 1)`,
  `sho = min(max(0 − sh − 2·xd, 0), ep·sh)`, `rk = min(max(0.5 − (wh² − bh²), 0), 1)`,
  `shf = sho + (1 − ep)·rk·sh`.
- **What is chosen, and what each choice trades.** (1) How wide the ramp is. From page to page
  (rk = sin²φ, the point's share) it is the mix by shares of steps 13 to 22: the first writing of this step had
  it, and the Mandelbrot's bulbs came out a quarter longer round the heart again (period 3: 0.117 where step 28
  has 0.093; period 4: 0.049 against 0.0475). With no width it is the fold's own sheet: capsules. The middle
  third keeps the Mandelbrot's bulbs balls; no other width was measured. (2) How ep falls. ep = 1
  everywhere is step 28; it has to be 0 at the line's ends for the sheet to go. That it begins to fall at
  a² = ⅓ is not free: step 30 needs ep = 1 wherever a is the smallest of the three parts.
- **What it draws.** Rabbit: the bulb on top of each side body is whole and smooth, an egg with a tip bulb,
  where step 28 has a ragged capsule with a line through it; seen from above a side body carries one faint
  line where step 28 has several. That bulb is still about half as tall again as it is wide: its outline from
  the side is the flat Rabbit's own, whose bulbs are ears. The middle body, the pair on top of it (xz 90) and
  the bulbs at the yz places are step 28's. Rabbit standing: the same solid turned. Basilica,
  San Marco: step 28's solids to the eye. Loose pieces at 456 by 321: Twisted 24 (step 28: 26), period 4 270
  (271); Twisted at 760 by 535: 109 pieces on 134 pixels, none larger than 5. Mandelbrot: at 3, 4 and 80
  rounds step 28's pictures to the eye.
- **The measurement** (`tools/bulb-measure/measure.sh infl2s29`, 300 rounds; the same on the flat page, the
  diagonal and the upright page). Period 3: 0.098 and 0.093 along the x axis, 0.0935 outward, 0.093 round the
  heart. Period 4: 0.046 and 0.0435, 0.045, 0.0465. Period 5 (2/5): 0.039 and 0.0385, 0.043, 0.0405. Period 5
  (1/5): 0.024 and 0.0235, 0.0275, 0.025.
- **The map** (`tools/period-map/map.sh infl2s29 <dir>`). No band between two rows. At the foot of each bulb of
  period 3 a stub of period 3 two cells thick runs about a sixth of the way toward the next row, where step 28
  has a patch that does not settle. The three pages are the flat picture.
- **The chip check** says OK. For the first writing (by shares) it said DIFFERS with no broken number: one
  place of 46 656 (c = (−0.6998, 0.1488, −0.2713)) whose path leaves exactly at the last round counted, so that
  the last digits decide. On a grid of 72 a side no place differs.
- **A c of period 5 and 6.** A cloud, as in steps 27 and 28 (337 and 85 loose pieces; step 25: 12 and 96).
- **Switched-off node.** The fold at full size everywhere: step 28, pixel for pixel (checked on the Rabbit,
  Twisted and the Mandelbrot solid at 80 rounds with the corner text cut off).
- **What kind of step it is.** It changes the square. Both pictures change. Within 54.7° of the plane a = 0
  nothing changes.
- **What it costs.** The stub in the map. Nothing else was found.
- **Tried first and not kept** (in the tool by patch, on step 28). ep = sin²θ and ep = sin⁴θ with the rest of
  the shift laid by the point's share sin²φ: the side bodies clean, Twisted 41 loose pieces, period 4 225; the
  share makes the Mandelbrot's bulbs long (above).
- **What it does not do.** The flat ovals and the bare skin between the pages of the Rabbit's middle body
  (step 30). Everything step 28 left open.

**Inflated on two pages, made symmetrical, step 30** is step 29 with the flat square on a third page, the plane
through 0 square to the line (a = 0). Added on 2 January, under step 29. Picture:
`docs/img/step29-30-third-page.jpg`. With the discarded attempts since later that day, on the user's word ("ok
step 30 seems wrong then, replace it with one that doesn't have the wierd dust and also one that doesn't have
doubled bulbs on the flat plane"); step 31 stands in its place.

- **What it is for.** The second half of the same message: the flat ovals between the pages of the Rabbit's
  middle body, and the bare skin there.
- **Why the ovals, and why the skin is thin on bulbs.** On the plane a = 0, ω = −sin²φ (φ the angle from the
  top). Step 27's fold sends it to Y = −sin²φ up to the diagonal, a place on the flat page at the angle
  ψ = 2·atan(sin φ) from the far end of the next body. The flat square would have ψ = 2φ. So the copy runs at
  the speed 2·cos φ ÷ (1 + sin²φ): 2 at the top, 0.94 at yz 45. Across the plane the rule still stretches by
  the full amount, so a bulb copied near the diagonal is about twice as wide as it is high. And ψ ends at
  70.5°: of the next body's flat page only the part within 70.5° of its far end is copied, twice.
- **The rule.** The smallest of the three parts of the point (a along the line, b across it, w the height)
  says which page the point is nearest to, and the point gets that page's own round rule:

  | Smallest part | Page | New direction |
  |---|---|---|
  | w | flat | Y = ω + 1 |
  | b | upright | Y = ω for Re ω ≥ 0, Y = −conj ω for −½ ≤ Re ω ≤ 0 (step 25's fold) |
  | a, with b ≤ w | a = 0, toward the top | Y = ω ÷ (1 + ω) |
  | a, with b > w | a = 0, toward the waist | Y = conj((1 + ω) ÷ ω) |

  The planes between the regions are a = b (|ω + 1| = 1), a = w (|ω| = 1) and b = w (Re ω = −½); they meet
  where a = b = w (ω = e^{2πi/3}). On |ω + 1| = 1, ω ÷ (1 + ω) = ω + |ω|² = ω − 2·Re ω = −conj ω. On |ω| = 1,
  conj((1 + ω) ÷ ω) = ω + 1. On Re ω = −½, 1 + ω = −conj ω, so both halves of the third rule give −ω ÷ conj ω.
  So the rule has no jump, every crease is a mirror plane, and no number is chosen in it. Each of the four
  forms stretches evenly.
- **What it does on the third page.** There Y = −tan²φ toward the top and −cot²φ toward the waist: ψ = 2φ up
  to the diagonal and 180° − 2φ after it. That is the square of the pair (b, w) laid into the flat page: the
  top of a body goes to the far end of the next, yz 45 to the next body's waist, the waist to the far end
  again. So a body cut square to its line shows the flat fractal's outline between xy 45 and xy 90, mirrored
  eight times round. What stands at xy 90 on the flat page stands on top, and what stands at xy 45 stands at
  yz 45.
- **In the program.** ω·sh = xd + i·fv. In the new region both halves have the same top, (|ω|² + ω)·sh² =
  (zd² + sh·xd, sh·fv), over a unit that is |1 + ω|²·sh² toward the top and |ω|²·sh² toward the waist. The new
  direction is worked out from a top (yx, yy) and a unit un where (xt, vt) and sh stood, so nothing is divided
  by a number that can be 0. Outside the region the shift is step 25's, `min(max(0 − 2·xd, 0), ep·sh)`, with
  step 29's fade; ep is 1 on the whole new region (a smallest means a² ≤ ⅓), which the creases need. The
  turns of steps 26 to 28 and the lift are unchanged.
- **What it draws.** Rabbit: about three times as many bulbs on the skin between the pages of the middle body
  as step 28 has (about 35 against 12 in one close view), round and in pairs, a larger bulb with a smaller one
  beside it, where step 28 has flat ovals; the pair on top of the middle body (xz 90) kept; the side bodies
  without lines, with more bulbs. Rabbit standing: the same solid turned. Basilica: covered with small round
  bulbs, a column of them under the bulb on top, a ring of bulbs round each waist seen along the x axis; the
  same left and right (728 of 94 500 pixels of the outline from the side differ from the mirror image; step
  28: 260). San Marco: round bulbs of several sizes. Mandelbrot: at 3, 4 and 80 rounds step 28's pictures to
  the eye.
- **The measurement** (`tools/bulb-measure/measure.sh infl2s30`). Period 3: 0.098 and 0.093 along the x axis,
  0.0935 outward, 0.093 round the heart. Period 4: 0.046 and 0.0435, 0.045, 0.047. Period 5 (2/5): 0.039 and
  0.0385, 0.043, 0.0405. Period 5 (1/5): 0.024 and 0.0235, 0.0275, 0.025.
- **The map.** No band between two rows; at the foot of each bulb of period 3 the patch that does not settle,
  as in step 28. The three pages are the flat picture. The chip check says OK.
- **What it costs.** Loose pieces round Twisted and period 4, more than step 27 has (456 by 321: Twisted 639
  pieces on 2678 pixels, the largest 289; period 4 761 on 4231; step 28: 26 and 271; Twisted at 760 by 535:
  1597 pieces on 10 001 pixels, small bodies in an arc above the solid). A c of period 5 or 6 is a cloud, as
  in steps 27 to 29 (189 and 75 loose pieces on a solid that fills the view).
- **Why the loose pieces (on paper; the counts agree).** The cut of the solid along the third page is exactly
  a sector of the flat filled Julia set in the line's frame. Where four or more bodies meet at every meeting
  place, other large bodies of the flat set lie inside that sector, beside the waist, and the third page
  carries copies of parts of them. They differ from the wanted bulbs on the skin only in their distance from
  0, and the rule reads directions. The further turn of step 28 removes a copy whose path runs far out; these
  copies are of bodies, their paths stay, and the turn takes bulbs on the skin before it takes them.
- **Switched-off nodes.** (1) No third page and step 27's fold: step 29, pixel for pixel (the Rabbit, Twisted,
  the Mandelbrot solid at 80 rounds). (2) With (1): the fold at full size, step 28. (3) With (1): step 26's
  fold. (4) Step 28's quarter turn at the diagonal: Twisted 72 loose pieces on 133 pixels, period 4 125 on 243
  (fewer than step 28's 271), the pair on top of the Rabbit whole, its skin between the pages about as bare
  as step 28's with rounder bulbs; a c of period 5 still a cloud. (5) The other switches of steps 26 to 28:
  step 26's turn, no turn, no further turn, no lift.
- **Tried for the same end and not kept** (in the tool by patch). (1) The third page with the fold at full
  size: crease lines over the Rabbit's side bodies, as in step 28. (2) The further turn twice and four times
  as large, a quarter turn at the diagonal, and a sin⁴ shape: Twisted 329, 199, 70 and 116 loose pieces,
  period 4 476, 301, 113 and 231; the bulbs on the Rabbit's skin go with them. (3) The copy between the pages
  tilted about the line toward the top of the next body, in place of the turn into the hidden partner (not an
  even stretch): Twisted 0 to 2 loose pieces, period 4 3 to 5, and swirled bands and streaks on every skin.
  (4) An even version of that: a mirrored cap over the third page round the diagonal, reaching 45°, with the
  diagonal sent to the next body's diagonal: fine dust everywhere (Twisted 802 pieces, period 4 1101), the
  skin of the Rabbit and the Basilica nearly bare.
- **On paper, not tested.** Exact pages force mirror creases, and a mirror crease through the top keeps the
  image of the third page inside the flat or the upright page. A family without creases that stretches evenly,
  ω^α·(1 + ω)^(1 − α), is not the flat square on the pages.
- **What kind of step it is.** It changes the square. Both pictures change.
- **What it does not do.** Twisted and period 4 without loose pieces together with the full skin. Bulbs on the
  skin of the Mandelbrot solid between the rows. A c of period 5 or 6 without a cloud. Twisted without ridges.
  A derivation of Θx's size and of the lift. A frame not read from c.

**Inflated on two pages, made symmetrical, step 31** is step 29 with its fold halfway between the two pages and,
inside the fold, a lift that takes the new direction over the far end of the next body. Added on 2 January, under
step 29, in step 30's place. With the discarded attempts since the end of 2 January, on the user's word ("move steps 28-31 and 23-25 to the
discarded section"). Picture: `docs/img/step31-clean-waist.jpg` (steps 29, 30 and 31: the waist of the
Rabbit's middle body and of Twisted's close up, Twisted, the Rabbit).

- **What it is for.** The user, on the report of steps 29 and 30: "ok step 30 seems wrong then, replace it with
  one that doesn't have the wierd dust and also one that doesn't have doubled bulbs on the flat plane (like see
  the rabbit and twisted at the yz and xy intersections, or basically the xy 90/yz 0 bulbs). also, the algorithm
  is way slower now, what's up with that".
- **Where the doubled bulbs are.** At the waist of a body, where the flat page (w = 0) meets the plane a = 0:
  ω = −1. Seen close up (the Rabbit: camera target (0.351, 0.211, 0.05), yaw 31°, pitch 20° and 55°, distance
  0.9; Twisted: target (0.375, −0.042, 0.05), yaw −6.4°) steps 25 and 26 have one pair of bulbs at the Rabbit's
  waist. Steps 27, 28 and 29 have the pair and a second copy of one of its bulbs above and below the flat page.
  Step 30 has a flower of four.
- **Why.** Near the waist ω + 1 ≈ (w + i·|a|)², with a and w the small parts of the unit direction. The flat
  rule Y = ω + 1 gives √Y ≈ w + i·|a|: the new height 2w, the new part across the line 2|a|. That is the waist
  as the flat square has it. Step 27's fold is the mirror Y = −1 − conj ω for −1 < Re ω < −½, and Re ω > −1
  beside the waist is w > |a|. There √Y ≈ |a| + i·w: the new height 2|a|, the new part across 2w. What stands
  beside the waist along the line is copied above and below it. Step 30's cap rule conj((1 + ω) ÷ ω) has the
  same crease, |a| = w.
- **One strip, three faults.** With exact pages and an even stretch a single mirrored strip is
  p − ½ < Re ω < p with p between −½ and 0. On the plane a = 0, ω = −sin²φ (φ from the top), and Y runs from 0 at
  the top to p, back through 0 at ω = 2p, on to p + ½, and back to 0 at the waist. p = 0: creases through the
  top, the plane stays in the upright page, a nub (step 25). p = −½: creases through the waist, the plane stays
  in the flat page, doubled bulbs at the waist (steps 27 to 30). Between: Y passes through 0 at ω = 2p, and a
  half disc round that place is laid onto a quarter disc round the far end of the next body, a square root: a
  sliver (step 26, p = −¼, at yz 45).
- **The reach, and the loose pieces.** Next to the top the plane a = 0 carries the next body's flat page out to
  Y = p, which is 2·atan √|p| from its far end: 53.1° for p = −¼, 70.5° for p = −½, 90° for step 30's cap. Seen
  from the next body's centre the far tip of Twisted's flat set lies 60° from that far end and period 4's 56°.
  Step 26's reach leaves both out.
- **The rule.** Step 26's strip, −¾ < Re ω < −¼, with step 29's fade ep toward the line's ends
  (`sho = min(max(0 − 0.5·sh − 2·xd, 0), ep·sh)`, the rest of the shift laid by step 29's ramp). With t the
  share of the way through the strip (t = sho ÷ (ep·sh)):

      hh = (2·t·(1 − t))²·ep        Im Y = √((Im ω)² + hh²)        Re Y as the fold gives it

  On the plane a = 0 (Im ω = 0, ep = 1) Y runs from −¼ over i/4 to +¼: |Y| is 0.25 at both creases and halfway
  and 0.18 at its least. √Y is the stereographic coordinate of the new direction from the far end of the next
  body (real part: height; imaginary part: across the line), so that plane is sent: for φ from 0 to 30°, out
  along the next body's flat page to 53° from its far end; for φ from 30° to 60°, round the far end at 46° to
  53° from it, a quarter turn about the next body's line; for φ from 60° to 90°, back in along its upright page.
  At the top and at the waist the rule is a page's own round rule on every side.
- **Why t·(1 − t) and not a sine.** The lift has to be exactly 0 outside the strip. `rest = ep·sh − sho` is
  exactly 0 wherever the shift is at its cap, so `uq = sho·rest ÷ ((ep·sh)² + 10⁻³⁰)` is exactly 0 at both
  creases and beyond. The first writing had hh = ¼·sin²(π·t): in 32-bit numbers sin(π) is −8.7·10⁻⁸, so on the
  flat page the height of Y was about 10⁻¹⁵ and not 0. Where a path on the flat page comes to a waist (Re Y → 0)
  the height of the new direction is then √(Im Y) and not 0, the gain of the height pair is that over a height
  share of 10⁻³⁰, and its square is too large for a 32-bit number: the path is no number and counts as having
  left. `tools/period-map` showed it as single black places on an arc through the bulb of period 3 on the flat
  page and on the diagonal, and `tools/bulb-measure` as half widths of 0.0165 and 0.0555 along the x axis where
  the bulb has 0.098 and 0.093. With the lift exactly 0 both are as in step 29. No picture of a solid showed it.
- **The turn behind 0.** In step 26 the part across the line of the new point (Im √Y) is 0 on the plane a = 0
  at ω = −½ only, and the turn of the pair (b, bp) winds round that place. With the lift it is 0 on that plane
  from ω = −¾ to ω = −1, where Y is real and positive, and nowhere above. So the turn winds round ω = −¾: the
  direction of (e + i·ζ) ÷ (e − i·ζ) with e = √¾ (`cxh = 0.75·sh − zd`, `cyh = 1.7320508·tau·zr`), flattened as
  in step 26. None on the plane from the top down to φ = 60°; a half turn on the flat page and at the ends of
  the line.
- **No further turn.** Step 28's Θx is a switch here and is off. With it on: Twisted 3 loose pieces, period 4 8,
  the same pictures to the eye.
- **What it draws.** Rabbit: one pair of bulbs at the waist of the middle body, a row of small round bulbs along
  the flat page, nothing above or below; on top of the middle body (xz 90) one whole bulb with a smaller whole
  one beside it; smooth side bodies, no lines over them; no sliver at yz 45. Rabbit standing: the same solid
  turned. Twisted: separate bodies, three bulbs side by side at the waist of the middle body. Basilica: the
  same left and right (420 of 50 510 pixels of the outline from the side differ from the mirror image; step
  29: 174), the bulb on top whole, rows of small bulbs along the two pages, nothing on the diagonals seen along
  the x axis. San Marco: round bulbs of several sizes in rows. Mandelbrot: at 3 and 4 rounds step 29's
  pictures; at 80 rounds the round heart and eight rows, the bulbs of period 3 cleaner balls, the ball round
  −1 smoother than step 29's.
- **Loose pieces** (456 by 321). Twisted: 5 pieces on 6 pixels (step 28: 26; step 29: 24; step 30: 639 on
  2678). Period 4: 7 on 31 (step 28: 271; step 30: 761). At 760 by 535: Twisted 9 on 24 (step 30: 1597 on
  10 001), period 4 19 on 111. A c of period 5: 366 pieces on 3009 pixels, bodies with loose bodies round them,
  as in step 26, where steps 27 to 30 draw a cloud. A c of period 6: a cloud.
- **The measurement** (`tools/bulb-measure/measure.sh infl2s31`). Period 3: 0.098 and 0.093 along the x axis,
  0.0935 outward, 0.097 round the heart. Period 4: 0.046 and 0.0435, 0.045, 0.0475. Period 5 (2/5): 0.039 and
  0.0385, 0.043, 0.042. Period 5 (1/5): 0.024 and 0.0235, 0.0275, 0.0245. The same on the flat page, the
  diagonal and the upright page.
- **The map.** No band between two rows and no stub at the foot of a bulb of period 3; a small patch on the
  bulb's shoulder does not settle. The three pages are the flat picture. The chip check says OK
  (979/0, 553/0, 295/0, 1116/0).
- **What it costs.** The skin between the pages of the Rabbit's bodies is nearly bare: two or three small round
  pairs in a close view of the middle body where step 29 has about twelve bulbs, flat ones among them. The
  Basilica's skin has little between the two pages. A fine speckle lies on the front of the Mandelbrot heart
  seen along the x axis. A c of period 6 is a cloud.
- **Why the skin is bare.** The bulbs between the pages of steps 27 to 30 were the next body's flat page laid
  along the plane a = 0 from the top to the diagonal and mirrored from there to the waist. Here that plane
  carries the flat page for φ under 30° and the upright page for φ over 60°; between, Y is off the real axis,
  so nothing that stands on a page of the next body is copied.
- **What is chosen.** The lift's peak, ¼: half the width of the strip and the distance |Y| at which the plane
  a = 0 enters and leaves it. With 0 it is step 26 with a fade. Its shape (2·t·(1 − t))² between the creases,
  flat at both, and that it is joined to Im ω by the root of the squares. The strip's place is not chosen: it
  is the one that lies as far from the flat page as from the upright page. Step 29's two choices and step 24's
  lift of the height are still in it.
- **Switched-off nodes.** (1) No lift: step 26's slivers. (2) Step 27's fold and no lift. (3) Step 27's turn.
  (4) Step 28's further turn. (2), (3) and (4) together: step 29, pixel for pixel (the Rabbit, a side body
  from above, a c of period 5, the Mandelbrot solid at 3 and 4 rounds). (5) No turn, and no lift of the height,
  from steps 26 and 25.
- **Tried for the same end and not kept** (in the tool by patch, on step 29). (1) Step 26's fold with the fade
  and step 26's turn alone: a clean waist, the pair on top, spikes and slivers at yz 45 and on the Basilica's
  diagonals. (2) The place ω = −½ blown up: inside the half disc |ω + ½| < ¼ the distance ρ from −½ replaced
  by ⅛ + 2ρ², which meets the mirror at ρ = ¼ with the same slope, so that the place yz 45 is laid onto the arc
  |Y| = ⅛. Rabbit and Twisted clean (Twisted 6 loose pieces, period 4 21); the Basilica speckled all over in a
  first writing (ρ over sh not cut off at 1), then whole with spikes on its rim seen along the x axis; scratch
  marks on San Marco. (3) Im Y = Im ω + ¼·sin²(π·t)·exp(−4·(Im ω)²)·ep: the same pictures as the root of the
  squares. (4) The turn left winding round ω = −½: the same pictures.
- **What kind of step it is.** It changes the square. Both pictures change.
- **How much arithmetic.** 321 operations a round (step 29: 333; step 30: 366), 18 square roots, 2 of sine,
  cosine and arc tangent (step 30: 6), 33 divisions.
- **What it does not do.** Bulbs on the skin between the pages. A c of period 6 without a cloud, of period 5
  without loose bodies. Bulbs on the skin of the Mandelbrot solid between the rows. Twisted without ridges. A
  derivation of the two lifts. A frame not read from c.

**Inflated on two pages, made symmetrical, step 32** is one square with no fold in it: within 30 degrees of each
page that page's own round rule, untouched, and a smooth passage between. Added later on 2 January, in a new
session, under step 27. In the working list. Picture: `docs/img/step32-no-fold.jpg` (steps 22, 27 and 32: the
Basilica, the top and the waist of the Rabbit's middle body, Twisted, period 4, San Marco, the Mandelbrot solid).

- **What it is for.** The user, at the start of that session: "step 22 had stretched out bulbs while step 27
  (while also being so much slower for some reason) has doubled bulbs and weird dust in some fractals, which all
  needs to be resolved (without messing up what is already good, like 27's vertical bulbs and 22's surface bulb
  distribution [roughly, I'm not saying it has to be exactly the same, but the good part is right now I seem to
  be able to zoom in forever which is good])".
- **One chart for every rule of this family.** A rule of steps 13 to 31 reads three sizes of the point: a along
  c's line, B across it, W the height, with r² = a² + B² + W². Seen from the front end of the line a direction
  is the complex number q = (B + i·W) ÷ (r + |a|), inside the unit disc; the arc |q| = 1 is the plane a = 0,
  q = 1 the waist and q = i the top. The flat page's own round rule (a² − B², 2|a|B, 2rW), which is Inflated,
  is F(q) = 2q ÷ (1 − q²) in this chart. The upright page's, (a² − W², 2rB, 2|a|W), is U(q) = 2q ÷ (1 + q²).
  Both are conformal, so each stretches every way alike.
- **What the faults have in common.** What a body carries round its middle is decided by where the rule sends
  the arc |q| = 1. F sends q = e^(iφ) to i ÷ sin φ: onto the next body's upright page. U sends it to 1 ÷ cos φ:
  onto its flat page. A copy made there is as tall against its width as the stretch of the direction map
  against 2. F on the arc stretches by 2 at the waist, 1.38 at yz 30, 0.94 at yz 45 and 0.58 at yz 60: round
  next to the waist, flat farther up. Step 22 mixes F and U by shares everywhere, which is conformal nowhere
  between the pages: ovals. Step 27 folds, which is conformal, but its crease runs through the waist (a second
  copy of a waist bulb above and below the flat page) and it lays the next body's flat page along the arc as
  far as 70° round from its far end. Seen from 0 the far tip of Twisted's flat fractal lies 60° from that far
  end and period 4's 56°: loose pieces in the air.
- **The rule.** D(q) = 2q ÷ (1 − μ·q²) with a real μ that depends only on φ, the angle round the line from the
  flat page: μ = 1 for φ under 30° (F, untouched), μ = −1 for φ over 60° (U, untouched), and between the two
  μ = 3p − 4p³ with p = cos 2φ cut off at ±½, which meets both ends without a kink. Written out for the unit
  direction (ah, bh, wh): pn = (1 + μ²)(1 + ah²) + 2ah(1 − μ²) − 2μ(bh² − wh²), dq = pn + 4(bh² + wh²), and the
  new direction is ((pn − 4(bh² + wh²)), 4bh·((1 − μ) + ah(1 + μ)), 4wh·((1 + μ) + ah(1 − μ))) ÷ dq, a unit
  direction again. No fold, no crease, no case.
- **Where the arc goes.** For φ under 30° along the next body's upright page, from its far end out to
  2·atan ½ = 53°. For φ over 60° along its flat page, from 53° in to the far end. Between the two, round the
  far end at about 53°. So a waist and a top are whole conformal copies of the far end of the next body, and the
  flat page is never laid on farther than 53° round: under period 4's 56°. A sector of 32° would reach 56°.
- **Behind 0.** The new part across the line is 4bh·((1 − μ) + ah(1 + μ)) ÷ dq. The part with ah is the flat
  square's 2aB and changes sign behind 0 by itself. The part with (1 − μ) does not, and is nothing on the flat
  page: behind 0 it is turned into the hidden partner by step 27's angle (none on a = 0, a half turn where the
  point is farther back than it is high). The two parts are added as one complex number and only its direction
  is used.
- **The height between the pages.** With the rule as above a bulb of the Mandelbrot solid does not close round
  the heart: its cycle holds in a layer on the heart from one row to the next, a thick band in the map. Step
  24's cure in another form: the height's gain times 1 + 2·bh²·wh² ÷ (bh² + wh²), which is the harmonic mean of
  bh² and wh², nothing on both pages and at the ends of the line, and the new point set back to the distance
  r². Mapped and measured in four strengths (period 3, half width round the heart; along the x axis it is
  0.098 and 0.093): half of it, a stub a third of the way to the next row and 0.098; this much, a stub a fifth
  of the way and 0.092; twice, a clean foot and 0.0835; without the factor that is nothing at the ends of the
  line, the heart is eaten.
- **The frame.** Step 22's, with the arithmetic left out that has been nothing since step 22: the lean of the
  page and the choice between two pages (tq = 0 there, so five numbers were worked out to be 1 or 0 every
  round). Drawn before and after: the same pictures but for the time in the corner.
- **How much arithmetic.** 218 operations a round, 8 square roots, 2 of sine and cosine, 19 divisions, 10
  numbers carried. Step 27: 297, 16, 2, 33 and 17. Step 22: 224, 14, 0, 21 and 15. On the processor the
  Mandelbrot solid at 80 rounds is sharp in 41 s where step 27 takes 206 s.
- **What it draws.** Rabbit: one pair of bulbs at the waist of the middle body, a row of small round bulbs
  along the flat page and a column up the plane a = 0, nothing above or below the pair; on top of the middle
  body one bulb with a smaller one beside it; separate bodies. Rabbit standing: the same solid turned. Twisted
  and period 4: separate bodies with nothing loose. Basilica: the same left and right, the same from the side
  and from above, the bulb on top whole; round bulbs in rows along the two pages and round the plane a = 0
  next to the waist and the top. San Marco: round bulbs of several sizes, fewer than step 27's, and some
  crescents. Mandelbrot: the round heart and eight rows at 80 rounds with less speckle than step 27; smooth at
  3 rounds where step 27 shows faint crease lines, soft ridges at 4 and none of step 27's curved creases.
- **Loose pieces** (a count of the patches that do not touch the largest one, 520 × 440, 24 rounds). Twisted:
  0 (step 27: 168 on 1 546 pixels). Period 4: 1 on 1 pixel (556 on 3 380). A c of period 5 in the bulb 2/5
  (−0.504340 + 0.562766i): 0 (117 on 735). The c off the plane: 1 (232). The Disconnected c: 67 (88); its
  arcs of loose pieces above and below are gone. Siegel disc: one striped body with rough edges where step 27 draws a
  cloud of dust. A c in the bulb 1/5 (0.379514 + 0.334932i) and 1/6 (0.389007 + 0.215851i): a cloud in both steps.
- **The measurement** (`tools/bulb-measure/measure.sh infl2s32`). Period 3: 0.098 and 0.093 along the x axis,
  0.0935 outward, 0.092 round the heart. Period 4: 0.046 and 0.0435, 0.045, 0.0475. Period 5 (2/5): 0.0395 and
  0.0385 along the x axis, 0.0375 round the heart. Period 5 (1/5): 0.024 and 0.0235, 0.0255. The same on the
  flat page, the diagonal and the upright page.
- **The map.** The three pages are the flat picture. Between two rows no band; a stub of a bulb's own cycle at
  the foot of each bulb of period 3, a fifth of the way to the next row, where step 27 has a patch of the same
  size that does not settle. The chip check says OK (990/0, 550/0, 296/0, 1096/0).
- **What it costs.** Fewer bulbs on the skin between the pages than steps 22 and 27 have. What stands there is
  a copy made through the passage between the two rules (φ from 30° to 60°), where the rule is not conformal:
  a few flat marks on the Rabbit, crescents on San Marco. The stub in the map. A c in a bulb next to the cusp,
  where five or six bodies meet at every meeting place, is a cloud: the far tip of its flat fractal lies
  inside the 53°.
- **Why the skin is barer, and what the next step has to change** (on paper; every rule drawn that day agrees;
  no test of its own). A rule with no fold sends two directions to each direction. Its area stretch, taken over
  all directions, is therefore 2 on average, and a round copy at the flat square's speed needs 4. So it has the
  full stretch on part of the ball of directions only (here: next to the waist and the top inside the two
  sectors, which is where the round bulbs stand) and too little on the rest. A fold sends more directions to a
  direction inside its strip; that is how steps 23 to 31 filled more of the skin, and each place for the crease
  paid for it (a nub, a doubled waist, a sliver, loose pieces). Round bulbs on the whole skin need four
  directions to each direction. The rules here that have that (the square of a size and two angles, step 30's
  third page) copy two more sectors of the flat fractal into the air. Open: four to one, with the two extra
  copies in the hidden numbers and not in the air.
- **What is chosen.** Two things. The 30°: wider lays more of the next body's pages onto a body, flatter the
  farther from a page, and from 32° on the flat page is laid on past period 4's far tip; with none (the first
  switch) the skin between the pages is bare and the bulb on top of the Rabbit's middle body is one drawn-out
  spindle with no smaller bulb beside it. The height's extra
  growth: it trades a stub of the band against the thickness of a Mandelbrot bulb round the heart, and the
  harmonic mean is the strength at which the bulbs of period 3, 4 and 5 are balls to within a twelfth.
- **Switched-off nodes.** (1) No sectors: μ = cos 2φ from page to page, which is steps 13 to 15's mix by
  shares: a clean Basilica with bulbs on the two pages only, and one drawn-out bulb on top of the Rabbit's middle
  body. (2) No extra growth of the height: the band back
  round the Mandelbrot heart. (3) No turn behind 0: the bulb on top of the Rabbit's middle body doubled and
  mirrored, short spikes on its skin.
- **Tried for the same end and not kept** (in a model on the processor that draws the Julia solids of a flat c,
  checked against the tool on step 27; then in the tool by patch). (1) Three rules that lay the arc along the
  flat page as far as 90° at the diagonal: clouds and dust on Twisted. (2) μ = cos 2φ all the way: clean, a
  bare skin, one drawn-out bulb on top of the Rabbit. (3) F up to 60° and a passage to U over the last 30°: bulbs all over
  the skin, flat ones with a level top, a collar under the bulb on top, and the Rabbit's pair on top lost. (4)
  The sign behind 0 made by a complex square root in place of the turn (167 operations, no sine): no band, a
  grey layer on the heart that does not settle, rough bodies on the Rabbit and Twisted. (5) The U part keeping
  its sign everywhere behind 0, a tear: no band. (6) The height's gain times 1 + (1 − μ²): no band, the heart
  eaten.
- **What kind of step it is.** It changes the square. Both pictures change. Step 22's reading of c is kept.
- **What it does not do.** Round bulbs on the whole skin between the pages. A c in the bulbs 1/5 and 1/6
  without a cloud. Bulbs on the skin of the Mandelbrot solid between the rows. Twisted without ridges. A
  derivation of the 30° and of the height's extra growth. A frame not read from c.

**Inflated on two pages, without a tear** is the symmetrical entry with its turn replaced, added on 30 December
right under it in the tool. The line, the pages and the pair are the symmetrical entry's own, with the line as it
was before that entry's sixth change (in the page c is nearer to). Pictures:
`docs/img/two-pages-no-tear-julia.jpg`, `docs/img/two-pages-no-tear-mandelbrot.jpg` and, cut by cut,
`docs/img/two-pages-no-tear-cuts.jpg` (rows: the symmetrical entry, this entry, this entry with its switch on).

- **What was changed, and why.** The symmetrical entry keeps its bulbs round with a turn that changes way at two
  places: across c's line, and halfway between the pages. A rule that changes way is torn there, and the survey of
  30 December found those tears as the flat steps that cut every Julia solid of a c inside the heart. Here nothing
  changes way. Three numbers lie off the line: b (across the line, in its page), and the pair (po, pg). With
  s = b² + po² + pg², fb = b³ ÷ s and fo = po³ ÷ s, the square is
  (a² − s, 2·(a·b + fo·pg), 2·(a·po − fb·pg), 2·(a·pg + fb·po − fo·b)), set to the length r². On the page the line
  lies in (po = pg = 0) and on the page square to it (b = pg = 0) the added parts are 0: the flat fractal, exact.
  Between the pages the added part feeds the hidden number by b·po·(b² − po²) ÷ s and pushes neither b nor po.
- **Why it grows evenly without a tear.** A step off either page has two directions to go: the other page's
  direction and the hidden number. The added parts turn the one into the other by the same angle a flat step turns
  by, on both pages. That is even growth, and it needs no change of way, because a turn has no way to change. The
  symmetrical entry has only the size of the pair to work with, so its turn can only push toward a page or away
  from it; pushing away from both pages leaves one place between them where the push changes way.
- **Halfway between the pages the flat fractal shows a third time.** There b·po·(b² − po²) is 0, so nothing is
  added. Seen along the x axis, each body of the Basilica carries eight bulbs of one size: four on the pages and
  four between them. The symmetrical entry has four and specks between. A step off those in-between planes does
  not grow evenly (one direction grows more than the plane, the other less), and their bulbs are a little ragged.
- **What it draws** (Julia pictures at 32 and 40 rounds, Mandelbrot at 80).
  - Basilica and San Marco: round bodies with bulbs on top, round the waist and between the pages, and short
    scratches on the skin. A c a little off the x axis (−1 + 0.05·i): the same.
  - A c inside the heart, off the x axis (0.2 + 0.3·i, −0.3 + 0.3·i): smooth bodies with flow lines, like shells,
    where the symmetrical entry draws crumpled lumps cut by flat steps. The Siegel disc: one smooth striped body
    where the symmetrical entry draws a cloud. Cauliflower: a ball with whorls in place of pits.
  - Rabbit, Twisted, periods 4 and 5, the Rabbit standing: the same separate bodies as the symmetrical entry, with
    extra curved fins on them. This is the entry's open fault, and the switch below removes it at a price.
  - Kokopelli and the Airplane: the same beads as the symmetrical entry.
  - Mandelbrot: the heart is round across. Cut across the x axis at x = −0.5, −0.12 and 0.2 after 300 rounds it is a
    quarter disc in each quarter, where the symmetrical entry is a diamond at the back and has a notch at the
    front; the four grooves that the symmetrical entry's heart shows along the x axis are gone, with a faint crease
    left at the front. Bulbs stand on the two pages only, as before. They are ridged like stacked discs where the
    symmetrical entry draws balls with small bulbs, and thin bands of other periods run along the pages on the
    heart's skin.
- **The node that is switched off: the pair not turned with the line.** As built, the pair is turned to c's line
  before the square and turned back twice after it, exactly as the flat part is. With the switch on, the pair is
  left alone. Every Julia picture of a c on the x axis is the same either way. With the switch on, the Rabbit,
  Twisted and period 4 are as clean as in the symmetrical entry; the Mandelbrot picture gets worse: the bulb of
  period 3 is drawn out into a band round the heart, thin shells of other periods lie on the heart, and loose
  bulbs of period 4 hang between the pages at the front.
- **Why no one setting serves both pictures** (worked out on paper; the pictures and cuts above agree). A rule
  with no tear has to tell the directions of the pair apart, so it matters how the pair is carried from step to
  step. The bodies of a Julia set that meet at the point c leaves alone go round that point from step to step. A
  height over one of them has to arrive over the next as a height, not as part hidden number: that asks for a pair
  that is not turned with the line. The run of 0 in the Mandelbrot picture asks for the opposite: the pair has to
  grow by the same turned number as the flat part, or a loop of an odd period brings c's height back mirrored. The
  symmetrical entry is spared the choice because only the size of its pair counts, and that is also why it has a
  tear.
- **Judge its Mandelbrot picture at 80 rounds or more.** Places beside the heart leave slowly. At 40 rounds the
  heart of every form tried here looks square and layered; cuts on the processor after 300 rounds show what stays.
- **Tried and not kept, all outside the tool.**
  - The symmetrical entry's turn without its push on b, and with that push faded toward the line: the Basilica's
    round bulbs become large curved flaps, and the flat steps inside the heart stay. The push on b is what keeps
    the Basilica's bulbs round, and the steps come from the tear between the pages.
  - Other shapes of the added part: fo with the other sign (star-shaped scars on the Basilica); fb = b and fo = 0,
    which is Height pushes back along x with its length set and c's line (a star scar on the Basilica, smooth
    bodies off the x axis, a heart like a pillow with four grooves); a third part for the hidden number, pg³ ÷ s
    (as this entry, no gain).
  - The line on the x axis for every c: the Basilica is the same, the Rabbit and Twisted are tall lumps. The line
    read from c is still needed.
  - The pair turned once after the square and not before it: the Mandelbrot heart is round, with bands of period 2
    wrapped over its back half.
  - The pair not turned, with c's height added turned by all the line's turns so far (two ways of writing it): the
    same Julia pictures as with the switch on; the Mandelbrot picture is striped in the colours of many periods
    and never settles, because the rule then changes from step to step.
  - The pair not turned and the line taken the other way round: the Mandelbrot heart is thin between the pages, a
    star with four points across.
  - In the Julia picture, the start height turned to c's line, or turned to the direction from the point c leaves
    alone: the first cleans the middle body and puts the fins on the others; the second does the same and takes the
    Basilica's in-between bulbs away.
  - c's height added along the line that joins the two points c's rule leaves alone, both ways round (cuts only,
    on the form with the pair turned once): one way is as clean as this entry, the other has grey fringes.
- **What is left over.** The extra fins off the x axis, or the worse Mandelbrot picture: one of the two. Bulbs of
  the Mandelbrot picture on the two pages only. The ridged Mandelbrot bulbs. The scratches on the Basilica. The
  line is still read from c, with the symmetrical entry's test for the ball round −1.
- **Drawn by walking to the solid** in both pictures.

**Inflated with vertical bulbs** is z·z + c with the flat fractal on the flat page (h = 0) and on the upright page
(y = 0), and between the pages a skin that settles: every bulb is a balloon, and the bulbs the flat fractal has along
its rim stand up from the x axis as well as lie to its sides. One formula for both pictures, with only the start different. A
point carries five numbers: x, y, h, and two hidden numbers u and b, which start at 0 and to which c adds nothing.
3 nodes before the iterations (the start, u = 0, b = 0) and 61 nodes an iteration, of ×, +, −, ÷ and √: the shares
and w (a group of 13 nodes), the square (24), f (12), all five times f (11), c is added. No test, no fold, no table,
and no node asks which picture it is in.

- **The square of the five numbers.** sy = y² ÷ (y² + h²) and sh = h² ÷ (y² + h²) are the shares of y and of h in
  the sideways part of the point, and w = y²·h² ÷ (y² + h²). Then x ← x² − y² − h² + w, y ← 2·(x·y − sh·h·u),
  h ← 2·(x·h − sy·y·u), u ← 2·(x·u + y·h), b ← 2·√(x² + y² + h² − w)·b + w + u² + b², all five times
  f = r² ÷ (how far the new five are from 0), r how far the old five are from 0, and c is added to x, y and h. The
  fourth part of the point holds √(u² + b²), so the test "has the point left" counts all five.
- **On each page it is the flat square.** On the flat page h, u and b are 0 and stay 0, w is 0 and f is 1:
  (x² − y², 2·x·y). On the upright page y, u and b are 0 and stay 0: (x² − h², 2·x·h). Measured with the rule in
  plain numbers: the two cuts of the Mandelbrot picture differ from the flat Mandelbrot set at 0 of 160,000 places
  each, and so do the two cuts of the Basilica's solid and of San Marco's (c = −0.75) from the flat sets. The
  Rabbit's cut along the flat page is the flat Rabbit (0 of 160,000); its cut along the upright page is not (8,804
  differ), since adding its c lifts a point off the upright page every round.
- **For c = 0 the solid is the ball of radius 1.** f sets the distance of the new five numbers from 0 to r². The
  solid reaches 1.000 from 0 in each of six directions tried.
- **Beside a page a step off the page grows as much as the page does.** Beside the flat page (h small) the shares
  are 1 and 0 and w is h², up to the next power of h: x + i·y is squared, the pair h + i·u is multiplied by twice
  x + i·y, and b takes h² + u² + b², which is what the step off the page would add to the length of the square. It
  does not go back to x. Beside the upright page it is the same with y and h changed round, and u is one number for
  both. Basilica: the bulb at 0.644 on the y axis reaches 0.066 from its middle along the page and 0.069 off it, and
  the bulb at 0.644 on the h axis the same: balls. The bulb round −1 reaches 0.244 along y and along h and 0.237
  half way between.
- **w is what keeps the skin still.** w is the part of y² + h² that goes to b and not back to x. With w = 0
  everywhere all of it goes back, and a band of the skin half way between the pages settles on no cycle. With twice
  w the solid is nearly the same as with w (the disc round −1 is more pinched between the pages). How much w is
  taken is the one choice in the rule.
- **The same for a point and the point opposite it.** The hidden numbers start at 0, so the first square of −z is
  the first square of z. 0 of 1,240 cells of a grid of the Basilica's solid differ from the cell opposite.
- **Its Mandelbrot picture has the flat Mandelbrot set on both pages, and a smooth skin between them.** The bulb on
  top of the heart is there four times and not as a ring: at x = −0.12 the solid reaches 0.881 from the x axis
  along y and along h, and 0.666 half way between. The heart is as far out between the pages as on them: 0.636 on a
  page and 0.644 half way between at x = 0; 0.624 and 0.641 at x = −0.3; 0.518 and 0.524 at x = −0.5; 0.545 and
  0.516 at x = 0.2. The disc round −1 is flatter between the pages: 0.250 on a page, 0.233 half way between. On a
  cut across the x axis at x = 0.2, 8 of 8,836 places of the solid have settled on no cycle of up to 40 points after
  600 rounds (Inflated on two pages: 18 of 100); at x = −0.12, 24 of 14,204. Seen from above, 40 of 15,820 places
  outside the flat Mandelbrot set have solid above them: the dent of the heart, which the upright page's heart
  covers. Seen along the x axis the dent shows as four shallow grooves between the two pages.
- **Bulbs stand on the two pages only.** A bulb of the flat page that lies off the x axis (the bulb on the side of
  the heart) is a balloon with the flat page's bulbs round its rim and none on top. A bulb on the x axis (the heart,
  the disc round −1) carries the bulbs of both pages.
- **What is wrong: just outside the flat Mandelbrot set a Julia solid is a hollow shell and not dust.** The second
  hidden number makes orbits the flat rule does not have: a point off the pages can settle with b not 0 (for
  c = 0.32: at x = 0.522, b = 0.304). For c on the x axis the solid is whole at 0.25 and is hollowed out from the
  pages as c grows: of a cube of side 2.4 round 0, after 400 rounds 31 of 100 places stay at c = 0.25, 8.9 at 0.27, 4.2 at 0.32 and
  none at 0.36. On the pages themselves the hidden numbers stay 0 and the cut is the flat dust.
- **What is wrong: off the x axis a body is thin where it meets the next.** Twisted (c = 0.255 + 0.555i, in the
  list of known Julia sets), where four bodies meet at each spiralled point: 0.1 from such a point the solid stands
  0.020 high on average over the places of the flat set (Inflated: 0.045), and 0.05 from it 0.009 (Inflated: 0.022).
  In the picture the bodies stop short of the points where they meet. At the middle of the same bulb
  (c = 0.282 + 0.530i) it stands 0.033 high at 0.1, and for the Rabbit 0.061.
- **What is wrong: the bulbs above a Julia solid are right only when c lies on the x axis.** The upright page stands
  on the x axis. For c on it (Basilica, San Marco) the upright cut of the solid is the flat Julia set again, so the
  bodies above the middle body are the ones beside it. For c off it (Rabbit, Twisted) a point of the upright page
  leaves that page at the first step, and the upright cut is not the flat set: straight above 0 the solid is the
  heights h for which c − h² lies in the flat set, a row of separate balls over the middle body.
- **Drawn by walking to the solid, the length of a step measured by three neighbours**, in both pictures. The rule
  stretches across the radius far more than along it, so the stretch along the radius says the solid is much
  farther than it is: with it the walk stepped over the thin arms and the small balls.

**Inflated on three pages** is Inflated with vertical bulbs with a page for its first hidden number, added on
28 December. One formula for both pictures, with only the start different. Five numbers as before: x, y, h and the
hidden numbers u and b. 3 nodes before the iterations and 67 nodes an iteration, of ×, +, −, ÷ and √: the shares and
w (18), the square (25), f (12), all five times f (11), c is added. No test, no fold, no table.

- **Why a third page.** Under Inflated with vertical bulbs a bulb beside the middle body carries bulbs in its own
  flat plane and none square to it, and a bulb standing on the middle body carries one ring of bulbs, not two. One
  step sends such a bulb onto a body on the x axis with its sideways number laid along u: beside the bulb at
  (0, −0.66, 0) a step up becomes 2·y·h in u. What stands on the bulb square to its plane is what that body carries
  along u, and there the square of u went to b: nothing lay along u.
- **The square.** y, h and u are three sideways numbers. S = y² + h² + u², the shares are sy = y² ÷ S, sh = h² ÷ S,
  su = u² ÷ S, and w = (y²·h² + y²·u² + h²·u²) ÷ S. Then x ← x² − S + w, y ← 2·(x·y − (sh + su)·h·u),
  h ← 2·(x·h − (sy − su)·y·u), u ← 2·(x·u + y·h), b ← 2·√(x² + S − w)·b + w + b², all five times f, and c is added
  to x, y and h.
- **On each of the three pages it is the flat square**: (x² − y², 2·x·y) with h = u = 0, (x² − h², 2·x·h) with
  y = u = 0, (x² − u², 2·x·u) with y = h = 0. w is 0 and f is 1 on all three. With u = 0 the first step is the
  first step of Inflated with vertical bulbs.
- **Beside each page the other two sideways numbers are a pair, multiplied by twice the page's number**: h + i·u by
  x + i·y beside the flat page, y + i·u by x + i·h beside the upright page, y + i·h by x + i·u beside the hidden
  page. On paper the three cannot hold with one fixed sign on each of h·u, y·u and y·h, so the shares change the
  sign of y·u between the flat page and the hidden page.
- **What the pictures show (Basilica, close up).** The bulb beside the middle body and the bulb standing on it each
  carry two bulbs in their own plane, two square to it and one at the tip. The whole pictures of the Basilica, San
  Marco, the Rabbit, Twisted and the Mandelbrot picture (from an angle and along the x axis) show the bodies of
  Inflated with vertical bulbs, with more small bulbs on them.
- **Tried first: the square of u sent back along −x and nothing else changed.** The same bulbs appear, and with
  them a row of bulbs drawn out into slits on the middle body between the pages. On paper: beside the hidden page
  that rule multiplies y and h by different amounts along the two diagonals, and a bulb pulled back through it is
  long one way.
- **What is wrong.** A small dent beside each of the new bulbs. Everything that is wrong with Inflated with
  vertical bulbs off the x axis is unchanged: the row of balls above the Rabbit's middle body, Twisted's column,
  plain balloons on the bulbs of the Mandelbrot picture that lie off the x axis.
- **Tried with it, not in the tool: the square taken about the line through 0 and the point c's rule leaves alone**
  (the point where the Rabbit's three bodies meet; the line is worked out from c with one square root). Rabbit and
  Twisted are then separate round bodies laid out as the flat sets, with no row of balls and no column, and the
  Rabbit's middle body carries one small bulb on top; its other two bodies carry none. The Mandelbrot picture is
  spoiled: the heart is a tall cone with a crease. The line is read from the flat part of c only, and it jumps
  across the x axis beyond 0.25.
- **Tried after that, not in the tool: the same line taken in the plane that holds the x axis and c**, so that a
  flat c and an upright c are treated alike. Rabbit and Twisted are as in the entry above, and the upright Rabbit
  is the flat Rabbit standing up, with no stray balls. The Mandelbrot picture is spoiled in another way: the
  bulbs off the x axis are spun into rings round a rippled heart. On paper: the turn lays the part of the picture
  that matters along the x axis, and close to the x axis every rule of this family is the spun square. A third
  try, the line of the flat part of c with no jump of half a turn, gives a creased ball in place of the creased
  cone.
- **What the two tries say.** Pages that follow c's own line put the bodies of the Julia pictures off the x axis
  right. A line read from c cannot be carried into the Mandelbrot picture, where c has a height: both ways of
  reading it fail there.
- **Drawn as Inflated with vertical bulbs is.**

**Inflated with standing bodies** is Inflated with vertical bulbs with one change, added on 28 December. It was
built to keep what is good in the standing Rabbit of Inflated on two pages and to be the same for y and for h. One
formula for both pictures; only the start differs. No test, no fold, no table, nothing looked up.

- **What is good in the standing Rabbit of Inflated on two pages.** Its middle body carries two large bodies square
  to the Rabbit's own plane. They are a second pair of the Rabbit's ears: every body is pulled back four ways and
  not two, a quarter turn apart about the x axis, two through the page the set lies on and two through the other
  page. The Basilica's four bulbs round its middle body are the same thing. Worked out for the standing Rabbit:
  the two bodies sit 0.735 from the x axis along y and 0.126 under the flat page; the picture has them there by
  eye.
- **Why the Rabbit lying flat is a lump there.** Inflated on two pages keeps a height in sight by turning y into h,
  and a turn has a hand: what it does beside the upright page it does the other way round beside the flat page.
  Tried on 28 December, three ways of making that turn alike for y and h (the same sign on both pages; the hand
  set by the nearer page, smoothly; the same, sharply): all three draw a lump for the Rabbit lying and standing.
- **Where those bodies are in Inflated with vertical bulbs and on three pages.** Those two rules have no hand,
  and they hold the same bodies. Over a place on the y axis they turn a height into the hidden number, all of it,
  so the bodies sit where the hidden number is not 0, and the picture, which starts with the hidden number at 0,
  cuts a bead off the side of each. The stray beads above and below the Rabbit's middle body are those cuts.
  Tested: with the hidden number started at y·h ÷ r, the bead above the middle body grows into a body about a
  third as wide as the middle body, on the Rabbit lying and on the Rabbit standing, under both rules.
- **The change.** Beside the flat page the height h and the hidden number u are a pair. Inflated with vertical
  bulbs multiplies the pair by twice x + i·y. Here it is multiplied by twice another number of the same length,
  p + i·q, where p = x − y² ÷ r, q = 2·x·y ÷ r and r is how far the five numbers are from 0. On the x axis
  p + i·q is x + i·y. On the y axis it is −|y| with no second part, so a height there stays a height and the
  standing bodies come into the picture with the hidden number started at 0. p + i·q is never 0 away from 0, so
  no direction on the page fails to inflate. Beside the upright page the same, with h for y.
- **The square.** With the shares sy, sh and w of Inflated with vertical bulbs: x ← x² − y² − h² + w,
  y ← 2·(sy·x·y + sh·(pu·y − qu·u)), h ← 2·(sh·x·h + sy·(pf·h − qf·u)),
  u ← 2·(sy·(pf·u + qf·h) + sh·(pu·u + qu·y)), b ← 2·√(x² + y² + h² − w)·b + w + u² + b², all five times f,
  and c is added. pf and qf belong to the flat page, pu and qu to the upright page.
- **It is the flat square on both pages**, and it is the same rule with y and h changed round.
- **What the pictures show.** The Rabbit lying and the Rabbit standing are the same solid, turned. Each has
  separate round bodies and one body about a third as wide as the middle body above it and one below (beside it,
  for the standing Rabbit), each with a small bulb at its tip. The Basilica is as in Inflated with vertical bulbs.
  The Mandelbrot picture has a round heart with four creases half way between the pages, the ball round −1, and
  the bulb on top of the heart four times.
- **What is wrong.** The standing bodies do not touch the middle body in the picture, and they lean to one side
  of it. Twisted is a lump with a column. Bulbs carry bulbs in one plane only, as in Inflated with
  vertical bulbs: there is no page for the hidden number.
- **Tried with it.** Without making p + i·q as long as x + i·y: flatter bodies and long thin standing bodies. With
  p = x + y² ÷ r: larger standing bodies, leaning the other way, and a Mandelbrot heart that is a diamond with
  speckle between the pages.
- **Drawn as Inflated with vertical bulbs is.**

**Inflated in each bulb's own frame** is z·z + c on five numbers, added on 29 December: x, y, a height pair (h, u)
and one hidden number b. It stands in the list twice since 30 December: **step 1** is the entry as it was added
(away from the middle body the plain square of two complex numbers, one start line for every body; its program
word for word, three pictures 0 pixels apart from the tool as it was then), **step 2** is the entry with round
Julia bodies off the x axis, which is what these notes describe. One formula for both pictures; only the start differs. Inside the flat heart's column it is
Inflated with vertical bulbs, unchanged. Outside it, bulbs off the x axis carry what bulbs on the x axis carry: a row
of bulbs over the top, along the bulb's own upright page. It replaces Inflated with a turned height, which the user
found hard to read (stray dust everywhere, no bulbs on the surfaces). Changed later on 29 December: the bodies of
the Julia pictures off the x axis had ridges, like a tent, and are round now; the Mandelbrot picture is the same,
place for place. Pictures: `docs/img/own-frame-mandelbrot.jpg`, `docs/img/own-frame-julia.jpg`,
`docs/img/own-frame-cuts.png`, `docs/img/own-frame-ridge.jpg` (before and after).

- **Why a bulb off the x axis has no standing bulbs in the Inflated rules, measured.** Inflated with vertical bulbs
  is the square of two complex numbers, x + i·y and h + i·u, with its cross terms weighted by shares and its length
  set. The square of two complex numbers is two flat runs side by side, z·z + c for c + i·(height) and for
  c − i·(height). A bulb standing on a bulb is a pair of flat bulbs, one on each side of the big bulb's own line,
  met by the two runs at once. On the x axis the two runs are mirror images whatever the height. Off the x axis they
  are mirror images in the bulb's own line only when c's height is added along that bulb's own direction. Cut along
  its own line, the bulb of period 3 off the x axis is an egg with no standing bulbs in Inflated with vertical bulbs,
  and a disc with bulbs of period 9 above and below once the height is added along its own direction.
- **How exact the direction has to be, measured.** With the direction given by hand and then turned by 2 degrees,
  one standing bulb a side is left, smaller. At 5 degrees there are none.
- **The rule outside the heart's column.** A = x + i·y, B = h + i·u, P a frame (a complex number, 1 at the start).
  At the middle body (the body that holds 0): turn A and B by P's direction, do the Inflated-with-vertical-bulbs
  step, turn back twice, and set P to 1. Everywhere else the point is taken as K + d, where K is the run of 0 under
  this same rule with the same c, carried along with the point, and d is the point's offset from it:
  (K + d)² = K² + 2·K·d + d². K² and 2·K·d are plain products of two complex numbers. Only d² is rounded: it is the
  Inflated-with-vertical-bulbs step on d, in the frame of the body the point is in (the middle body's last frame,
  squared, turned back by the turn made since). Then all five numbers are made as long as the square of the old
  length, as far as the same would stretch K itself. P ← 2·A·P. Then add c: its flat part to A, its height along D
  to B. A weight w between 0 and 1 mixes the two steps; it is near 1 where |A| is less than the size of the point
  that z·z + c leaves alone. Until the 29 December change the step everywhere else was the plain square,
  A ← A² − B², B ← 2·A·B.
- **Why the two kinds of step.** The plain square carries a pair of points from one body to the next without
  bending anything, so a body away from the middle one is the middle body's shape carried back. The only step that
  folds is the one at the middle body, and there the fold has to be round: that is the Inflated step. P is the turn
  the plain steps have made since the middle body, so the Inflated step rounds about the middle body's own line
  without the line being looked up.
- **Why the Julia bodies had ridges, measured.** The square of two complex numbers is two flat runs side by side,
  and a point stays only while both stay. Across a body that gives a diamond: the height and the sideways distance
  add up, where a ball needs their squares to add up. Every rounded step turns the diamond a little further into a
  circle, and the entry had one rounded step in each loop of c's cycle. The measure: cut across the middle body at
  45 degrees between its two pages, and take how far the edge is from the diamond (0%) toward the circle (100%).
  Before: Basilica 64% at the centre and 86% a fifth of the way along the body's line, Rabbit 45% and 76%, period 4
  44% and 58%. With every step rounded about 0, as in the Inflated rules: 77% to 107%, and the standing bulbs of the
  Mandelbrot picture go. Now: Basilica 83% and 106%, Rabbit 73% and 100%, period 4 72% and 88%.
- **Why the offset is rounded and not the point.** A body away from the middle one does not sit at 0. Rounding the
  whole point there rounds about 0, which is the wrong place, and that is what took the standing bulbs away before.
  Rounding the offset from the body's centre rounds about the body itself. The centre has to come out of the run:
  it is the run of 0, which visits the centre of every body of c's cycle in turn.
- **Why the Mandelbrot picture did not change.** In the Mandelbrot picture the point is the run of 0. Its offset d
  is 0 at every step, d² is 0 and the stretch is that of K itself, so every step away from the middle body is the
  plain square, as before. Checked: four cuts (along the own lines of the bulbs 1/3, 1/4 and 2/5, and the upright
  cut at x = −0.1226) are the same in all 48,400 places each, and the three whole views drawn by the tool differ in
  129 to 271 of 684,000 picture points.
- **Each body's own line at the start (Julia picture).** A body away from the middle one has a line of its own: the
  middle body's line, carried back to it. A start height laid along the middle body's line is askew there (by 59
  degrees for the Rabbit's next body) and gives a leaning, pointed body. So the start is first run flat, z·z + c,
  for up to 12 steps or until it comes to the middle body, and the start height and P are turned back by the turn
  those steps make. A start that never comes to the middle body keeps the middle body's line. Cut across its own
  line, the Rabbit's next body was a leaning bean and is a circle now.
- **What is read from c**, with its flat part: the point that z·z + c leaves alone. Whether it pulls says whether c
  is in the heart. Its size says how big the middle body is. D, the direction of c's height, is the direction in
  which a bulb sticks out of the heart there: with m twice that point, D is the direction of m·(1 − m). At the
  centres of the bulbs D is off by 0.0 degrees (period 2), 1.1 (1/3), 2.3 (1/4), 0.3 (2/5), 0.4 (2/7), 1.7 (3/7),
  3.2 (1/5), 4.0 (1/6) and 4.6 (1/7): it worsens toward the cusp. In the Julia picture the start height is laid
  along that point's direction and P starts as that direction's mirror image.
- **It is the flat square on the flat page**, and for c on the x axis on the upright page too.
- **What the pictures show, at 80 rounds.** Mandelbrot: the heart is the heart of Inflated with vertical bulbs. The
  bulb of period 3 off the x axis is a round ball with its tip bulb, bulbs round its waist and a row of bulbs over its
  top. The bulbs 1/4 and 2/5 are the same. No stray dust in the whole view. In cuts along their own lines the bulbs
  1/5 and 1/6 are clean discs with a tip bulb and no standing bulbs. At 24 rounds the bulbs are frayed. Julia:
  Basilica is a round middle body with bulbs all round and lemon-shaped side bodies with bulbs. Rabbit and period 4
  are separate round bodies with small bulbs and no stray beads: the middle body is a dome, the other bodies are
  drops, round across. Period 4's thin blades are gone. Twisted is separate bodies, still with twisted ridges. At 24
  rounds period 4 is shredded: judge the Julia pictures at 80 too. For c in the heart, and for the upright Rabbit,
  the Julia pictures are those of Inflated with vertical bulbs.
- **Faults.** (1) It still reads from the flat part of c, and the reading jumps at the heart's edge: a bulb's ball is
  cut flat where it reaches the heart's column. (2) Bulbs near the cusp get no standing bulbs: D is too far off
  there, and the middle body is no longer told from its neighbours by size. (3) What is left of the ridges: a thin
  seam over the top of each body, along its own line, where the upright page holds the flat body's own outline (the
  Basilica of Inflated with vertical bulbs has the same seam); a point where bodies meet; and Twisted. (4) The Julia
  start is run flat first, so the start reads the flat part of the point, as c's height reads the flat part of c.
  Bodies more than 12 steps from the middle one keep the middle body's line. (5) A bulb on a bulb off the x axis
  gets the big bulb's direction, not its own. (6) The upright Rabbit is not the lying Rabbit turned.
- **A paper explanation that was wrong.** The ridge was put down to the Rabbit's middle body being S-shaped, so that
  what is drawn is the body met with its own mirror image. Measured: the body is its own mirror image in its
  straight line to within 3% (the mirror image of the ring at 0.90 of the way out lies between 0.890 and 0.910),
  and a start line bent with the body changed nothing.
- **Tried on the way and dropped.** Paying c's height once a loop, on arrival at the middle body, at the size the run
  has stretched: the upright page stops being exact and the bulbs grow into towers. Learning D on the run's first
  arrival back at the middle body: right to a degree at a bulb's centre, no gain in the cuts. Learning D at every
  arrival: it wanders by up to 28 degrees from loop to loop and the standing bulbs go. Telling the middle step by
  "nearer 0 than the step before and the flat step after": the bulb 2/5 loses its standing bulbs. Telling it by a
  fixed size: the heart tears beside every bulb off the x axis and the ball for c = 0 gets a lid; that is why the
  heart's column is left to Inflated with vertical bulbs.
- **Tried for the ridges and dropped.** The centre started again from c at every step at the middle body, and the
  length set without regard to the centre: the Julia bodies are as round, and a bulb of the Mandelbrot picture meets
  the heart in a round neck instead of a flat cut, but the standing bulbs on 1/4 and 2/5 are smaller and the small
  bulbs toward the cusp are ragged in close views. The shares without the length set: Rabbit 57% and 84%. The length
  taken from the plain square: 52% and 79%; it is the set length that rounds. The offset taken from a flat centre
  with the frame of the height pair: 65% to 67%, and smaller standing bulbs. One number that sends the cross term of
  the two pairs to the hidden number at the middle step: a rounder Rabbit, and the Basilica's bulbs smeared into
  arcs. The offset's whole height square sent to the hidden number: 93% to 97%, and no standing bulbs in the
  Mandelbrot picture. The own line worked out for every start, also for starts that never come to the middle body:
  stray dust far from the bodies. A sharper test for the middle step ("both flat runs near 0"): it brings back
  bodies that stand where two bodies meet, which the soft test destroys; not built in.
- **A fault on one graphics chip, not found on two others.** The user's chip drew the Mandelbrot picture of this
  entry as a plain grey ball of radius 2.5 (everything inside the ball that rays are walked in), and the Julia
  picture with the colours of no cycle found. Both pictures that fail follow the path of 0; the Julia picture, whose
  paths do not start at 0, had the right shape. Two renderers that draw on the processor (SwiftShader and Mesa) draw
  both pictures as they should be, and the rule run in 32-bit numbers on 4,000 places gives no broken number. So the
  cause is not known. Changed on 29 December all the same, as the likeliest two causes: the one power in the rule,
  taken of exactly 0 on the first step of a path that starts at 0, is now three multiplications (also in Inflated
  with a turned height); and a path whose numbers break is now read as "has left" from the number's own bits, on
  every chip (before, a chip was free to read it as "stays"). Not confirmed on the user's chip.
  1 January 2027: `tools/chip-check` finds this entry among the six whose shader text breaks when a compiler
  rearranges its divisions (see "A division on a graphics chip" under the renderer), with the same picture as
  here: every path that starts at 0 broken, the Julia shape right. That is very likely the cause, and `dv` is the
  repair. Not seen on the user's chip since.

**Inflated with a turned height** (discarded on 29 December: the user found its surfaces hard to read for stray dust
and saw no bulbs on them; Inflated in each bulb's own frame replaces it) is z·z + c on five numbers, added on 28 December: x, y, a height pair (h, u) and
one hidden number b. One formula for both pictures; only the start differs. It is the first round-body rule here
whose Mandelbrot bulb off the x axis carries a bulb standing on it as large as the bulb lying beside it. It reads one
line from c, and that reading is its open fault. Pictures: `docs/img/turned-height-mandelbrot.jpg`,
`docs/img/turned-height-julia.jpg`, `docs/img/turned-height-cuts.png`.

- **Why the bulbs on the x axis are good, worked out and then tested.** Two things fold a height back into the
  flat page. The rounding of the Inflated rules does it along the line from 0 through the point: to second order in
  the height, Inflated's step is the flat square with the height's square taken off along that line. The page rules
  add a fold along the x axis near 0. A body carries standing bulbs when a height above its own line folds back
  along its own line. For a body on the x axis the line from 0 through it, the x axis and its own line are one
  line. Off the x axis they are three lines.
- **What was missing off the x axis, measured.** Going up from the centre of the Mandelbrot bulb of period 3, a
  rule that folds along the bulb's own line near 0 but rounds every step: the number that says whether the cycle
  holds turns as it does in the square of two complex numbers (0.105 at a quarter turn against 0.106, height 0.01).
  The hidden number's own rate grows faster: 0.780 against 0.588 at height 0.08. The cycle breaks through the
  hidden number before the turning number reaches 1, so the rim carries no bulbs. The hidden number is fed at the
  bodies away from the middle one, where the rounding measures "sideways" from a line through 0 that is not the
  body's own line.
- **The rule.** A = x + i·y, B = h + i·u. T is a turn (a number of length 1) and F the direction of T·B. s is the
  part of A along F, t the part across it. Away from the middle body: A ← A² − (T·B)², B ← 2·A·B, the plain square
  of two complex numbers with the height pair turned. At the middle body the step is rounded: with
  w = t²·|B|² ÷ (t² + |B|²), A ← A² − F²·(|B|² − w), b ← 2·√(|A|² + |B|² − w)·b + w + b², all five made as long as
  the square of the old length, and B is laid along the middle body's line before it is multiplied. A weight g
  between 0 and 1 mixes the two; then c is added.
- **What is read from c.** The point that z·z + c leaves alone, worked out from the flat part of c. Inside the heart
  it pulls: the middle body's line is the x axis, T is 1, and g is the height's share |B|² ÷ (s² + |B|²). Outside the
  heart the line is that point's direction, T is that direction for the Julia picture and one and a half times its
  angle plus a quarter turn for the Mandelbrot picture (the direction in which a bulb sticks out of the heart), and
  g is also near 1 wherever the point is closer to 0 than that point is.
- **It is the flat square on the flat page.** For c on the x axis it is also the flat square on the upright page.
- **What the pictures show, at 80 rounds.** Mandelbrot: the bulb of period 3 off the x axis is a round ball with
  its tip bulb, a bulb lying beside it and a bulb of the same size standing on it. Seen along the x axis the bulb of
  period 3 shows four times round the heart, two lying and two standing. The ball round −1 is as before. Upright
  cut along the bulb's own line, coloured by period: a round disc of period 3, period 6 at its tip, period 9 on its
  rim at a third and two thirds of the way round (182 of 48,400 places; under 20 when every step is rounded). Julia:
  Rabbit, Twisted, a set of period 4 and the Basilica are separate bodies with small bulbs on top.
- **What is wrong.** The line is read from the flat part of c, so the Rabbit standing is not the Rabbit lying,
  turned: its middle body is a spindle. The reading jumps at the heart's edge: a flat apron lies between the heart
  and each bulb. It holds for the heart and the bulbs on the heart only. The heart is a pillow with creases. There
  is a rough patch on top of the bulb off the x axis. At 24 rounds the Mandelbrot picture is striped; the tool
  raises the rounds to 80 when this entry is picked.
- **Tried with it, 28 December.** The line carried by the run itself, as the mirror of the direction the run has
  stretched since it last closed its loop: a round disc along the bulb, wedges of other periods across it, no bulbs
  on the rim. The same with the loop's closing read from that stretch: the cut frays near the rim, where the test
  for closing fails. The turn worked out for every place by a first pass of c's own flat run: the Mandelbrot
  picture is shredded into plates, since that pass is wild outside the flat set. Every step rounded: no period 9.
  Rounding by the height's share of the whole length: period 9 stays, the body is a lemon across. Rounding the
  whole heart by size: clean heart, and litter where the bulbs standing on the heart should be.
- **Drawn as Inflated with vertical bulbs is.**

**Inflated with a quarter-turned copy** is Inflated with vertical bulbs run twice for every place of the Julia
picture: its nodes as they are, and before the iterations a node "Run twice" and two groups (28 and 15 nodes of ×,
+, −, ÷, √, less than and pick). It is two solids put together, not one solid from one run.

- **The two runs.** First run: z starts at the place. Second run: z starts at the place turned a quarter turn about
  a line in the flat page, the line through 0 and the point where the bodies of the flat Julia set of c meet. That
  point is the one z·z + c sends to itself, (1 − √(1 − 4·c)) ÷ 2. c is the same in both runs. The place is in the
  solid where either run stays: the solid of the first run, and the same solid turned a quarter turn about the line.
- **Rabbit: the two bodies at each end of the middle body stand above and below it as well as beside it.** The
  flat Rabbit and an upright Rabbit share the middle body; each has its own smaller bodies.
- **For a c on the x axis below 0.25 the pictures are those of Inflated with vertical bulbs.** The line is the x
  axis, and the square is the same for a point and for the point turned a quarter turn about the x axis, so the
  second run stays where the first does. Basilica, San Marco and the ball for c = 0 look as they did.
- **The Mandelbrot picture is the one of Inflated with vertical bulbs.** z starts at 0, and 0 turned is 0: both runs
  are the same and the second is not done. A ball of the Mandelbrot picture off the x axis has no bulbs above it.
- **Why two runs.** A place on the line belongs to the flat picture and to the upright one. For a c off the x axis
  the flat picture moves it sideways in the page at the next step, by the sideways part of c, and the upright
  picture moves it up by as much. One run gives a place one next place. (For c on the x axis c has no sideways
  part, and one run does both: that is Inflated with vertical bulbs.) Tried with one run, in pictures: the
  sideways part of c shared between y and h by the shares of the point (two sheets with no thickness), and the
  upright bodies carried by the hidden numbers (they leave after a few dozen steps).
- **Tried and taken out: a place kept only where both runs stay.** That leaves what the two solids share: of the
  Rabbit the middle body and a few thin slivers.
- **What is wrong.** The two solids do not fit where they cross: the middle body shows a seam. The row of separate
  balls above the middle body of a c off the x axis (see Inflated with vertical bulbs) is there twice, above it and
  beside it. Only the first bodies stand upright: the bodies of a body do not stand upright about that body's own
  line (the turn was also tried at the second and third step: nothing to see). The turn could as well be the other
  way round. Twisted is two crossing solids with little order.
- **Drawn as Inflated with vertical bulbs is**; the Julia picture takes twice as long.

**Height pushes back along x** is z·z + c on three numbers: one formula for both pictures, with only the start
different. 13 nodes an iteration, of ×, +, − and √. No test, no fold, no table, no hidden number.

- **The square of a point (x, y, h).** a = |x + i·y|. Then x + i·y ← (x + i·y)² − h² and h ← 2·a·h, and c is
  added. The flat part is the quaternion's, the height the Mandelbulb's.
- **Beside the page a height grows exactly as much as the page does**, 2·a times, at every place of the page: the
  number N of "What decides between a lump and separate bodies" (below) is 1 for every c of the flat page.
- **The top goes onto the page.** Straight above 0, (0, 0, h) goes to c − h²: where the flat formula sends the
  point h beside 0 on the y axis.
- **What the pictures show.** Basilica: separate bodies; the middle body carries a standing bulb with a ring on
  top, and the same below. Rabbit: separate bodies, laid out from above as the flat Rabbit.
- **What is wrong.** The bodies are spindles with pointed tops, not balls: the square makes a point
  √(r⁴ + 4·h²·y²) long where the flat square makes it r². With the length set to r² the Basilica's bodies are
  rounder and the Rabbit's run together into one cone with a bulb on top. Off the x axis the standing bulbs are
  beads 0.6 to 0.9 above and below the middle body: the top of every body is pushed along −x, whichever way the
  body lies. Twisted is one smooth banded blob: for a c near the rim of the heart the push − h² works as a c moved
  into the heart, and on paper the rule sends a place off the page to itself (a = ½, 0.267 high; not checked by a
  run). The upright Rabbit (c with y and z swapped) is empty. The Mandelbrot picture has the flat outline from
  above and is a thin lens from the side.
- **Drawn by walking, three neighbours**, in both pictures.

**Height with a direction of its own** is z·z + c on four numbers: one formula for both pictures, with only the
start different. 22 nodes an iteration, of ×, + and −. No test, no fold, no table.

- **The square.** A = x + i·y is the flat part. The height h and one hidden number w (0 at the start in both
  pictures) are a second pair, B = h + i·w: a height that points some way. A ← A² − B², B ← 2·(x − i·y)·B, and c
  is added to x, y and h. In plain numbers: (x² − y² − h² + w², 2·(x·y − h·w), 2·(x·h + y·w), 2·(x·w − y·h)).
- **It is the square of two complex numbers with one sign changed**: there B is multiplied by x + i·y, here by
  x − i·y. Either way B grows 2·a times (N is 1 for every c of the page), and both pages carry the flat square
  (y = w = 0 gives (x + i·h)², standing up). What changes is the way B turns as it is carried along, and A² − B²
  pushes the top of a body along the square of the way B points: along the next body's own line when B points
  along this body's. On paper, for a c at the middle of a bulb: a B that starts straight above c and is turned by
  x − i·y points along the middle body's own line (the line that runs from 0 to the point where the bodies meet)
  when it arrives over the middle body; turned by x + i·y it points along the mirror image of that line. The two
  agree only when the line is the x axis. The pictures do not show this yet.
- **What the pictures show.** Twisted is separate bodies with dust between them: under every other rule here it
  is one lump. The Rabbit is separate bodies laid out as the flat Rabbit; the upright Rabbit is the flat Rabbit
  standing up. The Basilica has bulbs at the tips of its bodies.
- **What is wrong.** The bodies are diamonds with flat faces, not balls: the square makes a point longer than r²
  unless A and B point the same way. With the length set to r² the Basilica's middle body is a saucer and the
  Rabbit and Twisted are lumps. In the Julia picture only the body round c gets a B along its own line; on paper
  the Rabbit's three bodies need B to start at 0°, 81° and 121°, and a picture shows one start. The Mandelbrot
  picture has the flat outline from above; seen along the x axis it is a diamond of rings.
- **Drawn by walking, three neighbours**, in both pictures.

**Round height with a direction** is z·z + c on four numbers: one formula for both pictures, with only the start
different. 33 nodes an iteration, of ×, +, −, ÷ and √. No test, no fold, no table.

- **The square.** A = x + i·y is the flat pair, B = h + i·w the height pair (w is a hidden number, 0 at the start
  in both pictures). B ← 2·A·B, as in the square of two complex numbers. A ← a point |A|² − |B|² long that points
  along A² + B². c is added to x, y and h.
- **It is the square of two complex numbers made round.** That square makes A² − B², which is longer than
  |A|² − |B|² unless A and B point the same way: the extra length is the diamonds. Here the four numbers end
  exactly r² from 0 for every point, because (|A|² − |B|²)² + 4·|A|²·|B|² = (|A|² + |B|²)². Where A and B point
  the same way the two rules agree, and straight above 0 both send B to −B². Both pages carry the flat square and
  N is 1 for every c of the flat page.
- **What the pictures show.** Rabbit: separate round bodies laid out as the flat Rabbit, small bulbs standing on
  them. Twisted: separate bodies, a bulb standing on the middle one. Basilica: round bodies with standing bulbs
  at top and bottom and a dotted surface.
- **The group "The height pair joins in the direction" can be switched off**: the new A then points along A²
  alone. The Rabbit then has large bodies standing above and below its middle body and the Basilica tall standing
  bulbs; Twisted is a lump with rings. Measured at eight places in each of the period 2 and period 3 bulbs of the
  Mandelbrot picture: going up from the page, the number that says whether c's cycle holds turns 0.56 to 1.01
  times as much as it turns going along the page, for a c on the x axis and off it alike. With the group on it is
  0 to 1.07, by where c lies. For Inflated with vertical bulbs it is 0.99 for a c on the x axis and no turn at all
  for a c off it, which is its picture: standing bulbs over the x axis, plain balls elsewhere.
- **What is wrong.** The upright Rabbit is a lump: the rule changes when y and h change places. The Mandelbrot
  picture is noisy. Its upright cut is exact; the cut across the period 2 bulb is a six-sided barrel, the cut
  across the period 3 bulb a bell. With the group off it is a barrel with a creased fin along the upright page.
- **Drawn by walking, three neighbours**, in both pictures.

**Round on both pages** is the round square above read two ways and mixed: one formula for both pictures, with
only the start different. 84 nodes an iteration, of ×, +, −, ÷ and √. No test, no fold, no table.

- **The square.** The flat reading takes x + i·y as the page pair and h + i·w as the height pair. The upright
  reading takes x + i·h as the page pair and y + i·w as the height pair. Each is the round square. The new point
  is the share of y times the flat reading plus the share of h times the upright reading (the shares of Inflated
  with vertical bulbs: y² ÷ (y² + h²) and what is left), set to r² long. The hidden number is 2·(x·w + y·h) in
  both readings.
- **Swapping y and h leaves the rule as it is.** Under Inflated on two pages a height beside the flat page grows
  cos θ + sin² θ times as fast as the page and beside the upright page cos θ − sin² θ times: with three numbers
  one page gets the plus and the other the minus, and that is the lopsided detail. Here it is 1 beside both pages
  (N = 1 on both). The picture for the upright Rabbit is the picture for the flat Rabbit turned a quarter turn:
  six flat cuts of the two agree.
- **Next to the x axis it is Inflated with vertical bulbs without the second hidden number**: y ← 2·(x·y −
  sh·h·w), h ← 2·(x·h − sy·y·w), w ← 2·(x·w + y·h). There the second hidden number takes up the length that is
  missing. Here no length is missing.
- **What the pictures show.** Basilica: the same seen from the side and from above, bulbs all over every body and
  bulbs on those. Rabbit: separate bodies, one body standing above the middle body and one below, bulbs on each.
  Twisted: separate bodies, with a thin column up and down through the middle one. (An earlier note here called
  Twisted a lump. That came from a small picture: six exact flat cuts and a picture at twice the sharpness show
  the bodies apart.)
- **The surfaces look hairy at the usual sharpness, and that is not a fault of the rule.** Close up, with 1.5
  million points, the hair is small round bulbs standing in rows and in trees, most on the diagonals between the
  two pages. It is detail drawn too coarsely: raise "Sharpness" to see it.
- **What is wrong: in the Mandelbrot picture bulbs stand on the two pages only.** The picture is exact on both
  pages and a rounded square seen along the x axis. Off the pages it is speckled. A rough surface is no fault in
  itself; the fault is what the speckle stands in for. Followed out of the period 2 bulb along lines 15, 30 and
  45 degrees from the flat page, c's point does not land in a smaller bulb: it goes round a closed loop for
  ever, neither settling nor leaving, through a layer about 0.01 to 0.02 thick, and beyond that it leaves. The
  layer is the speckle, and it sits where bulbs would stand.
- **Where the layer comes from.** The same lines were followed for six other rules. Round height with a direction
  has the layer too. With its group "The height pair joins in the direction" off there is none on those three
  lines: the point leaves at once, and at 45 degrees it first lands in a bulb of period 4. A map of the whole cut,
  drawn later, shows that rule has the layer too, near the upright page, and so has a mix of its two readings by
  shares. The square of two complex numbers has none wherever it was looked at: on every line the point lands in
  bulbs of period 8 and then 16. So the layer does not come from one part of a rule. The one rule without it is
  the one that is two flat rules side by side. That mix by shares also keeps Rabbit's and Twisted's bodies apart,
  so in Round on both pages it is the mix that keeps them apart. Leaving out "set to r² long" changes the pictures
  little.
- **Drawn by walking, three neighbours**, in both pictures.

**Square with a quarter turn** is z·z + c on four numbers: one formula for both pictures, with only the start
different. 26 nodes an iteration, of ×, + and −. No test, no fold, no table, no division. Added 28 December.

- **The square.** x + i·y is the flat pair and h + i·w the height pair, w a hidden number that starts at 0. The
  new flat pair is flat² − height². The new height pair is twice the flat pair times the height pair, turned a
  quarter turn (times i). The square of two complex numbers has the same flat pair and no turn.
- **The same rule said with two flat points.** Take p = flat + i·height and q = flat − i·height. Each is squared.
  Then the two are half swapped: p becomes ((1 + i)·p² + (1 − i)·q²) ÷ 2 and q the same with p² and q² changing
  places. Doing the half swap twice is a whole swap. With no swap the rule is two separate squares, which is the
  square of two complex numbers. The flat page is p = q.
- **Why it was tried** (worked out on paper). The square of two complex numbers can be differentiated as a rule
  on two complex numbers, and that is where its exact cuts and full bulbs come from. It is also two separate
  squares, and that is where its bars and roofs come from. This rule keeps the first and drops the second. Seen
  as what a square does to the direction of a point (height pair ÷ flat pair), the square of two complex numbers
  sends almost every direction towards one of two fixed directions. With the quarter turn the square stirs every
  direction, and no direction is left special.
- **The flat cut is the flat fractal**, in every Julia picture drawn.
- **Basilica** (cuts drawn with 200 rounds). The middle body carries four bulbs a quarter turn apart round the x
  axis: two on the flat page, two above and below, all one size. Bodies touch at points. The two side bodies
  carry middle-sized bodies above and below, leaning outwards.
- **Bodies have corners.** The Basilica's middle body cut across the x axis is a square standing on a corner. With
  c = 0 the solid is a double cone, eight-sided seen from the side.
- **Rabbit**: the bodies are apart. Above and below the middle body there are only small bulbs.
- **Period 4** (Twisted, and the centre of its bulb): in the cuts the bodies are apart. For the centre of the
  bulb, places between them take 100 to 300 rounds to leave: they linger near something of period 4 off the
  page. At the tool's 24 rounds both are drawn as a striped lump.
- **What the hidden direction holds.** With the height laid along the hidden number instead (the start is
  (x, y, 0, h)), the Basilica's middle body has a big body above and below it, copies of the side bodies turned
  up, and the side bodies have the small bulbs. For the Rabbit the big bodies above and below the middle body
  show with the height laid halfway between the two. Drawn for every hidden direction at once, both middle
  bodies carry big bodies above and below. So in four numbers every body looked at carries standing bodies, and
  a plain height shows them for some bodies only.
- **Why bodies differ** (on paper; the cuts above agree). One step turns the height pair a quarter turn against
  the flat pair. A body that is one step from the middle body is therefore cut along the hidden number, a body
  two steps away upside down, and so on. Round a cycle of period n the turns add up to n quarter turns: a body
  of period 4 comes back unturned, as under the square of two complex numbers. The same holds for any fixed
  turn: at every bulb the children are turned differently from the parent. Only no turn makes every body alike,
  and a rule on two complex numbers that can be differentiated and has no turn is two separate squares.
- **The Mandelbrot picture** is a striped barrel. In the cuts drawn every place settles or leaves: no speckle
  layer. Seen along y
  the main body is squarish, seen along x it is arrow-shaped. The period 2 bulb is a ragged long body. The period
  3 bulb is much taller than wide. The picture is not the same on the two sides of the x axis: the rule has a
  hand.
- **Why stripes** (on paper). In a rule that can be differentiated in c on two complex numbers, the places where
  a bulb of a given count is born form a surface in four numbers. A 3D picture cuts that surface in a curve, not
  in a point. So a bulb off the page is born along a curve and runs along it as a ridge. The bars of the square
  of two complex numbers are the same thing.
- **The switch "f = r² ÷ how far the new four numbers are from 0"**, off at first, sets the length to exactly its
  square. With c = 0 the solid is then an exact ball. The Basilica has a round middle body with the four bulbs a
  quarter turn apart and round side bodies with bodies standing on them. But for period 4 a body wraps round
  the middle body as a ring: a lump. The Rabbit is rough. With the switch on the rule can no longer be
  differentiated on two complex numbers, and a body can then surround another.
- **Drawn by walking, three neighbours**, in both pictures.

**What the square of two complex numbers already holds.** Tested on 27 December on the bulb of period 3 and the
bulb of period 2, with maps coloured by period. None of it is in the tool.

- **The test.** Cut the Mandelbrot picture upright through the centre of a bulb that is off the x axis, once along
  the bulb's own line and once across it, and colour every place by the period its point settles to. A bulb with
  standing bulbs shows a round disc with smaller discs of higher period on its rim, top and bottom included. It
  is quicker than a 3D picture and it cannot be misread.
- **No rule in the tool passes it.** Through the bulb of period 3 the square of two complex numbers gives a
  diamond along the own line and a disc across it. Both round rules give a bow tie or a trapezoid. Round on both
  pages gives a spade and a peanut. Inflated with vertical bulbs gives an egg with only the tip bulb.
- **Turn the height and the bulb is there.** In the square of two complex numbers, start c's height pair turned
  by the bulb's own angle (92.9 degrees for the bulb of period 3, read from how its cycle's number changes with
  c). The cut along the own line is then an exact disc with the bulbs of period 6, 9 and 12 standing on it: the
  flat bulb stood up. So this square already holds the standing bulbs of every bulb. The flat way of putting the
  height in reaches only those of the bulbs on the x axis, because only there is the own line the x axis.
- **The angle can be had without a table.** Run the flat rule for c first, with the rate at which each point
  moves when c moves, and add up rate ÷ point over the rounds. The sum points up the slope of c's cycle, straight
  out from the centre of whatever bulb c is in. Lay the height pair across that. Cuts through the bulbs of
  period 2 and 3 are then discs in both upright directions with bulbs standing on them, and the upright page is
  still the flat fractal standing up.
- **As a solid it does not work.** Level cuts show a thin plate standing in every valley where two bulbs touch,
  and the 3D pictures are dust and sheets in both the Mandelbrot and the Julia picture. A coarser first pass, of
  three or six rounds, is still sheets. Worked out on paper, not tested: the direction whirls round the centre of
  every bulb, which puts a column of dust over each small bulb and a thin spot on top of each ball, and it has a
  saddle where two bulbs touch, which makes the plates; a direction that does not whirl gives each bulb the roof
  shape that this square gives the bulbs on the x axis.

**What Inflated on three pages does not hold off the x axis.** Tested on 28 December on the Mandelbrot bulb of
period 3, with the upright cut of the section above. None of it is in the tool.

- **No standing bulbs in any direction of the hidden number.** The cut runs along the bulb's own line (x = −0.1226,
  y from 0.60 to 0.92, height from −0.16 to 0.16, 400 rounds, every place coloured by the period it settles to).
  c's height was laid along the hidden number at 0, 30, 60, 90, 120 and 150 degrees. All six cuts show one blob of
  period 3 with the bulb of period 6 at its tip and no disc of period 9 on its rim. The bulbs missing off the x
  axis are not waiting in the hidden number, so a different start for it cannot bring them.
- **Why.** In the Inflated rules a height comes back into the flat page along the x axis only. Beside the flat
  page the square of the height goes to the second hidden number; beside the upright page it goes back along x.
  The direction of the hidden number does not change where it lands.
- **The square of two complex numbers, same cut.** At 0 degrees it is a bar. At 90 degrees, the bulb's own
  direction, it is a round disc of period 3 with period 6 at its tip and two discs of period 9 on its rim. With
  its length set to exactly its square the disc at 90 degrees is the same, with speckle round it. In this square
  the direction of the height pair decides where the height lands in the page. Drawn as solids, with c's height
  laid along each bulb's own direction, both are striped lumps.
- **Pages hinged on each body's own line.** Inflated on three pages with its pages hinged on the x axis while c's
  fixed point holds (the heart) and on the line of c's fixed point once it does not. That is a switch, so it is a
  test and not a rule. Julia: the Rabbit lying and standing are separate round bodies, by eye the same solid
  turned. Mandelbrot: the heart is whole; the bulb of period 3 is a flat cushion with a cut where the switch
  falls. In the upright cut it is 0.196 along its line and 0.071 tall (0.36 times), against 0.166 tall with the
  hinge on the x axis, and it has the bulb of period 6 at its tip and no disc of period 9 on its rim.
- **Why a cushion.** One orbit was traced above the middle of that bulb. A height of 0.01 in c comes back to the
  middle body as 0.0525: 5.2 times. On the flat page one loop multiplies a step of c 2.0 times (worked out from
  the cycle). With the pages turned to the bulb's line the three steps of the loop all push the height the same
  way. On the flat page they push in three directions and partly cancel. The two numbers give 2.0 ÷ 5.2 = 0.38
  for how tall the bulb should be against its width; the cut measures 0.36.
- **What it says, worked out on paper and not tested.** The line a body's pages need is the x axis for the heart
  and the line of c's fixed point for the heart's bulbs. On the heart's edge the two differ everywhere but on the
  x axis, so no smooth formula of c gives both. The line has to come out of the run. For every bulb it is the
  turn the flat square makes along c's loop, leaving out the step in the middle body: no turn for the heart, the
  fixed point's line for the heart's bulbs.

**What decides between a lump and separate bodies.** Measured on eight pictures, and worth checking for a new rule
before it is drawn.

- **The number N.** Take a point a little off the flat page. One step multiplies its height by some number and
  the page beside it by 2·a. g is the first divided by the second. N is g (without its sign) multiplied over the
  points of c's cycle, 0 left out. A small body is a copy of a large one pulled back once round the cycle, and each
  time its height ÷ width is divided by N.
- **N below 1: small bodies are taller than wide, and the picture is ribbons, curtains or one lump. N above 1:
  flat bodies that stay apart. N = 1: every body in proportion.**
- **For Inflated on two pages** g = cos θ + sin² θ, θ the direction of the point seen from 0; with its turn the
  other way (t = −y·h ÷ r) g = cos θ − sin² θ, and the upright page has the other one of the two.

  | Rule | c | N | Picture |
  |---|---|---|---|
  | Two pages | Basilica | 1 | separate bodies |
  | Two pages | Rabbit | 0.28 | lump |
  | Two pages | upright Rabbit | 1.34 | separate bodies |
  | Two pages | Twisted | 0.0067 | lump |
  | Two pages, turn the other way | Rabbit | 1.34 | separate bodies |
  | Two pages, turn the other way | Twisted | 0.485 | lump |
  | Height pushes back along x | Rabbit | 1 | separate bodies |
  | The same with a hidden number (A² − \|B\|², 2·A·B) | upright Rabbit | 0.12 | curtains |

  This is why the upright Rabbit looks better than the flat one under two pages, and why Twisted is wrong either
  way round. One picture does not fit: a turn made alike for quarter turns about the x axis has N = 1.34 for the
  Rabbit and still draws a lump, so N = 1 is needed and is not enough.
- **The turn of two pages has a hand.** The rule is unchanged by y → −y and by h → −h, and it is not unchanged by
  swapping y and h: that gives the rule with the turn the other way. Details that differ on the two sides of a
  body come from the rule, not from the drawing.
- **Inflated on two pages is David Makin's 4D variation** with the fourth number set from the other three at every
  step (w = −y·h ÷ r), times k.
- **Squarry** has N = 1 round the flat page and round the upright page. Its Basilica, Rabbit and upright Rabbit
  are separate bodies; its Twisted is a lump and its Mandelbrot picture is curtains.

**One way to read every rule so far**, worked out on paper. Each is: the flat part becomes its square minus a push
that the height makes, and the height grows about as much as the page. They differ in the way the push points.

- Always along −x: Height pushes back along x; the quaternion (its height grows 2·x times, not 2·a).
- The way the point lies from 0: the Mandelbulb. Its square at power 2 is exactly the square of two complex
  numbers with B set to point the way A does.
- Carried along and turned with the flat part: the square of two complex numbers, and Inflated with vertical
  bulbs, which is built on it.
- Carried along and turned against the flat part: Height with a direction of its own.
- **What a body needs is the push along its own line.** For a body on the x axis all of the above give that; off
  the x axis none gives it to every body of a Julia picture. That fits what every picture so far shows.
- **Tested on one picture: what stands above the middle body is a squeezed copy of what lies along one line
  from c.** A rule with a push sends the places straight above 0 to a line that leaves c the way the push points.
  Height pushes back along x with its push turned by hand along the Rabbit's middle body's own line (a test, not
  a rule: the line is looked up): the stray beads above and below the middle body are gone, and the bodies are
  the diamonds of Version 1. The standing bulb on top is a thin point, not a round bulb: this rule lays the places
  round the top onto one line, which draws rings, where Inflated on two pages lays them out without squeezing.
- **A step with no fold that takes every place twice keeps bulbs on the waist** (Inflated): the two places that go
  to a place of the waist both lie on the waist, so nothing that grows from the waist can stand off it. Standing
  bulbs need a step that folds, as every rule above with a push does, or one that takes places more than twice.

**Inflated with heights turned round (mirrored, one fold)**, discarded, is Inflated with two changes. One formula
for both pictures; only the start differs.

- **The height lands on the other side of the flat page** (the mirror). For a c on the flat page that changes no
  Julia solid. In the Mandelbrot picture it does: straight above 0 the rule is h ← c's height − h·|h|, and a
  period 2 cap stands on top of the solid and under it.
- **A direction further than 24.5° off the flat page is turned round.** Inflated sends every direction off the page
  on towards straight up, so only the flat page comes back, and a body has bulbs round its waist only. Here a
  direction 45° up lands on the page itself, so a body has bodies 45° above and below it, and those have their own:
  bulbs on bulbs in every direction.
- **Why it is discarded.** The solids are not the fractals we are after (gourds with beaded lines from top to
  bottom); the rule has a fold at 24.5°, and nothing fixes that number (it is the one that puts the bulbs at 45°);
  its Mandelbrot solid is a drum.
- **Drawn by walking.**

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
  smaller at once, by as much as it was too slow (down to a sixty-fourth of the side), and it grows again when it is
  in time. Zoomed far in, every ray meets the solid and every point is more work; the small picture then gets smaller
  and the view still moves.
- **No single draw is long.** A graphics chip that is kept at one draw for seconds is taken for hung and is reset,
  and a browser that has lost a page's pictures a few times gives that page none until it is started anew: on a
  phone, the whole app. Before, the size of a draw came from the time between two frames, which says little about
  the chip: a strip was never less than eight whole rows, it doubled while frames were quick, and it kept its size
  when a heavier formula was picked. Now every draw is timed. After it one point is read back, which waits until the
  chip has finished, and the next draw gets as many points as would have taken 12 ms: whole rows, or a part of one
  row. The chip is never given a second draw while it is at the first.
- **A piece is never larger than one and a half pieces' worth at what a point of the small picture has just cost.**
  The small picture is drawn anew before every sharp one, so this follows the formula, its iterations and the view.
  It holds the first piece that meets the solid after a stretch of sky, and the first piece after a heavier formula.
  A shader that is new is drawn very small first, and that first time is not believed: a chip takes long over the
  first draw of a shader whatever its size.
- Measured in a window the shape of a phone, drawn on the processor. A cheap picture whose pieces had grown to the
  whole picture, then "Inflated with a turned height" at 80 iterations: before, the first sharp draw was the whole
  picture, 149,974 points in one draw of 7.9 s. Now the largest piece has 1,604 points and the longest draw is
  0.12 s, leaving out the first draw of each kind after the new shader (four of them, 1.2 to 1.6 s each, the same
  with 49 points as with 1,023: that is the shader being made ready, not the points, and it was inside the long
  draws before too). The pictures are the same point for point. On the processor the sharp picture takes about
  twice as long in small pieces (63 s for 30 s), because a processor spreads a large draw over its cores and a small
  one not; a graphics chip has no such difference. Not measured on a phone: there is none here.
- **When the chip takes a picture away**, the picture says so. It is drawn again by itself once, from pictures and
  pieces a quarter the size. If the chip gives up again within a minute nothing more is drawn, so that the browser
  does not come to hold pictures back, and a button "Draw again" stands on the picture.
- **When the page goes**, both pictures are given back to the chip at once, not when the browser gets round to it.
  On a screen that is pressed with a finger the shaders of the two pictures are made ready one after the other.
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
- A ray that runs out of steps (since 31 December): beside a surface the steps of a walk are short, and a ray that
  had used all of them was drawn as nothing, so parts of a solid behind a nearer part dropped out of the picture,
  most of all while a view is moved (the tool then allows 160 steps at most). Such a ray now walks on for as many
  steps again, each at least long enough to reach the far side of the bounds with the steps that are left. A ray
  that ends within its steps is walked exactly as before. Counted against a picture with 2000 steps a ray, in the
  worst view found: 16 614 pixels of surface missing before, 601 after.
- A division on a graphics chip (since 1 January 2027). A chip's compiler may rearrange arithmetic as if no number
  were ever too small or too large. Step 18 of the symmetrical entry has sin²(2φ) = 4 · (b² ÷ s) · (w² ÷ s) with
  s = b² + w² + 10⁻³⁰, two shares that are plain numbers between 0 and 1 at every place. Folded into one division
  it is 4 · b² · w² ÷ (s · s), and where s is under about 10⁻¹⁹ the product s · s is 0 in 32-bit numbers: 0 ÷ 0,
  not a number. A path with such a number counts as having left. So on such a chip the whole Mandelbrot picture
  was gone (its path starts at 0, where s is 10⁻³⁰) and the Basilica was a thin shell (its cycle passes through 0,
  and a path that settles on it comes within 10⁻¹⁰ of c's line after a few rounds), while the Rabbit and San Marco
  were whole. The processor, which draws the pictures taken here, does the arithmetic as it is written and never
  showed it. Every division a node writes is now `dv(a, b)` in the shader: a ÷ b + `uNZ`, where `uNZ` is a number
  the page hands to the shader and the compiler therefore does not know. A sum with an unknown number cannot be
  folded into the next division. `uNZ` is −0, the one number that changes nothing when it is added, so the text
  says the same as before and every picture drawn here is the same pixel for pixel (compared: each of the 50
  entries as the Basilica, the Rabbit and the Mandelbrot picture, 150 pictures). No node of any approach was
  changed. `docs/img/chip-fault.jpg`: step 18 with the two divisions written folded by hand, which draws here
  what such a chip draws (a striped shell of a Basilica, no Mandelbrot picture), above the pictures as written.
- `tools/chip-check/check.sh` is the check that found which entries had it. It takes the shader text the page
  makes of an entry's nodes, turns it into C++ in 32-bit numbers, compiles it strictly and with rearranging
  switched on (clang and gcc, with and without the assumption that no number is broken), and compares the fate of
  the paths of a grid of places: the Mandelbrot picture, the Basilica, the Rabbit and San Marco. Without `dv` six
  entries differ: steps 15, 18, 19, 20 and 21 of the symmetrical entry and step 2 of Inflated in each bulb's own
  frame; each loses every place of the Mandelbrot picture and all but a few dozen of the Basilica's. With `dv`
  none of the 39 entries it can read differs. It cannot read the entries that multiply whole points (both
  Mandelbulbs, Roundy, Makin, Squarry, Inflated on two pages, Versions 1 and 2), and it is two compilers, not the
  user's chip.
- What a path carries (since 2 January 2027). The user, 2 January: "the algorithm is way slower now, what's up
  with that". Measured: a picture's time goes with the arithmetic of one round of the formula, which a formula
  with the walk runs for two paths at every step of every ray. Operations a round
  (`node tools/ops-count/count.js <key> ...`):

  | Inflated | step 10 | step 19 | step 22 | step 25 | step 26 | step 27 | step 28 | step 29 | step 30 | step 31 | step 32 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | 19 | 172 | 212 | 224 | 258 | 292 | 297 | 317 | 333 | 366 | 321 | 218 |

  Sharp on the processor here, 500 by 420, 24 rounds: the Rabbit in 4.5 s with Inflated, 14.6 s with step 10,
  16.1 s with step 28, 17.1 s with step 30, 15.5 s with step 31; Twisted in 22.2, 26.6 and 19.8 s with steps
  28, 30 and 31. No step changed the renderer. One thing in how the page writes a formula was changed: every
  name a node sets used to be a member of the path's state, and the state is copied for the second path at
  every round (about 190 numbers in step 30). Now a number is a member only if some list of nodes reads it
  before that list has written it, so that it has to come from the round before or from the start; every other
  number is a local of the one function that sets it. Step 30 carries 17 numbers, and its formula text fell
  from 18 086 to 9 702 characters. A formula that is run twice (Inflated with a quarter-turned copy) is left as
  it was. Every picture is the same pixel for pixel (each of the 60 entries as the Rabbit, the Basilica and
  the Mandelbrot picture at 10 rounds, 180 pictures), and the chip check gives the same fates. On the processor
  the time does not change; on a graphics chip it was not measured.
- By walking, steps measured by three neighbours: the same walk, and the three neighbours say how long a step may
  be (the walk above takes that from the stretch along the radius). Twice the work; thin arms and small balls are
  not stepped over.
- "As the formula needs" (the default) takes the walk for Inflated, Inflated on two pages, Version 1, Version 2,
  Balloons from c's bulb and Inflated with heights turned round, the walk with three neighbours for Inflated with
  vertical bulbs, Inflated on three pages, Inflated with standing bodies, Inflated with a quarter-turned copy,
  Height pushes back along x, Height with a direction of its own and Squarry, and the radius elsewhere.

## Building and checking

    python build.py          # joins src/ into squaring-lab.html and dist/preview.html
    python tools/smoke.py    # draws every approach as a Julia set and as a Mandelbrot set; fails on any page error

`squaring-lab.html` is the page as it is published: the host supplies the document around it. To open the lab from
disk, use `dist/preview.html`, the same page inside a complete document.

`tools/compare.py` draws a fixed set of views before and after a change and lists the ones that differ. The page
draws the same picture every time, so any difference is a real change.

`tools/shot.py` drives the page from the command line or from Python: it runs JavaScript in it, waits for the
picture, and saves screenshots. The tools need Chrome or Edge and nothing else.

For the ray tracer (`mandelbulb-raytracer.html`) there are five tools of its own, which need node with playwright,
python3, clang++ and g++:

    tools/chip-check/check.sh <key> ...        # the same solid when a graphics chip rearranges the arithmetic?
    tools/bulb-measure/measure.sh <key> [rounds]   # is a bulb of the Mandelbrot solid a ball?
    tools/period-map/map.sh <key> <out dir> [rounds]   # which cycle holds where: round the heart, and on three pages
    node tools/shots/shot.js jobs.json [out dir]   # pictures of the page taken by script
    node tools/ops-count/count.js <key> ...    # how much arithmetic one round of an entry takes

`measure.sh` prints, for four bulbs of the Mandelbrot heart on the flat page, the diagonal and the upright page, the
bulb's half widths along the x axis, outward and round the heart; a ball has one number. `shot.js` draws a list of
views (formula, picture, rounds, camera, and a patch that switches nodes) and saves them; its head says how a job
is written. Pictures taken this way are drawn on the processor. `map.sh` draws four maps of an entry's Mandelbrot
solid on the processor, coloured by the period of the cycle the run of 0 settles on: one unrolled round the x axis
at the bulb of period 3, from the flat page to the diagonal (a band that joins two bulbs round the heart shows
there as pink between the two ends), and the half planes on the flat page, the diagonal and the upright page.

## Layout

| Path | What it is |
| --- | --- |
| `src/` | The lab's source: `head.html`, `body.html`, `css/*.css`, `js/*.js` |
| `build.py` | Joins `src/` into one page |
| `squaring-lab.html` | The built page |
| `docs/` | `vision.md`: the goal, the tests, and the state of the search. `img/`: its pictures |
| `tools/` | `smoke.py`, `compare.py` and `shot.py` for the lab. `chip-check/`: for the ray tracer, does an entry's shader text give the same solid when a graphics chip's compiler rearranges its arithmetic (`check.sh <key> ...`; needs node with playwright, python3, clang++ and g++) `period-map/`: for the ray tracer, maps of an entry's Mandelbrot solid coloured by the period of the cycle that holds (`map.sh <key> <out dir>`). `bulb-measure/`: for the ray tracer, how wide a bulb of an entry's Mandelbrot solid is along the x axis, outward and round the heart (`measure.sh <key>`). `shots/`: for the ray tracer, pictures taken by script (`shot.js`). `ops-count/`: for the ray tracer, the operations one round of an entry takes (`count.js <key> ...`) |
| `mandelbulb-raytracer.html` | The Mandelbulb ray tracer: a page of its own, written by hand, not built from `src/` |
| `learning-tool/` | The scripts that build the learning tool, a page that tells step by step how a flat fractal is grown into a 3D shape. Its own `README.md` says what is there and how to build it |

All JavaScript files are joined into one function scope in file-name order, so the number at the front of a file
name is its place in the page. Only `90-boot.js` runs code when the page loads. Each 3D rule is one entry in
`src/js/10-approaches.js`. `09-lines.js` finds, for the Julia set on show, the line through the middle of each of
its bodies, for the two entries that fold about such lines, and the middle body's two pinch points from c alone, for
the entry that folds between them. From those the entry that lays its line square to the middle body's side pinch
points finds that line (`twSideAt` in `10-approaches.js`), and so does the custom approach's `side( )`. The entry that lays its line along the long way of the set finds it by measuring (`twLongAt`), and the custom approach's `longway( )` gives the same line. The entry that folds the bulb on top alone traces, for the Julia set on show, the two outside rays that end on the next body's far pinch point (`twWakeAt`), and the custom approach's `beyond( )` and `curves( )` read the same rays. For the same set it measures how far the two skins miss each other behind the change of sign (`twSeamAt`), which the custom approach's `seam( )` gives too. With a c that has a height, an orbit of that entry in a Julia picture takes a share of the height that falls step by step (`twBudHigh`, and the shader text `GL_TWINSBUD_HIGH`); the custom approach keeps the same share as a number of its rule, and its `julia( )` says whether a c is the one c of a Julia picture. The entry that is the formula alone finds and measures nothing: its line stands at half the angle of c plus 90°, worked out from c in its shader text (`GL_TWINSALONE`) and in `twAloneAngle`. The entry that lays the top on the far tip works its direction out from c as well, by following the middle point 0 until it comes back to the middle body (`twTipAngle`, and `GL_TRIP` in the shader), and the custom approach's `roundtrip( )` gives the same direction. Three more entries square as that one does, each about a direction of its own: towards the nearer fixed point of the flat rule (`twNearAngle`, and the custom approach's `nearfixed( )`), at half the angle of c plus 90°, and along the x-axis. One entry lays its two points side by side across a line at half the angle of c plus 90°, and has a dial that rotates that line by hand (`twHandAxis`, and `GL_TWINSHAND` in the shader). The custom approach is the one entry whose rule is written on the page: `12-custom.js`
reads its steps into shader text and into the same rule in JavaScript, and `82-custom-ui.js` is its panel.

This is version 1.58. Each version up to 1.56 is tagged, as `v1.56`; 1.57 and 1.58 are on their branch and have no tag yet.
