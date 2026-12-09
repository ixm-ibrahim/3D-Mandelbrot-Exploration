# The learning tool

A page that tells, step by step and with playing pictures, how a flat fractal made by squaring can be grown into a 3D
shape. It is published as a page of its own; this folder holds the scripts that build it. Power 2 only, three
fractals: the Basilica, the Rabbit and one that is twisted.

The tool has six parts, A to F. Part B is told as eleven slides and part C, as far as it goes, as five. Each slide
is a page of its own that is shown inside the tool. The scripts here build those slides and put the tool together.
The other parts come as they are from `frame.html`.

## What is here

| Path | What it is |
| --- | --- |
| `build.py` | Puts the tool together: `frame.html` with a slide viewer in parts B and C, and each slide page as `site/b/slide-NN.html` or `site/c/slide-NN.html` |
| `check.py` | Reads the built `site/` for words that name a machine or a person, for anything that reaches outside, and lists what `build.py` changed in the frame page |
| `try_tool.py` | Opens the built tool in a headless browser, goes through the parts and the slides, photographs them and prints what the page reports as a problem |
| `frame.html` | The tool with its parts A and C to F: the page that `build.py` starts from. Its part C is shown only when the tool is built without part C's slides |
| `slides/` | The scripts of the slides |

In `slides/`:

| Path | What it is |
| --- | --- |
| `base.py`, `warp.py`, `more.py` | What the slides share: the three fractals, the views, how a frame is drawn. `BASE.md` and `MORE.md` say it at length |
| `picks.py`, `pickshape.py` | The five places a reset can take as the new point, and the 3D shape each gives (`PICKSHAPE.md`) |
| `pairs.py`, `pairshape.py` | The six ways to reset with two points, their shapes, and the twelve options side by side (`PAIRSHAPE.md`) |
| `mend/more_facts.py` | A few more numbers of those shapes that the sentences of slides 8 and 9 are chosen by |
| `mset.py` | Every point its own c: the Mandelbrot set as one more flat shape beside the three fractals, and the count of the 3D shape each of the twelve options gives on it (slide 10) |
| `s1/` to `s11/` | One folder for each slide of part B |
| `make_all.py` | Makes slides 2 and 3 |
| `lines.py` | Every body's own line, from the point where the body hangs on the next one to the point opposite, found from the 2D formula. Part C stands on it |
| `wish.py` | The pieces part C's pictures are drawn with: the bodies of a flat fractal and which hangs on which, a body with all that hangs on its sides rotated upright about its line, the swollen bodies |
| `rules.py` | Part C's rules that are run: two points across a body's own line with a reset, followed for the upright surfaces and for every place of space |
| `cslide.py`, `cslide_script.js` | What the slides of part C share: the run of the frames, the page, its check, a look at it in a browser |
| `c1/` to `c5/` | One folder for each slide of part C |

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

A slide folder of part C has two scripts, and `cslide.py` does the rest for every slide alike:

| Script | What it holds |
| --- | --- |
| `slide_common.py` | The slide's words: its heading, the line of each step, the buttons, the labels in the pictures |
| `frames.py` | The slide's pictures: how many frames each part of each step takes, and how frame `i` of a fractal is drawn |

## Part C's slides

| Slide | Folder | What it tells | Where its shapes come from |
| --- | --- | --- | --- |
| 1 | `c1/` | What we expect: every body's own line, an upright surface on it, a second copy of the fractal on that surface, the same inflation | Made by hand (`wish.py`) |
| 2 | `c2/` | Every bulb carries bulbs of its own, all round its line, and those again | Made by hand (`wish.py`) |
| 3 | `c3/` | Part B's two points, put across the body's own line: the Basilica keeps its second copy whole, the Rabbit keeps the bodies and loses the bulbs on top, Twisted keeps not even the whole bodies, and why | Run (`rules.py`) |
| 4 | `c4/` | A point for each side of the line, and part B's sphere with its middle on the upright surface: the second copy whole on all three, swollen by the rule that swells the bodies | Part B's shape of slide 6, stood up on every upright surface (`wish.py`) |
| 5 | `c5/` | The same step again round each bulb's own line: bulbs on bulbs | The same, three rounds deep |

In slides 1 and 2 nothing follows a rule of squaring: the bodies are rounded by hand, and a copy is pressed onto the
ridge of the body it stands on. What `rules.py` runs for slide 3 is the 2D formula on two flat points with part B's
reset. Three things are read off the flat fractal in every slide and not found by iterating a point in space: the
bodies' own lines, which body a place belongs to, and where a place lies along and off a line that bends. The shape
of slides 4 and 5 needs no run of its own: laid down with its surface, the sphere's circle is a circle of the flat
plane, so a place of space is kept as far out of a surface as its flat point is from the flat fractal's edge.

`c5/frames.py` has no storyboard of its own. It reads `c2/frames.py` a second time, with slide 5's words and with
the bodies of the rule in place of the rounded ones.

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
    python slides/cslide.py c1              # and so on for c2 to c5; add --look to try the built page in a browser
    python build.py                         # --without-c: part B's slides only, part C as frame.html has it
    python check.py
    python try_tool.py

A slide of part C takes 4 to 12 minutes on four processes. The first one also finds what they all share (the lines,
the bodies, what the rule keeps), which takes a few minutes more and is kept in `slides/cache/`. Part C's slides
need nothing that part B's scripts make: they can be built before them or without them.
`python slides/cslide.py c3 --only 0,40,96` draws only those frames, into `slides/c3/ftrial/`, for a first look.

Slides 7 and 8 of part B draw the counted shapes only when the file `slides/shapes7/_built_shapes.flag` (for slide 7) or
`slides/shapes8/_built_shapes8.flag` (for slide 8) is there; without it they draw stand-in pictures and say so. Make
the empty file once the checks that `pickshape.py` and `pairshape.py` print hold.

Slide 1 of part B is different. Its frames are drawn from three finished 3D shapes, one for each fractal, with a library of
their own. `slides/s1/frames.py` looks for them in `slides/bulbs3/` and names the files it needs in its table
`SOLIDS`. Neither the shapes nor that library are part of this repository. Slide 11 shows three of slide 1's frames
again, so it needs slide 1's frames too.

## What is kept and what is not

Only the scripts, their notes and `frame.html` are kept here. Everything the scripts make is left out by
`.gitignore`, because it is large and can be made again: the frames, the counted shapes, the animated pictures, the
slide pages (1 to 20 MB each) and the built tool (about 109 MB with part B's slides, about 60 MB more with part C's).
