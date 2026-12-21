# The learning tool

A page that tells, step by step and with playing pictures, how a flat fractal made by squaring can be grown into a 3D
shape. It is published as a page of its own; this folder holds the scripts that build it. Power 2 only, three
fractals: the Basilica, the Rabbit and one that is twisted.

The tool has six parts, A to F. Part A is told as nine slides, part B as eleven, part C as ten and part D as four. Each slide is a page of its own that is shown inside the tool. The scripts here build those slides and put the
tool together. The other parts come as they are from `frame.html`.

With every way of every fractal at every resolution the slides of parts A to C are more than one published page may
hold (256 MiB). So the tool is built as fourteen: parts A and B in one, part C in twelve, part D in a fourteenth, each with
links to the others where a missing part's tab, a missing slide's button, a missing choice of a menu and Next would
be (see "Building"). Nothing is left out to make a tool fit: what does not fit goes to one more tool. Part C's
twelve: its slides 1 and 2 with the finest solids of approach 3 (the approach the part settles on), slides 3 to 5
with them in a second, and slides 6 and 7 in a third; slides 2 to 5 with the finest solids of approach 1, and
slides 6 to 8 with them in a tool of
their own; the same two for approach 2; slide 8 dealt out by its menu "Inflation" to three (the first two choices;
the third and fourth; the last two, with slide 9); and slide 10 in two, with the finest solids of the Basilica and
the Rabbit in one and Twisted's in the other.

## What is here

| Path | What it is |
| --- | --- |
| `build.py` | Puts the tool together: `frame.html` with a slide viewer in parts A, B, C and D and a bar that stays in sight, and each slide page as `site/a/slide-NN.html`, `site/b/slide-NN.html`, `site/c/slide-NN.html` or `site/d/slide-NN.html`. `--only ab`, `--only c` or `--only d` builds the tool with those parts' slides alone, `--site DIR` names the folder it is built into, and `--elsewhere ab=ADDRESS,c=ADDRESS,d=ADDRESS` says where the other tools stand: the parts that are not here become links to them |
| `check.py` | Reads the built `site/` (or `--site DIR`) for words that name a machine or a person, for anything that reaches outside, lists what `build.py` changed in the frame page, and holds the files against the sizes the place the tool is published to takes (32 MiB a file, 256 MiB together). `--link ADDRESS,ADDRESS`: the addresses outside the tool that its pages may lead to, the other tools' |
| `dense.py` | The text a file of tiles is written in for the built tool: 13 bits as two letters out of 91, 7.7% shorter than base64 (see "The tiles"). `slides/cslide_view.js` reads it back |
| `try_tool.py` | Opens the built tool in a headless browser, goes through the parts and the slides, photographs them and prints what the page reports as a problem |
| `frame.html` | The tool with its parts A and C to F: the page that `build.py` starts from. Its parts A and C are shown only when the tool is built without their slides. Every slide of part A carries its engine and its part A, which draw the slide's picture live |
| `pyrun_given.py` | Written by `pyrun.py --pins DIR`: the five files of Pyodide a reader hands to the page where the tool may not carry Python, each with size and sha256, and the lock entries of the three packages. |
| `pyrun.py`, `pyrun_worker.js` | The Python that works a slide out for a fractal of the reader's own, inside the tool's page: `pyrun.py` lays Pyodide (Python for the browser), numpy, Pillow, the parts of scipy the slides use and the slides' own programs out as `site/py/`, `pyrun_worker.js` is the worker that runs them there (see "A fractal of the reader's own") |
| `slides/` | The scripts of the slides |

In `slides/`:

