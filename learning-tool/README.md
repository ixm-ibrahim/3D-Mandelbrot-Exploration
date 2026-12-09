# The learning tool

A page that tells, step by step and with playing pictures, how a flat fractal made by squaring can be grown into a 3D
shape. It is published as a page of its own; this folder holds the scripts that build it. Power 2 only, three
fractals: the Basilica, the Rabbit and one that is twisted.

The tool has six parts, A to F. Part B is told as eleven slides, each a page of its own that is shown inside the
tool. The scripts here build those eleven slides and put the tool together. The other parts come as they are from
`frame.html`.

## What is here

| Path | What it is |
| --- | --- |
| `build.py` | Puts the tool together: `frame.html` with a slide viewer in part B, and each slide page as `site/b/slide-NN.html` |
| `check.py` | Reads the built `site/` for words that name a machine or a person, for anything that reaches outside, and lists what `build.py` changed in the frame page |
| `try_tool.py` | Opens the built tool in a headless browser, goes through the parts and the slides, photographs them and prints what the page reports as a problem |
| `frame.html` | The tool with its parts A and C to F: the page that `build.py` starts from |
| `slides/` | The scripts of the eleven slides |

In `slides/`:

| Path | What it is |
| --- | --- |
| `base.py`, `warp.py`, `more.py` | What the slides share: the three fractals, the views, how a frame is drawn. `BASE.md` and `MORE.md` say it at length |
| `picks.py`, `pickshape.py` | The five places a reset can take as the new point, and the 3D shape each gives (`PICKSHAPE.md`) |
| `pairs.py`, `pairshape.py` | The six ways to reset with two points, their shapes, and the twelve options side by side (`PAIRSHAPE.md`) |
| `mend/more_facts.py` | A few more numbers of those shapes that the sentences of slides 8 and 9 are chosen by |
| `mset.py` | Every point its own c: the Mandelbrot set as one more flat shape beside the three fractals, and the count of the 3D shape each of the twelve options gives on it (slide 10) |
| `s1/` to `s11/` | One folder for each slide |
| `make_all.py` | Makes slides 2 and 3 |

Every slide folder has the same scripts:

| Script | What it makes |
| --- | --- |
| `slide_common.py` | The slide's words and what its other scripts share |
| `frames.py` | The frames of the play, one picture each, for the three fractals |
| `make_page.py`, `page_script.js` | The slide's page, with the frames packed inside it |
| `make_gif.py` | The play as an animated picture for each fractal |
| `make_sheet.py` | The stills of the steps on one sheet |
| `try_page.py`, `try_page_harness.js` | Runs the page's script on a made-up page and checks what it draws and when |
| `make_slide.py` (`make_all.py` in `s1/`) | Runs the scripts above in order |

Slide 10 (`s10/`) has fewer of them. It shows one shape, the Mandelbrot set's, for whichever of the twelve options
the reader chooses, and nothing plays: no animated picture, no sheet, no trial on a made-up page. Its `look_page.py`
tries the built page in a browser instead.

## Building

The scripts need Python with numpy, scipy and Pillow. `try_tool.py` and the `look_page.py` of slides 9 to 11 need
Chrome or Edge as well, and use `tools/shot.py` of this repository. `try_page.py` uses the script host that comes
with Windows.

    python slides/pickshape.py              # the shapes of the five picks: slides 7, 9 and 11 draw them
    python slides/pairshape.py              # the shapes of the six pairs and the twelve options: slides 8, 9 and 11
    python slides/mend/more_facts.py
    python slides/mset.py                   # the Mandelbrot set's shapes and their checks: slide 10 draws them
    python slides/make_all.py               # slides 2 and 3
    python slides/s4/make_slide.py          # and so on for s5 to s11
    python build.py
    python check.py
    python try_tool.py

Slides 7 and 8 draw the counted shapes only when the file `slides/shapes7/_built_shapes.flag` (for slide 7) or
`slides/shapes8/_built_shapes8.flag` (for slide 8) is there; without it they draw stand-in pictures and say so. Make
the empty file once the checks that `pickshape.py` and `pairshape.py` print hold.

Slide 1 is different. Its frames are drawn from three finished 3D shapes, one for each fractal, with a library of
their own. `slides/s1/frames.py` looks for them in `slides/bulbs3/` and names the files it needs in its table
`SOLIDS`. Neither the shapes nor that library are part of this repository. Slide 11 shows three of slide 1's frames
again, so it needs slide 1's frames too.

## What is kept and what is not

Only the scripts, their notes and `frame.html` are kept here. Everything the scripts make is left out by
`.gitignore`, because it is large and can be made again: the frames, the counted shapes, the animated pictures, the
slide pages (1 to 20 MB each) and the built tool (about 109 MB).
