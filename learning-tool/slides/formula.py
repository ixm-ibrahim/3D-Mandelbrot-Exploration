# -*- coding: utf-8 -*-
"""formula.py : part C's test (lie.py) as ONE FORMULA FOR SPACE: one step, repeated on the point itself.

The test of slides 7 and 8 looks up, for every bulb, its three lines (spine, arm, upright) and which bulb hangs on
which. The formula looks up no bulb. It stands on one fact of the flat formula:

    one step of z*z + c carries every bulb onto the next bulb of its chain, lines and all, one to one, except the
    MIDDLE bulb (the one that holds 0), which it folds double.

So every bulb's lines are the middle bulb's three lines taken back through the formula, and a point that is followed
forward comes to them by itself. Only the middle bulb's lines are named: the three lines through 0, the spine, the
arm across it, the upright. What says where they are comes from c alone, from the path of 0 under the flat formula:
the spine itself (spine), how far the arm reaches (arm_end) and how many bulbs meet at the root (meet). The same
count of bulbs meets at the arm's ends.

THE SPINE IS THE BULB'S OWN STRAIGHT LINE, AND IN THE PLANE IT IS BENT. Laid out as a round disc with its middle at
the disc's middle, the bulb has the disc's straight line to the root for its spine (the tool's spine, lines.py, is
the same line, found by warmth). It is a straight line of the plane only for a c on the real line. For a c that is
the centre of its bulb of the Mandelbrot set (0 comes back to 0: the Basilica, the Rabbit) it leaves 0 along
e = conj(D) / |D| and bends little (the Rabbit: 0.010 off that line at most). For a c off the centre it leaves 0 in
another direction and bends much: Twisted's leaves 0 at 133.17 degrees, where e points to 77.63 and the root lies
at 92.64, and it ends 0.35 off its own direction at 0. The formula folds about the spine as it is.

THE STEP for a point (z, h), z its flat place and h its height with its sign. x: how far along the spine z's nearest
place of the spine is from 0 (towards the root +). y: how far z is from the spine, to its left +. Where the spine is
straight that is z * conj(e) = x + iy. L: the spine's length from 0 to the root. A: how far the arm's end is from
the spine. q: how many bulbs meet at each end.

    1. LIE DOWN. The smallest of |x|, |y|, |h| says which of the middle bulb's three pages the point stands beside:
           |h| smallest : the flat page.     It stays.
           |y| smallest : the upright page.  A quarter about the spine:   (x, y, h) <- (x, -h, y)
           |x| smallest : the page across.   |y| >= |h|, a quarter about the arm:   (x, y, h) <- (h, y, -x)
                                             |h| >  |y|, about the upright and the spine: (x, y, h) <- (-y, -h, x)
       The point's new flat place is the spine's place x along it, and y to the left of it. Beside the page
       across the quarter is opened (opening, opened): the bulb half way round from the arm's end to the
       spine's end is put on the page's diagonal, where a quarter rotated as it is shows it twice. Beyond that
       bulb's place the opening follows the bulb's own spine (seam), so that the bulb stands along the
       diagonal: opened by one angle for every distance, its far end came twice, side by side.
       WHERE A QUARTER ENDS (partings, Piece, _kept_piece). From each of the middle bulb's four ends (the root,
       the far end, the arm's two ends) lines run out between the bulbs that meet there and cross no bulb. They
       part the plane into the middle bulb's own piece (the bulb with all that hangs on it between its ends) and
       what hangs on each end. A quarter is made where the point's own flat place, the place it is laid onto and
       the way to that place lie on the middle bulb's side: about the spine, beyond neither end of the spine;
       about the arm and the upright, beyond none of the four ends. And it is made only where the place it lays
       the point onto is measured back as that same place (SAME): where a spine winds into its root (Twisted) a
       place far to its side is nearer to another part of it.
       Where two bulbs meet at each end of a straight spine (the Basilica, San Marco) nothing hangs off the line:
       the quarter is made everywhere, and beyond an end it goes on into the bulb that stands in line (fold).
       A point that gets no quarter stays as it is: another bulb is under it, and step 2 takes it on.
       THE RULE BEFORE THIS ONE (ENDS = 'cone', fold): a quarter ended at straight lines 180/q degrees from its
       line, seen from the line's end. For q = 2 that is no end; for q = 3 and 4 the lines cut through what hangs
       on the middle bulb itself (the Rabbit's page across was a bare eight-sided shape). It is still the rule
       where the parting lines are not found. Folding everywhere instead was tried: the Rabbit's three pages are
       then whole copies of the flat page, and its skin is dust, because a quarter fits the flat part beside it
       only where the flat picture is the same on both sides of the line the quarter is made about.
    2. THE SQUARE OF THE SPHERE (sphere). With p*p = |z|^2 + h^2, the square of the point's distance from 0:
           w = z*z * p*p / (p*p + h*h)                     the point's distance from 0 is squared, and so is its
           k = 2 |h| |p| * p*p / (p*p + h*h)               direction: the directions from 0 are a sphere, the sphere
           z <- w + c,   h <- k                            is the plane of numbers closed by one point (straight up),
                                                           and a number of it goes to its square. k is a size.
       On the flat page it is z*z + c. A small round patch of a sphere round 0 lands as a round patch (VERSION 6,
       below; part B's step, version 1 to 5's, is `far`).
    3. STAND UP AGAIN, only a point that step 1 laid down about a straight spine or its arm beyond that line's
       end: (x', y', h') <- (x', h', -y'), a quarter back about the line step 2 has laid the spine and the arm
       onto. Steps 1 to 3 together are part B's step taken on the page the point stands beside instead of the flat
       page: the bulb in line has that page for its own upright page.

A point is kept if it never leaves the ball of radius BAIL. Step 1 is the test's "rotated a quarter about one of the
three lines and asked again", step 2 is "part B decides", one step of it at a time. On the flat page (h = 0) the
formula is z*z + c. For a c on the real line whose bulbs meet two at a time (the Basilica, San Marco) it is z*z + c
on the upright page as well, x + ih for z: that page is the flat page, place for place.

Measured with the rule before this one (ENDS = 'cone', OPEN = False): folded about the straight line along e, as
the formula was, Twisted and the test (lie.kept) share 0.557 of the places either keeps; about the straight line
along the spine's own direction at 0 (BENT = False), 0.625; about the spine, 0.739. The tool's two ways of rotating
(approaches 1 and 3) share 0.785 of what either keeps there.

VERSION 7 (version(7), the rule as it stands; version(6), version(5), version(4), version(3) and version(1) give the
rules as they were). Version 6 for every c that has no twist; for a c that has one, a weight. It is made for the
third of the five tests named under VERSION 6: Twisted, which is not its own mirror image in its spine.

    WHY VERSION 6 BROKE THERE. Round the spine lie the flat page's left half, the upright page's upper half, the
    flat page's right half and the upright page's lower half. The quarter turn lays the cell beside the upper half
    onto the right half. On that cell's wall to the right the point it lays a point onto is the point's own image
    in the flat page: the wall fits for every c. On its wall to the left it is the point's mirror image in the
    spine: the wall fits only if what is followed from there on is the mirror image of c's fractal.

    THE FAMILY (family). One round of z*z + c scales and turns what lies beside the cycle 0 is drawn to, by a
    number m (multiplier). Where m is not real c has a twist. c(w) is the c of the same bulb of the Mandelbrot set
    whose round has Re m + i w Im m: c at w = 1, its PARTNER at w = 0 (no twist), its TWIN at w = -1 (the twist the
    other way). Near the middle bulb the twin's fractal is the mirror image of c's in the partner's spine. One bulb
    alone, or dust: c(w) = Re c + i w Im c; the twin is the conjugate of c and the mirror image is exact.

    THE RULE (_kept_family). Step 1 is made about the partner's lines. A point carries a weight w, 1 at first.
    Where step 1 lays it down, w <- w * weigh(r), r = -y/h beside the upright page and x/h beside the page across:
    1 on the wall that fits, -1 on the wall that needs the mirror image, 0 on the page. Step 2 adds c(w). So a cell
    holds the whole family between its walls, and the pages show the partner's fractal. A point that is never laid
    down keeps w = 1: the flat page is c's own fractal.

    MEASURED (seams, on the partner's walls; version 6 on c's own walls in brackets): Twisted 0.030 (0.100), its
    worst wall 0.093 (0.486); half way to Twisted 0.015 (0.056); -0.08+0.70i 0.009 (0.055); -1+0.1i 0.007 (0.061);
    0.6i 0.000 (0.248); c = 0.2819+0.5301i 0.011 (0.011). What is left is that the twin is a mirror image only
    nearly: where three or more bulbs meet they stand in one order round the meeting place, and a mirror image has
    the other order (Twisted, within 0.3 of 0: 0.076 of the places of either belong to one alone; c against its
    own mirror image 0.326).

    WHAT IT COSTS. The upright page and the page across of a c with a twist show the partner's fractal and stand on
    the partner's spine, the straight line through 0 and the two roots; the tool's test stands them on c's own bent
    spine (for Twisted 40 degrees from it at 0), so against() no longer compares the same pages there (Twisted:
    0.285 and 0.514 for 0.701 and 0.672; in space the formula keeps 0.990 of the test's places and 1.7 times as
    many besides). A c whose fractal is dust and whose partner's is not keeps a body beside its standing pages,
    bounded where c(w) leaves the Mandelbrot set. Where c leaves a bulb off the real line the lines jump from that
    bulb's partner to the real line (test 4, still open). The Mandelbrot solid is still step 2 alone (test 5).

    TRIED FOR IT, NOT KEPT. A weight that only fades (1 on the flat page, 0 from the first wall on and wherever the
    point stands steeply at any later step; step 2 adds the partner's c + w (c - partner's c)): the walls fit as
    the partner's own do (Twisted 0.014), but every point off the flat page comes near a wall at some step, so the
    whole body is the partner's and c's fractal is left in a slit 0.03 high along the flat page. The weight above
    keeps c's body in the flat cells and changes it only where a point is laid down.

    BESIDE IT, FOR COMPARISON (unswirl.py; the page's Rule, unswirl warp). The one map of the plane that carries
    the partner's flat fractal onto c's, used at every height alike: (z, h) is kept where the partner's version 6
    keeps (W^-1(z), h). The flat page is c's own fractal, nothing is torn, and the cells fit as the partner's do
    (Twisted 0.012, its worst wall 0.050). But inside the bulbs that map stretches a small circle 16 to 1 for
    Twisted, and no map that takes the swirl out stretches less than 14 to 1: the partner's round bulbs come out
    as flat-topped terraces with fluted cliffs.

VERSION 6 (version(6)). Version 4's step 1, for every c, and a new step 2. It is made for the first of five tests, each of which
adds one thing to the one before: (1) the Basilica, its own mirror image in the spine and in the arm; (2) the Rabbit,
whose spine is not the real line; (3) Twisted, which is not its own mirror image in its spine; (4) any c, where the
solid must change without a jump as c enters the Mandelbrot set; (5) the Mandelbrot solid.

    STEP 2 IS THE SQUARE OF THE SPHERE (STEP = 'sphere'). z*z + c takes a small round patch of the flat page to a
    round patch. Part B's step (far) does not do that off the page: it takes the height to |h| (2|z| + |h|), so
    beside the height's own scale, 2|z| + 2|h|, it shears (the height changes by 2|h| for each step outwards), and
    a ball at the edge of the flat cell (35 degrees above the plane) lands 3.0 times as long as it is thick.
    Version 5 set the length right and left the direction. The sphere's square has one scale along the line from
    0, 2|p|, and one scale for every direction across it, 2|p| cos t / (2 - cos^2 t), t the angle above the plane:
    equal on the plane, 0.61 of the first at 35 degrees, with no shear. Measured on the Basilica's skin between
    its pages (smear: 2 500 places; the largest over the smallest factor by which six steps together scale a small
    round patch of the skin): 1.12 (nine in ten below 1.22), where version 5 has 1.18 (1.30) and versions 1 to 4
    1.34 (1.69); for a small ball, 1.54, 1.47 and 2.04. For c = 0 the solid is the ball of radius 1 with the
    quarters made (of 200 000 points none kept outside it, none lost within 0.999).

    A QUARTER FOR EVERY c AGAIN (LONE = 'fold'). Version 5 left step 1 out for a c with one bulb alone and for
    dust. That removed the flat faces of such a c off the real line, and with them every bulb off the flat page,
    and it made the solid jump where c enters a bulb of the set (test 4). Version 1's rule is back: such a c is
    folded about the real line, everywhere. Its flat faces off the real line are test 3's fault, below.

    A QUARTER BESIDE THE UPRIGHT'S END (TOP, test 2). Where the spine is bent a quarter ends at the parting lines
    (WHERE A QUARTER ENDS). Above the upright's end, where the upright page and the page across meet (|x| = |y|),
    the cell beside the upright page made its quarter (its place on the spine lies beyond no end of the spine)
    and the cell beside the page across did not (the place it is laid onto, h along the spine, lies beyond the
    arm's end). The two cells kept different bodies: a slab with flat faces on |x| = |y| above the Rabbit's top.
    Beside the page across, nearer the upright than the arm, only the point's own flat place must now lie beyond
    no end. Of the kept points on those two planes one side alone kept 0.036 and 0.040 for the Rabbit; it keeps
    0.019 and 0.002 (all eight planes: 0.012 before, 0.007 now).

    WHAT NO STEP OF THIS KIND CAN DO (tests 3 and 4). Round the spine the image of a point turns with the point
    (one degree for one degree) wherever the step keeps round bulbs round. The flat page's left half goes to one
    side of the spine's image and its right half to the other, 180 degrees apart, and the upright page must go to
    one of those two. So in one of the two quarters between the flat page and the upright page the image has 180
    degrees to turn while the point turns 90: it jumps (a flat face, as here), or it turns twice as fast (every
    bulb of that quarter half as thick as it is long, and half as thick again at each return to the spine). A step
    that does neither and leaves the flat page alone makes no quarter at all: the upright page then carries no
    bulbs. A fractal that is its own mirror image in the spine escapes this, because the two sides are one picture.
    The height of each flat face is the difference between the fractal's two sides, no more.

VERSION 5 (version(5)). Version 4 with one change to step 2 and one to step 1.

    STEP 2'S POINT IS GIVEN THE LENGTH |p|*|p| (ROUND). Part B's step takes the height to |h| (2|z| + |h|), and
    |z|^2 + |h| (2|z| + |h|) = (|z| + |h|)^2: the step squares |z| + |h|, not the distance from 0. For c = 0 it
    keeps |z| + |h| <= 1, two cones base to base, and step 1 turned that body onto the three pages: pieces of three
    such bodies that meet in creases. Every bulb's body had that pointed shape. Now the point part B's step gives
    is moved along its line through 0 until it is |z|^2 + h^2 from 0. For c = 0 the solid is the ball of radius 1
    (of 200 000 points of the cube 2.6 wide none is kept outside it and none within 0.999 of 0 is lost; version 4
    kept 37 639 of them, the ball 47 640). The flat page is z*z + c as before, place for place. The direction is
    part B's, so a point high over the plane still goes up and leaves. (Tried in its place, STEP = 'ball': the
    square of |z| + ih in the upright half plane over z, the step of the usual bulb in space. A point that is
    higher than it is far from the upright comes down again on the other side: spikes on the Rabbit, a cloud of
    dust for Twisted.)

    NO LINES, NO QUARTER (LONE = 'none'). The spine and the arm end where the next bulbs of the middle bulb's chain
    hang. A c whose middle bulb is alone (a cycle of 1: the heart of the Mandelbrot set) has no chain, and a c
    whose fractal is dust (0 leaves: period 0) has no bulb. Versions 1 to 4 made a quarter everywhere about the
    real line for the first and kept nothing to speak of for the second. Off the real line the first is not its
    own mirror image in that line, so the cells of step 1 did not fit, and each misfit is a flat face (seams: of
    the points either side keeps on a plane two cells share, the share one side alone keeps): c = 0.3i 0.042 on
    three of the eight planes, c = 0.2+0.3i 0.077 to 0.170, c = 0.6i 0.615 to 0.680. Now step 1 is left out for
    such a c: 0.000, 0.000, 0.006. What it costs: for a real c with one bulb alone the upright page is no longer
    the flat page's copy, and the solid jumps where c leaves the heart (the quarters appear with the chain).

    Measured. The planes two cells share (seams), all eight together, version 5 for version 4: the Basilica 0.000
    for 0.001, the Rabbit 0.007 for 0.007, c = 0.2819+0.5301i 0.011 for 0.010, half way to Twisted 0.048 for
    0.045, Twisted 0.084 for 0.084, c = -0.08+0.70i 0.051 for 0.076. The three planes that do not fit (WHERE THE
    SOLID BREAKS, below): the Rabbit 0.012 to 0.025, Twisted 0.172 to 0.448. Against the test (against,
    against_space): the pages stand as they did (the Basilica 0.992, 0.965, 0.948; the Rabbit 0.981, 0.944, 0.915;
    Twisted 0.935, 0.741, 0.700), and space falls: the Basilica 0.660 for 0.841, the Rabbit 0.700 for 0.875,
    Twisted 0.648 for 0.689. The test's bodies are the cones: the formula keeps 0.995, 0.987 and 0.894 of the
    test's places, and besides them 0.509, 0.410 and 0.379 of the test's volume, the round of each body.

    THE MANDELBROT SOLID (mandel). A point (x + iy, h) of space is taken as c, and 0 is followed by step 2 alone,
    the height keeping its sign: z <- w + (x + iy), h <- k + h. The point is kept if 0 never leaves. No quarter is
    made: the lines of step 1 belong to one c's middle bulb, and here every point has its own c. Its flat page is
    the Mandelbrot set.

VERSION 4 (version(4)). Version 1
showed one fault: the page across of a c off the centre of its bulb was cut off flat along its diagonals (Twisted).
Version 4 is version 1 with two changes, one to each step.

    BOTH CELLS OF THE PAGE ACROSS LAY A POINT ONTO THE SAME SIDE OF THE ARM (SIDE = -1). The two cells meet on the
    page's diagonals, |y| = |h|. Version 1's quarters gave (h, h, -x) and (h, -h, -x) there: a place and its mirror
    image in the spine, one shape only where the fractal is its own mirror image. Now they give (h, h, -x) and
    (-h, -h, x): a place and its partner through 0, at heights of one size. z*z + c takes a place and its partner
    to one place, for every c.

    AFTER STEP 2 THE HEIGHT IS A SIZE (SIZE): h <- |h| (2|z| + |h|). Version 1 kept h's sign through step 2. Two
    points that step 1 and step 2 bring to one place at heights +h and -h then took different quarters at their
    next turn, (x, -h, y) and (x, h, y), the two sides of the spine: the solid broke on planes where step 1 itself
    fits, and the first change alone took Twisted's eight planes from 0.243 to 0.199 only (seams). With a size the
    two are one point from step 2 on, and the solid is its own image under (z, h) -> (-z, -h) for every c (of
    200 000 points round Twisted's middle bulb, and round the Rabbit's, none differs from its partner; with
    version 1 4955 points did, of 15161 kept round Twisted, and 367 of 35834 round the Rabbit).

    Measured (seams: of the points either side keeps on a plane two cells share, the share one side alone keeps;
    0.002 is the width of eps). The page across's two diagonals: 0.000 and 0.000 for every c, where version 1 had
    0.018 (the Rabbit), 0.034 (c = 0.2819+0.5301i), 0.088 (half way to Twisted), 0.221 (Twisted), 0.111
    (c = -0.08+0.70i). Of the other six planes three fit as well now (0.000 to 0.014) and three do not: one about
    each of the three lines (WHERE THE SOLID BREAKS, below). All eight together: the Rabbit 0.007 for 0.017,
    c = 0.2819+0.5301i 0.010 for 0.030, half way 0.045 for 0.094, Twisted 0.084 for 0.243, c = -0.08+0.70i 0.076
    for 0.125. A c on the real line is its own mirror image in every line: the Basilica is the same solid, place
    for place.
    What it changes (a cut 1.2 wide, 200 by 200 places; the upright page, the page across): the Basilica 0 and 0
    of the places, the Rabbit 0.000 and 0.007, c = 0.2819+0.5301i 0.000 and 0.008, half way 0.005 and 0.022,
    Twisted 0.011 and 0.040. Against the test (against, against_space): the Basilica as it was; the Rabbit's page
    across 0.949 for 0.950, space 0.875 for 0.876; Twisted's upright page 0.767 for 0.709, its page across 0.695
    for 0.715, space 0.689 for 0.681 (it keeps 0.825 of the test's places for 0.864, and besides them 0.197 of the
    test's volume for 0.269).

    TRIED BETWEEN VERSION 1 AND THIS, measured on each rule's own walls (walls: of the pairs of points 0.004 apart
    that lie in two cells, the share of which one alone is kept; for half way, Twisted, c = -0.08+0.70i; a wall
    that fits reads 0.036, 0.085, 0.025, the skin itself). Version 1: 0.097, 0.248, 0.119. This rule: 0.065,
    0.146, 0.068.
        version 3 (version(3))       the page across through the arm as it lies and straight up, turned in the arm's
                                     own frame, opened from the arm, SIDE = -1: 0.104, 0.220, 0.098 (with the height
                                     a size 0.107, 0.246, 0.096). Opened by 17 and 23 degrees, Twisted's page across
                                     lost its straight cuts and its bulbs. On the upright it showed the arm's end
                                     where the upright page shows bare skin.
        the leaning page             the page across through the arm's end as the flat page shows it and as the
        (ACROSS = 'ends')            upright page shows it, each cell turned by the angle between the pages (no
                                     length changes): 0.114, 0.151, 0.125; with the height a size 0.048, 0.088,
                                     0.054, the least of all. It breaks least because it has least to break:
                                     Twisted's solid is broad smooth faces with few bulbs (solid).
        the spine and the arm as     the place measured along the spine and along the arm, the square rule on
        the frame (ACROSS =          those two numbers: 0.132, 0.176, 0.146 (with the height a size 0.105, 0.161, 0.108). The
        'oblique')                   standing pages are sheared pictures, streaked where no quarter is made.
        version 2 (formula2.py)      withdrawn: a closed form in place of the tables, with a mirror for the turn.
                                     The mirror doubles every bulb off a fold line. With turns, one side and the
                                     arm's ends for the page across, the closed form gives the centres' pages with
                                     fuller bulbs than these tables do, and falls apart off the centre, where its
                                     heights are scaled by a map that is right only near the spine.

WHERE THE SOLID BREAKS, FOR EVERY c (seams, faces, walls). A quarter fits the flat part beside it where the solid
over the flat page's left half is the mirror image, in the spine, of the solid over its right half. For a c on the
real line it is. For any other c it is not, and the solid breaks off in a flat face on one of the two planes that
the quarter's cell shares with the flat cell; on the other it fits. The same holds about the arm and about the
upright: three planes of the eight break, and on those three, of the points either side keeps, one side alone keeps
0.013 to 0.028 for the Rabbit, 0.030 to 0.048 for the centre Twisted's c belongs to, 0.154 to 0.192 half way,
0.243 to 0.468 for Twisted. Laying the point down by a mirror instead of a turn (FOLD = 'mirror', _laid) closes
those planes for every c and opens the pages: the two faces of a page are then different pictures. Neither is a
fault of the measure: the break is the fractal's own handedness and can be moved, not removed, by any step 1 that
leaves the flat page alone and lays every other point onto it (seams has the reason and what was tried).

What was tried besides (STEPS): 'top', 'side', 'near' (part B's other heights), 'ball' (squared about the upright:
the angle above the plane doubled as well) and `three` (no fold: the point is squared about the line it stands
beside; it puts the Rabbit's top pair of bulbs into the page across, not the upright page).

    import formula as FM
    FM.spine(c), FM.spine_dir(c), FM.root(c), FM.arm_end(c), FM.meet(c)   # the spine, its direction at 0, the root, the arm's reach, how many bulbs meet: from c alone
    FM.partings(c), FM.opening(c)        # the lines that part the middle bulb from what hangs on its ends; by how much the page across is opened
    FM.arm_angle(c), FM.version(1)       # where the arm lies, in degrees from the spine; the rule as version 1 had it (version(6): back)
    FM.kept(c, X, Y, H)                  # points of space (the fractal's own plane, heights) -> kept
    FM.cut(c, 'yz')                      # a cut through the middle bulb's middle, in the frame of e
    FM.against(k), FM.against_space(k)   # the formula against the test (lie.kept): the three pages, the whole solid
    FM.seams(c), FM.faces(c)             # where step 1 breaks: on the planes its cells share, and between the two faces of a page
    FM.walls(c)                          # the same on the rule's own walls, whatever the page across is (ACROSS)

    python slides/formula.py             prints both for each fractal and draws looks/formula_*.png (minutes: the
                                         test's tables are made first)
    python slides/formula.py --solid     the shaded pictures of the whole shapes as well
    python slides/formula.py --seams     how well the cells of step 1 fit each other, and the two faces of each page, for the turn and for the mirror
    python slides/formula.py --all       part B's other heights and the step squared about the upright as well
"""
import os, sys, math, time
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LOOKS = os.path.join(HERE, 'looks')
BAIL = 4.0                           # a point further than this from 0 has left
ROUNDS = 80                          # steps a point is followed
FOLD = 'turn'                        # how step 1 lays a point down: 'turn' (a quarter turn, the rule), or what was tried: 'mirror' (the mirror in the plane a cell shares with the next: _laid, seams)
UP, ARM, SIDE = 1, 1, -1             # the three signs u, t, s of the quarter turn (which side of a line goes up). Version 1 had SIDE = 1: beside the page
                                     # across a point near the arm and a point near the upright were then laid onto the two sides of the arm (version)