| Path | What it is |
| --- | --- |
| `base.py`, `warp.py`, `more.py` | What the slides share: the three fractals, the views, how a frame is drawn. `BASE.md` and `MORE.md` say it at length |
| `picks.py`, `pickshape.py` | The five places a reset can take as the new point, and the 3D shape each gives (`PICKSHAPE.md`) |
| `pairs.py`, `pairshape.py` | The six ways to reset with two points, their shapes, and the twelve options side by side (`PAIRSHAPE.md`) |
| `mend/more_facts.py` | A few more numbers of those shapes that the sentences of slides 8 and 9 are chosen by |
| `mset.py` | Every point its own c: the Mandelbrot set as one more flat shape beside the three fractals, and the count of the 3D shape each of the twelve options gives on it (slide 10). `back()`: which iteration brings each place of it back, by which part C tells its bulbs apart |
| `s1/` to `s11/` | One folder for each slide of part B |
| `bspace.py` | Part B's slides as shapes in space: while a slide of `b2/` to `b10/` is made, what `base.py`, `more.py` and `warp.py` draw is recorded as shapes of space (the plate, solids, spheres, circles, lines, labels) for the 3D view, in place of being drawn. Also the hops, the upright line and the found labels of slides 7 and 8, recorded |
| `b2/` to `b6/` | Slides 2 to 6 of part B in the form of part C's slides (`python slides/cslide.py b2`, about three minutes each): each draws with the old slide's own code, from `s2/` to `s6/`, and takes its words from there |
| `b7/` | Slide 7 of part B (a reset after each iteration) in the same form, drawn with the code and the count of `s7/` and the counted shapes of `pickshape.py` (as solids: `optshape.py`). Its five picks are the choices of a menu on the page (for `cslide.py` they are the slide's ways): `python slides/pickshape.py --count` once (about three minutes), then `python slides/cslide.py b7 --way 2` and so on up to `--way 5`, then `python slides/cslide.py b7`. The head of `b7/frames.py` says what is not as in the old slide |
| `optshape.py` | The counted 3D shape of each of the twelve options as solids for the 3D view: the whole circle (`more.edge`), a pick (`pickshape.count`), a pair (`pairshape.count`, as several solids, because a pair's shape may hang above a gap). The counts cover the part of a fractal the old pictures show; the rest is taken from the places opposite through the fractal's middle (a point over -z goes the way of the point over z). Also the view that shows the whole fractal, and the labels. For Sharpen this view the same shapes are worked out afresh from each option's own rule, without the counts (`fresh`, `fine_tops`, `fresh_field`): see "A view worked out finer" |
| `b8/` | Slide 8 of part B (two points in place of the circle) in the same form, drawn with the code and the count of `s8/` and the counted shapes of `pairshape.py` (as solids: `optshape.py`). Its six entries are the choices of a menu on the page. Before: `python slides/pairshape.py` and `python slides/mend/more_facts.py`; then `python slides/cslide.py b8 --way 2` and so on up to `--way 6`, then `python slides/cslide.py b8` (seconds each). The head of `b8/frames.py` says what is not as in the old slide |
| `b9/`, `b10/` | Slides 9 (every option) and 10 (the Mandelbrot set) of part B in the same form: the twelve options are a menu in three groups, the old slides' three views are the steps, the line under the picture is the old slide's for the option, fractal and view. Before: `python slides/pickshape.py --count`, `python slides/pairshape.py`, `python slides/mend/more_facts.py` (slide 9) and `python slides/mset.py` (slide 10); then `python slides/cslide.py b9 --way 2` and so on up to `--way 12`, then `python slides/cslide.py b9`, and the same for `b10`. These two pages rest on the shape until the reader presses Play or a view (`AUTOPLAY = False`) |
| `make_all.py` | Makes slides 2 and 3 |
| `lines.py` | Every bulb's spine (in the code: a body's own line), from the point where the bulb hangs on the next one to the point opposite, found from the 2D formula. Part C stands on it. Also the middle bulb's arm, worked out for slide 5 of part C: a line to the point one round of the formula takes the middle to, taken back once round the cycle (`round_back`, `warm_way`) |
| `mlines.py` | The same for the Mandelbrot set (part C's slide 9): its bulbs, each bulb's spine and the partner points of its two sides, found from the pull of the bulb's cycle (the cycle's multiplier: 1 at the root, 0 at the middle, -1 at the point opposite). `top`: the heart's top and bottom bulbs, its 90 bulbs. `python slides/mlines.py` lists the bulbs and draws them for a look |
| `wish.py` | The pieces part C's pictures are drawn with: the bodies of a flat fractal and which hangs on which, a body with all that hangs on its sides stood upright about its line (in one of three ways, see below), the swollen bodies |
| `across.py` | The line across (part C's slide 1, the yz bulbs) on every bulb, from one rule: a bulb has three pages through its middle (the flat one, the one through its spine and straight up, the one through its arm and straight up), and where two of them cross they hold the same places. So the page over the spine is the flat page rotated a quarter about the spine (the vertical bulbs, `wish.py`), and the page over the arm is the flat page rotated about the arm next to the plate and the upright page rotated about the upright next to the top; the two halves meet in the 45 bulb. Nothing is laid over a circle: the low half of each quarter is the flat bulb's own wedge from its 90 bulb to its 45 bulb, rotated a quarter about the arm, the high half the same wedge of the bulb's upright copy, brought round the upright, and the two give way to each other at the 45 bulb, so the line's outline is the bulb's own edge (`surface`, `pieces`, `put`, `put_all`). `back` takes a point of space back the same way, for `lie.py`'s test. Its head tells it in full |
| `own.py` | A bulb's own coordinates: the bulb laid onto a round disc, its root at 1, its far end at -1, the roots of its 90 bulbs at i and -i, and every bulb of its edge at the angle the formula's own count gives it (inside: the harmonic map with those values on the edge, which cannot fold). The disc's two axes are the bulb's spine and its arm, its centre the bulb's middle. A bulb too small for the grid to show its 90 bulbs has its coordinates from a bigger bulb's, by the formula's own steps (`_pulled`). `check_square` and `check_step` measure that one round of the formula squares these coordinates and that a step onto the middle bulb keeps them; `scale` says how long one unit of them is at a place. `across.py` reads a bulb's middle, arm and places from it |
| `arms.py` | The arm through two partner points of a bulb (the points at the angles t and 1 - t of its edge), for part C's slide 2: the bulb's own straight line between them, which is the straight chord between the two on the round disc the bulb can be laid onto with its middle at the centre. There one round of the formula is plain squaring, so every line slide 5 takes back through the formula (the spine, the arm, the lines to the 45 bulbs) is such a chord through the centre; the arm through the two 90 bulbs is slide 5's arm. The disc is never made: the line is found from the warmth of the stretch of edge between the two partners (the share of the bulb's edge a walker from a place meets there first), as the line of one warmth. On every other bulb the middle bulb's arms are taken back through the formula. The *net* (`arms.net`, `arms.coords`, `arms.places`): the arms through the rows of partner points, with more arms laid evenly between each two rows, cover the bulb, so every place of a bulb has two numbers: the arm it lies on, and its share of that arm's length from the spine. For the net the disc is made (three more solves of the warmth's equations), and the arms `arms.of` gives are the net's. Approach 3 stands a bulb upright by these two numbers (`wish.py`). `python slides/arms.py`: the check (on a round disc the arms are straight chords; on each fractal the arm through the 90 bulbs lies on slide 5's arm, the net's arms on the arms walked along the warmth, and a place taken to its two numbers and back is where it was) |
| `skin.py` | `source`: a bulb's middle, its two arms (to the bulbs over and under its middle) and the angles of its edge, read from the flat fractal's tables; `across.py` reads them. The line across as it was first made, by hand on one bulb of each fractal (`put_yz`): part D's slides stand on it. And for part D's slides 3 and 4: the lines of bulbs set into the skin in three directions, and the skin raised to them (`wish.Scene.graft` puts them there). Its head tells the wish in full, and the names of the bulbs (xy, xz, yz) |
| `mid.py` | Part D's slides 1 and 2: how a bare triangle of a bulb's skin is filled with bulbs. Six techniques, each one move made again on every piece it leaves; which bulb a point gets (the one next to the most of the bulbs its lines go to) and which bulbs a line gets (the flat edge's stretch between the bulbs at its two ends); the skin through the triangle's three lines; the circles on that skin. Its head tells the wish in full, and what comes of each technique |
| `techs.py` | The words of the menu "Technique" of part D's slides 1 and 2 |
| `fill.py` | Part D's slide 4: other ways to put bulbs on a bulb's bare skin than `skin.py`'s lines in three directions. A chart of each of the eight triangles of skin, the flat side bulbs by level (which one hangs between which), the bulbs that fill the space (the widest that fits, then the widest that fits in what is left), the bulbs of a triangle split in four again and again, the bulbs of the gaps between circles, and a bulb stood on the skin (a copy of one of the bulb's own flat side bulbs). Its head tells the wish in full |
| `ways.py` | The words of the three approaches to standing a bulb upright (in the code: ways), for the slides of part C that have the menu "Vertical bulbs" |
| `ways_study.py` | The three ways measured against each other on each fractal, and slide 8's test run in each way. No slide is made from it |
| `ways_same.py` | The solids a slide keeps for ways 2 and 3 held against those of way 1: on the Basilica and the Rabbit the three have to agree. Ends with exit code 1 if they do not |
| `rules.py` | What part C looks up for a place of the flat plane (which body it lies in). It also holds the rule of two points across a bulb's spine, which an earlier slide ran; no slide uses that rule now |
| `lie.py` | Part C's test for one point of space, run for every point: part B's sphere test, and a point that is not kept is rotated a quarter about one of the three lines of a bulb and asked again: about the spine of the bulb under it (it lies down; in ways 2 and 3 of slide 2 it is slid back as well), or about the arm or the upright of a bulb whose line across is near (`across.back`). Every way is followed, and after a quarter the next one is about a bulb that hangs where the point came down, never the same bulb again (only what hangs on a bulb was carried round with it). In each of the three ways of standing a bulb upright. It runs the test on a grid of space and measures it against the manual approach's pieces of slide 3. Slides 5 to 7 stand on it |
| `formula.py` | Part C's test as one formula for space: one step, repeated on the point itself, that looks up no bulb. It names the middle bulb's three lines alone (the spine as it runs, bent where the bulb bends it, the arm's reach and the count of bulbs at the root: all from the path of 0), lays the point down about the line it stands beside and then makes one step of part B's formula. A quarter ends at the lines that part the middle bulb from what hangs on its ends (`partings`), and the page across is opened until its 45 bulb comes once and stands along the diagonal (`opening`, `seam`). `python slides/formula.py` measures it against `lie.py`'s test, on the three pages through the middle bulb and in space, and draws `looks/formula_*.png`. `--seams` measures where its solid breaks (`seams`, `faces`: the planes where a page's cell meets the flat one), for the quarter turn and for the mirror that was tried in its place (`FOLD`). No slide shows it yet; see "The test as one formula for space" The rule as it stands is version 5 (`version(5)`; `version(4)`, `version(3)` and `version(1)` give the rules as they were): version 4 (both cells of the page across lay a point onto the same side of the arm, and after step 2 the height is a size) with step 2's point given the length of a square, so that c = 0 is a ball, and with no quarter for a c that has one bulb alone or none. `mandel` is the Mandelbrot solid. `walls` measures how often the solid breaks on the walls between a rule's own cells. See "The formula for space, version 5" and "version 4" |
| `formula_page.py` | One page in one file, `site_formula/formula.html` (4.7 MB), that shows `formula.py`'s solid beside the test's, for four fractals: the three of the slides and San Marco (`OWN`), for the Mandelbrot solid, and for any c set under its button Custom (the flat fractal small, x and y on sliders and as numbers that are stepped by an increment of the reader's choice; worked out by `formula_c.js` while a slider is dragged, ray-traced, with its three pages; a c whose fractal is dust is shown as well). For the three both solids are run on one grid of space, three times as fine near their skins (Twisted twice); San Marco's solid is what `formula_look.py` keeps of its sheet. The page holds each skin as points with the direction it faces and draws them lit, to be turned and zoomed (WebGL; a double-click makes either picture 2.5 times as large about the place under it, with shift as much smaller). Four choices: the formula, the test, both in one place with the formula's skin red where the test has nothing and the test's blue where the formula has nothing, and the formula ray-traced (`formula_rt.js`). The ray-traced picture has a box for the iterations, colours (by bulb, by page, by path), the three axes with the flat page's grid, and the rule: version 5, 4, 1, or a mirror in place of the quarter turn (`?fold=mirror`, `v4`, `v1`). The menus stay at the top of the page while it is scrolled. Under the picture: the step, the numbers, the three pages through the middle bulb, and where the two differ. `--look` photographs it in a headless browser, `--check` holds the page's own formula against `formula.py`, for the four, for sixteen c it gives the row and for the Mandelbrot solid, and works the controls by hand. It is not a slide of the tool |
| `formula_rt.js` | The formula worked out by the page itself, on the graphics card (WebGL 2), for every point of the picture: a ray from the eye is walked until it comes to a kept point. Nothing of the shape is stored, only what the formula takes from c (c, L, A, q, the spine's places, the four lines that part the middle bulb from what hangs on its ends, the opening of the page across), so the view can be made as small as single precision allows, about 1/2000 of the whole. It also colours a kept point (by its bulb, by the page it is laid down beside, by how near its path comes to 0), draws the axes and the grid, and makes the Mandelbrot solid. `formula_page.py` puts the file into its page; see "The test as one formula for space" |
| `formula_c.js` | All that `formula.py` takes from c, worked out in the browser for a c set in the page's row: the cycle, the root, how many bulbs meet, the spine and its measure, the arm's end, the opening (for every distance from 0), the parting lines, the angle the plate is rotated by. Each function is `formula.py`'s function of the same name, step for step; `formula_page.py --check` holds its numbers against `formula.py`'s. `formula_page.py` puts the file into its page |
| `formula_look.py` | One sheet for one fractal, any c: the formula's solid beside the test's, and the three pages through the middle bulb with the differences coloured (`looks/formula_look_<name>.png`). `python slides/formula_look.py <name> <c or k0, k1, k3> "<title>"`. For a c the tool's test does not run for (San Marco) it draws the formula alone. It keeps both solids, the pages and the numbers beside the test's tables, for `formula_page.py`. The tables of a fractal of the reader's own are made in runs of their own first, because the test's first run differs from its later ones; see "The test as one formula for space" |
| `formula2.py` | Withdrawn (its mirror lay-down shows every bulb off a fold line twice; see "The formula for space, version 4"). The formula for space, version 2. One step with no table for any c: three numbers of c (the middle bulb's root, the count of bulbs there, the twist there), the point measured in the root's own coordinate, a lay-down that fits on 28 of the 36 walls between its cells for every c, then part B's step. Also other powers, and a first Mandelbrot solid (not solved). `python slides/formula2.py` prints the numbers and how well the cells fit and draws `looks/formula2_*.png`; `--solid` the shaded pictures. See "The formula for space, version 2" |
| `formula2_page.html` | Withdrawn with `formula2.py`; kept as the record. Version 2's page, written by hand (nothing is baked in: the page works the three numbers out for any c and the graphics card does the rest): the solid ray traced, any c, version 1's quarter turns beside version 2's lay-down, the twist on and off, powers 2 to 4, a cut along each of the three pages, the Mandelbrot solid, burning ship and tricorn |
| `cslide.py`, `cslide_script.js` | What the slides of parts A and C share: the page with its player, its check, a look at it in a browser |
| `cslide_view.js` | The picture of a slide of part C: the shapes of the frame that shows, drawn in space (`cslide.py` records and packs them) |
| `c1/`, `cw/`, `cy/`, `c2/` to `c6/`, `c9/`, `c8/` | One folder for each slide of part C, in the slides' order (`cw/` is slide 2, `cy/` slide 3, `c2/` to `c6/` are slides 4 to 8, `c9/` is slide 9 and `c8/` slide 10) |
| `dt/`, `dm/`, `d2/`, `d3/` | The four slides of part D, in the slides' order (`dt/` is slide 1, `dm/` slide 2, `d2/` slide 3 and `d3/` slide 4) |
| `alive.py`, `alive.js` | The picture of a slide of part A: the engine of `frame.html` with its part A, put into the slide's page (`alive.py`), and what sets it to the frame that shows (`alive.js`) |
| `a1/` to `a9/` | One folder for each slide of part A |
| `custom.py`, `custom_page.py` | A fractal of the reader's own: `custom.py` makes the row of `base.py`'s table from c alone (colours, window, where the eye stands), `custom_page.py` works one slide out for it in the form the slide's page takes |
| `zoom.py` | A view worked out finer (the button Sharpen this view on part B's slides 2 to 10 and on the slides of parts C and D): finds what of a frame's solids a view shows, and makes only that anew from a far finer grid. See "A view worked out finer" |

Every slide folder of part B has the same scripts:

| Script | What it makes |
| --- | --- |
| `slide_common.py` | The slide's words and what its other scripts share |
| `frames.py` | The frames of the play, one picture each, for the three fractals |
| `make_page.py`, `page_script.js` | The slide's page, with the frames packed inside it |
| `make_gif.py` | The play as an animated picture for each fractal |
| `make_sheet.py` | The stills of the steps on one sheet |
| `try_page.py`, `try_page_harness.js` | Runs the page's script on a made-up page and checks what it draws and when |
| `make_slide.py` (`make_all.py` in `s1/`) | Runs the scripts above in order |

Slide 10 of part B (`s10/`) has fewer of them. It shows one shape, the Mandelbrot set's, for whichever of the twelve options
the reader chooses, and nothing plays: no animated picture, no sheet, no trial on a made-up page. Its `look_page.py`
tries the built page in a browser instead.

A slide folder of part A, C or D has two scripts, and `cslide.py` does the rest for every slide alike:

| Script | What it holds |
| --- | --- |
| `slide_common.py` | The slide's words: its heading, the line of each step, the buttons, the labels in the pictures |
| `frames.py` | The slide's pictures: how many frames each part of each step takes, and what frame `i` of a fractal shows (part C: the shapes it is made of; part A: what the engine is set to for it) |

## Part C's slides

The words are part B's and the app's. A *bulb* is a coloured part of the flat fractal. *Vertical bulbs* are the bulbs
on top and underneath, the second wish of part B's slide 1. A *bulb spine* is the line through a bulb's middle out
to where the bulb ends, on both sides (the app's "every body's own line"; the programs still say "own line", and
their `spine` is the chain of bulbs that follow the middle one). A direction out of a bulb's middle, and a point of
its edge, is named as for internal rays: by its share of a full circle from 0 to 1 (0 to 360 degrees), 0 at the root,
where the bulb hangs on. The spine goes out at 0 and at 1/2. For the Basilica and the Rabbit it is exactly the
bulb's two internal rays of angle 0 and 1/2, joined at the middle (in the literature: a regulated arc; chained from
bulb to bulb, the spine of the Hubbard tree's kind). For Twisted, whose cycle rotates as it is gone round, internal rays
in the strict sense are not at hand, and the spine is read from the bulb's shape (slide 5). Part C does not call
the vertical bulbs a "second copy", and a line is always named as a bulb's spine, arm or upright, with the slide it
comes from where another slide refers to it.

| Slide | Folder | What it tells | Where its shapes come from |
| --- | --- | --- | --- |
| 1 | `c1/` | What we expect: vertical bulbs and a line of bulbs across, from each bulb's three lines. A bulb has three lines through its middle: its spine (to the bulbs at its ends, its 0 bulbs), its arm (to the bulbs over and under its middle, its 90 bulbs) and its upright. One rule: what stands beside one of them stands the same way all round it, a quarter on. About the spine: the bulb with the smaller bulbs on its sides is stood upright in the upright surface on its spine (the vertical bulbs, xz bulbs). About the other two (the line across, yz bulbs): a quarter about the arm takes the flat edge round a 90 bulb up and down, a quarter about the upright takes the same edge round the vertical bulb to either side, each as far as the 45 bulb, where the two meet: 90, 45, 90. Every bulb has its three lines, so every bulb gets both; then the same inflation as in part B | The manual approach: a program puts each part where we say, for any c (`wish.py`, the vertical bulbs by approach 3; `across.py`, the line across) |
| 2 | `cw/` | The vertical bulbs (xz bulbs): three approaches to standing a bulb upright, to choose from. The partner points of a bulb's two sides, the arms that join them across the spine (red), and what each approach does with them. The menu "Vertical bulbs" picks one. The slide is about the vertical bulbs alone: its last picture has no line across | The manual approach (`wish.py`; the arms: `arms.py`), each way |
| 3 | `cy/` | The line across (yz bulbs), for which there is one approach. On slide 2's last picture: the bare seam between a flat bulb and the vertical bulb over it; then the line is told as what it is made of, the stretch of a bulb's edge from its 45 bulb to its 90 bulb, copied twice. The flat edge's stretch (red) is copied and rotated a quarter about the arm, so that it stands up at the flat 90 bulb; the same stretch of the bulb's upright copy (red) is copied and rotated a quarter about the upright, so that it comes down from the vertical bulb; the two copies meet in the 45 bulb (90, 45, 90). Then the line on every bulb of the flat fractal, the largest first. The menu is slide 2's: the line ends at the vertical bulb the approach gave | The manual approach (`wish.py`, `across.py`), each way |
| 4 | `c2/` | A vertical bulb is a bulb too, with three lines of its own, and both operations are done to it, one after the other: the bulbs on its sides are rotated a quarter about its spine (slide 2's operation, its xz bulbs), then its own line across is laid about its arm and its upright (slide 3's, its yz bulbs). Then both for every bulb, in one step: three rounds of vertical bulbs, and the line across on every bulb large enough to show. In the approach picked on slide 2 | The manual approach (`wish.py`, `across.py`), each way |
| 5 | `c3/` | Where a bulb's lines come from: the middle bulb's spine; its arm, which the formula gives (one round of the formula lays the bulb onto itself twice over and takes its middle to one point, so the line from the far end to that point, taken back once round the cycle, is the arm, and the lines from the arm's ends to that point, taken back, are the lines to the 45 bulbs); and every other bulb's spine and arm as a step back under the 2D formula: at every step back each bulb gets both | Worked out (`lines.py`: `round_back`, `warm_way`), and measured in `c3/frames.py` |
| 6 | `c4/` | Where the vertical bulbs and the line across come from: a point is laid down round a line of a bulb onto the flat plane, and the 2D formula decides there; with part B's sphere this gives them inflated. Round the spine that gives the vertical bulbs; round the arm and the upright it gives the line across; and once more, round the three lines of every bulb that gives, the bulbs on bulbs with their lines across. In the approach picked on slide 2 | The test for one point, told which bulb and which of its lines to take; each way |
| 7 | `c5/` | Which bulb and which line a point takes: the bulb straight under it, and one of that bulb's three lines. Three points are followed: one of a vertical bulb (down once, round a spine), one of a bulb on a bulb (down twice; the picture splits in two to show where it was and where it is now), one of the line across (round the spine it is not kept, round the arm it is). Every picture carries the line across of each bulb whose vertical bulbs stand in it. In the approach picked on slide 2 | Three points followed through the test (`lie.steps`, `lie.lay_across`), each way; the solids are the pieces of slides 1 and 4 |
| 8 | `c6/` | One test for every point of space, stated in full: part B's test, and a point that fails it is rotated a quarter about one of the three lines of the bulb under it (its spine, its arm, its upright) and asked again, as often as it takes: never (part B's shape), about a spine (the vertical bulbs), about an arm or an upright (the line across, on every bulb), once more and again (the bulbs on bulbs). Two menus that do not depend on each other: "Vertical bulbs" (the three approaches) and "Inflation" (which of part B's inflations the test asks about; six of the twelve options: every point of the circle; the furthest point; a point at the side; the highest place; the two side points; the furthest and the nearest point). It ends on the part's choice: approach 3, which every slide after it uses | The test is `lie.py`'s; the solids are drawn from the pieces of slide 4 and from `across.py`'s, each as thick as the inflation picked makes the part of the flat fractal it is a copy of (`optshape.field`); the eighteen pairs of choices |
| 9 | `c9/` | The same for the Mandelbrot set, where every point is its own c: its bulbs have spines too, and each bulb along the x-axis is stood upright on its spine with the bulbs on its sides; then the line across on every bulb (the heart's runs through its top and bottom bulbs, the largest on its sides); then the bulbs that gives, three rounds. One menu, "Inflation" (slide 8's six) | The manual approach (`wish.py`, approach 3); the bulbs, spines and partner points of the set from `mlines.py`; the line across by `across.put_all` |
| 10 | `c8/` | Where part C ends, the surface bulb wish: the bulbs stand in lines, on a bulb's sides (xy bulbs), on top of it and under it (xz bulbs) and across its middle (yz bulbs), and the skin between the lines is bare: eight triangles. More copies of the bulb with its side bulbs, rotated round its spine by more angles, give four, eight and sixteen rows, which crowd at the spine's ends and end as rings (part A's Lathe). Small bulbs all over a bulb's skin are still missing | The manual approach (`wish.py`, approach 3): copies of the middle bulb with its side bulbs, rotated round its spine by the angles named; the line across by `across.put_all` |

Each slide says under its heading what it is (`STATUS` in its `slide_common.py`; the kinds are `wish`, `worked` and
`test`): a wish made by the manual approach, worked out from the 2D formula, or a test for one point of space that
is not yet a formula for space.

Before, part C had eleven slides. Three things were put together. "What we expect" was two slides, the vertical
bulbs and then the line across; it is one, because both come from the same rule about a bulb's three lines, and the
slides after it speak of three lines throughout. "One test for every point" and "the mix" (each inflation of part B
with each approach) were two; they are one, because nothing is mixed: the inflation is only what the test's first
question asks about, and the approach is how a quarter is carried out. The folders `cy/` and `c7/` are gone.

What the words mean, because "rule" said too little by itself. *The manual approach* (slides 1 to 4): we say
ourselves where each part of the 3D shape goes. A program copies each bulb and rotates the copy a quarter about
each of the bulb's three lines, for any c; no formula is run in space. It is the shape we want a formula to give,
not a shape a formula gave. *An approach* (slide 2 on): one
of the three ways of standing a bulb upright. The menu that picks it is named after what it changes, "Vertical
bulbs", and its lines begin "Approach 1."; the code calls an approach a way (`wish.WAYS`, `--way`), and so does this
file where it speaks of the code. *A test for one point of space* (slides 6 to
8): a fixed procedure that takes one point of space and answers whether it belongs to the 3D shape, the same steps
for every point and for any c. It gives back the shape of the manual approach (how closely is measured below; the
slides do not say it, because the manual approach is put together by eye and is not the standard to hold the test
against). It is
not yet *a formula for space*: one formula repeated on the point in space, as squaring and adding c is on the flat
plane. The test still looks things up that are worked out beforehand on the flat fractal (every bulb's three lines,
which bulb hangs on which, the partner points).
(`formula.py` is such a formula, worked out after the slides and measured against the test: "The test as one
formula for space", at the end of this part. The slides do not show it and still say "not yet a formula".)

- Slides 1 to 4 are a wish, made by the manual approach (`wish.py`; the line across: `across.py`): bulb spines,
  upright surfaces and what stands upright are put where we say; the inflation
  is part B's (a place is as high as it is far from the edge), so shapes touch and do not run into each other.
  Slide 1 is drawn by approach 3, before slide 2 tells the approaches: it shows what is expected, and that should
  not lean.
- Slide 2 is a choice that is still open. The plain way to stand a bulb upright rotates it a quarter round its
  spine, so every point goes up over the nearest point of that spine. That is the same from both sides only where
  the two sides of a bulb lie straight across its spine from each other. *Partner points* say what lies across from what: two points of a
  bulb's edge, one on each side, that the 2D formula counts alike from the end where the bulb hangs on: the points
  at the angles t and 1 - t of the edge (`wish.pairs`: found on the middle bulb by steps back from its root, and on every other bulb by taking those
  back through the formula). For the Basilica the stretch between partners is square to the spine, for the
  Rabbit within a degree of it, for Twisted about 50 degrees off it on every large bulb: there the upright bulb
  leans. The red lines of the slide are *arms* (`arms.py`): each joins two partner points across the spine the
  way the bulb's arm joins its two 90 bulbs (which are partners: the angles 1/4 and 3/4). An arm is the bulb's own
  straight line between the two: the straight chord between them on the round disc the bulb can be laid onto with
  its middle at the centre, where one round of the formula is plain squaring; the arm through the 90 bulbs is the
  arm slide 5 takes back through the formula (it lies within 0.0003 units of it on the Basilica and the Rabbit,
  0.0057 on Twisted, where the net ends short of the long narrow stretch to each 90 bulb). On the Basilica and the Rabbit every arm crosses the spine at a right angle (90.0 to 90.3
  degrees) and is slightly bowed towards the bulb's ends (up to 0.055 units off the straight stretch on the
  Basilica). On Twisted the arms cross the spine at a slant, as slide 5's arm does (about 31 degrees at the
  middle): there the partner points do not lie across the spine from each other, and a line that crossed the spine
  at a right angle would not end on partners. (Before, the slide joined partners by straight stretches.)
  The three ways (`wish.WAYS`, `wish.plan`): way 1 is the plain quarter; way 2 slides each side bulb along the
  spine to the middle between the point under it and the point under its partner, and to the mean of their heights,
  and the bulb's own places follow by their share of the way from spine to edge: the two ends of an arm then stand
  one over the other, but the arm between them stays bent (on the Basilica an upright arm is spread 0.037 units along
  the spine on average, 0.063 at most; on Twisted 0.18 and 0.22). Way 3 is way 2 *straightened*: every arm stands up
  as one straight upright line, over the middle between the places under its two ends and as high either way as the
  mean of their heights. A place of the bulb goes by its two numbers of the net (`arms.coords`): the arm it lies on
  says where along the spine it stands, its share of the arm how high (`wish.shifted`, `wish._net_tables`). Each side
  bulb stands where its hanging point stands, rotated in the upright surface until the stretch to its partner stands
  upright, as before. The red arms of the slide then stand exactly straight (the arms of all bulbs with a spine of 0.5
  or longer: spread 0.0000 along the spine). Between two rows of partner points the arms are the tool's own, laid
  evenly (`arms.py` says why: on Twisted the formula's partner points crowd very unevenly along the edge). The rows
  are the 33 of the formula's count (the angles x/64 and 1 - x/64) and, next to each end of the bulb, six more that
  halve what is left to the end each time (`wish._edge_ends`, `PAIRS_ENDS`: one more step back each from the first
  row's two points; `wish.net_numbers` keeps more arms there too). Without them all that lies between a root point
  and the first row, a fifth of the bulb's length on Twisted, was laid between one point and one arm, and the
  upright copy was combed into long streaks that fanned out of the root points. Where arms
  lie close together in the flat bulb and stand apart upright, the surface between them is stretched (on Twisted's
  middle bulb 15.9% of the sides of the sheet's patches are longer than 3 grid steps, 1.7% longer than 10, the
  longest 23; the Rabbit's: 0.7% and none; the Basilica's: none). It is one sheet all
  the same, and the 3D view draws it whole (`Scene._mesh`: a patch with all four corners the bulb's own is never a
  tear in way 3; a patch that lies folded back in the upright page is left out, one in a thousand on Twisted, and
  what it covers is covered by its neighbours). A bulb without arms (every point its own c: the Mandelbrot set) is stood up as in way 2.
  For the Basilica and the Rabbit ways 1 and 2 give the same shape, or nearly; way 3 has their outline and their
  side bulbs there and only moves the places inside a bulb onto the arms' straight lines (up to a twentieth of the
  bulb's length along the spine, where the arms are bent most). Every way is worked out for
  every fractal all the same (`WAY_FRACTALS` in `ways.py`), each with its own steps, and the menu "Vertical bulbs" works on all
  three: that the Basilica and the Rabbit come out alike in ways 1 and 2 is the check that each is carried out
  right. `python slides/ways_same.py` makes that check on what the pages show: the solids each slide keeps for ways
  2 and 3, held against those of way 1 at the end of every step. In way 2 the Basilica's are 0.0004 units of
  space apart at most on every slide (a hundredth of a percent of the picture), the Rabbit's 0.011 (0.4 percent),
  Twisted's 0.17 (6.5 percent) on slide 2 and 0.22 (8.5 percent) on slides 3, 4 and 6 to 8, whose solids are
  swollen and carry the line across. Way 3 is reported and need not agree: on every slide the Basilica's and the
  Rabbit's solids are 0.04 units apart at most (1.2 and 1.5 percent of the picture: flat sheets are the same, the
  swelling goes with the places), Twisted's 0.16 on slide 2 and 0.25 (9.6 percent) on the others. The tool
  remembers the way picked, like the fractal, and
  slides 3, 4 and 6 to 8 show it: on slides 6 to 8 a point lies down in that way (`LIE_LINE` in `ways.py`), the
  way's standing in reverse.
  Every slide of part C that stands a bulb upright in way 3 shows the straightened way 3: slides 1 to 4, 6 to 8
  and 10 (slide 5 stands none, and the Mandelbrot set of slide 9 has no arms). **Part D does not yet:** its slides
  were built before the arms were straightened and show way 3 as it was (side bulbs slid and rotated, the bulb's
  own places as in way 2) until they are built again.
- The three ways, measured (`python slides/ways_study.py`, about two minutes; its head says what each number is).
  On the 30 longest bulbs of Twisted, way 1 / way 2 / way 3:

  | | Way 1 | Way 2 | Way 3 |
  |---|---|---|---|
  | Partner points upright: how far from one straight over the other (share of their distance; middle bulb, median of the bulbs) | 0.75, 0.76 | 0.035, 0.15 | 0.006, 0.006 |
  | The half above against the half below mirrored (1: a mirror image; middle bulb, median) | 0.57, 0.59 | 0.73, 0.74 | 0.68, 0.67 |
  | The same after a half rotation (middle bulb) | 0.945 | 0.930 | 0.823 |
  | Neighbouring places of a bulb stretched or pressed by more than half | 4.9% | 32.7% | 56.1% |
  | A side bulb against the edge it hangs on (grid steps; median, most) | 0.14, 1.4 | 0.16, 4.3 | 0.00, 0.00 |
  | The 2D formula carries "one over the other" to the next bulb (0: exactly; median) | 0.026 | 0.060 | 0.016 |
  | Slide 8's test, about spines alone, run in that way, keeps of the places inside the manual approach's pieces of slide 4 (`lie.against`, all 218 pieces) | 88.2% | 96.9% | 93.7% |
  | The same for the bulbs on bulbs alone (the 71 pieces of the second round) | 36% | 98% | 94% |

  What they say. Partner points lie 45 degrees off "straight across the spine" on Twisted's middle bulb (0 on
  the Basilica, 0.3 on the Rabbit's). The two sides of a bulb of Twisted are one shape rotated by half a rotation
  (squaring cannot tell z from -z), not mirror images: after a half rotation the middle bulb's upper half is its
  lower half to 93 to 95 parts in 100 in ways 1 and 2, and no way that carries the side bulbs as they are can make
  the two halves mirror images in detail. Ways 2 and 3 put partner points over each other and pay with stretch
  inside the bulb. Way 3 pays most: it stands whole arms straight, which on Twisted lie close together in the flat
  bulb over long stretches and stand evenly apart upright, so more than half of the neighbouring places are
  stretched or pressed by more than half. (Its two numbers for the mirror image count cells of 2 grid steps with a
  place in them; where way 3 stands places further apart than a cell, cells stay empty, and both numbers come out
  lower for that alone.) In return its partner points stand one over the other to 0.006 of their distance, its
  side bulbs stand exactly on the edge they hang on, and the 2D formula carries its "one over the other" along
  best of the three: the arms are the formula's own lines, taken from bulb to bulb by the formula. The test of
  slide 8 works in
  each way (`lie.lay`: lying down is the way's standing in reverse): way 1 needs the bulb spines only and
  lies down in one step that can be written out; way 2 also needs each bulb's partner points and finds the
  flat place by steps, way 3 goes by the arms and finds it directly (`Scene.flat_of`, `arms.places`). Ways 1 and
  2, 3 do not take a side bulb back alike, and that is where the last
  two rows of the table come from. Way 1 looks straight down from the point for the nearest place of the spine;
  beside a bend that is another place than the one the side bulb was stood up at, and of Twisted's bulbs on bulbs
  most of the places are lost. Ways 2 and 3 try every side bulb of the bulb under the point and take the point back
  as part of the stiff piece that bulb was stood up as (`lie._once_way`), which is the manual approach of slide 4 in
  reverse, exactly; it is also more that the test is told. On the Rabbit the ways stand a place 0.8% of its bulb's length apart as
  the mean (4% at most), on the Basilica 0.1% (0.3 grid steps).
- Slide 3 is the line across, by itself: slide 2 has three approaches, the line across has one, so each has its
  slide. It starts from slide 2's last picture and lays the line on the bulbs of the flat fractal alone
  (`across.bulbs_of` with depth 1; `cy/frames.py`). It tells the line as what it is made of: the stretch of a
  bulb's edge from its 45 bulb to its 90 bulb, copied twice. Of one quarter of the line the two stretches it is
  copied from are red (the flat edge's next to the flat 90 bulb, and the same stretch of the bulb's upright copy
  next to the vertical bulb, which is a 90 bulb of that copy), and so is each copy on its way and where it ends
  (`across.half_line`): the first goes a quarter about the arm, the second a quarter about the upright, and they
  meet in the 45 bulb. (Before, the slide drew the ring the line runs on as a red circle and told the line as
  quarters about the arm and the upright, which hid what is copied; and the line itself was laid over that ring,
  so every bulb's line came out round. Now nothing is laid over a circle: the line's outline is the bulb's own
  edge.) A copy is stiff at its 90 end and gives way toward its 45 end. Where a bulb is not the same in the flat
  space and in the approach's upright space the two 45 ends do not fall on one place, and both are moved to the
  middle between them (each by at most 8 hundredths of the arm's length on the Basilica and the Rabbit, by 14 to
  27 on Twisted, in approach 3; see "Where the two halves meet" below). The thin red arm is the line the body is laid by  the approach's own space. The thin red arm is the line the body is laid by (`across._arm`), and the seam is the
  straight stretch between the two ends of `across.ring`. The menu of slide 2 is on the slide because the line
  ends at the vertical bulb, which stands where the approach put it; how the line is laid is the same in each.
- Slide 4 then does both operations to one vertical bulb, in the order of the slides: its side bulbs rotated a
  quarter about its spine (`Scene.piece`), then its own line across (`across.put` on the chain of the middle bulb
  and that bulb, the half about the arm first, then the half about the upright). The red lines of that step are
  the bulb's arm and upright as they stand in the upright copy (`across.surface`). Then both for every bulb, in
  the one last step: every other bulb's copy in the close picture (three rounds), back to the whole fractal, and
  the line across on the bulbs of the flat fractal and of what was stood upright (depth 2). (Before, there were
  two last steps: "every bulb", which gave the vertical bulbs alone, and "all round", which went back and brought
  the lines. A reader could not tell what the second was for, and the first did half of what its name said.)
- A bulb's spine is drawn, and the upright surface stands, where `lines.py` finds the line. For 42 bulbs of
  Twisted that line hooks at its ends, and measuring from it there is not possible; `wish.py` measures those bulbs
  from a line eased at the ends (`geo`: `line`) and lays what it measured onto the line as found (`shown`), by
  length along it.
- Slide 5 works a bulb's lines out. The middle bulb's spine joins its root (the point of its edge the formula
  leaves where it is: the point at angle 0) and its middle. Step 2 tries the straight stretch between them and takes it back through the
  formula, once round the bulbs of the cycle; step 3 shows what that settles on. `c3/frames.py` measures what the
  pictures' labels say: for the Basilica the stretch comes back onto itself, for the Rabbit it moves by 0.0015 and
  settles within 0.002 of the line of `lines.py`, for Twisted it comes back longer every round, wound round the
  middle, and there the line is read from the bulb's shape (`lines.warm_arm`). Step 4 is the arm. One round of the
  formula (as many iterations as the cycle has bulbs) lays the middle bulb onto itself twice over and takes its
  middle, 0, to one point v: 0 itself for the Basilica and the Rabbit, 0.124 + 0.041i for Twisted (the small dot
  of the picture). So a line from a point q of the edge to v, taken back once round the cycle (`lines.round_back`:
  a step back for each bulb of the cycle, the last one into the middle bulb, which gives two lines), is two lines
  that meet at the middle, and their other ends are the two points of the edge that one round takes to q. The
  line from the far end to v gives the arm, whose ends are the roots of the two 90 bulbs; the lines from those
  roots to v give the lines to the 45 bulbs. The slide plays this as it plays the spine: the line hops back from
  bulb to bulb of the cycle. Where v is 0 the line from the far end to v is the far half of the spine, so the arm
  is the formula's alone. For Twisted the lines to v are read from the bulb's shape, as its spine is
  (`lines.warm_way`: straight up the warmth, the bulb warmed at v). `c3/frames.py` measures the result against a
  line found another way and stops the build at more than 0.008 (`ARM_FIT`): for the Basilica the arm lies within
  0.0018 of the line u = 0 of `own.py` and the lines to the 45 bulbs within 0.0023, for the Rabbit 0.0048 and
  0.0029; for Twisted the arm lies within 0.0010 of the two ways straight up the warmth from its ends to the
  middle, and the lines to the 45 bulbs within 0.0015 (measured from 0.02 off the edge: in the necks the bulb is
  thinner than the grid can tell). On Twisted spine and arm cross at about 36 degrees, not at a right angle.
  (Before, the arm was drawn as the far half of the spine going over into the line u = 0 of `own.py`. That is
  the same line on the Basilica and the Rabbit. On Twisted `own.py`'s line, the smoothest map's and not the
  formula's, lies up to 0.040 beside the arm found here, with a hook at each end. The body of Twisted's lines
  across is still laid along `own.py`'s line: see "What is left open".) Every other spine is the middle
  bulb's taken back through the formula: each line of levels 1 to 9 lands on a line of the level before to within
  0.0023 (the script stops if it finds more than 0.004). The arms go with them: every step back takes a bulb's arm
  to the arms of the two bulbs that land on it, and step 6 draws every bulb's arm with its spine (the script
  prints how many arms each step back has, and they are as many as the spines).
- Slide 6 states the manual approach of slide 1 as a test for one point and runs it. The test has to be given each bulb's
  lines and has to be told which places belong to which bulb. The point it follows (`c4/frames.py`: `site`) is
  found for each way: in ways 2 and 3 it stands where the way stands its flat point up, and has to come back to
  that flat point when `lie.lay` lays it down. In those ways a bulb's own places are slid by different amounts, so
  a circle drawn on the flat plane does not stand up as a circle: the slide carries the sphere's true circle down
  with its middle (`rim`), and step 4's line says what is tested: the circle round the flat point. Step 6 brings in
  what the same test keeps round a bulb's arm and its upright: the lines across of the flat fractal's bulbs, bulb
  after bulb. Step 7 is the test once more, round the three lines of each vertical bulb: slide 4's last picture,
  with every bulb's vertical bulbs and line across. (Before, "once more" came first and showed the bulbs on bulbs
  without their lines across.)
- Slide 7 lets the point find the bulb and the line: the bulb straight under it, and one of that bulb's three
  lines. A point that part B's sphere test does not keep
  is rotated a quarter round that line (it lies down) and is asked again, with the bulb that is under it then.
  `c5/frames.py` follows three points that
  way and stops the build if they do not go as the slide says: the first lies down once, round the middle bulb's
  spine; the second twice, the second time round the spine of the bulb that was stood upright; the third, a point
  of the middle bulb's line across, is not kept round spines alone (`lie.kept` with `across` off) and comes down
  where `across.py` took its place from when the quarter about the middle bulb's arm is taken back
  (`lie.lay_across`), where part B's sphere test keeps it. Every picture carries the line across of each bulb
  whose vertical bulbs stand in it: the flat fractal's bulbs from the first picture on, the vertical bulb's as
  its own bulbs rise, the others' in the last step. On Twisted in approach 3 the first point can be read two
  ways: the vertical bulb was carried along as it is, and stands in the upright page where the middle bulb's own
  sheared copy stands too. `lie._once_way` takes the bulb's own place if part B's test keeps the point there, and
  the side bulb's otherwise (before, the own place always answered, and the point was lost). Its close pictures are seen from round
  to the side, so that a quarter circle shows as a curve and not from its edge. After the second point's first
  quarter circle the picture is copied and split into two side by side: the left one goes close to where the point
  was, the right one close to where it is now; for the second quarter circle the left one goes back to the wider
  picture. In ways 2 and 3 a point is slid
  as it lies down, so the way it is drawn along is the quarter circle with that slide added evenly (`_arc`): it ends
  where the test has the point.
- Slide 8 is that test for every point (`lie.py`). Run on a grid of space 0.006 apart (34 to 53 million points),
  about the spine alone (`lie.ACROSS = False`; with the line across: below), about 81 to 91% of the kept points never lie down (part B's shape), 9 to 19% lie down once (the vertical bulbs),
  about 0.1% twice (the bulbs on bulbs), and three times only for the Basilica: further rounds are smaller than
  the grid's points are apart. Of the places inside the manual approach's pieces of slide 4 the test keeps 100.0% for
  the Basilica, 99.8% for the Rabbit and 88.2% for Twisted, whose bulb spines bend sharply (in ways 2 and 3:
  96.9% and 93.7%, see the table above). The slide shows none of these numbers: the test is the standard, and the
  manual approach, put together by eye, is nothing to measure it against (`python slides/lie.py` and `ways_study.py`
  still print them). The slide's solids are drawn from those pieces, not from the grid, so for Twisted
  they show a little more than the test keeps. The page holds the shapes of every pair of choices.
  Still read from the flat fractal's tables, not found by a point itself: every bulb's three lines (slide 5) and
  which bulbs hang on a bulb's sides. And the test is not a step of squaring in space: the 2D formula is used on
  the flat plane only. That is what the later parts have to answer.
- Slide 8's two menus. The two choices made so far do not depend on each other: how the flat fractal is inflated
  (part B), which is what the test's first question asks about, and how a bulb is stood upright (slide 2), which
  is how a quarter is carried out. `cslide.py` keeps the shapes of
  every pair of their choices (`WAY2` in the slide's `slide_common.py`: a second menu beside `WAYS`; a pair is
  numbered (second choice - 1) * 3 + way, its shapes are `shapes_<k>w<n>.json`, and `--way n` makes them). A pair
  in way 2 or 3 is pared against the pair of the same inflation in way 1, not against the first pair. `c6/frames.py`
  takes the manual approach's pieces and changes one thing: how thick a solid is over each place of the flat
  grid. With the first inflation that is the place's distance to the edge; with another it is how high the counted shape of the
  inflation picked stands over the place (`optshape.field`, asked at every place of the grid), and a place the
  inflation keeps nothing over is left out. A copy is inflated like the part of the flat fractal it is a copy of,
  and so is a line across: that is the test, since a point lies down to the place it is a copy of and is asked
  part B's question there. Six of part B's twelve options are offered. Left out: the top point
  and the nearest point (their shapes go up without end, so the copies are slabs cut at the picture's height), the
  two that are found once and kept (they fall apart), and the pair across and the pair along (each falls apart on one
  fractal).
  With every inflation the bulbs of a step rise and the middle bulb's line across is rotated in; the other bulbs'
  lines come one after the other, the largest bulb's first. A piece on its way is another solid in every frame,
  and the page holds eighteen pairs for each fractal. The slide has no Custom (part B's options are counted for
  minutes). High is there for every pair: as tiles in the tool (`cslide.py c6 --tiles 1 --way N`); the page by
  itself holds finer solids for the first inflation only.
  (While part C had to fit one place of 256 MiB, the highest place was left out, only the first inflation played,
  and the other pairs had Standard alone. Part C now goes to twelve places, see "Building", and they are back; the
  first inflation's three pairs have the finest grid's tiles too, `cslide.py c6 K --tiles 4 --way N`.)
- Slide 8 also makes the part's choice (`CONCLUSION` in `c6/slide_common.py`): approach 3, the only one that
  stands every bulb upright on all three fractals with every inflation. From there on a slide stands bulbs
  upright by approach 3 (`APPROACH = 3` in its `frames.py`, set on the `Scene`) and has no menu for it; slide 1
  does the same. The tool
  carries the approach picked from slide to slide only among the slides that have the menu "Vertical bulbs".
- Slide 9 does it all for the Mandelbrot set, the flat shape part B's slide 10 inflates (`mset.py`: one more row
  of `base.py`'s table, on a coarser grid). Its bulbs cannot be told apart as the fractals' are, by wearing the
  shape down until it falls into pieces: they join at their roots with broad necks. So a bulb is the places of
  one period that hang together (`wish._own_bodies`, from `mset.back`), and its spine and partner points come
  from the pull of its cycle (`mlines.py`): the bulb is the part of the plane where the pull is smaller than 1,
  the spine is where the pull is a real number, from 1 (the root) through 0 (the middle) to -1 (the point
  opposite), and partner points are the two points of the edge whose pulls are mirror images. 62 bulbs have a
  spine of 0.012 or longer; 40 are long enough to be stood upright (`wish.LEAST_OWN`, set in a gap of the
  lengths so that the bulbs of one ring are all in or all out). The three approaches agree on this shape: no
  bulb is slid by more than a fortieth of its length or rotated by more than 0.6 degrees, so the slide has no
  menu for them. Its one menu is the inflation (`cslide.py`'s ways, as on part B's slide 10): `python
  slides/cslide.py c9 --way 2` and so on up to `--way 6`, then `python slides/cslide.py c9`. The first inflation
  has the finest grid's solids too (`cslide.py c9 --tiles 4`: 4 minutes and 3.8 GB; 24.2 million places in 2 080
  tiles, 8.6 MB): the round inflation is a distance, which any grid gives, where the other five are counts.
- The heart's line across (`mlines.top`). A round bulb's 90 bulbs hang a quarter round its edge from its root,
  where its edge is furthest from its spine. The heart is not round, and a quarter round its edge by the pull's
  angle is at 0.25 + 0.5i and 0.25 - 0.5i, close beside its cusp, where it is narrow; the line was first set
  there and came out as a small ring round the cusp. The heart's edge is furthest from its spine a third of the
  way round, at its top and bottom bulbs (the bulbs of three rounds, at -0.125 + 0.65i and -0.125 - 0.65i, the
  largest on its sides): those are its 90 bulbs, and its line across runs through them, as large as the heart is
  high. Its middle, where its own coordinates are 0, is at -0.153.
- Slide 10 ends the part on what is still missing. The bulbs stand in lines: on a bulb's sides, on top of it and
  under it, and across its middle (slide 1's line, drawn in every picture of the slide). The skin between the lines
  is bare, eight triangles to a bulb. The slide rotates more copies of the middle bulb with its side bulbs round its spine (`c8/frames.py`, `ROWS`:
  the shares of a quarter turn; by approach 3, where a copy past upright is slid and laid as its mirror image
  before upright is, `wish.Scene.stand`): four rows, eight, sixteen. More rows do not give bulbs all over the skin: the rows
  crowd at the spine's ends, the bulb gets a ridge for each, and with every angle the ridges are rings, part A's
  Lathe. The wish itself, small bulbs all over each bulb's skin, has no picture: nothing here makes one. How the
  bare triangles could be filled is part D's question.

A slide that went before told part B's two points put across a bulb's spine. It is gone: it gives something
upright only where the fractal mirrors itself across the line (the Basilica), and the bulb it gives is the same all
round its line, like a shape made on a lathe, not inflated.

The names of the bulbs, from slide 1 on. A bulb has three directions of its own: x along its spine, y along its
arm, z up. They are the bulb's, not the picture's: where the spine bends (Twisted) they bend with it. The
bulbs that hang on a bulb are named by the two directions they lie in: the flat bulbs are the **xy bulbs**, the
vertical bulbs (the same bulbs, stood upright over the spine) the **xz bulbs**, and the bulbs of the line across,
round the bulb across its spine, the **yz bulbs**. Slide 1 says so under its step 4; slides 8 to 10 name
them where they show the line, and part D uses the names throughout. Everywhere else parts A to C keep "flat bulbs"
and "vertical bulbs". A bulb of an edge is also named by degrees: 0 at an end of the spine, 90 over its middle, 45
halfway.

- The one rule (`across.py`). A bulb has three lines through its middle, at right angles: its
  spine (to its 0 bulbs), its arm (to its 90 bulbs, over and under its middle in the flat picture) and its
  upright. What stands beside one of them in the flat picture stands the same way all round it: it is rotated a
  quarter about it. About the spine: the whole flat page (the vertical bulbs). About the arm:
  what lies round a flat 90 bulb, out to the 45 bulbs. About the upright: what lies round an upright 90 bulb, out
  to the 45 bulbs. The spine takes the whole page because a quarter about it sends 0 bulbs to 0 bulbs and 90
  bulbs to 90 bulbs; a quarter about the arm or the upright would send a 0 bulb to where a 90 bulb stands, so
  each takes only its half of the way, and the halves meet in the 45 bulb: 90, 45, 90. That is one statement for
  the xy, xz and yz bulbs, and nothing in it names a bulb.
- How the line is laid (`across.surface`, `_lam3`, `_ups`, `pieces`). Nothing is laid over a circle. Each quarter
  of the line has two halves, which meet on the ray to the 45 bulb. The low half, next to the plate, is the flat
  bulb's own wedge between its arm and that ray, with the bulbs on its edge, rotated a quarter about the arm
  (`_lam3`): a place keeps how far it lies along the straight line between the two 90 bulbs, and what it has
  across from the arm goes up. The high half, next to the top, is the same wedge of the bulb's upright copy, as
  the picture's approach stands it, brought round the upright onto the arm's page (`_ups`): a place keeps its
  height, and lies as far along the arm's line as it stood from the upright along the copy's foot line. Where the
  spine is straight and the arm crosses it at right angles (the Basilica, the Rabbit) that is a quarter about the
  upright. Twisted's spine bends and its arm crosses it 41 degrees off: there the copy's bent page is unrolled
  onto the arm's. So the line's outline is the bulb's own edge from the 90 bulb to the 45 bulb, twice in each
  quarter: the heart's line comes out round because the heart's edge is, and no other does. A side bulb is set
  whole with all that hangs on it where its half lays its root, as large as the laid edge is against the flat one
  there (`SIZE`); the 45 bulb is set once. (Before, the arm was rotated about the spine by every angle and the
  edge was set on the ring its end draws, by the edge's own angle. That ring is a circle wherever an approach
  stands a bulb up without bending it, so every line came out round, whatever its bulb's edge is like; and two of
  the four quarters had to cross from one side's page to the other's inside each angle's page.)
- Where the two halves meet (`across._geom`: the seam; `_half`). The low half lays the ray to the 45 bulb in the
  flat space, the high half lays its own in the approach's upright space: two curves. They lie up to 0.08 apart
  on the Basilica's middle bulb and 0.065 on the Rabbit's (16 hundredths of the arm's length), and 0.11 and 0.20
  in the two kinds of quarter of Twisted's (29 and 54 hundredths: approach 3 stands Twisted's upright copy 0.246
  high over an arm 0.377 long, the arm's reach straight across the spine). Both rays are moved onto the middle
  between them, place by place by how far out it lies, and a half's other places by a share of that: none on the
  arm (the upright), all of it on the ray, eased. How thick the line is goes over the same way from the one
  half's measure to the other's. So next to the plate the line is the flat solid itself, rotated; at the top it
  is the upright copy itself; between them it goes over from the one space to the other. How the share runs
  between the arm and the ray is chosen, not derived.
- A bulb's own coordinates (`own.py`). The rule speaks of a bulb's spine, its arm, its middle and the angles of
  its edge. All of them are one thing: the bulb laid onto a round disc, with its root at 1, its far end at -1,
  the roots of its 90 bulbs at i and -i, and every bulb of its edge at the angle the formula's own count gives
  it (inside, the harmonic map with those values on the edge; such a map cannot fold: Rado, Kneser, Choquet).
  The spine is the disc's line from -1 to 1, the arm its line from -i to i (a curve in the flat picture, for a
  bulb that is not round), the middle its centre. These are not tables made beside the formula: for the
  Basilica and the Rabbit one round of z squared plus c squares a bulb's own coordinates (off by 0.0014 and
  0.0019 of the disc's radius on average) and a step onto the middle bulb keeps them (`own.check_square`,
  `own.check_step`). So what the test looks up is the 2D formula's own count of a bulb, read from the flat
  fractal first; slide 5 shows the arm coming from the spine that way.
- Every bulb, the small ones too (`own.chart`, `own._pulled`; `across.put_all`, `across.bulbs_of`). A bulb's own
  coordinates are read from the grid where the grid shows the bulbs over and under its middle. Of the bulbs with
  a spine 0.05 long or longer that held for 7 of the Basilica's 19, 9 of the Rabbit's 41, 10 of Twisted's 71 and
  2 of the Mandelbrot set's 11: the 90 bulbs of a bulb 0.05 long are 3 to 4 steps of the grid long. The other
  bulbs get their coordinates the way the formula gives them: its own steps lay a small bulb onto a bigger one
  that is charted, and a place has the coordinate of the place the steps take it to, rotated so that the bulb's
  root is at 1 (`_pulled`: at most 80 steps, and at least four fifths of the bulb's places have to land on the
  bigger bulb's own). So now every bulb that long has its line: 19 of 19, 41 of 41, 71 of 71 and 11 of 11. A
  picture of a whole fractal draws the line on those bulbs and on the bulbs that long of the upright copies of
  the spine's bulbs (31 lines on the Basilica, 63 on the Rabbit, 101 on Twisted, 19 on the Mandelbrot set), and
  leaves out side bulbs of fewer than ten places of the grid: smaller ones could not be seen. No bulb that long
  stands deeper than that: a bulb whose family holds a bulb with a spine 0.05 long is a bulb of the spine, and
  no chain of three bulbs ends in one. A bulb of an upright copy has its line the same way inside that copy.
  Approach 1 says nothing of a line across; there the tables are read through approach 3's.
- Three pages, and why the test's quarters follow each other as they do. A bulb has three pages through its
  middle: the flat one (xy), the one through its spine and straight up (xz), the one through its arm and
  straight up (yz). Where two pages cross they hold the same places. The xz page crosses the flat page along the
  spine: it is the flat page rotated a quarter about the spine. The yz page crosses the flat page along the arm
  and the xz page along the upright: next to the plate it is the flat page rotated about the arm, next to the
  top the xz page rotated about the upright, and the two halves meet at 45 degrees. A point of space lies in one
  page of a bulb at a time. Taken back the quarter of that page it comes down over the flat picture beside that
  bulb, and only what hangs on the bulb there was carried round with the page. That gives the order of the
  quarters, with nothing set by hand: after a quarter about the spine of a bulb, the next is about a bulb of
  that bulb's family, not the bulb again; after a quarter about an arm or an upright the point has come down
  over a side bulb of the line (next: that bulb or one that hangs on it) or over the bulb's own body (next:
  none). No bulb comes twice, and every chain of quarters ends by itself. (Before, the test only forbade two
  lines of the same bulb running, a condition found by trying.)
- The body of the line (`across._laid`, `across.pieces`). The body the bulbs stand on is the bulb's own solid
  between the arm and the ray to the 45 bulb, laid by the same placing as the edge: its middle surface as above,
  and a place's height out of that surface as its half has it (the flat solid's thickness, rotated with it; the
  upright copy's own thickness), going over to the mean of the two on the ray. Each half's placing is one to one
  (a shear along the arm's line; the approach's own standing), and the seam's share is added evenly. Turned
  round, the same placing says for a point of space which place of the body stands there, at which height
  (`across.back`: the half's own placing turned round, and the seam's share undone in at most six steps, each
  from where the last one came down).
- Where the body begins (`FIN_FROM`, `FIN_FULL`, `_grown`, `_laid`). Near the bulb's middle the body is no shape
  of its own: on a round bulb it lies inside the flat bulb's and the upright bulb's solids as far out as 0.58 of
  the arm. Its places are laid from the middle out all the same, and its height grows from nothing at 0.2 to all
  of it at 0.4 (a smooth step; `back` divides by the same share), but it is never thinner than the plate the
  solids are while they are flat. So in the step that shows the three pages as plates (slide 1's step 4) the line
  is the third plate through the bulb's middle, and it thins away to nothing there as the solids swell. (Before,
  its places began at 0.2, and the plate had a jagged notch round the middle.)
- A high half is drawn from even places (`across._even`, approach 3). A piece's surface for the 3D view is made of
  patches between places of the grid. A low half takes the flat bulb's own places, which it only rotates. A high
  half is the upright copy's, and approach 3 stands places that are neighbours in the flat bulb ten and twenty
  times as far apart where the arms run close together (Twisted: along most of the spine). Patches between those
  were splinters, the 3D view left out the ones at the cut between the two halves, and the line showed walls and
  steps there, worst in the plates of slide 1's step 4. Now the half is drawn from places that lie evenly in the
  upright copy's own page: for each, the flat place whose copy stands there (the arm that stands there and the
  share of it that is so high, `arms.places`), laid as before, and set to the place of the page it was found from
  (`across._stand`'s `page`), not to where the way back from the flat place comes out (0.2 grid steps beside it at
  the median, 5 to 22 at most where the arms run closest). The same surface from places that suit it: of the 800 patches of the high halves of
  Twisted's middle bulb one is left out where eleven were, and 99 in 100 are under 25 grid steps long where they
  were under 50. `Scene.graft(anywhere=True)` draws it; a piece put elsewhere is no longer judged by the upright page
  of the bulb it is drawn on (`Scene._mesh`: that page's folded patches were left out of the low halves too).
- The two halves of a quarter are one surface (`_fin_part`, `_laid`, `OVER_ROOM`, `OPEN_FROM`;
  `wish.Scene.graft`: `on`). The half about the arm and the half about the upright are two pieces, cut on the 45
  bulb's page. Both lay a place of that page at the same spot: the seam is the one place both rays are moved
  to. They still showed a hairline
  there, a jagged crack on a large bulb: a piece of the 3D view ended in a wall. The ring of places just outside
  a piece came to the piece's `where` with the height 0, so at the cut each half's surface dived to its middle
  sheet over one patch (nine to fifteen places of the grid), and the wall's shading flickered against the other
  half. Now a piece is told which places next to it are the bulb's own (`graft(on=...)`): they keep their
  heights, and the surface ends open, not in a wall. Both halves end ON the seam: a patch that reaches across
  the cut has its places past the cut laid on the seam itself, as far out as they lie, on the seam's own side
  there (`_laid`; the seam's tables `M` and `F` of `_geom`), and a piece holds no place past its cut except near
  the bulb's middle, where the body has no height of its own. (Until 15 Dec each half went on past the cut, two
  places of the grid and half a patch, as the other half's surface, drawn from its own places. The two surfaces
  of patches did not fall on each other: on Twisted each showed through the other in splinters along the
  cuts of a line.) While a half is on its way round
  (slide 1's step 4) its cut is closed, and opens over the last tenth of the way.
- What the lines cost a page (`across.FIN_MESH`). A line is eight pieces of its bulb's own body and 20 to 60 side
  bulbs; the bodies were nine tenths of the bytes. A body is smooth, so the 3D view's surface of it is made from
  every third of the places a side bulb's is made from (`Scene.graft`'s `mesh`: every ninth place of the grid at
  Standard, every third at High), a ninth of the places. (That third was first handed to `graft` as the piece's
  size, as if the body were laid a third as large. `Scene._mesh` calls a patch torn when it is ten times as long
  as its piece's places lie apart, and leaves it out; by a size three times too small it left out a tenth of a
  body's patches, the long ones where the body is steep: holes along the crest that looked like teeth. The
  mesh is now its own argument and no patch of a body is left out.) A piece on its way round is another solid in every
  frame: only one bulb's line is rotated in (the middle bulb's on slides 1, 3 and 8, a vertical bulb's on slide 4, the heart's on slide 9), and
  the other bulbs' lines then appear where they stand, the largest bulb's first; on slides 3, 4 and 6 all of
  them come that way. On slide 1 the
  lines swell with the rest, in eight levels (`SWELL_LEVELS`), on a coarser surface while they do. The lines are
  worked out on the grid four times as fine as well (Highest). Which bulbs get a line is counted on the grid, and
  the finer grid tells more small bulbs apart and numbers them otherwise: left to itself it lays other lines than
  the pictures show (a first try without what follows also ran out of the machine's memory). So the count of the
  pictures' grid is kept and followed: `across.bulbs_of` writes where each bulb with a line lies
  (`cache/across_<k>_w<way>_<least>_<depth>.json`: the ends and the middle of its spine, and the spine's length),
  and on the finer grid it takes, for each kept bulb in the kept order, the bulb whose spine has those places
  within half the spine's length (`PIN_NEAR`). It stops if a bulb is not found; none was (31, 63 and 101 lines on
  Basilica, Rabbit and Twisted, those of the upright copies counted). Highest then shows the lines High shows, in
  the same places, finer. A fractal's frames with their lines take 4.3 to 11.2 GB to work out (Twisted on slide 4
  the most, 11.1 to 11.2 GB in each approach; the machine has 13) and one to seventeen minutes; they are run one at a
  time.
- The test with the three lines, measured (`lie.kept`, `across.back`; approach 3, eight bulbs with a line of each
  shape). Places inside the drawn pieces of the lines, at 0.85 of each piece's height. Of the places of the side
  bulbs the test keeps every one: 18 914 of 18 914 for the Basilica, 32 510 of 32 510 for the Rabbit, 36 566 of
  36 566 for Twisted, 27 918 of 27 918 for the Mandelbrot set. Of the places of the bodies it keeps 37 342 of
  37 500 (Basilica, 99.6%), 38 280 of 38 400 (Rabbit, 99.7%), 37 317 of 38 400 (Twisted, 97.2%) and 36 730 of
  36 732 (Mandelbrot set). Taken back, a place of a drawn body returns its own plate place and height
  within 1.5 steps of the grid for 22 013 of 22 364 places (Basilica), 23 534 of 24 060 (Rabbit), 18 209 of 20 944
  (Twisted, 87%) and 24 508 of 24 508 (Mandelbrot set). The bodies' misses came with the line as the bulb's own
  wedges (while it was laid over a ring the test kept every place): where a body's placing lies over itself
  (next) a point has two places it could be the copy of, and on Twisted a high half is now drawn a little beside
  where the way back looks for it (the bullet on even places, above).
- Places of a body over another, measured on each half's placing (the sign of its volume element, place by
  place, from 0.22 of the way out along the arm), on every bulb with a spine 0.05 long or longer: 7 of 157 724
  places on the Basilica's 19 bulbs, 79 of 339 396 on the Rabbit's 41, 0 of 91 520 on the Mandelbrot set's 11, and 5 950 of 586 074 on Twisted's 71 (130 to 170 of 8 250 on each of its
  bulbs: 1 in 100). Twisted's are in the high halves: they are the folds of approach 3's own upright copy (above:
  where the arms run close together a row of places comes to lie folded over itself), which the line across takes
  over with the copy's wedge. They lie in the line's own page, one layer on another at the same depth, and the
  surface the 3D view draws, made from even places of that page, does not have them. (While the line was laid
  over a ring, 4 of two million places lay over others.)

What is left open in part C, said plainly. (1) How the two halves of a quarter of a line across are brought
together on the ray to the 45 bulb is chosen, not derived: both rays are moved onto the middle between them, and
a half's other places by an eased share of that. On the Basilica and the Rabbit the rays lie close and nothing
shows. On Twisted, where approach 3's upright space is far from the flat one, the body of a line is uneven
there when swollen (soft dents and ridges along the seam), the placing lies over itself for 1 in 100 places of a
body, and the test keeps 97.3% of a body's places, not all (above). (2) Approach 3 itself stretches Twisted's
upright copies where the arms run close together (above): one sheet, with patches up to 23 grid steps long. (3) A bulb with a spine
shorter than 0.05 gets no line in a picture of a whole fractal: its side bulbs would be under ten places of the
grid. (4) Highest is there where a shape is worked out on the finer grid from the start: slides 1 to 7, the
first inflation of slides 8 and 9, and slide 10. The other five inflations of slide 8 and of slide 9 (the
Mandelbrot set) stand on shapes that are counted on the pictures' grid (as part B's slides 7 to 10), and no finer
count is made: there the menu's last choice is greyed, and "Sharpen this view" is what goes finer. (The
Mandelbrot set's Highest failed at first: `mset.py` laid its grid out in a fixed number of places, so on the finer
grid it held a quarter of the shape each way, the middle of the heart alone; that is one body, and `wish._tree`
stopped on an empty list of neighbours. The grid now follows `base.GRID`: 5696 by 4913 places.) On slide 10 the finest tiles come in from eight times nearer
than the slide's own eye, not six: seven copies of its middle bulb lie in one another (see "The tiles"). (5) Part D's four slides still stand
on the line as it was first made (next). (6) Done: on Twisted the body of a line across was laid along the line u = 0 of the bulb's own coordinates (`own.py`), up to 0.040 units beside the arm that slide 5 works out from the formula. It is now laid along that arm itself (`across._arms`: the net's arm between the roots of the two 90 bulbs, the line slide 1 draws), and the bulb's own coordinates are read so that a quarter round is ON the arm at every distance from the middle (`across._arm_lams`, `_own`). (The heart of the Mandelbrot set: its line across was pressed thin
beside the cusp while it lay there; through the top and bottom bulbs it is not, and no place of its body lies
over another. Its vertical bulb is the heart rotated a quarter about the x-axis, the part in front of the cusp
too: a spine is carried on straight past its ends, `wish.EXT`, so those places have a place of the line under
them. Measured: a flat place x + iy of the heart stands over x at the height y, for x up to 0.37.)

The line across was first made by hand, on one bulb of each fractal (`skin.put_yz`), with the same two halves:
part D's slides still stand on that line and are to be made anew on this one. The bullets below tell how it was
made.

- The first line: 90, 45, 90 (`skin.yz_parts`, `skin.put_yz`, `skin.where_yz`, `skin.yz_line`). The xz bulb and
  the xy bulb at the two ends of the seam are the same bulb, the one over the middle of the spine (at 90 degrees),
  once stood upright and once flat. So the bulb halfway along the line is the one halfway round a quarter of the
  edge (at 45), and from it to either end the line is what the flat fractal has between its 45 bulb and its 90
  bulb. The copy is made of the solid itself: of each quarter the wedge of the swollen bulb between its middle,
  its 45 bulb and its 90 bulb, with the bulbs on the edge from the 45 bulb to the 90 bulb. The wedges are stood
  upright, rotated a quarter round and laid as the bullets below say, which puts each between an xz bulb and
  the 45 bulb beside it. Then those wedges once more, flipped over (half a rotation about the line from the
  middle of the cut through the 45 bulb): between the 45 bulb and the xy bulb. Each quarter of the cut takes its
  wedge from its own quarter of the flat bulb. The bulbs that hang at
  the 90 bulb's own root are left out (`ROOT_NEAR`: on the Twisted fractal a root is a whirl of several bulbs
  whose roots lie a little apart; the line's two ends have them already). Before, the line was the whole quarter
  of the edge, from the 90 bulb to the end of the spine (90 to 0). Part D's slides 3 and 4 still stand on that line
  (`skin.put`, `skin.first_at`, the lofts) and are to be made anew on this one.
- The first line near the plate: the bulb's own arms (`skin.inner`, `skin._frame`). On the plate the line is in
  xy space, where the way from an xy bulb's root into the bulb is the bulb's own: its arm, found as `lines.py`
  finds a bent spine (the bulb's edge is held cold, the bulb is warmed at its middle, and the way goes from the
  root straight up the warmth). On the Basilica and the Rabbit that is the straight way across the spine. On the
  Twisted fractal it runs along the horn that ends in the xy bulb, 0.396 long where the straight way is 0.377,
  and meets the spine at its middle at 37 degrees, not square to it. At the height of the xz bulbs' roots the
  line is in xz space: straight, square to the spine, through the middle. Between: by the height, as a share of
  that height, squared. (The line before this one left each xy bulb square to the spine, at that bulb's own place
  along the spine; on the Twisted fractal that straight way leaves the flat bulb, and did not follow its shape.)
- The first line is the original solid (`skin._wedges`, `skin.yz_fit`, `skin.yz_parts`, `skin.where_yz`). A
  wedge is the part of a quarter between the straight lines from the bulb's middle M to the 90 bulb's root R
  and to the 45 bulb's root Q, as the flat solid is swollen there: its own edge with every notch, its own
  facets, its own heights. M goes to the middle of the cut, R to the xz bulb's root (flipped over: to the xy
  bulb's root), Q onto the cut's diagonal: the 45 bulb stands on it, once; the red line is the edge's own
  points, with a corner at the 45 bulb. Side bulbs are not warped: each goes
  whole to its root's place on the laid edge. The wedges are laid as many times as thick as their flat sides
  are made larger (the root of it, 1.03 on the Basilica; one number for the whole line, so that the halves fit).
  On its way the line is three solids: the four wedges as they are, the two wedges of the spine's far end
  flipped over, and the two of its root end. Each is closed at its cuts: the body's places a little past a side
  of its wedges are laid on the side, as the face of the cut (`skin._yz_side`, `CUT_FULL`, `CAP_SLOPE`).
  Where the line lies at its end (the last frame, and what Sharpen and the finer solids show) its body is drawn
  once more as ONE solid (`skin.yz_fold`), so that nothing shows where two wedges meet: there is no edge there.
  A wedge laid as it is is drawn from its own places of the grid. Its mirror image is drawn from the grid's
  places on the far side of the 45 bulb's ray: the place M + c u + b (Q - M) goes where the flipped wedge has
  the wedge's place M + c (R - M) + b (Q - M), as high as the flat solid stands over that place. On the ray
  (c = 0) both are the same place, so the surface goes on across it; u is the same ray for the two quarters of
  an end of the spine, so the surface goes on along the arms too. The places such a mirror image is drawn from
  need not be the body's own (on the Twisted fractal the body is too narrow there): `wish.Scene.graft` takes
  them as they are (`anywhere`) and gives every patch the body's colour. While a view is sharpened the mirror
  images get their heights from a grid as fine as the wedges' own. The side bulbs are pieces of their own.
  (Two tries before this left a faint dotted line along the diagonals in the 3D view: two pieces that end on
  one line, and two pieces that lie over each other a little way.)
  (Before the wedges, the copy's body was a stand-in: every place laid by an angle of the edge and a share of
  the way out, into a rim evened out over the four quarters, as thick as a place lay from that rim. It came out
  smooth and round, unlike the other two copies.)
- The first line lies in two spaces (`skin._yz_base`, `skin._yz_up`, `skin._yz_lay`; `wish.upright`). The xz
  bulb and the xy bulb it joins are one bulb in two spaces: the xy bulb hangs in the flat fractal's own space,
  the xz bulb in the warped space of the xz copy, where approach 3 has moved the bulb's parts so that the bulbs
  over and under the middle stand over the middle of the spine. Each half of a quarter is laid in the space of
  the bulb it ends at. From the xz bulb to the 45 bulb: as the xz copy has it. A place of the wedge lies where
  approach 3 puts it when the bulb is stood upright (`wish.upright`: the plate place, and where it stands in
  the xz copy), rotated a quarter round the upright through the xz bulb's root, so the line leaves the xz bulb
  as the xz copy's own edge does. From the 45 bulb to the xy bulb: as the flat fractal has it. The wedge is
  rotated up about the arm as it is, so the line leaves the xy bulb as the flat edge does. The halves meet on
  the straight line from the middle of the cut to the 45 bulb's place: on the cut's diagonal, as far out
  against the xz bulb's root as the xz copy has Q against R. Each half is moved onto that line by a share:
  nothing on its ray to R, all on its ray to Q, eased between (a smooth step of b / (a + b), where the place is
  M + a (R - M) + b (Q - M)). So next to its 90 bulb each half is exactly its own space's, and the four 45 bulbs
  of a cut stand alike. On the Basilica the two spaces are the same (either half is opened from 41.5 to 45
  degrees, no place moved more than 0.031, and none lies more than 0.003 from where it lay before), on the
  Rabbit nearly (0.039; 0.005).
  On the Twisted fractal they differ much: the flat bulb is an S (its 45 roots 0.42 and 0.28 from the middle,
  in turn; the wedges' angles at M 34.0 and 32.4 degrees), the xz copy nearly its own mirror image (all four
  0.25 from the middle, 56 to 59 degrees up from the arm). The cut is 0.401 wide to a side and 0.298 high; its
  45 bulbs now stand 0.24 out and 0.18 high in all four quarters, 0.27 from the xz bulb's root and 0.24 from
  the xy bulb's. (Before, both halves were the flat wedge laid as it is, opened to the diagonal: on the
  Twisted fractal the 45 bulbs stood 0.39 and 0.25 from the cut's middle (now all four 0.30), the line's two
  sides were unlike each other, and its
  upper half was unlike the xz copy it starts from.) The flip of the second copy (half a rotation about the
  line through the 45 bulb) also takes it from the one space to the other, evenly eased. What is left of the
  xz copy's own unevenness shows in the upper halves: on the Twisted fractal that copy folds a little beside
  the xz bulb on one side, and the line has the same crease there.
- The first line ends in the flat bulb's own horn (`skin.inner`: `centred`; `skin._arm_at`; `skin._yz_lay`, `'arm'` of `skin._yz_base`). Where the line reaches the plate at an xy bulb it is the flat bulb there, rotated a quarter about the horn that ends in that bulb. The half that ends at the xy bulb is laid by the straight line from the bulb's middle to the xy bulb's root; on the Twisted fractal the horn's middle lies up to 0.03 beside that line and is hooked at the root, so the line's end stood beside the flat horn by as much as the horn is wide. Now (1) the bulb's arm runs along the middle of the horn (the places as far from the edge on either side), into the root along the hook; (2) the half is sheared along the straight line so that the arm's places lie on the arms' line; (3) the horn's own places (wholly from 0.88 of the arm's length on) are laid by the arm alone: as far along as the arm's nearest place, as high as they lie off it. On the Twisted fractal those places are within 0.001 of the flat horn rotated a quarter about its middle (before: 0.02 to 0.04). Basilica and Rabbit are as they were (their arms are straight; places move by 0.001).

The test as one formula for space (`formula.py`; worked out after slides 1 to 8, shown on no slide yet). The test
looks up every bulb's three lines and which bulb hangs on which. The formula names the three lines of one bulb
alone, the middle bulb (the bulb that holds 0), and reaches every other bulb by itself.

- Why one bulb is enough. One step of z*z + c takes every bulb onto the next bulb of its chain, one to one, and
  with it the bulb's spine, arm and upright onto the next bulb's. The middle bulb is the only bulb the step folds
  double: its spine and its arm both go onto the next bulb's spine, its two lines at 45 degrees onto the next
  bulb's arm. So every bulb's lines are the middle bulb's, taken back through the formula, and a point that is
  followed forward comes over the middle bulb by itself. The quarter the test makes about the line of the bulb
  under the point is then made there, about the middle bulb's line. Nothing says which bulb is under a point.
- What says where the lines are, all from the path of 0 under the flat formula (`spine`, `spine_dir`, `root`,
  `arm_end`, `meet`). With p the length of the cycle and z_j the place of 0 after j steps, one round of the cycle
  is z -> z_p + D z*z near 0, with D = 2 z_1 * 2 z_2 * ... * 2 z_(p-1). (1) The root: the place the round leaves
  where it is, f^p(w) = w. It is the end of the test's own line to 16 digits on all three fractals. Newton's
  method is started from e / |D| (e = conj(D) / |D|) and from 30 places along e, and the root is the answer
  nearest 0 that does not draw its neighbourhood in and lies within 45 degrees of e: started from e / |D| alone
  it lands on the bulb's own drawing-in point when c is near the edge of its bulb of the set (c = -0.76 gave
  -0.6; the root is -0.505). (2) A: how far the arm reaches. The round takes the arm's ends to the spine's far
  end, f^p(w) = -root, found the same way along i e (the Basilica 0.5216, the Rabbit 0.4098). (3) q: how many
  bulbs meet at the root, p over the root's own cycle length (the Basilica 2, the Rabbit 3, Twisted 4; 1 where
  the middle bulb hangs on nothing of its cycle, the Airplane). The same q bulbs meet at the arm's ends: the
  round lays an end's neighbourhood onto the root's without folding it. (4) The spine, next.
