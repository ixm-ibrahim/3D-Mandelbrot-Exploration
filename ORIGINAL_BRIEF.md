# The user's brief for this work

The user's first message of the thread that began on 27 December 2026, word for word. It says what they are after
and how they want the work approached. Read it before `PREVIOUS_ATTEMPTS.md`.

Read it with three things in mind:

- **It describes the tool as it stood on 27 December.** The attempts it comments on are still in the tool; many
  more stand beside them now. `PREVIOUS_ATTEMPTS.md` says what happened since.
- **Its interface requests were worked on in that thread.** Checked on 30 December: the formulas from bugman123 are
  in the list of existing formulas, Twisted stands above San Marco, and the Disconnected c lies outside the set.
  Look at the tool before redoing any of the others.
- **Its mindset and its comments on Inflated on two pages still stand.** The thread ended on that entry's
  symmetrical version, which stands in the tool as step 1 to step 8. A later thread added step 9 and, with the
  user's yes, moved steps 5 to 8 to the discarded attempts. On 31 December it added steps 10, 11, 12, 13, 14, 15, 16
  and 17, and on 1 January steps 18, 19, 20 and 21. Later on 1 January it repaired a fault in how the tool's
  pictures come out on the user's graphics chip; no step was added for that. After that the user cut the tool's
  working list down to nine entries and named three problems to take on next. Step 22 was made for the third of
  them, and two changes to the interface were asked for and made. The user then said that step 22 mends the
  stretch they meant and asked for step 23; step 23 was made for the first problem. The user answered its report
  with "Ok keep going", and step 24 was made to take out the band that step 23 had put round the Mandelbrot heart.
  The user found step 24 better, with bulbs cut off or missing on the upright page and a number chosen by hand
  that did not sit right; steps 25 and 26 were made for that. The user found step 26 a really good attempt, with
  the bulbs on top right and the xz and yz bulbs of the Rabbit and Twisted still to mend; step 27 was made for
  that. The user answered its report with "Ok so it seems like you still have things to fix", and step 28 was
  made for the first of those things, the loose flecks round Twisted and period 4. The user found step 28 really
  good and named stretched and missing bulbs on the Rabbit; steps 29 and 30 were made for that. The user found
  step 30 wrong, with loose dust and doubled bulbs where the flat page meets the plane across the line, and the
  tool much slower; step 31 was made for that. The user answered its report by saying that the work had been veering
  off track, and had steps 23 to 25 and 28 to 31 moved to the discarded attempts; steps 22, 26 and 27 stay in the
  working list (the last eleven sections but one). A new session later on 2 January was asked to resolve step 22's
  stretched bulbs and step 27's doubled bulbs, dust and slowness together, and made step 32 under step 27 (the
  last section).

## The message

<!-- word for word from here to the next comment -->

I cleared the context for this session again, the previous ai didn't go anywhere with the direction it took. Some observations I have for you to start with:

* don't ever frame things as something is impossible or it can't be done, you have been proven wrong by your own hand several times - you need to frame it as it's possible and your approach is just wrong, and you need to fix at the appropriate level and have a understanding of why emergent behavior emerges the way it does, so you can be best equipped to fix it and change it in expected, predictable ways. Act as a mathematician who is about to and is really close to uncover a novel system of math (and this is, we're really close to uncvovering the elusive 3d mandelbrot).
* also add the hopfbrot, "Roundy", bristorbrot, and the "4D Mandelbrot Set Variation, david matkin" approach - each can be found at http://www.bugman123.com/Hypercomplex/ - to the "existing formulas" section"
   * on that note, the existing formulas and discarded sections should be collapsed by default, while the attempts should be expanded by default - all of them being turned into collapsible containers