SIZE = True                          # after step 2 the height is a size, never negative (the rule); False: it keeps the sign it had (versions 1 to 3)
ROUND = False                        # (version 5, with STEP = 'far') step 2's point is given the length |p|*|p|, the square of how far the point was from 0 (version 5: c = 0 is a ball);
                                     # False: part B's step as it is (versions 1 to 4: |z| + |h| is squared, c = 0 is two cones base to base)
LONE = 'fold'                        # a c with one bulb alone (a cycle of 1) or with no cycle (0 leaves): 'none' (no quarter is made: the bulb has no ends and
                                     # hangs on no bulb, so nothing is to stand up; version 5), 'fold' (the rule: a quarter everywhere about the real line,
                                     # the line straight up and the line across: versions 1 to 4 and 6; off the real line the solid breaks on flat faces)
ACROSS = 'square'                    # the page across: 'square' (square to the spine: the rule, and version 1's), or what was tried: 'arm' (through the
                                     # arm as it lies and straight up: version 3), 'ends' (through the arm's end as the flat page and as the upright page
                                     # show it: the page leans), 'oblique' (the place measured along the spine and along the arm)
OPEN_CUT = 15.0                      # ('ends', 'oblique') a sector of the page across is opened onto its half-way bulb in full where that takes less
                                     # than this many degrees, less beyond it, and not at all from twice as many
FRACTALS = {0: ('Basilica', complex(-1.0, 0.0)), 1: ('Rabbit', complex(-.122561, .744862)), 3: ('Twisted', complex(.255, .555))}


# ------------------------------------------------------------------------------------------------ e from c
def period(c, most=64, tol=1e-6):
    """the length of the cycle 0 is drawn to (0: 0 leaves, or is drawn to no cycle of at most `most` points). On the
    edge between two bulbs of the set (San Marco, c = -0.75) 0 creeps to its cycle and never settles within tol:
    there the path is followed fifty times longer, and the length is the first p after which 0 is back a hundred
    times nearer than after any shorter count. A cycle that 0 lands ON but that drives everything beside it away
    (_draws: a dendrite, c = i) is no cycle 0 is drawn to: the fractal has no bulb, and the answer is 0."""
    c = complex(c); z = 0j
    if c in _PERIOD: return _PERIOD[c]
    for _ in range(4000):
        z = z * z + c
        if abs(z) > 4: _PERIOD[c] = 0; return 0
    w = z
    for p in range(1, most + 1):
        w = w * w + c
        if abs(w - z) < tol: _PERIOD[c] = p if _draws(c, z, p) else 0; return _PERIOD[c]
    for _ in range(200000): z = z * z + c
    w = z; least = np.inf; _PERIOD[c] = 0
    for p in range(1, most + 1):
        w = w * w + c; d = abs(w - z)
        if d < 1e-4 and d < 1e-2 * least: _PERIOD[c] = p if _draws(c, z, p) else 0; break
        least = min(least, d)
    return _PERIOD[c]



def _draws(c, z, p):
    """the cycle of p points through z draws what lies beside it: its multiplier, 2z * 2z' * ... round the cycle,
    is no larger than 1. Where c is the tip or a branch point of a dendrite of the set (c = i: 0 -> i -> -1+i ->
    -i -> -1+i ...) 0 lands on a cycle whose multiplier is larger (4 + 4i): no bulb holds it, and the fractal has
    no lines. Before this was asked such a c was given the lines of a bulb that is not there."""
    m = 1 + 0j
    for _ in range(p): m *= 2 * z; z = z * z + c
    return abs(m) <= 1.001


_PERIOD = {}


def spine_dir(c):
    """the direction of the middle bulb's spine at 0, from c alone. One round of the cycle (p steps) is, near 0,
    z -> z_p + D z*z with D = 2 z_1 * 2 z_2 * ... * 2 z_(p-1) (z_j: 0 after j steps). Where 0 comes back to 0
    (z_p = 0: c the centre of its bulb of the set) a direction e is kept by the round if D e*e points along e:
    e = conj(D) / |D|. Where it does not, the spine leaves 0 in another direction, which spine() finds: Twisted
    133.17 degrees (the tool's spine: 133.00), where conj(D) points to 77.63."""
    c = complex(c); p = period(c)
    if p <= 1: return 1 + 0j
    if spine(c) is not None: return _SPINE[c][1]
    z = c; D = 1 + 0j
    for _ in range(1, p): D *= 2 * z; z = z * z + c
    return D.conjugate() / abs(D)


def _round(c, p, w):
    """one round of the cycle from w, and how much it stretches there -> (f^p(w), its derivative)"""
    v = w; d = 1 + 0j
    for _ in range(p): d *= 2 * v; v = v * v + c
    return v, d


def _round2(c, p, w):
    """one round of the cycle from w -> (f^p(w), its derivative, its second derivative)"""
    v = w; d = 1 + 0j; dd = 0j
    for _ in range(p): dd = 2 * d * d + 2 * v * dd; d *= 2 * v; v = v * v + c
    return v, d, dd


def _newton(c, p, w, most=80, tol=1e-14):
    """Newton's method for f^p(w) = w from w -> the answer it settles near (None: it settles on none)"""
    for _ in range(most):
        v, d = _round(c, p, w)
        if d == 1 or not np.isfinite(abs(v)): break
        w, was = w - (v - w) / (d - 1), w
        if abs(w - was) < tol: break
    v, d = _round(c, p, w)
    return complex(w) if np.isfinite(abs(v)) and abs(v - w) < 1e-6 else None


def root(c):
    """the middle bulb's root (where its spine ends, the internal ray 0). The round of the cycle (p steps) leaves it
    where it is, f^p(w) = w, and it does not draw its neighbourhood in. Newton's method is started from e / |D|
    (where the round's first part D z*z alone has the root) and from 30 places along e; of the answers that are
    not drawing in and lie within 45 degrees of e, the root is the one nearest 0. (Started from e / |D| alone,
    Newton's method lands on the bulb's own drawing-in point when c is near the edge of its bulb of the set:
    c = -0.76 gave -0.6, the root is -0.505.) Where bulbs meet at the root it goes round in fewer steps than
    the bulb; asked that way it is a plain answer, found to the last digit also where the bulbs only touch
    (San Marco, c = -0.75), which the round of p steps cannot give."""
    c = complex(c); p = period(c)
    if p <= 1: return complex(0.5 - np.sqrt(0.25 - c + 0j))         # (one bulb alone: the place the flat formula leaves where it is)
    if c in _ROOT: return _ROOT[c]
    z = c; D = 1 + 0j
    for _ in range(1, p): D *= 2 * z; z = z * z + c
    e = D.conjugate() / abs(D); found = []
    for t in [1.0 / abs(D)] + list(np.linspace(0.05, 1.5, 30)):
        w = _newton(c, p, t * e)
        if w is None: continue
        for m in range(1, p):
            if p % m or abs(_round(c, m, w)[0] - w) > 1e-2: continue
            w = _newton(c, m, w) or w; break
        if abs(_round(c, p, w)[1]) < 1 - 1e-6: continue             # the bulb's own drawing-in point
        if (w * e.conjugate()).real < abs(w) * math.cos(math.pi / 4): continue
        found.append(w)
    _ROOT[c] = min(found, key=abs) if found else complex(e / abs(D)); return _ROOT[c]


