# The 3D fractal we are after

This file says what the 3D Mandelbrot and Julia sets should look like, how a rule is judged, what has come
closest, and what is known not to work. Lines in quote marks are the words the goal was put in, kept as written.

Names used below are the names in the lab's Approach list. Three shorthands come up often:
"one plane" is *Sphere inversions, one plane*, "two planes" is *Sphere inversions, two planes*, and
"the cousin" is *Balls on balls*.

## In short

Take the flat rule z → z² + c and carry it into space with plain 3D points, so that:

- the cut through the middle is exactly the flat picture;
- where the flat picture has an inside, the solid has a full, rounded body;
- whatever shapes the flat picture has along its edge show in 3D the same way: on every body, in every
  direction, with the spacing and the shapes they have in the flat picture;
- nothing is creased, stretched, squeezed or smeared;
- it works for every Julia set (basilica, rabbit, dendrite, Kokopelli, ...) and then for the Mandelbrot set;
- the rule comes from the flat rule by itself, with nothing chosen by hand.

The shapes are not always bulbs.

> "not every fractal has bulb shaped things, like whatever shape in 2d, whether bulb or something else, should
> be the same in 3d. We only cared about bulbs because our first test was the basilica fractal."

Many of the quotes below say "bulbs" for that reason. Read it as: whatever the flat picture has there.

No rule found so far does all of this. The plain sphere-inversion rule gets halfway, and others each add a part:

> "We got halfway there with the normal sphere inversion approach, and then partially there with the other
> approaches I mentioned."

## The picture

**The starting point.**

> "it feels weird to me that no analog of the 2d mandelbrot has been made in 3d (i know about quaternions and how
> complex numbers only increase by 2 dimensions at a time, so not talking about that). What I want to do is
> identify the properties of what happens in 2d, and see how it happens in 3d with 3d vectors"

The lead was Kučera's paper, which builds 3D Julia sets out of sphere inversions and "seems to identify an
intriguing pattern between 3d klein sets and how we imagine the "true" 3d julia sets to look like":

> "I'm not a mathematician or care about the process, as long as it's elegant, repeatable with different
> equations, etc., but I'd love to extend what he imagines a 3d julia to look like into the mandelbrot"

**The middle cut is the flat picture.**

> "whatever approach you use, the z=0 case should be identical to the 2d case."

> "if circle inversions can create the mandelbrot, it's odd to me that sphere inversions can't create a shape
> that at z=0 - which is a slice that is a circle - will create the Mandelbrot shape."

**It happens everywhere in space, not only in a plane.**

> "it's off to me that extending what happens in 2d into 3d only makes it happen in the 2d plane, is there no
> analog quaternion operation that applies everywhere for 3d rotations/inversions?"

**Nothing is chosen. The power (the 2 in z²) decides how many of each shape there are,** as it does in the flat
picture. A dial for a "number of planes" must not.

> "the number of planes should not decide the inherent geometry of the fractal in 3d. It should be some
> representation of what is happening in the 2d mandelbrot - with respect to what happens hidden in the 3d -
> extended to 3d (with respect to what happens hidden in the 4d), and it shouldn't look like any of the other
> approaches of disconnected stuff and wrong z=0 and simply rotating the fractal around the x-axis"

**Full bodies, with the flat picture's shapes all over them.**

> "the sphere inversion's blown up shapes look intuitive, like the 2d slices' "inside" parts we would assume as
> having some 3d analog of it, with bulbs (or whatever feature that fractal has [...]) on it not just on the
> axis planes but everywhere in the same pattern, like the 2d spacing being done in 3d, not being stretched or
> warped or whatever."

> "we're looking for an inflated version of the 2d (so spherical inversions have to be involved somehow) but the
> bulbs occur all over those 3d surfaces naturally, not chosen. and quaterions I imagine have to be involved
> somehow, if not fully, so the resulting object is not stretched or otherwise revealing the limitations of 3d
> rotations"

> "we want to inflate the 2d fractals according to their shapes, such that the surfaces of the 3d equivalents has
> the same recognizable (not-stretched) pattern all over it, not just at the z=0 plane"

A flat picture that is merely blown up, with nothing new off the flat plane, is "not what I want".

**The spread of the cousin, with the true shapes.** *Balls on balls* is not a Julia set. It has no c and its cut is
a chain of circles. But where its bodies sit, and how far apart, is the look:

> "that is (loosely, obviously the specific shapes are wrong but the placement and spacing of objects is pretty
> much perfect) exactly how I expect the 3d basilica to look. So this is what the 3d fractal should look like
> (with proper shapes obviously)"

![Balls on balls](img/balls-on-balls.jpg)

The clearest statement of the target:

> "The distribution and overall structure of the cousin approach, paired with the correct shapes of the spherical
> inversion approach (at least with the basilica), is exactly (or, almost exactly - the exact distribution of the
> cousin approach is not necessarily the final solution, especially since it's arbitrary) what we're after."

**Every Julia set, not only the basilica.**

> "Note that it needs to work for any Julia, not just this one"

Rabbits made by other 3D rules "tend to look like these weird un-rabbity shapes, rather than recognizable bulbs
and insides". A 3D rabbit should read as a rabbit. A dendrite or Kokopelli should read as a 3D version of the flat
fractal. What the 3D form of a twig or a dust should be is open: "I can't imagine what their 3d analog would
look like besides a blown up 2d version which is not what I want".

## Where the rule may hide

Six hunches, none of them settled.

**The turn at each step.**

> "I imagine the secret lies in how we rotate the orbit at each iteration, not all these weird fake operations"

The flat rule does one thing to a point at each step: it turns it and stretches it. The rules that came closest
all add something on top of the one-plane rule: a fold, a mirror, a blend. The answer may need no such addition,
only the right turn.

**The hidden axis.** Turning in the plane is turning about an axis the plane does not have:

> "Consider the 1d case: how does a line rotate about the origin? well, it would appear to just flip back and
> forth on the number line about the origin, but we can interpret what's really happening as it rotating about
> some hidden axis, passing through some hidden space to go from one side to another. This can be extended into
> the 2d case, right? hidden axis, hidden space, etc. [...] and then, same for the 3d case"

So the 3D rule may be what the flat rule becomes when its hidden axis is counted, one dimension up.

**Every turn at once.** In space a point can be reached from the x-axis by many turns, not one.

> "if picking a single rotation is what causes the artifacts we don't want, what then prevents rotating along all
> axes of rotation and somehow deciding from there?"

Nothing prevents it. What it gives is under "A turn chosen for each point" below: the deciding is the whole
question.

**Back from the Kleinian side.** The paper goes from squaring to sphere inversions. The cousin is made of sphere
inversions and already has the look.

> "If we have a Klein approach, can't we do the reverse of the kucera math (or any other math you know, or you
> discover new math) identify how sphere inversions lead to it?"

**A doubt about mirrors.**

> "idk if mirrors (or at least how I imagine it, like an arbitrary selection or mirroring something) is the right
> approach."

**A second plane that follows the set.** For the basilica the upright plane through the x-axis should show the
flat picture as well: one plane "is not quite right, because the xz plane should match the xy plane (at least in
the power 2 case". But the x-axis is the basilica's own line and not every set's:

> "the xy plane being the same as the xz plane in the basilica case is just a unique property of the basilica,
> because it's symmetrical along the x axis while the douady rabbit isn't - which exposes something about how
> reflections should be working here, it's not really about a specific axis but following the natural shape of
> the fractal somehow"

> "how can we jump from 1d to 2d, without folding (to avoid creases) and doing it such that it properly follows
> the emergent symmetry of the fractal? Or, if that's too hard and there is no creaseless fold-equivalent
> operation and we have to fold, can we get the rest of the things we're looking for?"

Shapes all over the surface "would be the next step after this".

**The second axis follows the set, and need not be straight.** The problem, set again as one problem at power 2:

> "let's inflate the julias properly, like the 1d spherical inversion does, but in bulbs appearing on both axes (I
> don't mean the xy and xz planes, as in the basilica - I mean the z=0 plane and whatever is at the peak of the
> inflations, however the fractal is shaped - actually that second axis is hard to describe, as it doesn't have
> to be straight or flat since the fractal doesn't have to have symmetry along a single line - it just so happens
> that the basilica is symmetrical across the x-axis"

> "This might actually be the source of our problem, like what is that second axis? what is it supposed to look
> like for the douady rabbit?"

And a clue, from the upright cut of the rabbit under *two planes*, which shows half a rabbit and its mirror image:
"I wonder if that's our first clue - the top half of that needs to be mirrored?"

One answer to "what is that second axis": every body has a line of its own. It runs through the middle of the
body, from the point where the body hangs on its parent to the point opposite, and the flat rule lays each such
line onto another one. For the basilica the lines of the big bodies make up the x-axis, and each small bulb has
its own, pointing away from the body it sits on. For the rabbit the lines bend, and three of them meet at each
pinch point where three bodies meet. An upright wall standing on those lines is where the peaks of the inflated
bodies lie.