- The spine is the bulb's own straight line, and in the plane it is bent (`spine`, `_layout`). Laid out as a
  round disc, its middle 0 at the disc's middle and its root at 1, the bulb has the disc's straight line from
  -1 to 1 for its spine; the tool's spine (`lines.py`, by warmth) is the same line. It is a straight line of the
  plane only for a c on the real line. Where c is the centre of its bulb of the Mandelbrot set (0 comes back to
  0, z_p = 0: the Basilica, the Rabbit) the spine leaves 0 along e and bends little: the Rabbit's lies 0.010 off
  the straight line along e at most. Where c is off the centre it leaves 0 in another direction and bends much.
  Twisted's c is off the centre (one round draws in by 0.816 at its cycle, not by 0): its spine leaves 0 at
  133.17 degrees (the tool's spine: 133.00), where e points to 77.63 and the root lies at 92.64, it is 0.6835
  long to a root 0.5297 away, and it lies 0.35 off its own direction at 0. e moves the wrong way as c leaves
  the centre: along the way from c = 0.2819 + 0.5301i to Twisted, e goes from 92.5 to 77.6 degrees and the
  spine's direction from 92.9 to 133.2.
  How the spine is found from c. On the disc one round is b(w) = M(w*w), M a turn of the disc onto itself that
  the draw-in mu alone names (b is the round's model u (u + mu) / (1 + conj(mu) u) seen from its folding
  point). F lays the disc onto the bulb, F(b(w)) = round(F(w)). Next to the drawing-in point F is known: disc
  and plane are both drawn in by mu there, so the path of 0 in the plane over the path of 0 on the disc gives
  how F stretches, and the same rule taken twice over how it bends (for a centre: F stretches by 1 / D at 0 and
  does not bend). A place t of the disc's straight line is taken round after round on the disc until it lies
  next to the drawing-in point, and F(t) is the place of the plane the same rounds take to F's place there
  (Newton's method, from the place found for the t before). Checked against the tool's spine for three
  fractals off the centre, the furthest a place of one spine lies from the other: Twisted 0.0002,
  c = 0.26845 + 0.54255i 0.0009, c = -0.1 + 0.75i 0.0001. A first way, through the places the round takes back
  to 0 (they lie beside the spine, and F's stretch and bend there carry them onto it), came within 0.0015,
  0.0010 and 0.0006 and bent sharply at 0 where mu is near the real line's plus side (c = -0.1238 + 0.70i:
  7 degrees a step); it is not kept.
  Where c lies on the edge of its bulb of the set and off the real line (the Fat rabbit: one round draws in by
  less than 1 in 200) the bulb has no drawing-in point to start from. There the path of 0 itself runs along
  the spine to the root, and the spine is taken through the places 0 comes to. Nothing checks that case: the
  tool's test does not run there.
- On the edge between two bulbs of the set (San Marco, c = -0.75; the Fat rabbit, c = -0.125 + 0.649519i) the path
  of 0 creeps to its cycle and never settles: `period` found no cycle there (0 was not back within a millionth
  after 4000 steps). It now follows the path fifty times longer and takes the first count after which 0 is back a
  hundred times nearer than after any shorter one (San Marco 2, the Fat rabbit 3), and `root` asks for the root
  by its own shorter cycle, where Newton's method finds it to the last digit (San Marco: L = 0.5, q = 2). The
  tool's test does not run for such a c (`lines.cycle` wants the path settled to ten digits after 6000 steps),
  and not for c = -0.76 either ("no root"): there the formula has nothing to be measured against.
- The step, for a point (z, h), h with its sign. x is how far along the spine z's nearest place of the spine is
  from 0, y how far z is from the spine, to its left (`Chart`); where the spine is straight that is
  x + iy = z * conj(e). First the point lies down. The smallest of |x|, |y|, |h| says which of the middle bulb's
  three pages it stands beside. |h| smallest, the flat page: it stays. |y| smallest, the upright page: a
  quarter about the spine, (x, y, h) <- (x, -h, y). |x| smallest, the page across: a quarter about the arm,
  (x, y, h) <- (h, y, -x), where |y| >= |h|, and the quarter that lays the point onto the same side of the
  arm, (x, y, h) <- (-y, -h, x), where |h| > |y| (version 1: (y, -h, -x); "The formula for space, version 4"). The point's new flat place is the spine's place x along it and y to its left: about a bent
  spine this is the plain quarter about the bent line, the test's approach 1 for the middle bulb. Then one step
  of part B's formula, its first pick (`picks.py`, "the furthest point"): (w, k) = (z*z, |h| * (2 |z| + |h|)),
  k a size (version 1 kept h's sign); the point (w, k) is given the length |z|^2 + h^2 along its line through 0
  (version 5: "The formula for space, version 5"), and then z <- w + c, h <- k. That was step 2 until version 5;
  it is the square of the sphere now, and a c with one bulb alone, or with none, is folded about the real line
  again ("The formula for space, version 6"). Since version 7 step 2 adds c(w), the c of c's family at the
  point's weight ("The formula for space, version 7"). A point is kept if it never leaves the ball of
  radius 4. On the flat page the
  formula is z*z + c: of 90 601 places of the Basilica's plane none is kept differently.
- Where a quarter ends (`partings`, `Piece`, `_kept_piece`): at the lines that part the middle bulb from what
  hangs on its ends. The rule before this one (the next point) ended a quarter at straight lines 180/q degrees
  from its line, seen from the line's end. That made the fractals differ in kind. For q = 2 the angle is 90
  degrees and the rule ends nothing: the Basilica and San Marco were folded everywhere and carried bulbs all
  along the upright page and the page across. For the Rabbit (60 degrees) and Twisted (45) the straight lines
  ran through what hangs on the middle bulb itself: the Rabbit's page across was a bare eight-sided shape,
  Twisted's a bare four-sided one. Folding everywhere is not the way out. Tried (all of space laid down about
  the straight line through the root): the Rabbit's three pages are then whole copies of the flat page, and its
  skin is dust. A quarter fits the flat part beside it only where the flat picture is the same on both sides of
  the line the quarter is made about; that holds for the Basilica's whole picture and for the Rabbit's middle
  bulb with what hangs on it, not for the Rabbit's whole picture. So a quarter needs an end, and the fractal
  has one of its own. Between two bulbs that meet at an end a way leads out of the fractal, and the line of
  steepest climb from it runs out to the far distance and crosses no bulb (an external ray). The two such lines
  next to the middle bulb at each of its four ends (the root, the far end, the arm's two ends) part the plane:
  the middle bulb's own piece, the bulb with all that hangs on it between its ends, and what hangs on each end.
  `partings` finds them from c alone: the ways out on a small circle about the root, each taken nearer the root
  by the round taken back, the climb, and for the arm's ends the far end's lines taken back through one round.
  `Piece` keeps the cut plane as two maps of 2048 by 2048 places. A quarter is made where the point's own flat
  place, the place it is laid onto and the way to that place (two places on it) lie on the middle bulb's side:
  about the spine, beyond neither end of the spine (what hangs on the arm's ends stands up with the bulb);
  about the arm and the upright, beyond none of the four ends (the rotated quarter is cut at 45 degrees either
  side of the arm, and of what hangs on an end only a slice would fall inside). Where two bulbs meet at each end
  of a straight spine nothing hangs off the line, and the rule of the next two points stays. The Rabbit and
  Twisted now carry their bulbs along both pages as the Basilica does.
- A quarter is made only where the place it lays the point onto is measured back as that place (`SAME`). Twisted's
  bulbs wind into the points where they meet, and its spine with them. A point high above such an end was laid
  down far to the side of the spine, onto a place that another part of the spine is nearer to: blades stood
  over the roots (how far the solid reaches up, on a coarse grid after 20 steps: 0.85 with them, 0.35
  without). The place is measured again, and the quarter is made if x and y come back within 0.01.
- The page across is opened (`opening`, `opened`). The page across is the flat page's quarter about the arm, used
  four times: 45 degrees either side of the arm. The bulb half way round from the arm's end to the root (the
  round takes its place to the arm's end; `hang`) does not hang at 45 degrees of the flat page: at 48.55
  degrees from the spine on the Basilica, 59.12 on San Marco, 51.13 on the Rabbit. A quarter rotated as it is
  held that bulb and 3.55 (14.12, 6.13) degrees more, and the page across showed it twice, either side of each
  diagonal. The angle phi between a laid-down place and the arm now becomes phi - D t t (3 - 2t), t = phi / 45,
  D the angle that puts the bulb on the diagonal (another D on the far side of the arm, for the bulb between
  the arm's end and the far end), times 1 - |h| / |x| of the laid-down point, so that nothing changes where the
  page across's part of space meets its neighbours. Nothing is opened on the arm itself: opened by the same
  share at every angle instead, San Marco's bulbs on the arm's ends came out 46 hundredths wider. Where the
  arm's end does not lie square to the spine the opening is made less, and none from 15 degrees off (Twisted:
  53 degrees from the spine instead of 90). The Basilica's page across against the test: 0.920 before, 0.948
  now.
- Beyond the 45 bulb's place the opening follows that bulb (`seam`, `_along`, `Opening`). The diagonal of the page
  across is where the quarter about the arm and the quarter about the upright meet: each shows the flat page up
  to one line, the other shows the same again, mirrored. With one D for every distance from 0 that line is the
  straight line from 0 through the bulb's place. The bulb does not stand along it: the Basilica's leans 4 degrees
  towards the arm (its place lies at 48.55 degrees from the spine, its far end at 49.5). So the far end, and the
  small bulb on it, lay on one side of the line and came twice: one bulb with two ends side by side, split along
  the diagonal. The bulb's own spine is the line one round takes onto the arm's line (as the arm is the line a
  round takes onto the spine): `seam` follows it outwards from the bulb's place by Newton's method, each place
  from the one before. `Opening` holds D for every distance from 0 (65 values, 0.025 apart, to 1.6): the one
  number up to the bulb's place, beyond it 45 less the angle at which that line lies at that distance, 20 degrees
  at most (the Basilica: 3.55 at 0.51 from 0, 4.9 at 0.6, 7.9 at 0.8). Only where a bulb stands in line at the
  bulb's place (q even: two or four bulbs meet at an end); where three or five meet, the one number stays.
  The Basilica's 45 bulb then has one far end with one small bulb on it, on the diagonal. For c = -1.3107 (a
  cycle of 4) the chain of bulbs on the 45 bulb's far end came as two chains that parted; it is one. San
  Marco's bulb stood nearly along the straight line already (D 14.12 at its place, 13.4 to 14.4 beyond).
  Against the test the Basilica's numbers stay: the pages as before, space 0.841 (0.840), kept besides 0.180
  (0.182). For c = 0.2819 + 0.5301i (four bulbs meet, the spine is bent) the bulb in line is one piece now, but
  thinner than its two neighbours: the line from 0 through the arm's end is not that fractal's arm beyond the
  end, so `seam` is not that bulb's spine exactly.
- Where a quarter ended before, and still does where the parting lines are not used (`fold`, `ENDS = 'cone'`). A
  quarter is the test's quarter only where the middle bulb is the bulb under the
  point and the quarter lays the point over the middle bulb again. So it is made between the ends of its line
  alone (|x| < L about the spine, |y| < A about the arm, |h| < A about the upright), and there inside the middle
  bulb's own share of the full turn: q bulbs meet at an end, each has 1/q of the turn, so a point is laid down if
  it is within 180/q degrees of the line as seen from the nearer end. For the Basilica, where two bulbs meet,
  that is all that lies between the ends; where nothing hangs on the end (q = 1) too. The quarter about the
  upright goes on beyond the upright's end into the one bulb that stands in line with it: there is such a bulb
  when q is even (the bulb on top of the Basilica's upright), within the same 180/q degrees on the far side. A
  point that gets no quarter stays as it is: another bulb is under it, the second half of the step takes it on,
  and it is laid down once it comes over the middle bulb. The test says the same in its own words ("only beside
  the line itself, not past its ends, and only if the place the point comes down over belongs to the bulb or its
  family"). Without an end to the spine's quarter the formula stands the Rabbit's two ears upright about the
  middle bulb's spine (upright page 0.477, and 1.28 times the test's volume besides the test). Without an end to
  the arm's and the upright's it stands parts of the neighbouring bulbs up on the page across wherever four or
  five bulbs meet: their page across fell to 0.772 and 0.369 (c = 0.2819 + 0.5301i and c = -0.5044 + 0.5628i),
  with loose pieces round the solid. Tried for the arm and the upright, space, both of either, for the Basilica,
  the Rabbit and those two fractals: no end 0.843, 0.844, 0.798, 0.730; between the ends alone 0.841, 0.857, 0.847,
  0.777; the share at each end without the bulb in line 0.841, 0.861, 0.869, 0.792 (the Basilica loses the bulb on
  top of its upright: page across 0.877); the rule above 0.843, 0.861, 0.869, 0.792 (all four before the two
  changes that follow).
- Beyond the end of a straight spine or its arm, in the bulb in line (`fold`, `BEYOND`; step 3 of the step). San
  Marco's upright page was not its flat page: of the 66 892 places either page keeps, 4936 differed (600 by 600
  places, 1.7 to each side). Between the spine's ends the upright page was the flat page exactly. Beyond an end
  the point over the next bulb got no quarter, and part B's step on the flat page carried it: x*x + c and
  h (2|x| + |h|), where the page itself, with x + ih for z, gives x*x - h*h + c and 2 x h. The two agree for a
  low point alone (the first bulb on the side of the Basilica's upright page ended at height 0.234, not 0.26).
  Now a point beside a straight spine or its arm beyond that line's end, within the same 180/q degrees on the
  far side (q even: one bulb stands in line there, and the line is that bulb's own spine), is laid down for
  part B's step and stood up again after it, a quarter about the line the step has laid the spine onto: part
  B's step taken on the page the point stands beside. For a c on the real line whose bulbs meet two at a time
  the upright page then is the flat page place for place, and the page across beside the arm is the flat page
  turned a quarter: San Marco 4936 and 580 places differed, now 0 and 0; the Basilica 2660 and 240, now 0 and
  0; c = -1.3107 2244 and 260, now 0 and 0; c = -0.76 now 0 and 0. Tried instead: the quarter goes on and the
  point stays down (the Basilica the same, Twisted 0.433 in space). About a bent spine no quarter is made beyond
  an end, the upright's neither (`BEYOND_BENT`): the bulb in line there has a bent spine of its own (the middle
  bulb's, taken forward), and a point laid down beyond the upright's end comes to lie further from the spine
  than the bulb is wide, where "to the left of the spine" names no place of the bulb (c = 0.26845 + 0.54255i:
  1432 kept places further than 0.056 from the test's solid with that quarter, 168 without).
- Measured against the test (`lie.kept`, approach 3, with the lines across; `python slides/formula.py`). The pages
  are the three planes through the middle bulb's middle, 420 by 420 places each, 1 to each side; space is a grid
  0.025 apart round the middle bulb (685 685 places for the Basilica, 426 465 for the other two). "Both of
  either": of the places the test or the formula keeps, the share both keep.

  | | flat page | upright page | page across | space: both of either | of the test's places kept | kept besides, as a share of the test's |
  |---|---|---|---|---|---|---|
  | Basilica | 0.992 | 0.965 | 0.948 | 0.841 | 0.992 | 0.180 |
  | Rabbit | 0.981 | 0.939 | 0.949 | 0.875 | 0.965 | 0.104 |
  | Twisted | 0.935 | 0.767 | 0.695 | 0.689 | 0.825 | 0.197 |
  | Version 3 (`version(3)`): Rabbit | 0.981 | 0.939 | 0.948 | 0.875 | 0.966 | 0.103 |
  | Version 3: Twisted | 0.935 | 0.777 | 0.708 | 0.677 | 0.870 | 0.286 |
  | Version 1 (`version(1)`): Rabbit | 0.981 | 0.939 | 0.950 | 0.876 | 0.966 | 0.103 |
  | Version 1: Twisted | 0.935 | 0.709 | 0.715 | 0.681 | 0.864 | 0.269 |
  | With the rule before (straight ends, the page across not opened): Basilica | 0.992 | 0.965 | 0.920 | 0.832 | 0.993 | 0.193 |
  | With the rule before: Rabbit | 0.981 | 0.939 | 0.955 | 0.864 | 0.967 | 0.120 |
  | With the rule before: Twisted | 0.935 | 0.782 | 0.681 | 0.739 | 0.838 | 0.134 |
  | With the rule before: Twisted, folded about the straight line along the spine's direction at 0 (`BENT = False`) | 0.935 | 0.734 | 0.715 | 0.625 | 0.858 | 0.372 |
  | With the rule before: Twisted, folded about the straight line along e, as it was | 0.935 | 0.461 | 0.708 | 0.557 | 0.903 | 0.620 |
  | Part B's step alone, no fold: Basilica | 0.992 | 0.543 | 0.540 | 0.694 | 0.694 | 0.000 |
  | Part B's step alone, no fold: Rabbit | 0.981 | 0.504 | 0.550 | 0.635 | 0.635 | 0.001 |

  The first three rows are the grid of `formula_page.py` with version 4. Version 7 (the numbers the page shows
  now) has version 6's for the Basilica and the Rabbit, and for Twisted 0.935, 0.285, 0.514, space 0.369 (0.990 of
  the test's places kept, 1.685 besides): its standing pages are the partner's and stand on the partner's spine,
  not where the test's stand ("The formula for space, version 7"). Version 6: the Basilica 0.992, 0.965, 0.948, space 0.642 (0.996 of the test's places kept, 0.551 besides); the Rabbit
  0.981, 0.942, 0.856, space 0.633 (0.994, 0.570); Twisted 0.935, 0.701, 0.672, space 0.594 (0.939, 0.582). The
  Rabbit's page across falls from 0.915 because its top now carries the two ears of the upright page's top, which
  the test's page across does not have ("The formula for space, version 6"). Version 5: the Basilica 0.992, 0.965, 0.948, space 0.660 (0.995 of the test's places kept, 0.509 besides); the Rabbit
  0.981, 0.944, 0.915, space 0.700 (0.987, 0.410); Twisted 0.935, 0.741, 0.700, space 0.648 (0.894, 0.379). The
  pages stand, space falls: version 5's bodies are round and the test's are the cones ("The formula for space,
  version 5"). With
  version 1, as against the rule before it, Twisted shared less with the test, 0.681 for 0.739: it keeps more of the test's places (0.864 for
  0.838) and twice as much besides them (0.269 for 0.134 of the test's volume), the bulbs along its pages that
  the straight ends cut off and the test does not have either.
  The flat page's last hundredths are the edge places of the test's own grid. The pages are flat planes; the
  upright one stands on the straight stretch from the root to the far end, so over a bent spine it is not the
  sheet the quarter is made about. What is left on the upright page is mostly that the test stands the bulb
  upright by approach 3 and the formula by the plain quarter: against the test in approach 1 the upright page
  is 0.992 on the Basilica and 0.986 on the Rabbit (0.973 folded about the straight line along e). The test's
  own upright page against its own flat page, on the Basilica: 0.966 in approach 3, 1.000 in approach 1. On
  Twisted the tool's two approaches share 0.785 of the places of space either keeps; the formula has 0.739
  against approach 3 and 0.704 against approach 1.
- Fractals of the reader's own, measured with the rule before (straight ends, the page across not opened; the
  sheets were not made again but San Marco's) (`python slides/formula_look.py <name> <c> "<title>"`: one sheet a fractal, the
  formula's solid beside the test's and the three pages, in `looks/formula_look_<name>.png`). The pages here span
  the whole box, which is as wide as the fractal (the Airplane and Kokopelli: 0.5 to each side of the middle
  bulb), and space is the box, 300 by 300 by 186 places. On these grids the Basilica has 0.991, 0.963, 0.922 and
  0.829, the Rabbit 0.979, 0.937, 0.954 and 0.859, Twisted 0.930, 0.786, 0.677 and 0.729.

  | c | bulbs at the root | the spine off the straight line along its direction at 0, at most | flat page | upright page | page across | space: both of either | of the test's places kept | kept besides |
  |---|---|---|---|---|---|---|---|---|
  | 0.2819 + 0.5301i, next to the centre of Twisted's bulb of the set | 4 | 0.027 | 0.961 | 0.902 | 0.883 | 0.871 | 0.901 | 0.034 |
  | 0.26845 + 0.54255i, half way from there to Twisted | 4 | 0.168 | 0.957 | 0.824 | 0.790 | 0.823 | 0.884 | 0.074 |
  | -0.1 + 0.75i, a Rabbit off the centre | 3 | 0.067 | 0.972 | 0.879 | 0.915 | 0.830 | 0.952 | 0.147 |
  | -0.5044 + 0.5628i, `custom.py`'s example | 5 | 0.002 | 0.943 | 0.863 | 0.800 | 0.792 | 0.803 | 0.015 |
  | -1.3107, a bulb on the Basilica's bulb | 2 | 0 | 0.936 | 0.808 | 0.795 | 0.843 | 0.990 | 0.175 |
  | -0.15652 + 1.032247i, Kokopelli | 1 | 0.002 | 0.940 | 0.951 | 0.957 | 0.817 | 0.989 | 0.210 |
  | -1.754878, the Airplane | 1 | 0 | 0.969 | 0.957 | 0.941 | 0.816 | 0.996 | 0.220 |

  Folded about the straight line along e, the two fractals off the centre had 0.701 and 0.774 in space (upright
  page 0.655 and 0.843), c = 0.2819 + 0.5301i 0.865.
  At c = -1.3107 the test keeps two whole upright lines of places on the upright page and one on the page across,
  from the plate to the edge of the picture; they are the test's, and part of that page's 0.808. San Marco and
  the Fat rabbit have a sheet of the formula alone. On the Fat rabbit the upright page of the middle bulb is a
  hexagon and the page across an octagon with straight sides: the bulb is nearly a disc there, and the rule cuts
  it by its share of the turn at the ends (60 degrees), which is the bulb's own outline only at the ends.
- The test of a fractal of the reader's own is not the same in the run that makes its tables as in the runs after
  it. At c = -1.3107 it kept 5014 of the upright page's 176 400 places in the first run and 5630 in every later
  one, 2098 and 2314 on the page across; asked twice in the first run it gave 5014 twice. The later runs have one
  file more in the cache (27, not 26): one bulb more has its chart. `own.chart` keeps "no chart" for a bulb for
  the rest of a run and writes nothing for it; the likely cause (not followed step by step) is that the bulb was
  asked for while the chart of the larger bulb it is taken from was still being made. `formula_look.py` makes the
  tables in runs of their own first and measures in a run that reads them; the numbers above are from such runs.
  Whether the three fractals of the slides differ the same way between a first build and a later one was not
  looked at: their tables were all read.
- Where the formula and the test differ, and why (written for the rule before; the page across is opened since,
  so (1) is how it was, and the end rule of (2), (5) and (6) is the straight one). (1) The 45 bulb of a line across comes twice. The low half of a
  quarter is the flat page rotated about the arm, the high half the upright page rotated about the upright; they
  fit only if the flat bulb's 45 bulb hangs at 45 degrees. The Basilica's hangs at 48.55 degrees from the spine
  (its root is the place w with f^2(w) = 0.5215i), so the two halves bring it at 41.45 and at 48.55 degrees above
  the arm, 7.1 degrees apart. The test shows one, because `across.py` moves both rays onto the middle between
  them: "What is left open (1)" above, chosen there, not derived. The formula does not choose, and shows both.
  (2) A bulb that hangs on the end of a line, off the line, comes out smaller. Over it the point gets no
  quarter; part B's step carries it, and part B's body over a bulb is lower than the bulb stood upright (the
  Rabbit's bulbs hang 60 degrees off the line, three to an end: the blue rims of its page across). The bulb in
  line beyond the end of a straight line is carried on its own page, see above. (3) The skin between the three
  lines is not bare. In upright planes between the pages (the Basilica at 30, 48.55 and 67.5 degrees from the
  spine) the test's body is a plain diamond and the formula's has lobes on its four sides: that is the "kept
  besides" of the table, 0.120 to 0.193 of the test's places. It cannot be otherwise for a step without a
  jump: next to a bulb's 45 bulb the step is one to one onto the surroundings of the next bulb's 90 bulb, where
  that bulb's line across rises, so a line rises from the 45 bulb too, and from every side bulb after it. Slide
  10's eight bare triangles are a shape no such formula gives. (4) Squaring about the upright instead of part
  B's step (`STEPS['ball']`) gave 0.643 in space on the Basilica, a body half as large again as the test's.
  (5) Where four or five bulbs meet the share of the turn at an end is narrow (45 and 36 degrees), and the
  formula keeps less of the test: 0.901 and 0.803 of the test's places, 0.967 on the Rabbit. (6) Twisted.
  Folded about the straight line along e it failed: 0.62 of the test's volume besides the test, 0.557 in space,
  the upright page 0.461. e was not the spine's direction (55 degrees off), and no straight line is the spine
  (the best pair of straight lines found by trying directions: 0.76). Folded about the spine as it runs it has
  0.739, the upright page 0.782, and 0.134 besides the test. The tool's own two approaches share 0.785 there.
  What is left: the line across is taken square to the spine at 0, which is the arm where c is the centre of
  its bulb of the set; Twisted's own arm crosses its spine at 38 degrees (the tool's lines: 133.00 and 170.75
  degrees; 35.5 from the round's model), and the formula does not follow it. And the spine quarter stands up
  what lies beside the spine as far as its share of the turn at the ends reaches, wider than the bulb at
  places: pieces of the bulb on the arm's end stand over the spine that the test does not have (57 places of
  120 521 the largest, on formula_look's grid).
- The page and its ray-traced picture (`formula_page.py`, `formula_rt.js`, `formula_c.js`;
  `site_formula/formula.html`). The page holds four fractals, the three and San Marco (without a test), and
  the button Custom for a c of the reader's own. For each of the four it draws the skins of the formula's and the test's
  solid as points, and it can work the formula out itself, for every point of the picture, on the graphics
  card. That needs no grid: the page is given c, L, A, q, the places of the spine, the four parting lines and
  the opening (for every distance from 0), and its step is `fold`, `lay`, `opened`, `far`, `Chart` and `Piece` written again for the card
  (single precision). The cut plane is drawn from the four lines by the browser, 2048 by 2048 places. The
  opening's angle and turn are worked out by series, not by the card's own atan, sin and cos: with those the
  skin lay half a step off `formula.py`'s at 66 times as large (of the rays that met the shape `formula.kept`
  kept the place a quarter step behind on 0.465; by series 0.983).
  The row of a c of the reader's own, as it was until version 5 (the row as it is now, with a slider that is
  followed while it is dragged, numbers that are stepped, and dust shown: "The formula for space, version 5").
  Custom opened the row that part C's slides have for it (`cslide.py`'s
  `CUSTOM_ROW`, its words for x, y and the small picture, its box and the c it opens with, 0.3795 + 0.3349i):
  the flat fractal of c, small, and x and y of c = x + y i, each on a slider and as a number (the numbers take
  every value of the box, the sliders thousandths). The small picture follows a slider at once. When a slider
  is let go or a number is entered the c is worked out by the page (`formula_c.js`: `formula.py`'s period, root,
  meet, arm_place, drawn, _layout, spine, Chart, measures, hang, seam, _along, opening, _gaps, _climb, partings,
  and custom.angle, written again for the browser), on a thread of its own, so that the page does not stand
  still; a c that is set meanwhile takes the place of the one being worked out. Until the picture is this c's
  the row's words stand over it (working out; no bulbs: the path of 0 leaves). Work out asks again by hand. (The
  row replaced a box that took c as one text, "-0.5044 + 0.5628i". The box showed that text in grey as an
  example while it was empty, and an empty box was read as no number.) How far the solid reaches is worked out
  by the card (`reach`). It is shown ray-traced,
  with its three pages through the middle bulb, asked of the page's own formula. For 22 c the browser's numbers
  were held against `formula.py`'s: the root, the arm's end, the spine's places and the parting lines agree to
  1e-10 or better, and each line has the same count of places. The numbers of a c take 0.1 to 0.5 seconds, on the
  edge of a bulb of the set 3 to 9 (San Marco, the Fat rabbit). A c whose 0 leaves, or settles on no cycle of
  at most 64 points, gets a sentence and no picture.
  How a picture is made. A ray is walked from the eye, a step as long as a point of the picture is wide there.
  The formula says kept or not kept and nothing of how far the kept points are, so nothing shorter is safe. To
  walk only where something is, the view is first cut into boxes (128 across, 80 up, 256 deep, each as deep as
  the one before times a fixed number); a box is on if it or a box next to it holds a kept place among 8 or
  more places asked; a ray jumps over the boxes that are not on. The count of steps a ray needs then does not
  grow as the view is made smaller (the Basilica: 323 to 597 steps a picture at 4, 16, 64, 256 and 1022 times
  as large). A coarse
  picture (a quarter of the points each way) comes at once, the fine one a part each frame. The iterations
  are 80 as in the measurements, or any count from 1 to 5000 (the box Iterations): more steps take away the
  points that leave later.
  A double-click (a double tap) makes the picture 2.5 times as large about the place under it, in 8 steps;
  with shift as much smaller. On the ray-traced picture that is the wheel's zoom (`glide`). The points' picture
  had a zoom about its middle only: its eye now looks at a place of its own (`view.T`), which the wheel and the
  double-click move in the picture's plane so that the place under the pointer stays.
  Checked (`python slides/formula_page.py --check`, a headless browser that draws on the processor). (1) The
  step: four pages of each of the four fractals and of twelve c given to the row (the nine custom ones the
  page held before, one bulb alone, the Rabbit mirrored, a cycle of 7), 300 by 300 places, three through 0 and
  one that leans beside it, the page's formula against `formula.cut` and `formula.kept`: of the places either
  keeps both keep 0.9950 at least (64 pages; 1.0000 on 38, and on all sixteen of the four fractals but two
  flat pages, 0.9999 and 0.9998). What differs lies next to the skin, where the seventh digit decides. With a
  point laid down by a mirror (`FOLD = 'mirror'`), the four fractals again: 0.9967 at least (the Rabbit's page
  across; 1.0000 on twelve of the sixteen). For the
  typed c the page's own numbers (root, direction, L, A, opening, the spine's places) lie within 3e-8 of
  `formula.py`'s: the spine's places are single precision. (2) The rays: every
  9th point of the picture each way, 1836 rays, on the whole of Twisted and on the Basilica 66 times as large.
  Of the rays that met the shape, `formula.kept` keeps the place a quarter step behind the meeting on 0.942 and
  0.987 and does not keep the place a quarter step before it on 0.968 and 0.987 (the rest: parts thinner than
  half a step). Walked again by `formula.kept`, a step at a time: of 1499 rays that went through and 2173 that
  met the shape, none passes two kept places in a row before its end. So a part of the shape as
  thick as a point of the picture is missed where it is smaller than the places asked in a box lie apart (about
  half a box, 5 points of the picture at full size) and further than a box from anything else: loose dust.
  (3) The row and the double-click, by hand (`hands`; alone: `--hands`): Custom is pressed, a c is entered into
  the row's two numbers, a slider is moved by three keys, a c that falls to dust is entered. Each c with bulbs
  is shown, worked out on a thread of its own (5 to 7 seconds there, the card's part included); the dust gets
  the row's sentence over the picture. A double-click makes the ray-traced picture 2.500 times as large and the
  points' picture 2.500 times, about its place; with shift 0.400 times.
  The points' picture was wrong for a c off the real line and is set right: it tested depth the wrong way
  round, so the far skin was drawn in front, which shows the shape mirrored (the underside, laid out as seen
  from above). For a c on the real line the two are the same picture.
- Where the solid breaks, for every c (`seams`, `faces`, `FOLD`, `_laid`; `python slides/formula.py --seams`).
  The solid has cracks and rough skin along the eight diagonal planes where a page's cell meets the flat cell
  (|h| = |y|, |h| = |x|, and for the page across |x| = |y|), and no step of this kind takes them away for
  every c. The reason. Round the spine lie four half pages: the flat one to the left, the upright one above,
  the flat one to the right, the upright one below. Step 1 leaves the flat cell as it is, so over each flat
  half page stands the solid that step 2 makes of that half. A quarter turn fills the cell between with one
  side's solid turned. On the plane the two cells share, the solid over the left half then meets the solid
  over the right half turned over: they fit where one half is the mirror image of the other in the spine. For
  a real c it is (the fractal is its own mirror image in the real line). For a c at the centre of its bulb of
  the set it nearly is. Off the centre it is not: a round then turns the bulb about the point it draws in to,
  which is not 0, and the bulbs on the bulb's edge wind one way (Twisted's pinwheels); their mirror images
  wind the other way. Any step that leaves the flat cell alone and lays every other point onto it has to put
  that difference somewhere, since the two flat half pages touch along the spine alone.
  `seams(c)` measures it: on each of the eight planes, a place a little to each side (0.004), the share of the
  places either side keeps that one side keeps alone.

  | c | A quarter turn (the rule) | A mirror |
  |---|---|---|
  | Basilica, -1 | 0.0009 | 0.0009 |
  | San Marco, -0.75 | 0.0022 | 0.0022 |
  | Rabbit | 0.017 | 0.0026 |
  | Twisted's centre, 0.2819 + 0.5301i | 0.030 | 0.0019 |
  | Half way from the centre to Twisted | 0.094 | 0.0002 |
  | Twisted, 0.255 + 0.555i | 0.243 | 0.0020 |
  | The reader's own, 0.3795 + 0.3349i | 0.041 | 0.0021 |
  | A cycle of 5, -0.5044 + 0.5628i | 0.010 | 0.0019 |
  | One bulb alone, 0.1 + 0.4i | 0.109 | 0.0000 |

  So the number is small where the bulb is nearly its own mirror image and grows with the turn of the bulb
  about its drawing-in point; it is a measure of the fractal, not of an error in the step.
  What was tried against it. (1) A mirror in place of the quarter turn (`FOLD = 'mirror'`; in the page: "A
  point is laid down by: a mirror", `formula.html?fold=mirror`): the two sizes are exchanged and each keeps
  its sign, (x, y, h) to (x, sgn(y)|h|, sgn(h)|y|) about the spine. It is the plain map on every shared plane,
  so the eight planes close for every c (the right column), and for a real c the solid is the quarter turn's,
  place for place. But the two faces of a page then show the two halves of the flat page, which differ by the
  same amount: `faces(c)`, the share of the places next to a page's plane that one face alone keeps, goes for
  the upright page and the page across from 0.001 and 0.001 to 0.059 and 0.027 on the Rabbit, from 0.046 and
  0.052 to 0.314 and 0.464 on Twisted. In the picture the cracks are gone and flat plates stand in their
  place, in the planes of the pages: worse to look at. Against the test the two are alike (in space the Rabbit
  0.874 for 0.875, Twisted 0.696 for 0.689). The two solids share 0.987 of their places on the Rabbit and
  0.787 on Twisted. (2) The quarter turn measured on the bulb's own rays in place of x and y (partner points
  of the edge, at the angles t and 1 - t, laid at equal distances to both sides of the spine; tried in numpy
  alone): the seam goes from 0.017 to 0.006 on the Rabbit, from 0.030 to 0.008 on Twisted's centre, from 0.243
  to 0.114 on Twisted. It needs a table for every c (45 to 87 seconds a c as tried) and its pages show the
  fractal as that measure lays it out. With the rays taken back round by round in place of straight radii of
  the disc: 0.221 on Twisted, worse. (3) The quarter turn made larger or smaller along each ray so that the
  solid's corner on one diagonal comes onto the next: 0.215 on Twisted (0.243). The corners differ by 3
  percent only; what differs is which bulb stands there. (4) Measuring along the arm as it lies (below, "What
  is open"). The quarter turn stays the rule; the mirror is in the page to be looked at.
- What else was tried (`STEPS`, `BARE`; `python slides/formula.py --all`). Part B's other heights after the fold:
  "the old top" 0.727 in space on the Basilica and 0.245 on the Rabbit (three times the test's volume besides the
  test), "a point at the side" 0.740 and 0.741. No fold, the point squared about the line it stands beside
  (`three`): pages 0.992, 0.965, 0.920 on the Basilica, but 0.850 on the Rabbit's upright page, because it puts
  the pair of bulbs on top of the middle bulb into the page across, and 0.648 and 0.556 in space.
- What is open. The slides and their words (slides 7 and 8 end on "A test for one point of space, not yet a
  formula"); the arm of a bulb whose c is off the centre of its bulb of the set, and with it Twisted's rough
  skin ("Where the solid breaks, for every c" above: no step of this kind closes it, and which of the ways
  tried there the formula should take is not decided). A quarter about the spine fits the flat part beside it
  where the bulb is the same on both sides of its
  spine; Twisted's arm's end lies 53 degrees from the spine instead of 90 (0.21 along the spine, 0.28 to its
  side), so every second diagonal face of a quarter meets the flat part with a step, on every scale, and the
  page across is not opened for it. Measuring the fold along the arm as it lies (x less 0.743 y in place of x)
  was tried in the page's own formula: Twisted's skin is smoother and has holes instead, and the fractal half
  way to Twisted shows fewer of the bulbs along its edges; it was not kept. Also open: the bulb in
  line beyond the end of a bent spine; a c on the edge of its bulb of the set and off the real line (the Fat
  rabbit), where nothing checks the spine; the sheets of the reader's own fractals with the rule as it is now;
  the test's first run for a fractal of the reader's own; the formula in the lab
  (`src/`). The page's ray-traced picture: more than 7 digits (a view smaller than 1/2000 of the whole), and
  loose dust smaller than half a box.

The formula for space, version 7 (`formula.py`, `formula_page.py`, `formula_rt.js`, `formula_c.js`). Version 6 is
the formula as it stood at commit `d3b8b8e`; `formula.version(6)` and the page's box Rule give it back. Version 7
is made for the third of the five tests named under version 6: Twisted, which is not its own mirror image in its
spine. A c without a twist (the Basilica, the Rabbit, San Marco, every centre, every c on the real line) has
version 6's solid, place for place.

- Why version 6 broke. Round the spine lie the flat page's left half, the upright page's upper half, the flat
  page's right half and the upright page's lower half. The quarter turn lays the cell beside the upper half onto
  the right half. On that cell's wall to the right the point it lays a point onto is the point's own image in the
  flat page: the wall fits for every c. On its wall to the left it is the point's mirror image in the spine: the
  wall fits only if what is followed from there on is the mirror image of c's fractal. Version 6 followed c
  itself. The same holds about the arm and about the upright.
- The family (`family`, `partner`, `multiplier`). One round of z*z + c scales and turns what lies beside the cycle
  0 is drawn to, by a number m. Where m is not real, c has a twist. c(w) is the c of the same bulb of the
  Mandelbrot set whose round has Re m + i w Im m (walked to from c by Newton's rule; 33 of them are kept, a
  straight line between): c at w = 1; its partner at w = 0, with no twist, whose fractal is its own mirror image
  as nearly as the Rabbit's is and whose spine is straight; its twin at w = -1, the twist the other way. Twisted:
  c = 0.255 + 0.555i, m = 0.095 - 0.810i; partner 0.27912 + 0.52731i; twin 0.30212 + 0.50136i. Near the middle
  bulb the twin's fractal is the mirror image of c's in the partner's spine: within 0.3 of 0, 0.076 of the places
  of either belong to one alone (c against its own mirror image 0.326, c against its partner 0.181). One bulb
  alone, or dust: c(w) = Re c + i w Im c; the twin is the conjugate of c and the mirror image is exact.
- The rule (`_kept_family`, `weigh`; the page: `uFam`, `uCw`, `weigh`, `cOf`). Step 1 is made about the partner's
  lines, whole. A point carries a weight w, 1 at first. Where step 1 lays it down, with x along the spine, y to its
  left and h the height before the quarter: r = -y/h beside the upright page, r = x/h beside the page across, and
  w <- w * r (3 - r*r) / 2. r is 1 on the wall that fits, -1 on the wall that needs the mirror image, 0 on the
  page. Step 2 adds c(w). A cell so holds the whole family between its walls, and the two standing pages show the
  partner's fractal. A point that is never laid down keeps w = 1: the flat page is c's own fractal, and so is the
  body over it up to the first wall. A point laid down beyond a straight line's end, to stand up again, keeps its
  weight.
- Measured (`seams`, on the partner's walls: of the kept points either side of a wall, the share one side alone
  keeps; version 6 on c's own walls in brackets):

  | c | all eight walls | the worst wall |
  |---|---|---|
  | Twisted | 0.030 (0.100) | 0.093 (0.486) |
  | half way to Twisted, 0.26845 + 0.54255i | 0.015 (0.056) | 0.058 (0.276) |
  | -0.08 + 0.70i | 0.009 (0.055) | 0.035 (0.240) |
  | -1 + 0.1i | 0.007 (0.061) | 0.034 (0.202) |
  | 0.6i | 0.000 (0.248) | 0.000 (0.596) |
  | Twisted's centre, 0.2819 + 0.5301i | 0.011 (0.011) | 0.049 (0.049) |

  Of 60 000 points round Twisted the rule keeps 960 where version 6 kept 527.
- What is left on the walls. The twin is a mirror image only nearly. Where three or more bulbs meet they stand in
  one order round the meeting place (the bulb that holds 0, its image, the image of that), and a mirror image has
  the other order, which no c of the same bulb has. The partner itself has that much (0.012).
- What it costs. The upright page and the page across of a c with a twist show its partner's fractal, and they
  stand on the partner's spine, the straight line through 0 and the two roots. The tool's test stands its pages on
  c's own bent spine, which leaves 0 at 133 degrees for Twisted where the partner's lies at 93. `against` so no
  longer compares the same pages for Twisted: 0.935, 0.285, 0.514 (version 6: 0.935, 0.701, 0.672), space 0.369
  (0.594); of the test's places the formula keeps 0.990 and 1.69 times as many besides, because the partner's
  bulbs are fatter than Twisted's (half as wide again at the middle). A c whose fractal is dust and whose
  partner's is not (c = -1 + 0.3i: the partner is the Basilica) keeps a body beside its standing pages, bounded
  where c(w) leaves the Mandelbrot set, though its flat page is dust.
- Test 4, in part. Nothing jumps where c leaves the big heart or the Basilica's bulb, on the real line or off it:
  inside and outside the family is the same line of c's. Where c leaves a bulb that does not lie on the real line
  (the Rabbit's) the lines jump from that bulb's partner to the real line. Test 5 waits: the Mandelbrot solid is
  step 2 alone.
- Tried for test 3, not kept: a weight that only fades. w is 1 on the flat page and becomes the least, over all
  steps, of 1 - t t (3 - 2t), t = |h| / min(|x|, |y|) measured on the partner's lines before step 1; step 2 adds
  the partner's c + w (c - the partner's c). Every wall then has the partner on both sides and fits as the
  partner's own walls do (Twisted 0.014). But every point off the flat page comes near a wall at some step, so the
  whole body is the partner's, and c's fractal is left in a slit 0.03 high along the flat page: a cut 0.03 above
  Twisted's flat page is already the partner's lens. Also tried: the fold about c's own bent lines with the
  point moved between the charts of the c(w) by its x and y (arcs of dust, because a chart is not carried onto a
  chart by the rule itself).
- The page. Rule: version 7, 6, 5, 4, 1, a mirror. For a c with a twist the page is given the partner's lines, the
  33 c's of the family (`cw`), c itself (`ct`) and, for the rules before, c's own lines (`own`; for a c of the
  reader's own they are worked out when such a rule is first asked for). `formula_c.js` has `family` and
  `partner`; they agree with `formula.py` to the last digit shown for twelve c.
- Checked (`python slides/formula_page.py --check`). The page's own formula against `formula.py`, 300 by 300
  places a page, of the places either keeps the share both keep: the four fractals 0.9984 to 1.0000 (Twisted, with
  its family, 0.9984 to 0.9995); the twelve c with lines that are given to the row 0.9937 to 1.0000 (the least: the
  page across of the cycle of 7), six of them with a twist and their partner's lines, the page's numbers within
  3e-8 of `formula.py`'s and the partner the same c; c = 0, 0.3i and 0.1 + 0.2i 1.0000 on every page; the dust
  1.0000, and the dust beside the Basilica, which is now folded about San Marco's lines, 1.0000; the Mandelbrot
  solid 0.9999 to 1.0000. Laid down by a mirror (version 6) 0.9994 to 1.0000, but for the Rabbit's page across,
  0.9772, as under version 6. The rays: the Basilica 66 times as large, 1836 of 1836 met the shape; Twisted 445
  met it, and 0 of the 1391 that went through passed anything. The controls by hand: no problem, and every rule
  of the box is shown without a fault.

The unswirl warp (`unswirl.py`; the page's Rule, unswirl warp): built beside version 7 for comparison, not the
rule. Version 7 takes a fractal's swirl out by degrees, with a weight. The warp takes it out exactly.

- What it is. The flat fractal of a c with a twist is its partner's flat fractal warped: one map W of the plane,
  one place to one place, with W(z z + c0) = W(z) W(z) + c. A point (z, h) is kept where the partner's version 6
  keeps (W^-1(z), h): the same warp of the flat place at every height.
- How it is found (`path`, `step`, `back`). c is walked to its partner in 32 steps through the c's of its bulb
  (the multiplier's angle changed by equal parts). For two neighbouring c's a place is followed forward under the
  first, until it is far from 0 (there the two formulas differ by the shift (ca - cb) / 2z) or beside the cycle
  (there one round is a scaling and turning by the multiplier, of the number u that says where the place lies;
  the warp is u -> u |u|^beta, beta = log(mb / ma) / log |ma|), and taken back under the second, each time to
  the one of the two places beside where the point stood. It is angle-true outside the fractal and stretches
  every small circle inside it by one ratio, K = (1 + k) / (1 - k), k = |beta| / |2 + beta|.
- Measured (Twisted). 6000 places: the two sides of W^-1(z z + c) = W^-1(z)^2 + c0 differ by 3e-9 at most, inside
  lands inside and outside lands outside for all of them, a place is moved 0.27 at most. The warped flat page
  against Twisted's own flat fractal: 0 of 90,000 places differ. The cells fit as the partner's do (`formula.seams`):
  0.012, the worst wall 0.050; version 7 (on the partner's walls) 0.030 and 0.093; version 6 (on c's own) 0.100 and 0.486.
- What it costs. K is 16.0 for Twisted (-0.08+0.70i 4.1, -0.9+0.1i 3.1). beta = 10.5 - 7.1i: a place 0.8 of the way
  out of a bulb lands 0.08 of the way out of the partner's bulb, and one 0.95 of the way out 0.55. Nearly all of a
  bulb's floor is given the height of the partner's bulb at its top and the flank falls in the last twentieth:
  the bulbs are flat-topped terraces with fluted cliffs, as high as they are wide, because the heights are the
  partner's and the partner's bulbs are fat (multiplier 0.095) where Twisted's are thin (0.816).
- The partner is a choice (`path(c, steps, to)`). Any c of the bulb with a real multiplier has no swirl. To the
  multiplier of c's own size (0.2558 + 0.5057i for Twisted) the warp only turns and keeps how far out of its bulb
  a place lies; K is 52.8 and the bulbs come out as blades wound round the cycle's points, with shredded sides.
  The least K over all real multipliers is 14.3. Not done: a height scaled by the warp's own scale at the place,
  which goes to 0 and to infinity at the cycle and at every place that comes to it.
- A table of it is not enough (`table`, `Warp`). The warp winds ever finer toward the fractal's edge: read between
  the places of a table by straight lines, 7.6 in 100 places of Twisted's flat fractal come out wrong with 400
  places a side and 3.5 with 1600. `Warp`, called, follows a place forward under c up to 48 steps to where the
  table reads true (a path that leaves: its last place, by the shift far out; one that stays: the place before
  which it was stretched most), reads there and takes it back under the partner: 2 places in 97,301 wrong with
  400 places a side.
- The page. `formula_page.warp` gives the page Twisted's table (400 by 416 places, 16-bit, 0.9 MB of the page) and
  `formula_rt.js` reads it as `Warp` does (`unswirl` in the shader; rule 8). A fractal with no twist: version 6.
  A c of the reader's own with a twist: version 7, and the page says so. Checked (`python slides/formula_page.py
  --warp`, a part of `--check`): the page's rule against `unswirl.kept`, four cuts of 300 by 300 places, of the
  places either keeps the share both keep 0.9995 to 1.0000; the page's warped flat cut and Twisted's own flat
  fractal differ in 8 of 90,000 places. The rest of `--check` is as under version 7 (the least share 0.9772), and
  the controls by hand show the rule without a fault.

The formula for space, version 6 (`formula.py`, `formula_page.py`, `formula_rt.js`). Version 5 is the formula as
it stood at commit `8f0932e`; `formula.version(5)` and the page's box Rule give it back. Version 6 is built against
five tests in order, each of which adds one thing to the one before, and a later test is not worked on while an
earlier one fails:

1. the Basilica, its own mirror image in the spine and in the arm: the upright page and the page across carry the
   flat picture's bulbs with their own bulbs, and the bulbs between the pages are round, not smeared or stretched;
2. the Rabbit: the same where the spine is not the real line;
3. Twisted: the same where the fractal is not its own mirror image in its spine;
4. any c: the same, and the solid changes without a jump as c enters the Mandelbrot set;
5. the Mandelbrot solid.

Version 5 had gone at tests 4 and 5 (no quarter for a c without lines, a Mandelbrot solid of step 2 alone) while
test 1 failed: its bulbs between the pages were stretched. Version 6 passes tests 1 and 2 and fails test 3.

- Test 1: step 2 is the square of the sphere (`sphere`, `STEP = 'sphere'`). With p = (z, h) and
  k = |p|^2 / (|p|^2 + h^2): z <- z*z*k + c, h <- 2 |h| |p| k. The new point lies |p|^2 from 0. Its direction is
  the old direction squared on the sphere of directions round 0, the flat page for the equator and both ends of
  the upright line for one pole: a direction goes where z*z takes a number of the number sphere. On the flat
  page k = 1 and the step is z*z + c (of 90 000 places each of the Basilica's, the Rabbit's and c = 0.3i's plane
  none is kept differently). Why: z*z + c takes a small round patch of the flat page to a round patch. Part B's
  step (`far`) does not do that off the page: beside the height's own scale, 2|z| + 2|h|, it shears (the height
  changes by 2|h| for each step outwards), and a ball at the edge of the flat cell (35 degrees above the plane)
  lands 3.0 times as long as it is thick. Version 5 set the length right and left the direction. The sphere's
  square has one scale along the line from 0, 2|p|, and one for every direction across it,
  2|p| cos t / (2 - cos^2 t), t the angle above the plane: equal on the plane, 0.61 of the first at 35 degrees,
  no shear. Measured on the Basilica's skin between its pages (2 500 places; the largest over the smallest
  factor by which six steps together scale a small round patch of the skin): 1.12, nine in ten below 1.22;
  version 5 1.18 (1.30); versions 1 to 4 1.34 (1.69). For a small ball: 1.54, 1.47, 2.04. For c = 0 the solid is
  the ball of radius 1 with the quarters made: of 200 000 points none is kept outside it and none within 0.999 of
  0 is lost. In the ray-traced picture version 5's bulbs between the Basilica's pages come doubled and streaked;
  version 6's are single and round, and the bulb on the top and the bulb on the arm's end carry bulbs of their own.
- Test 2: a quarter beside the upright's end (`TOP`, `_kept_piece`). Where the spine is bent a quarter ends at the
  parting lines. Above the upright's end, on the planes |x| = |y| where the upright page's cell and the page
  across's cell meet, the first made its quarter and the second did not: the place it is laid onto lies beyond
  the arm's end. Under part B's step the body left there was thin; under the sphere's square it is a slab with
  flat faces above the Rabbit's top. Beside the page across, nearer the upright than the arm, only the point's
  own flat place must now lie beyond no end. Of the kept points on those two planes one side alone kept 0.036 and
  0.040; it keeps 0.019 and 0.002 (all eight planes 0.012 before, 0.007 now). The page across's top now carries
  the two ears that the upright page's top carries, so four ears stand round the top. A cut square to the
  Rabbit's spine, a fifth and near half of the way to the root, is round, and so is the cut of c = 0.2819 +
  0.5301i (the centre of Twisted's bulb of the set).
- Test 3 fails, and no step 2 mends it. `seams`, the eight planes two cells share, the share of the kept points
  one side alone keeps (the two diagonals of the page across | the flat cell and the page across's | the flat
  cell and the upright page's | the upright page's and the page across's):

  | | all eight | diagonals | flat, across | flat, upright | upright, across |
  |---|---|---|---|---|---|
  | Basilica | 0.000 | 0.000 0.000 | 0.001 0.001 | 0.000 0.000 | 0.001 0.001 |
  | Rabbit | 0.007 | 0.000 0.000 | 0.011 0.027 | 0.011 0.000 | 0.019 0.002 |
  | c = 0.2819 + 0.5301i | 0.011 | 0.000 0.000 | 0.004 0.049 | 0.021 0.000 | 0.048 0.004 |
  | half way to Twisted | 0.056 | 0.000 0.000 | 0.001 0.276 | 0.068 0.001 | 0.276 0.000 |
  | Twisted | 0.100 | 0.012 0.000 | 0.004 0.485 | 0.185 0.003 | 0.486 0.002 |

  Of each pair one plane fits and one breaks, and the break grows as c leaves the centre of its bulb of the set.
  The reason (`formula.py`, "WHAT NO STEP OF THIS KIND CAN DO"): round the spine the image of a point turns with
  the point, one degree for one degree, wherever round bulbs stay round. The flat page's two halves go to the two
  sides of the spine's image, 180 degrees apart, and the upright page goes to one of them. So in one of the two
  quarters between the flat page and the upright page the image has 180 degrees to turn while the point turns
  90. It jumps (a flat face, as here), or it turns twice as fast (every bulb of that quarter half as thick as it
  is long, and half as thick again at each return to the spine), or no quarter is made (the upright page then
  carries no bulbs). A fractal that is its own mirror image in the spine escapes, because its two sides are one
  picture. The height of each flat face is the difference between the fractal's two sides, no more. In a cut
  square to Twisted's spine the faces are the steps at the edge of the page across's cell: on one side of the
  cell's corner the body over the arm's end stands, on the other its mirror place is empty.
- Test 4, in part (`LONE = 'fold'`). Version 5's "no quarter where there are no lines" is taken back: it removed
  every bulb off the flat page for such a c, and the solid jumped wherever c enters a bulb of the set. A c with
  one bulb alone, or with none, is folded about the real line everywhere, as in versions 1 to 4. Along the real
  line the solid now changes without a jump. Off it the bulb that c enters has a spine of its own, which is not
  the real line, so the solid still jumps there; and such a c off the real line has flat faces (c = 0.3i: 0.147
  of the points across the cells' walls within 1.3 of 0, against 0.008 to 0.039 inside a cell), test 3's fault.
  Measured for the next step, not built: of the lines through 0, the line along the square root of -c (the line
  that z*z + c carries onto the line through 0 and c), or the line square to it, leaves the fewest such points
  for a small c (c = 0.3i: 0.02 along it, 0.03 square to it; c = -0.3 + 0.4i: 0.02 at 60 degrees, within 4
  degrees of square to it); the line through the fixed point where the bulbs of the set
  hang is the one that goes over into a bulb's spine without a jump (0.103, 0.044). No one line does both.
- Test 5 waits. `mandel` and the page's button Mandelbrot are step 2 alone on 0, every point its own c: not the
  formula's own solid. Which lines a point of space is folded about is test 4's question.
- Tried for test 3, not built. The twist taken out of c towards the upright page and the page across: a point is
  given the c of the same bulb of the set whose cycle has the multiplier Re + i u Im of c's, u = 1 beside the flat
  page and 0 on the two other pages (the least of |x| and |y| over |h|, 1 at most), and is laid down by the mirror,
  so that the break lies on the pages, where that c is its own mirror image nearly. In a cut square to Twisted's
  spine (nine values of u) the steps are gone. The standing pages then show the centre's fractal, whose middle
  bulb is half as wide again as Twisted's (0.28 for 0.19 at that place), and every c needs a table of charts.
- The page. Rule: version 6, 5, 4, 1, a mirror (`RT.version`, `uSphere`, `uTop`). The words under the picture and
  the rule's text say what version 6 does for a c without lines.
- Checked (`python slides/formula_page.py --check`). The page's own formula against `formula.py`, 300 by 300
  places a page, of the places either keeps the share both keep: the four fractals 0.9988 to 1.0000; the twelve c
  with lines that are given to the row 0.9941 to 1.0000 (the least: the page across of the cycle of 7), the page's
  numbers within 3e-8 of `formula.py`'s; c = 0, 0.3i and 0.1 + 0.2i (one bulb alone, folded about the real line)
  1.0000 on every page; the two dusts 1.0000; the Mandelbrot solid 0.9999 to 1.0000. Laid down by a mirror 0.9994
  to 1.0000, but for the Rabbit's page across, 0.9772: the mirror breaks on the pages themselves, that cut lies
  in the page across, and with test 2's quarter the side a point of the cut is laid onto hangs on the sign of a
  number that is 0 but for rounding. The rays: the Basilica 66 times as large, 1836 of 1836 met the shape, 1 with
  something on its way; the whole of Twisted, 382 met and none of the 1454 that went through passed anything.
  The row by hand, the menus and the double-click: no fault.

The formula for space, version 5 (`formula.py`, `formula_page.py`, `formula_rt.js`, `formula_c.js`). Version 4
is the formula as it stood at commit `d34f51b`; `formula.version(4)` and the page's box Rule give it back. Two
things were wrong with it. The solid of c = 0 was not a ball. And from c = 0 along the line of i the solid carried
flat faces that the flat fractal does not have. Version 5 is version 4 with one change to each step.

- Why c = 0 was not a ball: the formula, not the picture. Part B's step takes the height to |h| (2|z| + |h|), and
  |z|^2 + |h| (2|z| + |h|) = (|z| + |h|)^2. The step squares |z| + |h|, not the distance from 0. For c = 0 it
  keeps |z| + |h| <= 1, two cones base to base; step 1 turned that body onto the three pages, so the solid was
  pieces of three such bodies that meet in creases. Every bulb's body had that shape between its pages.
- Step 2's point is given the length of a square (`ROUND`, `far`): (w, k) = (z*z, |h| (2|z| + |h|)) is moved along
  its line through 0 until it is |z|^2 + h^2 from 0. On the flat page nothing changes (of 90 000 places each of
  the Basilica's, the Rabbit's and c = 0.3i's plane none is kept differently). For c = 0 the solid is the ball
  of radius 1: of 200 000 points of the cube 2.6 wide none is kept outside it and none within 0.999 of 0 is
  lost (47 640 kept; version 4 kept 37 639). The direction is part B's as it was, so a point high over the
  plane still goes up and leaves. On the three pages every solid is what it was: a point on a page is laid
  flat, and the flat step is unchanged. Between the pages the bodies are fuller. Measured from 0, half way
  between the spine and the arm, at every 7.5 degrees above the plane: the Basilica's middle body ends at 0.48
  to 0.49 (version 4: 0.40 to 0.49), the Rabbit's at 0.35 to 0.38 (0.29 to 0.38).
- No quarter where there are no lines (`LONE = 'none'`, `step_of`; `formula_c.js`'s `derive`). The spine and the
  arm end where the next bulbs of the middle bulb's chain hang. A c with one bulb alone (a cycle of 1, the heart
  of the Mandelbrot set) has no chain; a c whose fractal is dust (0 leaves) has no bulb. Versions 1 to 4 gave the
  first a quarter everywhere about the real line. Off the real line that fractal is not its own mirror image in
  the line, so step 1's cells did not fit, and each misfit is a flat face (`seams`: of the points either side
  keeps on a plane two cells share, the share one side alone keeps): c = 0.3i 0.042 on three of the eight planes,
  c = 0.2 + 0.3i 0.077 to 0.170, c = 0.6i 0.615 to 0.680. Version 5 leaves step 1 out for such a c: 0.000, 0.000,
  0.006. A dust c was kept as nothing; the page now shows it (below).
- What it costs. For a real c with one bulb alone the upright page was the flat page's copy; it is the cut of a
  smooth body now. The solid jumps where c leaves the heart: the quarters appear with the chain of bulbs.
  Against the test (the table above) the pages stand and space falls, the Rabbit 0.700 for 0.875: the test's
  bodies are the cones.
- What still breaks. For a c with a chain of bulbs off the real line, three of the eight planes do not fit, one
  about each line ("Where the solid breaks"): the Rabbit 0.012 to 0.025, c = 0.2819 + 0.5301i 0.029 to 0.047,
  half way to Twisted 0.077 to 0.237, Twisted 0.172 to 0.448 (version 4: 0.243 to 0.468), c = -0.08 + 0.70i
  0.062 to 0.222. The reason is the one given there: about a line lie four half pages, the flat page's two
  halves and the upright page's two, and a quarter turn fills each cell with one flat half; on one of its two
  walls it meets the other half, which fits only where the fractal is its own mirror image in the line.
- Tried for the ball, and not kept (`STEPS['ball']` and scratch steps). The square of |z| + ih in the upright half
  plane over z (the step of the usual bulb in space): c = 0 is a ball and the Basilica's bodies are round, but a
  point that is higher than it is far from the upright comes down again on the other side: spikes on the Rabbit,
  a cloud of dust for Twisted. The same with such a point sent straight up: it holds, with stripes on the
  Rabbit's top. A quarter for one bulb alone with a round step 2: flat plates through c = 0.3i and 0.6i. An angle
  about the spine made three times as large, which would lay both half pages onto their own halves with no jump:
  every bulb comes pleated, or the skin turns to dust.
- The Mandelbrot solid (`mandel`; the page's button Mandelbrot). A point (x + iy, h) of space is taken as c, and 0
  is followed by step 2 alone, the height keeping its sign: z <- w + (x + iy), h <- k + h. The point is kept if 0
  never leaves. No quarter is made: step 1's lines belong to one c's middle bulb, and here every point has its
  own c. Its flat page is the Mandelbrot set (of 73 341 places none differs after 200 steps). It is a low body:
  over c = 0 it is 0.25 high, over c = -1 0.04. On the line straight up through 0 the step is h <- h |h| + h,
  the flat formula on the real line with its sign taken away, so it reaches as far up as the heart reaches to
  the right of 0.
- The page (`formula_page.py`). The menus (the fractals, the row of a c of the reader's own, the choices of the
  picture) stay at the top of the page while it is scrolled (`#bar`, not on a small screen). The row: a slider
  that is dragged is followed as it goes. The c the row has is worked out on a thread of its own; when the
  answer comes, the c the row has by then is asked next, and the picture of the c before stays until then with
  the eye where it was (`cAsk`, `RT.show`). A number is stepped by - and + (held: ten times a second) and by the
  arrow keys, by an increment of 1, 0.1 (as it opens), 0.01, 0.001 or 0.0001. Iterations: a box between - and +,
  1 to 5000. A c whose fractal is dust: 0 leaves after n steps, and the picture shows the points that stay for
  n + 5 steps (the box shows the count and can change it; it follows c). Colour (`tint`): by bulb, a number made
  of the pieces of the plane (the middle bulb's, beyond each of its four ends) that the point's flat place passes
  in its first 14 steps, which is one number on a whole bulb because the parting lines cross no bulb, and a
  point that is laid down takes the colour of the bulb it is laid onto; by page, the first quarter the point is
  given; by path, how near to 0 its path comes. The Mandelbrot solid by bulb: the length of the cycle 0 settles
  on. Axes and grid: the real line red, the line of i green, up blue, and the flat page's grid, in both
  pictures. Reset view: the picture turns about the middle of the view, which Reset view puts at 0; a drag no
  longer moves that middle onto the place it began at. The box the rays are walked in is measured anew when the
  iterations fall under 20 or the rule changes (`fits`).
- Checked (`python slides/formula_page.py --check`, a headless browser that draws on the processor). The page's
  own formula against `formula.py`, 300 by 300 places a page, of the places either keeps the share both keep: the
  four fractals 0.9983 to 1.0000 (laid down by a mirror 0.9967 to 1.0000); the twelve c with lines that are given
  to the row 0.9968 to 1.0000, the page's numbers within 3e-8 of `formula.py`'s; c = 0, 0.3i and 0.1 + 0.2i (one
  bulb alone) 1.0000 on every page; the dust of c = 0.5 + 0.5i (11 steps) and of -0.75 + 0.3i (17 steps) 1.0000;
  the Mandelbrot solid 0.9999 to 1.0000. The rays: the Basilica 66 times as large, 1836 of 1836 rays met the
  shape and none passed anything on its way; the whole of Twisted, 348 met and 1 of the 1488 that went through
  passed something. The controls, by hand: a slider that is dragged and not let go is followed; + adds 0.1, and
  with the increment 0.01 a - and two arrow keys add 0.01; for c = 0.5 + 0.5728i (0 leaves after 5 steps) the
  picture is made with 10 steps and + makes it 11; the iterations follow - and + (80, 90, 70) and what is typed
  (33); the three colours, the axes, the four rules and the Mandelbrot solid are drawn without a fault; after a
  zoom the view turns about (-0.148, -0.035, -0.045), after Reset view about (0, 0, 0); scrolled 900 down the
  menus' top is at 0; a double-click makes either picture 2.500 times as large, with shift 0.400.

The formula for space, version 4 (`formula.py`, `formula_page.py`, `formula_rt.js`, `formula_c.js`). Version 1 is
the formula above as it stood at commit `e7fbc82`; `formula.version(1)` and the page's button "version 1's quarter
turn" give it back. Version 1 showed one fault: the page across of a c that is not the centre of its bulb of the
Mandelbrot set was cut off flat along its diagonals, half way between the arm and the upright (Twisted). Version 4
is version 1 with two changes, one to each step.

- Both cells of the page across lay a point onto the same side of the arm (`SIDE = -1`): near the upright the
  quarter is `(x, y, h) <- (-y, -h, x)`, where version 1 had `(y, -h, -x)`. The two cells meet on the page's
  diagonals, |y| = |h|. Version 1's quarters gave `(h, h, -x)` and `(h, -h, -x)` there: a place and its mirror
  image in the spine, one shape only where the fractal is its own mirror image. Now they give `(h, h, -x)` and
  `(-h, -h, x)`: a place and its partner through 0, which `z*z + c` takes to one place for every c.
- After step 2 the height is a size (`SIZE`): `h <- |h| (2|z| + |h|)`, how far the furthest point of the point's
  circle lands. Version 1 kept h's sign through step 2. Two points that came to one place at heights +h and -h then
  took different quarters at their next turn, `(x, -h, y)` and `(x, h, y)`, the two sides of the spine, and the
  solid broke on planes where step 1 itself fits. That is why the first change alone was not enough: it took
  Twisted's eight planes from 0.243 to 0.199 (`seams`). With a size the two are one point from step 2 on, and the
  solid is its own image under `(z, h) -> (-z, -h)` for every c: of 200 000 points round Twisted's middle bulb none
  differs from its partner, where 4955 of the 15161 kept did in version 1 (the Rabbit: none, for 367 of 35834).
- Measured (`seams`: of the points either side keeps on a plane two cells share, the share one side alone keeps).
  The two diagonals of the page across:

  | c | version 1 | version 4 | all eight planes, version 1 | version 4 |
  |---|---|---|---|---|
  | Basilica | 0.000 | 0.000 | 0.001 | 0.001 |
  | Rabbit | 0.018 | 0.000 | 0.017 | 0.007 |
  | 0.2819 + 0.5301i (Twisted's centre) | 0.034 | 0.000 | 0.030 | 0.010 |
  | 0.26845 + 0.54255i (half way) | 0.088 | 0.000 | 0.094 | 0.045 |
  | Twisted | 0.221 | 0.001 | 0.243 | 0.084 |
  | -0.08 + 0.70i | 0.111 | 0.000 | 0.125 | 0.076 |

  Of the other six planes three fit as well now (0.000 to 0.014) and three do not, one about each of the three
  lines: on those three one side alone keeps 0.013 to 0.028 for the Rabbit, 0.154 to 0.192 half way, 0.243 to
  0.468 for Twisted ("Where the solid breaks": a quarter turn fits the flat part on one side of its cell and
  meets the fractal's mirror image on the other).
- What it changes (a cut 1.2 wide, 200 by 200 places; the upright page, the page across): the Basilica 0 and 0 of
  the places (a c on the real line is its own mirror image in every line: the same solid, place for place), the
  Rabbit 0.000 and 0.007, the centre with four bulbs 0.000 and 0.008, half way 0.005 and 0.022, Twisted 0.011 and
  0.040. Against the test Twisted's upright page shares 0.767 where version 1 had 0.709, its page across 0.695
  for 0.715, space 0.689 for 0.681: it keeps fewer of the test's places (0.825 for 0.864) and far less besides
  them (0.197 of the test's volume for 0.269). The Basilica and the Rabbit stand as they did (the table above).
- The page's own formula against `formula.py` (`formula_page.py --check`): every page of the four fractals and of
  the twelve c that are typed in shares 0.9967 or more; the page's numbers for a typed c lie within 3e-8.
- Tried between version 1 and this, measured on each rule's own walls (`walls`: of the pairs of points 0.004
  apart that lie in two cells, the share of which one alone is kept; a wall that fits reads what pairs inside one
  cell read, the last column):

  | rule | half way | Twisted | -0.08 + 0.70i |
  |---|---|---|---|
  | version 1 | 0.097 | 0.248 | 0.119 |
  | version 4 | 0.065 | 0.146 | 0.068 |
  | version 3 (`version(3)`): the page across through the arm as it lies and straight up | 0.104 | 0.220 | 0.098 |
  | version 3 with the height a size | 0.107 | 0.246 | 0.096 |
  | the page across leaning through the arm's end on both standing pages (`ACROSS = 'ends'`) | 0.114 | 0.151 | 0.125 |
  | the same with the height a size | 0.048 | 0.088 | 0.054 |
  | the place measured along the spine and along the arm (`ACROSS = 'oblique'`) | 0.132 | 0.176 | 0.146 |
  | the same with the height a size | 0.105 | 0.161 | 0.108 |
  | pairs inside one cell (version 4) | 0.036 | 0.083 | 0.026 |

  The leaning page with the height a size breaks least, and it is not the rule: it has least to break. Its
  Twisted is broad smooth faces with few bulbs, where version 4's has bulbs all over (`solid`). Version 3's page
  across lost its bulbs the same way, opened by 17 and 23 degrees at Twisted, and showed the arm's end on the
  upright where the upright page shows bare skin. The sheared frame gives streaked standing pages.
- Not mended: the three planes above. Twisted's c lies far off its centre (the round's multiplier has size 0.82
  there: 0 at a centre, 1 where the bulb splits into four; its arm lies 53 degrees from the spine), and on those
  planes its solid still ends in flat faces.
- The tables stay: the spine drawn out, the lines that part the middle bulb from what hangs on its ends, the
  opening. Version 2 tried a closed form in their place and is withdrawn (below). Measured for a next try: the
  root `r` and the twist `kappa` give the spine as `r tanh(t / (1 - i kappa))`, within 0.003 to 0.008 of the drawn
  spine up to half way from a centre and 0.055 off for Twisted; and with `K = artanh(B(0)) / artanh(z_p / r)`
  (`z_p`: where 0 comes after one round; `B(0)`: the same in the bulb laid out as a disc, from the cycle's
  multiplier; `K = r D` at a centre) the map `tanh(K artanh(z / r))` lays the middle bulb out as nearly the unit
  disc for every c tried. With turns, one side and the arm's ends for the page across, such a closed form gives
  the centres' pages with fuller bulbs than the tables do; off the centre it falls apart, because it scales a
  height by a map that is right only near the spine.


The formula for space, version 2 (`formula2.py`, `formula2_page.html`): withdrawn. It lays a point down by a
mirror, and a mirror shows one quarter of the flat picture twice on each standing page: every bulb that does not
stand on a fold line comes twice (Twisted's upright page has two bulbs on top where the flat page has one).
`formula.py` had tried a mirror already (`FOLD`) and put it aside for the same reason. Its share of the turn, a
straight cone about the spine, does not end the quarter beside the page across at the arm's ends (what hangs on
the arm is copied into the page across) and cuts the bulbs on the arm where four or more bulbs meet. The number
it was chosen by (`walls`) counts breaks on the planes two cells share and is blind to both. What follows is
version 2 as it was written. It keeps part B's step and changes how a point lies down, and needs no table.

- What it takes from c: three numbers, all from the path of 0. `r`, the middle bulb's root. `q`, how many bulbs
  meet there. `kappa`, the twist there: `M` is the root's multiplier over one turn of its `q` bulbs and
  `kappa = arg M / ln |M|`. What hangs on the root winds about it as a spiral that turns `kappa` radians each
  time the distance grows e times. `kappa` is 0 on the real line, -0.010 for the Rabbit, 0.798 for Twisted.
- Step 1, the root's coordinate: `zeta = tanh((1 - i kappa) artanh(z / r))`, the height times the size of the map.
  It is conformal, puts the spine's ends at +1 and -1 and unwinds the spiral at both. It stands in the place of
  version 1's bent spine, its partings and its opening of the page across, which all mended the same winding
  with a table each. The spine's direction at 0 comes out as the root's direction turned by `atan(kappa)`:
  131.3 degrees for Twisted, where version 1's drawn spine has 133.2.
- Step 2, the lay-down: the smallest of |x|, |y|, |h| becomes the height; |y| smallest: place `(s|x|, |h|)`;
  |x| smallest: place `(s min(|y|,|h|), max(|y|,|h|))`; `s` the sign of h. It is made inside the middle bulb's
  share of the turn at each root (180 / q degrees either side of the spine: version 1's first rule) and within
  two spine half lengths of 0.
- Why this lay-down. The six planes where two of |x|, |y|, |h| are equal cut space into 24 cells with 36 walls.
  The solid has no cut on a wall where the two cells' lay-downs agree up to the half turn z -> -z, the one
  symmetry every Julia set of z*z + c has. Round each half of the spine and of the arm two of the four cells
  are flat and fixed, so 8 walls must break unless c is on the real line. Version 2's lay-down fits on the
  other 28 for every c; version 1's quarter turns break on 20, among them both diagonals of the page across.
  That was the flat part half way along the page across's outline in Twisted.
- Measured (`walls`: of the points either side of a wall keeps, the share one side alone keeps; all walls that
  can break together; version 1's turns in the same coordinate beside it):

  | c | version 2 | version 1's turns | version 2 without the twist |
  |---|---|---|---|
  | Basilica | 0.000 | 0.000 | 0.000 |
  | Rabbit | 0.009 | 0.030 | 0.006 |
  | Twisted | 0.063 | 0.175 | 0.101 |
  | Twisted, the centre of its bulb | 0.018 | 0.058 | 0.015 |
  | Rabbit, off centre (-0.08 + 0.70i) | 0.038 | 0.076 | 0.065 |
  | Basilica, off centre (-0.95 + 0.12i) | 0.032 | 0.092 | 0.059 |
  | 1/5 (0.3795 + 0.3349i) | 0.031 | 0.093 | 0.025 |
  | inside the cardioid (-0.4 + 0.3i) | 0.069 | 0.157 | 0.092 |

  The walls of the page across's diagonals and about the upright read 0.000 for every c. The twist helps off the
  centre of a bulb and costs 0.003 to 0.006 at a centre, where `kappa` is small but not 0.
- Other powers: for z^n + c the same step after `w = z^(n/2)` in the wedge of the nearest of the bulb's n ends,
  with `h <- (|z| + |h|)^n - |z|^n`. Not solved: that map shrinks a height to nothing at 0, so every height over 0
  is laid onto a place near 0 and kept, and a spike stands on the upright (the page shows it for c = 0, n = 3).
  Power 2 is not touched by this.
- The Mandelbrot solid (`mandel`): the larger of y, h is squared with x, the smaller is the height, c is added
  to the point stood up again. Both cuts through the real line are the Mandelbrot set. Not solved: between them
  the solid is thin sheets, because a height that gets c's height added every round stays only under about
  (1 - |m|)^2 / 4. The other solid tried, the points (c, h) that c's own Julia solid keeps, has a cliff all
  round the set's edge and a blade on every pinch.
- Open: the 8 walls that must break (0.13 and 0.21 for Twisted); the share of the turn as straight lines cuts
  the middle bulb's sides where 5 or more bulbs meet at the root; a c drawn to no cycle takes the flat formula's
  own fixed place as its root, which nothing checks; the tricorn and the burning ship have the Mandelbrot
  solid's step only (the burning ship's Julia sets come out whole with it: its sets have both mirrors); version 2 against `lie.py`'s test.


Version 1 alone (`clean_page.py`, `step_page.py`, `formula_step.js`): two pages that hold the rule tagged
`formula-v1` and nothing of versions 2 to 7. They are where the work starts over from.

- The clean page (`python slides/clean_page.py [--check]`, `site_formula/clean.html`). The ray-traced solid under
  rule 1 for the Basilica, the Rabbit, Twisted, San Marco, the Mandelbrot solid and a c of the reader's own
  (disconnected ones too), with the controls of the formula page (live sliders, the increment, iterations, colours,
  axes and grid, the views) and without its Rule box, its points picture and its notes on the later versions. The
  three cuts through 0 are made in the browser by the same shader. Checked: the shader's rule 1 against
  `formula.version(1)` on four cuts for the four fractals, nine typed c and the Mandelbrot solid (the least share
  both keep 0.9989), and `formula.version(1)` against the tagged `formula.py` on 40,000 points for eight c (no point
  differs).
- The step-through page (`python slides/step_page.py [--check]`, `site_formula/step.html`). One point of space
  walked through the rule a part at a time, forward and back: measured on the spine, the nearest of the three
  pages, whether a quarter may be made there (each test with its answer), the quarter, the square, standing up
  again, and whether it has left. Buttons for the Basilica, the Rabbit, Twisted, San Marco, a dendrite (c = i) and
  dust (c = 0.285 + 0.01i), and any c typed in; a list of points named by where they stand, and any three numbers.
  Two pictures: the fractal's own space with the lines the rule uses (spine, arm, upright, parting lines), and the
  point in the middle bulb's own measure, where the three pages are three flat squares.
- `formula_step.js` is version 1's step on one point in whole numbers, every part of it kept (`FS.lines(c)`,
  `FS.model(d).step(z, h)`). Checked against `formula.version(1)`: 20,000 points of space, 60 rounds, 14 c (the six
  buttons and one c for each way step 1 is made): no point is treated differently.
- A dendrite's c has no lines (`formula._draws`, `formula_c.js` `draws`). For c = i the path of 0 lands on a cycle
  of 2 that drives everything beside it away (multiplier 4 + 4i). `period` took that for a bulb's cycle and the
  rule was given the lines of a bulb that is not there (L = 3.99, A = 0.018). A cycle now counts only if its
  multiplier is no larger than 1: such a c is treated as dust is, the real line the spine and a quarter made
  everywhere. No c that has a bulb is changed by this.

## Part D's slides

Part D asks how the bare skin of a bulb is filled. Part C ends with three lines of bulbs on a bulb: on its sides
(the flat bulbs, xy), over its spine (the vertical bulbs, xz) and across its middle (the line of part C's slide 1,
yz). The skin between them lies in eight bare triangles. All four slides are a wish, made by the manual approach
(`mid.py` for slides 1 and 2, `skin.py` for slide 3 and `fill.py` for slide 4, whose heads say it in full; the
vertical bulbs are `wish.py`'s, by approach 3, the line across is `skin.py`'s).
What part D stands on is the solid part C ends with: the flat fractal, inflated, with the vertical bulbs approach 3
makes and the line across. The hand-made solids of part B's slide 1 are the picture of what is looked for, loosely;
nothing of part D is made from them (`skin.py`, `mid.py` and `fill.py` read `wish.py`, `lines.py` and `base.py` only).
In the tool the part's tab says "Surface bulbs: what we expect" (`build.py` changes the frame page's words for it).
The bulbs' names (xy, xz and yz bulbs; 0, 45 and 90 by degrees) are part C's, from its slide 1.

| Slide | Folder | What it tells |
| --- | --- | --- |
| 1 | `dt/` | Techniques to fill a triangle: a catalogue. A triangle of skin has the corners 1 (the end of the spine, a 0 bulb), 2 (the xy bulb, 90) and 3 (the xz bulb, 90), and a 45 bulb halfway along each side. A line is filled by the flat edge itself (between two bulbs that are next to each other stands the largest bulb between them, and so on); for a triangle nothing is given. The menu "Technique" lays out six, each one move that is made again on every piece it leaves: to the corners (a bulb in the middle, 4, joined to the three corners); to the sides (joined to the 45 bulb of each side); to both; split in four (no bulb in the middle: the three 45 bulbs joined to each other); a triangle in the middle (three bulbs, 4, 5 and 6, each between two corners); circles (the largest circle between the three sides, then the largest in each gap). Four steps: the bare triangle, then the move once, again and again, as red lines and points on the skin. Nothing is put on the skin here |
| 2 | `dm/` | What each technique gives: the same menu, each technique carried out. Two things are the same for all six. A point gets the bulb that is next to the most of the bulbs its lines go to; a line gets the flat edge's stretch between the bulbs at its two ends, laid as large as it takes to fit. Five steps: the triangle; the first move (the bulbs of its points, its lines in red); its lines filled; again in every piece the first move leaves; the result on all eight triangles. The line under each step is made for the technique and the fractal that show: which bulb a point gets, whether it is the only answer, and how many times as large the lines are laid |
| 3 | `d2/` | Filling the skin between the lines. An older filling, which does not ask for a bulb in the middle. A bare triangle of skin (red) lies between three lines of bulbs: the flat edge (xy bulbs), the line over the spine (xz bulbs), and the line across (yz bulbs). Each of the three is set into the triangle again and again, smaller towards the corner across from it: across the spine, along the spine, and level with the plate. Then the skin itself is raised to them, and bulbs hang along lines in three directions |
| 4 | `d3/` | Other ways to fill the skin. On slide 3 nothing makes two lines agree on the bulb at the place where they cross. Here every place gets one bulb, of one size, and the menu "Filling" chooses how. Filling the space: the widest bulb that fits stands in the triangle, then the widest that fits in what is left, again and again, smaller bulbs under the sides of larger ones, until hardly any bare skin is left; nothing of the flat fractal is in the sizes. Split in four, sized by the flat fractal: a bulb stands in the middle of the triangle, a copy of the xy bulb that hangs between the bulb halfway along the spine and the end of the spine; the biggest bulb on each side is joined to the other two, which gives four triangles, and each is treated the same, with copies of the next smaller xy bulbs. A bulb in every gap, sized by the flat fractal: the largest circle between the three sides, then the largest in each of the three gaps it leaves, and so on, the bulbs sized as in the split |

- Slides 1 and 2 (`mid.py`; `dt/`, `dm/`). Two bulbs of the edge are NEXT TO each other when no bulb as large as
  the smaller of them hangs between them (`mid.next_to`; by the angle as a share of a quarter: they are 1 / 2^L
  apart, L the level of the smaller). 0 and 90 are; 45 is next to 0 and to 90; 22.5 to 0 and to 45; 67.5 to 45 and
  to 90. The flat edge fills a line that way, and part C's line across is made so (between two 90 bulbs a 45 bulb,
  and the stretch from 45 to 90 on either side).
- The two rules that are the same for all six techniques. A point's bulb (`mid.pick`): of the bulbs smaller than
  every bulb the point's lines go to, the one next to the most of them; when several are as good there is no
  single answer, and the larger is drawn (or, where a line cuts a corner off, the one towards that corner's bulb).
  A line's bulbs (`mid.plan`, `_Work.line`): the flat edge's stretch between the bulbs at its two ends, with every
  bulb that hangs on it, laid whole and as many times as large as the line is longer than the stretch is on the
  flat edge. Between two bulbs of one kind the flat edge has no stretch: halfway along such a line stands the bulb
  the first rule gives for the two, and each half is the stretch to it. A point's bulb is as large as the mean of
  its lines says; the lines need not agree, and the slide tells the numbers.
- What comes of each (counted; `mid.told` gives slide 2 its lines for the fractal that shows). 1, to the corners:
  the bulb on 4 is to be next to 0, 90 and 90; a 45 bulb is, and no other, and on the Basilica and the Rabbit the
  three lines agree on its size (1.20, 1.20, 1.20 times as large; 1.14, 1.26, 1.20). The round after: between 90,
  90 and 45 a 67.5 bulb; between 0, 90 and 45 a 22.5 bulb or a 67.5 bulb, each next to two of the three: no single
  answer. 2, to the sides: next to 45, 45 and 45; a 22.5 bulb and a 67.5 bulb both are: no single answer. 3, to
  both: no bulb is next to all six; a 67.5 bulb is next to five. 4, split in four: every joining line runs between
  two 45 bulbs; halfway a 22.5 bulb (the line that cuts corner 1 off) or a 67.5 bulb (the two that cut the 90
  corners off). 5, a triangle in the middle: the bulbs 4, 5 and 6 are each next to two corners: three 45 bulbs, the
  sides' 45 bulbs again, one row in. 6, circles: the first circle lies between the three corners, a 45 bulb as in
  1; every later circle lies between two bulbs that are next to each other, so there is one answer everywhere
  (22.5 and 67.5; then 11.25, 33.75, 56.25 and 78.75). But the flat edge's bulbs do not touch each other: a circle
  is several times as wide as the bulb that stands in it (7, 4 and 3 times for the first one on the Basilica, the
  Rabbit and the Twisted fractal) and stays nearly empty.
- How many rounds (`mid.ROUNDS`, `mid.DRAWN`): slide 1 draws three rounds of every technique as lines and points
  alone; slide 2 makes two rounds with their bulbs (three of the circles).
- The skin of slides 1 and 2 (`mid.at`, `mid.put_skin`) passes through the triangle's three sides as they are: the
  xy line, the xz line and the yz line (the Twisted fractal's yz line overhangs the flat body's outline, so no skin
  that is a height over the plate passes through it). Every line across the spine is the yz line again, made as
  much smaller as its two ends lie nearer each other and rotated onto them. The three lines are fractal edges,
  full of small bends, and a skin of such lines is ridged all over: so away from its sides the skin follows each
  side's even run (through its 0, 22.5, 45, 67.5 and 90 bulbs) and takes up a side's own bends only within 15
  hundredths of the triangle from that side. Each triangle is drawn as a shell of its own (`wish.Scene.graft`,
  `anywhere`), the yz line without its own body (`skin.put_yz`, `body=False`), which lies under the skin.
- The circles (`mid.py`, technique 6) lie on that skin: a circle is the skin's places as far as its radius from
  its middle, straight through space; it touches a side where the side comes as near its middle as that, and
  another circle where their middles are as far apart as both radii together. Its bulb stands on its middle.
- Slides 3 and 4 are older than part C's yz line as it is now (90, 45, 90): they still stand on the line as it was
  first made (the flat edge from 0 to 90), and their pages say so. They are to be made anew.
- The line of slides 3 and 4 (`skin.fit`, `skin.where`, `skin.put`). The copy is the bulb itself with every bulb on its edge but the
  two over and under the middle (those are the vertical bulbs already). It is stood upright about its spine, as
  part C stands a bulb upright, then rotated a quarter round the upright line through its middle: the far end of
  its spine comes to the xy bulb on the left, the root end to the one on the right. (The other way round gives
  the mirror image; the choice keeps the directions spine, across, up in their order.) Then it is laid into the
  room it has, between the two xy bulbs' roots and the two xz bulbs' roots.
- How a copy is laid (`skin.profile`, `skin.fit4`, `skin._target`). Evenly round: the flat fractal counts the
  points of a bulb's edge by an angle, and the rim is laid by that angle, so the point that lies a share of the way
  round a quarter of the edge comes to lie the same share of a quarter round the middle of the cut. The bulb
  halfway round a quarter stands at 45 degrees, halfway between the xy bulb and the xz bulb. (Laid as the flat
  outline lies, it stood nearer the xz bulb, because the outline is longer than it is wide: at 53 degrees on the
  Basilica, 58 to 59 on the Rabbit, 55 to 63 on the Twisted fractal. And the Twisted fractal's outline is an S,
  which laid an S of its own across the bulb: a second twist over the one that is there.) How far out the rim lies
  at each angle is the flat rim's own measure, the mean of its four quarters, so all four quarters of a cut are
  alike. A bulb that hangs on the rim is not warped: it goes with its root, whole, rotated and made as much larger
  or smaller as the stretch of edge about its root is when laid. The copy's own body is a lens between the laid
  rim's two sides.
- Every copy is laid by the bulb's own spine (`skin.own_frame`, `skin.where_own`): its four roots are counted from
  the spine (how far along it, how far to its left, how high), the copy is laid in those three numbers and laid
  back along the spine. On the Basilica and the Rabbit, whose middle bulbs have a straight spine, that changes
  nothing. On the Twisted fractal the spine bends and does not run through the middle of the bulb (the place of
  the spine a line across leaves from lies up to 0.12 off the middle between the two xy bulbs, where the line is
  0.5 long), and the copy bends with it: a line across the spine stands highest over the spine, under its xz bulb.
- From xy space to xz space (`skin._laid`). The xy bulbs hang where the flat fractal has them, and an xy bulb and
  its partner across the spine need not hang at the same place of the spine: on the Twisted fractal the two over
  and under the middle hang at 0.34 and at 0.66 of the spine's length. The xz bulbs are the same bulbs in a space
  of their own, a warped one, where each stands over the spine and the two of a pair over one place of it (those
  two over 0.49 and 0.51). On the Basilica the two spaces are the same, on the Rabbit nearly. A line across the
  spine goes from the one to the other. Where it leaves an xy bulb it stands at that bulb's own place of the
  spine and climbs the bulb's side there as the swollen flat body does, straight across the spine; where it meets
  the xz bulb it stands at the xz bulb's place. Between the two, how far along the spine a point of the rim lies
  is mixed by the angle a round the middle of the cut: cos(a) squared of the xy bulb's place, sin(a) squared of
  the xz bulb's. So the yz bulb at 45 degrees stands halfway along the spine as well, and the line leaves both
  bulbs square to the spine. How far to the left and how high a point lies stays as said above. (Before, the
  line ran straight from one xy bulb to the other: a slanted wall through the bulb, which lay 36 degrees off the
  direction across the spine on the Twisted fractal and cut through the side of the swollen body where it left
  the xy bulbs.) Against that the Basilica's lines have not moved, the Rabbit's by 0.02 hundredths of the spine's
  length at most, and the Twisted fractal's by 4 hundredths at most (the yz line) and 3 (the other two). The
  lines along the spine and the level ones are laid as before; they hang on the yz line and go with it, and
  so do slide 4's triangles and their charts.
- The three families of lines of slide 3 (`skin.pairs_of` and `skin.put`; `skin.more_lines` and `skin.put_line`).
  Every one is the bulb's own rim again, laid on four roots as the yz line first was. Across the spine: for every pair of
  xy bulbs, one on either side of the spine, between their two roots and the roots of their two xz bulbs.
  Along the spine: for two xy bulbs of one side that hang as far from the two ends of the spine, its ends on
  their roots and its top and bottom on the yz line. Level with the plate: for the same two, its ends on
  the roots of their xz bulbs and its sides on the yz line. So one more line of each family across a
  triangle joins the middles of its three sides. In steps 1 to 3 the copies' own bodies are drawn at 0.4 of their
  thickness (`SLAB` in `d2/frames.py`), so that the copies of one family do not run into each other.
- The raised skin (`skin.loft`, `skin.lofts`, `skin.loft3`, `skin.raise_skin`). Across the spine: a place of the
  bulb lies on one line across. Seen from above every such line goes as the yz line does: it leaves the spine
  square to it, over the place its xz bulbs stand at, and bends over to its partner point of the edge
  (`wish.pairs`) on that side, which lies before or behind that place of the spine (`skin._mix`: how far it has
  bent over at each share of the way across; `skin._rays`: the lines, evened out until no two of them cross
  inside the bulb, which on the Twisted fractal takes a fifth of their unevenness away). The skin stands there as high as the rim
  of the bulb's copy would, were a pair hanging just there; how high such a line stands is known at the pairs and
  goes evenly between them. That is a tent over the lines of the pairs, with its ridge over the spine. For the
  other two families the outline of a copy is laid into the grid for every point of the edge, and each place
  keeps the highest. The three skins are not one surface (they would be for a rim that is an ellipse or a
  diamond), so the skin shown is the highest of the three: no copy stands out of it. The highest and the lowest
  of the three differ by a tenth of the skin's mean height on the Basilica, a sixth on the Rabbit and a fifth on
  the Twisted fractal, and the skin shows creases where one takes over from another. The raised skin never stands
  lower than the swollen flat body. The heights are evened out over two grid steps (`skin.LOFT_EVEN`). While the
  skin rises, the copies of the bulb grow thin (their own bodies would stand out of the raised skin); their bulbs
  stay.
- On the Twisted fractal the skin has folds that run from the ridge towards the inlets of the edge, and two or
  three small lumps where a spike of the flat body stands out of it: a proof of concept there.
- Only side bulbs that have a spine of their own get lines (0.02 or longer): the Basilica's middle bulb has nine
  lines across the spine, eight along it and eight level ones; the Rabbit's and the Twisted fractal's three, two
  and two.
- Slide 4's skin (`fill.surface`, `skin.raise_skin(..., across=True)`) is raised to the lines across the spine
  alone: it passes through all three sides of every triangle and is one even surface, where slide 3's skin, the
  highest of three, has creases. Each of the eight triangles has a chart (`fill.chart`): every place by how far
  along the spine it lies and how far round the spine from the flat edge, counted evenly along the skin of the cut
  across the spine. The three sides are read from what is there, at 33 points each; inside, a point halfway
  between two has the mean of their numbers.
- A bulb on the skin (`fill.template`, `fill.template_wide`, `fill.stand`, `fill.put`) is a copy of one of the
  bulb's own xy bulbs, with all that hangs on it. Its root stands on the skin and it stands straight out of it.
- Filling the space (`fill.tight_packing`, `fill.line_bulbs`, `fill.tight_bulbs`). The widest bulb that fits,
  then the widest that fits in what is left, and so on, worked out in a flat triangle with the three sides'
  lengths. What fits: a bulb stands on one point and is widest halfway up, so a smaller bulb has room under a
  larger one, and two bulbs of one shape that stand side by side touch all along their sides when their roots are
  as far apart as the smaller one is wide. So a bulb fits at a place if every bulb at least as wide has its root
  that far away, if the place is not nearer to a smaller bulb's root than that one is wide, and if it keeps half
  its width inside the triangle's sides. The bulbs that stand on the three sides already (xy, xz and yz bulbs,
  and the body at the end of the spine) take part with their own widths. The smaller bulbs crowd towards the
  roots of the larger ones, as the flat fractal's bulbs crowd towards the root of a larger bulb. At most 90 bulbs
  stand on a triangle (`fill.TIGHT_MOST`), 720 on a bulb's skin, in up to nine rounds (a bulb that touches bulbs
  of the rounds up to r is of round r + 1); the slide's steps show three rounds and then all. The first bulb is
  3.3 times as long as the xz bulb on the Basilica, 3.8 times on the Rabbit and 3.9 times on the Twisted fractal
  (the slide's own figures, `d3/frames.py`, `lines`): the room
  between the lines is far wider than the bulbs on the lines, so filling it takes bulbs larger than those. The
  count takes the skin for flat and the bulbs for standing side by side: where the skin bends away the bulbs
  stand a little apart, and what hangs on a bulb's own edge reaches past its neighbours (on the Rabbit and the
  Twisted fractal a bulb's side bulbs are long). The picture is taken from further off than the other two
  choices' (`ROOM` in `d3/frames.py`).
- The sizes of the other two choices are the flat fractal's own (`fill.flat_bulbs`, `fill.level_long`). Count the
  bulbs of the flat edge by levels: the bulb halfway along the spine is of level 2, the biggest between it and an
  end of the spine of level 3, the biggest between two neighbours of levels up to L of level L + 1 (the bulb at
  the edge angle of an odd number over 2 to the L). A triangle of skin lies between two bulbs of level 2 (the xy
  bulb and the xz bulb halfway along the spine) and the body at the end of the spine, so the bulb in its middle
  is a copy of the xy bulb of level 3, as long as that one is; a bulb between bulbs of levels up to L is a copy of
  an xy bulb of level L + 1, the one that hangs as far from the end of the spine as the place on the skin lies. On
  the Basilica the levels 2 to 5 are 0.191, 0.081, 0.034 to 0.043 and 0.025 long. Where the flat fractal's bulb of
  a level is too small to have a spine of its own, a larger one is made smaller: a level down is 0.42 times as
  long on the Basilica, 0.41 on the Rabbit, 0.48 on the Twisted fractal (level 3 against level 2). A bulb shorter
  than 0.004 is not made (`fill.LEAST`).
- Split in four (`fill.split_bulbs`, `fill.split_net`): three splits, so sixty-four small triangles in each of
  the eight. Bulbs stand in two kinds of places. In the middle of a triangle: of the whole triangle (level 3), of
  the four the first split makes (level 4; the middle one of four has its middle where the triangle it was cut
  from has it, and the bulb there stays), of the sixteen (level 5) and of the sixty-four (level 6). And where a
  joining line is cut in its middle by the next split (the first split's three points are bulbs that stand
  already, of level 3; the second split's are of level 4, the third's of level 5). That is 85 bulbs to a triangle,
  680 on a bulb's skin.
- A bulb in every gap (`fill.packing`, `fill.gap_bulbs`): the circles are worked out in a flat triangle with the
  three sides' lengths and laid into the chart from there (a triangle of skin is not flat, so a circle is one
  only nearly). Four rounds: 1, 3, 9 and 27 bulbs to a triangle, of the levels 3 to 6: the first is 0.4 times as
  long as the xz bulb (0.5 on the Twisted fractal).
- With the flat fractal's sizes most of the skin stays bare: a bulb is about a tenth as long as the stretch of
  edge it hangs in the middle of, and what is a tenth along a line is a hundredth of an area. That is why the
  first choice does not take them.
- A copy that is laid small is drawn from fewer places of the grid, one laid large from more
  (`wish.Scene.graft`, `size`; `wish.laid_stride`): a line of slide 3 that is laid a quarter as large as the rim
  takes every twelfth place where the rim takes every third, and the first bulbs of "Filling the space", three
  times as large as the flat bulbs they copy, take every place. The patches of every solid are then about as
  large in space, and a page holds no more places of a small copy than it can show. (A copy is laid along a bent
  line, so its places pack less tightly than those of a solid that only moves and rotates; with every copy from
  every third place slide 3's page was 38 MB, over the 32 MiB a file of an artifact may have.) The yz line is
  kept whole: it is also drawn on its way, where it lies as large as the rim (`skin.put`, `moves`).
- Slide 3 has no menu. Slides 1 and 2 have the menu "Technique" (six choices) and slide 4 the menu "Filling"
  (three) (for `cslide.py` their "ways": while a choice's shapes are recorded `wish.WAY` is its number, which
  `dt/frames.py`, `dm/frames.py` and `d3/frames.py` read; every Scene there is set to approach 3). Their steps
  are one frame each, and the pages of slides 1, 2 and 4 open with the finer solids (`OPENS_WITH`), since most of
  their bulbs are small. All four slides have Standard and High, and no Custom. `python slides/cslide.py dt` and
  `python slides/cslide.py dm`, each then with `--way 2` up to `--way 6` and with `--page`; `python
  slides/cslide.py d2`; `python slides/cslide.py d3`, then with `--way 2`, with `--way 3` and with `--page`.

## The page of a slide

Play goes on from the step that shows; pressed while playing, it pauses. The button of the step that plays fills
from left to right. A fractal button keeps the step.

The picture of a slide of part A or part C is drawn in the page while it shows. No finished picture is kept in the
page. So it can be rotated by hand at any moment, also while the slide plays, moved nearer and further (Zoom in,
Zoom out), set back to the slide's own eye (Reset view), and drawn finer: the menu Resolution has Standard, High and
Highest. A click on a surface zooms in on that place: the place comes to the middle and twice as near, over half a
second (`clicked` and `fly` in `cslide_view.js`; up to 120 times, further after Sharpen this view; with Shift, or the other button, it goes back out).
A press that moves more than 5 pixels or lasts longer than 0.6 seconds is a drag, not a click. Part A's pictures
and the older parts zoom on a click the same way (`frame.html`: `zoomPick`); a double click does nothing more.
Standard is every third place of the grid the solids are worked out on (a place is 0.0014 units of space). High is
every place of that grid. Highest, on slides 1 to 7 and 10 of part C, the first inflation of its slides 8 and 9 and slides 2 to 6
of part B, is every place of a grid four times as fine (0.00035 units): twelve times Standard's fineness each way. At the slide's own eye a place of Standard is under two pixels of
the picture, so the levels look alike until the picture is zoomed in: High tells from about four times nearer,
Highest from about six (from eight on part C's slide 10; see "the tiles" below). While a step plays the picture is drawn at Standard, so that the
motion runs; the finer picture comes when the slide rests. A page opens with Standard, unless its slide names
another choice (`OPENS_WITH` in its `slide_common.py`): part C's slide 7 opens with Highest, because two of its
steps end close to a small bulb.

- Part C (`cslide_view.js`, needs WebGL 2). `cslide.py` asks the slide's `frames.py` for every frame with nothing
  drawn and records its shapes (`wish.REC`): solids, lines, upright surfaces, dots, labels. A piece that moves is
  another solid in every frame; of those only a few are kept, and every other one is the blend of up to four of
  them that comes closest (no place further off than 0.003 units of space). The graphics card does the blending.
  A blend needs the same patches in every solid of a rise. Ways 2 and 3 stretch patches little by little, so there
  `wish.py` asks once which patches are torn, of the piece upright and thin (`_mesh`), and a rising place goes a
  path that is a sum of four of its places (`_rise`).
  A slide with the menu "Vertical bulbs" holds, for every fractal, the shapes of ways 2 and 3 beside those of way 1
  (`shapes_<k>w2.json`, `shapes_<k>w3.json`). Their finer solid in a page by itself is from every second place
  (`WAY_FINE`); in the tool they have tiles like way 1, High's and the finest grid's. A
  slide can keep other finer solids (`FINE` in its `slide_common.py`; `WAY_FINE` for the other ways, one row for
  all of them or `{way: row}`; `WAY_FINE_OF`, `{fractal: row}`, for one fractal's other ways), and a shape with
  fewer finer solids than the menu shows its finest for the choices beyond it.
  The place the tool is published to takes 32 MiB a file and 256 MiB for all files together, and every fractal
  three times is more than either. Two things make it fit.
  The shapes of another way are *pared* against the first way's of the same fractal (`pared` in `cslide.py`):
  every piece of them that way 1 holds byte for byte is left out, and the viewer lays the two blocks one after the
  other (`under`). What does not stand upright is the same in every way, so this takes out three fifths of the
  numbers before packing: the other ways of all slides are 73 MB in place of 104, and the Basilica's ways 2 and 3,
  which are way 1 to the last bit nearly everywhere, 2 MB. The page check makes every pared block whole again and
  holds it against the kept one. The menus of part B's slides 7 to 10 are pared the same way.
  And in the tool, `build.py` takes the shapes of ways 2 and 3 out of a page over 20 MiB (`apart`) and writes each
  as a file beside the page (`slide-06.3w2.json`: slide 6, Twisted, way 2). The page keeps the file's name in the
  shapes' place (`from`), and the viewer reads the file when that way of that fractal is first shown (`whole` in
  `cslide_view.js`): the picture dims while it is read, and a read that fails is tried twice more. The slide's own
  page, as `cslide.py` makes it, is still one file with everything inside. `check.py` holds each such file against
  the page that names it and adds all files up (`python check.py --other N` counts N bytes more, for slides 1 and
  11 of part B where they are stand-ins here). All parts in one tool come to 1,083 MiB with the tiles below, more
  than four times what one place may hold; so the tool is built as twelve (see "Building"): parts A and B at 116 MiB,
  part D at 73 MiB, and part C in ten places: slides 1 to 5 with approach 3's finest solids 219.2 MiB and slides 6
  and 7 with them 206.7; slides 2 to 5 with approach 1's 190.1 and slides 6 to 8 (slide 8's first inflation) with
  them 211.1; slides 2 to 5 with approach 2's 205.4 and slides 6 to 8 with them 226.4; slide 8's inflations 1
  and 2 with approach 3's finest solids 187.7, its inflations 3 and 4 117.2, its inflations 5 and 6 with slide 9
  186.1, and slide 10 with its finest solids 224.4.
  (With the finer solids in tiles, slides 6 and 8 of part C and slide 4 of part D are still over 20 MiB and have
  such files.)
  *The tiles.* In the tool the finer solids do not lie in the pages either. `cslide.py <slide> --tiles 1` cuts the
  solids of every place of the grid into tiles, and `--tiles 4` those of a grid four times as fine
  (`SLIDES_GRID`, `base.GRID`: nothing else is ever worked out on it; `wish.rise` solves the inflation of its ten
  million places by conjugate gradients with a two-grid step before each, in half a gigabyte where the direct
  solve takes more than eleven). A tile is 253 patches each way with a ring of one more patch all round, which
  is not drawn: with it a place on a tile's edge faces the same way in both tiles that share it. Its places are
  whole numbers of 16 bits, counted in steps of one lattice for the whole solid (so that a place two tiles share
  is the same in both, to the last bit), each the difference to the one before, deflated: about 0.2 bytes a
  place of a solid that lies flat and 0.7 of one that stands upright. A solid's tiles are kept once under
  `slides/tiles/`, under a name made from their bytes, and a slide keeps which solids its steps end on
  (`tiles_<k>_g1.json`, `tiles_<k>_g4.json`; `tiles_<k>w<way>_g1.json` for another way). `build.py` lays the tiles
  of a part's slides out beside its pages, each solid once however many slides, frames and ways show it:
  `c/t<k>.json` (which tiles a solid has and where their bytes lie) with `c/t<k>a-NNN.txt` (High) and
  `c/t<k>b-NNN.txt` (Highest), and takes the finer solids out of the pages. The place the tool is published to
  serves pages, text, pictures and the like, and no file of bare bytes: so a file of tiles is text. `dense.py`
  writes 13 bits as two letters out of 91 (such a text begins with `~`; the viewer's `bytesOf` reads it, and
  base64 as before): 7.7% shorter than base64, which took part C from 253 MiB to 234 with nothing lost.
  Where part C's room goes, in its slides 1 to 7: the pages and the files of shapes beside them 79 MiB, High's
  tiles 39, and the finest grid's tiles of one approach 112 to 132 (for the Basilica, the Rabbit and Twisted:
  approach 1 15.1, 37.8 and 59.4 MiB; approach 2 15.1, 38.8 and 73.7; approach 3 16.4, 40.1 and 75.1). The
  Basilica's finest solids are nearly the same in every approach; the Rabbit's and
  Twisted's are not, so all three approaches together would be about 300 MiB of finest tiles alone: they are
  dealt out by approach, and each approach's slides to two tools (see "Building"). (Slides 1 to 7 with approach 3's
  finest solids are 255.1 MiB in one tool, less than a mebibyte under what one place may hold: they go to two all the
  same, as the other approaches' do, so that a slide may still grow.) The tiles' packing is near what it can be: second
  differences came out 37% larger and a guess from the row before 30% larger, and LZMA, 18% smaller, has no
  reader in a browser.
  High reads all the tiles of the frame that shows. A whole shape on the fine grid is 35 to 80 million places,
  more than a graphics card should be asked to hold: Highest shows the tiles of the part of the shape the reader
  looks at, once that part holds no more than 8 million places (`TILE_MOST` in `cslide_view.js`; from about six
  times nearer than the slide's own eye, where a place of High is three or more pixels). It reads them when the
  picture has stood still for a moment and shows each over High's as it comes; the card keeps 14 million
  places of tiles at most. Every way has both kinds of tiles (`--tiles 1 --way N`, `--tiles 4 --way N`); a tool
  holds the finest of one approach, and for another the menu's choice leads to the tool that holds them (see
  "Building").
  *Slide 10's finest tiles.* On part C's slide 10 the middle bulb stands at seven angles about its spine: seven
  solids that lie in one another, 84 to 108 million places with the rest. A tile holds both skins of its solid, so
  its box reaches from one skin to the other, and by the tiles' boxes the part in view never came under 8 million
  places (8.3 million still at 66 times nearer): Highest never showed. Three things changed that, in slide 10's
  page alone so far (the other slides' pages carry the viewer as it was). (1) A tile of the finest grid has the
  box of its upper side and of its lower side beside its own: `cslide.py c8 --sides` reads the tiles back and
  writes `slides/tiles/<name>.sides.json` (a solid cut into tiles from now on gets it at once, `keep_sides`),
  `build.py` adds them to the tile's row for the slides named in `SIDED` (12 numbers more: a row is 17 or 29
  long), and `check.py` holds each side's box inside the tile's. A tile is in view when one of its sides is
  (`shows`). (2) From eight times nearer (`ZOOM_NEAR`), while the view still holds more than 8 million places,
  the viewer draws High's tiles into a small picture of depths (`VEIL`, 256 cells across; `veiled`) and drops a
  tile whose sides in view all lie behind the nearest surface there by more than 0.006 units (`VEIL_BACK`;
  `hidden`). (3) If that is still more than 8 million places, it takes the tiles nearest the middle of the picture
  first, up to 8 million places, and draws them over High's (`nearest`; `#pic3d[data-tiles]` then reads
  `4 N over 1 M`). Measured on the Basilica: 8 times nearer, 22.7 million places are left in view (the middle of
  the picture is fine, the rest is High's); 18 times, 5.5 million in 57 tiles, the whole view fine; 39 times, 2.1
  million. The Rabbit and Twisted show the whole view fine from 32 times nearer.
  The manual approach counts several lengths in grid steps (how near two bulbs touch, how long a patch may be
  before it counts as torn): on the finer grid they are the same lengths of space (`* B.GRID` in `wish.py`), so
  the finer solids are the same shape, only finer. Which of the smallest bulbs are told apart still depends on
  the grid (Twisted with its vertical bulbs, inflated: 92 solids in place of 85). So a slide that chooses a bulb by measure
  keeps the choice of the pictures' grid and follows it on the finer one (slide 4's bulb, which slides 7 and 8
  show too: `cache/c2_target_<k>.json`, the place its spine begins), and slide 7's points, which are drawn as
  marks and lines only, are not looked for on the finer grid at all. A bulb spine is kept as places 0.004 apart
  with straight stretches between them, three steps of the pictures' grid; on the finer grid every stretch would
  show on an upright wall as a flat face with a small step at its end, so there the solid is laid along the
  spine rounded through the same places (`LINE_FINE` in `wish.py`). And a place of a tile is rounded to its
  lattice (about a ninth of a grid step on the finest), which would show as fine streaks in the shading: the
  view evens the directions the surface faces out over neighbouring places (`TILE_EVEN` in `cslide_view.js`).
  A page by itself has no tiles: it holds High in itself and shows High for Highest. A fractal of the reader's
  own has no tiles either.
  A solid takes every third place of the grid it is worked out on. For the frame each step ends on, the page also
  holds the solid from every place (High). A label is fastened to the place
  of space it points at, so it stays on its thing when the picture is rotated; words that name no place
  stay in their corner of the frame. A line or a dot that belongs inside a solid
  (a bulb spine under a swollen bulb, a point that is kept, its way there) is recorded as seen through
  (`wish.rec`): it is drawn once more, faint, over the solid that hides it.
  A frame's view says where the eye stands: how high above the plate and, if the slide wants it, how far round to
  the side (`wish.View`'s `az`). A frame may have two views (`wish.View`'s `pane`, each with its stretch across
  the picture): then the same shapes are drawn twice, side by side, each with its own eye and measure, with a thin
  line between them; a label belongs to the view its line begins in. What the reader rotates, moves or zooms goes
  for both.
- Part A (`alive.py`, `alive.js`). A slide is one step of `frame.html`'s part A, or two of them one after the
  other, with the step's slider moved by the slide's player. The slide's page carries the engine of `frame.html`
  (its script up to the end of part A, about 0.27 MB) and the engine draws each frame when it is due.
  `alive.py` changes eight places of that script, each found exactly once or the run stops: the size the engine
  draws at can be set (680 x 380 units at 2, 3 or 4 places per unit, and a flat page from as many more places), a
  frame can be set from outside, and the Rabbit gets a step with 36 pages. Slides of one fractal only show no
  fractal buttons, and the one slide with a single picture shows no step buttons.

Slides 2 to 10 of part B are shapes in space like part C's (`b2/` to `b10/`, see the table
above), with the Resolution menu where the page has room for finer solids (slides 8 and 9, with six and twelve choices for each of
three fractals, have not). Slides 2 to 6 have Standard, High and Highest, with tiles as part C's slides have them (`b/t<k>.json`);
slides 7 and 10 have Standard and High, and High's tiles for every choice of their menus. On slide 7 the five picks of the new point are a menu beside the fractal buttons, on slide 8
the six entries of the two points are, on slides 9 and 10 the twelve options (in three groups); the tool keeps part C's menu "Vertical bulbs" to part C, so they do not change
one another. The counted shapes are shown whole (the old pictures show the part of the fractal that was counted).
Slides 9 and 10 have no second shape beside the first and no picture of all twelve. The lines of slides 7 and 8 are the old slides', with their counted numbers: a
slide's `frames.py` may give `lines(k, way)`, the lines for a fractal and a choice of its menu, and the page shows
them in place of the fixed lines. What the old pictures had and these do not: the height gauge at the side (slides 4 and 5), the slider of
slide 4 (its last step now plays every height, one after the other), the haze and its switch of slide 6 (that step
is left out), and anything faint or see-through other than a whole sphere (a solid is there or not; the sphere that
is carried along with its circle is a net of lines). Slides 1 and 11 still show finished pictures, from one
eye: they have no picture in space and no Resolution menu yet. Their pictures are put together from many drawn
pieces (lists, small pictures side by side, counted shapes), each slide in its own way and with a page maker of its own.

Part B's slides each have a player of their own (`s1/page_script.js` and so on), older than this one: a press on
Play always begins anew. `slides/port_player.py` writes the same Play, pause and filling button into each of them
(for the slider of slide 4, the switch of slide 6, the lists of slides 7 and 8 and the options of slide 9 in their
own way). `python slides/port_player.py --pages site/b` changes pages that are built already, and that is how the
test page's part B got it. The scripts in the slides' folders are not changed yet: each has a `try_page.py` that
expects the old Play and runs only with Windows' own script host, so `--write` refuses until those are brought up.

A slide's lines under its picture take the room of the line that shows, not of the longest one, and the tool gives
the slide's frame the slide's own height, also when the slide gets shorter (`tallest` in `build.py`): no white
blocks between the texts and no empty room under them.

Inside the tool the slide's own buttons are shown by the tool, in two rows that stay in sight. At the top stay the
parts on one row, under them Back, the slides and Next, and under those the fractal buttons with the picture's own
controls (the menu "Vertical bulbs" on a slide that has it, Zoom out, Zoom in, Reset view, Resolution). A thin line
stands between the groups of a row: between the fractal buttons, each menu and the view's buttons, and before Play;
none where the row goes on in a new line (`wrapped` in `build.py`). The steps and Play stand
in a row at the bottom of the window, with Back and Next once more in a row under them, while the slide runs below
it, and under the slide once its end is in sight.

## Building

The scripts need Python with numpy, scipy and Pillow. `try_tool.py`, the `look_page.py` of slides 9 to 11 and
`cslide.py --look` need Chrome or Edge as well, and use `tools/shot.py` of this repository. `try_page.py` uses the
script host that comes with Windows.

    python slides/pickshape.py              # the shapes of the five picks: slides 7, 9 and 11 draw them
    python slides/pairshape.py              # the shapes of the six pairs and the twelve options: slides 8, 9 and 11
    python slides/mend/more_facts.py
    python slides/mset.py                   # the Mandelbrot set's shapes and their checks: slide 10 draws them
    python slides/make_all.py               # slides 2 and 3
    python slides/s4/make_slide.py          # and so on for s5 to s11
    python slides/lie.py                    # the test of part C's slides 7 and 8 on a grid of space, and its numbers
    python slides/cslide.py cw --way 2      # a slide with the menu "Vertical bulbs" (cw, cy, c2, c4, c5): its shapes in way 2, and the
    python slides/cslide.py cw --way 3      # same in way 3, before the slide itself is built
    python slides/cslide.py c1              # and so on for cw, cy, c2 to c6, c9 and c8; add --look to try the built page in a browser
                                            #   (c6 has two menus: --way 2 to --way 15 first; c9 a menu of inflations: --way 2 to --way 6 first)
                                            # --page: only the page anew, from the shapes that are kept
                                            # --fine: only the finer solids (High) anew, then the page
                                            # --tiles 1, --tiles 4: the tiles of the finer solids for the tool (see "the tiles");
                                            #   with --way 2 or --way 3: that way's
                                            # --sides: for the finest tiles the slide has, each tile's two sides' boxes (see "Slide 10's finest tiles")
                                            # --pictures: the drawing code's own pictures as well, into c1/frames/
    python slides/cslide.py dt              # part D: dt and dm, each then with --way 2 to --way 6 and --page; d2; d3, d3 --way 2, d3 --way 3 and d3 --page
    python slides/cslide.py a1              # and so on for a2 to a9: a second each, nothing is drawn for them
    python build.py                         # --without-a, --without-c, --without-d: that part as frame.html has it
                                            # --py DIR or --py-given: with the Custom button (see "A fractal of the reader's own")
    python check.py
    python try_tool.py

The whole tool in one `site/` is for trying it here (`try_tool.py`): it is more than may be published as one. What
is published is three tools, each built into a folder of its own and told where the others stand:

    python build.py --py-given --only ab --site site_ab --elsewhere c=ADDRESS_C,d=ADDRESS_D
    python build.py --py-given --only c  --site site_c  --elsewhere ab=ADDRESS_AB,d=ADDRESS_D
    python build.py --py-given --only d  --site site_d  --elsewhere ab=ADDRESS_AB,c=ADDRESS_C
    python check.py --site site_ab --link ADDRESS_C,ADDRESS_D --other N
    python check.py --site site_c  --link ADDRESS_AB,ADDRESS_D
    python check.py --site site_d  --link ADDRESS_AB,ADDRESS_C

In the tool of parts A and B, part C's tab, its place on the one-row bar and the Next button of part B's last slide
are links to the other tool (`ADDRESS#part-d`; a tool opens the part its address names after `#part-`), and so the
other way round. A reader who comes to a part that is not in the tool sees a box with the link in the part's place.
The same holds for part D, whose tab comes after part C's. A tool whose address is not given is left out of
`--elsewhere`, and its parts' places are left out. `check.py --link` lets exactly those addresses through and stops
if a link leads anywhere else.

A part whose shapes are more than one place may hold is dealt out to two places (or more) the same way, by its
slides. Part C goes to twelve (C1: slides 1 and 2, C35: slides 3 to 5, and C67: slides 6 and 7, all three with
approach 3 at the finest grid, below; CA1 and CA1B: slides 2 to 5 and slides 6 to 8 for approach 1 at the finest grid; CA2 and CA2B: the same for
approach 2; C2, C4 and C3: slide 8 by its menu "Inflation", C3 with slide 9; C10 and C10T: slide 10, its finest
solids by fractal, below):

    E="ab=ADDRESS_AB,d=ADDRESS_D"; C15="c:1-2=ADDRESS_C1,c:3-5=ADDRESS_C35"; REST="c:9-9=ADDRESS_C3,c:10-10=ADDRESS_C10"; S8="c:8.2-2=ADDRESS_C2,c:8.3-4=ADDRESS_C4,c:8.5-6=ADDRESS_C3"
    python build.py --py-given --only c --slides 1-2 --finest 3 --site site_c1 --elsewhere "$E,c:3-5=ADDRESS_C35,c:6-7=ADDRESS_C67,c:8-8=ADDRESS_C2,$REST,c~1=ADDRESS_CA1,c~2=ADDRESS_CA2"
    python build.py --py-given --only c --slides 3-5 --finest 3 --site site_c35 --elsewhere "$E,c:1-2=ADDRESS_C1,c:6-7=ADDRESS_C67,c:8-8=ADDRESS_C2,$REST,c~1=ADDRESS_CA1,c~2=ADDRESS_CA2"
    python build.py --py-given --only c --slides 6-7 --finest 3 --site site_c67 --elsewhere "$E,$C15,c:8-8=ADDRESS_C2,$REST,c~1=ADDRESS_CA1B,c~2=ADDRESS_CA2B"
    python build.py --py-given --only c --slides 2-5 --finest 1 --site site_ca1 --elsewhere "$E,c:1-1=ADDRESS_C1,c:6-8=ADDRESS_CA1B,$REST,c~3:2-2=ADDRESS_C1,c~3:3-5=ADDRESS_C35,c~2=ADDRESS_CA2"
    python build.py --py-given --only c --slides 6-8 --choices 8:1-1 --finest 1 --site site_ca1b --elsewhere "$E,c:1-1=ADDRESS_C1,c:2-5=ADDRESS_CA1,$REST,$S8,c~3=ADDRESS_C67,c~3:8-8=ADDRESS_C2,c~2=ADDRESS_CA2B"
    python build.py --py-given --only c --slides 2-5 --finest 2 --opens-with 2 --site site_ca2 --elsewhere "$E,c:1-1=ADDRESS_C1,c:6-8=ADDRESS_CA2B,$REST,c~3:2-2=ADDRESS_C1,c~3:3-5=ADDRESS_C35,c~1=ADDRESS_CA1"
    python build.py --py-given --only c --slides 6-8 --choices 8:1-1 --finest 2 --opens-with 2 --site site_ca2b --elsewhere "$E,c:1-1=ADDRESS_C1,c:2-5=ADDRESS_CA2,$REST,$S8,c~3=ADDRESS_C67,c~3:8-8=ADDRESS_C2,c~1=ADDRESS_CA1B"
    python build.py --py-given --only c --slides 8-8 --choices 8:1-2 --finest 3 --site site_c2 --elsewhere "$E,$C15,c:6-7=ADDRESS_C67,$REST,c:8.3-4=ADDRESS_C4,c:8.5-6=ADDRESS_C3,c~1=ADDRESS_CA1B,c~2=ADDRESS_CA2B"
    python build.py --py-given --only c --slides 8-8 --choices 8:3-4 --site site_c4 --elsewhere "$E,$C15,c:6-7=ADDRESS_C67,$REST,c:8.1-2=ADDRESS_C2,c:8.5-6=ADDRESS_C3"
    python build.py --py-given --only c --slides 8-9 --choices 8:5-6 --site site_c3 --elsewhere "$E,$C15,c:6-7=ADDRESS_C67,c:10-10=ADDRESS_C10,c:8.1-2=ADDRESS_C2,c:8.3-4=ADDRESS_C4"
    python build.py --py-given --only c --slides 10-10 --finest 3 --finest-fractals 10:0,1 --site site_c9 --elsewhere "$E,$C15,c:6-7=ADDRESS_C67,c:8-8=ADDRESS_C2,c:9-9=ADDRESS_C3,c~3:10-10=ADDRESS_C10T"
    python build.py --py-given --only c --slides 10-10 --finest 3 --finest-fractals 10:3 --site site_c9t --elsewhere "$E,$C15,c:6-7=ADDRESS_C67,c:8-8=ADDRESS_C2,c:9-9=ADDRESS_C3,c~3:10-10=ADDRESS_C10"
    python check.py --site site_c1 --link ADDRESS_AB,ADDRESS_D,ADDRESS_C35,ADDRESS_C67,ADDRESS_C2,ADDRESS_C3,ADDRESS_C10,ADDRESS_CA1,ADDRESS_CA2
    python check.py --site site_c9 --link ADDRESS_AB,ADDRESS_D,ADDRESS_C1,ADDRESS_C35,ADDRESS_C67,ADDRESS_C2,ADDRESS_C3,ADDRESS_C10T
                                            # and so on: --link names every other tool the one that is checked may lead to

Each of them is the tool with part C open, and all list all of the part's slides under their own numbers. The
slides a tool holds are buttons; the others are links to the tool that holds them (drawn with a dashed edge and an
arrow), and so are Back before the tool's first slide and Next after its last (`set.away` in the viewer's script,
`AWAY` in `build.py`). Such a link ends in `#part-d-8`: part C, slide 8. The frame page reads the slide's number
with the part's letter and the viewer opens the part on it; an address without a slide opens the slide the reader
left the tool on, or the first one the tool holds. With more than two places, `--elsewhere c:1-3=ADDRESS,c:7-9=ADDRESS` says which slides stand where. Each place has
the tiles of its own slides: a solid that slides of both show lies in both. The tools of the other parts name
the place of the part's first slides as `c=`. `check.py` holds the slides' links against `--link` like the parts'
and stops if a slide that stands elsewhere has a page here too.

One slide can be more than a place may hold, too: part C's slide 8 has the shapes of eighteen pairs of choices
(156 MB) and High's tiles for each (about as much again). Such a slide is dealt out by the choices of its second
menu (`--choices 8:1-2`: of slide 8's menu "Inflation" this tool holds the first two; `--elsewhere
c:8.5-6=ADDRESS`: the fifth and sixth stand there). Every such tool holds the slide, under its number (the first
choice alone is 65 MiB with the finest tiles of one approach, the other five 310: three places; the first choice
with the finest tiles of approaches 1 and 2 stands with slides 6 and 7 in those approaches' second tools, whose
finest solids it shares). `build.py` takes
the shapes and the tiles of the other choices' pairs out of the tool's page (`dealt`) and tells the page where each
of them stands (`SLIDE_DATA.away2`). The page's script marks those choices in the menu with an arrow; picking one
shows a line above the picture with a link to the other tool, and the menu goes back to the choice whose picture
shows (`wayOut` in `cslide_script.js`; the bar of the tool shows the slide's own menu, so it does the same). Such
a link ends in `#part-d-8.5`: part C, slide 8, the menu's fifth choice. The viewer hands the choice to the slide's
page at the end of its address (`w2=5`), and the page opens on it; a page whose tool does not hold the menu's
first choice opens on the first it holds. The shapes of the first pair stay in every such page, without finer
solids or tiles (8 MB): the page's script knows a fractal by them. A slide's page by itself, as `cslide.py`
makes it, holds every choice. `check.py` holds these links against `--link` as well, and stops at any other
address in a slide's page.

And the solids of the finest grid (the menu Resolution's Highest) are more than one place may hold beside the
slides themselves: slides 1 to 7 are 123 MiB without them, and one approach's finest solids 112 to 132 MiB more.
The slides of a part share them (slides 2 to 7 show the same finished shapes; slide 8's first inflation shows
nothing those do not hold), but the three approaches share little, so they are dealt out by approach and not by
slide. `--finest 3`: of the finest solids this tool holds those of approach 3 alone (`FINEST_HELD`; a slide without
the menu "Vertical bulbs" belongs to the approach it is made with, `FINEST_OF` and `approach_of`). For a shape of
another approach `build.py` leaves the finest tiles out (`tiled`) and, where `--elsewhere c~1=ADDRESS` says which
tool holds them, names that tool in the shape's place (`away4`): the menu's last choice then reads "Highest ↗", and
picking it shows a line above the picture with a link there, while the menu stays on the choice whose picture
shows (`offer` and `finestOut` in `cslide_view.js`; the tool's bar mirrors the menu). Where no tool is named, or a
shape has no finest tiles at all (slide 8's inflations 2 to 6: their shapes are counted on the pictures' grid, and
no finer count is made), the choice is greyed. `c~3:8-8=ADDRESS` names the tool for approach 3's finest solids of
slides 8 to 8 alone (said in CA1B and CA2B, which hold slides 6 to 8: slides 6 and 7 with approach 3 stand in C67,
slide 8 with approach 3 in C2). A slide that opens at Highest by itself (slide
7) shows no such link until the reader picks the choice (`byReader` in `cslide_view.js`). `check.py` also stops
at a step whose list of the finest grid is empty in a tool that holds that approach's finest solids (`gaps`: the
menu's last choice would show that step no finer than High; it found slide 6 of approach 1 so, once). Such a link ends in
`#part-d-3-w1-k3-r2`: part C, slide 3, approach 1, fractal 3, the menu's third resolution (after a choice of the
second menu: `#part-d-8.1-w3-k0-r2`); the tool that is opened shows that slide with that approach and fractal, at
that resolution. So the reader who asks for Highest is two presses from it, whatever the approach. `--opens-with 2`:
the tool opens the menu "Vertical bulbs" on approach 2, unless the reader picked another there before or the
address names one (the tool that holds approach 2's finest solids opens on approach 2). `check.py` lets these
addresses through for the tools `--link` names and counts the shapes whose finest solids stand elsewhere.

One slide's finest solids of one approach can be more than a place may hold as well: slide 10 stands the middle
bulb at seven angles about its spine, and since approach 3 straightens the arms those copies no longer lie on
the grid's own places, so their tiles pack less tightly (the Basilica's stood bulb is 5.1 MB on the finest grid,
and 2.2 MB stood by approach 1, which leaves it on the grid: there a place's x and height repeat row after row
and pack to almost nothing). Slide 10 with every fractal's finest solids is 287 MiB (224 before). Such a slide's finest solids are dealt out by fractal
(`--finest-fractals 10:0,1`: of slide 10's this tool holds the Basilica's and the Rabbit's; `FINEST_K`). Both tools
hold the slide whole at Standard and High for every fractal; for a fractal whose finest solids the other holds, the
menu's last choice reads "Highest ↗" and leads there the same way (`away4`, said in other words:
`AWAY4K_SAYS`), to the address `--elsewhere c~3:10-10=ADDRESS` names. C10 is the tool every other slide's button
for slide 10 leads to; C10T is reached by that link alone.

The tiles of a slide's finer solids are made after the slide (`--tiles 1`, for each way of a slide with a menu, and
`--tiles 4` the same where the slide has Highest: `FINEST` in its `slide_common.py`). `--tiles 4` takes one to
seventeen minutes and 4 to 11 GB a fractal (the frames with the lines across the most: run one at a time on a machine
of 16 GB), and keeps what the fine grid's slides share in `slides/cache_g4/`. It needs the pictures' grid's shapes of
that fractal to have been made first: they keep which bulbs carry a line (`slides/cache/across_*.json`). `build.py` uses the tiles
that are there: a slide without them keeps its finer solids in its page.

A slide of part C takes 1 to 3 minutes on four processes for each choice of its menu; slide 1 takes 14 (its lines
across swell level by level, each level a solid of its own), and slide 8, with eighteen pairs of choices, about an
hour, and half an hour more for its tiles. The shell these are run in may hold 13 GB: slide 8's three processes
take up to 10 of them, so nothing else is run beside it (two runs side by side were ended by the system for lack
of memory, more than once).
One fractal's process holds 2 to 4 GB: the tables of the lines across are kept as the part of the grid their bulb
lies in (`across._fin_part`, `wish.graft`), and of the levels of a swelling only the last (`across._kept_for`).
(Kept as whole grids for every bulb, and for every level, a process held 5 to 7 GB, three of them were more than
the machine's 15 GB, and the system ended one: `cslide.py` now stops when a process of its pool is ended, where
it used to wait for it for ever.) Slide 6 shows slide 4's last picture again, so it needs `c2/` as well. The first one also finds what they all share (the lines,
the bodies, what the test keeps), which takes a few minutes more and is kept in `slides/cache/`. Part C's slides
need nothing that part B's scripts make: they can be built before them or without them.
`python slides/cslide.py c3 --only 0,40,92` draws those frames as pictures, into `slides/c3/ftrial/`, for a first look.

Slides 7 and 8 of part B draw the counted shapes only when the file `slides/shapes7/_built_shapes.flag` (for slide 7) or
`slides/shapes8/_built_shapes8.flag` (for slide 8) is there; without it they draw stand-in pictures and say so. Make
the empty file once the checks that `pickshape.py` and `pairshape.py` print hold.

Slide 1 of part B is different. Its frames are drawn from three finished 3D shapes, one for each fractal, with a library of
their own. `slides/s1/frames.py` looks for them in `slides/bulbs3/` and names the files it needs in its table
`SOLIDS`. Neither the shapes nor that library are part of this repository. Slide 11 shows three of slide 1's frames
again, so it needs slide 1's frames too.

## A fractal of the reader's own

The slides whose picture is shapes in space (part B's 2 to 6, part C's 1 to 6) have one more fractal button, **Custom**.
It opens a row with x and y, each on a slider and as a number, a small picture of the flat fractal of c = x + y i,
and the button Work out. The page holds no shapes for such a fractal. Two things give it a picture.

**At once, coarsely.** The page itself makes a coarse shape of the fractal, with no Python, and shows it as soon as
Custom is pressed and for every c a slider passes while it is dragged (`cModel` in `cslide_script.js`, drawn by
`cslide_view.js`'s `live`). It is the flat fractal of that c, as high over each place and as deep under it as the
place is far from the fractal's edge: the shape part B's sphere test gives, on a grid of 160 places across while a slider
moves and 400 at rest (`CUSTOM_LIVE` in `cslide.py`), 10 to 350 milliseconds a shape. The bulbs have the slides'
colours (which bulb a place lies in is read from the point of the cycle its path comes to), and the plate is rotated
as `custom.py` rotates it. It can be rotated, moved and zoomed as any picture.

On part C's slides the coarse shape has the vertical bulbs too (`cStood`): the middle bulb and the bulbs that hang
on it end to end, each stood upright about its spine with all that hangs on its sides, above the plate and below,
as slide 1's manual approach has them (way 1, whatever the menu "Vertical bulbs" says; the words over the row say so). The page finds the
spines itself, the way `lines.py` does but on its coarse grid. The middle bulb's root is the point of its edge
that comes back to itself after one round of the cycle. It is written out where it can be: for a cycle of one
point and of two, for a middle bulb that the fixed point of the formula touches, and for an even cycle whose
middle bulb a point of the two-step cycle touches; otherwise it is found by steps back that stay in the bulb, and
made exact by Newton's method. Its spine is the line of steepest warmth from the root to 0 (the bulb warm at 0
and cold at its edge), and on through 0 as its mirror image; for a real c it is the straight stretch along the
real axis, and the last places of each end are laid straight, so that no end hooks. Every other bulb's spine is
that line taken back through the formula, and a bulb hangs where the first end of its spine meets another
spine's end or another bulb's side. A place of the inside that no standing bulb reaches takes the bulb of the
nearest place that one does. A bulb for which the page finds no place to hang stays flat: at c = -1.7549 only the
middle bulb stands upright.

The cycle is looked for in three rounds (3 000, 20 000 and 200 000 iterations), so a c close to where the cycle's
length changes (-0.75, -1.25) still gets its bulbs. As c is dragged along the real axis from 0.25 to -1.36 the
shape changes without a jump (checked at 160 places: something stands upright everywhere, and the highest point
goes from 1.07 down to 0.50 with no drop). What does change at once, and has to: where the cycle's length changes
(one bulb for c right of -0.75, two from there to -1.25, four beyond), the colours and the count of bulbs change.
And `custom.py` lays the fractal's long axis across the picture, so a fractal that is nearly round can be shown a
quarter rotated against its neighbour (c = 0.1 against c = 0.1 + 0.001i).

It is the same on every slide of a part: it is not the slide's own picture and has no steps and no labels. The
words over the row say what it shows, and say so when nothing stands upright.

**Worked out.** Work out makes the slide's own steps for that c. The slides' own programs work the slide out, in the
reader's browser: the tool's page starts Python there (Pyodide) in a worker and runs `custom_page.py`. When the
shapes are there they take the coarse shape's place; while a slider is dragged again the coarse shape shows over
them, and a c that was changed drops them.

While it works, a bar under the row fills. `custom_page.py` knows the parts a slide is worked out in (the flat
fractal, the spines, which bulb hangs on which, the slide's own preparing, its shapes, its finer solids) and about
how many seconds each took here (`OTHER`, `TOOK`, `WAY_MORE`; `python slides/custom_page.py c1 x y` prints the row to
put into `TOOK` for a slide). With every line it says it also says how far it has come and how far the part that
begins will take it (`:: words|share|upto|seconds`); the page lets the bar creep toward that mark meanwhile and
never back (`cFar` in `cslide_script.js`). The first twelfth is for Python's start.

A slide is known by its folder's name in three places: the programs that `pyrun.py` lays out for the browser
(`SLIDES`), and the two tests of that name in the tool's page (`build.py`: one before Work out, one before Sharpen this
view). A slide whose folder these do not match still plays, but can be neither worked out for a c of the reader's own
nor sharpened. Slide 3 of part C (folder `cy`) was such a slide until the patterns were widened from `[0-9w]` to
`[0-9wy]`; a new folder name needs the same in all three. Tried in a browser with Python: slide 3 worked out for
c = 0.3795 + 0.3349i in 110 s, and Sharpen this view answered on it as it does on slide 2.

    python slides/custom_page.py c1 0.3795 0.3349        # the same, here: slide c1 for c = 0.3795 + 0.3349i
    python pyrun.py --from DIR                           # lays the Python out as site/py/ (build.py --py DIR does it)

DIR holds Pyodide's own files and three packages, version 314.0.8: `pyodide.mjs`, `pyodide.asm.mjs`,
`pyodide.asm.wasm`, `python_stdlib.zip` and `pyodide-lock.json` from the npm package `pyodide`, and the packages
numpy, pillow and scipy (the files the lock file names) from `cdn.jsdelivr.net/pyodide/v314.0.8/full/`. They are not
part of this repository. `pyrun.py` checks each package against the lock file and writes about 60 MB in 83 files.
A page of the tool may load only some kinds of file, and no archive. So Python's library and the packages' programs
go into the site as text in JSON files, the packages' compiled modules as the WebAssembly files they are, and the
worker puts them together again in the browser.

That is the build that carries Python (`build.py --py DIR`). There is a second one, for a place where the tool may
hold this project's own files only, and where a page may not fetch from another place either:

    python build.py --py-given                           # site/py/ holds slides.json and worker.mjs, nothing else
    python build.py --py-given --py-js DIR               # to try it without the net (not for such a place)
    python try_tool.py --py DIR                          # the trial of that second form: hands the five files over
    python pyrun.py --pins DIR                           # writes pyrun_given.py, once for a version of Pyodide

In that build the READER hands Python to the page, once. While Custom is chosen and Python is not there, a box above
the slide names five files of Pyodide's public place (`pyodide.asm.wasm`, `python_stdlib.zip` and the three packages,
29 MB together), each as a link to download, and takes them from a file chooser or a drop. A file is taken only if
its size and its sha256 are those in `pyrun_given.py`; what is taken is kept in the browser (IndexedDB, where the
browser has it), so the next visit has Python at once, and the box has a button that removes it again. Pyodide's two
programs (`pyodide.mjs`, `pyodide.asm.mjs`) are loaded by the worker from that public place, which a page may load
programs from; whatever Pyodide then asks for is answered from the five files, and nothing else is asked of a place
that is not the page's own. With `--py-js DIR` the two programs are taken from DIR into `site/py/` instead.

The page passes the worker the very bytes whose sums it checked, and the worker puts Python's library
(`python_stdlib.zip`) in place itself before Python starts. That is on purpose: Pyodide reads the library with a
request of its own and goes on when that request fails, and Python then ends with nothing but "Program terminated
with exit(1)". A start that fails all the same now carries what Python itself said last, behind that line.

- What it takes, measured in a headless browser on four cores: Python is ready after 5 seconds. The first slide of a
  new c takes about 25 seconds in part B and about 90 in part C (the bulbs' spines are found once for a c), each
  slide after it 1 to 15 seconds in part B and 10 to 110 in part C. The tool keeps what was worked out, so a slide
  that is opened again has its shapes at once. Another c starts Python anew.
- The c that was worked out goes along from slide to slide, as the fractal does: the next slide asks for it by itself.
- Only two kinds of solids are worked out: Standard, and a finer one from every second place of the grid, which
  shows for High and for Highest.
- A c whose fractal is dust (the path of 0 flies off) has no bulbs: the row says so and Work out rests. A c on which
  a step of a slide does not come about (part C's slide 7 asks that a bulb's point lies down once round a bulb spine
  and stays, which does not hold for every c) gets that slide's reason in place of a picture; the other slides show.
- Where the labels stand is found on white ground for the three fractals. For another c a label that finds none
  stands beside what it names (`custom.label`).
- Part A's slides do not have the button: their picture is drawn live by the engine of `frame.html`, which knows the
  Basilica and the Rabbit only. The slides of part B that still show finished pictures (1 and 7 to 11) do not have it
  either.
- A slide page that is opened by itself, outside the tool, has the button too, with the coarse shape alone: Work out
  rests there, because the page has no Python.
- Checked for the build with `--py-given`: in a browser here, with the two programs from the public place; in the
  viewer the tool is published to, with the two programs from `site/py/` (that check's own net does not reach the
  public place, so the loading of the two programs from there is the one step not seen in the viewer).

## A view worked out finer

The 3D picture of a slide of parts C and D, and of part B's slides 2 to 10, has one more button beside Reset view:
**Sharpen this view**. The solids a
page holds end where their grid ends: Highest is four times as fine as the slide's own grid, and at 100 times nearer a
bulb is a few flat patches. The button has the part of the fractal that the picture shows just then worked out anew,
from a grid as fine as that view needs, and nothing else of it. After that only this part is drawn, sharp, and the
picture goes nearer than before (24 times nearer than the view that was sharpened, where 120 times was the end, and so
on with each pressing, up to 30000 times). Going back out shows that the rest is not there: the part stands alone,
cut off where the view ended. **Reset view** brings the whole fractal back, and so does another step or another
fractal.

    python slides/zoom.py c1 0 40 1 1000         # here: slide c1, the Basilica, frame 40, approach 1, 1000 times nearer

**How it is worked out** (`slides/zoom.py`, with the slide's own programs). The page sends the view: where the eye
looks, how the picture is rotated, how large the fractal's unit is on the screen. `zoom.py` makes the slide's frame
several times:

1. coarsely (every fourth place of the grid), and notes which patches of each solid reach into the view. The places
   of those patches fall into groups that hang together, and each group's box on the flat grid, with a little room
   round it, is a window;
2. while the windows are too large for the fineness the screen asks for, again from a finer grid inside the windows
   only (a "look", at most six), which draws the windows closer round what is seen;
3. once more inside the windows alone, from a grid as fine as the screen asks for (a point of the new grid for each
   point of the screen), or as fine as two million places of the grid allow, whichever is less (`BUDGET`).

The fine grid is not the page's grid stretched. `wish.finer` asks the fractal itself at the new places (the flat
fractal's own test, `base.inside_at`), level by level, each level at most eight times as fine as the one before,
and only near the edge the level before found; the heights over the places come from the same rules as the
slide's, run on that grid (`wish.Scene` with `wish.ZOOM` set). Which bulb a place belongs to, and so its colour and
the line it stands upright about, is still taken from the slide's own grid.

Part B's solids are made by `bspace.mesh` from grids of the slide's own. There each maker of a solid gives the same
solid on a finer grid as well (`fine`: the plate, the fractal pushed up, the kept sheets, part B's 3D shape), from
the fine grid's two numbers: where the fractal is, and how far the edge is.

**The options' shapes** (part B's slides 7 to 10, and the inflations of part C's slides 8 and 9). Where the slides
are made, these shapes are counted place by place for minutes to hours (`pickshape.py`, `pairshape.py`, `mset.py`),
and the counts are not in the reader's browser. For a sharpened view they are worked out afresh from the option's
own rule, for the places of the windows only (`optshape.py`, from "the shapes worked out afresh" on). The rule says
of any point of space whether it is kept (`judge`: `pickshape.kept`, `pairshape._kept`, `mset.kept`).

- An option that picks one point of the circle has one top over each place: the end of the unbroken kept stretch
  from the flat plane up. `tops` finds it on a coarse grid first, going up from the plane in steps of the mesh's
  height, and on each finer grid only between the tops of the four coarser places round a place; an end is then
  halved down to a sixteenth of the grid's step (`EXACT`).
- A pair of points can leave sheets that hang over a gap. `_seeds` looks through the windows on every few places,
  at every height step, and lays the kept stretches into sheets as the counted shapes are laid (`_lay`); `_fill`
  then follows each sheet from place to neighbouring place on the fine grid. A stretch that two sheets both reach
  is drawn once.
- The Mandelbrot set, where every point is its own c, says itself where it is (`mset.inside_at`), so the fine
  grid's test holds for it as for the others.
- While a view is sharpened, nothing reads the counts: the first coarse look works the whole shape out afresh too
  (`W.ZOOM` is set; the slides' texts and labels, which quote the counts, are not made). That is checked with every
  count forbidden (a copy of the programs without the counts and the stores).
- These shapes take longer for each place, so a slide of them allows fewer places: 300,000 (`ZOOM_BUDGET`) where
  the others have two million. A view that holds so much that this would give nothing finer is still worked out
  twice as fine, with up to four times as many places (`STRETCH` in `zoom.py`); the words in the picture then say
  that it takes longer.
- What is not the same as the counted shape: a gap in a shape that is thinner than one height step of the mesh is
  found only where a place of the coarse grid meets it; a small piece that hangs alone and lies between the places
  the first look takes can be missed; and the colours of a sharpened part still come from the slide's own grid, so
  the line between two colours stays as coarse as before while the surface is fine. Compared at the slide's own
  fineness, the afresh shapes of the picks agree with the counted ones but for a few hundred places in forty
  thousand; a pair's hanging sheets come out some percent smaller in all (1 to 20 in the cases compared).

**In the page.** `cslide_view.js` keeps the answer as tiles of its own (`sharp`) and draws them in place of the
frame's solids. Far in, a single-precision number no longer tells two points of a tile apart, so each tile is drawn
from its own corner, and the corner's distance from the middle of the view is taken off before it becomes single
precision; the depth the picture can tell apart is laid closely round the sharp part for the same reason (`deep`).
The words at the top right of the picture say how many times as fine the part is than the slide's grid.

**Python.** The slide's page holds no Python: it asks the tool round it (`SLIDE_ZOOM` in the page, `sharper` in
`build.py`), and the tool has its worker run `zoom.answer` (through `custom_page.answer`). So the button needs the
Python that the Custom button needs, and the tool of part D is built with it too. Where the reader hands Python to
the page (`--py-given`), the first pressing says so and opens the box for the five files; with them there the next
pressing works. A page that is opened by itself, outside the tool, does not show the button.

- What it takes, measured in a headless browser on four cores: the first pressing 35 to 55 seconds (Python's start,
  and the fractal's bulbs and spines, which are found once), each one after it 4 to 20 seconds. What came of it
  there: at 32 times nearer a grid 7 to 12 times as fine as the slide's, at 512 times 210 times as fine, at 1024
  times 240 times as fine.
- The two million places are shared by everything in the line of sight, the far side and the layers behind as
  well: nothing is left out for being hidden. A view with much behind it (part D's third slide) gets a coarser
  grid than a view of one bulb. When the places do not even reach twice the fineness of the slide's own grid, the
  words say to go nearer first.
- The Mandelbrot set has the button like every other fractal (part C's slide 9, part B's slide 10), and so has a
  fractal of the reader's own.
- On part B's slide 6 the cut through the shape stays where the slide's grid has it: the cut itself is no finer.
- Part A has no such button. Its pictures are not solids kept in the page: the engine of `frame.html` draws them
  anew for every view, up to 40 times nearer. The solid of its last slide (the inflation wish) is a drawing made
  from a fixed grid of heights (`dgrid`, 0.005 apart, drawn from every second place), so near in its large bulbs
  stay smooth and its smallest bulbs fray into stripes. Part C's slide 1 shows the wish, with its vertical bulbs,
  as solids that can be sharpened.
- Checked in a headless browser, on builds that carry Python: parts C and D and part B's slides 4 and 6, the
  Basilica, the Rabbit, Twisted (in approach 3 too), a fractal of the reader's own in parts B and C, three pressings one after another down to 1024 times, the
  part standing alone when going back out, Reset view. Not checked: a graphics card's own drawing (the browser
  here draws in software).
- The options' shapes, checked the same way: part B's slides 7 (a pick), 8 and 9 (a pair) on the Basilica, slide 10
  (the Mandelbrot set, a pick), part C's slide 8 (the Basilica, approach 1, an inflation of part B) and slide 9 (the
  Mandelbrot set with vertical bulbs). A first pressing took 25 to 60 seconds, of which 6 to 9 are Python's start
  and 17 to 36 the first coarse look at the whole shape; a pressing after it 6 to 17 seconds. A view that holds
  much (8 to 16 times nearer) came out twice as fine after 36 to 113 seconds; 32 to 64 times nearer gave 2 to 15
  times as fine. Looked at before and after: the blocky patches become fine surfaces and edges; whether every fold
  of a pair's sheets is right was not checked against a count that fine.

## What is kept and what is not

Only the scripts, their notes and `frame.html` are kept here. Everything the scripts make is left out by
`.gitignore`, because it is large and can be made again: the frames, the counted shapes, the animated pictures, the
tiles of the finer solids (`slides/tiles/`), the
slide pages (part A's 0.3 MB each, part B's 1 to 20 MB, part C's 2 to 30 MB) and the built tool (about 110 MB with
part B's slides, about 146 MB more with part C's).