_ROOT = {}


def meet(c):
    """how many bulbs of the cycle meet at the middle bulb's root: the cycle's length over the root's own (the
    Basilica 2, the Rabbit 3, Twisted 4; 1 where the middle bulb hangs on nothing of its cycle)"""
    c = complex(c); p = period(c); w = root(c); v = w
    for m in range(1, p + 1):
        v = v * v + c
        if abs(v - w) < 1e-9: return p // m
    return 1


def arm_end(c):
    """how far the middle bulb's arm reaches from 0 (its internal rays 1/4 and 3/4, across the spine at 0). The round
    of the cycle takes the arm's ends to the spine's far end, f^p(w) = -root. Newton's method is started from
    i e sqrt(L / |D|) (where the round's first part D z*z alone has the end) and from 40 places along i e; of the
    answers within 45 degrees of the arm, the end is the one nearest 0. The same q bulbs meet there as at the
    root: the round lays the end's neighbourhood onto the root's without folding it."""
    c = complex(c); p = period(c)
    if p <= 1: return np.inf
    if c in _ARM: return _ARM[c]
    _ARM[c] = abs(arm_place(c) or np.inf); return _ARM[c]


def arm_place(c):
    """the end of the middle bulb's arm as a place (None: none found), see arm_end"""
    c = complex(c); p = period(c)
    r = root(c); z = c; D = 1 + 0j
    for _ in range(1, p): D *= 2 * z; z = z * z + c
    e = D.conjugate() / abs(D); found = []
    for t in [math.sqrt(abs(r) / abs(D))] + list(np.linspace(0.03, 1.5, 40)):
        w = 1j * e * t
        for _ in range(80):
            v, d = _round(c, p, w)
            if d == 0 or not np.isfinite(abs(v)): break
            w, was = w - (v + r) / d, w
            if abs(w - was) < 1e-14: break
        v, d = _round(c, p, w)
        if not np.isfinite(abs(v)) or abs(v + r) > 1e-9: continue
        if abs((w * (1j * e).conjugate()).real) < abs(w) * math.cos(math.pi / 4): continue
        found.append(w)
    return min(found, key=abs) if found else None


_ARM = {}
ARM_END = 'line'                     # where the quarters about the arm and the upright end: 'line' (the rule of fold), or one that was tried: 'none', 'slab', 'cone', 'place'
BENT = True                          # the fold is made about the bent spine where the spine is bent (chart); False: about the straight line along spine_dir
BEYOND_BENT = 'nothing'              # the same where the spine is bent: 'nothing' (no quarter beyond any end, the upright's too), or one that was tried: 'none' (the upright's quarter goes on)
BEYOND = 'up'                        # the spine and the arm beyond their ends, in the bulb in line: 'up' (the rule of fold), or one that was tried: 'none' (no quarter), 'stay' (the point stays down)


# ------------------------------------------------------------------------------------------------ the bent spine
def _mob(M, u): return (M[0, 0] * u + M[0, 1]) / (M[1, 0] * u + M[1, 1])


def _to0(a, one):
    """the turn of the round disc onto itself that takes a to its middle and `one` to 1, as a matrix"""
    M = np.array([[1, -a], [-a.conjugate(), 1]], complex); k = 1 / _mob(M, one); return np.array([[k, -k * a], [-a.conjugate(), 1]], complex)


def drawn(c):
    """the middle bulb's drawing-in point (the point of the cycle 0 is drawn to that lies in the middle bulb) and how
    much one round draws in there, mu (0 where c is the centre of its bulb of the set, 1 in size on that bulb's edge)"""
    c = complex(c); p = period(c); z = 0j
    for _ in range(4000 * max(p, 1)): z = z * z + c
    best = None
    for _ in range(max(p, 1)):
        w = _newton(c, p, z) if p else None; w = z if w is None or abs(w - z) > 1e-2 else w
        if best is None or abs(w) < abs(best): best = w
        z = z * z + c
    return best, (_round(c, p, best)[1] if p else 0j)


def _layout(c, p, D, r, z0, mu, drho=0.1, eps=0.02):
    """the middle bulb's spine from 0 to the root, and its direction at 0 -> (places, direction).

    THE BULB AS A ROUND DISC. The bulb is laid out as a round disc, its middle 0 at the disc's middle and its root
    at 1. F lays the disc onto the bulb. The spine is the disc's straight line from -1 to 1: the places F(t), t
    from 0 to 1, and the same through 0 (F is odd: the round does not tell z from -z). On the disc one round is
        b(w) = M(w*w),   M a turn of the disc onto itself,   F(b(w)) = round(F(w)).
    M is named by mu alone: b is the round's model u (u + mu) / (1 + conj(mu) u) seen from its folding point,
    turned to have its place that stays, on the edge, at 1. For a centre (mu = 0) b(w) = w*w.

    F NEXT TO THE DRAWING-IN POINT. Disc and plane are both drawn in by mu there (w0 on the disc, z0 in the plane),
    so the path of 0 in the plane over the path of 0 on the disc gives how F stretches there, F1, and the rule
    above, taken twice over at w0, how it bends, F2. Where c is the centre or next to it (w0 within 0.001 of the
    disc's middle) F is read off at the middle instead: there the round is D z*z and b is M'(0) w*w, so F
    stretches by M'(0) / D, and it does not bend (it is odd). For a centre that is 1 / D.

    F ON THE STRAIGHT LINE. A place t of the line is taken round after round on the disc until it lies next to w0
    (within eps, as the disc measures; n rounds). There F is known. F(t) is the place of the plane the same n
    rounds take there: Newton's method, started from the place found for the t before (the first from 0 along
    the direction the fold at 0 gives). t goes out by steps of drho as the disc measures, until F(t) is at the
    root: the disc's last hair's breadth is most of the way in the plane (Twisted: the last 0.08 of the spine is
    the disc's last millionth), so t is kept as 1 - t."""
    if abs(mu) < 1e-12: M = np.eye(2, dtype=complex); w0 = 0j
    else:
        uc = -mu / (1 + math.sqrt(1 - abs(mu) ** 2)); ur = (1 - mu) / (1 - mu.conjugate()); vb = uc * (uc + mu) / (1 + mu.conjugate() * uc)
        T0 = _to0(uc, ur); M = T0 @ np.linalg.inv(_to0(vb, ur)); w0 = _mob(T0, 0j)
    al, be, ga, de = M.ravel(); det = al * de - be * ga
    b = lambda w: (al * w * w + be) / (ga * w * w + de); db = lambda w: det / (ga * w * w + de) ** 2 * 2 * w
    ddb = lambda w: -8 * ga * det * w * w / (ga * w * w + de) ** 3 + 2 * det / (ga * w * w + de) ** 2
    if abs(w0) < 1e-3: w0 = z0 = 0j; G1 = F0 = det / (de * de) / D; G2 = 0j     # read off at the middle
    else:
        V = [0j]; A = [0j]                                                    # the path of 0: in the plane, on the disc
        while abs((A[-1] - w0) / (1 - w0.conjugate() * A[-1])) > 1e-3 and len(A) < 200000: V.append(_round(c, p, V[-1])[0]); A.append(b(A[-1]))
        rho = (V[-1] - z0) / (A[-1] - w0); v2 = _round(c, p, V[-1])[0]; a2 = b(A[-1])
        F1 = ((v2 - z0) / (a2 - w0) - mu * rho) / (1 - mu) if abs(a2 - w0) > 1e-10 else rho
        F2 = (_round2(c, p, z0)[2] * F1 * F1 - F1 * ddb(w0)) / (mu * mu - mu)
        Fa = F1 + F2 * (A[-1] - w0)                                           # how F stretches where 0 first comes to, b(0)
        for j in range(len(A) - 2, 0, -1): Fa = Fa * db(A[j]) / _round(c, p, V[j])[1]
        g = 1 - abs(w0) ** 2; G1 = F1 * g; G2 = g * (F2 * g - 2 * w0.conjugate() * F1)
        F0 = np.sqrt(Fa * det / (de * de) / D)                                # the fold at 0: round = D z*z, b = M'(0) w*w
        if (F0 * r.conjugate()).real < 0: F0 = -F0
    near = lambda w: (w - w0) / (1 - w0.conjugate() * w)                      # the disc seen from where F is read off

    def where(sig):
        """the disc's place 1 - sig, n rounds on -> (n, the place of the plane F has for it there)"""
        n = 0; w = 1 - sig
        while abs(near(w)) > eps and n < 100000: sig = (al - ga) * sig * (2 - sig) / (ga * (1 - sig) ** 2 + de); w = 1 - sig; n += 1
        s = near(w); return n, z0 + G1 * s + G2 * s * s / 2

    pts = [0j]; rho = 0.0
    while len(pts) < 3000:
        rho += drho; sig = 2 / (math.exp(rho) + 1); n, tg = where(sig); z = F0 * (1 - sig) if len(pts) == 1 else 2 * pts[-1] - pts[-2]
        for _ in range(60):
            v = z; d = 1 + 0j
            for _ in range(n * p): d *= 2 * v; v = v * v + c
            if d == 0 or not np.isfinite(abs(v)): break
            z, was = z - (v - tg) / d, z
            if abs(z - was) < 1e-13: break
        pts.append(z)
        if abs(z - r) < 2e-3 or abs(z + r) < 2e-3: break
    pts = np.array(pts)
    if abs(pts[-1] + r) < abs(pts[-1] - r): pts = -pts; F0 = -F0                # (the other half was followed)
    return pts, F0


