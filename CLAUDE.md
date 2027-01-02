# Notes for Claude

Read the user's own brief first: what they are after, how they want the work
approached, and their comments of 30 December with what was done about each.

@ORIGINAL_BRIEF.md

Before working on the 3D Mandelbrot/Julia solid, read the list of what has
already been tried. It is short and high level on purpose.

Do not change an approach in the tool (`mandelbulb-raytracer.html`) in place.
A change is a new approach in the list, right under the one it was made from,
named as the next step; the old one stays until the user says it can go.

The user looks at the tool as an artifact on claude.ai, not as the file:
"Mandelbulb ray tracer", https://claude.ai/artifact/4XfGE7jwGCG3JQojiDySTc.
After every change to `mandelbulb-raytracer.html`, update that artifact from
the file as it is (its head already carries what a page there needs), before
reporting. Give that link in every response (the user, 30 December: "Can you
link the artifact in each response please so I don't have to find out").

Pictures taken here are drawn on the processor and cannot show a fault of the user's graphics chip. Before
reporting a new step, run `tools/chip-check/check.sh` with its key; a line that ends in DIFFERS is a step the user
may see as a ghost (the user, 1 January: "Starting from step 18, the basilica is rendered on my screen as this
ghost or wispy form, and I can't see the Mandelbrot at all").

Before reporting a step that changes the square, map its Mandelbrot solid between two rows of bulbs:
`tools/period-map/map.sh` with its key. Pink between the two ends of the first map is a band round the heart, which
no whole view and no measurement of a bulb shows (step 23 went into the tool with one). Draw the Mandelbrot solid at 3
and at 4 rounds beside the step before as well: a change to the square that is not the same on both sides of the fold
draws S-shaped creases there (the first writing of step 24 did).

Before calling a bulb of the Mandelbrot solid round, measure it: `tools/bulb-measure/measure.sh` with the step's key
(the user, 1 January: "the rotated bulbs on the mandelbrot seem wrong a little, like they seem stretched out or a
little long than expected"). Pictures by script: `tools/shots/shot.js`.

Say in every report whether a step changes the square or only what the rule reads from c. A step of the second
kind changes the Mandelbrot picture and no Julia picture of a c on a page (the user, 1 January: "I'm concerned
that the link between the Mandelbrot and Julia may not be as strong as I assumed").

The tool's working list since 2 January, by the user's word: Inflated, Inflated on two pages, steps 3, 9, 10, 12, 18,
19, 22, 26 and 27 of its symmetrical version, and Inflated with a quarter-turned copy. Step 32 was added under step
27 later that day (two paragraphs down). The user, 2 January, on the
report of step 31: "ok I'm going to clear the context again, you've been veering off track lately. move steps 28-31 and 23-25 to the discarded section".
Steps 23, 24, 25, 28, 29, 30 and 31 stand with the discarded attempts, unchanged and still to be picked. Do not move
a discarded attempt back. The user did not say what was off track. What the move shows: every step made after step
27 is gone, and so are the three between step 22 and step 26; each of steps 28 to 31 mended one fault of step 27 by
adding one more device to its fold and paid with another fault. Step 27 as it stands has round bulbs at the xz and
yz places and the whole pair on top of the Rabbit's middle body, loose flecks in the air round Twisted and period 4,
a second copy of a waist bulb above and below the flat page (xy 90, which is yz 0) on the Rabbit and on Twisted, and
ragged bulbs on top of the Rabbit's two side bodies.

Step 32 stands under step 27 since later on 2 January, made by a new session for the user's first message of that
session: "step 22 had stretched out bulbs while step 27 (while also being so much slower for some reason) has doubled
bulbs and weird dust in some fractals, which all needs to be resolved (without messing up what is already good, like
27's vertical bulbs and 22's surface bulb distribution [roughly, I'm not saying it has to be exactly the same, but the
good part is right now I seem to be able to zoom in forever which is good])". Step 32 is one square with no fold:
each page's own round rule within 30 degrees of that page and a smooth passage between. It has nothing loose round
Twisted and period 4, one pair of bulbs at the waist of the Rabbit's middle body, one bulb with a smaller one beside
it on top of that body, round bulbs where it has bulbs, and 218 operations a round where step 27 has 297. It does not
have step 22's surface bulb distribution: the skin between the pages is barer than in steps 22 and 27, with a few
flat marks and crescents. A c in the bulbs next to the cusp (a fifth and a sixth of the way round the heart) is still
a cloud. The user has not looked at step 32 yet. A new step goes under step 32 and is step 33 (28 to 31 are taken).

Before making step 33, read the points in `PREVIOUS_ATTEMPTS.md` from "The user, later on 2 January, in a new
session" on. Worked out on paper there, and in agreement with every rule drawn that day: a square with no fold sends
two directions to each direction and so has half the stretch that round bulbs on the whole skin need, and a fold
that sends more pays at its crease (steps 23 to 31). So step 33 is not another way of joining the two pages' rules
between the pages. It is a square that sends four directions to each direction and keeps the two extra copies in
the hidden numbers, not in the air. Test that reading on one picture before building on it.

How the list got there. The user chose what stands in the tool's working list on 1 January ("let's just keep what we're currently on and
discard the rest"): Inflated, Inflated on two pages, Inflated with a quarter-turned copy, and steps 3, 9, 10, 12, 18
and 19. Step 22 stands under step 19 since later that day, made for the user's
third problem (the user, on it: "yes that's the stretch I meant, keep going on step 23"). Step 23 was made under step
22, for the first problem (the user, on its report: "Ok keep going"). Step 24 was made under step 23, to take
out the band step 23 put round the Mandelbrot heart (the user, on it: "OK looks better, but now some bulbs look cut
off"). Step 25 was made under step 24, for that message: step 24 with no number chosen by hand in its fold. It
loses the pair of bulbs on top of the Rabbit's bodies. Step 26 was made under step 25, for the same message: step
25 with a hidden partner for the part across the line. It gives the pair on top back whole, and it costs a thin
sliver at each yz 45 place of a body and the round bulbs on San Marco's skin. The user, on steps 25 and 26: "Ooh
this is a really good attempt, vertical bulbs look good now, but now the xz and yz bulbs (see the rabbit and twisted)
need to be fixed". Step 27 stands under step 26 since 2 January, made for that message: step 26 with its fold all the
way toward the flat page. It gives round bulbs at the xz and yz places with the pair on top kept, and it costs loose
flecks in the air round Twisted and period 4 (they stay at more rounds). The user, on its report: "Ok so it seems like
you still have things to fix". Step 28 was made under step 27 later on 2 January, for that message: step 27
with the copies between the pages turned a little into a hidden partner. It takes the flecks away round Twisted and
most of them round period 4, and it costs some of the small round bulbs between the pages of a body. How far the copy
is turned is a choice, and the entry's two switches are its two ends. The user, on its report: "Ok really good,
continue fixing (there are also stretched and missing bulbs on the rabbit)". Steps 29 and 30 were made under step 28
later on 2 January, for that message. Step 29 is step 28 with its fold fading toward the two ends of the
line: whole smooth bulbs on top of the Rabbit's two side bodies where step 28 has ragged capsules with lines over the
body, and nothing else changed to the eye. Step 30 is step 29 with the flat square on a third page, the plane through
0 square to the line: about three times as many bulbs on the Rabbit's skin between the pages, round and in pairs, and
a Basilica covered with small round bulbs; it costs loose pieces in the air round Twisted and period 4 again, which
step 28 had taken away. The user, on their report: "ok step 30 seems wrong then, replace it with one that doesn't have
the wierd dust and also one that doesn't have doubled bulbs on the flat plane (like see the rabbit and twisted at the
yz and xy intersections, or basically the xy 90/yz 0 bulbs)". Step 30 went to the discarded attempts then.
Step 31 was made under step 29, in step 30's place, later on 2 January, for that
message: step 29 with its fold halfway between the two pages again, and inside the fold a lift that takes the new
direction over the far end of the next body and not through it. One pair of bulbs stands at the waist of the Rabbit's
middle body and one triple at Twisted's, where steps 27 to 30 have them doubled, and next to no loose pieces hang
round Twisted and period 4. It costs most of the bulbs on the skin between the pages of the Rabbit's bodies. The user's
answer to its report is the message at the top of this part: steps 23 to 25 and 28 to 31 went to the discarded
attempts.

Look at the waist of a body close up before reporting a step that changes the square: the Rabbit's middle body and
Twisted's, where the flat page meets the plane through 0 square to the line (xy 90, which is yz 0). A fold with a
crease through the waist puts a second copy of a waist bulb above and below the flat page; steps 27 to 30 had it and
no whole view showed it.

Say in the report of a new step how much arithmetic a round of it takes beside the step before:
`node tools/ops-count/count.js` with the keys (the user, 2 January: "the algorithm is way slower now, what's up with
that"). A picture's time on a graphics chip grows with that count.

Do not put a number chosen by hand into a rule and call it a strength to tune (the user, 1 January: "you framing some
constant as a hand-picked value to change seems counter-intuitive"). Say where a number comes from, or say plainly
that it is a choice and what it trades for what.

Name a bulb the way the user agreed to on 31 December ("OK let's use those
names"): the page it stands on and its angle round the body, as in xz 90 for
the bulb on top. Use these names in every report and note.

@docs/bulb-names.md

Start every report with the plain answer to what the user asked: done or not
done, and whether anything new is in the tool (the user, 31 December: "Idk
what you're saying - did you fix the issue in a new approach or no?").

Do not stop at a try that failed, and do not report findings in place of a fix: keep working until something new
is in the tool, then say what the user can see in it (the user, 31 December: "Ok I don't understand why you stopped
then, or telling me all these things, just keep going").

@PREVIOUS_ATTEMPTS.md
