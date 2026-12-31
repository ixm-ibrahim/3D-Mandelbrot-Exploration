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
  user's yes, moved steps 5 to 8 to the discarded attempts. On 31 December it added step 10.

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