![Every body's own line, for the basilica and for the rabbit](img/own-lines-basilica-rabbit.jpg)

Red: the lines of the big bodies. Blue: the lines of smaller ones. Asked whether these are the second axis that
was meant: "Yes, those lines".

**How many bulbs spring from a pinch point.** A thought set down for later, with the simplest case to come first:

> "see how the rabbit has 2 bulbs spawning from each point? in 2d it's known that it's 2, and in 3d one option is
> to keep that. but a second option could be to double it, and make it 4 bulbs that spawn from a fixed point - 2
> higher and 2 lower (at least in the period 2 bulbs, the other ones would just keep the same relative pattern
> respective to their orientation). I suppose this allows a third option of n bulbs, so like n=3 would be that 6
> bulbs spawn from that point, etc. But I imagine n=1 is the simplest approach, so let's start with whichever's
> simplest."

Only n = 1 keeps the exact cut, and for n above 1 that is allowed:

> "anything other than n=1 will violate the z=0 equivalency we're after, even though the n=2+ options would still
> produce recognizable fractals. and this is not forced btw - like in the basilica case, there's only one bulb
> for each fixed point, so n=2+ would just look identical to the n=1 case. This is the one time the z=0
> violation is fine. again, only worry about this when it is relevant"

## How a rule is judged

By eye, in the lab, on pictures and sliders. A rule has to pass all of these:

1. **Exact cut.** The cut at z = 0 is the flat picture, exactly.
2. **Count from the power.** How many of each shape there are follows the power, as in the flat picture. No dial
   sets it.
3. **Whole.** No shards, no loose pieces, no tears.
4. **Not spun.** It is not the flat picture turned round a line (rings), and not a blown-up flat picture with
   nothing off the plane.
5. **All over.** The flat picture's shapes cover the bodies in every direction, spread much as on *Balls on
   balls*. Its exact spread is not required.
6. **Proper shapes.** Each has the shape it has in the flat picture: no crease, no hard edge, no stretch, no
   smear, at every size and at higher powers too.
7. **Every c.** The same rule, untouched, works for the whole panel of Julia sets.
8. **Principled.** It follows from the flat rule. Nothing is picked, placed or tuned by hand. The same carry-over
   works for other flat equations, not only z² + c.

Order of testing: the basilica first, then a panel of Julia sets ("like dendrite and basilica, and perhaps a few
more"; the lab's list also has the Douady rabbit, Kokopelli, San Marco and the airplane), then the Mandelbrot set,
then higher powers. A rule that fails one set is not an answer. Until power 2 is solved the work stays on power 2:
"ignore that power 3+ stuff, as I said, just power 2. ok let's solve one problem at a time."

## The closest so far

All of these were judged first on the basilica, whose shapes are bulbs. In the quotes here "1d" means one plane
and "2d" means two planes.

| Rule in the lab | What is right | What is wrong |
| --- | --- | --- |
| Sphere inversions, one plane | Halfway. Exact cut. Full, rounded bodies: "the 1d inflation is great". Whole for every c. | Nothing new off the flat plane. "not quite right, because the xz plane should match the xy plane". |
| Sphere inversions, two planes | Bulbs in two planes, with proper shapes. The paper's basilica. The upright plane matches the flat one "as expected". | Creases and hard edges between the planes. Bulbs only in the planes. Whole only for c on the x-axis: the rabbit "looks like a completely unrecognizable shape". |
| Pulled plane | On the basilica it "kind of does this": the upright plane shows the flat picture. | "the douady rabbit still looks like a 1d inflated object". |
| Even pillow | "goes a step further": it "has bulbs on the 3d surface". | "it's off in how the shapes manifest and the xz plane in the basilica doesn't match its xy plane". |
| Turning plane, along | The best spread before the cousin: "bulbs growing between things in a natural way". | Bulbs are stretched and squeezed. |
| Sphere inversions, soft mirror | No crease: "it seems like there are no seams". | Whatever sits beside the mirror is stretched. Bulbs on a few circles only. |
| Soft mirrors, doubling | Bulbs between the planes, each big one ringed by smaller ones. | The borders between groups of bulbs look stretched. Whole only for c on the x-axis: the rabbit tears. |
| Sphere inversions, either side | Branches off the plane on the twig sets: "the fractals like the dendrite and kokopeli looked like 3d versions of the 2d fractal". | "less bulbs", and "the diagonal ones are smeared". Loose pieces: whole only for c on the x-axis. |
| Four to one, two planes alike | On the basilica the upright plane shows the flat picture point for point, with no crease, no fold and no mirror. Four buds round each body. | Between the two planes the skin is ribbed, swirled and hairy. The rabbit, the dendrite and Kokopelli are shreds on a shell. |
| Four to one, caps flipped over | The dendrite and Kokopelli are trees in space, in one piece, with branches in every direction. The rabbit is one bushy piece with lobes off the plane. No crease, no fold, no mirror. | The basilica is one lump. Every skin is rough and spiky. |
| Four to one, caps placed by c | The basilica and San Marco are a row of bodies with one more above and one below the middle body. The dendrite and Kokopelli are trees in space, and the rabbit is one piece with bodies in several directions. | The rotation of c was fitted by hand. The basilica's two extra bodies lean to one side of the x-axis. A c below the x-axis gives a lump and not the mirror image, so the Mandelbrot solid is lopsided. The airplane is dust. Every skin is rough and striped. |
| Two planes, about every body's own line | The rabbit stays a rabbit, in one piece, with buds on the tops and the undersides of its bodies: "it certainly looks better than every other approach". The basilica as under *two planes*. | "there are these gaps in the fractal surface": cracks beside the pinch points at few iterations, and fine dark scratches all over the skin. Corners at 45 degrees round each line. The reach is a number picked by eye. Julia sets only, and only those with bodies. |
| Two planes, about the middle body's own line | One fold, about the middle body's line, and the squaring carries it to every other body. The same rabbit with the same buds on the tops, and far fewer scratches on its skin. The basilica as under *two planes*. | Cracks beside the pinch points at few iterations, closing as the iterations go up. Corners at 45 degrees. The reach is a number picked by eye. Julia sets only, and only those with bodies. |
| Two planes, between the middle body's pinch points | The same fold with nothing traced from the picture: a formula gives the middle body's two pinch points and its width from c, and the fold is about the straight line between them. The rabbit of the entry above, bud for bud; the basilica as under *two planes*. Away from the middle of a bulb it is cleaner than the traced line. | The same cracks and corners. A set of one body is not folded. The Mandelbrot solid is folded but not right: flat bulbs with scratches. |
| Two points side by side | One formula for every point, with no mirror and no pieces: (z, h) goes to (z² − h²u², 2|z|h), then c is added. The skin is in one piece on the whole panel, with no scratch, seam or crack, at 14 iterations as at 60. The basilica has whole buds on top and underneath, and its upright cut is the flat picture. The rabbit is a rabbit. | A body is a roof with a sharp rim all round in the flat plane, not a ball. On the rabbit the buds on the tops are small knobs. The Mandelbrot solid stays flat, with one tall fin beside the cusp. |
| Two points side by side, round | The same formula with the length squared exactly, as *one plane* squares it. The bodies are round again, with no rim and no crease. The basilica and San Marco have whole buds on top and underneath and small ones dotted between. The rabbit is a smooth rabbit: "this is the first time the rabbit in 3d still looks like a rabbit!" One piece on the whole panel, at 14 iterations as at 60. | On the basilica "the bulbs look lathed, rather than being true 3d objects": every bud off the flat plane is spun round its own axis, with its side buds drawn out into rings. On the rabbit the buds on top are small knobs. Few buds away from the two planes. The Mandelbrot solid stays flat, with one tall fin beside the cusp. |
| Two points side by side, up and across alike | The same middle, with the height and the distance across the line following one law. For a c on the x-axis (the basilica, San Marco) a bud on top of a body is a small round body with buds of its own, the same as a bud in the flat plane, and the upright cut is the flat picture. No crease. The rabbit is still a rabbit: "the disconnected surfaces issue we were seeing earlier seems to be much better or at least mitigated". On the basilica: "the basilica looks amazing". | The rabbit has a seam across its middle body and a ragged bud on top: the rule needs a set that is its own mirror image in its line. Shapes are squashed beside the upright plane across the line. The Mandelbrot solid is not right. |
| Two points side by side, whole buds on top | The entry above with its line laid square to the middle body's side pinch points, and the change of sign moved a sixteenth of a turn behind the top. On the rabbit each bud on top is one whole body, its two halves hang on one point, and the shape has no seam: in plain clay it is one smooth body. The colours follow a second point that makes the change of sign gradually, so an orbit trap's colours run through as well. A set that is its own mirror image comes out as in the entry above. It can be loaded as steps of the custom approach. | The back of a body is coloured by a blend of its two flanks. That second point is a device for the colours alone: the shape's own change of sign is still a jump. Close up, fine saw-teeth show along one stripe of the rabbit. For a set with one body the line is picked by one of three cases, and the picture jumps where the case changes; away from the x-axis such a set is a smooth dome with plates of colour. The Mandelbrot solid is not right: its big heart is a tall, broken drum. |
| Two points side by side, line along the long way | One rule for the line, for every set of a Julia picture: it runs along the long way of the set, turned to where the two sides of the change of sign meet. A set with one body is whole, with even colours and no plates: (0, 0.1), (0.2, 0.3), (−0.3, 0.3), (−0.5, 0.1), (−0.1, 0.6). The rabbit, the basilica, San Marco and the airplane keep the line of the entry above. A bud on top of a body keeps the small buds on its own top: on the rabbit they hang on it, where the entry above cuts the bud short and leaves its tip loose. The upright arm above the Kokopelli's middle body is whole. As c slides the line moves with it and does not hop: lines that close about as well are blended. A set close to the heart's edge, like (0, 0.61) or the Siegel disc, and a set past it, like (0, 0.65), (0, 0.8) or (−0.4, 0.6), comes out in whole smooth pieces with no tears. It can be loaded as steps of the custom approach. | A set that sits off the middle of its bulb is twisted, and keeps a seam and flat faces, as in the entry above: such a set takes the pinch-point line. Where a bulb hangs on the heart the line turns at once, by 15 to 21 degrees where it was followed. Close to the heart's edge and past it the buds on top are ridges. The line is still found by trying lines, and three numbers are picked by hand: half a percent, one and a half percent, and the power 4 of the blend. Near (0.2, 0.435) the measure reads the two sides as met while the picture is rough. For a c on the x-axis from 0 to 0.25 and beyond, the line is the y-axis: a lower body with dimples where the entry above draws a tall egg, and open cups where the flat set is dust, as at (0.285, 0.01). The Mandelbrot picture takes the line of the entry above. |
| Two points side by side, the bulb on top alone | The entry above with the fold kept for what hangs beyond the next body's far pinch point, and made true to angle there. On the basilica and the rabbit the bulb on top keeps everything that hangs on it and the skin beside it is bare: the loose bulbs are gone. On the Kokopelli the arm on top is whole and branches like the arms of the flat picture, and no sliver stands beside the middle body. For a flat c off the middle of its bulb, as at (−1, 0.045) and (−1, 0.1), the skin is as smooth as in the entry above and the bulb on top joins its body at a pinch, as the bulbs of the flat plane do. A copy on top is as thick across the plane it stands in as it is wide. As c slides inside a bulb nothing jumps. On a set that is not its own mirror image the skin behind the top is fitted to the skin in front of it, and the thin lines that crossed its bodies are gone. With a c that has a height of its own, as in the preset Cracked Basilica (−1, 0.045, 0.026), a bulb on top stands on its body. It can be loaded as steps of the custom approach, and the Learn tab plays its moves. | The join behind the top is closed by a fit that is measured for the set, not by the rule itself. A set close to the rim of its bulb keeps a few faint marks. With a height that is large for the size of its bodies a body becomes a bell and then a ball standing on a plate. The fold is only for a Julia picture of a set with a cycle of 2 to 6 bodies: any other set, and the Mandelbrot picture, is the entry above. |
| Two points side by side, the formula alone | One formula for every point and every c, with nothing read from the set on show and no number set by hand, as asked: "make sure there is no patchwork or conditionals left in the current approach at all". For a c on the x-axis the solid has no step, and from (−2, 0) to (0.25, 0) it is whole: the basilica, San Marco, the airplane, the row of stars. The Julia and Mandelbrot pictures take the same rule, and a new c needs no search. It can be loaded as steps of the custom approach, and the Learn tab plays its moves. | For a c off the x-axis the solid shows steps. The rabbit's bud on top is torn in two, the Kokopelli's upright arm is a chain of small pieces, and with a height in c the bulb on top stands clear of its body. Right beside c = 0 the colours on the ball change with every small move of c. |
| Two points side by side, the top laid on the far tip | The formula alone with two of its lines changed, both worked out from c and the point, after a fresh look at what one step does: a point straight above the middle is laid down flat, and it has to land where the flat rule sends the middle body's two side pinch points. The rabbit has a whole bulb on top of its middle body, with bulbs of its own, and the Kokopelli's middle body carries a whole arm. In plain clay the basilica, San Marco, the rabbit and the Kokopelli cannot be told from *the bulb on top alone*, from the page's view, from the side or close on the top. Nothing is read from the set on show, and nothing jumps as c slides from the heart into the rabbit's bulb, past San Marco, or with the basilica moved off the x-axis. In the custom approach the whole squaring is one step, *Square about a direction: a point straight up is laid down flat*, and a play shows the point going down. | One sudden change is left in it, 30 degrees behind the top of a body. A set that is not its own mirror image there shows a thin line across a body, which grows into plates as c leaves the middle of its bulb, as at (−1, 0.15); a set of one body off the x-axis and a set of dust show slits; the colours break along the same line. With a height in c the bulb on top stands clear of its body. The cauliflower is a smooth tall egg. The Mandelbrot solid is a low dome with thin walls standing on it. How much each round trip of the middle point counts towards the direction is a formula of mine, with no dial. |
| Two points side by side, the top laid away from the nearer fixed point | *The top laid on the far tip* with its direction “along” from one formula of c: from the middle towards the nearer of the two points that a step of the flat rule leaves where they are. The picture changes gently as c slides: going up from the basilica, from 0.78i to 0.79i, from 0.5 to 0.51. The rabbit has a whole bulb on top. | The picture flips as c crosses the x-axis to the right of 0.25, where the two fixed points are equally near. The Kokopelli’s middle body has loose arms. The sudden change 30 degrees behind the top is still in it. |
| Two points side by side, the top laid away from the middle | The same with “along” at half the angle of c plus 90 degrees, as *the formula alone* has it. The picture changes gently as c slides, and dust on the x-axis is crumbs. | Off the x-axis the top is not laid on the far tip: the rabbit’s bulb stands off to one side of the top, and the Kokopelli has arms along one line. |
| Two points side by side, the top laid to the left of c | The same with “along” always the x-axis: the squaring is the same for every c, as on the flat plane. Sets with c on the x-axis are right. | A set with c off the x-axis is in shreds. Dust on the x-axis shows a smooth skin with nothing inside it. |
| Balls on balls | The spread: "pretty much perfect". | Not a Julia set. No c. Its placement is arbitrary. |

The three *Four to one* entries and the step that sends six directions to one were judged together: "ok this is
not it then". They give squaring more answers in space than it has in the plane, and their solids do not pass:

> "since squaring has 2 solutions in the 2d operations, you were pretending that it has 4 or 6 solutions in the
> 3d plane. anyways, the resulting 3d shapes are not matching the expectations we have"

What is wanted lies "somewhere between" one plane and two planes: "the 1d inflation is great and the 2d
having bulbs everywhere is great, but the creases and hard edges of the 2d is not great, and the lack of any 3d
bulbs in the 1d approach is not great."

| | |
| --- | --- |
| ![One plane](img/one-plane-basilica.jpg) One plane: full bodies, nothing off the plane | ![Two planes](img/two-planes-basilica.jpg) Two planes: proper bulbs in two planes, hard edges between them |
| ![Turning plane, along](img/turning-along-basilica.jpg) Turning plane, along: a good spread, stretched bulbs | ![Soft mirrors, doubling](img/soft-mirrors-doubling-basilica.jpg) Soft mirrors, doubling: the closest basilica so far |
| ![One plane, dendrite](img/one-plane-dendrite.jpg) One plane on the dendrite: whole, but only the flat twig made thick | ![Either side, dendrite](img/either-side-dendrite.jpg) Either side on the dendrite: branches off the plane too, with loose pieces |
| ![Soft mirrors, doubling, rabbit](img/soft-mirrors-doubling-rabbit.jpg) Soft mirrors, doubling on the rabbit: torn | |

## What is ruled out

Each line closes one road. None of them shows that the goal cannot be reached, and whether it can be is still
open.

The first line rests on a theorem that has been proved. Everything else was worked out during the search and
checked against pictures. A rule named in italics is an entry in the lab. A result with no name comes from a
trial that is not in the lab. None of that has been checked by anyone else, so treat each of those lines as a
strong lead, not a proof.

- **One smooth formula cannot square and keep every shape in space.** Smooth means one formula for every point,
  with no jump and no kink. In the plane, squaring stretches a tiny shape by the same amount in every direction,
  so tiny shapes keep their shape. That is where the flat picture's clean detail comes from. In space the only
  moves that keep every tiny shape are turns, slides, mirrors, scalings and sphere inversions (turning space
  inside out through a sphere), and any of these done one after another. This is a theorem, proved by Liouville
  in 1850. Each of those moves can be undone, and squaring cannot: it sends two points to one. So a chain of
  those moves never squares, and a smooth formula that squares stretches somewhere. *One plane* shows it: it adds
  sphere inversions together instead of chaining them, which gives the exact cut and a squash off the flat plane.
  - What this closes: a smooth formula with no stretch at all.
  - What it does not close: a stretch that does not show. The tests are judged by eye, and the bodies of *one
    plane* were judged "great".
  - What it leaves open: a rule that uses different ones of those moves in different parts of space. The cousin
    is made that way, of slides and sphere inversions and nothing else, and keeps its detail in every direction.
  - What follows for a rule made that way: none of its parts can reach the flat plane with any width. A
    shape-keeping move of space that keeps the flat plane in place is fixed by what it does on that plane (up to
    swapping above and below), and there it is a shape-keeping move of the plane. Squaring is not one, on any
    patch. So the exact cut needs parts that get smaller without end towards the flat plane. The cousin's parts
    cross the plane at full width, which is why its cut is a chain of circles and not a flat Julia set.
- **Parts that each have a shape-keeping move, cut by a grid or by the orbit.** Space was cut into parts that get
  smaller towards the flat plane. Each part was moved by the shape-keeping move that fits the flat rule at the flat
  point under its middle: a turn and a scaling, or a Möbius move (one sphere inversion with a turn, a scaling and a
  slide), which fits the bend of the flat rule too. The flat cut is exact in all of them. Four ways of cutting
  were drawn on the basilica, the dendrite, the rabbit, Kokopelli and the Mandelbrot set:
  - Boxes on the grid that the power itself lays out, so that squaring carries the middle of a box onto the middle
    of a box. With the turn and the scaling (*Parts on a doubling grid, turn and scale*): low faceted shells and
    shards. With the Möbius move (*Parts on a doubling grid, Möbius*): full, round bodies, cut into plates along the
    walls of the boxes. In both, the dendrite and Kokopelli are lost almost entirely.
  - Boxes on a plain square grid, like the cousin's (*Parts on a square grid*): bodies built of blocks, and shards.
  - No grid: an orbit keeps the part it starts in (*Parts carried by the orbit*). No wall and no crack, and no top:
    the solid is the flat picture drawn straight up.
  - Parts of no size (*Parts of no size*): one smooth formula again. Full bodies close to balls, whole on all five
    sets, and nothing new off the flat plane.

  What they taught:
  - A wall is a jump or a mirror. Two shape-keeping moves that agree all along a wall are the same move, or one is
    the other behind a mirror in that wall. Two neighbouring fits of the flat rule are neither.
  - A jump shows as a crack unless the solid looks the same from both sides of it, which needs the two moves to
    differ by a move that leaves the solid as it is. The cousin is left as it is by every one of its own moves, and
    that is why its walls do not show. Every move tried here is carried up from the plane, so it keeps the flat
    plane in place, and so does the move by which two of them differ. A flat Julia set is left as it is by the half
    turn, and by a mirror when c is on the x-axis. No other such move is known for it.
  - Smaller parts close the cracks, because the jumps shrink faster than the parts do. But the jumps were the only
    thing that told one direction round the upright axis from another. Without them the rule is smooth and falls
    under the line on treating every direction alike, below.
  - A body gets its top from the fit being taken afresh at each step. A chain of shape-keeping moves fitted along
    one flat orbit keeps every height above the inside of the flat set.
  - What this does not close: parts whose moves do not keep the flat plane in place. The cousin has such a move,
    the slide square to its flat plane, and its bodies off the plane come from it: with the slide along the plane
    alone (its setting "A line only") the buds sit round the flat picture only.
- **A rule under which only the flat plane lands on the flat plane.** A shape sits on a body where the two pinch
  together, and each step carries a pinch onto a pinch, until it is one of the flat picture's own. So if a rule
  gives each point one next point, keeps the flat cut exact, and carries no point from off the flat plane onto it,
  every pinch lies in the flat plane, and nothing can sit on a body off the plane. *One plane* is such a rule.
  *Two planes* is not: its fold lays the upright plane on the flat plane before the squaring, and that is where its
  bulbs in the second plane come from. So a rule needs a move that carries points from off the flat plane onto it.
  Of such moves only a mirror plane and a mirror sphere keep every shape. A winding stretches three to one, and a
  soft mirror smears.
- **A step that sends two points to one.** In the flat picture two points land on one at each step, so each step
  back makes two copies of a shape at about half the size. That is just enough to line an edge with shapes at
  every size. To cover a surface at the same spacing takes four copies at half the size. So a rule that sends two
  points to one has too few copies to cover a body: they stay along a line, or each one is drawn out into a ring
  or a rib to make up the area. *One plane* sends two to one and has nothing off the flat plane. *Two planes* adds
  a fold, which doubles the count, and has bulbs in a second plane. The cousin shows the same: its second slide,
  square to the flat plane, is what puts bodies all over. So at power 2 a rule with shapes all over needs a step
  that sends four points to one: the flat count, squared. This is a count and not a proof. For rules whose
  stretch stays bounded there is a theorem of the same kind (Fletcher and Nicks, building on Martio, Rickman and
  Väisälä): with the length squared, a rule that sends more than four points to one has to stretch. Four to one
  is not enough by itself. A fold on cones of equal Mercator height sends four points to one, with an exact cut
  and a stretch that stays bounded, and the basilica came out a ragged lump with fins and creases.
- **A fold put in front of *one plane*.** A fold can lay a copy of a shape off the flat plane, but the steps after
  it are *one plane* steps, and each of those squashes whatever is off the flat plane: 1.2 to 1 at 20 degrees up,
  1.4 to 1 at 30, 2.1 to 1 at 45. Carried back over many steps, a copy that started 45 degrees up ends 1.4 to 1,
  and one from 60 degrees ends 2 to 1. Only copies below about 30 degrees keep their shape to the eye. *Two
  planes* and the mirror rules after it are of this kind, and so are the mirror spheres below. So the squaring
  step itself has to change, and not only what stands in front of it.
- **Mirror spheres standing on the flat rule's fixed point.** The flat rule has a point of its own where bodies
  pinch together: the fixed point nearer the middle (a fixed point is a point the rule leaves where it is). One
  mirror sphere above the flat plane and one below, each touching the plane at that point, then *one plane*. The
  spheres touch the flat plane at one point only, so the cut is exact, and each step back copies them onto every
  earlier pinch. Drawn four times over: with spheres of several sizes, with and without the spheres' mirror
  images of each other, and with the same pair at the one other point that lands on the fixed point. On the
  basilica, the rabbit, the dendrite and Kokopelli nothing tears, and buds stand off the flat plane on every
  body. What is wrong:
  - The basilica's main body gets a hard ridge along its top, and the rabbit's bodies get corners. Such a sphere
    leaves a body unmarked only if the body is an exact ball, and the bodies of *one plane* are close to balls and
    not balls.
  - The buds are mirror images of the neighbouring bodies and not the set's own shapes spread out, so the same
    lumps cover every set. The dendrite and Kokopelli are buried under a crust.
  - Between the rows of buds the flanks stay bare.
  - The size of the spheres acts as a dial. Half, one, one and a half, two and three times the fixed point's
    distance from the middle give different solids, and nothing in the flat rule picks one.
  - Off the panel it breaks. Where the fixed point lies inside a body or at a cusp (San Marco, the cauliflower,
    the Siegel disc) the bodies get pits or a bite. The airplane becomes a lump, and the Mandelbrot solid is torn.
  - The other fixed point, at the tip of the set, puts copies at that end only.

  The custom approach has this rule to load, as *One plane, with mirror spheres on the fixed point*, with a slider
  for the size of the spheres.
- **Mirror spheres sized or placed by what the orbit carries.** A sphere sized by a carried stretch or by the
  point's own length changes from point to point as fast as the points do, so it is a bent fold and not a sphere:
  fins and ribs. A ball standing under the point before leaves a crater and a smear. Spheres on a grid scaled by
  the height, or on the doubling grid of the Mercator scale, leave pits and a cloud of loose pieces.
- **The set's own line in place of the x-axis.** With the mirrors rotated about the line through the middle and
  the fixed point, the flat cut is wrong at about half of the points tested on the rabbit, the dendrite and
  Kokopelli. The x-axis is not the basilica's own: it is the direction squaring itself leaves in place.
- **The swapped squaring.** *One plane* has one twin of its kind with an exact cut: invert in the sphere of
  radius √2 round the point at height 1 on the upright axis, which swaps the flat plane with the unit sphere, do
  the *one plane* step, and invert again. It is exactly squaring on the flat plane and keeps shapes on the unit
  sphere, where *one plane* keeps them on the flat plane. But it sends the same two points to one as *one plane*
  does, so no mix of the two is a second doubling. And it pushes points away from the flat plane where *one
  plane* pulls them towards it, so with c added it has no bodies. Every mix drawn is *one plane* warped: flatter,
  taller or lumpier, with nothing new off the flat plane.
- **Two choices at a step.** A point takes the step as it is, or first a move and then the step.
  - Kept only if every run of choices keeps it: the run that never takes the move is one of the runs, so this can
    only cut away from *one plane*.
  - Kept if any run keeps it, with the choice offered to every point: the flat cut is no longer exact.
  - Kept if any run keeps it, with the choice offered only away from the flat plane: for c off the x-axis the
    solid grows with every further step that has a choice and never settles. Of 3000 sample points the rabbit
    keeps 63 under *one plane*, 190 with a choice through step 3 and 336 through step 11. A picture of it is a
    cut-off, set by a dial.
  - Drawn backwards from four roots: a cloud round the two planes, or the flat Julia set with a dust of small
    copies above it and no body.
  - One thing found on the way: a third of a rotation about the x-axis lays the flat picture into two more planes
    the right way round for every c, where a mirror or a quarter rotation has to mirror one half.
- **One smooth rule of the plain kind is one plane.** Take any rule that squares the length and sends each
  direction to a new direction. The most such a rule can do is keep every shape on the sphere of directions, so
  that small circles there stay circles. If it does that and has the exact flat cut, it is *one plane* or its
  mirror twin. So shapes all over the bodies cannot come from a rule of that kind without giving something up.
- **The mirror twin.** Every rule has a twin: the same step, then up and down swapped (the modifier "flip z").
  The twin of *one plane* keeps the exact cut and keeps circles on the sphere of directions round, as *one plane*
  does, and its Mandelbrot solid stands taller. It has
  nothing new off the plane either.
- **A mirror plane either creases or smears.** A sharp mirror leaves a crease. A rounded one smears whatever sits
  on it, and something always sits on it: the mirror of one step is the plane that some smaller shape sits in at the next. Only the
  width of the damage can be chosen.
- **Mirror planes tear for most c.** A fold made of mirror planes that leaves the flat picture alone has to tear
  somewhere. The tear hides only when the flat picture is its own mirror image, which means c on the x-axis.
  This is why *two planes* and every mirror rule after it fail on the rabbit. The paper says the same of its own
  two-plane picture: "so far the second construction is unfortunately limited to c ∈ R" (page 444).
- **Adding mirror images instead of swapping them in** (*Sphere inversions, either side*): "less bulbs", and
  "the diagonal ones are smeared". Cross-fading the two sides of a mirror (*Blended mirrors, doubling*) puts a
  bubble round every bud on a mirror.
- **A plane taken from c** gives the flat picture spun round a line: rings. A plane that follows the orbit
  (*Pulled plane*) is "too simplistic": bulbs mirrored on two planes, and nothing between them.
- **Treating every direction round the upright axis alike** (the z-axis, which stands up out of the flat plane)
  adds nothing off the flat plane, or a smear, rings or shards. *Parts of no size* is one more rule of this kind.
  It raises the length to the power exactly and its bodies are close to balls, with nothing new on them.
- **Quaternions as they stand.** Squaring a quaternion and reading three of its four numbers spins the flat
  picture into rings (*Quaternion square (Lathe)*). Sphere inversions with no plane chosen give that same rule.
  Slices of the 4D sets, twisted copies and rotors (turns, as geometric algebra writes them) are in the lab and none has the flat picture's shapes all over.
  The quaternion square does not go round the sphere of directions twice, the way squaring goes round the circle
  twice. It covers it once forwards and once backwards, like a glove turned inside out, and the fold between the
  two is the plane it crushes.
- **A turn chosen for each point.** Squaring a flat point is doing one turn twice: the turn that carries the
  x-axis onto the point. In space many turns do that, and their axes make a full circle of directions.
  - All of them at once give a ring of answers round the point's own direction. Their average is that direction
    itself: no turn at all. Keeping every one treats all directions round the x-axis alike, so a set with c on
    the x-axis comes out the same all the way round that axis: rings.
  - So one has to be picked, and no way of picking is smooth for every direction. A sphere cannot be combed flat
    (the hairy ball theorem), and a smooth pick would comb it. The pick jumps or pinches somewhere.
  - Four picks are in the lab. The shortest turn is *Quaternion square (Lathe)*: rings. The turn that moves the
    upright axis least is *Rotor square with a frame*: a tear at the z-axis. The turn about the axis nearest to
    upright is *All axes, nearest to upright*: a whole plane crushed onto a line, and sheets and splinters. The
    turn about the axis nearest to the one the orbit used last is *All axes, nearest to the last one*: more
    splinters.
- **Changing the axis from step to step** (*Quaternion square, axis by step*) breaks the rings, but into one
  lumpy body with a swirled skin. One step of the quaternion square already crushes a whole plane flat, and no
  later step gives that back. A rule that changes by the step has to start from a step that crushes nothing.
- **The hidden axis, read as a turn in 4D.** To carry the x-axis to a point, the plane to turn in is the one that
  holds both. Doing that turn twice is the quaternion square again. 4D adds a second turn, in the plane square to that one, which holds the hidden axis.
  Making it count (*Quaternion square, twisted*) breaks the rings into one body with tunnels, but its skin is
  smooth sheets and folds.
- **Pillow grids.** The even spread of the cousin comes from sliding a pattern in two directions on a grid.
  Wrapping such a grid on the sphere and doubling it comes out better at odd powers. At power 2 it comes out
  lopsided (*Square pillow*) or spiky (*Even pillow*). A pillow with three corners gives one lump, or fibres
  (*Pillow*). Another, with one corner on the flat circle, gave lemon-shaped bodies. These grids are the one
  kind of rule found whose stretch does not build up from step to step. Mathematicians call such rules uniformly
  quasiregular, and Mayer (1997, "Uniformly quasiregular mappings of Lattès type") builds power rules of this
  kind for space. The paper was read through later papers that describe it, and they explain the lopsided look.
  For the cut to be exact, the flat circle has to be a straight line of the grid that the doubling lays onto
  itself, with no corner of the pillow on it. At power 2 that puts the corners one third and two thirds of the
  way from the line. At power 3 they sit half way on both sides. So at power 2 a pillow with an exact cut cannot
  treat above and below alike.
- **Stamping the cousin's bodies onto the true flat picture** gives needles wherever bodies meet.
- **Measuring the length another way.** In the custom approach the step "Raise the length to a power" can
  measure the length the Manhattan way, |x| + |y| + |z|. With *one plane* built that way the basilica "starts to
  look like a 3d version of the 2d fractal, like both in the xy plane and in the xz plane", but "the z=0 plane
  doesn't match the same 2d fractal anymore".
  - Why the flat cut goes: the Manhattan length is the usual length only along the axes. Between them it is up to
    1.41 times longer, so a point there is thrown further out than squaring throws it.
  - Why it looks right on the basilica: length 1 is a diamond with six corners, one on each axis, and every body
    takes that shape, a tent with a point. The basilica has its bodies along the x-axis and its buds along the
    y-axis, so the corners fall where the picture has something. The rabbit's bodies sit in thirds, and it is cut
    down to a thin twig.
  - The same length with the usual length kept inside the flat plane (the flat length plus the height, also in
    that step's menu) has the exact cut. The bodies are then tents over the true flat picture, and the upright
    cut is a row of diamonds with nothing of the flat picture in it.
  - A length says how far a point goes and not which way. In the upright plane *one plane* sends each direction
    to one direction only, so no way of measuring can put the flat picture there.
  - Squaring each part by itself (x·|x|, y·|y|, z·|z|) and then taking the angles moves the direction as well, so
    in the flat plane neither the length nor the angle is that of squaring: blocks.
- **A second plane without a price.** Three ways are known to make another plane show the flat picture: fold it
  onto the flat plane (*two planes*), wind it onto the flat plane (*Wind, then square*), or double the angle of
  the height as well (*Mandelbulb*).
  - The fold leaves a crease.
  - A winding has no crease. But one that leaves the flat plane in place and lays another plane on it has to go
    round three times, so it stretches three to one. Kept one to one beside its planes, it is five to one between
    them, and the skin there is shreds. Its planes stand 60 and 120 degrees from the flat one and not upright:
    for the rabbit one shows the rabbit and the other the rabbit turned over.
  - Doubling the angle of the height has no crease either, and for the basilica its upright cut is the flat
    picture. But it crushes the whole cone of directions 45 degrees up onto the upright axis, and for the rabbit
    its upright cut is a lump with crumbs.
  - A rule that treats above and below alike makes every upright cut through the middle its own mirror image.
    The basilica is its own mirror image and the rabbit is not. So no such rule can stand a rabbit upright
    through the middle: *two planes* shows half a rabbit and its reflection there.
  - Rotating the picture about a line keeps a body where it is only if the body's middle lies on the line. The
    basilica's bodies all sit on the x-axis. No line passes through the rabbit's, so its copies hang as plates.
    Winding about the set's own line, through the middle and the fixed point where its bodies pinch together, in
    place of the x-axis, was drawn: the basilica is unchanged, and the rabbit, the dendrite and Kokopelli are
    shreds either way.
  - *Pulled plane* stays at *one plane* on the rabbit because c pulls the page flat at every step, 16 times as
    hard as the point does: c lies in the flat page. With that pull at 0 the upright cut is jagged, and still no
    rabbit.
- **Four points to one in one smooth step, with the length squared.** Three such steps are in the lab: *Four to
  one, two planes alike*, *Four to one, caps flipped over* and *Four to one, caps placed by c*. Each is one
  formula for the whole sphere of directions, with no fold, no mirror and no seam. Each has the exact cut, treats
  above and below alike, and sends four directions to one with none mirrored (the lab's own count). None passes.
  - *Two planes alike* squares the upright plane through the x-axis exactly as it squares the flat plane. For the
    basilica, San Marco and the airplane the upright cut is the flat cut point for point (129,600 points each),
    and each body of the basilica has four buds. Between the two planes the skin is ribbed, swirled and hairy,
    and the rabbit, the dendrite and Kokopelli are shreds on a shell.
  - With four to one, the exact cut and the two planes alike, nothing is left to choose in that step. The
    directions round the negative x-axis have to go three times round the positive x-axis: the three to one that
    a winding pays. Kept one to one beside its planes, the step is five to one between them, and that builds up
    from step to step.
  - *Caps flipped over* flips a cap round each end of the upright axis onto the far half of the sphere. The
    dendrite and Kokopelli become trees in space with branches in every direction, and the rabbit one bushy piece
    with lobes off the plane. The basilica is one lump, and every skin is rough and spiky. Its dial sets the size
    of the caps: at 0 it is *one plane*, the entry's own size is 30 degrees, and at 8 and at 17 degrees big bodies
    still stand above and below the basilica's left side.
  - The six pinched directions of *caps flipped over* can be rotated about the upright axis by any angle without
    losing the exact cut, if the directions they are sent to are rotated by twice that angle. On the basilica
    the lump moves with them: on the left as the entry stands, on the right after 60 degrees, and gone after 30
    degrees, where none lies near the x-axis. With that rotation fixed at 30 degrees the rabbit is a lump and the
    dendrite a tangle.
  - *Caps placed by c* takes the size of the caps and that rotation from c: the entry's number a is c, scaled by
    tan 15° and rotated by −90 degrees. The basilica and San Marco are a row of bodies with one more above and
    one below the middle body, the rabbit is one piece with bodies in several directions, and the dendrite and
    Kokopelli are trees in space. The −90 degrees was fitted by hand to the basilica and the dendrite. The two
    extra bodies of the basilica lean to the same side of the x-axis. A c below the x-axis does not get the
    mirror image of the set for the c above it: the rabbit and the dendrite mirrored in the x-axis are lumps, and
    the Mandelbrot solid is lopsided. The airplane is dust, and every skin is rough and striped.
  - Placing three caps cannot mend that. A set whose c lies on the x-axis is its own mirror image across that
    axis, and so must its step be. With three caps a third of a rotation apart that puts a pinched direction
    over the x-axis, where the bodies are, and the basilica is a lump. And a rule that rotates c by a fixed
    angle gives mirror-image sets for mirror-image c only if the angle is 0 or 180 degrees.
  - A step of this kind pays one of three prices. It is lopsided above and below (*Square pillow*), or it
    pinches lines in the flat plane itself (the three-cornered *Pillow*), or its stretch builds up from step to
    step (these three).
  - A step of this kind with the exact cut cannot be alike above and below and also keep the flat picture's half
    rotation about the upright axis. These three keep the first and *Square pillow* the second. So the two ends
    of their basilica differ. The count decides it: a step with no jump that has the exact cut and both of
    those sends 2, 6, 10 or more directions to one, never 4.
  - A smooth step that sends two directions to one cannot double the angle on two great circles that cross at
    right angles. So a second plane with no fold needs four to one.
  - The solid of such a step is in one piece whenever the orbit of c stays in, because the middle point is the
    only point that lands on the middle point. So what looks like shreds is pieces joined by parts too thin to
    draw.
  - A step that sends six directions to one is the same after a half rotation about the upright axis as well:
    the direction ζ goes to (ζ⁴ − a) / (ζ² · (1 − ā·ζ⁴)), after the same change of the flat circle. Drawn with a
    script, not in the lab. The basilica is a middle body with a body left and right of it and four more round
    it, on the diagonals between the flat plane and the upright plane. Its two ends match, and its upright cut is
    close to its flat cut. Every skin is spiky. The rabbit is a rough lump, with a fixed and with a taken from c,
    and the dendrite is a thicket, a tree in the shape of an X, or a lump.
  - The verdict on all four: "this is not it then".
  - What this does not close: a step in which the length and the direction mix (habit 5 under "What may have to
    be let go").
- **A wrap of the sphere of directions, at power 2.** A rule that squares the length and sends each direction to
  a direction wraps the sphere of directions round itself: twice, four times, six times. The lines below say why
  no such wrap passes at power 2. They were reasoned out and are not proved.
  - With two answers nothing can stand off the flat plane. A flat point has its two answers in the flat plane
    already, so no point off the plane lands on it, and the line "A rule under which only the flat plane lands on
    the flat plane" applies. This holds for every rule with one next point and no fold.
  - The wraps whose stretch does not build up are the pillow grids and no others. This rests on theorems about
    maps of the sphere that enlarge everywhere (Mayer; Martin and Mayer; Bonk and Meyer), as read for this
    search. On a grid a step multiplies the coordinate along the flat circle by the power, and the coordinate
    across it by a whole number.
  - The solid is alike above and below only if the number across is odd. Shapes are kept only if the number
    across is the number along. At power 2 the number along is 2. So a wrap at power 2 is one of these:

    | Across | Answers | Which rule | What is wrong |
    | --- | --- | --- | --- |
    | 1 | 2 | *one plane*, in kind | Nothing new off the flat plane. |
    | 2 | 4 | *Square pillow* | Lopsided: above and below differ. |
    | 3 | 6 | the step that sends six directions to one | Stretched three to two at every step. |
    | no grid | 4 | the three *Four to one* entries | The stretch builds up: rough, spiky skins. |

  - At power 3 the number along and the number across are both 3: nine answers, alike above and below, shapes
    kept on the grid. *Square pillow* at power 3 draws a body with bodies round it in space and buds on all of
    them (c = i), and a tree with branches in every direction (c = 0.341 + 1.271i). For c = i the upright plane
    through the y-axis shows a picture like the flat one (by eye, not checked point for point).
  - Steps with 1 and with 3 across, taken in turn so that the growth across stays within 1.73 times the growth
    along (3, 1, 3, 3, 1, 3, 1, ...: four answers to a step on average), on the grid *Square pillow* uses at
    power 3. Measured: each step has the exact cut, is alike above and below and has no jump. Drawn with a
    script: the basilica is a flat slab with a rough skin and four long spikes towards the corners of the grid,
    and its upright cut is one lump. The rabbit is a rough lump, and the dendrite and Kokopelli are thickets.
  - The lab's grid is laid on the sphere unevenly: beside its four corners the stretch falls to almost nothing.
    What this does not close: the same steps on a grid laid on the sphere with a stretch that stays bounded.

## What may have to be let go

> "We're going to have to let go of some assumptions somehow to do this."

Almost every rule tried so far was built the same way, and the roads closed above are roads inside that way of
building. Each habit below was a natural place to start. For each: what is known while it is kept, and what
opens when it is dropped. A new attempt should name the habit it breaks. One that breaks none is most likely on
a road already closed.

1. **"Nothing is chosen", read as "nothing is told apart".** A rule that knows only the point and the x-axis
   has to treat every direction round the x-axis alike, and draws rings. A rule that knows only the point and the
   upright axis has to treat every direction round that axis alike, and adds nothing off the flat plane, or a
   smear, rings or shards. Bodies in many directions need something that tells directions apart round both axes. So the test cannot be
   that nothing is told apart. It is that whatever tells directions apart comes from the flat rule and not from
   a dial: the power, the orbit, c, or a grid as in the cousin.
2. **One formula with no jumps.** Kept, it stretches somewhere (the first line of "What is ruled out"). Dropped,
   each part of space can have its own shape-keeping move, as in the cousin. The price is known: the parts have
   to get smaller without end towards the flat plane. Dropped in the five *Parts* entries, with parts cut by a
   grid or by the orbit and moves carried up from the plane. What these taught: the walls show as cracks, and
   closing the cracks brings back one smooth formula. Not tried: parts whose moves do not keep the flat plane in
   place.
3. **The same rule at every step.** Dropped in *Along once, then one plane*, *Soft mirrors, doubling* and
   *Quaternion square, axis by step*. What these taught: a later step does not mend what an earlier step
   crushed, so every step has to be sound by itself. Dropped again in steps with two and six answers taken in
   turn, each sound by itself: closed under "A wrap of the sphere of directions, at power 2".
4. **An orbit is a point and nothing else.** Dropped in *Pulled plane*, which carries a plane, and *All axes,
   nearest to the last one*, which carries an axis. Carrying the point before, or a size, was drawn too, each to
   place a mirror sphere: closed under "Mirror spheres sized or placed by what the orbit carries".
5. **The length is squared and the direction goes to a direction**, so a sphere round the middle goes to a
   sphere round the middle. Nearly every rule in the lab does this. Inside it two cases stand out: keep circles
   on the sphere of directions round, and the rule is *one plane*; keep the stretch from building up, and the
   only rules found are the pillow grids. One smooth step that sends four directions to one, alike above and
   below, is kept in the three *Four to one* entries, and its stretch builds up. Dropped, length and direction mix, as they do in a sphere inversion about any other
   centre. In the flat rule only the middle point is special, and adding c moves it at once.
6. **Squaring is a turn done twice.** Squaring can be said in several ways. In the plane they all mean the same
   thing. In space they come apart, and each one that has been built on gave a different family in the lab:
   - the point times itself, which needs a way to multiply (the quaternion entries);
   - a turn done twice, with the length squared (the rotor entries, and the picks under "A turn chosen for each
     point");
   - every angle doubled (*Mandelbulb* and the other angle rules);
   - sphere inversions added up (the paper's reading: *one plane*, *two planes* and what grew from them);
   - doubling on a grid (the pillow entries);
   - the move that two points share: each point is reached from two points, its roots. Built on once, by drawing
     the set backwards from four roots: closed under "Two choices at a step".
7. **A point has one next point.** Dropped once, in *Sphere inversions, either side*: two choices at a step, and
   a point is kept if any run of choices keeps it. Keeping a point only if every run keeps it, and running the
   rule backwards from roots, were drawn as well: closed under "Two choices at a step".
8. **The solid is the points that never get away.** Other ways to get a solid from a rule: where backward steps
   pile up, or what a set of moves leaves in place. The cousin is the second kind.
9. **The third direction is more of the same space**, with a height for the point and a height for c. Adding c
   as a 3D point is the lab's own choice. Not tried: reading the third direction as something the flat rule
   already has. One candidate is the size of a disc: every shape-keeping move of the plane has one partner in
   the space above it, which carries the dome over each disc to the dome over the disc's image. Another is the
   hidden axis itself.

## Open directions

Not tried, or not finished.

- **The turn at each step.** Rules that turn each point by something taken from the point or its orbit have been
  tried in several forms: *Turning plane, away* and *along*, *Wind, then square*, *Along once, then one plane*,
  *Pulled plane*, and the three entries built on the quaternion square: *Quaternion square, axis by step*, *All
  axes, nearest to upright* and *All axes, nearest to the last one*. *Turning plane, along* gave the best spread
  and stretched the shapes. The three built on the quaternion square failed outright, because their one step
  crushes a plane. Not found: a turn that the orbit itself picks at each step, built on a step that crushes
  nothing, whose stretch does not show. Each turn by itself stretches nothing. But if the turn changes from
  point to point with no jump, the rule as a whole is one smooth formula, and the first line of "What is ruled
  out" says it stretches somewhere. So what can be asked of such a turn is a stretch that does not show.
- **Back from the Kleinian side.** The cousin's recipe is already a rule applied over and over: slide by the
  nearest whole number of a grid, turn inside out in one of two spheres, repeat, and a point belongs if it never gets out.
  What it lacks is a c, and squaring: each of its moves can be undone, while squaring sends two points to one.
  Open: which change to that recipe brings in c and the two-to-one step without losing the look. In the plane
  this join has been made. Bullett and Penrose (1994, "Mating quadratic maps with the modular group") made rules
  that act as a squaring rule on one part of the plane and as a group of the Kleinian kind on the rest. Lee,
  Lyubich, Makarov and Mukherjee ("Schwarz reflections and the Tricorn") found rules that act as a mirrored
  squaring rule on one part of the plane and as a group of circle reflections on the other, the basilica among
  them. Mj and Mukherjee (2021, "Combining rational maps and Kleinian groups via orbit equivalence") set out
  when a squaring rule and a group of the Kleinian kind can be joined at all. Read for this search, the first
  through a later paper and the third by its summary only: the group half of such a join is made of circle
  inversions and carries over to sphere inversions. The squaring half does not, and the glue used in the plane, a
  theorem that straightens a bent rule into a shape-keeping one, has no partner in space. What did carry over is
  where the cousin's spheres sit: the ones in the row next to its flat plane touch that plane at the points where
  its balls pinch together. Mirror spheres placed that way on a Julia set are closed under "What is ruled out".
- **Mirror spheres that stay clear of the flat plane.** These are the one kind of fold that keeps every shape and
  never tears, for any c. The cousin is made of sphere inversions too, but its spheres sit across the flat plane.
  Spheres round two poles above and below the middle put bodies all over every set, dendrite and Kokopelli
  included, but they came out ribbed and lumpy, and the height of the poles had to be set by hand for each set.
  That rule is not in the lab. Placed by the flat rule itself, on its fixed point, on a grid or by what the orbit
  carries, they are closed under "What is ruled out". What else in the flat rule could place them is not known.
  In the custom approach the step "Sphere inversion" can be set to move only the points inside its sphere, which
  is such a mirror. One sphere above the flat plane and one below, placed by hand, were drawn on the basilica, the
  rabbit, the dendrite and Kokopelli. The custom approach has this rule to load, as *One plane, with a mirror sphere
  above and below*, with sliders for where the spheres sit. The flat cut stays exact and nothing tears. A round bulb with a neck stands
  where the sphere is, and smaller ones lower down: each step back halves their height, so they crowd towards the
  flat plane and most of a body stays bare. A sphere whose middle lies inside a body leaves a pit. A sphere that
  does not touch the set leaves loose pieces, as on the dendrite and Kokopelli. Spheres on the upright axis keep
  their copies on that axis, in stacks and rings, which is the ribbed look.
- **A grid that fits power 2.** The pillow grids are the one kind of wrap whose stretch does not build up, and at
  power 3 one of them is alike above and below and draws bodies on bodies in space (see "A wrap of the sphere of
  directions, at power 2" under "What is ruled out"). At power 2 a whole number across the flat circle has to be
  odd to treat above and below alike, and has to be 2 to keep shapes. Not known: what takes the place of that
  number at power 2. Not tried: the lab's grid laid on the sphere with a stretch that stays bounded beside its
  corners, and on it the steps with two and six answers in turn. A rule in which a point has more than one next
  point, or a solid that is not the points that never get away (habits 7 and 8), is not bound by the count at
  all.
- **Every body's own line as the second axis.** See "The second axis follows the set" under "Where the rule may
  hide". The lines are worked out from the flat rule alone, for any c with a cycle of bodies. In the lab as
  *Two planes, about every body's own line*, for Julia sets at power 2: the fold of *two planes* taken about a
  body's own line in place of the x-axis, and only where the point lies no further from the line than 1.6 times
  the body's half-width there (a dial). A big body's line folds first, then a middle-sized body's, then a small
  one's. Then *one plane*.
  - On the basilica it gives *two planes* again. Each step of *two planes* already carries a body's line onto
    the x-axis, so there every body has bulbs on its own line as it is.
  - On the rabbit the solid is in one piece: a rabbit that can be recognised, inflated as *one plane* inflates
    it, with buds on the tops and the undersides of its bodies. The cut along a body's line shows the body's
    flat outline standing upright, with the buds of its widest point on top. The first drawings: "excellent".
    The lab's picture: "it certainly looks better than every other approach".
  - What it takes to draw it. Both ends of a line are pinch points, and the body's half-width has to be nothing
    there. Any width at an end and a spire stands over the pinch point, up and down: "at the fixed points there
    are these large spires that go in both the up and down direction". And the point of a line that a point is
    folded about has to move without a jump as the point moves. Where it jumps the skin breaks into shards: "the
    3d surface looks so artifacty I can't make out anything". With both seen to, the skin is smooth at 60
    iterations.
  - What is wrong so far. Round each line the body has corners at 45 degrees, the creases of *two planes*. A
    seam shows where the fold stops, and specks lie loose beside it, more of them the longer the reach. The 1.6
    was picked by hand: at 1.2 the buds on the tops are cut off, and with no limit at all a column stands over
    every end of a line. A fold that leaves off bit by bit, its mirror standing up from 45 degrees to upright
    over the last part of the reach, ribs every body across its line and takes the buds off the tops.
  - With the skin smooth: "yeah much better, but there are these gaps in the fractal surface now, and easier to
    see on lower iterations actually".
  - Where the rule tears, worked out point by point at a fixed height: straight over every body's line, where
    the two sides of the body meet, and across each body near both its ends, where the reach of its fold ends.
    Nowhere else.
  - The gaps at few iterations. The bodies are then still joined by thick necks. The reach is measured on the
    finished set and comes to nothing at a pinch point, so it ends inside the neck: the folded skin and the skin
    of the neck stand at different heights there, and a crack opens. At 14 iterations it is plain, at 24 the
    necks have all but closed, at 60 it is gone. A reach that does not come to nothing at a pinch point puts a
    spire on it, because square to one body's line at a pinch point lie the bodies beside it.
  - The two sides of a body. Measured along its line, the rabbit's middle body is the same on both sides to
    within 4 parts in 100, an ear to within about 10. So the skin steps a little along the top of each body.
  - Drawn, and no help against the gaps: the mirror standing up towards the two ends of a line (the cracks
    stay); the mirror also standing up across the reach near a pinch point (ribs again); each side of a line
    measured in its own width, so that both come up to the same height (the scratches stay).
  - One fold is enough. With the middle body's line alone, the body that holds 0, every body still has its buds
    on top: the squaring lays every other body onto the middle body sooner or later and carries the fold to it,
    as it carries the fold about the x-axis along the basilica. The skin then has far fewer scratches and the
    buds are less torn. In the lab as *Two planes, about the middle body's own line*. The cracks at few
    iterations are the same.
  - Asked whether the fold's reach should follow the Iterations dial, to close those cracks: "no".
  - The formula behind the fold. "now you know the constructed approach, it might be the correct solution to
    find the mathematical analog to this operation, so we can use the same formula on any c or mandelbrot".
    What the built fold is, said as mathematics (reasoned): a body is a squashed copy of a round disc, its own
    line is the copy of the disc's level diameter, and the fold is what *two planes* does to the disc of c = 0.
    Since one fold is enough, only the body that holds 0 has to be known, and three numbers describe it, all
    from c with no picture: its pinch point r (the point on its edge that the cycle's own number of steps
    brings back to itself; for a bulb on the big heart of the Mandelbrot set r = ½ − √(¼ − c)), its half-width
    at 0, and how pointed it is at a pinch point. Measured on nine values of c, the half-width the formula
    gives is within about a tenth of the one measured on the flat set. In the lab as *Two planes, between the
    middle body's pinch points*: the fold is about the straight line from r to the point straight across.
    Drawn at 60 iterations: on the rabbit the picture of the traced entry, bud for bud; on the basilica that of
    *two planes*; on Kokopelli and the airplane that of the traced entry; on a c away from the middle of the
    rabbit's bulb a cleaner rabbit than the traced entry gives; on the middle of the bulb with four bodies a
    clean set with buds on its tops.
  - Drawn and dropped on the way: a round reach (a ball about 0 that stops short of the pinch points) cuts the
    bud on the middle body's top flat and leaves a ring where it ends. A set of one body (a c in the big heart)
    folded about the line between its two tips is torn into a rough rock when c is off the x-axis: such a body
    hangs on nothing, is not alike on the two sides of any straight line, and is left unfolded.
  - The Mandelbrot solid is not found. Two readings were drawn. With a point's height added again at every
    step, as in every other entry, what the fold lays flat does not stay flat: the bulbs stay flat plates, now
    with scratches and loose specks. With each point started at its own height in its own Julia solid, and its
    c kept flat (script only), the bulbs do become lumps with buds on them, but the big heart is a drum far
    taller than it is wide, with a torn top. Heights are then counted in the Julia set's measure, and a bulb of
    the Mandelbrot set is smaller than the body it stands for by a factor that changes from bulb to bulb.
  - The verdict, and what was meant. A formula for where to fold is not the analog that was asked for. The fold
    is still a patch laid on *one plane*: "this approach still has the disconnected surfaces, as if it's
    patchwork. I wonder if you misunderstood what I meant by "the mathematical analog" - like how do we
    implement z -> z^2 + c in 3d to do the same thing". The question is one 3D squaring that gives this picture
    with no pieces, and "it might be easier to try to figure it out for the basilica, since it's an easier
    case".
  - The wall over a line can be laid over in two ways: each side of the line kept on its side, as *two planes*
    does, or the whole wall as one, the right side on top and the left side underneath (the clue). On the
    rabbit the two differ little.
  - A set with no bodies, like the dendrite, has no such lines, and the Mandelbrot solid has a different c at
    every point: the entry draws both as *one plane*. For San Marco, whose bodies are about to come apart, the
    page finds no lines either. Kokopelli and the airplane have lines, and have not been looked at closely.
- **A point of space as two flat points.** What the fold does, read with no fold in it. A point over a body's
  line at the height h was laid down to one side of the line, at the distance h. Take both sides at once: the
  point stands for two flat points, z + ihu and z − ihu, with z its flat part and u the direction of the line.
  The flat rule squares both: (z² − h²u²) ± 2ihuz. That is a pair again, with the middle z² − h²u² and the
  half-distance 2|z|h, and c is added to the middle. Kept as it is, with the direction of the new pair too,
  this is the flat rule in four numbers (the plane made complex once more), and no 3D rule. Letting go of that
  direction, so that the pair lies across the line again at every step, leaves three numbers and one formula.
  In the lab as *Two points side by side*; u points from 0 to the fixed point where the bodies pinch together,
  ½ − √(¼ − c), which for a c on the x-axis is the x-axis.
  - Drawn at 60 and at 14 iterations: the basilica, the rabbit, San Marco, the airplane, the dendrite and
    Kokopelli are each in one piece, with a smooth skin and no scratch, seam or crack. The basilica and San
    Marco have whole buds on top and underneath, and smaller ones on the slopes between. With the x-axis as
    the line for every c the rabbit sheds loose pieces: the line has to come from c.
  - By the formula itself: on the upright plane through the line, for a c on the x-axis, it is the flat rule
    (with |x| for x, which changes nothing for a set that is its own mirror image).
  - It is the Mandelbulb's doubling of the height with one change. The Mandelbulb takes h² off along the
    point's own direction from the middle, the same for every c; this rule takes it off along the set's line.
  - What is wrong: a body is a roof and not a ball. Its skin meets the flat plane in a sharp rim all the way
    round, where *one plane* is round (reasoned: beside the flat edge the height grows with every step until
    its square counts, so the skin leaves the edge at a slope and not straight up). On the rabbit a body's
    top carries one small knob where the fold put whole buds. The Mandelbrot solid stays flat, with a tall
    fin beside the cusp, where the line's direction swings round.
  - The roof comes from the length. A point that is both high and off the line lands further out than the
    square of its length, by 4h²t² under the root (t its distance from the line in the flat plane), so it gets
    away sooner. With the direction kept and the length set to the square of the point's length, as *one
    plane* has it, the bodies are round again and the rim is gone. On the flat plane and on the upright plane
    on the line nothing changes, since there the length was the square already. In the lab as *Two points side
    by side, round*. Drawn at 60 and at 14 iterations on the same six sets: one piece each, smooth, with clean
    pinch points.
  - The verdict on both entries: "it's a good attempt, but as you can see with the basilica the bulbs look
    lathed, rather than being true 3d objects. But this is the first time the rabbit in 3d still looks like a
    rabbit!" Only the buds off the flat plane are meant: "not every bulb was lathed, since the ones on the z=0
    slice were not lathed".
  - Why the buds are spun. The height grows by 2|z|h, which asks how long the flat part is and not which way
    it points. Close to the upright axis every direction round that axis then counts alike: a small circle
    round the axis lands on one point. So the bud on top of a body is the flat picture's top bud spun round
    its own axis, with its side buds drawn out into rings, and every other bud off the flat plane is a copy
    of that one. Measured on one squaring, on the upright plane on the line: a small ball is stretched 1.4 to 1
    at 45 degrees up, 2 to 1 at 60, 3.9 to 1 at 75 and 11 to 1 at 85. Laying the pair along another direction
    does not change this, because the half-distance of the new pair is 2|z|h whichever way the pair lies
    (reasoned). The rabbit's top buds are small knobs for the same reason. The Mandelbrot solid stays flat with
    a fin beside the cusp.
  - Drawn with a script, not in the lab: the direction of the new pair kept as a lean. The new point leans
    across the line by twice the angle the new pair makes with "across the line", in full on the upright axis
    and not at all on the flat plane. The rings break up into separate buds, about sixteen round the bud on top
    of the basilica, and buds stand in many more places. But every skin is ribbed with long ridges and the rabbit
    is rough. The same with the middle of the upright axis made smooth, and the round entry with only its
    height law made smooth there, give a wide stack of square plates in place of the bud.
  - Up and across alike. Seen from the line, a point lies x along it, y across it and h high. The height grows
    by 2h·√(x² + y⁴/(y² + h²)) and the distance across by 2y·√(x² + h⁴/(y² + h²)), with the sign of x. The
    middle and the length are those of the round entry. On the flat plane this is the flat rule, and beside it
    the height grows by 2|z|h as before. Beside the upright plane on the line the distance across grows in the
    same way, so there the rule is the flat rule stood upright, with the third direction carried along
    unstretched. The top of a body is then its end on the line, rotated a quarter of the way round. In the lab
    as *Two points side by side, up and across alike*.
  - Measured on one squaring: no stretch on the upright plane on the line at any height (1.00 to 1.01), nor on
    the flat plane. Swapping y and h swaps the two answers. For the basilica the upright cut is the flat rule
    at 12,640 of 12,640 points.
  - Drawn at 60 and at 14 iterations. The basilica and San Marco: round bodies with no crease, and on top of
    each a small round body with buds of its own where the round entry has a stack of plates. A row of small
    buds runs over each body square to the line, as one runs round it in the flat plane. The buds in the flat
    plane are as the round entry has them. The airplane, the dendrite and Kokopelli are each in one piece. The
    rabbit is a rabbit.
  - What is wrong with it. Space is folded over along the upright plane across the line, and shapes are
    squashed beside it: halfway round from the line, 1.2 to 1 at 10 degrees up, 1.9 at 20, 3.6 at 30, 5.9 at
    45, 2.5 at 60 and 1.3 at 75. Across that plane a point jumps to its mirror image in the line. A set that
    is its own mirror image there shows nothing; the rabbit shows a seam across its middle body and across
    its ears, and its bud on top is ragged with loose specks beside it. With the x-axis as the line for every
    c the rabbit is a torn lump. The Mandelbrot solid is not right.
  - Why the rabbit has a seam (reasoned). The top of a body is reached from two sides, and each side brings
    the body's end on the line the other way round. A copy that is not spun needs the two to match, which they
    do only when that end is its own mirror image in the line. A rule that gives each point one next point,
    with no jump, and treats the two sides alike has to spin the copy, wind it twice round or fold it.
  - The verdict on *up and across alike*: "what you have as 1.31 seems much better", and on the rabbit "yes I
    see in your image a seam in the rabbit - but the disconnected surfaces issue we were seeing earlier seems to
    be much better or at least mitigated. We're really getting there, I'd love to see how that is fixed!"
  - What the seam is. Close to the upright axis the rule has to turn "which way from the axis" into "how far up
    and how far across", and a point and the point straight across the axis from it must get one answer, since
    the flat rule gives both the same square. That is a square root, and a square root has to pick one of two
    answers: the seam is where the pick changes. A set that is its own mirror image in its line looks the same
    under both picks.
  - Why it cannot be closed for nothing (reasoned, not proved). The solid looks the same after half a turn
    about the upright axis, because the flat picture does, and the top of the middle body stands on that axis.
    So whatever stands there has to look the same after half a turn. A true copy of a bud from the side does
    not, unless the bud is its own mirror image. What is left is one of these, and each has been drawn:

    | The bud on top | Where | What it costs |
    | --- | --- | --- |
    | spun round its own axis | *round* | "the bulbs look lathed" |
    | two halves, the second rotated half a turn | *up and across alike* | a seam, on every set that is not its own mirror image |
    | two halves joined softly | the soft join, in the lab for one version | the far half of every body is smeared, and a body differs at its two ends |
    | wound twice round | the lean, drawn with a script | twice as many buds round it, each squeezed; ribbed skins |
    | a true copy, with a second pair of answers behind it | drawn with a script | shreds, as in the *Four to one* entries |

    This does not depend on squaring the length: it holds for any rule that gives each point one next point,
    keeps the flat picture, is alike above and below and gives a point and the point across the axis the same
    answer.
  - Soft join. Seen from the line with x counted towards the pinch point: the distance across grows by
    2y·s·√(x² + b²) with b = h²/√(y² + h²), where s runs smoothly from 1 at x = 0 to −1 at x = −w·b, and w is
    the width of the join. Everything else is *up and across alike*. It was in the lab for one version, as *Two
    points side by side, soft join*, with w on a dial, and was taken out at the verdict below. Measured: outside the join it is the entry above (598 points, to 1.5e-14); the
    flat plane is the flat rule (to 3e-15). Drawn at 60 and at 14 iterations: the rabbit has no seam and a whole
    bud on top of its middle body; San Marco, the airplane, the dendrite and Kokopelli are each in one piece.
    What is wrong with it: behind the top of each body the skin is smeared into long soft ridges, plain on the
    far half of the basilica's bodies, which the entry above leaves clean. A narrow join (w under 1) leaves a
    welt where the seam was. A wide one smears more.
  - The verdict on the soft join: "the newest approach is worse, the 1.31 approach is better - the basilica
    looks amazing btw. So remove your 1.32 approach, and try again - you need to identify the root cause (or
    set of them, if there are multiple) for why the seams are there in the rabbit and fix them." And a clue:
    "I noticed that the rabbit's bulbs on the top middle of the fractal surface are disconnected surfaces at
    the seam - I wonder if that helps". No new entry is wanted "until that is resolved without smearing and
    other artifacts". The four bulbs at a pinch point wait: "not until we're done with the n=1 approach".
  - Where the rabbit's seam comes from. Measured on the rule itself and then drawn with a script, on *up and
    across alike*. Nothing of this is in the lab.
    1. The line. The rule lays its line from 0 to the pinch point where the middle body meets the next one. The
       upright axis lands on the next body's far pinch point only if the middle body's side pinch points, where
       its side buds hang, stand square to that line. On the basilica and San Marco they do. On the rabbit they
       are 1.06 degrees off, and the upright axis lands 2.12 degrees (0.006) beside the far pinch point. The two
       halves of a bud on top then hang on two different points, 0.015 apart: the "disconnected surfaces at the
       seam". Across the seam the skin of the middle body steps by up to 3.5 percent. With the line laid square
       to the side pinch points the halves hang on one point, and the largest step is 0.42 percent. For a c on
       the x-axis nothing changes (drawn: at most 24 of 572,368 pixels differ, by one step of rounding).
    2. The two ears. At every pinch point the rabbit has two bodies and they are not alike: in the flat picture
       one has 1.7 times the area of the other. A bud on top was half of the one and half of the other, 2.1 to
       1 by volume. With the change of sign moved off the plane across the line, to x = −0.5·b behind it, each
       bud on top is one whole body: the small ear to one side of the line and the big one to the other, as at a
       pinch point of the flat picture. The tops of the bodies are then not the same after half a turn.
    3. The colours. Wherever the change of sign runs, a point lands on one flank of the next body and its
       neighbour on the other flank. In plain clay, by distance from the centre and by surface direction nothing
       shows there: the skin steps by 0.5 percent at most, and the rabbit is one smooth shape with whole buds on
       top. The lab's first colouring measures how near the orbit comes to a sphere round the middle of the
       picture. The two flanks of a body that stands off the middle are not equally far from it, so the colours
       break along the change of sign, yellow against teal. Reasoned: a change of sign has to run from each side
       pinch point to the upright plane on the line, and on the way it crosses the place where the two landing
       points are furthest apart, so this colouring shows it wherever it is put.
    4. The drawing. A hairline is drawn along the change of sign even where both sides agree exactly. Seen on
       the basilica.
    Also drawn: the change of sign further back, at x = −b and at x = −2b (the step grows to 1.9 percent), and
    the smooth law 2y(x + b) with no change of sign at all (smeared, as the soft join).
  - Asked for next: "Can you keep trying for a 1.33 approach that fixes the seams please, since your 1.32
    approach is better than the 1.31 approach, you're gonna do better this time".
  - The two mends as an entry: *Two points side by side, whole buds on top*. The line stands square to the
    middle body's side pinch points, found from c for a Julia picture (the cycle's length, its pinch point, and
    the point a quarter of the way round that one round of the cycle brings to the far pinch point). The sign of
    x starts to count at x = −0.41·b behind the plane across the line, which on the upright plane on the line is
    a sixteenth of a turn behind the top. Measured on the rabbit: with that width, and with any from 0.2 to 0.41,
    the largest step in the middle body's skin is 0.41 percent and the two halves of a bud on top are equal in
    volume (1.000); at 0.6 the step is 0.84 percent and at 0.75 it is 1.29. The flat plane is the flat rule (to
    3e-15). On the basilica, San Marco, the airplane and the dendrite every point lands where the entry above
    puts it or on that point's mirror image in the line (600 of 600). Drawn at 60 and at 14 iterations: on the
    rabbit whole buds on top and no line under them, and in plain clay one smooth shape; the basilica and San
    Marco as the entry above, less a hairline.
  - The hairline was a fault of the drawing: where a step jumps, the estimate of distance followed a neighbour
    across the jump and fell back on a guess. An entry can now have a neighbour take the side of the jump that
    the point itself took, and no line is drawn. The new entry does; the entry above is as it was.
  - The colours. With an orbit trap the rabbit still shows where the sign changes: its colours break along that
    line, most plainly low on the middle body. Drawn with a script, to close it: a soft change that starts
    behind the buds (0.5·b to 1.0·b, and narrower and wider). The colours then run through and the buds stay
    whole, but the shape gets a welt: a low ridge round behind the top, with ripples at the necks. Landing
    further in or further out inside the soft part does not flatten it (three length laws drawn). Reasoned: the
    soft part has to carry a point from one flank of the next body to the other over that body's top, and the
    top has a bulge and buds of its own.
  - The line elsewhere. For a c that is not at the middle of its bulb the two lines can differ more: at
    c = −1 + 0.045i by 3.9 degrees.
  - The verdict on that entry: "No if you can't do an equivalent in the custom approach, it doesn't count.
    Keep trying".
  - The colours, closed with the shape left alone. The shape keeps the sharp change of sign. The colours follow
    a second point: it starts where the orbit starts and takes the same steps, but its own sign runs from 1 to
    −1 gradually, from the place of the sharp change on. Drawn on the way, with a script:
    1. The colours read the landing before the change of sign, for the step just taken only. The edge stays:
       the steps after it differ too.
    2. A second point that never changes sides. No edge on the middle body, and wrong colours on the others.
    3. A second point that changes over a fixed width of 1.5·b. The rabbit's colours run through, with whole
       buds and a smooth body. But the basilica's bands get kinks: 10,000 to 67,000 of 572,368 pixels change
       by more than 8 levels in 256.
    4. The same with the width a number times how far c lies off the line the squaring lands on. For a set that
       is its own mirror image that is nothing, the second point is the orbit's own, and the picture is the one
       of before (basilica, three views, and San Marco: at most 32 of 572,368 pixels differ, by rounding). On the rabbit, with the
       number at 3, the width comes to about 1.4·b: no edge in the colours from above, low, on top of the
       middle or close on a pinch point. This one is the entry now, and the softness dial for the shape is gone.
  - In the custom approach. Two pieces were missing and are steps now: one finds the middle body's side pinch
    point for a c, and a point that a step names "colours" is the one the colours follow. With them the entry
    is a rule to load, *Two points side by side, whole buds on top (power 2)*. Its numbers are the entry's on
    every preset (largest difference 1e-15, over some 1,200 steps each). Its pictures are the entry's: drawn at
    one size with the bailout radius at 64, at most 26 of 271,364 pixels differ by more than 8 levels, on the
    rabbit from four sides and in plain clay, the basilica, San Marco, Kokopelli, the airplane, the dendrite, the
    fat rabbit, the cracked basilica and the Mandelbrot picture.
  - The Mandelbrot picture of the entry takes, for every c, that c's own line. It is the solid of the entry
    above with small changes in the bulbs, and it is not right.
  - Left on the rabbit by that version: one colour stripe had a sharp corner low on the middle body, where
    1.34 had the break.
  - The verdict on those colours: "the colors still look a little off, can you improve the algorithm so it's
    more seamless?" What was off, close up: that corner. The second point's change of sign was squeezed into a
    thin strip there, because its width was counted in b, which shrinks fast towards the flat plane. Drawn with
    a script: the change spread over the whole back of a body, from a sixteenth of a turn behind the top down
    to the flat plane, as the cosine of the angle round behind the top, with x counted
    1. in b: smooth seen low, a hook left seen from above;
    2. in the height |h|: smooth from above, a kink seen low;
    3. in between, sqrt(b·|h|): smooth from both;
    4. as 2, but starting 30 degrees in front of the top: the smoothest bands of all, and the buds on top lose
       their colours.
    The third is the entry now, and its rule in the custom approach. The dial is the share of the back that is
    used, times how far c lies off the line: 2 at first, which makes 0.96 of the back for the rabbit. The
    basilica and San Marco are unchanged (at most 32 of 572,368 pixels, by rounding). The entry and its rule to
    load still draw one picture: at most 26 of 271,364 pixels differ by more than 8 levels, on the same
    fourteen views.
  - Left on the rabbit: fine saw-teeth along one stripe, close up.
  - A hint: "the julia at 0,0 is just a circle and looks great, and the julia at any_x,0 looks way better than
    0, small_y... it's interesting how the disconnected stuff appears even with something like 0,0.01 but not
    0.01,0, which looks fine. Also, perhaps another clue: disconnected julia sets look really bad too. like
    0.25,0 is great, 0.26,0 is bad. The reason why for both of these might point to the solution".
  - The reason, one for both. The line was aimed at the fixed point a = 1/2 − √(1/4 − c). In a set with a cycle
    of bodies that is the pinch point where the middle body meets the next one. In a set with one body (c in
    the big heart) it is no pinch point at all: it lies inside the body, beside c itself, so a small c decides
    which way the whole rule faces. For c = (0.01, 0) the line lay along x, for (0, 0.01) along y. And beyond
    c = 0.25 on the x-axis that point leaves the x-axis, so the line tilted (11 degrees at 0.26) although the
    set is still its own mirror image in the x-axis.
  - Measured, with a script, for some sixty c in the big heart: the step of the skin where the sign changes, as a
    share of the skin's distance from the middle, for every direction of the line. With the line at a it is 2
    to 47 percent. Some direction always leaves less than 2 percent, out to the heart's edge. The best
    directions come in two families, about 70 degrees apart. Neither is matched to better than 8 degrees by any
    simple formula tried (the directions of c, a, c + a, c + b, 1 + 2c, their square roots, and lines square to
    the points that one to three steps bring to ±a, ±b, 0 or c).
  - What the entry does now for a c with no cycle of bodies, in three cases. Close to the x-axis (within 0.13)
    the line stays close to that axis: the top of the body lands on −b, the body's far end (b = 1 − a). Further
    from the axis, inside the heart, it is the rule for a cycle of bodies taken with one step: the line stands
    square to the two points that one step brings to −a. Close to where a bulb of 3 to 6 bodies hangs on the
    heart, and everywhere outside the heart, the line points at a as before. Beyond the cusp both fixed points
    count alike, so a c on the x-axis has the x-axis for its line. Measured: 0.3 to 3 percent out to nine
    tenths of the way to the heart's edge; close to the edge, between the bulbs on the left, 4 to 14.
  - Drawn: (0, 0.01), (0, 0.1), (0.26, 0), (0.3, 0) and (0.3, 0.05) are whole, smooth bodies with even bands.
    (0.2, 0.3) and other sets well off the x-axis are whole and smooth in plain clay, with plates of colour.
    The rabbit, the basilica, San Marco, the airplane, Kokopelli and the cracked basilica are as before (at
    most 32 of 572,368 pixels, by rounding), the dendrite too (26 pixels).
  - Why plates of colour. The first colouring magnifies a small step in the skin: it reads how far the first
    few points of an orbit are from the middle, and a step of one percent is doubled at every squaring. On a
    body that is nearly round the whole pattern is that fine, so every small step shows as the edge of a plate.
    They stay away only where the rule's two mirrors are one, which is a line on the x-axis. A blend of the two
    recipes was measured and dropped: between them the step grows to 10 percent.
  - The Mandelbrot solid of the entry changed with this. Its big heart is no longer a thin plate with a fin: it is a
    tall drum, cut by a slot along the x-axis where the first case ends. With the first case alone for the whole
    heart it is smoother, but the Julia sets off the axis are then angular. Neither is right.
  - Not found: one formula for the line of a set with one body. Still wrong: the picture jumps where a case
    changes; close to the heart's edge between the bulbs the step is 4 to 14 percent.
  - Asked for next: "make sure it's a universal solution, like it works on other Julia's too".
  - Eighteen kinds of Julia set drawn with the entry as it stands: one body near and far from the x-axis, bulbs
    of 2, 3 and 4 bodies at and off their middles, the fat rabbit, a set on the heart's edge, a dendrite,
    Kokopelli, and dust. Right to the eye: the sets near the x-axis ((0, 0.1), (−0.5, 0.1), (0.35, 0.1),
    (−1, 0.15), (−0.8, 0.156)), the rabbit, the fat rabbit, the four-body bulb, the basilica, the dendrite,
    Kokopelli, and the dust at (0.4, 0.4), which stays dust. Weak: one body well off the axis ((0.2, 0.3),
    (−0.3, 0.3): smooth domes with plates of colour), the sets at the heart's edge between bulbs (the Siegel
    disc, (−0.4, 0.6): flat stars with ridges), and (−0.835, −0.232), a chain with breaks.
  - A test that any Julia set can be put to, with a script. Along the surface where the sign changes, follow
    both landings and find where each leaves the set's skin; the answer is how far apart the two places are.
    It needs no pinch points and no bodies. Searched over every degree it finds the rabbit's line by itself
    (121.3 degrees, where the side pinch points give 121.0) and the four-body bulb's (92.8 against 92.7). So
    the lines of the bulbs are what this test asks for.
  - The line with the smallest answer is not always a good line. Drawn for the same eighteen: (0, 0.1) and
    (0.35, 0.1) come out smooth, with no plates. But the dendrite and (−1, 0.15) are wrecked, (−0.835, −0.232)
    flies apart, and the dust at (0.4, 0.4) turns into one solid egg. A line settles more than the seam: it
    settles the whole shape of the solid over the flat set. A second measure, the jump in what the colours
    read, did not mend the choice.
  - Not found: a rule for the line that holds for every Julia set. The test is needed and is not enough; what is
    missing is a measure of whether the solid still is the flat set, made thick.
  - The answer to that: "all I hear is that you're not done yet, and I asked you to keep trying and don't come
    back to me until you find it".
  - What the lines that close the seam are, measured with a script: the middle body's skin, along the surface
    where the sign changes, found once with the front's sign and once with the back's sign on the first step,
    for every direction of the line.
    1. For a small c they make two families. With c straight above the middle they stand at 55 and at 125
       degrees, whatever the size of c below 0.3, and the step they leave is about 1.3 percent of the length of
       c: 0.12 percent at c = (0, 0.1), where the line of the three cases left 1.5.
    2. As c goes once round the middle each family rotates by about 77 degrees and runs into the other. It is one
       curve of lines, and a round trip about c = 0 carries a line of one family onto the other. So no choice
       is free of a jump everywhere: one branch has to be taken, and a cut laid somewhere.
    3. The families differ in how the line lies in the body: across its short way, or along its long way. Both
       close the seam in the skin about as well. Drawn, the lines along the long way give whole, smooth bodies
       with even colours. The lines across the short way leave plates of colour and, further out, flat faces.
       Followed outwards, the long-way family arrives at the pinch-point lines of the bulbs.
    4. A flat reading of the same: the line across is laid where the outline, seen from the middle, is most
       nearly the same to its left and its right within 45 degrees. It matches the lines measured in space to a
       degree or two for most sets and misses by ten for some, so the lab measures in space.
  - As an entry: *Two points side by side, line along the long way*. Two steps, the same for every c of a Julia
    picture. The long way: the outline of the flat set at a low level of the escape potential, seen from the
    middle, and the direction of its second harmonic. Then, if a body lies round the middle, the line within 25
    degrees of that which leaves the smallest step in the body's skin; where the side pinch points give a line
    as good, that line is kept. With no body round the middle the long way is the line. In the page a new c
    takes about a tenth of a second.
  - Measured, the step in percent, entry above against this one: (0, 0.1) 1.5 and 0.12; (0.2, 0.3) 2.0 and
    0.56; (−0.3, 0.3) 0.9 and 0.46; (−0.5, 0.1) 3.5 and 0.36; (−0.1, 0.6) 3.1 and 0.28; (−1, 0.15) 5.7 and
    4.1; the Siegel disc 11.8 and 6.1. The rabbit (0.33), the basilica, San Marco and the airplane are
    unchanged.
  - In the custom approach: the step longway( ) gives that line for a c, and the entry is a rule to load, *Two
    points side by side, line along the long way (power 2)*. Entry and rule draw one picture: on seven sets, at
    most 15 of 271,364 pixels differ by more than 8 levels.
  - Shown a sheet of five sets on the positive x-axis, each drawn with the x-axis as its line (a tall egg) and
    with the y-axis (a lower body with dimples, and holes at c = 0.3): "what you're doing with this image looks
    amazing, keep it up". Which of the two rows was meant was not said.
  - The sets that are twisted. A c off the middle of its bulb does not lie on its own body's line, and the body
    is not its own mirror image in any line. Measured: with the line and the place of the change of sign both
    chosen freely, the step stays at 2 to 3 percent: 2.8 on (−1, 0.15), 2.5 on (−0.8, 0.156), 2.0 on the Siegel
    disc. Drawn or measured to close it, and dropped:
    1. The change of sign made as a roll: the landing is turned about the line from c, over the roof of the
       next body, keeping its distance from that line. No step is left, and the back of every body is drawn
       into long ridges, the rabbit's and the basilica's too: the buds on that roof are spread over the back.
    2. The landing behind the change of sign turned about the next body's far pinch point, so that the mirror
       is that body's own line: 5.8 to 3.3 percent on (−1, 0.15), and it breaks (−0.8, 0.156).
    3. Every landing turned about the upright axis through c by an angle that grows with its steepness: 2.6 to
       0.6 percent on (−0.8, 0.156), and no better on (−1, 0.15), the Siegel disc or the rabbit.
    4. The extra term of the across-part made narrower. The step falls with it: on (−1, 0.15) 4.2 percent as
       the entry stands, 1.7 at seven tenths and 0.9 at half. The buds on top are drawn out across the line,
       and below about half they are ridges again. On the Siegel disc half gives a smooth body.
  - Not found: a body with no seam for a set that is twisted. Reasoned: the rule's jump shows nothing only where
    the next body is its own mirror image in the line from c, and such a set has no line of that kind.
  - The verdict on that entry: "much better (yes I was referring to the lower row), but still a few issues - but
    at least the surface seems smooth in the rabbit". The issues, at the most iterations: on the rabbit the buds
    on top and underneath, "their tops seem to be floating", and "the more I zoom into the smaller bulbs on those
    ones, the more they seem off"; and between the Julia sets at (0, 0.60) and (0, 0.61) "something in the math
    snaps", and it goes back between 0.62 and 0.63, all before the heart's edge near (0, 0.635). "These
    discontinuities in the algorithm need to be resolved, it may be time to look at what you're doing as a whole
    and attempt to replace operations with equivalent, more elegant solutions."
  - The snap, found. Up the y-axis the line that closes the seam moves steadily, from 124 degrees for a small c
    to 99 at (0, 0.6), while the long way stays near 128. The search looked only within 25 degrees of the long
    way. From (0, 0.57) on the good line lay outside that, the search held nothing good, and its answer hopped
    between the two ends of what it searched. The same search also weighed several dips against each other,
    kept the pinch-point line by a margin, and turned the line round when the other way was a little better: each
    of these could flip from one c to the next.
  - The search as it is now. A set with a cycle of bodies takes the line square to its side pinch points, and
    nothing is searched. Any other set: the deepest dip within 45 degrees of the long way, followed down by
    halving, with the front of the line always towards the fixed point. Up the y-axis the line now goes 112
    degrees at 0.50, 108 at 0.55, 98 at 0.60, 99 at 0.61, 98 at 0.62, 102 at 0.63: no snap before the heart's
    edge. Past the edge the set is no longer one body and the line changes with it.
  - The floating tops, found. The top bud of the rabbit's taller pair ends at height 0.523, and a small piece of
    the set lies loose at 0.550: measured on the rule itself, not a fault of the drawing. The reason: a point
    beside the upright axis lands above the flat plane, by twice the square of its distance from the axis. A
    pinch point's neck is thinner than that, so the copy of a bud is cut where the bud narrows to its own pinch
    point, and whatever hangs beyond is left loose. On the basilica the bud on top stands on the axis itself and
    nothing is cut.
  - The mend. The two extra terms are shares of one thing: with t the share of height in a point's distance from
    the line, t = h²/(y² + h²), the across-part has h²·t under its root and the height y²·(1 − t). The shares now
    go through a smooth step first, S(t) = t³(10 − 15t + 6t²). Halfway between the flat plane and the upright
    plane on the line S is the share itself and nothing changes. Beside the upright axis the landing lies in the
    flat plane to a higher order (the lift falls from 2y² to about 6y⁴/h²), and beside the flat plane in the
    upright plane on the line. No number is chosen.
  - Measured with the step: the seam on the rabbit 0.22 percent (0.32 before), (−0.5, 0.1) 0.32 (0.36),
    (0, 0.1) 0.12 (the same), (0.2, 0.3) 0.7 (0.6). The lines that close the seam stay within a degree or two
    of where they were.
  - Drawn at 60 iterations: each bud on top of the rabbit carries a pair of small buds on its own top, and
    the small buds along its edge are whole. Far above them a few specks are still loose, each much smaller than
    before. The rabbit's bodies, the basilica and its bud on top are as before to the eye.
  - Drawn on the way and dropped. The extra terms raised to a higher power all over (the third and the fourth):
    the tips hang on, and the bodies are ribbed, the rabbit's and the basilica's. The terms switched off inside
    a cone round the upright axis by a step between two chosen shares (0.08 and 0.35): the tips hang on and the
    bodies stay smooth, with two numbers picked by hand. The plain smooth step t²(3 − 2t): one of the two tips
    still loose.
  - The custom approach: the rule to load has the step as the function share( ), and draws the entry's picture
    (at most 18 of 271,364 pixels differ by more than 8 levels, on fourteen views).
  - Asked next: "did you do the elegant formula yet? also, the julia at 0,0.61 has a lot of disconnected surfaces -
    what's going on".
  - The formula: not yet, for the line of a set with one body. That line is still found by a search, the deepest
    dip near the long way. What is a formula: the rule itself, the long way, and the pinch-point line of a set
    with a cycle of bodies.
  - (0, 0.61), found. Drawn four ways, with the old share or the smooth step, and with the line at the fixed
    point or at the dip. The tears come with the line at the dip, under either share. That line closes the seam
    on the middle of the body (3.6 percent, against 18 for the line at the fixed point, counted over the whole
    reach of the set as well) and breaks the rest. The line at the fixed point leaves one clean cut across the
    body. Close to the heart's edge the body is wound like a pinwheel, and no line serves all of it.
  - Drawn with a script: the same sets with none of the across-part's extra term. That term is the only thing in
    the rule that jumps, and without it every set with one body is whole and smooth, the Siegel disc and
    (0, 0.61) too. But San Marco and the fat rabbit, whose bodies are about to pinch, lose their whole buds on
    top to ridges. Keeping the term by how strongly a cycle of bodies pulls gives the same loss at the edge of
    every bulb.
  - The mend in the entry. For a set with one body the entry has already measured how far apart the two sides
    of the seam are on its line. Up to half a percent of the skin's distance the extra term is kept whole;
    beyond that it is cut down in proportion. Kept: all of it at (0, 0.1), 0.77 at (0.2, 0.3), 0.35 at
    (0, 0.5), 0.18 at (0, 0.55), 0.19 at (0, 0.61), 0.08 on the Siegel disc. Drawn at 60 iterations: up the
    y-axis from 0.40 to 0.63 every set is one smooth body. The half percent is a number picked by hand.
  - The custom approach: the function kept( ) gives that share for a c. Entry and rule draw one picture on
    twelve views (at most 18 of 271,364 pixels differ by more than 8 levels); on the dust at (0.35, 0.1), an
    open shell of thin sheets, 777 differ.
  - Said of that version: "there's still weird behavior in the z-axis bulbs - like look at the kokopelli fractal
    at maximum iterations, half of the vertical part of the fractal above the center sphere is discontinued and
    missing". And: "you may have fixed the 0,0.61 julia, but if I keep going to 0.65 it's still messed up. Like
    try different things before you consider them done, they were very easy finds".
  - The Kokopelli, found. The upright arm is a hair that wanders from side to side. A point beside the upright
    axis still landed a little above the flat plane, by more than the hair is thick where the arm leaves the
    middle body, so the arm's lower half was lost. Drawn with three sharper shares; each makes the arm whole.
    Taken: t³/(t³ + (1 − t)³), which is h⁶/(y⁶ + h⁶), sixth powers where the first rule has squares. It stands
    in place of the smooth step. The two sharper ones leave a dark dent on the rabbit's middle body.
  - (0, 0.65), found. Past the heart's edge the entry found no body round the middle and kept the whole extra
    term. Every torn preset was such a set: (−0.4, 0.6), (−0.70176, −0.3842), (−0.835, −0.2321), (0.285, 0.01),
    and the y-axis from 0.65 on. Such a set now keeps none of it.
  - More snaps, found by following the line along straight paths of c in small steps. Inside the heart two dips
    lie some 40 degrees apart over a wide region, and the search hopped from one to the other: by 43 degrees
    between (−0.325, 0.13) and (−0.35, 0.13), by 54 between (−0.4, 0.18) and (−0.4, 0.20). At the heart's edge it
    hopped between shallow dips: 102, 151 and 127 degrees at (0, 0.63), (0, 0.64) and (0, 0.65).
  - Drawn and dropped. The long way alone, with no trying of lines: nothing can hop, but Flint, Split conch,
    Plated egg and the fat rabbit become ribbed shells, where a line 13 to 30 degrees from the long way closes
    them. Every tried line weighed by its step, with no closing in on the dips: the line sits between the two
    dips, where neither closes.
  - In the entry now. Every dip is closed in on, and the dips are blended, each counting by one over its step to
    the power 4. One clear dip is taken as it is; two that are nearly as deep give a line between them. Where the
    blend leaves more than one and a half percent, the line swings back towards the long way. The kept share is
    read on the line that results.
  - Followed along seven paths of c: inside the heart, across the x-axis, across the heart's edge at three
    places, into the rabbit's bulb and into the bulb of two bodies. Inside the heart and across its edge the line
    moves at most 12 degrees in a step of 0.0125, and 4 degrees in a step of 0.01 up the y-axis. Where a bulb
    hangs on the heart it still turns at once: 21 degrees into the rabbit's bulb, 15 into the bulb of two bodies.
  - Drawn at 60 iterations: all 26 presets, and the y-axis from 0.3 to 0.8 in fifteen steps. No torn set among
    them. Up the y-axis the bodies go from lumps (to 0.5) to twisted ropes (from 0.54) with no hop.
  - Still wrong. Near (0.2, 0.435), close to the heart's edge, the step reads 0.4 percent on a narrow band of c
    and the whole term is kept, but the picture is rough there: the measure sees the seam on the middle body
    only. Past the cusp, at (0.285, 0.01) and (0.35, 0.05), the set is open cups. Close to the edge and past it
    the buds on top are ridges. Three numbers are picked by hand. A new c takes 0.1 to 0.2 seconds.
  - The custom approach: share( ) is the new share. Entry and rule draw one picture on twenty views (at most 26
    of 271,364 pixels differ by more than 8 levels; 4 on the dust at (0.35, 0.1)).
  - Said of version 1.41: "when you describe what's wrong, you describe the math instead of what I can see
    visually, since I understand visual but not math. When I zoom in on the top buds for the rabbit, they're
    still floating - it sounds to me that there's no avoiding this, since you're using approximate values
    somewhere rather than using c perfectly or something". And: "It sounds to me that you're tackling the
    symptoms and not the root causes".
  - Looked at as the user looks. At 60 iterations small bulbs beside the rabbit's top bulb hang loose in the air,
    a little to the side of straight up.
  - In the solid, or only in the drawing? A block of space round the side of the top bulb was filled point by
    point with the rule itself. The loose bulbs are separate pieces, at 30, 60 and 200 iterations alike. So it is
    the rule: not the drawing, not the number of iterations, and not how exactly c is used.
  - The cause. What stands on top of a body is a copy of what sticks out of its side. The copy is put down
    exactly only straight up through the middle. A little to the side it is put down a hair above the flat
    picture. The flat picture's bulbs hang on necks that narrow to nothing, so the neck is missed and the bulb
    floats. Versions 1.39 and 1.41 made the hair thinner and never nothing: the user's reading, symptoms and not
    the cause, is right.
  - Tried with a script, not in the lab: the copy put down exactly in a wide wedge round straight up (30
    degrees to each side), with the tilt from the flat plane stretched to fit. The loose bulbs beside the top
    bulb are then one piece with it (counted). The price, drawn: where the wedge ends, further down the side, a
    bulb that 1.41 leaves out comes up half sunk into the skin, and small dents show, on the basilica's top bulb
    too. A wedge of 40 degrees moves the same lower down and stretches it. Exact near the flat plane as well:
    the bulbs between are squashed into flat plates.
  - Reasoned, not proved for every rule. On top the solid copies the flat picture; at the side it is the flat
    picture; halfway between a bulb can be neither. So somewhere between the top and the side there is a stretch
    where bulbs are spoiled. It can be spread thin over the whole top (1.41: small bulbs float everywhere but
    straight up) or packed lower down (the trial). Behind it stands a proved fact: in the flat picture squaring
    keeps every small shape true, and no rule in space can do that everywhere.
  - The demand that follows: "you've identified the flaw precisely". And: "consider that we're only halfway
    with the algorithm, with the next step being how to identify how to fill in the space on the surface with
    more bulbs. So, whatever approach you use to get the 3d bulbs to work, it can't have this flaw. So we need a
    non-smearing, non-disconnected non-stretched method to getting those bulbs where we want (like I should be
    able to zoom into any combination of a normal vs. vertical bulb on a vertical/3d bulb and it looks just like
    every other bulb)".
  - On quaternions, set straight: "I don't mean replace what we have now with pure quaternion rotations, but
    that if we do anything that resembles rotations or whatever that we utilize quaternion math so that we don't
    hit the limits of 3d rotations". Checked on this entry: its step has two rotations, the doubling of the
    angle from the line and the rotation of space by the line's own angle. Both are worked as products of the
    point's own three numbers, with no pair of angles anywhere, and the first is the quaternion square about the
    line. So no limit of 3D rotations is met in this entry, and the flaw does not come from one.
  - The step as moves, which the Learn tab plays for this entry and for the entry above. A point behind the
    middle goes to the place in front that has the same answer: half way round the upright axis, or, just
    behind the top, straight across to its mirror place. A point between the flat plane and the upright plane on
    the line is pushed sideways. Then its angle from the line is doubled, which is the quaternion square about
    the line; space rotates by the line's angle; the length is squared; c is added. The first two moves are what
    the entry adds to the quaternion square. The push is where the flaw lives.
  - Where the flaw has to sit, reasoned and not proved. The bud on top is made by folding space over a sheet,
    the upright plane across the line near the top, so that the sheet lands on the flat plane; the bud is whole
    because the solid is its own mirror image in the flat plane. Such a sheet cannot run down to the flat
    plane: where the two met, a step up and a step along the flat plane would land the same way, and the flat
    picture's own bulbs there would be crushed. So the sheet has an edge part of the way down every body. At
    that edge the fold no longer lands on the flat plane, and a bulb that sits there is cut by it: the loose
    bulbs of the entry, the half-sunk bulb of the wedge. A rule of this kind can move the edge and cannot be rid
    of it.
  - A sheet with no edge. The only one found by reasoning closes round: a cone through the upright axis, opening 60
    degrees, which is the flat plane folded in two by the half rotation and rolled up. The flat rule itself
    can act on it with nothing stretched, so every bulb of the flat picture would stand on it exactly, with its
    neck. What that brings, reasoned: a whole second ring of bulbs over every body, through its top, and more
    big bodies off the flat plane, not only one bud on top. Between such a cone and the flat plane the step has
    to stretch, by how much is not known. With a cone to each side, alike, the two touch along the upright axis
    and the step is squeezed between them at the very top. Drawn so far as cuts only, with a script, for the
    basilica: the flat picture, and its copy on a cone to each side, above and below. A bud stands on top of the
    middle body, and four whole arms of the picture rise from it, two above and two below. No solid yet.
  - Asked for next: "I'd love to visually see your representation of my demand so I can respond better. and of
    course, your solution will speak for itself when you do it". Drawn and sent, with balls standing in for the
    true shapes: a middle body with a big body at each end of its line; on every body two bulbs in its own flat
    plane, two square to that plane and one at its tip, all of one size; and on each of those the same again.
    Close views of a bulb on top, of a bulb in the flat plane of a bulb on top, and of a bulb on top of a bulb in
    the flat plane are drawn to look alike. Under it, in real pictures: the basilica's bulb on top in the lab,
    where the demand is met at that size, and the three things that must not happen (rings, loose bulbs, a bulb
    half sunk). Whether this is the demand is not yet answered. The reference picture, *Balls on balls*, has no
    arms: bodies of middle size stand on the middle body, and small ones all over.
  - The cone, thought through further and not built. With a cone to each side the two touch along the upright
    axis and leave a thin gap between them that widens up the bud, so the bud on top would carry a spoiled band
    along its middle. With one cone the bud is whole, but the solid is lopsided, with arms on one side only.
  - Drawn with a script, not in the lab, and dropped. The plane across the line squared true to angle near the
    top and near the flat plane, with the along-part x² + (2S − 1)(y² − h²) and the across-part and the height
    to match: every skin is ribbed, swirled or finned, on the basilica too, and each of the two changes does it
    alone. The entry's own formula is a narrow good place: the basilica it draws is smooth.
  - Drawn with a script, not in the lab. The entry with the height's extra term exactly nothing within 20 degrees
    of straight up, then raised within 3 degrees to at least a tenth of y²: the loose bulbs beside the rabbit's
    top bulb are joined on, and no bulb comes up half sunk further down. But a bulb that stands where the cut
    passes is sliced flat. So the three ways to end the fold each leave one thing: loose bulbs (the entry), a
    bulb half sunk (the wide wedge), a bulb sliced flat (the clean cut).
  - The picture of the demand was confirmed: "Yes, that's it". So the target is: on every body two bulbs in its
    own flat plane, two square to that plane, one at its tip, all of one shape, each carrying the same again; a
    big body at each end of the middle body's line and no other big ones; bare skin elsewhere.
  - Drawn with scripts after that, none in the lab.
    - The along-part made true to angle near the top only, x² − h² + y² there and x² − y² − h² elsewhere, with
      the change made within 3 degrees or spread over 55: scratched or swirled skins both ways. Every change of
      the along-part tried so far roughens the skin; with the along-part left alone the basilica stays smooth.
    - The clean cut moved to 17 degrees, into what is a gap between bulbs on the basilica: on the rabbit a big
      bulb stands there and is sliced through. Where the gaps are differs from set to set.
    - A quarter rotation about the set's line for every point nearer the upright plane on the line than the flat
      plane, then the near-flat law of *Two points side by side, round*. On the basilica this is the picture:
      the bulb on top is a rotated copy of the side bulb, and the skin beside it is bare. Thin slits show on the
      bulb where the two parts meet. The rabbit is shredded: the planes of the rotation cut its other bodies.
    - The same kept to the reach of the entry *Two planes, between the middle body's pinch points*, with the
      round law under it: the basilica as above; on the rabbit the tops come out as ribbed fans with a loose
      plate.
  - Of those rules the first was picked: "rule A seems the best so far, rule B causes stretched stuff, same with
    C. Again don't stop until everything clears". Rule A is the entry's own fold, exact near the top, with an end
    to it.
  - As an entry: *Two points side by side, the bulb on top alone*.
    - Where the fold ends. What hangs beyond the next body's far pinch point is bounded, in the flat picture, by
      two outside rays that end on that point. They pass through no bulb. A point is folded only if its copy
      lands between them; any other point near the top is lifted clear of the flat plane, as far as its copy
      lies nearer the flat plane than the upright plane on the line. So the bulb on top keeps all that hangs on
      it, and the next body's small rim bulbs are no longer copied beside it as loose pieces. Which side of the
      two rays is "beyond" is settled far out, where the rays run straight: close in they wind in spirals for a
      c off the middle of its bulb, and settling it there gave the wrong side on the cracked basilica.
    - The stretch, measured. The fold of the entry above lands a point of the plane across the line at less
      than twice its angle from straight up: true at the top, about twice too wide 20 degrees out, five times at
      35, without limit at 45. A round bulb near the middle survives that; a thin arm further out is drawn as a
      ribbon. On the Kokopelli, whose hanging piece is a wide tree of arms, those ribbons showed as plates
      beside the middle body. They are not solid: followed step by step their points leave after about twenty
      steps, and the plates go when the view is moved in.
    - The fold made true to angle for the folded points alone: the across-part's extra term over cos² of twice
      the angle. The skin is not among the folded points, so it stays smooth, where the same term on every point
      roughened it. The Kokopelli's arm on top then branches like the arms of its flat picture, and the plates
      are all but gone.
    - The matching term for the height: a folded point's height times sqrt(1 + keep²·tan² of twice the angle),
      over the cosine of the angle, so that a copy is as thick across the plane as it is wide in it. Drawn first
      it brought fine dust beside the basilica's bulb on top. The dust was made in the drawing: the factor was
      worked out for every point of an orbit, also where it is not used, and for a point on the diagonal between
      across and up it divided by nothing in the graphics card's short numbers. Written from the share of the
      height in the distance from the line, a number between 0 and 1, it stays finite. With it the Kokopelli's
      slivers are gone but for one thin arc, and the rabbit's buds on top are a little slimmer across.
    - Looked at: the 26 Julia presets from the default view and from the side; close views of the basilica, the
      rabbit, the Kokopelli, the cracked basilica and the airplane; c slid up from the basilica to the edge of
      its disc, and along the rabbit's bulb to where it joins the heart. Only sets with a cycle of 2 to 6 bodies
      change. The rays are found at every stop of those paths, in about a fiftieth of a second for a new c.
    - Entry and custom rule draw one picture, on seven Julia sets. The Learn moves end where the rule ends, on
      ten values of c.
    - Looked at after that: the preset Cracked Basilica has a c with a height of its own, (−1, 0.045, 0.026), and
      its bulb on top stands clear of its body under this entry and the one above. With the flat c, (−1, 0.045)
      and (−1, 0.1), the bulb on top joins its body at a pinch, as the bulbs of the flat plane do: straight up
      the solid is whole but for a stretch of 0.005 at the pinch itself, where the flat picture has none either.
    - The thin lines on a set that is not its own mirror image, measured. They are copies of the
      place where the sign changes: two points either side of a line are treated alike until, a dozen steps on,
      one stands just in front of that place and the other just behind it. The step there is as large as the
      front of the middle body is lopsided: 3 to 9 percent of its radius at (−1, 0.1) between 27 and 45 degrees
      from straight up, at most 0.6 percent on the rabbit. It has one sign over the whole front, so the skins
      the two answers give never cross, and no placing of the change removes it. Drawn and dropped: the line
      turned by 4 and 8 degrees (the step stays), the change nearer the top or further back (the same, or
      thicker ledges), the push faded out between 15 and 30 degrees (flakes and ridges), the change put on the
      plane across the line (a cliff under the bulb on top), and narrow soft changes (welts along every copy,
      on the rabbit too). The reason, reasoned: the flat plane asks for the back of a body to be its front
      rotated half way round, the top asks for its front mirrored, and the two agree only where the next body
      is its own mirror image in the line from c.
    - The Mandelbrot picture was set aside, and the rest asked for: "ok don't worry about the mandelbrot, keep
      resolving the issues. again don't tell me you didn't find it I believe in you".
    - The thin lines, mended. The change of sign stays where it is, and the gap it leaves in the skin is closed:
      a point near the change is first moved a little along its own direction, in front of the change one way
      and behind it the other, each half the way, so that the two skins meet in the middle. How far is measured
      for the set. Along 71 lines that lie in the change of sign, from one side of the flat plane over the top
      to the other, the skin is found with the front answer and with the back answer; the move takes up their
      ratio; and that is done again with the move in place, up to four times, since the move changes the solid a
      little. The move fades to nothing a short way in front of the change and a longer way behind it. A set
      that is its own mirror image measures nothing and is drawn as before, dot for dot.
    - Drawn first and dropped: the whole move given to the points behind the change. At (−1, 0.1), and on a
      rabbit at (−0.16, 0.7344), the lines went. At (−1, 0.15) and (−1, 0.2) the bodies came out lumpy, with
      ridges where the lines had been: one fault for another. Shared between the two sides, the same sets are
      smooth.
    - The second point, which the colours follow, is not moved. Moved with the rest it put small islands into
      the bands of colour; left alone, the bands run as they did.
    - What the measuring showed. The gap is not spread over the back of a body: it is a flat-topped band from 20
      to 45 degrees from straight up on either side, where the fold lands a point far to one side. Nearer the
      top and nearer the flat plane the two skins meet within a percent as they are. A curve of three waves
      fitted to it leaves a quarter of the gap. The measured curve itself, with a single angle that a small bulb
      lifted taken out and the rest smoothed, leaves about a fifth of a percent at (−1, 0.1), where the gap was
      9 percent.
    - Reasoned, not proved: this is a mend beside the rule, as the one for the colours is. The rule still gives
      a point behind the change the mirror image of its neighbour's answer; the fit sees to it that the two
      skins stand at one distance.
    - Looked at, in plain clay and in the default colours: c from (−1, 0.03) up to (−1, 0.2), a rabbit at
      (−0.16, 0.7344), the rabbit's bulb from its middle to where it joins the heart, the rabbit, the Kokopelli,
      the basilica, the presets. The measured curve moves evenly as c slides; only at the very rim of a bulb
      does it move in larger steps. A new c takes about a twentieth of a second. Entry and custom rule draw
      one picture on seven Julia sets, the Learn moves end where the rule ends, and no picture of another entry
      changed.
    - More iterations, looked at: at these views the picture stops changing at about 40. Drawn at 120 and at 240
      the five sets with a cycle are the pictures of 60.
    - Sets with one body, looked at: the entry draws them as the entry above does, dot for dot, since nothing
      hangs to be folded. What shows there belongs to that entry's line: the Cauliflower and (0.2, 0.3) are
      lumpy blocks, the Siegel disc is a flat star, (0, 0.61) has swirled ridges, (0.285, 0.01) open cups.
    - The Mandelbrot picture, drawn with scripts and not found. As it is, this entry and the two above it show
      a tall broken drum. Each point started at its own height in its own Julia solid with its c kept flat, the
      height scaled from the first steps of the orbit of 0 and rounded off only where a cycle holds, and one
      rule for the line all over the heart: the heart is one smooth dome and the outline from above is the
      Mandelbrot outline, with a bud on the round bulb. Still wrong in that: a straight crease along the
      x-axis, a loose flap by the heart's edge, arches and teeth along its rim, and fins on the round bulb.
      Each fin stands over a small bulb on the round bulb's rim, where the rule takes that small bulb's own
      cycle and its line stands nearly square to its neighbours'. The tear at the cusp end was the hollow cups
      of the Julia sets past the cusp.
    - The Kokopelli's slivers, looked into. Nothing solid stands where they are drawn: along the line of sight
      through one, every point leaves within 18 steps. The picture gives a thin body to any place where points
      leave slowly, which is how it shows a hair at all, and a sliver is such a place with no hair in it. The
      entry above draws the same slivers, wider. Followed step by step, a sliver's points come back to the top
      of the middle body just behind the change of sign, where they are not folded, next to points just in front
      of it, which are: with its own sign a point's copy landed beyond the far pinch point, with the other sign
      it did not. On a set that is not its own mirror image the two rays are not mirror images of each other,
      so the fold was decided differently on the two sides of the change.
    - Mended: a point is folded only if its copy and the mirror image of that copy, in the line the squaring
      lands on, both lie beyond the far pinch point. The two sides of the change are then folded alike. The
      slivers are gone in six views of the Kokopelli and the arm on top is whole; the rabbit, the lopsided
      sets and the presets change in fewer than one dot in two hundred. Drawn and dropped: no fold for a point
      whose copy lands further out than the flat set reaches (the slivers stay); folded if either of the two
      lies beyond (loose flakes all round the body); decided by the copy in front alone (as before).
    - Still wrong: a set close to the rim of its bulb, as at (−1, 0.2), keeps a few faint marks, and the
      Kokopelli with its c moved to the rim of its small heart shows a small plate beside the top. A c with a
      height of its own is not provided for. Sets with one body, and the Mandelbrot picture, are drawn as the
      entry above draws them.
    - Asked for next: "again solve everything before presenting it to me". On rounding: "make sure you don't
      worry too much when floating point precision at deep zooms becomes a problem (unless the math you're doing
      makes it so that those errors cause issues at zoom levels when they shouldn't matter)". Asked later whether
      to wait for all of it or to see each piece as it passes: "Show pieces as ready".
    - A c with a height of its own, measured. The height was added at every step. A point near the top of a
      body is laid down by one step far from where it stood, so with the height added it landed above the pinch
      point it should land on: the bulb on top turned into a lens, lifted off its body and, on the basilica at a
      height of 0.05, broke into loose bulbs.
    - Mended: an orbit takes less and less of the height. The share it still takes is 1 where the orbit begins,
      and at every step it is multiplied by (x² + y²)/|v|² of the point the step starts from: 1 for a point of
      the flat plane, nothing for a point straight above or below 0. The step adds the flat part of c in full
      and its height times the share. What lies beside the flat plane sinks with the height at every step; what
      stands upright goes on as it would with a flat c, so the top of a body and what stands on it are those of
      the flat picture. It is the same for every Julia picture, folded or not. A flat c is drawn by a shader
      text that holds none of it, dot for dot as before.
    - Drawn first and dropped. The share only up to a height that the middle body bears, searched for the set:
      the searched height moves in jumps, and the picture flipped between neighbouring c. The share only for a
      set whose rays are found: the bulb on top jumped off its body where a bulb joins the heart, because a set
      with one body has a top that a height lifts off too.
    - Found on the way: close to where a bulb joins the body it hangs on, the rays were missed at single values
      of c, and the picture there was that of the entry above. They are now found for every set that has its
      cycle of 2 to 6 bodies and its side pinch points, and a flat c there is drawn as its neighbours are.
    - Looked at: the 18 presets with a flat c, dot for dot as before; the eight presets with a height, whole and
      from the side (the Cracked Basilica's bulb on top stands on its body, the Thorn crystal is whole, Flint,
      Plated egg and Plated ball are smoother, the Cracked gourd shows two thin slits near its top); the
      basilica at heights 0.01, 0.026 and 0.05, the rabbit at 0.01 and 0.026, (−1, 0.2) at 0.02, a set of four
      bodies and a set of one body with a height; c slid with a height across the place where the round bulb
      joins the heart, where the picture changes evenly. Entry and custom rule draw one picture, and the Learn
      tab's last move says the share.
    - Still wrong: with a height that is large for the size of its bodies the rim of a body sinks far below its
      top, and the body becomes a bell and then a ball standing on a plate (the basilica from about 0.15, the
      rabbit from about 0.07, the Kokopelli from about 0.006). The Kokopelli with a height and its c at the rim
      of its small heart tears into slabs. The Mandelbrot picture takes the whole height at every step.
    - The marks on a set that is not its own mirror image, measured further. The nested rings: the picture
      stops a little outside the skin, on a layer that leaves after about 15 steps, and the fit is measured on
      the skin, so that layer still steps where a later return of an orbit crosses the change of sign. The
      bright crescent: a copy of the bulb on top, carried back two returns to the side of the middle body, where
      one step squashes fifty-fold along the line and a small round bulb comes back as a thin plate. Drawn and
      dropped: the two skins made to meet in slope as well as in place (smooth where a set is mildly lopsided,
      crumpled where it is strongly so); the fit measured at every distance from the middle (most rings go, two
      or three faint arcs stay, a band of colour doubles and the Kokopelli's ball turns grainy); a point folded
      by where its front answer lands alone (the foot of the bulb on top is whole, the crescent stays, the
      Kokopelli has more loose specks). A set just past the rim of its bulb can be held by the bulb's rays, and
      from (−1, 0.2425) to (−1, 0.28) it is then one lopsided basilica where the entry shows a twig and a torn
      shell; held back, because those are the most lopsided sets and show the marks above most strongly.
    - The crescent and the plates, followed to their source and checked a second time with other scripts. The
      crescent is a loose piece of the solid, there with the fold off and with the fit off. Seen from c, the
      points of the plane across the line land on a sheet shaped like a T: a stem straight up from the way to
      the far pinch point and two arms going off sideways about 42 degrees up. One small bulb of the next body
      stands at the joint of the T. On the basilica it stands in the notch between the arms; as c moves sideways
      in its bulb the small bulb walks sideways, an arm runs through it, and the part cut off comes back as a
      thin plate on the side of the middle body, 58 degrees down from the top. Most of the other plates are the
      same small bulb again, reached from the point opposite through the middle, and each of those begins on the
      change of sign with a cut edge.
    - Where it shows. The basilica, the Douady rabbit and the Kokopelli are clean because their c is the middle
      of its bulb. In the rabbit's bulb a small crescent is drawn with c only 0.02 to the side of the rabbit's
      own c, and crescent, rings and a standing plate with c far to the side. No single number of the set was
      found that tells a clean set from a marked one in every bulb.
    - Drawn by a text swap and dropped: the fold made along the middle body's own middle curve (the curve the
      flat squaring carries onto the next body's middle path) in place of the straight line across. That curve
      stands within 6 degrees of the straight line and carries the sheet away from the small bulb, not towards
      it: the crescent stays, and rings appear round the foot of the bulb on top on sets that were clean.
    - Reasoned, not proved: a fold needs a mirror. A body of the flat set has a mirror line of its own only when
      c lies on the middle line of its bulb; anywhere else the fold and the change of sign cut some small bulb
      to one side of its middle, and the cut shows.
    - The share of the height, looked at once more with other scripts. Mended: with “Distance estimate” at
      “Rough”, a picture changed all at once when a height was first given, because a height moved that
      setting to “One neighbour”; the setting now stays as it is set, and the picture changes evenly from the flat
      one. Still wrong, beside the list above: the Kokopelli with a height breaks at once where
      its c nears the rim of its small heart; a slit or a hole in the flat picture of a set with one body stays
      open when a height is given; thin sets with a height show loose slivers from the side, and some caps
      stand a little clear of their stalks.
    - Drawn by text swaps and dropped: the line rotated. With one angle for the whole picture, and with an angle
      that grows as a point rises, no rotation takes the crescent away and leaves the bulb on top on its body.
      Measured: the small bulb at the joint of the T is the bulb on top's own copy from three steps earlier,
      five in the rabbit. The bulb on top stands over the middle point 0, and its earlier copies stand over the
      points that land on 0. The T is laid down round c, which is where 0 lands. On a set whose c is the middle
      of its bulb those are the same places. Anywhere else they part, by about a quarter of how far to the side
      0 comes back after one round, and no line through 0 brings them together. At the middle of a bulb of four
      or five bodies the small bulb already touches an arm.
    - "Another place to investigate, if you haven't already: the julia at 1.40,0 vs. 1.41,0. Seems like a flaw
      in the algorithm still, or floating point errors are manifesting somehow, or both". Found: between
      (−1.403, 0) and (−1.404, 0) a row of small stars turns all at once into a row of flat plates. It is not
      rounding and it is not the squaring. The entry read how much of the across-part's extra term to keep
      from the skin of a body round the middle, which it looked for in steps of a fixed size, and it kept none
      of the term when it found no body. Near the end of the doubling of cycles the middle body gets thinner
      than that step. A set on the x-axis is its own mirror image in its line, so nothing jumps where the sign
      changes and the whole term belongs to it: with the term kept, the stars run on evenly to (−1.43, 0).
    - Measured after that, with nothing built. On the x-axis from (−1.404, 0) to (−2, 0) the entry flips
      between stars and plates 27 times: stars wherever a cycle's side pinch points are found, plates between.
      For a set with no body the share of the term that is kept is a switch: plates up to 0.2, stars from 0.5,
      whatever the c. Read from the gap between the two answers on an outline a little outside the set, which
      every set has, it is all of the term on the x-axis and almost none 0.002 beside it, so the flip only
      moves from along the axis to beside it. With the whole term at every c the sets beside the axis are stars
      and change evenly, the upright arm of each star fraying as c leaves the axis, and the lopsided sets with
      no body tear.
    - Drawn by text swaps and dropped: the whole term at every set, with the gap between the two answers closed
      by the fit, read for a set with no found cycle on an outline of the escape potential a little outside
      the set. On the x-axis the fit measures nothing and a star stands at every c from (−1.36, 0) to (−2, 0).
      (−0.8, 0.156) and (−0.7269, 0.1889) get whole buds on top where the entry shows a ribbed shell. A set
      with no body stays as the whole term alone draws it: the curve the fit asks for is 0.7 to 4 where the
      fit holds 0.6, it differs two- to five-fold between levels that one picture draws together, and the move
      roughens a thin set at every return. The size of the gap where an orbit first meets the change of sign
      does not tell which sets the whole term leaves whole: 1.7 percent at (0.3165, 0.1498), ridged all over,
      and 5.7 percent at (−1.41, 0.005), whole.
    - The whole term at every set and nothing else, drawn at 174 values of c beside the entry: whole on the
      x-axis and within about 0.005 of it, and inside the heart away from its edge; a thin crack with whole
      buds just outside a bulb's rim; ridged from 0.05 to 0.1 inside the heart's edge outwards wherever c is
      off the x-axis.
    - What those ridges are, measured by drawing each view again with the sign held at +1 on one step of every
      orbit, or on every step (the second is not a rule: its flat picture is wrong). At (0.3165, 0.1498) the
      loose pieces, the pale oval patches and the grey hollows are jumps: they go when the sign is held on the
      fourth step alone, and of 22 ridges that a held sign takes away, 21 are made at an orbit's second step
      or later, where the two answers stand 3 to 4 percent apart against 1.1 percent at the first step. On the
      Siegel disc the wrinkles are not jumps: holding the sign on any one step from the third to the
      twenty-second takes away 0 to 3 percent of them, and with the sign held on every step the bodies are as
      wrinkled, so the extra term draws them. At (−0.835, −0.2321) both: the ring at the foot of the bud on the
      middle body goes with the third step held, the ribs along the two side bodies stay with every step held.
      So closing the gap at an orbit's first meeting with the change of sign, which the fit and the choice of
      line both do, cannot take the jumps away: they are made at later returns.
    - The hope, said again: "Again I hope the resulting formula is an elegant one, not a patchwork one". And of
      a report that spoke of the kept share, its 27 flips and the 0.002 beside the axis: "I don't understand
      what these terms are, they seem like arbitrary patchwork rather than clear solution. 27 times? .002?"
      The kept share was a number read from the set and set beside the formula; the flips and the 0.002 were
      what that number did to the pictures. Asked whether it should go, so that the entry draws its formula as
      written at every set: "Yes, take it out".
    - Taken out of the entry, with nothing put in its place: the across-part is 2y·s·√(x² + h²·S(t)) at every
      set. On the x-axis a row of stars stands at every c from (−1.36, 0) to (−2, 0), and pictures 0.001 apart
      differ in 0.13 to 0.16 percent of their dots at every stop from (−1.39, 0) to (−1.42, 0), where three
      stops had 2.7 percent. (−0.8, 0.156) and (−0.7269, 0.1889) are round bulbs with whole buds on top and thin
      cracks, where they were ribbed shells. Every set with a found cycle of bodies is as it was, dot for dot.
      The price, on sets with no cycle of bodies off the x-axis: ridges on the Siegel disc and (−0.4, 0.6),
      a hollow shell with holes at (0.285, 0.01), loose plates above and below (−0.70176, −0.3842), stacked
      lumps and a ringed tower at (−0.835, −0.2321), loose flakes beside the Thorn crystal, a step across the
      Cracked gourd, tall torn lumps for the Pitted gourd, and specks above and below the Dendrite seen from
      the side. The entry *line along the long way* keeps its share, and with it the older pictures.
    - Left as c slides, with the share gone. From (−1.39, 0.010) to (−1.39, 0.011) a row of stars turns into a
      low band, and back to stars at (−1.39, 0.014): the set's line stands at 172 degrees, then at 148, 142
      and 143, then at 174. With the line held at 172.5 degrees the three stops between are stars like their
      neighbours, so what jumps there is the line. Past the cusp along y = 0.01 the picture changes two to
      three times as much from stop to stop as it did, from (0.30, 0.01) to (0.36, 0.01): a hollow shell over
      the ring comes apart into round lumps above and below it.
    - The entry is now one formula with three things read beside it from the set on show: its line, the two
      rays that bound the fold, and the fit.
    - Asked next: "make sure there is no patchwork or conditionals left in the current approach at all". Counted
      in the entry beside its formula: the line found by a search, the sign counted from a little behind the
      plane, the fold for the bulb on top with its two rays, the fit, the share of the height of c, a second
      point for the colours, and differences between the Julia and the Mandelbrot picture.
  - As an entry: *Two points side by side, the formula alone*. All of that taken out: the formula above with the
    sign of x for s, the length |v|², and c added in full. The entry before stays in the list as it was, with
    its pictures.
    - The one thing left to choose is the line, and with no search it has to be worked out from c. Three lines
      drawn with a script:
      - Half the angle of c plus 90 degrees, so that the line's square points straight away from c. Chosen. On
        the x-axis from (−2, 0) to (0.3, 0) every picture is the picture of the entry before, to 0.1 percent of
        its dots, and no picture jumps as c slides. It is a mirror line of the set whenever the set has one.
      - The line from 0 to the pinch point. Its rabbit is the cleanest of the three, but the cauliflower becomes
        a plain egg, the Kokopelli loses its arm, and right of (0.25, 0) the picture flips to its mirror image
        as c crosses the x-axis.
      - The long way of the set. It has to be measured from the set, and beside c = 0 it hops.
    - What it draws. For a c on the x-axis: no step, and whole solids from (−2, 0) to (0.25, 0), the basilica,
      San Marco, the airplane and the row of stars among them. Away from the x-axis: steps, none to be seen
      right beside the axis and more the further off c is. The rabbit's bud on top is torn in two, one half
      with a flat cut face. The Kokopelli's upright arm is a chain of small pieces. The ball at (0, 0.1) has
      thin dark lines across it. With a height in c the bulb on top stands clear of its body, as in the
      Cracked Basilica, and the smooth presets with a height carry plates and shelves. Right beside c = 0 the
      colours on the ball change with every small move of c: the line follows the angle of c, and c = 0 has
      none. The clay ball there does not change.
    - Why, reasoned and not proved: across the upright plane across the line the place a point lands on jumps to
      its mirror image in the line through 0 and c. Nothing shows of that only in a solid that is its own mirror
      image there, which asks for c on the x-axis. Everything taken out was there to hide that jump or to move
      it.
    - Left in the entry beside the lines of the formula: the sign of x, which is part of it. Three places where a
      number would be divided by nothing: a point on the line, the point 0, and c = 0, where the angle is taken
      as 0. In the drawing only: the neighbour that is stepped to read a slope takes the sign and the line of
      the point itself, which takes away thin dotted rings and does not change which points belong to the
      solid. At any other power the rule is *Sphere inversions, one plane*, as in every entry of this family.
    - In the Mandelbrot picture each point is its own c and has its own line. The solid is one piece with the
      flat Mandelbrot set as its outline. On the upright axis c has no angle: a low hooked tip stands there,
      and a sharp edge runs from it towards +x.
  - Asked next, of a fresh look: "understand the essence of what's happening in the formula, and replace the
    whatevers with equivalent things that don't have the same problem, even changing the entire formula
    altogether if need be - so long as the final approach is not patchwork. It should be smooth, continuous,
    etc."
    - What one step does, drawn. On the flat plane: the angle is doubled, the length squared, c added. A point
      straight above the middle is laid down flat, and the top of the middle body shows whatever the flat picture
      has at the place it lands on. The flat rule sends the middle body's two side pinch points to one place:
      the far tip of the body that holds c, where a bulb hangs. The top has to land on that same place for the
      bulb to stand on top. The formula alone lays it straight behind c as seen from the middle. That is the
      far tip only for a c on the x-axis: on the rabbit the far tip lies 37 degrees to the side.
    - Two things were wrong on the rabbit, mended one at a time with a script. Where the top is laid down: the
      main one, and one direction changed (140 degrees to 121) brings the two halves of the bulb together. And
      how the back half is laid down: rotated half round, where a whole bulb needs the mirror image. The
      rabbit's far tip carries a big ear and a small ear, so a big half ear met a small half ear.
  - As an entry: *Two points side by side, the top laid on the far tip*. The formula alone with two lines
    changed.
    - The direction "along". Near the middle the flat rule taken n times is z → zₙ + D·z², with zₙ where the
      middle point 0 has come to and D = 2z₁ · 2z₂ · … · 2zₙ₋₁. When 0 comes back to the middle, the middle body
      is squared onto itself, rotated by the angle of D, and one direction comes back as it was: D mirrored in
      the x-axis. The side pinch points lie square to it. For a c off the middle of its bulb the round trips up
      to 40 steps are added as squared directions, each counted by 2⁻ⁿ·|D|²·(|D|² − 1)²·(1 − |zₙ·D|²)², and so are
      the two fixed points, each by one over its squared distance from 0. Rabbit 121 degrees, Kokopelli 153, a
      c on the x-axis 180 or 0. Inside the heart, the rabbit's bulb and the round bulb it moves by at most 0.03
      degrees for 0.0005 of c. It hops only past the rim of a bulb other than the heart's own bulbs, where the
      set changes kind.
    - The sign. s is −1 only from 30 degrees behind straight up, round the line of "along": x < −|h|·√S(t)/√3.
      22.5, 30 and 45 degrees draw the same rabbit. 30 is the one upright direction that a step leaves where it
      is.
    - Asked of the trial: "yes build it - but consider other ways of "laying down flat" the point, so that you
      don't have this "laying down in the wrong place" issue". The place is not free: it is where the two side
      pinch points go. What a rule can choose is how it finds that place without looking at the picture. Four
      ways drawn with a script, each with the sign 30 degrees behind the top. Straight behind c as seen from the
      middle: the rabbit's bulb stands off to one side of the top. Straight behind c as seen from the point
      where the bodies pinch together: a whole rabbit, but the Kokopelli, whose bodies do not meet at that
      point, is covered in loose arms. Laid down the opposite way, towards that point: one lump. By the round
      trip of the middle point: both whole. Built.
    - Asked: "in the customize tab, I don't see a "laying down the point" step - whatever logical steps should
      be combined as a single step so I can see that movement of the point". The custom approach has the step
      *Square about a direction: a point straight up is laid down flat*: the whole squaring as one move, with
      "along" and the angle behind the top as its settings. On its way a point goes round the middle to where
      the step puts it, so a point straight up swings down onto the flat plane. The rules of this entry and of
      the formula alone are that step between the direction and "Add c". `roundtrip( )` gives the direction.
    - What it draws. In plain clay the basilica, San Marco, the rabbit and the Kokopelli as *the bulb on top
      alone* has them, and every flat preset with bodies. Nothing jumps along three ways of c: from the heart
      into the rabbit's bulb, (−0.125, 0.58) to (−0.125, 0.79); past San Marco, (−0.6, 0.02) to (−0.95, 0.02);
      the basilica off the x-axis, (−1, 0) to (−1, 0.21).
    - Still wrong. The one sudden change, 30 degrees behind the top: a thin line across the middle body that
      grows into plates as c leaves the middle of its bulb, as at (−1, 0.15), (−0.8, 0.156) and
      (−0.7269, 0.1889); slits on a set of one body off the x-axis and on dust; the colours break along the
      same line on the rabbit and the Kokopelli. A c with a height is not provided for: the bulb on top stands
      clear of its body, as in the Cracked Basilica. The cauliflower is a smooth tall egg.
      In the Mandelbrot picture each point is its own c with its own direction: a low dome on the flat set with
      thin walls standing on it, not right.
    - Drawn with a script and dropped: three rules with no sudden change. The across-part scaled through
      nothing 30 degrees behind the top, and the landing place rotated about the way to the far tip over 10, 40
      and 90 degrees. Each gives the rabbit a whole bulb on top and each marks every body, the basilica's too,
      with drapery, soft ridges or scratch lines, wider the more gradual the change.
    - Reasoned, not proved: on the flat plane the back half of a body is laid down rotated half round, and at
      the top a whole bulb needs it mirrored, so a rule has to change from one to the other somewhere behind the
      top. Suddenly, and nothing shows only where the body of c is its own mirror image. Gradually, and whatever
      lies between a place and its mirror image is squeezed into a band on every body.
  - Said of that entry: "this algorithm seems to be ok for connected julias, but disconnected ones have...
    interesting behavior", with places where the picture changes suddenly as c slides: 0.5 to 0.51; 0.78i to 0.79i;
    −1 + 0.25i to −1 + 0.28i, "completely different and weird", and normal again at −1 + 0.29i; the Mandelbrot
    picture's "bubbly spires at the edges". Given "not ... as the specific things to fix, but as examples of a more
    fundamental problem in how you're doing this".
    - Measured. Each of them is a sudden change of the direction "along". From 0.5 to 0.51 it goes from 0 degrees to
      270, where the two fixed points count the same. It stands at 188 degrees at −1 + 0.2i, at 104 at −1 + 0.27i
      and at 192 at −1 + 0.29i: in between lies a bulb that sprouts from the basilica's bulb. Drawn for every c,
      "along" changes gently inside the heart and inside each big bulb, and has a hard edge round every bulb that
      sprouts from another bulb. A direction worked out from the bodies of a set is a formula for where to fold.
    - Asked of 0.5 against 0.51: "cool isn't the right metric - it's what is more correct". Neither is a body. The
      egg at 0.5 is a skin with nothing inside: no point of a ball round the middle stays after 60 steps, the 2D
      view shows a thin line, and the picture is the same at 8, 20 and 200 iterations. A point of the skin goes
      round a loop of four places that lie on both sides of the slanted plane 30 degrees behind the top. At 0.51
      there are crumbs, as the flat set there is dust.
    - Asked: "maybe try two different approaches, one for standardizing it for each, so we can compare", and of a
      third way that was drawn: "add the third way, but make sure everything is in both the normal view and the
      custom view". Three entries square as this one does, each with a direction "along" that is not read from the
      bodies: *the top laid away from the nearer fixed point*, *the top laid away from the middle* and *the top
      laid to the left of c*. Each is a rule of the custom approach as well, `nearfixed( )` gives the first one's
      direction, and the menu of the step's "along" offers all three.
    - Drawn with a script and dropped: a rule that works nothing out from c and has no sudden change anywhere, the
      *Even pillow* with its angle round doubled and its other grid number tripled. On a pillow grid only an odd
      factor lays the sewing line back onto itself, so the second number cannot be doubled. Spikes and shreds, and
      no bodies.
    - Reasoned, not proved: a rule that does not look at c lays the point straight above the middle in one place
      for every c, and then adds c. The basilica needs that place straight to the left of c, the rabbit up and to
      the right of it. So a bulb straight on top of the middle body of every set needs a direction worked out from
      c, and a direction worked out from the bodies changes suddenly where bodies split or vanish.
  - Reasoned, not proved. In the picture four places on the middle body land on one place of the next body (the
    two side bulbs, the bulb on top and the one underneath), and two places everywhere else. A rule that gives
    each point one next point can do that only by folding, and then the bulb on top is two mirrored halves: a
    true copy only on a set that is its own mirror image. Made a whole true copy, it brings more big bodies.
  - Not found: a rule whose own change of sign is gradual and leaves no welt. The colours are mended beside the
    rule, not by it.
  - Drawn with a script and dropped. The join moved down towards the flat plane, so that the upper back of a
    body is the mirror image of its upper front: it tears the next body along the line. One law for up and
    across with no square root in it, 2y(h²|v| + xy²)/(y² + h²) and the same with y and h swapped: fans and
    shreds, on the basilica too. A true copy on top with a second pair of answers behind it, built so that no
    small circle of directions is squashed more than 1.8 to 1 and nothing is folded (measured): shreds on the
    basilica and on the rabbit. So four answers fail with the line taken from c as they did with the x-axis.
    A rule with no sign in it, in which a point and the point opposite it get the same answer: across
    2y(x + h³/(y² + h²)), up 2h(x + y³/(y² + h²)). Every solid is in one piece with no step, but
    every skin is ribbed in long soft ridges, on the basilica too, and the bulbs lean: it is the smooth law
    again.
    The formula alone with its jump moved from across to up, so that a point behind the plane lands on the
    mirror image, in the flat plane, of where the point in front of it lands: across 2xy, up
    2h·s·√(x² + y²·S(1 − t)). Every solid is its own mirror image in the flat plane, so no step shows at any
    c: the rabbit and the Kokopelli are whole. But the basilica's bulb on top is drawn out into a fan of
    curved ridges, San Marco's too, and the rabbit's bodies are smooth lumps with no bulbs on them.
  - The direction of the pair kept as a fourth number, and carried with the orbit. Then nothing has to be
    picked and nothing jumps. Drawn roughly, as heights seen from above, with the lengths as the flat rule
    gives them and with the length squared exactly: combs of thin ridges across the line, and no body is round.
    The rabbit cannot be told from the picture.
  - Not found: a whole bud, with no seam, on top of a body that is the same at both ends, for a set that is not
    its own mirror image. By the reasoning above it does not exist while the flat picture is kept and a point
    has one next point with two answers. What can still give way: the exact flat picture, as in "How many bulbs
    spring from a pinch point", where four bulbs stand above and below the plane in mirrored pairs.
- **The upright wall laid over as a whole.** The clue above, drawn with a script: the fold of *two planes* with
  one mirror plane in place of two, so that the upper half of the upright wall goes to one side of the x-axis
  and the lower half to the other. The upright cut of the rabbit is then a whole rabbit, the same as the flat
  cut, and the solid is in one piece. But the upright rabbit stands on the x-axis and crosses the flat one
  there: its ears are not over the flat rabbit's ears, and the solid reads as a rough lump. Above and below
  differ. For the basilica it should give *two planes* again (reasoned, not drawn).
- **What stands in for the second plane on a set that is not its own mirror image.** For the basilica it is the
  upright plane through the x-axis. A rabbit cannot stand upright through the middle of a solid that is alike
  above and below. Not known: whether its copy should stand tilted, in mirrored pairs as in *Wind, then square*,
  whether the solid should give up being alike above and below, or whether a set like that has no second plane
  at all and its shapes have to come onto the bodies some other way.
- **The hidden axis, read another way.** It has been tried only through quaternions. Other ways of counting the
  hidden direction have not.

## Where things are

- `squaring-lab.html` is the lab. Every rule named above is an entry in its Approach list, with its own texts and,
  where it has any, its own dials. Some of the rules that failed are grouped there under "Tried, and failed". The
  best rule so far stands once more at the very top of the list, under "Best so far", as asked: "put a new section
  in the approaches menu at the very top that only pins the current/best approach so far".
- *Two points side by side, the line rotated by hand* is kept for its own sake, not as a candidate for the rule:
  "this is just a cool fractal how it is now (looking at the rabbit at 50 degrees), being able to change this
  starting direction". Only with its dial at 0 does every body have a bulb of its own.
- *Balls on balls* is under the Kleinian tab.
- The Learn tab plays one step of any rule, move by move, for a point or for a whole shape.
- The button "Custom approach" under the Approach list opens a rule that is put together on the page, step by
  step, from the same pieces the rules above are made of. It is the place to try a new idea before it is written
  as an entry.
- Each rule is one entry in `src/js/10-approaches.js`: its shader text, the same rule in JavaScript, and its
  texts. A new rule is a new entry, never a dial setting of an old one.