def spine(c):
    """the middle bulb's spine from 0 to its root as places of the plane, from c alone (None: the straight line along
    e: c on the real line, or no chain of bulbs). The spine is the middle bulb's own straight line: the bulb laid
    out as a round disc, the middle at the disc's middle, it is the disc's straight line to the root (_layout). In
    the plane it is bent, a little where c is the centre of its bulb of the set (the Rabbit: 0.010 off the straight
    line along e at most) and much where it is not (Twisted: 0.35). Its other half is this half through 0.

    Where c lies on the edge of its bulb of the set (one round draws in by less than 1 in 200) the bulb has no
    drawing-in point to start from. There the path of 0 itself runs along the spine to the root: the places 0
    comes to, round after round, and then the root.

    Checked against the spine the tool draws by warmth (lines.py), for three fractals whose c is off the centre.
    The furthest a place of one spine lies from the other: Twisted 0.0002, c = 0.26845+0.54255i 0.0009,
    c = -0.1+0.75i 0.0001 (the bulbs are 1.1 long)."""
    c = complex(c)
    if c in _SPINE: return _SPINE[c][0]
    p = period(c); out = (None, None)
    if p > 1 and abs(c.imag) > 1e-12:
        z = c; D = 1 + 0j
        for _ in range(1, p): D *= 2 * z; z = z * z + c
        r = root(c); v = z; z0, mu = drawn(c)
        if abs(mu) < 0.995: out = _layout(c, p, D, r, z0, mu)
        else:
            pts = [0j, v]
            for _ in range(600):
                w = _round(c, p, pts[-1])[0]
                if abs(w - r) >= abs(pts[-1] - r) or abs(w - r) < 2e-3: break
                pts.append(w)
            out = (np.array(pts[:1] + pts[1::max(1, len(pts) // 60)] + [r]), v / abs(v))
        out = (out[0], complex(out[1] / abs(out[1])))
    _SPINE[c] = out; return out[0]


_SPINE = {}


class Chart:
    """the places beside a bent spine: how far along it and how far to its left. The spine is drawn through the
    places of spine(c), on to the root, and through 0 to the far end."""
    def __init__(self, c, pts=None, step=0.002):
        from scipy.interpolate import CubicSpline
        from scipy.spatial import cKDTree
        c = complex(c); P = np.asarray(spine(c) if pts is None else pts, complex); r = root(c); P = np.r_[P[np.abs(P - r) > 2e-3], r]
        Q = np.r_[-P[:0:-1], P]; t = np.r_[0.0, np.cumsum(np.abs(np.diff(Q)))]; cs = CubicSpline(t, np.c_[Q.real, Q.imag])
        z = cs(np.linspace(0, t[-1], int(t[-1] / (step / 4)) + 1)); z = z[:, 0] + 1j * z[:, 1]; s = np.r_[0.0, np.cumsum(np.abs(np.diff(z)))]
        self.long = s[-1]; self.half = self.long / 2; self.s = np.linspace(0, self.long, int(self.long / step) + 1)
        self.z = np.interp(self.s, s, z.real) + 1j * np.interp(self.s, s, z.imag); self.kd = cKDTree(np.c_[self.z.real, self.z.imag])

    def of(self, p):
        """-> (x: how far along the spine from 0, towards the root +; y: how far to the left of it; ok: not beyond an end)"""
        zz, s = self.z, self.s; flat = np.asarray(p, complex).ravel(); _, i = self.kd.query(np.c_[flat.real, flat.imag]); n = len(zz)
        best = np.full(len(flat), np.inf); bs = np.zeros(len(flat)); bd = np.zeros(len(flat))
        for a in (np.maximum(i - 1, 0), np.minimum(i, n - 2)):
            e = zz[a + 1] - zz[a]; t = np.clip(((flat - zz[a]) * np.conj(e)).real / np.abs(e) ** 2, 0, 1); off = flat - zz[a] - t * e; dist = np.abs(off); better = dist < best
            best = np.where(better, dist, best); bs = np.where(better, s[a] + t * (s[a + 1] - s[a]), bs); bd = np.where(better, np.where((np.conj(e) * off).imag >= 0, dist, -dist), bd)
        return bs - self.half, bd, (bs > 1e-9) & (bs < self.long - 1e-9)

    def at(self, x):
        """the spine's place x along it, and the direction to its left there"""
        s = np.clip(np.asarray(x, float) + self.half, 0, self.long); g = 3 * (self.s[1] - self.s[0])
        f = lambda k: np.interp(k, self.s, self.z.real) + 1j * np.interp(k, self.s, self.z.imag)
        d = f(np.clip(s + g, 0, self.long)) - f(np.clip(s - g, 0, self.long)); return f(s), 1j * d / np.maximum(np.abs(d), 1e-30)


def chart(c):
    """the Chart of c's bent spine (None: the spine is straight)"""
    c = complex(c)
    if c not in _CHART: _CHART[c] = None if spine(c) is None else Chart(c)
    return _CHART[c]


_CHART = {}


def measures(c):
    """L, A, q as the fold has them: the spine's length from 0 to the root, how far the arm's end is from the spine,
    how many bulbs meet at each end"""
    c = complex(c)
    if period(c) <= 1: return np.inf, np.inf, 1                      # (no chain of bulbs: nothing ends the lines)
    Ch = chart(c); w = arm_place(c)
    if Ch is None: return abs(root(c)), arm_end(c), meet(c)
    return Ch.half, (np.inf if w is None else abs(float(Ch.of(np.array([w]))[1][0]))), meet(c)


# ------------------------------------------------------------------------------------------------ the middle bulb's own piece of the plane
def _height(c, z, most=20000, big=1e12):
    """outside the fractal: (the log of how high z stands above it, the direction uphill); (None, None): z does not leave"""
    w = complex(z); d = 1 + 0j; n = 0
    while n < most:
        if abs(w) > big: break
        d = 2 * w * d; w = w * w + c; n += 1
        if abs(d) > 1e150: d *= 1e-100
    else: return None, None
    g = (d / w).conjugate(); return math.log(math.log(abs(w))) - n * math.log(2.0), g / abs(g)


def _off(c, z):
    """about how far z is from the fractal (0: it does not leave)"""
    w = complex(z); d = 1 + 0j
    for _ in range(20000):
        if abs(w) > 1e6: break
        d = 2 * w * d; w = w * w + c
    else: return 0.0
    a = abs(w); return a * math.log(a) / abs(d) if 0 < abs(d) < 1e300 else 0.0


def _climb(c, z, R=3.0, most=6000):
    """the line of steepest climb from z, outside the fractal, out to |z| = R -> places. It crosses no bulb."""
    pts = [complex(z)]
    for _ in range(most):
        z = pts[-1]
        if abs(z) >= R: break
        g, d = _height(c, z)
        if d is None: break
        s = min(0.3 * _off(c, z), 0.03) or 1e-6; g2, d2 = _height(c, z + 0.5 * s * d)
        pts.append(z + s * (d if d2 is None else d2))
    return np.array(pts)


def _gaps(c, E, k):
    """the k widest ways out between the bulbs that meet at E -> one place in each, in order round E (None: fewer are
    found). Looked for on a small circle about E: a run of places that leave is a way out, its highest place is
    taken, and of the runs the k highest. Where the bulbs only touch (San Marco) the ways out are hair-thin near E:
    the circle is made larger and looked at more finely until k are found."""
    for delta in (0.02, 0.05, 0.1, 0.2, 0.35):
        rad = delta * max(abs(E), 0.05)
        for n in (4096, 32768):
            th = np.arange(n) * 2 * math.pi / n; w = E + rad * np.exp(1j * th); G = np.full(n, -np.inf); live = np.arange(n)
            for i in range(4000):
                a = np.abs(w); out = a > 1e6
                if out.any(): G[live[out]] = np.log(np.log(a[out])) - i * math.log(2.0); w = w[~out]; live = live[~out]
                if live.size == 0: break
                w = w * w + c
            fin = np.isfinite(G)
            if not fin.any() or fin.all(): continue
            idx = (np.arange(n) + int(np.argmin(G))) % n; f = fin[idx]; runs = []; start = None
            for j in range(n):
                if f[j] and start is None: start = j
                if start is not None and (not f[j] or j == n - 1):
                    seg = idx[start:(j + 1 if f[j] else j)]; runs.append(seg[int(np.argmax(G[seg]))]); start = None
            if len(runs) >= k:
                runs.sort(key=lambda j: -G[j]); return [E + rad * np.exp(1j * th[j]) for j in sorted(runs[:k])]
    return None


def _turns(poly):
    """how often a closed line goes round 0"""
    d = np.diff(np.angle(np.r_[poly, poly[:1]])); return ((d + math.pi) % (2 * math.pi) - math.pi).sum() / (2 * math.pi)


def _home(E, rays):
    """of the lines that leave E between its bulbs, the two that hold 0 between them, the second to the left of the first (None: none do)"""
    rays = sorted(rays, key=lambda x: np.angle(x[-1])); k = len(rays)
    for j in range(k):
        a, b = rays[j], rays[(j + 1) % k]
        if abs(_turns(sector(a, b))) > 0.5: return a, b
    return None


def sector(a, b, R=3.2):
    """the piece of the plane between two lines that leave one place: the first line out, round at |z| = R to the second, and back"""
    ta, tb = np.angle(a[-1]), np.angle(b[-1])
    if tb <= ta: tb += 2 * math.pi
    return np.r_[a, R * np.exp(1j * np.linspace(ta, tb, 64)), b[::-1]]


def partings(c):
    """THE LINES THAT PART THE MIDDLE BULB FROM WHAT HANGS ON ITS ENDS, from c alone -> ((root, line, line),
    (arm's end, line, line)), each line from its end out to |z| = 3; None where there are none (no chain of bulbs,
    or the ways out are not found).

    At the root q bulbs meet (two pieces of the fractal where q = 1). Between two neighbours a way leads out of the
    fractal, and the line of steepest climb from a place of that way runs out to the far distance without crossing
    a bulb (an external ray, to mathematicians). The two lines next to the middle bulb cut the plane in two: the
    side that holds 0 is the middle bulb's own side of that end, the other side holds what hangs on the end. The
    place the climb starts from is first taken nearer the root, by taking the round back with the root staying
    (Newton's method), to within a ten-thousandth of the bulb's length: the lines then follow the bulbs where they
    wind into the root (Twisted). The lines at the far end are these through 0. The lines at the arm's ends are
    the far end's lines taken back through one round to the arm's end (the round lays the arm's end onto the far
    end without folding), and climbed on from where they stop."""
    c = complex(c)
    if c in _PART: return _PART[c]
    p = period(c); _PART[c] = None
    if p <= 1: return None
    r = root(c); g = _gaps(c, r, max(meet(c), 2))
    if g is None: return None
    lam = _round(c, p, r)[1]; rays = []
    for z in g:
        if abs(lam) > 1.02:
            for _ in range(200):
                if abs(z - r) < 1e-4 * abs(r): break
                u = r + (z - r) / lam
                for _ in range(40):
                    v, d = _round(c, p, u); u, was = u - (v - z) / d, u
                    if abs(u - was) < 1e-15: break
                if not abs(u - r) < abs(z - r): break
                z = u
        rays.append(np.r_[r, _climb(c, z)])
    home = _home(r, rays); w = arm_place(c)
    if home is None or w is None: return None
    if (w * (1j * r).conjugate()).real < 0: w = -w                   # (the arm's end to the left of the spine)
    back = []
    for ray in home:
        pts = [w]
        for t in -ray[1:]:
            u = pts[-1]
            for _ in range(40):
                v, d = _round(c, p, u)
                if d == 0: break
                u, was = u - (v - t) / d, u
                if abs(u - was) < 1e-15: break
            if not np.isfinite(abs(u)) or abs(u - pts[-1]) > 0.2: break
            pts.append(u)
        back.append(np.r_[np.array(pts[:-1]), _climb(c, pts[-1])] if len(pts) > 2 else None)
    if back[0] is None or back[1] is None: return None
    homew = _home(w, back)
    if homew is None: return None
    thin = lambda z: np.r_[z[:1], z[1:-1][::max(1, (len(z) - 2) // 400)], z[-1:]]
    _PART[c] = ((r, thin(home[0]), thin(home[1])), (w, thin(homew[0]), thin(homew[1]))); return _PART[c]


_PART = {}
PIECE_LIM, PIECE_SIZE = 2.2, 2048


class Piece:
    """the plane cut by partings(c), as two maps of PIECE_SIZE places a side over -PIECE_LIM .. PIECE_LIM:
    beyond a spine's end (`spine`), beyond an arm's end (`arm`). The middle bulb's own piece is what lies beyond
    no end: the bulb and everything that hangs on it between its four ends."""
    def __init__(self, c):
        from PIL import ImageDraw
        Pt = partings(c); n = PIECE_SIZE; self.ok = Pt is not None; self.maps = np.zeros((2, n, n), np.float32)
        if not self.ok: return
        px = lambda z: [((x.real + PIECE_LIM) / (2 * PIECE_LIM) * n - 0.5, (PIECE_LIM - x.imag) / (2 * PIECE_LIM) * n - 0.5) for x in z]
        for i, (E, a, b) in enumerate(Pt):
            S = sector(a, b); both = None
            for poly in (S, -S):
                im = Image.new('L', (n, n), 0); ImageDraw.Draw(im).polygon(px(poly), fill=255); m = np.asarray(im) > 127; both = m if both is None else both & m
            self.maps[i] = ~both

    def beyond(self, z, arm=False):
        """the places z beyond a spine's end (arm: beyond any end) -> bool"""
        z = np.asarray(z, complex); n = PIECE_SIZE
        fx = np.clip((z.real + PIECE_LIM) / (2 * PIECE_LIM) * n - 0.5, 0, n - 1.001); fy = np.clip((PIECE_LIM - z.imag) / (2 * PIECE_LIM) * n - 0.5, 0, n - 1.001)
        ix = fx.astype(np.int64); iy = fy.astype(np.int64); tx = fx - ix; ty = fy - iy; out = None
        for m in (self.maps[:1] if not arm else self.maps):
            v = m[iy, ix] * (1 - tx) * (1 - ty) + m[iy, ix + 1] * tx * (1 - ty) + m[iy + 1, ix] * (1 - tx) * ty + m[iy + 1, ix + 1] * tx * ty
            out = (v > 0.5) if out is None else out | (v > 0.5)
        return out


def piece(c):
    """the Piece of c (None: the end rule of fold() is used instead: no chain of bulbs, a straight spine with a bulb
    in line beyond each end, where the fold is made everywhere, or no partings)"""
    c = complex(c)
    if c not in _PIECE:
        _PIECE[c] = None
        if ENDS == 'piece' and period(c) > 1 and not (spine(c) is None and meet(c) % 2 == 0):
            P = Piece(c); _PIECE[c] = P if P.ok else None
    return _PIECE[c]


_PIECE = {}
ENDS = 'piece'                       # where a quarter ends: 'piece' (the partings), or what was the rule before: 'cone' (fold's straight cones)


def hang(c, target, about, most=40.0):
    """the place of the middle bulb's edge that one round takes to `target`: Newton's method from 60 places along
    `about`; of the answers within `most` degrees of that direction, the one nearest 0 (None: none)"""
    c = complex(c); p = period(c); found = []
    for t in np.linspace(0.03, 1.5, 60):
        w = about * t
        for _ in range(80):
            v, d = _round(c, p, w)
            if d == 0 or not np.isfinite(abs(v)): break
            w, was = w - (v - target) / d, w
            if abs(w - was) < 1e-14: break
        v, d = _round(c, p, w)
        if not np.isfinite(abs(v)) or abs(v - target) > 1e-9: continue
        if (w * about.conjugate()).real < abs(w) * math.cos(math.radians(most)): continue
        found.append(w)
    return min(found, key=abs) if found else None


def arm_angle(c):
    """THE ARM AS IT LIES: the degrees from the spine to the arm's end, on the spine's own measure (Chart; 90: the arm
    is square to the spine). 90 for a c on the real line, and within 0.3 of it where c is the centre of its bulb of
    the Mandelbrot set (the Rabbit 90.02, c = 0.2819+0.5301i 89.75, c = 0.3795+0.3349i 90.12). Off the centre the
    round turns the bulb about a point that is not 0, and the arm leans: 70.08 half way to Twisted
    (c = 0.26845+0.54255i), 53.38 for Twisted, 117.27 for c = -0.08+0.70i, 114.61 for c = -0.95+0.12i."""
    c = complex(c)
    if c not in _ARMA:
        _ARMA[c] = 90.0
        if period(c) > 1:
            w = arm_place(c); Ch = line_chart(c)
            if w is not None:
                x, y, _ok = Ch.of(np.array([w])); x, y = float(x[0]), float(y[0])
                if y < 0: x, y = -x, -y
                g = math.degrees(math.atan2(y, x)); _ARMA[c] = 90.0 if abs(g - 90.0) < 1e-9 else g
    return _ARMA[c]


_ARMA = {}


def version(v):
    """the rule of version v: 7 (the rule: version 6, and a c that has a twist is folded about its partner's lines, each
    point with a weight: _kept_family), 6 (version 4's step 1 for every c, step 2 the square of the sphere), 5 (version
    4, step 2's point given the length |p|*|p|, and no quarter for a c with one bulb alone or no cycle), 4 (the page across square to the spine, both of its cells laid onto one side of
    the arm, the height a size after step 2), 3 (the page across through the arm as it lies and straight up; the
    height keeps its sign), or 1 (square to the spine, SIDE = 1, the height keeps its sign). The openings found so
    far are forgotten."""
    global ACROSS, SIDE, SIZE, ROUND, LONE, STEP, TOP, FAMILY
    ACROSS, SIDE, SIZE = ('square', -1, True) if v in (4, 5, 6, 7) else ('arm', -1, False) if v == 3 else ('square', 1, False); _OPEN.clear(); STEP = 'sphere' if v in (6, 7) else 'far'
    ROUND, LONE = (True, 'none') if v == 5 else (False, 'fold'); TOP = v in (6, 7); FAMILY = (v == 7)


def ends_frame(arm):
    """THE LEANING PAGE ACROSS (ACROSS = 'ends', tried), for an arm that lies `arm` degrees from the spine -> ca, sa, N, q, g, HA, HB.

    The flat page shows the arm's end at A = (ca, sa, 0), ca and sa the cosine and sine of `arm`. The upright page
    is the flat page turned a quarter about the spine, so it shows the same end at U = (ca, 0, -sa). The page across
    is the plane through 0, A and U. Where the arm is square to the spine (ca = 0) that is the plane square to the
    spine; where it leans, the page leans with it. N = sqrt(sa^2 + 2 ca^2): (sa, -ca, ca) / N is the page's unit
    normal. q = sqrt(1 - ca^4): the sine of the angle between A and U, whose cosine is ca^2. That angle, psi, is 90
    degrees or less: the page across has two sectors psi wide (between A and U, and opposite) and two 180 - psi
    wide. g: 1 where the arm leans towards the root (ca > 0), else -1; the narrow sectors are turned onto the
    narrower side of the arm on the flat page, which is the root's side where g = 1. HA, HB: half the width, in
    degrees, of the sector that is turned onto the root's side of the arm, and onto the far side."""
    ca, sa = math.cos(math.radians(arm)), math.sin(math.radians(arm)); psi = math.degrees(math.acos(min(1.0, ca * ca))); g = 1.0 if ca > 0 else -1.0
    HA, HB = (psi / 2, 90 - psi / 2) if g > 0 else (90 - psi / 2, psi / 2)
    return ca, sa, math.sqrt(sa * sa + 2 * ca * ca), math.sqrt(max(1 - ca ** 4, 1e-30)), g, HA, HB


def opening(c):
    """BY HOW MANY DEGREES THE PAGE ACROSS IS OPENED, on the root's side of the arm and on the far side -> (dA, dB).

    The page across is made of the flat page's quarter about the arm, used four times (fold). A quarter turn carries
    45 degrees either side of the arm. But the bulb that hangs half way between the arm's end and the root, the
    "45 degree bulb" (the round takes its place to the arm's end; internal angle 1/8), does not hang at 45 degrees
    of the flat page: the Basilica's hangs at 48.55 degrees from the spine, San Marco's at 59.12, the Rabbit's at
    51.13 and 129.67. So the turned quarter held all of that bulb and then 3.55 (14.12, 6.13) degrees more, and the
    page across showed it twice, either side of each diagonal. dA = 45 - (the angle between the arm and that bulb's
    place) is what the quarter must be opened by for the place to lie on the diagonal; dB the same for the bulb
    between the arm's end and the far end (internal angle 3/8). 0, 0 where there is no chain of bulbs or the
    places are not found. Where the arm's end does not lie square to the spine (c off the centre of its bulb of
    the set: Twisted's lies at 53 degrees, measured along the bent spine) the opening is made less, and none from
    15 degrees off.

    BEYOND THE BULB'S PLACE THE OPENING FOLLOWS THE BULB (-> Opening: the two numbers, and .a, .b: the opening for
    every distance from 0). The diagonal of the page across is where the quarter about the arm and the quarter
    about the upright meet: each shows the flat page up to one line and the other shows the same again, mirrored.
    With one D for every distance that line is the straight line from 0 through the bulb's place. But the bulb
    does not stand along that line: the Basilica's leans 4 degrees towards the arm, its far end lies at 49.5
    degrees. So the far end, and the small bulb on it, lay on one side of the line and came twice: a bulb with two
    ends side by side. The bulb's own spine is the line the round takes onto the arm's line (as the arm is the line
    a round takes onto the spine): seam(). Where a bulb stands in line there (q even), D for a distance beyond the
    bulb's place is 45 less the angle at which that line lies at that distance (OPEN_MOST at most), so the bulb's
    spine lies on the diagonal and each quarter shows one half of the bulb. Up to the bulb's place, and where no
    bulb stands in line (q odd), D is the one number."""
    c = complex(c)
    if c in _OPEN: return _OPEN[c]
    _OPEN[c] = Opening()
    if not OPEN or period(c) <= 1: return _OPEN[c]
    w = arm_place(c); Ch = chart(c); e = spine_dir(c)
    if w is None: return _OPEN[c]
    co = (lambda z: (lambda x, y, ok: (float(x[0]), float(y[0])))(*Ch.of(np.array([z])))) if Ch is not None else (lambda z: ((z * e.conjugate()).real, (z * e.conjugate()).imag))
    if co(w)[1] < 0: w = -w
    xw, yw = co(w); skew = abs(math.degrees(math.atan2(xw, yw)))
    if ACROSS == 'oblique' and piece(c) is not None and arm_angle(c) != 90.0:      # (tried: the angles are those of the frame of the spine and the arm)
        phi = arm_angle(c); ca, sa = math.cos(math.radians(phi)), math.sin(math.radians(phi)); cop = lambda z: (lambda x, y: (x - y * (ca / sa), y / sa))(*co(z))
        a = hang(c, w, e * np.exp(1j * math.radians(phi / 2)), most=60.0); b = hang(c, -w, e * np.exp(1j * math.radians((phi + 180) / 2)), most=60.0)
        if a is None or b is None: return _OPEN[c]
        (xa, ya), (xb, yb) = cop(a), cop(b); pa = math.degrees(math.atan2(xa, ya)); pb = math.degrees(math.atan2(-xb, yb))
        if 10 < pa < 80 and 10 < pb < 80:
            kA, kB = (min(1.0, max(0.0, 2 - abs(45 - q) / OPEN_CUT)) for q in (pa, pb)); dA, dB = (45 - pa) * kA, (45 - pb) * kB; line = OPEN_ALONG and measures(c)[2] % 2 == 0
            _OPEN[c] = Opening(dA, dB, _along(c, w, a, cop, 1, dA, kA) if line and kA > 0 else None, _along(c, -w, b, cop, -1, dB, kB) if line and kB > 0 else None)
        return _OPEN[c]
    if ACROSS in ('arm', 'ends') and piece(c) is not None:                # (version 3, and the leaning page: every angle is measured from the arm as it lies)
        phi = arm_angle(c); a = hang(c, w, e * np.exp(1j * math.radians(phi / 2)), most=60.0); b = hang(c, -w, e * np.exp(1j * math.radians((phi + 180) / 2)), most=60.0)
        if a is None or b is None: return _OPEN[c]
        (xa, ya), (xb, yb) = co(a), co(b); pa = phi - math.degrees(math.atan2(ya, xa)); pb = math.degrees(math.atan2(yb, xb)) - phi
        if 10 < pa < 80 and 10 < pb < 80 and ACROSS == 'ends' and phi != 90.0:
            # ('ends') a sector's half is HA or HB degrees and not 45; it is opened onto its half-way bulb in full
            # where that takes less than OPEN_CUT degrees, and not at all from twice as many
            HA, HB = ends_frame(phi)[5:]; kA, kB = (min(1.0, max(0.0, 2 - abs(H - p) / OPEN_CUT)) for H, p in ((HA, pa), (HB, pb)))
            dA, dB = (HA - pa) * kA, (HB - pb) * kB; line = OPEN_ALONG and measures(c)[2] % 2 == 0
            _OPEN[c] = Opening(dA, dB, _along(c, w, a, co, 1, dA, kA, phi, HA) if line and kA > 0 else None, _along(c, -w, b, co, -1, dB, kB, phi, HB) if line and kB > 0 else None, (HA, HB))
        elif 10 < pa < 80 and 10 < pb < 80:
            dA, dB = 45 - pa, 45 - pb; line = OPEN_ALONG and measures(c)[2] % 2 == 0
            _OPEN[c] = Opening(dA, dB, _along(c, w, a, co, 1, dA, 1.0, phi) if line else None, _along(c, -w, b, co, -1, dB, 1.0, phi) if line else None)
        return _OPEN[c]
    a = hang(c, w, e * np.exp(1j * math.pi / 4)); b = hang(c, -w, e * np.exp(3j * math.pi / 4))
    if a is None or b is None or skew >= 15: return _OPEN[c]
    (xa, ya), (xb, yb) = co(a), co(b); pa = math.degrees(math.atan2(xa, ya)); pb = math.degrees(math.atan2(-xb, yb))
    if 20 < pa < 70 and 20 < pb < 70:
        k = 1 - skew / 15; dA, dB = (45 - pa) * k, (45 - pb) * k; line = OPEN_ALONG and measures(c)[2] % 2 == 0
        _OPEN[c] = Opening(dA, dB, _along(c, w, a, co, 1, dA, k) if line else None, _along(c, -w, b, co, -1, dB, k) if line else None)
    return _OPEN[c]


OPEN_N, OPEN_R, OPEN_MOST = 64, 1.6, 20.0        # the opening for every distance from 0: the table's parts, how far it reaches, the most degrees
OPEN_ALONG = True                    # beyond the 45 degree bulb's place the opening follows that bulb's own spine (False: one number for every distance)


class Opening(tuple):
    """(dA, dB): by how many degrees the page across is opened at the two 45 degree bulbs' places. a, b: the same
    for every distance from 0, OPEN_N + 1 values OPEN_R / OPEN_N apart (beyond OPEN_R: the last)"""
    def __new__(cls, dA=0.0, dB=0.0, a=None, b=None, half=(45.0, 45.0)):
        o = tuple.__new__(cls, (float(dA), float(dB))); o.half = (float(half[0]), float(half[1]))        # (half: half a sector's width on either side, 'ends')
        o.a = np.full(OPEN_N + 1, float(dA)) if a is None else np.asarray(a, float); o.b = np.full(OPEN_N + 1, float(dB)) if b is None else np.asarray(b, float); return o


def seam(c, w, start, far=OPEN_R * 1.05, grow=1.04, most=400):
    """THE 45 DEGREE BULB'S OWN SPINE, AND ON: the places the round takes onto the line from 0 through w beyond w
    (w: the arm's end), from `start` (the place it takes to w: the bulb's place on the middle bulb's edge) outwards
    -> the places, until one lies `far` from 0. Each is found by Newton's method from the one before; a step that
    leaves the line is halved."""
    c = complex(c); p = period(c); out = []; z = start; t0 = 1.0

    def solve(z, target):
        for _ in range(60):
            v, d = _round(c, p, z)
            if d == 0 or not np.isfinite(abs(v)): return None
            z, was = z - (v - target) / d, z
            if abs(z - was) < 1e-13: break
        v, d = _round(c, p, z); return z if np.isfinite(abs(v)) and abs(v - target) < 1e-9 * max(1.0, abs(target)) else None
    for i in range(1, most + 1):
        todo = [grow ** i]
        while todo:
            zz = solve(z, todo[-1] * w)
            if zz is None or abs(zz - z) > 0.2 * max(abs(z), 0.05):
                if len(todo) > 12: return out
                todo.append((t0 + todo[-1]) / 2); continue
            z, t0 = zz, todo.pop()
        out.append(z)
        if abs(z) > far: break
    return out


def _along(c, w, start, co, side, d0, k, phi=90.0, half=45.0):
    """the opening for every distance from 0 (Opening.a, .b): d0 up to the bulb's place `start`, beyond it 45 less
    the angle at which seam() lies at that distance, times k. phi: where the arm lies (arm_angle); the angle is
    measured from it."""
    r = np.arange(OPEN_N + 1) * (OPEN_R / OPEN_N); out = np.full(OPEN_N + 1, float(d0)); x, y = co(start); rr = [math.hypot(x, y)]; dd = [float(d0)]
    most = max(OPEN_MOST, abs(float(d0)))
    for z in seam(c, w, start):
        x, y = co(z); rho = math.hypot(x, y)
        if rho <= rr[-1] or not np.isfinite(rho): continue
        ang = math.degrees(math.atan2(side * x, y)) if phi == 90.0 else side * (phi - math.degrees(math.atan2(y, x)))
        rr.append(rho); dd.append(min(most, max(-most, (half - ang) * k)))
    far = r > rr[0]; out[far] = np.interp(r[far], rr, dd); return out


_OPEN = {}
OPEN = True                          # the page across is opened until the 45 degree bulbs hang on its diagonals (opening); False: the quarter is turned as it is


def opened(X, Y, H, op):
    """a point laid down from beside the page across (flat place X along the spine and Y along the arm, height H),
    with the quarter opened: the angle between the place and the arm, phi (0 on the arm, 45 degrees on the
    diagonal), becomes phi - D t*t (3 - 2t), t = phi / 45. D: the opening (op: an Opening, or two numbers) for the
    place's distance from 0, op.a where the place lies between the arm and the root's side (X Y > 0), op.b on the
    other side; the distance stays. The step is smooth: nothing is opened on the arm itself, so the
    bulb on the arm's end keeps its shape there, and the full D is reached on the diagonal. Off the page the
    opening fades, by 1 - |H| / |X|: where the cell of the page across meets its neighbours (|H| = |X|) nothing is
    opened, and the cells meet as they did."""
    if op[0] == 0 and op[1] == 0: return X, Y
    rho = np.hypot(X, Y); phi = np.degrees(np.arctan2(np.abs(X), np.abs(Y))); t = phi / 45.0
    if hasattr(op, 'a'):
        u = np.clip(rho * (OPEN_N / OPEN_R), 0, OPEN_N); i = np.minimum(u.astype(int), OPEN_N - 1); u = u - i
        D = np.where(X * Y > 0, op.a[i] * (1 - u) + op.a[i + 1] * u, op.b[i] * (1 - u) + op.b[i + 1] * u)
    else: D = np.where(X * Y > 0, op[0], op[1])
    f = np.clip(1 - np.abs(H) / np.maximum(np.abs(X), 1e-300), 0, 1); phi = np.radians(phi - D * f * t * t * (3 - 2 * t))
    return np.sign(X) * rho * np.sin(phi), np.sign(Y) * rho * np.cos(phi)


def opened_ends(T, S, f, op):
    """opened() for the leaning page (ACROSS = 'ends'): a point laid down from beside the page across, T from the arm (towards the root +) and
    S along it. The angle between the place and the arm, phi, runs from 0 on the arm to half the sector's width
    (op.half: on the root's side of the arm, on the far side) where the sector's two cells meet, and becomes
    phi - D f t*t (3 - 2t), t = phi over that half. f: 1 on the page across, 0 where its cell meets the next."""
    rho = np.hypot(T, S); phi = np.degrees(np.arctan2(np.abs(T), np.abs(S))); A = T * S > 0; t = np.clip(phi / np.where(A, op.half[0], op.half[1]), 0, 1)
    u = np.clip(rho * (OPEN_N / OPEN_R), 0, OPEN_N); i = np.minimum(u.astype(int), OPEN_N - 1); u = u - i
    D = np.where(A, op.a[i] * (1 - u) + op.a[i + 1] * u, op.b[i] * (1 - u) + op.b[i + 1] * u)
    phi = np.radians(phi - D * f * t * t * (3 - 2 * t)); return _sign(T) * rho * np.sin(phi), _sign(S) * rho * np.cos(phi)


# ------------------------------------------------------------------------------------------------ the step
def _sign(v): return np.where(np.asarray(v) < 0, -1.0, 1.0)


def _laid(x, y, h, xz, arm, up, u=1, t=1, s=1):
    """THE POINT LAID DOWN (step 1's own move) in the cells xz (beside the upright page), arm and up (beside the
    page across: nearer the arm, nearer the upright) -> X, Y, H.

    FOLD = 'turn', the rule: a quarter turn, (x, -u h, u y), (t h, y, -t x), (s y, -u h, -u s x).

    FOLD = 'mirror', tried in its place (seams, faces): the three numbers keep their signs and change their sizes,
    the smallest size becomes the height.
        xz    (x, y, h) <- (x, sgn(y) |h|, sgn(h) |y|)             the mirror in the plane |y| = |h|
        arm   (x, y, h) <- (sgn(x) |h|, y, sgn(h) |x|)             the mirror in the plane |x| = |h|
        up    (x, y, h) <- (sgn(x) |y|, sgn(y) |h|, sgn(h) |x|)    both, one after the other
    A cell's mirror leaves the points of the plane the cell shares with its neighbour where they are, so the
    step is one unbroken map across every such plane, for every c. It breaks on the pages instead: a point just
    left of the upright page is laid onto the flat page's left half and a point just right of it onto the right
    half, so the page's two faces are two different pictures wherever the fractal's two sides differ, and where
    one face has a bulb and the other has none the bulb is cut off flat in the page's own plane."""
    if FOLD == 'turn':
        return (np.where(arm, t * h, np.where(up, s * y, x)), np.where(xz | up, -u * h, y),
                np.where(xz, u * y, np.where(arm, -t * x, np.where(up, -u * s * x, h))))
    a, b, d = np.abs(x), np.abs(y), np.abs(h); sx, sy, sh = _sign(x), _sign(y), _sign(h)
    return (np.where(arm, sx * d, np.where(up, sx * b, x)), np.where(xz | up, sy * d, y), np.where(xz, sh * b, np.where(arm | up, sh * a, h)))


def fold(x, y, h, L=np.inf, q=2, u=None, t=None, s=None, A=np.inf, beyond=None, open_=(0.0, 0.0)):
    """step 1: the point lies down onto the flat page about the middle bulb's line it stands beside -> (x, y, h laid
    down; up: True where the point is stood up again after step 2). x, y: along the spine and to its left, measured
    on the spine where it is bent (Chart). L: how far the bulb's root is from 0 along the spine (the spine's ends);
    A: how far its arm reaches; q: how many bulbs meet at each of these ends. beyond: BEYOND for this call. open_: by
    how much the page across is opened (opening).

    THE ENDS HERE ARE STRAIGHT LINES. This is the rule where the partings are not used (piece(c) is None): a straight
    spine with two bulbs at each end (q = 2: the lines below are no end at all, the quarter is made everywhere), no
    chain of bulbs, or no parting lines found. Everywhere else _kept_piece ends the quarters. A quarter is made
    where the middle bulb is the bulb under the point and the quarter lays the point over the middle bulb again:
    between the line's ends, inside the middle bulb's own share of the full turn at each end. That share is 1/q of
    the turn: within 180/q degrees of the line as seen from that end (q = 2: all that lies between the ends; q = 1:
    nothing hangs on the end, between the ends alone).

    BEYOND AN END a quarter is made in the one bulb that stands in line with the line. There is such a bulb when q
    is even, and it fills the same 180/q degrees about the line on the far side of the end. The line is that bulb's
    own spine, so the page through it is that bulb's upright page too:
        the upright   the quarter goes on (the bulb in line stands on top of the upright; nothing flat is under it).
        the spine,    the point is laid down for step 2 alone and stood up again after it (`up`): step 2 is taken on
        the arm       the page the point stands beside. The place on that page is squared as the flat formula
                      squares a flat place, and how far the point is from the page follows part B's law. Without
                      this the bulb in line is carried by part B's step on the flat page, whose height is right
                      for a low point only: h (2|x| + |h|) and x*x + c, where the page itself gives 2 x h and
                      x*x - h*h + c. For a c on the real line (q = 2) the upright page then is the flat page, place
                      for place, and so is the page across beside the arm (San Marco, 600 x 600 places on each:
                      4936 and 580 places differed, now none).
    Everywhere else another bulb is under the point: step 2 takes the point on, and the fold is made once it comes
    over the middle bulb.

    Tried in place of this rule for the arm and the upright (ARM_END), space as against() and against_space() give
    it, both of either, for the Basilica, the Rabbit, and the fractals of c = 0.2819+0.5301i (q = 4) and
    -0.5044+0.5628i (q = 5), before the spine and the arm went on beyond their ends: no end at all 0.843, 0.844,
    0.798, 0.730 (chunks of the neighbouring bulbs stand up on the page across); between the ends ('slab') 0.841,
    0.857, 0.847, 0.777; the share at each end without the bulb in line ('cone') 0.841, 0.861, 0.869, 0.792 (the
    Basilica loses the bulb on top of its upright); 'line' 0.843, 0.861, 0.869, 0.792. Tried for the spine beyond
    its end (BEYOND): the quarter goes on and the point stays down ('stay': the Basilica as 'up', Twisted 0.433 in
    space where 'up' has 0.549)."""
    u = UP if u is None else u; t = ARM if t is None else t; s = SIDE if s is None else s
    a, b, d = np.abs(x), np.abs(y), np.abs(h)
    flat = (d <= a) & (d <= b); xz = ~flat & (b <= a); yz = ~flat & ~xz; arm = yz & (b >= d); up = yz & ~arm
    beyond = BEYOND if beyond is None else beyond
    half = math.pi / q; co, si = math.cos(half), math.sin(half); line = (q % 2 == 0) and beyond not in ('none', 'nothing'); on = np.zeros(np.shape(a), bool)
    if np.isfinite(L):
        rr = np.sqrt(y * y + h * h); far_ = (a >= L) & (rr * co <= (a - L) * si) if line else False
        on = on | (xz & far_); xz = xz & (((a < L) & (rr * co <= (L - a) * si)) | far_)
    if np.isfinite(A) and ARM_END == 'line':
        rr = np.sqrt(x * x + h * h); far_ = (b >= A) & (rr * co <= (b - A) * si) if line else False
        on = on | (arm & far_); arm = arm & (((b < A) & (rr * co <= (A - b) * si)) | far_); rr = np.sqrt(x * x + y * y)
        up = up & (((d < A) & (rr * co <= (A - d) * si)) | ((q % 2 == 0) & (beyond != 'nothing') & (d >= A) & (rr * co <= (d - A) * si)))
    elif np.isfinite(A) and ARM_END == 'place':
        arm = arm & (b < A) & (np.sqrt(x * x + h * h) * co <= (A - b) * si); up = up & (b < A) & (a * co <= (A - b) * si)
    elif np.isfinite(A) and ARM_END != 'none':
        arm = arm & (b < A); up = up & (d < A)
        if ARM_END == 'cone':
            arm = arm & (np.sqrt(x * x + h * h) * co <= (A - b) * si); up = up & (np.sqrt(x * x + y * y) * co <= (A - d) * si)
    X, Y, H = _laid(x, y, h, xz, arm, up, u, t, s)
    if open_[0] != 0 or open_[1] != 0:
        XO, YO = opened(X, Y, H, open_); X = np.where(arm | up, XO, X); Y = np.where(arm | up, YO, Y)
    return X, Y, H, (on if beyond == 'up' else np.zeros(np.shape(a), bool))


def lay(x, y, h, open_=(0.0, 0.0), arm=90.0):
    """step 1 without its ends: the page the point stands beside and the point laid down onto the flat page about
    that page's line -> (x, y, h laid down; the page: 0 flat, 1 upright (a quarter about the spine), 2 across (a
    quarter about the arm, or about the upright and the spine; opened)).

    arm: where the arm lies, in degrees from the spine (arm_angle). The page across is the plane through the arm and
    the upright. With s the point's place along the arm and t how far it is from the arm (towards the root +), the
    three pages are |h| = 0, |y| = 0 and |t| = 0, and the smallest of the three says which the point stands beside;
    beside the page across the quarter is made in the arm's own frame, (t, s, h) for (x, y, h). arm = 90: s = y,
    t = x, the square rule."""
    if arm != 90.0 and ACROSS == 'oblique' and FOLD == 'turn':
        # TRIED. The place is measured along the spine and along the arm (xp, yp: the two numbers of the place in
        # the frame of those two lines, each a true length), the square rule is made on those numbers, and the place
        # it gives is read back in the same frame.
        ca, sa = math.cos(math.radians(arm)), math.sin(math.radians(arm)); xp, yp = x - y * (ca / sa), y / sa
        a, b, d = np.abs(xp), np.abs(yp), np.abs(h)
        flat = (d <= a) & (d <= b); xz = ~flat & (b <= a); yz = ~flat & ~xz; near = yz & (b >= d); up = yz & ~near
        X, Y, H = _laid(xp, yp, h, xz, near, up, UP, ARM, SIDE)
        if open_[0] != 0 or open_[1] != 0:
            XO, YO = opened(X, Y, H, open_); X = np.where(yz, XO, X); Y = np.where(yz, YO, Y)
        return X + Y * ca, Y * sa, H, np.where(flat, 0, np.where(xz, 1, 2))
    if arm != 90.0 and ACROSS == 'ends' and FOLD == 'turn':
        # TRIED (the leaning page). w: how far the point is from the page across (towards the root +). pA, pU: its places along A and
        # along U. The three pages are |h| = 0, |y| = 0, |w| = 0. Beside the page across the point is nearer A or
        # nearer U; it is turned about that line, by the angle between the pages, until the page across lies on the
        # flat page (about U: on the upright page, which the quarter about the spine lays flat). No length changes.
        ca, sa, N, q, g, HA, HB = ends_frame(arm); w = (sa * x - ca * y + ca * h) / N; pA = ca * x + sa * y; pU = ca * x - sa * h
        b, d, ta = np.abs(y), np.abs(h), np.abs(w)
        flat = (d <= ta) & (d <= b); xz = ~flat & (b <= ta); yz = ~flat & ~xz; near = yz & (np.abs(pA) >= np.abs(pU))
        T = g * np.where(near, pU - ca * ca * pA, pA - ca * ca * pU) / q; S = np.where(near, pA, pU); H = np.where(near, g * w, -g * w)
        if open_[0] != 0 or open_[1] != 0:
            TO, SO = opened_ends(T, S, np.clip(1 - ta / np.maximum(np.minimum(d, b), 1e-300), 0, 1), open_); T = np.where(yz, TO, T); S = np.where(yz, SO, S)
        no = np.zeros(np.shape(yz), bool); X1, Y1, H1 = _laid(x, y, h, xz, no, no, UP, ARM, SIDE)
        return np.where(yz, S * ca + T * sa, X1), np.where(yz, S * sa - T * ca, Y1), np.where(yz, H, H1), np.where(flat, 0, np.where(xz, 1, 2))
    if arm != 90.0:
        ca, sa = math.cos(math.radians(arm)), math.sin(math.radians(arm)); s = x * ca + y * sa; t = x * sa - y * ca
        b, d, ta = np.abs(y), np.abs(h), np.abs(t)
        flat = (d <= ta) & (d <= b); xz = ~flat & (b <= ta); yz = ~flat & ~xz; near = yz & (np.abs(s) >= d); up = yz & ~near
        T, S, H = _laid(t, s, h, np.zeros(np.shape(yz), bool), near, up, UP, ARM, SIDE)
        if open_[0] != 0 or open_[1] != 0:
            TO, SO = opened(T, S, H, open_); T = np.where(yz, TO, T); S = np.where(yz, SO, S)
        no = np.zeros(np.shape(yz), bool); X1, Y1, H1 = _laid(x, y, h, xz, no, no, UP, ARM, SIDE)          # (beside the upright page: as where the arm is square)
        return np.where(yz, S * ca + T * sa, X1), np.where(yz, S * sa - T * ca, Y1), np.where(yz, H, H1), np.where(flat, 0, np.where(xz, 1, 2))
    a, b, d = np.abs(x), np.abs(y), np.abs(h)
    flat = (d <= a) & (d <= b); xz = ~flat & (b <= a); yz = ~flat & ~xz; arm = yz & (b >= d); up = yz & ~arm
    X, Y, H = _laid(x, y, h, xz, arm, up, UP, ARM, SIDE)
    if open_[0] != 0 or open_[1] != 0:
        XO, YO = opened(X, Y, H, open_); X = np.where(yz, XO, X); Y = np.where(yz, YO, Y)
    return X, Y, H, np.where(flat, 0, np.where(xz, 1, 2))


def far(x, y, h, size=None):
    """step 2 without c: part B's first pick. The circle round the place, as wide as the point is high, is squared; the
    new height is how far its furthest point lands: a size (SIZE; False, or size=False: with the sign the height had). ROUND: the
    point this gives is then moved along its line through 0 until it is |p|*|p| from 0, p the point it came from: a
    point of the ball of radius 1 round 0 stays in it, a point outside it leaves, as z*z does it on the flat page."""
    r = np.sqrt(x * x + y * y); a, b, d = x * x - y * y, 2 * x * y, (np.abs(h) if (SIZE if size is None else size) else h) * (2 * r + np.abs(h))
    if not ROUND: return a, b, d
    k = np.where(h == 0, 1.0, (r * r + h * h) / np.maximum(np.sqrt(r ** 4 + d * d), 1e-300)); return a * k, b * k, d * k       # (the same direction from 0, as far from 0 as |p|*|p|; the flat page: z*z as it is)

def sphere(x, y, h, size=None):
    """step 2 without c, THE SQUARE OF THE SPHERE (version 6). The point's distance from 0 is squared, and its
    direction is squared as a point of the sphere of directions round 0: that sphere is the plane of complex numbers
    closed by one point (straight up; 0 is straight down, the flat page is the circle of radius 1), and a number w
    of it goes to w*w. In x, y, h, with p*p = |z|^2 + h^2:

        z <- z*z * p*p / (p*p + h*h),      h <- 2 |h| |p| * p*p / (p*p + h*h)

    On the flat page it is z*z. A small round patch of any sphere round 0 lands as a round patch: the square of a
    complex number keeps shapes, and this is that square on every sphere. Only the patch's thickness along the ray
    from 0 is scaled by another number than its width (by 2|p|; the width by 2|p| cos(t) / (2 - cos(t)^2), t the
    angle above the plane: the same on the plane, 0.61 of it at 35 degrees, where the flat page's cell ends).
    The height above the plane never comes down again: straight up stays straight up."""
    r2 = x * x + y * y; h2 = h * h; p2 = r2 + h2; k = p2 / np.maximum(p2 + h2, 1e-300); hh = np.abs(h) if (SIZE if size is None else size) else h
    return (x * x - y * y) * k, 2 * x * y * k, 2 * hh * np.sqrt(p2) * k



def top(x, y, h): r = np.sqrt(x * x + y * y); return x * x - y * y, 2 * x * y, 2 * r * h
def side(x, y, h): r = np.sqrt(x * x + y * y); return x * x - y * y, 2 * x * y, h * np.sqrt(4 * r * r + h * h)
def near(x, y, h): r = np.sqrt(x * x + y * y); return x * x - y * y, 2 * x * y, h * np.abs(2 * r - np.abs(h))


def ball(x, y, h):
    """squared about the upright: the direction in the plane is doubled, and so is the angle above the plane"""
    r2 = x * x + y * y; k = 1.0 - h * h / np.maximum(r2, 1e-300)
    return (x * x - y * y) * k, 2 * x * y * k, 2 * np.sqrt(r2) * h


def sq_spine(x, y, h): return x * x - y * y - h * h, 2 * x * y, 2 * x * h
def sq_arm(x, y, h): return x * x - y * y + h * h, 2 * x * y, 2 * y * h
def sq_upright(x, y, h): return x * x + y * y - h * h, 2 * h * y, 2 * h * x


def three(x, y, h):
    """the other candidate, without a fold: the point is squared about the line it stands beside (the largest of
    |x|, |y|, |h|), as a number of the half plane that holds it and the line"""
    ax, ay, ah = np.abs(x), np.abs(y), np.abs(h)
    A = sq_spine(x, y, h); Bm = sq_arm(x, y, h); C = sq_upright(x, y, h)
    arm = (ay > ax) & (ay >= ah); up = (ah > ax) & (ah > ay)
    return tuple(np.where(up, C[i], np.where(arm, Bm[i], A[i])) for i in range(3))


STEPS = {'far': far, 'top': top, 'side': side, 'near': near, 'ball': ball, 'sphere': sphere}     # step 2, after the fold
BARE = {'three': three, 'lathe': sq_spine, 'flat': far}                         # whole steps without a fold ('flat': part B alone)
STEP = 'sphere'                      # step 2: 'sphere' (the rule, version 6), 'far' (part B's step: versions 1 to 5)


def step_of(name, c):
    """the whole step without c where the spine is the straight line along e, in the frame of e: the fold and then
    STEPS[name] (or a step of BARE, or a function). Where the spine is bent kept() makes the step itself (_kept_bent)."""
    if callable(name): return name
    if name in BARE: return BARE[name]
    g = STEPS[name]; one = period(c) <= 1; L = np.inf if one else abs(root(c)); q = 1 if one else meet(c)   # (no chain of bulbs: nothing ends the lines)
    if one and LONE == 'none': return g                                # (one bulb alone, or none: no quarter is made)
    A = np.inf if one else arm_end(c)                                 # (measures(c) where the spine is straight)
    op = opening(c)

    def whole(x, y, h):
        X, Y, H, up = fold(x, y, h, L, q, A=A, open_=op); a, b, d = g(X, Y, H)
        if FOLD == 'turn': return a, np.where(up, UP * d, b), np.where(up, -UP * b, d)       # (stood up again: the quarter about the spine's image, back)
        return a, np.where(up, _sign(b) * np.abs(d), b), np.where(up, _sign(d) * np.abs(b), d)       # (stood up again: the same mirror about the spine's image)
    return whole


def kept(c, X, Y, H, step=None, e=None, rounds=ROUNDS, bail=BAIL):
    """the points of space over the places X + iY of the fractal's own plane at the heights H -> kept (bool)"""
    c = complex(c); name = STEP if step is None else step
    if FAMILY and e is None and name in STEPS and family(c) is not None and not (period(c) <= 1 and LONE == 'none'): return _kept_family(c, X, Y, H, name, rounds, bail)
    if e is None and name in STEPS and piece(c) is not None: return _kept_piece(c, X, Y, H, STEPS[name], rounds, bail)
    if e is None and BENT and name in STEPS and chart(c) is not None: return _kept_bent(c, X, Y, H, STEPS[name], rounds, bail)
    e = complex(spine_dir(c) if e is None else e); e2 = e * e
    step = step_of(name, c)
    X = np.asarray(X, float); shape = X.shape
    z = (X + 1j * np.asarray(Y, float)).ravel(); h = (np.asarray(H, float) + 0 * X).ravel().copy()
    alive = np.arange(z.size); out = np.zeros(z.size, bool)
    for _ in range(rounds):
        w = z * np.conj(e); a, b, d = step(w.real, w.imag, h)
        z = (a + 1j * b) * e2 + c; h = d
        ok = (z.real * z.real + z.imag * z.imag + h * h) < bail * bail
        if not ok.all(): z, h, alive = z[ok], h[ok], alive[ok]
        if alive.size == 0: break
    out[alive] = True
    return out.reshape(shape)


def line_chart(c):
    """the Chart the quarters are measured on: the bent spine's, or one of the straight spine (a c on the real line)"""
    c = complex(c)
    if c not in _LINE: _LINE[c] = chart(c) or Chart(c, pts=np.array([0j, root(c) / 2]))
    return _LINE[c]


_LINE = {}
FAMILY = True                        # a point carries a weight, and step 2 adds the c of c's family at that weight; step 1 is made about the lines of c's partner (the rule, version 7: family, _kept_family); False: versions 1 to 6
TOP = True                           # beside the page across, nearer the upright than the arm, a quarter is made beyond the upright's end as well (the rule, version 6); False: versions 1 to 5
SAME = 0.01                          # a quarter is made where the place it lays the point onto is measured back as that place, within this (0: not asked)


def _kept_piece(c, X, Y, H, g, rounds=ROUNDS, bail=BAIL):
    """kept() where a quarter ends at the partings: step 1 is lay(), measured on the spine as it is (Chart), and
    it is made where the point's own flat place, the place it is laid onto, and the way to that place from the
    line the quarter is made about (two places on it, a third and two thirds of the way) all lie on the middle
    bulb's side of the ends:
        the upright page (a quarter about the spine)   beyond neither end of the spine. What hangs on the arm's
                                                       ends stands up with the bulb: the whole of it lies between
                                                       the spine's ends.
        the page across (about the arm, the upright)   beyond none of the four ends: the turned quarter is cut at
                                                       45 degrees either side of the arm, and of what hangs on an
                                                       end only a slice would fall inside.
    No quarter is made beyond an end of the spine itself (as _kept_bent). Step 2 is the same step."""
    lie = _piece_fold(c)
    X = np.asarray(X, float); shape = X.shape; z = (X + 1j * np.asarray(Y, float)).ravel(); h = (np.asarray(H, float) + 0 * X).ravel().copy()
    alive = np.arange(z.size); out = np.zeros(z.size, bool)
    for _ in range(rounds):
        lie(z, h)
        a, b, d = g(z.real, z.imag, h); z = a + 1j * b + c; h = d
        ok = (z.real * z.real + z.imag * z.imag + h * h) < bail * bail
        if not ok.all(): z, h, alive = z[ok], h[ok], alive[ok]
        if alive.size == 0: break
    out[alive] = True
    return out.reshape(shape)


def _piece_fold(c):
    """step 1 of _kept_piece for c -> a function (z, h) that lays the points down where they are (the two arrays are
    changed in place)"""
    Ch = line_chart(c); P = piece(c); L = Ch.half; op = opening(c); a0, l0 = Ch.at(np.array([0.0])); a0, l0 = a0[0], l0[0]
    phi = arm_angle(c) if ACROSS in ('arm', 'ends', 'oblique') else 90.0; ca, sa = (0.0, 1.0) if phi == 90.0 else (math.cos(math.radians(phi)), math.sin(math.radians(phi)))
    adir = -1j * l0 * ca + l0 * sa                                        # the arm's direction at 0

    def lie(z, h):
        near = (np.abs(z) < PIECE_LIM) & (h != 0)
        if near.any():
            i = np.nonzero(near)[0]; x, y, ok = Ch.of(z[i]); x2, y2, h2, page = lay(x, y, h[i], op, phi)
            mv = ok & (page > 0) & (np.abs(x2) < L)
            if mv.any():
                j = i[mv]; at, left = Ch.at(x2[mv]); to = at + y2[mv] * left; arm = page[mv] == 2; fr = np.where(arm, a0 + (x2[mv] * ca + y2[mv] * sa) * adir, at)
                x3, y3, _ok = Ch.of(to); same = (np.abs(to) < PIECE_LIM) & (np.abs(x3 - x2[mv]) < SAME) & (np.abs(y3 - y2[mv]) < SAME) if SAME else True
                clear = same & ~(P.beyond(z[j]) | P.beyond(fr + (to - fr) / 3) | P.beyond(fr + (to - fr) * 2 / 3) | P.beyond(to))
                if arm.any():
                    k = np.nonzero(arm)[0]; zk, fk, tk = z[j][k], fr[k], to[k]; own = P.beyond(zk, True)
                    way = P.beyond(fk + (tk - fk) / 3, True) | P.beyond(fk + (tk - fk) * 2 / 3, True) | P.beyond(tk, True)
                    if TOP: way &= (np.abs(y[mv][k]) >= np.abs(h[j][k]))          # (nearer the upright than the arm: the place it is laid onto may lie beyond the arm's end)
                    clear[k] &= ~(own | way)
                z[j[clear]] = to[clear]; h[j[clear]] = h2[mv][clear]
    return lie


def _kept_bent(c, X, Y, H, g, rounds=ROUNDS, bail=BAIL):
    """kept() where the middle bulb's spine is bent: step 1 is made in the spine's own measure, x how far along the
    spine from 0 and y how far to the left of it, square to it (Chart). The quarters are the same quarters: a point
    laid down about the spine comes to lie at the spine's place x, to its side by its old height. L is the spine's
    length from 0 to the root, A how far the arm's end lies from the spine. Step 2 is the same step. No quarter is
    made beyond an end, the upright's neither (BEYOND_BENT): the bulb in line there has a bent spine of its own, and
    a point laid down beyond the upright's end comes to lie further from the spine than the bulb is wide, where
    "to the left of the spine" names no place of the bulb (c = 0.26845+0.54255i, formula_look's grid: 1432 kept
    places further than 0.056 from the test's solid with that quarter, 168 without; 0.818 and 0.823 in space).

    Measured against the test (against_space, both of either; the pages of against for Twisted): Twisted 0.739
    (pages 0.935, 0.782, 0.681), where the fold about the straight line along the spine's direction at 0 has 0.625
    and about the line along conj(D), as the formula was, 0.557 (pages 0.935, 0.461, 0.708). The Rabbit 0.864
    (straight 0.862).
    c = 0.2819+0.5301i 0.871 (0.866), c = -0.5044+0.5628i 0.792 (0.792), c = 0.26845+0.54255i 0.823 (0.701 along
    conj(D)), c = -0.1+0.75i 0.830 (0.774 along conj(D)); the last four on formula_look's grid."""
    lie = _bent_fold(c)
    X = np.asarray(X, float); shape = X.shape; z = (X + 1j * np.asarray(Y, float)).ravel(); h = (np.asarray(H, float) + 0 * X).ravel().copy()
    alive = np.arange(z.size); out = np.zeros(z.size, bool)
    for _ in range(rounds):
        lie(z, h)
        a, b, d = g(z.real, z.imag, h); z = a + 1j * b + c; h = d
        ok = (z.real * z.real + z.imag * z.imag + h * h) < bail * bail
        if not ok.all(): z, h, alive = z[ok], h[ok], alive[ok]
        if alive.size == 0: break
    out[alive] = True
    return out.reshape(shape)


def _bent_fold(c):
    """step 1 of _kept_bent for c -> a function (z, h) that lays the points down where they are (in place)"""
    Ch = chart(c); L, A, q = measures(c); reach = L + (A if np.isfinite(A) else L)

    def lie(z, h):
        near = np.abs(z) < reach
        if near.any():
            i = np.nonzero(near)[0]; x, y, ok = Ch.of(z[i]); x2, y2, h2, _up = fold(x, y, h[i], L, q, A=A, beyond=BEYOND_BENT)
            mv = ok & ((x2 != x) | (y2 != y) | (h2 != h[i])) & (np.abs(x2) < L)
            if mv.any(): j = i[mv]; at, left = Ch.at(x2[mv]); z[j] = at + y2[mv] * left; h[j] = h2[mv]
    return lie


def _round_c(c, z, p):
    """f = z*z + c made p times on z -> f^p(z) - z, the multiplier (f^p)'(z), and their slopes in c and in z"""
    w = z; dz = 1 + 0j; dc = 0j; ddz = 0j; dcz = 0j
    for _ in range(p):
        ddz = 2 * (dz * dz + w * ddz); dcz = 2 * (dc * dz + w * dcz); dz, dc = 2 * w * dz, 2 * w * dc + 1; w = w * w + c
    return w - z, dz, dc, dz - 1, dcz, ddz


def multiplier(c):
    """the multiplier of the cycle 0 is drawn to: by how much one round scales and turns what lies beside the cycle
    (its size is less than 1; 0 at the centre of the bulb of the Mandelbrot set that c lies in) -> (multiplier, a
    point of the cycle), or (None, None) where 0 is drawn to no cycle"""
    c = complex(c); p = period(c)
    if p < 1: return None, None
    z = 0j
    for _ in range(4000): z = z * z + c
    for _ in range(60):
        F, m, Fc, Fz, mc, mz = _round_c(c, z, p)
        if abs(F) < 1e-15 or Fz == 0: break
        z -= F / Fz
    return _round_c(c, z, p)[1], z


_FAMILY = {}
FAMILY_N = 33                        # how many c's of a family are kept (w from -1 to 1 in equal parts; between them a straight line)


def family(c, steps=4):
    """THE FAMILY OF c (version 7): c with its twist made w times as large, for w from -1 to 1 -> (the w's, their
    c's), or None where c has no twist (the family is c alone).

    Where 0 is drawn to a cycle of two or more points, by the multiplier m of that cycle (multiplier): the c of the
    same bulb of the Mandelbrot set whose cycle's multiplier is  Re m + i w Im m.  One round scales as much along
    the spine for every w, and turns w times as far. It is walked to from c, the multiplier's imaginary part
    changed by a small part at each step, c and the cycle's point found again by Newton's rule.
        w = 1    c itself.
        w = 0    the PARTNER of c (partner): the twist taken out. Its fractal is its own mirror image in its spine
                 (as nearly as the Rabbit's is), and its spine is straight.
        w = -1   the TWIN of c: the twist the other way. Near the middle bulb its fractal is the mirror image of
                 c's in the partner's spine (Twisted: within 0.3 of 0, 0.076 of the places of either belong to one
                 alone; c against its own mirror image 0.326; c against its partner 0.181).
    One bulb alone, or dust (0 leaves): Re c + i w Im c. The partner lies on the real line and the twin is the
    conjugate of c, whose fractal is the mirror image of c's in the real line, place for place.
    A c whose multiplier is real (the Basilica, the Rabbit, every centre, every c on the real line) has no twist."""
    c = complex(c)
    if c in _FAMILY: return _FAMILY[c]
    p = period(c); ws = np.linspace(-1, 1, FAMILY_N); out = None
    if p <= 1:
        if abs(c.imag) > 1e-6: out = (ws, c.real + 1j * ws * c.imag)
    else:
        m, z = multiplier(c)
        if m is not None and abs(m.imag) > 1e-9:
            c2 = c; cs = [c]; w0 = 1.0
            for w in ws[::-1][1:]:
                for s_ in np.linspace(w0, w, steps + 1)[1:]:
                    t = complex(m.real, s_ * m.imag)
                    for _ in range(40):
                        F, mm, Fc, Fz, mc, mz = _round_c(c2, z, p); G = mm - t; det = Fc * mz - Fz * mc
                        if det == 0: break
                        c2 -= (F * mz - Fz * G) / det; z -= (Fc * G - mc * F) / det
                        if abs(F) + abs(G) < 1e-14: break
                w0 = w; cs.append(complex(c2))
            cs = np.array(cs[::-1]); mid = complex(cs[FAMILY_N // 2]); m0, _z = multiplier(mid) if period(mid) == p else (None, None); m1, _z = multiplier(complex(cs[0])) if period(complex(cs[0])) == p else (None, None)
            if m0 is not None and m1 is not None and abs(m0 - m.real) < 1e-6 and abs(m1 - np.conj(m)) < 1e-6 and abs(mid - c) > 1e-6: out = (ws, cs)      # (else Newton's rule left the bulb, or c is a centre typed to six places: no twist)
    _FAMILY[c] = out; return out


def partner(c):
    """the c whose lines step 1 is made about (version 7): c with its twist taken out (family, w = 0); c itself
    where it has no twist"""
    F = family(c); return complex(c) if F is None else complex(F[1][FAMILY_N // 2])


def weigh(r):
    """by how much a point's weight is multiplied where it is laid down (version 7). r: how far off its page the
    point stands, over its height, from -1 to 1 -> r (3 - r r) / 2: 1 and -1 on the two walls of the cell, 0 on the
    page, and level at both walls"""
    return r * (3 - r * r) / 2


def _kept_family(c, X, Y, H, name, rounds=ROUNDS, bail=BAIL):
    """kept() for a c that has a twist (version 7).

    WHY. Round the spine lie the flat page's left half, the upright page's upper half, the flat page's right half
    and the upright page's lower half. The quarter turn lays the cell beside the upper half onto the right half.
    On the wall to the right the point it lays a point onto is that point's own image in the flat page: the wall
    fits for every c. On the wall to the left it is the point's mirror image in the spine: the wall fits only if
    what is followed from there on is the mirror image of c's fractal. That is the fractal of c's twin (family).
    So the cell is given the whole family between its walls: c on the wall that fits, the twin on the other wall,
    the partner on the page between them. The same holds about the arm and about the upright.

    THE RULE. A point carries a weight w, 1 at first. The lines are the partner's: step 1 is the partner's step 1,
    whole. Where step 1 lays the point down, with x along the spine, y to its left and h the height before:
        r = -y / h   beside the upright page        r = x / h   beside the page across
        w <- w * weigh(r)
    and step 2 adds c_w, the c of the family at w. A point that is never laid down keeps w = 1: the flat page is
    c's own fractal, and so is what stands over it up to the first wall. On the pages themselves w = 0: they show
    the partner's fractal."""
    ws, cs = family(c); c0 = partner(c); g = STEPS[name]; kind = 'piece' if piece(c0) is not None else 'bent' if (BENT and chart(c0) is not None) else 'line'
    if kind == 'piece': Ch = line_chart(c0); lie = _piece_fold(c0)
    elif kind == 'bent': Ch = chart(c0); lie = _bent_fold(c0)
    else:
        e = complex(spine_dir(c0)); e2 = e * e; one = period(c0) <= 1; L = np.inf if one else abs(root(c0)); q = 1 if one else meet(c0); A = np.inf if one else arm_end(c0); op = opening(c0)
    X = np.asarray(X, float); shape = X.shape; z = (X + 1j * np.asarray(Y, float)).ravel(); h = (np.asarray(H, float) + 0 * X).ravel().copy()
    w = np.ones(z.size); alive = np.arange(z.size); out = np.zeros(z.size, bool)
    for _ in range(rounds):
        if kind == 'line':
            v = z * np.conj(e); x, y = v.real, v.imag; x2, y2, h2, up = fold(x, y, h, L, q, A=A, open_=op); mv = np.nonzero(((x2 != x) | (y2 != y) | (h2 != h)) & ~up)[0]; hb = h
        else:
            zb = z.copy(); hb = h.copy(); lie(z, h); mv = np.nonzero((z != zb) | (h != hb))[0]
            if mv.size: x, y, _ok = Ch.of(zb[mv])
        if mv.size:
            xm, ym = (x[mv], y[mv]) if kind == 'line' else (x, y); w[mv] *= weigh(np.clip(np.where(np.abs(ym) <= np.abs(xm), -ym, xm) / hb[mv], -1, 1))
        cw = np.interp(w, ws, cs.real) + 1j * np.interp(w, ws, cs.imag)
        if kind == 'line':
            a, b, d = g(x2, y2, h2)
            if FOLD == 'turn': b, d = np.where(up, UP * d, b), np.where(up, -UP * b, d)
            else: b, d = np.where(up, _sign(b) * np.abs(d), b), np.where(up, _sign(d) * np.abs(b), d)
            z = (a + 1j * b) * e2 + cw; h = d
        else: a, b, d = g(z.real, z.imag, h); z = a + 1j * b + cw; h = d
        ok = (z.real * z.real + z.imag * z.imag + h * h) < bail * bail
        if not ok.all(): z, h, w, alive = z[ok], h[ok], w[ok], alive[ok]
        if alive.size == 0: break
    out[alive] = True
    return out.reshape(shape)


def mandel(X, Y, H, rounds=ROUNDS, bail=BAIL):
    """THE MANDELBROT SOLID: the points (X + iY, H) of space that, taken as c, keep 0 -> kept (bool). 0 is followed by
    step 2 alone (STEP), the height keeping its sign, and the point is added whole: z <- w + (X + iY), h <- k + H.
    No quarter is made, so this is not yet the formula's own solid (test 5 waits for tests 3 and 4). On the flat page
    (H = 0) it is the Mandelbrot set."""
    X = np.asarray(X, float); shape = X.shape; cz = (X + 1j * np.asarray(Y, float)).ravel(); ch = (np.asarray(H, float) + 0 * X).ravel()
    z = np.zeros_like(cz); h = np.zeros_like(ch); alive = np.arange(cz.size); out = np.zeros(cz.size, bool)
    for _ in range(rounds):
        a, b, d = STEPS[STEP](z.real, z.imag, h, size=False); z = (a + 1j * b) + cz; h = d + ch
        ok = (z.real * z.real + z.imag * z.imag + h * h) < bail * bail
        if not ok.all(): z, h, cz, ch, alive = z[ok], h[ok], cz[ok], ch[ok], alive[ok]
        if alive.size == 0: break
    out[alive] = True
    return out.reshape(shape)


def cut(c, plane, step=None, e=None, frame=None, lim=1.0, n=420, rounds=ROUNDS):
    """a cut through 0: plane 'xy' (flat), 'xz' (upright over the spine), 'yz' (across). `frame`: the direction the
    cut's x runs along (else e)."""
    f = complex((spine_dir(c) if e is None else e) if frame is None else frame)
    s = np.linspace(-lim, lim, n); A, Bb = np.meshgrid(s, s[::-1]); Z0 = np.zeros_like(A)
    x, y, h = (A, Bb, Z0) if plane == 'xy' else (A, Z0, Bb) if plane == 'xz' else (Z0, A, Bb)
    zz = (x + 1j * y) * f
    return kept(c, zz.real, zz.imag, h, step, e, rounds)


# ------------------------------------------------------------------------------------------------ where a fold breaks
def _own(c):
    """the fold's own measure -> (the place of x along the spine and y to its left; the spine's length L from 0 to
    the root, 0.5 where no bulb hangs on the middle bulb)"""
    c = complex(c)
    if period(c) <= 1:
        e = spine_dir(c); return (lambda x, y: (np.asarray(x, float) + 1j * np.asarray(y, float)) * e), 0.5
    Ch = line_chart(c)

    def place(x, y):
        x = np.asarray(x, float); y = np.asarray(y, float) + 0 * x; at, left = Ch.at(x.ravel()); return (at + y.ravel() * left).reshape(x.shape)
    return place, float(measures(c)[0])


def seams(c, n=200, eps=0.004):
    """HOW WELL THE CELLS OF STEP 1 FIT EACH OTHER. Two cells meet on a plane where two of |x|, |y|, |h| are equal:
    the flat cell and the upright page's, the flat cell and the page across's, the upright page's and the page
    across's, and the two quarters of the page across. Each of the four comes with the two sizes of one sign and
    of opposite signs: eight planes. On each, n * n pairs of points eps either side of it are asked -> (of the
    points either side keeps, the share one side alone keeps, all eight planes together; the eight shares).

    WHY THE TURN BREAKS THERE, AND WHY NOTHING OF ITS KIND MENDS IT. Round the spine lie four half pages: the flat
    page's left half, the upright page's upper half, the flat page's right half, the upright page's lower half.
    Step 1 leaves the flat cell alone, so beside the left half the solid is what part B's step makes of the left
    half, and beside the right half of the right half. A quarter turn fills the cell between them with one of the
    two, turned. On the plane where that cell meets the other half the solid over the left half then meets the
    solid over the right half, turned: they fit only where the one is the mirror image of the other in the spine.
    That holds for every c on the real line (the Basilica, San Marco: 0.001, 0.002 here, the width of eps). It
    nearly holds where c is the centre of its bulb of the Mandelbrot set (the Rabbit 0.017, c = 0.2819+0.5301i
    0.030). It fails as c leaves the centre, because the round then turns the bulb about the point it draws
    everything to, and that point is no longer 0: half way from that centre to Twisted 0.094, Twisted 0.243.
    Twisted's bulbs wind one way; their mirror images wind the other way.

    Tried, all of either kept on the eight planes by one side alone:
        the mirror (FOLD = 'mirror')          0.003 and less for every c: the break moves onto the pages (faces).
        the turn measured on the bulb's own   the bulb laid out so that each of its rays and the ray's mirror
        rays                                  partner are mirror images (a table for every c): the Rabbit 0.006,
                                              c = 0.2819+0.5301i 0.008, Twisted 0.114. With the rays drawn as the
                                              round carries them onto each other: Twisted 0.221.
        the turn made larger or smaller so    the Rabbit 0.014, c = 0.2819+0.5301i 0.023, half way 0.080,
        that the solid's corner on one        Twisted 0.215: the corners differ by 3 parts in 100, the pictures
        diagonal comes onto the next          on them by far more.
    """
    c = complex(c); place, L = _own(c); T = min(0.45, 0.8 * L); t, u = np.meshgrid(np.linspace(0.02, T, n), np.linspace(0, 1, n)); out = []

    def ask(x, y, h): z = place(x, y); return kept(c, z.real, z.imag, h)

    def both(A, Bb): a = ask(*A); b = ask(*Bb); return int((a ^ b).sum()), int((a | b).sum())
    w = t + u * (T - t) + eps
    for sg in (1, -1): x = (2 * u - 1) * t * 0.95; out.append(both((x, t + eps, sg * (t - eps)), (x, t - eps, sg * (t + eps))))      # the two quarters of the page across
    for sg in (1, -1): out.append(both((t + eps, w, sg * (t - eps)), (t - eps, w, sg * (t + eps))))                                  # flat | across
    for sg in (1, -1): out.append(both((w, t + eps, sg * (t - eps)), (w, t - eps, sg * (t + eps))))                                  # flat | upright
    for sg in (1, -1): out.append(both((t + eps, sg * (t - eps), w), (t - eps, sg * (t + eps), w)))                                  # upright | across
    return sum(a for a, b in out) / max(1, sum(b for a, b in out)), [a / max(1, b) for a, b in out]


def walls(c, n=400000, eps=0.004, R=None, seed=5):
    """HOW OFTEN THE SOLID BREAKS ON THE PLANES THAT THE RULE'S OWN CELLS SHARE, whatever the page across is (ACROSS).
    seams asks on version 1's eight planes, which are no cell's walls where the page across leans. Here n pairs of
    points eps apart are drawn anywhere within R of 0 (on the spine's measure; R: 0.53 of the spine's half length,
    0.5 at most) -> (of the pairs that lie in two cells and of which either point is kept, the share of which one
    alone is kept; the same share for the pairs that lie in one cell, which is the skin itself crossing between
    two points; for each two cells that meet: how many of how many). Cells: 0 the flat page's, 1 the upright
    page's, 2 the page across's near the arm, 3 the page across's near the upright. A wall that fits has the share
    of the pairs in one cell."""
    c = complex(c); Ch = line_chart(c); phi = arm_angle(c) if ACROSS != 'square' else 90.0; R = min(0.5, 0.53 * Ch.half) if R is None else R
    ca, sa = math.cos(math.radians(phi)), math.sin(math.radians(phi)); rng = np.random.default_rng(seed)
    P = rng.uniform(-R, R, (n, 3)); d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; Q = P + eps * d

    def cell(X):
        x, y, h = X[:, 0], X[:, 1], X[:, 2]; b, dd = np.abs(y), np.abs(h)
        if phi != 90.0 and ACROSS == 'ends':
            N = ends_frame(phi)[2]; a = np.abs(sa * x - ca * y + ca * h) / N; near = np.abs(ca * x + sa * y) >= np.abs(ca * x - sa * h)
        elif phi != 90.0 and ACROSS == 'oblique': a, b = np.abs(x - y * (ca / sa)), np.abs(y / sa); near = b >= dd
        elif phi != 90.0 and ACROSS == 'arm': a = np.abs(x * sa - y * ca); near = np.abs(x * ca + y * sa) >= dd
        else: a = np.abs(x); near = b >= dd
        flat = (dd <= a) & (dd <= b); xz = ~flat & (b <= a); return np.where(flat, 0, np.where(xz, 1, np.where(near, 2, 3)))

    def keep(X): at, left = Ch.at(X[:, 0]); z = at + X[:, 1] * left; return kept(c, z.real, z.imag, X[:, 2])
    kp, kq, cp, cq = keep(P), keep(Q), cell(P), cell(Q); either = kp | kq; diff = kp ^ kq; same = cp == cq; pairs = {}
    for a, b in ((0, 1), (0, 2), (1, 3), (2, 3)):
        m = (((cp == a) & (cq == b)) | ((cp == b) & (cq == a))) & either; pairs[(a, b)] = (int(diff[m].sum()), int(m.sum()))
    return float(diff[~same & either].sum()) / max(1, int((~same & either).sum())), float(diff[same & either].sum()) / max(1, int((same & either).sum())), pairs


def faces(c, n=260, eps=0.004):
    """THE TWO FACES OF A PAGE: the points eps to the left of the upright page against those eps to its right, and
    the same either side of the page across -> for each page, of the points either face keeps, the share one face
    alone keeps. A turn lays both faces onto one place of the flat page (0.001 for the Rabbit, 0.046 and 0.052
    for Twisted). The mirror lays them onto the two halves of the flat page: the Rabbit 0.059 and 0.027,
    c = 0.2819+0.5301i 0.093 and 0.053, Twisted 0.314 and 0.464."""
    c = complex(c); place, L = _own(c); T = min(0.9, 1.6 * L); u, v = np.meshgrid(np.linspace(-L, L, n) * 0.97, np.linspace(0.01, T, n)); w = np.linspace(-T, T, n)[None, :] + 0 * u

    def ask(x, y, h): z = place(x, y); return kept(c, z.real, z.imag, h)
    a, b = ask(u, eps + 0 * u, v), ask(u, -eps + 0 * u, v); d, f = ask(eps + 0 * u, w, v), ask(-eps + 0 * u, w, v)
    return float((a ^ b).sum()) / max(1, int((a | b).sum())), float((d ^ f).sum()) / max(1, int((d | f).sum()))


# ------------------------------------------------------------------------------------------------ pictures
def sheet(masks, path, gap=6):
    hgt = max(m.shape[0] for m in masks); wid = sum(m.shape[1] for m in masks) + gap * (len(masks) - 1)
    im = Image.new('RGB', (wid, hgt), (255, 255, 255)); x = 0
    for m in masks:
        a = m if m.ndim == 3 else np.repeat(np.where(m, 40, 245).astype(np.uint8)[:, :, None], 3, 2)
        im.paste(Image.fromarray(a, 'RGB'), (x, 0)); x += m.shape[1] + gap
    os.makedirs(os.path.dirname(path), exist_ok=True); im.save(path)


def overlay(t, f):
    """test and formula in one picture: grey both, blue the test alone, red the formula alone"""
    img = np.zeros(t.shape + (3,), np.uint8) + 245
    img[t & f] = (60, 60, 60); img[t & ~f] = (40, 90, 220); img[~t & f] = (220, 70, 40)
    return img


def solid(c, path, step=None, e=None, lim=1.6, n=300, rounds=36, el=38.0, az=0.0, size=(900, 620), zoom=1.0, V=None):
    """a shaded picture of the kept shape: the volume on a grid, lit, seen from el degrees above the plate; az rotates the plate"""
    from scipy import ndimage as ndi
    s = np.linspace(-lim, lim, n); hs = np.linspace(-lim * 0.62, lim * 0.62, int(n * 0.62))
    if V is None:
        V = np.zeros((n, n, len(hs)), bool); A, Bb = np.meshgrid(s, s, indexing='ij')
        for j, hh in enumerate(hs): V[:, :, j] = kept(c, A, Bb, np.full_like(A, hh), step, e, rounds)
    f = ndi.gaussian_filter(V.astype(np.float32), 1.0)
    edge = V & ~ndi.binary_erosion(V, border_value=1); ix, iy, ih = np.nonzero(edge)
    gx, gy, gh = [g[ix, iy, ih] for g in np.gradient(f)]
    nrm = np.sqrt(gx * gx + gy * gy + gh * gh) + 1e-9; nx, ny, nz = -gx / nrm, -gy / nrm, -gh / nrm
    px, py, pz = s[ix], s[iy], hs[ih]
    ca, sa = math.cos(math.radians(az)), math.sin(math.radians(az))
    qx = px * ca - py * sa; qy = px * sa + py * ca; mx = nx * ca - ny * sa; my = nx * sa + ny * ca
    ce, se = math.cos(math.radians(el)), math.sin(math.radians(el)); u = size[0] / (2 * lim) * zoom
    sx = size[0] / 2 + qx * u; sy = size[1] / 2 - (qy * se + pz * ce) * u; dep = qy * ce - pz * se
    L = np.array([-0.35, -0.45, 0.82]); L = L / np.linalg.norm(L)
    shade = np.clip(0.25 + 0.75 * (mx * L[0] + my * L[1] + nz * L[2]), 0.08, 1.0); facing = (-my * ce + nz * se) > -0.2
    W_, Hh = size; zb = np.full(W_ * Hh, np.inf, np.float32); sh = np.zeros(W_ * Hh, np.float32)
    m = int(math.ceil((s[1] - s[0]) * u)) + 1; offs = np.arange(m) - (m - 1) / 2.0
    for dy in offs:
        for dx in offs:
            ax = np.floor(sx + dx).astype(np.int64); ay = np.floor(sy + dy).astype(np.int64)
            inb = (ax >= 0) & (ax < W_) & (ay >= 0) & (ay < Hh) & facing; at = (ay * W_ + ax)[inb]; dd = dep[inb].astype(np.float32)
            np.minimum.at(zb, at, dd); win = dd <= zb[at]; sh[at[win]] = shade[inb][win]
    hit = np.isfinite(zb); img = np.full((W_ * Hh, 3), 250, np.uint8)
    img[hit] = np.clip(np.array([205, 196, 178], np.float32)[None, :] * sh[hit][:, None], 0, 255).astype(np.uint8)
    os.makedirs(os.path.dirname(path), exist_ok=True); Image.fromarray(img.reshape(Hh, W_, 3), 'RGB').save(path)
    return V


# ------------------------------------------------------------------------------------------------ against the test
def test_cuts(k, way=3, across=True, lim=1.0, n=420):
    """the test (lie.kept) on the three pages through the middle bulb's middle, in the frame of the middle bulb's
    spine as the test has it (the straight stretch from its root to its far end) -> ([xy, xz, yz], that direction
    in the fractal's own plane). Kept in cache."""
    import base as B, wish as W, lie as LI
    path = os.path.join(B.CACHE, 'formula_test_%d_w%d_%d_%d_%g.npz' % (k, way, int(across), n, lim))
    rot = np.exp(1j * np.deg2rad(B.F[k]['angle']))
    if os.path.isfile(path): Z = np.load(path); return list(Z['cuts']), complex(Z['frame'])
    G = W.geo(k); z = G['bodies'][G['mid']]['line']; d = z[-1] - z[0]; ep = d / abs(d); mid = (z[0] + z[-1]) / 2
    s = np.linspace(-lim, lim, n); A, Bb = np.meshgrid(s, s[::-1]); Z0 = np.zeros_like(A); outs = []
    for plane in ('xy', 'xz', 'yz'):
        x, y, h = (A, Bb, Z0) if plane == 'xy' else (A, Z0, Bb) if plane == 'xz' else (Z0, A, Bb)
        kp, _n = LI.kept(k, (mid + (x + 1j * y) * ep).ravel(), h.ravel(), way=way, across=across); outs.append(kp.reshape(A.shape))
    np.savez_compressed(path, cuts=np.array(outs), frame=ep / rot); return outs, ep / rot


def against(k, step=None, way=3, lim=1.0, n=420, e=None, draw=True, tag=''):
    """the formula against the test on the three pages through the middle bulb -> for the flat page, the upright
    page, the page across: of the places either keeps, the share both keep"""
    name, c = FRACTALS[k]; T, fr = test_cuts(k, way, True, lim, n); out = []; pics = []
    for t, plane in zip(T, ('xy', 'xz', 'yz')):
        f = cut(c, plane, step, e, frame=fr, lim=lim, n=n); out.append(float((t & f).sum()) / max(1, int((t | f).sum()))); pics.append(overlay(t, f))
    if draw: sheet(pics, os.path.join(LOOKS, 'formula_against_%d%s.png' % (k, tag)))
    return out


def test_space(k, way=3, step=0.025):
    """the test on a grid of space round the middle bulb, in the frame of test_cuts -> (kept, x, y, h of the grid,
    the frame's direction). Kept in cache."""
    import base as B, wish as W, lie as LI
    xs = np.arange(-1.7, 1.7001, step) if k == 0 else np.arange(-1.0, 1.0001, step)
    ys = np.arange(-0.95, 0.9501, step) if k == 0 else np.arange(-1.0, 1.0001, step); hs = np.arange(-0.8, 0.8001, step)
    X, Y, H = np.meshgrid(xs, ys, hs, indexing='ij'); path = os.path.join(B.CACHE, 'formula_space_%d_w%d_%g.npz' % (k, way, step))
    rot = np.exp(1j * np.deg2rad(B.F[k]['angle']))
    if os.path.isfile(path): Z = np.load(path); return Z['V'], X, Y, H, complex(Z['frame'])
    G = W.geo(k); z = G['bodies'][G['mid']]['line']; d = z[-1] - z[0]; ep = d / abs(d); mid = (z[0] + z[-1]) / 2
    kp, _n = LI.kept(k, (mid + (X + 1j * Y) * ep).ravel(), H.ravel(), way=way, across=True); V = kp.reshape(X.shape)
    np.savez_compressed(path, V=V, frame=ep / rot); return V, X, Y, H, ep / rot


def against_space(k, step=None, way=3, e=None, rounds=60):
    """the formula against the test in space -> (of the places either keeps, the share both keep; the share of the
    test's places the formula keeps; what the formula keeps besides, as a share of the test's places)"""
    name, c = FRACTALS[k]; V, X, Y, H, fr = test_space(k, way); Z = (X + 1j * Y) * fr
    f = kept(c, Z.real, Z.imag, H, step, e, rounds); n = max(1, int(V.sum()))
    return float((V & f).sum()) / max(1, int((V | f).sum())), float((V & f).sum()) / n, float((~V & f).sum()) / n


if __name__ == '__main__':
    t0 = time.time(); ways = ('far', 'top', 'side', 'ball', 'flat', 'three') if '--all' in sys.argv else ('far', 'flat', 'three')
    for k, (name, c) in FRACTALS.items():
        e = spine_dir(c); r = root(c)
        print('%-9s c = %s   period %d   e at %.2f degrees   root %.4f%+.4fi (%.4f from 0, at %.2f degrees)   %d bulbs meet there' % (
            name, c, period(c), math.degrees(math.atan2(e.imag, e.real)), r.real, r.imag, abs(r), math.degrees(math.atan2(r.imag, r.real)), meet(c)))
        sheet([cut(c, p, lim=1.9 if p == 'xy' else 1.1, n=560) for p in ('xy', 'xz', 'yz')], os.path.join(LOOKS, 'formula_cuts_%d.png' % k))
        try:
            for st in ways:
                a = against(k, st, tag='' if st == STEP else '_' + st); b = against_space(k, st)
                print('   %-6s pages: flat %.3f  upright %.3f  across %.3f    space: both of either %.3f  of the test kept %.3f  besides the test %.3f   (%.0f s)' % (
                    (st,) + tuple(a) + tuple(b) + (time.time() - t0,)))
        except Exception as err: print('   (the test could not be run here: %s)' % err)
        if '--seams' in sys.argv:
            for f in ('turn', 'mirror'):
                FOLD = f; a = seams(c); b = faces(c)
                print('   %-6s the cells: one side alone keeps %.4f of what either keeps (%s)   the faces of the upright page %.4f, of the page across %.4f' % (f, a[0], ' '.join('%.3f' % v for v in a[1]), b[0], b[1]))
            FOLD = 'turn'
        if '--solid' in sys.argv:
            az = -math.degrees(math.atan2(e.imag, e.real)) + 180
            solid(c, os.path.join(LOOKS, 'formula_solid_%d.png' % k), az=az + 20); solid(c, os.path.join(LOOKS, 'formula_top_%d.png' % k), el=75, az=az)