* would be nice if, in the julia section, there was a button to swap the y and z coordinates, and if the "pick c on the mandelbrot" area had a button to swap which plane we're on too
* in the node view in the formula page, the encompassing nodes can't seem to be collapsed. this needs to be a feature per each node, not just at a certain level - ie. a nested set of containing nodes should each have their own capacity to collapse what it nests - and things should start collapsed by default
* it would also be nice if the "cut" section had buttons or checkmarks instead of a dropdown
* the "disconnected" julia option seems to be a connected julia, at least how it appears visually
* would also be nice if the "twisted" julia was put above the "san marco" julia
* whenever we do "hidden numbers", it seems to be skirting around some sort new number system, it would be awesome if the elegant solution we're looking for (a z=z^2+c formula, where the magic is in the z^z since we're hopefully correctly assuming that the +c is easy) utilizes that
* consider changing the representation of the formulas between rectangular and polar coordinates, or in other number systems to see if anything useful can be learned
* new approaches may have side effects or behaviors that come with the new approach, which is fine, so long as the initial problem is resolved
* learn from both preexisting formulas and the new ones that are generated, with the same approach of trying to understand the "why" of a feature and isolating it such that you can mix and match the best features from different approaches into the one we want
* comments for the current attempts:
   * Inflated
      * This seems to be the perfect solution for the inflated, both for the julia and the mandelbrot
      * If there is an issue shows up elsewhere that ends up being caused at the root at this level, then an alternative approach to the inflated will be needed
   * Inflated on two pages
      * This seems incredibly promising, since the mandelbrot looks closer to how we visualize it with 3d details and the julia too with bulbs on bulbs on the basilica, but with some problems:
      * The details don't seem to be symmetrical, which is odd, seems to be a bug to this approach (as in, fixing it will replace this approach with the better one), see the basilica
      * There are a lot of stretched bulbs and details, which seems like a result of the 3d rotation limitations creeping in here, wonder what would happen if the why/reason behind this was replaced with an equivalent math or number system that doesn't have this issue, so good is kept while resolving the problem
      * The basilica, because it's on the x-axis and symmetrical, seems to produce the close behavior to what we want, but this seems to go away with fractals as with the rabbit and twisted, which don't look as nice as what we would expect (see the version 1/2 fractals in the discarded attempts section for the vision I have, doesn't have to match exactly of course but just a proof of concept).
      * But interestingly, the equivalent vertical rabbit julia (where the y and z coordinates of the julia are swapped) looks way better than the normal rabbit julia (and it's amazing that the julia is rotated too, that is good behavior) - in fact, the top bulb seems to be the best one (seems to be related to the asymmetry issue), the closer it is to what we expect to occur everywhere, and within that bulb is another "best" bulb, and so on
      * Same difference shows up with kokopelli, seemingly any julia that is off the x-axis - but the twisted fractal doesn't seem to matter which julia you look at, it always looks not what we expect. I wonder if the other problems get resolved and we see the new twisted, the difference will become clear
   * Inflated with vertical bulbs
      * this looks clean, with clear vertical bulbs on both the julia and the mandelbrot
      * but it doesn't have the bulbs on bulbs or surface bulbs like the previous attempt, which is the only viable attempt so far that has them (I wonder if the effort to make vertical bulbs should just naturally lead to surface bulbs everywhere)
      * moreover, there are these weird extra spheres that show up that definitely shouldn't be there
   * Inflated with a quarter-turned copy
      * this resolves the vertical bulbs we expect to see, over the previous attempt
      * but it is clearly just the same julia just rotated, and not seamless at all
      * and there are extra bulbs at the bulb connection points, which is not what we expect (see the version 1/2 attempts)
      * moreover, the mandelbrot looks identical to the previous attempt, meaning that the link between the julia and mandelbrot is off here (or there - whichever it is, it should be that the only difference between the two is what the starting coordinates of z and c are)


This is a lot, I tried to include as much as I can and reflect how I think and expect you to think in how I explain, go for it

<!-- end of the message -->

## Comments of 30 December

The user's last message of that thread, word for word. They gave the same comments to the next thread, later on
30 December, and that thread acted on both. What it did stands under the message.

> ok for the ui, the formula dropdown isn't working as expected, it's like hiding and showing a part of the menu
> rather than showing a dropdown that is rendered above everything. second, the direction after step 4 or 5 seems
> to be off track, like the seams in the mandelbrot can be seen in  from iteration 3, which I imagine is a much
> easier thing to try to fix, especially since it may fix the other surface problems that we're having.

Notes on it, not the user's words:

- **"iteration 3" means 3 rounds of the formula,** not step 3 of the entry. The user, 30 December, word for word:
  "I meant 3 iterations of the formula, like the iteration slider in the ui". So the seams already show in the
  Mandelbrot picture with the tool's iteration slider set to 3.
- **The formula dropdown is the list of approaches** in `mandelbulb-raytracer.html`. An earlier comment by the
  user on the same list, 29 December, word for word: "for the approach picker, I've been meaning to say that I was
  expecting the 3 dropdowns to be within the old dropdown, so that they weren't just always out, if that makes
  sense".
- **Done about the list, 30 December:** a click on the formula's name lets the list down over the page, drawn above
  everything, with its three groups inside it (`toggleFormulaList()`). The user has not looked at it yet.
- **Done about the seams, 30 December:** every seam at 3 rounds was traced to one of the two places where the
  symmetrical entry's turn changes way; both were in before step 4. Step 9 in the tool keeps the turn one way and
  has a switch for each change. `PREVIOUS_ATTEMPTS.md` says what that showed and what it costs. The user, late
  on 30 December, word for word: "Ok, the new approach seems great. Now figure out why there aren't surface bulbs
  that we expect". What was found about that is in `PREVIOUS_ATTEMPTS.md` too.
- **The surface bulbs are fixed in part.** The user, 31 December, on the report of what was found, word for word:
  "Idk what you're saying - did you fix the issue in a new approach or no?" The answer was no. A step 10 was tried
  that day and not kept; `PREVIOUS_ATTEMPTS.md` says why. The user, on that report, word for word: "Ok I don't
  understand why you stopped then, or telling me all these things, just keep going". A second step 10 was then
  built and is in the tool: bulbs stand on the diagonals between the two pages as well, eight rows where step 9
  has four. The skin between the rows is still bare. The user has not looked at it yet. Which bulbs the user
  means by "surface bulbs that we expect" was asked once and not answered: it is read as the bare skin between the
  rows of bulbs on the Mandelbrot heart.

## Comments of 31 December

The user's message on step 10, word for word. Steps 11 and 12 were made for it. What was done stands under the
message.

> Whoa, the Julias look really really good now. Two key observations, solve them in order:
>
> 1. In the basilica, on the xz plane (and I mean this more on the "plane" of the main bulb's spine, which just
> happens to be the x-axis for the basilica) for the vertical bulbs between the 90 bulb and the root bulb
> connection, the one on the right (towards the x+ direction), the 45 bulb on the z+ direction (there has to be a
> better way to name/identify bulbs for better communication), this is the right one, relative to all the other 45
> bulbs (which will affect all bulbs on bulbs for every bulb, making them as expected). I hope this makes sense,
> maybe make an image with the bulb I'm talking about circled, with the other bulbs circled and identified for why
> they're not desired, so while you're thinking I can verify that you understood correctly). This will, as a
> side-effect, resolve the asymmetry too (and I'm kind of confused how there is any asymmetry with the basilica
> anyways, since it's symmetrical on the x-axis)
>
> 2. The Mandelbrot looks great too, but there's no detail/bulbs between the vertical bulbs on the 3d main
> cardioid, but that's from my expectation that the surface is covered with bulbs, just as the Julias are. Idk if
> this is good to have or what, but this is why I want you to fix the previous problem first before doing this,
> since perhaps fixing that will help this somehow.

And a little later, word for word: "btw I didn't look too hard at the other vertical 45 bulbs, so you may find that
some or all of them match the bulb I'm talking about".

Notes on it, not the user's words:

- **The picture the user asked for** is `docs/img/basilica-45-bulbs.png`: step 10's Basilica from the side and
  from above with the eight bulbs circled and named. It was sent to the user. Their answer (next section) takes
  the names and does not correct the circled bulb, xz 45.
- **The names.** A bulb is named by its page (xz upright, xy flat) and its angle round the body from the +x end:
  90 is the bulb on top. Use these names with the user.
- **Which bulbs match theirs.** xz 315 does, and on the flat page xy 135 and xy 225. The other four do not.
- **Done about the first, 31 December:** step 11 in the tool. Every one of the eight is a ball and the Basilica is
  the same left and right. It costs faint seams in the Mandelbrot picture from 4 rounds on, which step 10 does not
  have. Why the Basilica was lopsided although its c lies on the x axis: the turn of steps 9 and 10 goes one way
  everywhere, and that way is right on one side of 0 only. `PREVIOUS_ATTEMPTS.md` has it.
- **Done about the second, 31 December:** fixing the first did not help it. Step 12 in the tool gives the
  Mandelbrot heart more rows where the bulbs are smaller; the skin beside the bulbs of period 3 is still bare, and
  the rows are still rows. The user's answer to steps 11 and 12 is the next section.

## Comments of 31 December, on steps 11 and 12

The user's message on steps 11 and 12, word for word. Step 13 was made for it. What was done stands under the
message.

> OK let's use those names, maybe make a file somewhere or something to save it in memory. As for the Julia fix,
> is more symmetrical yes but it broke something that was working amazingly before - look at the xz 90 bulb on the
> rabbit for step 10, vs step 12. The step 10 one is correct, the step 12 one is doubled and mirrored, which seems
> wrong. This is the same for the twisted too. Moreover, I see you keep referencing the balls on balls Klein
> visual, this is good but I'm wondering if you're trying to mimic it too hard with regards to the surface bulbs,
> perhaps there is supposed to be one at the yz 45 area rather than how you have it where there's one on either
> side, idk I'm not saying that one is correct over the other but just exposing that the balls on balls is just a
> proof of concept. Finally, alongside those, keep working on a seamless approach, since the requirement wasn't
> only at iteration 3 but for the rest of the iterations too. The hopeful idea here is that this will expose the
> novel number system we've been reverse engineering, in which we can represent this in a more elegant way

Notes on it, not the user's words:

- **The names are saved** in `docs/bulb-names.md`, which `CLAUDE.md` loads at the start of every session.
- **Step 10's top bulb is the measure.** The bulb on top of the Rabbit's middle body (xz 90) is right in step 10
  and wrong in steps 11 and 12. Why it doubled: those steps turn one way in front of 0 and the other way behind
  it, and the top bulb stands where the way changes.
- **Seamless means at every number of rounds.** A rule that is smooth at 3 rounds and seamed at 4, as step 11 is,
  does not meet it.
- **The balls on balls of the drawings are a proof of concept.** The user leaves open whether one bulb belongs at
  yz 45 or one on either side of it. Do not copy the drawings.
- **Done about the top bulb and the seams, 31 December:** step 13 in the tool, under step 12, built on step 10. It
  has no turn and no tear. The Rabbit's xz 90 bulb is one bulb again, all eight bulbs at 45 on the Basilica are
  balls, and the Mandelbrot picture shows no seam at 3 to 12 rounds. `docs/img/step13-top-bulb.jpg` shows it.
- **What step 13 costs:** most of the small bulbs on the skin of a Julia body, which step 10 has. The Basilica is
  nearly, not exactly, the same left and right. Twisted's middle body is curled. `PREVIOUS_ATTEMPTS.md` has the
  rest.
- **Not done:** a bulb at yz 45. Step 13 has none there and none on either side. The user has not looked at step
  13 yet.

## Comments of 31 December, on step 13

The user's message on step 13, word for word. Step 14 and a repair of the way a ray is walked were made for it.
What was done stands under the message.

> ok I see what you're doing, and it solved one problem and introduced another (alongside what you previously
> observed). now, there is this strange assymetry of surface bulbs (see the basilica, where I expect both sides of
> the y-axis to be symmetrical), and the vertical bulbs' bulbs-on-bulbs aren't complete (like compare step 10 to
> step 13 on the basilica's xz 90 bulb). And of course, the potential yz issue and lack of overall surface bulbs on
> the julias (and mandelbrot) now. Moreover, idk how I didn't notice before, but there is this weird rendering bug
> where parts of the fractal further away from the camera clip out, while parts closer to the camera stay, very
> weird.
>
> Also, just to verify - the julia and mandelbrots still use the same formula, just with differing starting c and
> z, right? Also, out of curiosity, is there a way to incorporate an n real power and using conjugates and burning
> ships with these formulas? I'm hesitant to ask because I don't want to mess up our progress just yet, these seem
> like the very end kind of things to ask, but I'm just curious

Notes on it, not the user's words:

- **Done about the Basilica, 31 December:** step 14 in the tool, under step 13. For a c on the x axis (Basilica,
  San Marco) the solid is exactly the same left and right; the bulb on top (xz 90) carries bulbs all round it;
  small bulbs stand on the skin between the pages; and one bulb stands at yz 45, as large as the bulbs on the
  pages. `docs/img/step14-basilica.jpg` shows steps 10, 13 and 14.
- **Why the Basilica was lopsided:** the flat square sends a point and the point opposite it to one place. Steps
  9, 10 and 13 do not. Step 14 does.
- **What step 14 costs:** its new square scrambles a solid whose c lies off the x axis (the Rabbit is swirled all
  over). So step 14 is step 10 for a c more than 10 degrees off the x axis and a mix of the two between 3 and 10
  degrees. The Rabbit and Twisted are step 10's pictures: nothing is new there. One square for every c is not
  found. `PREVIOUS_ATTEMPTS.md` says why the new square fails off the x axis.
- **The Mandelbrot picture:** step 10's heart and rows, no seam at 3, 4 and 6 rounds. The skin between the rows is
  as bare as before. Not done.
- **yz 45:** step 14 has one bulb there, not one on either side. The user left open which is right.
- **The rendering bug is repaired, for every approach.** A ray that ran out of steps was drawn as nothing. Behind a
  near part of the solid the steps are short, so the far parts dropped out, most of all while a view is moved,
  when the tool allows about half the steps. Such a ray now walks on with longer steps.
- **The same formula for both pictures: yes.** In steps 1 to 14 the program is one program; the two pictures differ
  only in the start (Julia: z is the place and c the picked c; Mandelbrot: z is 0 and c the place). What is not as
  the brief wants it: the square reads c (its line, its tilt, and in step 14 how far c is off the x axis).
- **Power n, conjugate, burning ship:** answered on paper, not built, as the user asked. The conjugate is a change
  of sign of the part across the line after the square; the burning ship takes the sizes of the parts before the
  square; a power n multiplies the angle from the line by n and takes n·r to the power n − 1 where the square
  takes 2·r. None was tried.
- The user looked at the report on step 14 and answered (next section).

## Comments of 31 December, on step 14

The user's message on the report of step 14, word for word. Step 15 was made for it. What was done stands under
the message.

> Er this doesn't sound like an elegant solution, if I'm understanding correctly

Notes on it, not the user's words:

- **What the user objects to:** step 14 is two squares joined by a reading of c (one for a c near the x axis,
  step 10's elsewhere). The brief asks for one square with a plain + c.
- **Done about it, 31 December:** step 15 in the tool, under step 14. One square for every c, with nothing
  switched by c: a point and the point opposite it go to one place. `docs/img/step15-one-square.jpg` shows steps
  10, 14 and 15.
- **What step 15 draws:** every solid clean and the same after a half turn; the Basilica and San Marco exactly
  the same left and right; the Rabbit, Twisted and period 4 separate round bodies without step 10's streaks; the
  Mandelbrot solid with step 10's heart and eight rows and no loose dust at the heart's front, no seam at 3, 4
  and 6 rounds.
- **What step 15 costs:** the bulbs between the pages and the bulb at yz 45 that step 14 has on the Basilica (they
  are behind a switch that swirls every solid off the x axis), and step 10's bulb on top of the Rabbit's middle
  body (xz 90): step 15 has a small forked nub there. Its skin is barer than step 10's.
- **Still not as the brief wants it:** the square is done in a frame read from c (c's own line and plane). With
  nothing read from c the Rabbit is a lump. `PREVIOUS_ATTEMPTS.md` has it.
- **A choice put to the user:** with one square, a solid that is the same after a half turn for every c goes with
  a top bulb that is its own image after a half turn; step 10's top bulb goes with a Basilica that is not the
  same left and right. Which the user wants was asked in the report on step 15. Their answer is the next section.

## Comments of 31 December, on step 15

The user's message on the report of step 15, word for word. Step 16 was made for it. What was done stands under
the message.

> No that's not it

Notes on it, not the user's words:

- **What it answers.** The report asked whether a bulb on top of the Rabbit that is its own image after a half
  turn (a centre bulb with a matching smaller one on each side) would do. It is read as: no, step 10's bulb with
  one smaller bulb beside it is the requirement, and step 15 is not the answer. The user did not say more.
- **Done about it, 31 December:** step 16 in the tool, under step 15. One square for every c, a point and its
  opposite to one place, and step 10's bulb on top of the Rabbit and of Twisted. `docs/img/step16-top-bulb.jpg`
  shows steps 10, 15 and 16.
- **What step 16 costs:** a solid is no longer its own mirror image in the flat page (what is under a body is what
  is on top turned upside down and round), and the Basilica is the same after a half turn about the y axis, not
  left and right as in a mirror: the bulbs match on both sides, the marks on the skin do not.
- **Not done:** a Basilica that is the same left and right in a mirror together with that bulb on top; bulbs
  between the rows of the Mandelbrot heart; a square whose frame is not read from c.
- The user looked at step 16 and answered (next section).

## Comments of 31 December, on step 16

The user's message on the report of step 16, word for word. Step 17 was made for it. What was done stands under
the message.

> er I feel like we're back at the step 10 vs step 12 issue from before

Notes on it, not the user's words:

- **What it says.** Step 10 has the right bulb on top of the Rabbit's middle body (xz 90) and a lopsided
  Basilica; step 12 has a Basilica that is the same left and right and a doubled bulb on top. Step 16 again had
  one of the two (the bulb) and not the other (its Basilica is not the same left and right in a mirror). The
  user wants both in one rule.
- **Done about it, 31 December:** step 17 in the tool, under step 16. One square for every c. The Basilica and
  San Marco are their own mirror images left and right (and top and bottom), and the Rabbit and Twisted carry
  step 10's bulb on top: one bulb with a smaller one beside it. `docs/img/step17-both.jpg` shows steps 10, 12
  and 17.
- **Why it had kept coming back:** every step from 10 to 16 used one way of treating the two sides of 0
  everywhere. One way gives the mirror, the other the bulb on top. Step 17 uses the second round the height
  axis and the first everywhere else, joined where the sideways part is 0, so nothing jumps.
- **What step 17 costs:** a narrow place on each body, a third of the way from the top to either end of its
  line (xz 60 and xz 120, and the two below), where a bulb is flattened; on the Basilica a thin collar under
  the bulb on top. The skin is as bare as step 13's, barer than step 10's.
- **Not done:** more small bulbs on the skin; bulbs between the rows of the Mandelbrot heart; a square whose
  frame is not read from c.
- The user looked at step 17 and answered (next section).

## Comments of 1 January, on step 17

The user's message on the report of step 17, word for word. Step 18 was made for it. What was done stands under
the message.

> Step 17 still seems like it has missing bulbs, and it seems way empty compared to steps 10 and 12

Notes on it, not the user's words:

- **What it says.** Two things. Bulbs are missing: read as the bulbs that step 10 has on the sides of the bulb
  on top of a body (xz 90) and at the tips of the Rabbit's two bulbs on top, which step 17 lacks. And the skin
  is empty: steps 10 and 12 have small bulbs all over a body, step 17 one dotted line along each page. The user
  did not say which bulbs they mean; this reading was not confirmed.
- **Done about it, 1 January:** step 18 in the tool, under step 17. Step 17 with two changes, each with a
  switch that takes it out again. `docs/img/step18-bulbs.jpg` shows steps 10, 17 and 18.
- **What step 18 draws.** The bulb on top of the Basilica (xz 90) carries bulbs all round it, as in step 10,
  and a column of small bulbs runs up to its foot. The Rabbit's two bulbs on top carry small bulbs at their
  tips. Small bulbs stand on the skin of the Basilica, San Marco, the Rabbit and period 4, between the pages as
  well. The Basilica is still its own mirror image left and right, and the Rabbit's bulb on top is still one
  bulb with a smaller one beside it. The Mandelbrot picture shows no seam at 3 to 12 rounds.
- **Why the bulbs were missing.** A bulb stands on a body only where the square sends the place exactly onto a
  page at the foot of a bulb. Step 17 sends too few places onto a page, and round the top it sends the places
  beside the bulb on top to just above the flat page, not onto it.
- **What step 18 costs:** the skin bulbs are fewer than step 12's and some are short dashes, not round dots.
  The thin collar under the bulb on top is still there. Twisted is as ridged as before.
- **Not done:** a bulb at yz 45; bulbs between the rows of the Mandelbrot heart; a square whose frame is not
  read from c.
- The user looked at the report on step 18 and answered (next section).

## Comments of 1 January, on step 18

The user's message on the report of step 18, word for word. Steps 19, 20 and 21 were made for it. What was done
stands under the message.

> Ok keep going, if this approach isn't complete, why are you stopping halfway

Notes on it, not the user's words:

- **What it answers.** The report on step 18 ended with a list of what was not done: skin bulbs fewer than step
  12's and many of them dashes; a thin collar under the bulb on top; Twisted ridged; no bulb at yz 45; bare skin
  between the rows of the Mandelbrot heart; a square whose frame is read from c. Read as: do not hand over a step
  with such a list and stop; work through the list.
- **Done about it, 1 January:** steps 19, 20 and 21 in the tool, under step 18. `docs/img/step19-20.jpg` shows
  steps 12, 18 and 19 on the Basilica and the Rabbit, the bulb on top close up, and the Mandelbrot solid of steps
  19 and 20. `docs/img/step21-back.jpg` shows steps 20 and 21 from behind.
- **What step 19 draws.** Round bulbs on the skin of the Basilica and San Marco where step 18 has dashes, with a
  round bulb on either side of each diagonal between the pages (near yz 25 and yz 60). The long arcs round the
  foot of the bulb on top (xz 90) are down to a few short crescents. The Basilica is still its own mirror image
  left and right, and the Rabbit's bulb on top is still one bulb with a smaller one beside it. The Mandelbrot
  picture shows no seam at 3 to 12 rounds.
- **What step 20 draws.** Step 19 with step 12's rows back on the Mandelbrot heart: seen along the x axis the
  bulbs of period 3 stand at eight places, those of period 4 and 5 at sixteen, smaller ones at twenty-four and
  thirty-two, and the front half of the heart is covered with rings of separate bulbs. Every Julia picture of a
  c on a page is step 19's.
- **What step 21 draws.** Step 20 with rings of bulbs on the back half of the Mandelbrot heart as well, behind
  the bulbs of period 3, where step 20 has eight rows with bare skin between. The ball round −1 is step 20's.
- **What they cost.** Step 19's bulbs are fewer and larger than step 18's dashes, and far fewer than step 12's
  fine dots. On the Rabbit the marks on the skin are curved arcs, not round bulbs. Step 20 shows a faint fan at
  3 rounds and a faint curved line at 4. In step 21 the skin beside the bulbs of period 3 is still bare, and
  the ball round −1 still carries eight rows.
- **Not done:** as many skin bulbs as step 12 has; round ones on the Rabbit; one bulb exactly at yz 45 (step 19
  has one on either side); Twisted's ridges; a square whose frame is not read from c.
- The user looked at steps 19, 20 and 21 and answered (next section).

## Comments of 1 January, on steps 19 to 21

The user's message on the report of steps 19, 20 and 21, word for word. A repair of the tool was made for it, and
no new step. What was done stands under the message.

> Ok I think we're not making any progress, or something is off. Starting from step 18, the basilica is rendered
> on my screen as this ghost or wispy form, and I can't see the Mandelbrot at all. Also, I don't see a huge
> difference in the Julias between steps 19-21, so if e Mandelbrot is somehow changing while the Julia is staying
> still (idk if this is true, just saying I don't see the difference yet), I'm concerned that the link between the
> Mandelbrot and Julia may not be as strong as I assumed.

Notes on it, not the user's words:

- **What it says.** Three things. From step 18 on the Basilica is a ghost on the user's screen and the Mandelbrot
  picture is not there at all. The Julia pictures of steps 19, 20 and 21 look alike. And a doubt: if a step
  changes the Mandelbrot picture and leaves the Julia pictures alone, the two pictures are not tied together as
  the brief takes them to be.
- **The ghost was a fault of the drawing on the user's graphics chip, not of the steps.** Step 18 multiplies two
  shares, each a division by the same number, and that number is tiny where a point is at 0 or next to c's line.
  A chip's compiler may fold the two divisions into one; folded, the result there is 0 ÷ 0, which is no number,
  and the tool counts a path with such a number as having left. The path of the Mandelbrot picture starts at 0,
  so all of it went. The Basilica's cycle passes through 0, so its inside went and a thin shell stayed. The
  Rabbit and San Marco come nowhere near and were drawn whole. `docs/img/chip-fault.jpg` shows what such a chip
  draws, made here by writing the arithmetic the folded way by hand; it was sent to the user to compare with
  their screen.
- **Done about it, 1 January:** repaired in the tool for every approach at once. Every division a node writes is
  now written so that a compiler cannot fold it into its neighbours. No approach's nodes were changed, and every
  picture drawn here is the same as before.
- **How it was tested.** Pictures taken here are drawn on the processor, which never showed the fault. So the
  tool's own shader text was put through two ordinary compilers with that kind of rearranging switched on
  (`tools/chip-check`). Before the repair: steps 15, 18, 19, 20 and 21, and step 2 of Inflated in each bulb's own
  frame, lose the whole Mandelbrot picture and all but a sliver of the Basilica; step 17 and every other approach
  the check can read do not. After it: every one is as written. **It was not tested on the user's chip.** The
  user has not yet said whether their screen now shows the Basilica and the Mandelbrot picture.
- **Step 15 had the same fault.** The user may never have seen step 15's Basilica and Mandelbrot picture whole.
  Their answers to steps 15 and 18 were given without those pictures.
- **The Julia pictures of steps 19, 20 and 21 are the same, on purpose.** Steps 20 and 21 change only how the
  height of c is read, and a named Julia set has a c with no height. Step 19 differs from step 18 in the square,
  and that shows in both pictures (the user saw step 18's Basilica only as a ghost).
- **The doubt is right, and was told to the user so.** One program draws both pictures, but c goes into it in two
  ways: as the + c, and in what the square reads from c (its line, its plane, how its height is read). Every bulb
  between the pages of the Mandelbrot heart since step 10 comes from the second way. The bulbs on the skin of a
  Julia body come from the square. So steps 20 and 21 dress the Mandelbrot picture and are no progress on the
  square; of the three only step 19 changed the square.
- **Not done:** a rule in which the bulbs between the pages of the Mandelbrot heart come from the square itself.

## Comments of 1 January, on the repair

The user's message on the report of the repair, word for word. The cleanup it asks for was done the same day. The
three problems it names are what to work on next. What was done stands under the message.

> ok lets do some cleanup, there are too many approaches in the "attempts we are working on section", let's just
> keep what we're currently on and discard the rest (but you can now organize the approaches in the discarded
> section into their own dropdowns, so they're organized). let's keep inflated, inflated on two pages, inflated
> with a quarter-turned copy, and steps 3, 9, 10, 12, 18, and 19. After that, we have the following 3 problems to
> deal with (let me know if I should clear the context and start a new session, or if we should continue in this
> one, to tackle these): stretched/warped surface bulbs (while maintaining the good vertical bulbs and bulbs on
> bulbs), the lack of surface bulbs on the mandelbrot (most probably the same problem as the first one, or related
> somehow at least), and that the rotated bulbs on the mandelbrot seem wrong a little, like they seem stretched
> out or a little long than expected (let me know if you don't know what I mean or if this is vague or
> underspecified, this has been on my mind for a while but I didn't mention it in previous approaches since I
> wasn't sure if it's actually a problem or not and I wanted to focus on good vertical bulbs first)

And a little later, word for word: "btw the yz bulbs aren't perfect, so don't take my earleir "good vertical bulbs
and bulbs on bulbs" comment to apply to them, they seem stretched too".

Notes on it, not the user's words:

- **Done about the cleanup, 1 January:** the tool's working list holds the nine entries the user named: Inflated,
  Inflated on two pages, steps 3, 9, 10, 12, 18 and 19 of its symmetrical version, and Inflated with a
  quarter-turned copy. The other 32 attempts stand with the discarded ones, in four dropdowns: the other steps
  and versions of Inflated on two pages; Inflated with vertical bulbs and the rules built on it; a height that
  pushes back or has a direction; the first attempts. No program was changed and every one can still be picked.
- **A new step** went under step 19 as step 22 (20 and 21 are taken, and discarded). Step 23 stands under step 22
  since later on 1 January, step 24 under step 23, step 25 under step 24 and step 26 under step 25. Step 27 stands
  under step 26 since 2 January, step 28 under step 27 since later that day, and steps 29 and 30 under step 28
  since later still. Step 30 went to the discarded attempts on the user's word later on 2 January, and step 31
  stood under step 29 in its place. Steps 23, 24, 25, 28, 29 and 31 went to the discarded attempts on the user's word
  at the end of 2 January. Step 32 went under step 27 later on 2 January, in a new session. The working list holds
  steps 3, 9, 10, 12, 18, 19, 22, 26, 27 and 32. The next step goes under step 32 and is step 33.
- **Whether the repair mended the user's screen** was not said in so many words. The user kept steps 18 and 19 and
  speaks of bulbs on the Mandelbrot picture: read as, both now draw. Not confirmed.
- **The three problems, in the user's order.** (1) Surface bulbs on the Julia bodies that are stretched or warped;
  the vertical bulbs and the bulbs on bulbs are good and have to stay. (2) No surface bulbs on the Mandelbrot
  solid; the user takes it to be the same problem as the first, or related. (3) The rotated bulbs on the
  Mandelbrot solid look stretched, or a little longer than expected; the user was not sure it is a fault.
- **Which bulbs are good.** The ones on the upright page: xz 90, xz 45 and its three partners, and the bulbs on
  those bulbs. The bulbs between the pages (the yz places) are not: they are stretched too and belong to the
  first problem.
- **"Rotated bulbs"** is read as: the bulbs of the Mandelbrot solid that do not lie on the flat page, those on the
  upright page and on the diagonals, which are the flat picture's bulbs turned about the x axis.

## Comments of 1 January, while the three problems were worked on

Two messages the user sent while the work on the three problems ran, word for word, and what was done about
them and about the problems.

> also, just a side question - I can barely see fractals like the dendrite and airplane, is this expected?

> another ui change, after you fix the above: can you have it that dragging the c dot goes on the plane that is
> sliced by the "cut" section? and on that note, can you have the y cut be the other way by default

Notes on them, not the user's words:

- **The Dendrite and the Airplane: yes, expected.** Almost no place stays in either: 8 of 110 000 for the Airplane
  and none for the Dendrite, in steps 10, 18 and 19 and in plain Inflated alike, under every compiler of the chip
  check. The flat Dendrite has no inside, and the flat Airplane's bodies are thin. It is not the chip fault.
- **The dot at c, done 1 January.** While a cut is set (Cut: Across x, y or z) the dot moves in the plane of that
  cut, over the cut face; the button under "Pick c on the Mandelbrot" then reads "Plane: the cut across y". With
  no cut it moves as before, in the flat or the upright plane the button names.
- **The cut across y, done 1 January.** It takes the near side away (towards −y, where the side view looks from),
  so the upright picture shows without turning the view. "Take the other side away" swaps it, as before.
- **The third problem, done in part, 1 January: step 22 in the tool, under step 19.** What the user saw was read
  as: a bulb of the Mandelbrot solid is long round the heart. Measured in steps 10, 18 and 19 it is 1.5 to 2.2
  times as long round the heart as along the x axis (period 3: 0.34 by 0.19). In step 22 the bulb of period 3 is
  0.23 by 0.19. `docs/img/step22-round-bulbs.jpg` shows both with the sizes marked; it was sent to the user to
  check the reading. The user, on it: "yes that's the stretch I meant" (next section).
- **Why the bulbs were long.** Since the discarded steps 7 and 8 a c off a page was handled by leaning the page, a
  reading of c, and the square never met a height of c. In step 22 the part of c off the page is added to the
  height at every step, as the + c, and a bulb is as thick as the square makes it.
- **What kind of step 22 is.** It changes what the rule reads from c and not the square: the Mandelbrot picture
  changes, and every Julia picture of a c on a page is step 19's, pixel for pixel.
- **What it showed about the first two problems.** With step 22's second switch on, the tool draws the square's
  own Mandelbrot solid. Its flat page carries the bulbs; its upright page carries none, only a frayed crest.
  (Put right later on 1 January: exactly on its upright page that solid does hold the flat picture's bulbs, but
  they have no thickness there, and the picture shows them as a crest. The next section has it.) So the
  bulbs on the upright page and the diagonals of the Mandelbrot solid have been the flat page's, laid there by a
  reading of c, and the missing surface bulbs of the Mandelbrot solid and the stretched bulbs between the pages of
  a Julia body are one fault of the square: what it does off its flat page.
- **Not done:** the first problem (stretched bulbs on the Julia bodies, the yz places included) and the second
  (surface bulbs on the Mandelbrot solid). The bulbs of step 22 are still about a quarter longer round the heart
  than along it.
- **New session or this one:** the user asked which. Answered: this one, while it runs; a new session reads the
  same three files and loses nothing that is written down, and the tools for measuring a bulb and for taking
  pictures by script are in the repo since 1 January (`tools/bulb-measure`, `tools/shots`).

## Comments of 1 January, on step 22

The user's message on the report of step 22, word for word. Step 23 was made for it. What was done stands under
the message.

> yes that's the stretch I meant, keep going on step 23

Notes on it, not the user's words:

- **What it confirms.** The reading of the third problem: a bulb of the Mandelbrot solid is long round the heart.
  Step 22 stays.
- **"Step 23"** is read as: go on to the next step, for the first of the three problems (stretched or warped
  bulbs on the skin of the Julia bodies, the yz places included, with the bulbs on the upright page kept).
- **Done about it, 1 January: step 23 in the tool, under step 22.** Step 22 with a new square, the folded square.
  `docs/img/step23-folded-square.jpg` shows steps 22 and 23 side by side.
- **Why the skin bulbs were stretched.** Every square since step 13 was a mix, by shares, of two round rules:
  one that is right beside the flat page and one that is right beside the upright page. Each of the two
  stretches the skin of a body by the same amount every way, so a bulb it copies onto the skin is round. The mix
  does not: between the pages it stretches the skin more one way than the other, and what is copied there comes
  out as a dash, an oval or an arc.
- **What step 23 does about it.** It joins the two round rules by a fold and not by a mix. Near the upright page
  it is the one rule, near the flat page the other, and in a strip between them the new direction is the mirror
  image. A fold stretches the skin evenly too. Only a small ring round the top of a body is not even: it is what
  keeps the bulb on top (xz 90) as it is in step 10.
- **What step 23 draws.** Basilica: the same left and right and top and bottom; small round bulbs on the skin,
  in dotted rows, and a few round bulbs of middle size round the foot of the bulb on top; none of step 22's
  ovals, dashes and crescents; the bulb on top (xz 90) with bulbs all round it. San Marco: round bulbs of several
  sizes all over the skin, where step 22 has arcs and crescents. Rabbit: on top of the middle body one bulb with a
  smaller one beside it, as in steps 10 and 22; separate bodies; small round bulbs and a few short marks on the
  skin, where step 22 has streaks and arcs. Rabbit standing: the same solid turned. Period 4 and Twisted: separate
  bodies with round bulbs. Mandelbrot: smooth at 3 rounds, no seam at 4 and 6; at 80 rounds the round heart and
  eight rows of bulbs, as in step 22, and a band (under "what it costs").
- **What it does not draw.** Large bulbs between the pages. The bulbs on the Basilica's skin are small, and the
  yz places carry small round bulbs only, where step 22 has a bulb of middle size, stretched, on either side of
  each diagonal. Why: what stands on a body's skin between the pages is a copy of what stands on the next body's
  upright page below its bulb on top, and that is small. Seen along the x axis a body of the Basilica is a little
  eight-sided.
- **What kind of step it is.** It changes the square, so both pictures change. Every Julia picture is new.
- **What it costs.** In the Mandelbrot picture a thin band joins the bulbs of period 3 round the heart, from each
  row to the next, and thin coloured layers lie on the heart beside each row; step 22 has neither. The bulbs of
  the Mandelbrot solid are as long round the heart as in step 22 (period 3: 0.19 along the x axis, 0.24 round
  the heart). The skin between the rows is as bare of bulbs as before.
- **Why the band is there.** Between two rows a bulb's own cycle goes on holding in a thin layer on the heart.
  The rule beside the upright page keeps it alive; the rule beside the flat page alone does not. Found by maps
  drawn on the processor, with a tool that is in the repo since then (`tools/period-map`).
- **A correction to what was said after step 22.** The square's own Mandelbrot solid (step 22's second switch)
  does hold the flat picture's bulbs exactly on its upright page, in step 22's square and in step 23's. They have
  no thickness across that page, so the solid shows a frayed crest there. What is missing is the thickness, not
  the bulbs.
- **Not done:** the second problem (bulbs on the skin of the Mandelbrot solid between the rows); the band; what is
  left of the third problem (a bulb is still about a quarter longer round the heart than along it).
- **The chip check** says OK for step 23. Its first writing did not pass: a point right beside c's line was read
  from numbers too small to hold, and a rearranging compiler then sent it far off the line. The square is now
  worked out from the point's direction alone.

## Comments of 1 January, on step 23

The user's message on the report of step 23, word for word. Step 24 was made for it. What was done stands under
the message.

> Ok keep going

Notes on it, not the user's words:

- **What it answers.** The report on step 23 ended: step 24 goes under step 23 and should take on the band and the
  second problem (bulbs on the skin of the Mandelbrot solid) together. Read as: go on with that. The user did not
  say whether they had looked at step 23, or what their screen shows of it.
- **Done about it, 1 January: step 24 in the tool, under step 23.** Step 23 with one thing more in its square.
  `docs/img/step24-no-band.jpg` shows steps 23 and 24 side by side.
- **Why the band was there.** Between two rows a bulb's own cycle went on holding in a thin layer on the heart.
  It could hold because of how much a height grows a little beside the upright page: in step 23 that is less than
  on the page itself, and the band's cycle passes there twice a round.
- **What step 24 does about it.** Between the pages the height of the new point grows a little more, by an amount
  that is nothing on either page and a quarter at most, halfway between them. It is read from where the point is
  sent, after the fold, so it is the same on both sides of the fold.
- **What step 24 draws.** Mandelbrot at 80 rounds: the round heart and eight rows of bulbs with no band between
  them, and almost none of the thin coloured layers beside the rows. A bulb is nearer to a ball: the bulb of
  period 3 is 0.19 along the x axis and 0.21 round the heart (step 23: 0.19 and 0.24; step 22: 0.19 and 0.23;
  step 19: 0.19 and 0.34). Smooth at 3 rounds, one faint curved line at 4, none at 6 and 12. Basilica, San Marco,
  Rabbit, Rabbit standing, period 4, Twisted: step 23's solids, with the same round bulbs on the skin, the same
  bulb on top (xz 90) and, on the Rabbit, one bulb with a smaller one beside it on top of the middle body.
- **What kind of step it is.** It changes the square, so both pictures change. Every Julia solid keeps its bodies
  and bulbs; their shapes change a little.
- **What it costs.** The bodies of a Julia solid are a little more pointed where two of them meet, and a few of
  the bulbs on San Marco's skin are a little oval. A thin layer in the colour of period 2 is left on the back of
  the Mandelbrot heart, next to the ball round −1. How much more the height grows is one number, chosen by hand.
- **A first writing of step 24 was not kept.** It let the height grow more only in one region of the square. The
  band went and the Julia bodies stayed exactly step 23's, but the Mandelbrot picture showed S-shaped creases at
  3 and 4 rounds, and thin lines lay on San Marco's skin. It is a switch in step 24. It never went to the
  artifact.
- **Not done: the second problem.** The skin of the Mandelbrot solid between the rows is as bare of bulbs as
  before. The rows stand where a reading of c lays the flat picture; between two rows the solid is the square's
  own, a little off its flat page, and the square has nothing there that makes a bulb. The band was the one thing
  it did make there, and it was a ring, not a bulb.
- **The chip check** says OK for step 24.

## Comments of 1 January, on step 24

The user's message on the report of step 24, word for word. What was done stands under the message.

> OK looks better, but now some bulbs look cut off (like the vertical bulbs in the rabbit) and others missing (like
> the vertical bulbs in the twisted), and lots of surface bulbs are still warped/stretched. And idk if I'm
> understanding it right, but you framing some constant as a hand-picked value to change seems counter-intuitive

Notes on it, not the user's words:

- **What it says.** Four things. Step 24 looks better. Some bulbs on the upright page are now cut off (the Rabbit's)
  and some are missing (Twisted's). Many bulbs on the skin are still warped or stretched. And a number chosen by
  hand does not fit a rule that is meant to be found, not tuned.
- **Is the user right about the number: yes.** Steps 23 and 24 carried five numbers chosen by hand in the fold
  (where the fold lies, the size of a cone round the height axis in two parts, the width of its rim, a small term
  beside it) and a sixth for how much more the height grows. None of them came out of the rule.
- **Done about it, 1 January: step 25 in the tool, under step 24.** Step 24 with no cone, and the fold at the one
  place that the rule itself fixes. The five numbers of the fold are gone. `docs/img/step25-no-numbers.jpg` shows
  steps 24 and 25 side by side.
- **What the five numbers were for.** One device, the cone, made for one thing: the pair of bulbs on top of the
  Rabbit's middle body (xz 90), step 10's. Inside the cone the sideways part keeps its sign behind 0, outside it
  changes sign, and on the rim between the two it is squeezed to nothing. The rim is what cut the bulbs on top of
  the Rabbit.
- **What step 25 draws.** Basilica and San Marco: step 24's solids, a little cleaner: the same left and right and
  top and bottom, round bulbs on the skin, the bulb on top (xz 90) whole with bulbs all round it. Rabbit, Rabbit
  standing, Twisted, period 4: clean separate bodies with rows of small round bulbs, and nothing cut. Mandelbrot:
  the round heart and eight rows, no band, the bulb of period 3 0.19 along the x axis and 0.21 round the heart, as
  in step 24; at 3 and 4 rounds step 24's pictures.
- **What it costs, and it is the thing the user asked for.** The pair of bulbs on top of each of the Rabbit's
  bodies is gone: a small nub stands there. Twisted has no bulbs on top either. So the cut bulbs are not mended:
  they are taken away with what cut them. The first switch of step 25 puts the cone back, and with it the pair,
  cut as in step 24.
- **Why, in plain words.** Round the top of a body the rule copies what stands round the far end of the next
  body. With every place stretched evenly and no tear, it can copy only the quarter of that end which lies
  within 45 degrees of the upright page, four times over. On the Basilica the next body carries one bulb straight
  on, inside that quarter: a whole bulb on top. On the Rabbit three bodies meet at every meeting place, so the
  next body carries two bulbs side by side in the flat page, outside that quarter: a nub. To copy the two, the
  sideways part has to keep its sign behind 0 round the top, and to be the flat fractal it has to change sign on
  the flat page; between the two it has to pass through nothing somewhere. Where and how widely is the number.
- **Tried for it and not kept** (eight rules, in the tool by patch): the change made by a tear at three places
  (frayed solids off the x axis), and made smoothly in three ways (needles and tents on the Rabbit, a striped
  Mandelbrot solid).
- **What kind of step it is.** It changes the square, so both pictures change.
- **One number is left.** How much more the height grows between the pages (step 24's lift). It is written with
  no strength in it, but its form is still a choice. Without it the band is back round the Mandelbrot heart (the
  second switch).
- **Not done:** whole bulbs on top of the Rabbit and of Twisted; bulbs on the skin of the Mandelbrot solid between
  the rows. Next to try for the first: a hidden partner for the sideways part that is used only where the
  sideways part changes its way, so that it turns there instead of being squeezed.
- **The chip check** says OK for step 25.
- **Done after that, 1 January: step 26 in the tool, under step 25.** Step 25 with the part across the line made a
  pair: the number that is drawn and a hidden partner. `docs/img/step26-turned-pair.jpg` shows steps 24, 25 and 26.
- **What step 26 does.** In front of 0 nothing changes. Behind 0 the two numbers across the line turn together:
  not at all round the top of a body, a half turn beside the flat page, and in between through the hidden one,
  where steps 23 and 24 squeeze the sideways part to nothing. The fold lies halfway between the two pages, the one
  place at which it treats the two pages alike.
- **What step 26 draws.** Rabbit: on top of the middle body (xz 90) one whole bulb with a smaller whole one beside
  it, as in step 10, and nothing cut. Twisted: a cluster of bulbs on top of its bodies. Rabbit standing: the same
  solid turned. Basilica: the same left and right, the bulb on top whole. Mandelbrot: step 25's picture: the round
  heart, eight rows, no band, the bulb of period 3 0.19 along the x axis and 0.21 round the heart; at 3 and 4
  rounds step 25's pictures.
- **What it costs.** A thin sliver stands on each diagonal of every body (the yz 45 places), and short needle marks
  lie on the skin. San Marco loses the round bulbs of several sizes that steps 24 and 25 have on its skin, and the
  Basilica's skin is rougher. So the third thing in the message (bulbs on the skin warped or stretched) is not
  mended, and on those two solids it is worse.
- **Why, in plain words.** Between the top of a body and its waist the rule has to change its kind once: round the
  top the sideways part keeps its sign behind 0, on the flat page it changes sign. Step 24 makes the change on a rim
  and squeezes there: cut bulbs. Step 25 makes it at the top itself: a nub. Step 26 makes it at yz 45. There a whole
  ring of places is sent onto the line, and what stands round the far end of the next body is copied squeezed into
  a sliver.
- **What kind of step it is.** It changes the square, so both pictures change. For a c on the x axis (Basilica,
  San Marco) the turn does nothing; they differ from step 25 only through the place of the fold.
- **What is chosen in it.** The place of the fold is not chosen: it is the one place that treats the two pages
  alike. How the turn is spread between none and a half turn is a choice: spread evenly it ridges the Rabbit's
  bodies and puts rings on the Mandelbrot heart, so it stays near none and near a half turn for longer. Step 24's
  lift is still there.
- **Tried for it and not kept** (in the tool by patch): the fold all the way toward the flat page (the whole pair,
  no sliver, a clean Basilica; loose debris on Twisted and a rough Mandelbrot heart); step 25's fold with the turn
  (a nub); the sign kept all along the upright page behind 0 (the Mandelbrot's bulbs pinched to wedges); the turn
  spread evenly (ribbed bodies); the turn wound round the waist in place of yz 45 (a rippled Mandelbrot heart).
- **Not done:** the whole pair on top together with round bulbs on the skin in one rule; bulbs on the skin of the
  Mandelbrot solid between the rows.
- **The chip check** says OK for step 26. The user looked at steps 25 and 26 and answered (next section).

## Comments of 1 January, on steps 25 and 26

The user's message on the report of steps 25 and 26, word for word. Step 27 was made for it. What was done stands
under the message.

> Ooh this is a really good attempt, vertical bulbs look good now, but now the xz and yz bulbs (see the rabbit
> and twisted) need to be fixed. But the surface bulb distribution is starting to look better now

Notes on it, not the user's words:

- **What it says.** Three things. Step 26 is a really good attempt, and the vertical bulbs look good: read as the
  bulbs on top of a body (xz 90), which step 26 gives back whole. The xz and yz bulbs of the Rabbit and Twisted
  need mending: read as the other bulbs on the upright page (near xz 45, 135, 225 and 315), which step 26 draws
  as thin leaves, and the thin slivers at the yz 45 places. And where the bulbs stand on the skin is getting
  better. The user did not say which bulbs; the reading is not confirmed.
- **Done about it, 2 January: step 27 in the tool, under step 26.** Step 26 with its fold moved all the way
  toward the flat page, and a turn read from where the point stands. `docs/img/step27-round-bulbs.jpg` shows
  steps 26 and 27 side by side.
- **Why those bulbs were leaves.** Step 26's fold turns back at the diagonal. The place yz 45 is then sent onto
  the line itself, and what stands round the far end of the next body is copied at yz 45 squeezed: thin across
  and at its full height. That is the sliver. Every later copy of a sliver is a sliver too, and the bulbs near
  xz 45 and xz 135 are such copies.
- **What step 27 does about it.** The plane through 0 square to the line is sent into the flat page all the way
  from the top of a body to its waist. No place between the top and the waist is sent onto the line, so nothing
  is squeezed: what stands at the yz places is a whole copy of what the next body carries on its flat page round
  its far end. Behind 0 the pair across the line makes a half turn wherever the point is farther back than it is
  high, and no turn on the plane square to the line.
- **What step 27 draws.** Rabbit: on top of the middle body one whole bulb with a smaller whole one beside it, as
  in steps 10 and 26; round bulbs at the yz places and beside xz 45 and xz 135, where step 26 has leaves; no
  sliver at yz 45. Rabbit standing: the same solid turned. Basilica: the same left and right, the bulb on top
  whole, no slivers on the diagonals seen along the x axis. San Marco: the round bulbs of several sizes back on
  its skin, and none of step 26's needle marks. Period 4: separate bodies with round bulbs. Mandelbrot: the
  round heart and eight rows, no band; a bulb is a ball (period 3: 0.19 along the x axis and 0.19 round the
  heart; step 26: 0.19 and 0.21); at 3 and 4 rounds step 26's pictures.
- **What it costs.** Loose flecks hang in the air round Twisted and round period 4, where step 26 has next to
  none (counted in one view of Twisted: about 260 small loose pieces, step 26 about 20). On Twisted they stay at
  40 and at 60 rounds; on period 4 half of them go by 60. The Rabbit, the Basilica and San Marco have none.
  Twisted's own bulbs are rounder and its bodies as ridged as before. A faint line runs over each body where the
  fold lies. The ball round −1 of the Mandelbrot solid is speckled, and in the map a patch at the foot of each
  bulb of period 3 does not settle.
- **What the flecks are.** Copies of the far tips of the flat fractal's arms. The rule now lays what stands on
  the next body's flat page onto the plane through 0 square to the line, as far round as 70 degrees from the far
  end. Near a body that is the round bulbs at the yz places. Far from 0 it is whatever the flat fractal has
  there. For a c near the bulb of period 4 the far tip lies inside those 70 degrees (60 for Twisted); for the
  Rabbit, the Basilica and San Marco it lies outside (101 and 180). Step 26 reaches 53 degrees.
- **What kind of step it is.** It changes the square, so both pictures change.
- **What is chosen in it.** The place of the fold is not: it is the end of the range a fold can lie in, as step
  25's fold is the other end. How the turn rises between none and a half turn is a choice, as in step 26: kept
  to a narrower wedge it cuts more of the bulbs on the skin. Step 24's lift is still there.
- **Not done:** Twisted and period 4 without flecks, and Twisted without its ridges; bulbs on the skin of the
  Mandelbrot solid between the rows.
- **The chip check** says OK for step 27. The user answered its report (next section).

## Comments of 2 January, on step 27

The user's message on the report of step 27, word for word. Step 28 was made for it. What was done stands under
the message.

> Ok so it seems like you still have things to fix

Notes on it, not the user's words:

- **What it answers.** The report on step 27 ended with what it costs and what was not done: loose flecks in the
  air round Twisted and period 4; Twisted's ridges; a speckled ball round −1 on the Mandelbrot solid; no bulbs on
  the skin of the Mandelbrot solid between the rows. Read as: go on and mend them. The user did not say what
  their screen shows of step 27.
- **Done about it, 2 January: step 28 in the tool, under step 27.** Step 27 with one thing more in its square,
  made for the first of those things, the flecks. `docs/img/step28-no-flecks.jpg` shows steps 27 and 28 side by
  side.
- **Why the flecks could not just be cut away.** The round bulbs that step 27 put at the yz places and the flecks
  are one and the same copy: what the next body carries on its flat page, laid onto the plane through 0 square
  to the line. Near a body the copy is a round bulb on the skin; far from 0 it is the far tip of one of the flat
  fractal's arms, hanging in the air. Seen from 0 the two are about as wide, so a rule that reads only where a
  point stands keeps both or loses both.
- **What step 28 does about it.** It tells them apart by what comes after. Between the pages, on and beside that
  plane, the pair across the line is turned a little further into its hidden partner, in front of 0 and behind
  it alike. A point of a bulb near a body stays with the bodies, and there a small hidden part dies out. A point
  of a far tip runs far out before it comes back, and there a hidden part grows and throws the point out. The
  further turn is nothing on both pages, at the top of a body and at its waist.
- **What step 28 draws.** Twisted: the flecks are gone (counted in one view: 26 loose pieces, every one a pixel
  or two; step 27: 277, the largest a body of its own). Period 4: most are gone (271 small loose pieces where
  step 27 has 989, a tenth of the loose area), a fine dust close to the bodies is left. Rabbit: on top of the
  middle body one whole bulb with a smaller whole one beside it, as in steps 10, 26 and 27; the larger round
  bulbs at the yz places and beside xz 45 and xz 135 stay. Rabbit standing: the same solid turned. Basilica and
  San Marco: step 27's solids to the eye. The Siegel disc, the Disconnected c and the c off the plane: less loose
  dust than step 27. Mandelbrot: step 27's pictures at 3, 4 and 80 rounds; no band; a bulb is a ball (period 3:
  0.19 along the x axis and 0.19 round the heart).
- **What it costs.** About half of the small round bulbs between the pages of the Rabbit's middle body go with
  the flecks; the larger ones stay. On period 4 the fine dust. A c at the centre of a bulb of period 5 or 6 (not
  among the named sets) is still a cloud that fills the view, as in step 27; step 25 draws clean separate bodies
  there and has a nub on top.
- **What kind of step it is.** It changes the square, so both pictures change.
- **What is chosen in it.** How far the copy is turned into the hidden partner. It is a choice, and its two ends
  are switches in the entry: none is step 27 (every round bulb between the pages, and the flecks); a quarter
  turn at the diagonal leaves no fleck and a skin between the pages that is nearly bare. Step 28 turns by the
  product of the two shares of the way from the top to the waist, which is a quarter of a radian at most, on the
  diagonal. No strength is written into it; that it is read in radians is the choice.
- **Not done:** bulbs on the skin of the Mandelbrot solid between the rows; Twisted's ridges; the speckled ball
  round −1; a clean solid for a c of period 5 or 6 together with the pair on top.
- **The entry's switch for no further turn** is step 27, pixel for pixel.
- **The chip check** says OK for step 28. The user looked at step 28 and answered (next section).

## Comments of 2 January, on step 28

The user's message on the report of step 28, word for word. Steps 29 and 30 were made for it. What was done stands
under the message.

> Ok really good, continue fixing (there are also stretched and missing bulbs on the rabbit)

Notes on it, not the user's words:

- **What it says.** Two things. Step 28 is really good; go on mending what its report listed as open. And
  something new: on the Rabbit some bulbs are stretched and some are missing. The user did not say which. Read
  as: stretched are the bulbs on top of the Rabbit's two side bodies, which step 28 draws as ragged capsules with
  lines over the body, and the flat ovals between the pages of its middle body; missing are bulbs on the bare
  skin between the pages. The reading is not confirmed.
- **Done about it, 2 January: steps 29 and 30 in the tool, under step 28.** `docs/img/step29-30-third-page.jpg`
  shows steps 28, 29 and 30 side by side.
- **Why the capsules and the lines.** A fold changes from the one page's rule to the other's inside a strip.
  Round the middle of a body that strip is wide. Next to the two ends of the line it is a thin sheet on the
  diagonal between the pages, and the Rabbit's two side bodies hang there. The sheet cuts through the bulbs on
  top of them: the foot of a bulb under one rule, its head under the other, a mirrored slab between.
- **What step 29 does about it.** Toward the ends of the line the fold gives up its change, and the change is
  made between the pages over a stretch that is as wide there as anywhere: nothing within 30 degrees of either
  page, all of it over the 30 degrees between. Round the middle of a body nothing changes.
- **What step 29 draws.** Rabbit: on top of each side body a whole smooth bulb, an egg with a tip bulb, where
  step 28 has a ragged capsule with a line through it; one faint line over a side body where step 28 has
  several. That bulb is still about half as tall again as it is wide: its outline from the side is the flat
  Rabbit's own. The middle body, the pair on top of it (xz 90) and the bulbs at the yz places are step 28's.
  Rabbit standing: the same solid turned. Basilica, San Marco, Twisted, period 4: step 28's solids to the eye
  (loose pieces in one view: Twisted 24, period 4 270; step 28: 26 and 271). Mandelbrot: step 28's pictures at
  3, 4 and 80 rounds; a bulb is a ball (period 3: 0.19 along the x axis and 0.19 round the heart).
- **What step 29 costs.** In the map between two rows a short stub of a bulb's own cycle lies at the foot of
  each bulb of period 3, where step 28 has a patch that does not settle. Nothing else was found.
- **What is chosen in step 29.** Two things. Over how wide a stretch between the pages the change is made: all
  the way from page to page makes a bulb of the Mandelbrot solid a quarter longer round the heart again (0.19 by
  0.23; a first writing had it and was not kept); no width is the fold's own sheet, the capsules; the middle
  third keeps the bulbs balls. And where the fold begins to give up: at the place where the three parts of a
  point are equal, which step 30 needs.
- **Why the flat ovals and the bare skin.** Steps 25 to 29 are the flat square on two pages. On the plane
  through 0 square to the line they are not: step 27's fold lays the next body's flat page along it at less
  than the flat square's speed, down to half of it at the diagonal. A bulb copied between the pages is then
  about twice as long one way as the other, and only the part of that page within 70 degrees of the next
  body's far end is copied at all.
- **What step 30 does about it.** The rule is the flat square on that plane as well, a third page. Whichever
  of the three parts of a point is the smallest (along the line, across it, the height) says which page the
  point is nearest to, and the point gets that page's own round rule. Where two of the regions meet, each rule
  is the mirror image of the other, so nothing jumps, and no number is chosen in it. On the third page the
  pair across the line and the height is squared and laid into the flat page: what the flat fractal carries
  at xy 90 stands on top of a body, and what it carries at xy 45 stands at yz 45.
- **What step 30 draws.** Rabbit: about three times as many bulbs on the skin between the pages of the middle
  body as step 28 has, round and in pairs, where step 28 has flat ovals; the pair on top of the middle body
  kept; the side bodies without lines. Rabbit standing: the same solid turned. Basilica: the same left and
  right, covered with small round bulbs, a column of them under the bulb on top. San Marco: round bulbs of
  several sizes. Mandelbrot: step 28's pictures at 3, 4 and 80 rounds, no band; a bulb is a ball (period 3:
  0.19 along the x axis and 0.19 round the heart).
- **What step 30 costs.** Loose pieces in the air round Twisted and period 4 again, more than step 27 had
  (one view: Twisted 639, period 4 761; step 28: 26 and 271); at screen size an arc of small bodies stands
  above Twisted. Step 28 had taken those away. A c of period 5 or 6 is a cloud, as in steps 27 to 29.
- **Why the loose pieces are back.** The cut of such a solid along the third page is a piece of the flat
  fractal itself, seen from 0. Where four or more bodies meet at every meeting place (Twisted, period 4) other
  large bodies of the flat fractal lie in that piece, beside the waist of a body, and copies of parts of them
  stand in the air. They differ from the wanted bulbs on the skin only in how far from 0 they stand. Step 28's
  further turn takes away a copy whose path runs far out; these are copies of bodies, and the turn takes bulbs
  on the skin before it takes them.
- **What is chosen in step 30.** Nothing in the third page. The further turn is step 28's, a choice with two
  ends. Its switch for a quarter turn at the diagonal is still in the entry: with it Twisted and period 4 have
  next to no loose pieces (72 and 125 in one view) and the Rabbit's skin between the pages is about as bare as
  step 28's, with rounder bulbs.
- **What kind of steps they are.** Both change the square, so both pictures change.
- **Not done:** step 30's full skin without loose pieces round Twisted and period 4; bulbs on the skin of the
  Mandelbrot solid between the rows; a clean solid for a c of period 5 or 6; Twisted's ridges; the speckled
  ball round −1.
- **The entries' switches:** step 29's gives step 28, and step 30's first gives step 29, each pixel for pixel.
- **The chip check** says OK for both. The user looked at them and answered (next section).

## Comments of 2 January, on steps 29 and 30

The user's message on the report of steps 29 and 30, word for word. Step 31 and a change to how the tool writes a
formula for the graphics chip were made for it. What was done stands under the message.

> ok step 30 seems wrong then, replace it with one that doesn't have the wierd dust and also one that doesn't have
> doubled bulbs on the flat plane (like see the rabbit and twisted at the yz and xy intersections, or basically
> the xy 90/yz 0 bulbs). also, the algorithm is way slower now, what's up with that

Notes on it, not the user's words:

- **What it says.** Three things. Step 30 is wrong and is to be replaced. What replaces it has no loose dust, and
  no doubled bulbs where the flat page meets the plane through 0 square to the line: the waist of a body (xy 90,
  which is yz 0), on the Rabbit and on Twisted. And the tool draws much slower than it did. "Replace" is read as:
  step 30 goes to the discarded attempts and the new step takes its place under step 29. The user did not say
  what they think of step 29.
- **Done about it, 2 January: step 31 in the tool, under step 29, in step 30's place.** Step 30 stands with the
  discarded attempts, unchanged and still to be picked. `docs/img/step31-clean-waist.jpg` shows steps 29, 30 and
  31 side by side.
- **Which steps double the bulbs.** Steps 27, 28, 29 and 30, not step 30 alone. Seen close up, the waist of the
  Rabbit's middle body carries one pair of bulbs in steps 25 and 26. In steps 27 to 29 a second copy of one of
  the pair stands above and below the flat page; in step 30 it is a flower of four.
- **Why they are doubled.** Those four steps fold with a crease that runs through the waist. Across a crease the
  rule is the mirror image of itself. At the waist the mirror changes "a little way up" for "a little way along
  the line", so what stands beside the waist on the flat page is copied above and below it.
- **Why the dust.** Next to the top of a body, the plane through 0 square to the line carries a copy of the next
  body's flat page round its far end. How far round depends on where the fold lies: 53 degrees in step 26, 70 in
  steps 27 to 29, 90 in step 30. Twisted's flat fractal has its far tip 60 degrees round and period 4's has it 56
  degrees round. What is copied from beyond the tip is other bodies, and they hang in the air.
- **What step 31 does.** Its fold lies where step 26's does, halfway between the two pages: no crease through the
  top of a body or through its waist, and 53 degrees. Step 26 paid for that place with a sliver at each yz 45
  place, because there its fold sent that plane straight through the far end of the next body. Step 31 lifts the
  new direction over that far end inside the fold, so the plane goes round it at a distance. The turn behind 0
  winds round the place where the fold ends. Step 29's fading toward the ends of the line stays. Step 28's
  further turn is not needed any more and is a switch.
- **What step 31 draws.** Rabbit: one pair of bulbs at the waist of the middle body and a row of small round
  bulbs along the flat page, nothing above or below them; on top of the middle body (xz 90) one whole bulb with a
  smaller whole one beside it, as in step 10; smooth side bodies without lines; no sliver at yz 45. Rabbit
  standing: the same solid turned. Twisted: separate bodies, three bulbs side by side at the waist of the middle
  body, and next to nothing loose (counted in one small view: 5 loose pieces of a pixel or two; step 28: 26; step
  30: 639; at screen size 9 against step 30's 1 597). Period 4: 7 loose pieces (step 28: 271; step 30: 761).
  Basilica: the same left and right, the bulb on top whole, nothing on the diagonals seen along the x axis. San
  Marco: round bulbs of several sizes in rows. A c of period 5: bodies with loose bodies round them, where steps
  27 to 30 draw a cloud. Mandelbrot: step 29's pictures at 3 and 4 rounds; at 80 rounds the round heart and
  eight rows with cleaner bulbs and a smoother ball round −1; no band in the map between two rows; a bulb is a
  ball (period 3: 0.19 along the x axis and 0.19 round the heart).
- **What it costs.** The skin between the pages of the Rabbit's bodies is nearly bare: two or three small round
  pairs in a close view where step 29 has about twelve bulbs, flat ones among them. The Basilica's skin carries
  rows of small bulbs along the two pages and little between them. A fine speckle lies on the front of the
  Mandelbrot heart seen along the x axis. A c of period 6 is still a cloud.
- **Why the skin is bare.** The bulbs between the pages of steps 27 to 30 were the next body's flat page, laid
  along the plane through 0 square to the line from the top to the waist and mirrored. In step 31 that plane
  carries the next body's flat page only next to the top (the pair on top) and its upright page only next to the
  waist. Between the two it goes round the far end and carries nothing that stands on a page.
- **What kind of step it is.** It changes the square, so both pictures change.
- **What is chosen in it.** How high the lift is: a quarter, which is half the width of the fold, so that the
  plane keeps the distance from the far end at which it enters the fold. With none it is step 26's sliver. Its
  shape between the two creases is a choice as well. Step 29's two choices and step 24's lift of the height are
  still in it.
- **The slowness: measured, and it is the rule, not the drawing.** The time a picture takes goes with how much
  arithmetic one round of the rule takes, and every step since step 22 added to the square. Operations in a
  round: Inflated 19, step 10 172, step 19 212, step 25 258, step 28 317, step 29 333, step 30 366. Drawn on the
  processor here the Rabbit is sharp in 4.5 s with Inflated, 14.6 s with step 10, 16.1 s with step 28 and 17.1 s
  with step 30. No step changed the way a picture is drawn.
- **Done about the slowness.** Step 31 takes 321 operations a round, with two sines and cosines where step 30 has
  six, and is sharp in 15.5 s (Twisted: 19.8 s against step 30's 26.6 s). And the tool now hands a path only the
  numbers it needs from one round to the next: 17 for step 30, where it carried about 190, and the text it gives
  the chip for such a step is half as long. Every formula draws the same picture as before, pixel for pixel (all
  60, three pictures each), and the chip check gives the same answers. **How much the second change saves on the
  user's graphics chip was not measured**: on the processor here it saves nothing. A counter is in the repo for
  the next step: `tools/ops-count`.
- **Not done:** bulbs on the skin between the pages without a crease through the waist; a clean solid for a c of
  period 6; bulbs on the skin of the Mandelbrot solid between the rows; Twisted's ridges; a frame not read from
  c.
- **The entry's switches:** step 27's fold with no lift, step 27's turn and step 28's further turn together give
  step 29, pixel for pixel. The switch for no lift alone gives step 26's slivers back.
- **The chip check** says OK. A first writing left single holes in the Mandelbrot's bulb of period 3 on the flat
  page, where its lift was nothing only to one part in a thousand million million; the map and the measurement
  found them, and it was mended before step 31 went to the artifact. The user answered the report on step 31 (next
  section).

## Comments of 2 January, on step 31

The user's message on the report of step 31, word for word. The move it asks for was done the same day. No step
was made for it. What was done stands under the message.

> ok I'm going to clear the context again, you've been veering off track lately. move steps 28-31 and 23-25 to the discarded section

Notes on it, not the user's words:

- **What it says.** Three things. The user is clearing the context: the next session starts from the files. The
  work has been veering off track lately. And seven steps go to the discarded attempts: 23, 24 and 25, and 28,
  29, 30 and 31.
- **Done about it, 2 January:** steps 23, 24, 25, 28, 29 and 31 stand with the discarded attempts, in the dropdown
  for the other steps and versions of Inflated on two pages, in the order of their numbers. Step 30 was there
  already. No program was changed and every one can still be picked. Do not move one back.
- **The working list now:** Inflated, Inflated on two pages, steps 3, 9, 10, 12, 18, 19, 22, 26 and 27 of its
  symmetrical version, and Inflated with a quarter-turned copy. Twelve entries.
- **What the user did not say:** what was off track, and since when. They were not asked. What the move itself
  shows: every step made after step 27 is gone, and of the steps between 22 and 27 only step 26 stays, the one the
  user called "a really good attempt".
- **A reading of "off track", not confirmed.** Steps 28 to 31 each took step 27's fold and added one more device
  to it for one fault (a further turn for the flecks, a fade for the side bodies, a third page for the skin, a
  lift for the waist), and each paid with another fault. The reports on them grew long. The brief asks for one
  elegant square, and for an understanding of why a behaviour emerges before it is changed.
- **Where step 27 stands, for the next step.** It has the whole pair on top of the Rabbit's middle body (xz 90)
  and round bulbs at the xz and yz places. Its known faults, each found after it was made: loose flecks in the air
  round Twisted and period 4; a second copy of a waist bulb above and below the flat page on the Rabbit and on
  Twisted (xy 90, which is yz 0); ragged bulbs with lines over the body on top of the Rabbit's two side bodies; a
  cloud for a c of period 5 or 6. Step 26 has neither of the first two and has a thin sliver at each yz 45 place.
- **The next step** goes under step 27 and is step 32: the numbers 28 to 31 are taken. Which of the open things
  the user wants taken on first was not said.

## Comments of 2 January, at the start of a new session

The user's first message of the session that followed, word for word. Step 32 was made for it. What was done
stands under the message.

> I just restarted the session since the previous agent was going in the wrong direction when solveing the
> problems. step 22 had stretched out bulbs while step 27 (while also being so much slower for some reason) has
> doubled bulbs and weird dust in some fractals, which all needs to be resolved (without messing up what is
> already good, like 27's vertical bulbs and 22's surface bulb distribution [roughly, I'm not saying it has to be
> exactly the same, but the good part is right now I seem to be able to zoom in forever which is good]). So keep
> going please to resovle the issues, it should be easy

Notes on it, not the user's words:

- **What it says.** Four faults and two things to keep. The faults: step 22's bulbs are stretched; step 27 is much
  slower; step 27 has doubled bulbs; step 27 has dust in some fractals. To keep: step 27's vertical bulbs, and
  roughly where step 22 has bulbs on the skin, with bulbs on bulbs as far as one zooms in. "The wrong direction"
  is read as what `CLAUDE.md` already said of steps 28 to 31: one more device on step 27's fold for each fault.
  The user did not say more.
- **Readings, not confirmed.** Doubled bulbs: the second copy of a waist bulb above and below the flat page, at
  the waist of the Rabbit's and Twisted's middle body (xy 90, which is yz 0), as the user named it on 2 January.
  Dust: the loose pieces in the air round Twisted and period 4. Vertical bulbs: the bulbs on top of a body
  (xz 90), on the Rabbit one bulb with a smaller one beside it.
- **Done about it, later on 2 January: step 32 in the tool, under step 27.** One square with no fold in it.
  `docs/img/step32-no-fold.jpg` shows steps 22, 27 and 32 side by side.
- **What the faults have in common.** What a body carries round its middle is decided by where the square sends
  the plane through 0 square to the line, and a copy made there is round only where the square stretches every
  way alike and by twice the distance from 0. Step 22 mixes the two pages' rules everywhere between the pages and
  stretches unevenly: ovals and dashes. Step 27 folds instead; its crease runs through the waist of a body, which
  copies a waist bulb above and below the flat page, and it lays the next body's flat page along that plane 70
  degrees round from its far end, past the far tips of Twisted's and period 4's arms: loose pieces.
- **What step 32 does.** Within 30 degrees of the flat page the square is the flat page's own round rule,
  untouched; within 30 degrees of the upright page the upright page's own. Between the two the one passes into
  the other smoothly, with no fold and no crease. A waist and a top of a body are then whole round copies of the
  far end of the next body, and the next body's flat page is never laid on farther than 53 degrees round.
- **What step 32 draws.** Rabbit: one pair of bulbs at the waist of the middle body and a row of small round
  bulbs along the flat page, nothing above or below them; on top of the middle body (xz 90) one bulb with a
  smaller one beside it. Rabbit standing: the same solid turned. Twisted and period 4: separate bodies with
  nothing loose (counted in one view: 0 and 1 loose pieces; step 27: 168 and 556). Basilica: the same left and
  right, the bulb on top whole, round bulbs in rows along the two pages and round the plane through 0 square to
  the line. San Marco: round bulbs of several sizes, and some crescents. Mandelbrot: the round heart and eight
  rows, less speckle than step 27, smooth at 3 rounds, no creases at 4; a bulb is a ball (period 3: 0.19 along
  the x axis and 0.18 round the heart).
- **The slowness.** Step 32 takes 218 operations a round, step 27 297 and step 22 224. About a fifth of step
  27's arithmetic had been worked out to be 1 or 0 at every round since step 22; step 32 leaves it out. On the
  processor here the Mandelbrot solid at 80 rounds is sharp in 41 s where step 27 takes 206 s. Not measured on the
  user's chip.
- **Not met: step 22's surface bulb distribution.** Step 32 has fewer bulbs on the skin between the pages than
  steps 22 and 27. Bulbs stand, round, along the two pages and along the plane through 0 square to the line next
  to the waist and the top, and on those bulbs again as far as one zooms in. Between these the skin carries a few
  flat marks (the Rabbit) or crescents (San Marco).
- **Why, and what comes next** (worked out on paper; the rules drawn that day agree). A square with no fold
  sends two directions to each direction. Taken over the whole skin it can stretch only half as much as round
  copies need, so it makes round bulbs on a part of the skin and flat ones, stretched ones or none on the rest,
  whatever is done between the pages. Round bulbs on the whole skin need a square that sends four directions to
  each direction. The squares here that do (step 30's third page is one) put two extra copies of the flat fractal
  into the air. The next step, 33, is to have the four and keep the two extra copies in the hidden numbers.
- **What kind of step it is.** It changes the square, so both pictures change. Step 22's reading of c is kept.
- **What is chosen in it.** Two things. The 30 degrees: wider lays more of the next body's pages onto a body,
  flatter the farther from a page, and from 32 degrees on it reaches period 4's far tip; with no sectors the skin
  between the pages is bare. And how much more the height grows between the pages, which is step 24's lift in
  another form: with none the band is back round the Mandelbrot heart, and the amount decides how thick a bulb of
  the Mandelbrot solid is round the heart.
- **Also not done.** A c in the bulbs next to the cusp, where five or six bodies meet at every meeting place, is
  a cloud, as in step 27 (none of the named sets lies there). In the map between two rows a short stub lies at
  the foot of each bulb of period 3. Bulbs on the skin of the Mandelbrot solid between the rows; Twisted's
  ridges; a frame not read from c.
- **The entry's switches:** no sectors, no extra growth of the height, no turn behind 0.
- **The chip check** says OK for step 32. The user has not looked at it yet.
