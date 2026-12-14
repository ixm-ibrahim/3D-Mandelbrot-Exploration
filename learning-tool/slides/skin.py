# -*- coding: utf-8 -*-
"""skin.py : what goes on a bulb's skin between its flat bulbs and its vertical bulbs, by the manual approach: the
wish of part C's slide 1 (..\\c1: the yz line) and of part D's slide 3. (How a bare triangle is filled, part D's
slides 1 and 2: mid.py.)

THE NAMES. A bulb has three directions of its own: x along its spine, y across the spine in the flat plane, z up.
They go with the bulb: where its spine bends, they bend with it. The bulbs that hang on a bulb are named by the two
directions they lie in:

    xy bulbs   the flat bulbs: they hang on the bulb's edge, in the flat plane (parts A and B)
    xz bulbs   the vertical bulbs: the same bulbs, stood upright over the spine (part C; wish.py, approach 3)
    yz bulbs   the bulbs of the yz line here: round the bulb, across its spine

Cut the solid of part C across the spine, through the bulb over the middle of the spine: the cut is a square on its
corner, with an xy bulb at the left and the right corner and an xz bulb at the upper and the lower one. Its four
sides are bare and straight: the SEAM between an xy bulb and its xz bulb. The flat fractal has nothing like it: its
edge bends all the way, and bulbs hang all along it.

The wish of part C's slide 1: THE LINE: 90, 45, 90. Name the bulbs on a bulb's edge by degrees: 0 at an end of the spine, 90
over (under) its middle, 45 halfway between. The seam joins two 90 bulbs: the xz bulb and the xy bulb are the same
bulb, once stood upright and once flat. So the bulb halfway along the line is a 45 bulb, and from it to either end
the line is what the flat fractal has between a 45 bulb and a 90 bulb: that stretch of the edge, with the bulbs that
hang on it, twice. All four quarters of the bulb are placed at once:

    the solid's own WEDGES: of each quarter the part of the swollen bulb between its middle, its 45 bulb and its
    90 bulb, with the bulbs that hang on the edge from the 45 bulb to the 90 bulb,
      1  stood upright about the spine (as part C stands a bulb upright: what is left of the spine goes up),
      2  turned a quarter round the upright line through the bulb's middle (the spine comes to lie across the bulb:
         its far end at the xy bulb on the left, its root end at the xy bulb on the right),
      3  and laid: the two ends of the spine on the two xy bulbs' roots, the roots of the bulbs over and under
         the middle on the two xz bulbs' roots. The stretch now runs from each xz bulb to the 45 bulbs beside it.
      4  Then those wedges once more, flipped over (half a turn about the line from the middle of the cut through
         the 45 bulb): the second copy runs from the 45 bulb to the xy bulb. On its way over it goes from the xz
         copy's space back into the flat fractal's (THE TWO SPACES OF THE LINE).

(yz_parts, put_yz, where_yz, yz_line. Before, the line was the whole quarter of the edge, from the bulb over the
middle to the end of the spine: 90 to 0. Slides 2 and 3 still stand on that line: put, first_at, loft.)

Step 3 is where the copy is laid into the room it has. HOW A COPY IS LAID:

    EVENLY ROUND  The flat fractal counts the points of a bulb's edge by an angle (0 the root end of the spine, a
                  quarter the bulb over the middle, a half the far end). The rim is laid by that angle: the point
                  that lies the share lam of the way round a quarter of the edge (from an end of the spine to the
                  bulb over or under the middle) comes to lie the same share of a quarter round the middle of the
                  cut. So the bulb halfway round a quarter (the angle 1/8) stands at 45 degrees, halfway between
                  the xy bulb and the xz bulb. (Laid as the flat outline lies it would stand nearer the xz bulb:
                  the outline is longer than it is wide; and on the Twisted fractal it is an S, which would lay an
                  S of its own across the bulb, a second twist over the one that is there.)
                  How far out from the middle the rim lies at each angle is the flat rim's own measure, the mean
                  of its four quarters and of the two ways round a quarter: all four quarters of a cut are alike
                  (the RIM; profile).
    WHOLE BULBS   A bulb that hangs on the rim is not warped. It goes with its root to the root's place on the
                  laid rim, whole: rotated, and made as much larger or smaller, as the stretch of the edge about
                  its root is (STRETCH of the KNOTS' steps to either side) when that stretch is laid on the same
                  stretch of the laid rim.
    A LENS        is the copy's own body: the body's own places are laid into the laid rim by how far along the
                  spine and how far across the bulb they lie (what lies straight across the spine stays straight
                  across the cut), and the body is as thick at a place as the place lies from the laid rim (as
                  the flat body is swollen: as high as a place is far from the edge).

(Which end of the spine goes to which xy bulb is a choice: the other way round the picture is its mirror image.
The choice made here keeps the three directions in their order: spine -> across -> up -> spine.)

The wish of slide 3: THE SKIN BETWEEN. The yz line leaves the skin in triangles: an eighth of it, between
E an end of the spine, T the root of the xz bulb over the middle, and S the root of the xy bulb across from the
middle. Each of its three sides is a line of bulbs:

    E - S   the flat edge: the xy bulbs hang on it
    E - T   the line over the spine: the xz bulbs stand on it
    T - S   the yz line: the yz bulbs

and each of the three is set into the triangle again and again, smaller towards the corner across from it. That is
three FAMILIES of lines; every line of them is the bulb's own rim again, fitted to four roots as the yz line was first:

    x  across the spine. Every xy bulb has a partner on the other side of the spine and each of the two has its
       xz bulb: the same cut can be made through every such PAIR, and the yz line is put into it.
       Smaller towards E. It joins the xy bulb at the angle t of the edge to the xz bulb at t.
    y  along the spine, upright, on either side of it. For an xy bulb at t and the one of its own side at 1/2 - t:
       the rim's two ends on their two roots, its roots over and under the middle on the yz line above and
       below (where that line carries the bulbs that hang t away from the ones over and under the middle). Smaller
       towards S. It joins the xy bulb at t to the yz bulb that is as far from T.
    z  level with the plate, above and below it. For the same two xy bulbs: the rim's two ends on the roots of
       their two xz bulbs, its two side roots on the yz line on either side, where that line carries
       those two bulbs. Smaller towards T. It joins the xz bulb at t to the same yz bulb from the other side.

So one more line of each family across a triangle joins the middles of its three sides, and cuts it into four. Every
copy, the yz line too, is laid by the bulb's own spine (where_own): the four roots are counted from the spine
(how far along it, how far to its left, how high), the copy is laid in those three numbers, and it is laid back
along the spine, so that where the spine bends (Twisted) the copy bends with it; the bulbs on it are carried whole.
(Where the spine is straight, Basilica and Rabbit, that is the same as laying it straight.) So a line across the
spine leaves the spine where the spine is and stands highest over it: its xz bulb stands on the spine.

FROM XY SPACE TO XZ SPACE. The xy bulbs hang where the flat fractal has them, and an xy bulb and its partner need
not hang at the same place of the spine: on the Twisted fractal the two over and under the middle hang at 0.34 and
at 0.66 of the spine's length. The xz bulbs are the same bulbs in a space of their own, a warped one: there each
stands over the spine, and the two of a pair over one place of it (those two over 0.49 and 0.51). On the Basilica
the two spaces are the same, on the Rabbit nearly. A line across the spine goes from the one space to the other
(_laid). Where it leaves an xy bulb it stands at THAT bulb's place of the spine, and climbs the bulb's side there
as the swollen flat body does, straight across the spine; where it meets the xz bulb it stands at the xz bulb's
place. Between the two, how far along the spine a point of the rim lies is mixed by the angle a round the middle of
the cut: cos(a) squared of the xy bulb's place and sin(a) squared of the xz bulb's. So the yz bulb at 45 degrees
stands halfway between the two along the spine as well, and the line leaves both bulbs square to the spine. How far
to the left and how high a point lies is as HOW A COPY IS LAID says. (Laid straight from one xy bulb to the other,
the line was a slanted wall through the bulb: where it left the xy bulbs it lay 36 degrees off the direction
across the spine on the Twisted fractal, and cut through the side of the swollen body.) The lines along the spine
and the level ones are laid as before; they hang on the yz line, and so go with it.

THE BULB'S OWN ARMS (the yz line). On the plate the line is in xy space, and there the way from an xy bulb's root
into the bulb is the bulb's own: its ARM, the line from the root to the bulb's middle that the bulb's shape gives
(as lines.py finds a bent spine: hold the bulb's edge cold, warm the bulb at its middle, and go from the root
straight up the warmth). On the Basilica and the Rabbit that is the straight way across the spine. On the Twisted
fractal it runs along the horn that ends in the xy bulb and meets the spine at 37 degrees, not square to it (the
straight way from the xy bulb's root to the spine even leaves the bulb there). At the height of the xz bulbs' roots
the line is in xz space: straight, square to the spine, through the middle. Between the two: by the height, squared
(_frame). So near the plate the line follows the flat bulb's own shape. The copy is laid in three numbers of its own:
how far off the arms' line, how far along it, how high.
THE ARM IN THE MIDDLE OF ITS NECK (inner). The way up the warmth runs IN the horn, not along its middle: on the
Twisted fractal 0.006 off it (the horn is 0.03 to 0.06 wide there), and its last stretch into the root runs straight
where the horn is hooked. The line's end is the horn rotated about the arm (THE LINE'S END AT AN XY BULB), so the
arm's outer part (ARM_MID) is moved onto the horn's middle: across the arm, to where the body is as far from its
edge on one side as on the other; and it comes into the root along the horn. (Basilica, Rabbit: moved by 0.001.)
THE WEDGES (the yz line). The line is made of the solid part C ends with, not of a stand-in for it. A WEDGE: of
a quarter of the bulb the part between the straight lines from the bulb's middle M to the 90 bulb's root R and to
the 45 bulb's root Q, as the flat solid is swollen there: its own edge with every notch, its own facets, its own
heights; and the side bulbs that hang on the edge from Q to R. M goes to the middle of the cut, R to the xz bulb's
root (flipped over: to the xy bulb's root), and Q onto the cut's diagonal: the 45 bulb stands on it, once (how the
places between go: THE TWO SPACES OF THE LINE; THE LINE'S END AT AN XY BULB). Side bulbs go whole (WHOLE BULBS), on
the laid edge's own points. The wedges are laid as many times as thick as their flat sides are made larger (one
number for the whole line). On its way the line is three pieces, each closed at its cuts (yz_parts, _yz_side).
Where it lies at its end its body is ONE solid, a single surface (yz_fold): nothing shows where two wedges meet.
(A LENS lays a copy's body by the spine, into an evened rim: the lines of part D's slides 3 and 4.)
Bulbs that hang at the 90 bulbs' own roots are not copied (ROOT_NEAR): the line's two ends have them already.
THE TWO SPACES OF THE LINE (the yz line; _yz_base, _yz_up, _yz_lay). The line joins an xz bulb to an xy bulb,
and those are one bulb in two spaces (FROM XY SPACE TO XZ SPACE): the xy bulb hangs in the flat fractal's own
space, the xz bulb in the warped space of the xz copy, where approach 3 has moved the parts of the bulb so that
the bulbs over and under the middle stand over the middle of the spine. Each half of a quarter of the line is
laid in the space of the bulb it ends at:

    from the xz bulb to the 45 bulb (the wedge as it is): AS THE XZ COPY HAS IT. A place of the wedge lies where
        approach 3 puts it when it stands the bulb upright (wish.upright), turned a quarter round the upright
        through the xz bulb's root: what the copy has along the spine lies along the cut. So the line leaves the
        xz bulb as the xz copy's own edge does.
    from the 45 bulb to the xy bulb (the wedge flipped over): AS THE FLAT FRACTAL HAS IT. The wedge is rotated up
        about the arm as it is (straight lines stay straight): the line leaves the xy bulb as the flat edge does
        (and the horn that ends in the xy bulb about its OWN arm: THE LINE'S END AT AN XY BULB).

The two halves meet on the straight line from the middle of the cut to the 45 bulb's place: on the cut's diagonal
(the direction halfway between the xy bulb's root and the xz bulb's), as far out against the xz bulb's root as the
xz copy has Q against R. Each half is moved onto that line by a share: nothing on its ray to R, all of it on its
ray to Q, evenly between and eased at both rays (so next to its 90 bulb a half is its own space's, exactly; and
the 45 bulbs of the four quarters stand alike, as far from either 90 bulb). On the Basilica the two spaces are
the same: either half is opened from 41.5 to 45 degrees, and no place is moved by more than 0.031 (nor lies more
than 0.003 from where the wedge laid straight onto the same three points has it). On the Rabbit nearly (0.039,
0.005). On the Twisted fractal they differ much. The flat bulb is an S: its 45 roots lie 0.42 and 0.28 from its
middle, in turn, and R lies 0.21 along the spine from the middle. The xz copy is nearly its own mirror image: all
four 45 roots 0.25 from the middle, R over the middle (0.01 to 0.02 along the spine). There a place of the upper
half is moved by 0.12 at most, one of the lower half by 0.15 in two quarters and 0.02 in the other two. (Before,
both halves were the flat wedge, laid as it is: on the Twisted fractal the line's left and right sides were unlike
each other, its 45 bulbs 0.39 and 0.25 from the cut's middle, and its upper half unlike the xz copy it starts from.)
THE LINE'S END AT AN XY BULB (the yz line; _yz_base 'arm', _arm_at, _yz_lay). Where the line reaches the plate it
is to be the flat bulb's own horn there, rotated a quarter about the horn: the yz bulbs next to the xy bulb are the
xy bulbs next to it, stood up. "Rotated up about the arm" above is exact only where the arm is the straight line
from the middle to the root R, and the wedge is laid by that straight line. On the Twisted fractal the horn's
middle lies up to 0.03 off that line (the horn is 0.02 to 0.06 wide there) and comes into the root square to it
and more: the line's end was the horn rotated about a line beside it, 0.02 to 0.05 from where the horn rotated
about its own middle lies (as much as the horn is wide), and the two did not meet as one. So the flipped half
follows the arm, in two steps:

    every place is moved by what the arm's place ACROSS from it (as far along the straight line) is to be moved
        by to lie on the arms' line, as far along as it lies along the arm: the wedge sheared along the straight
        line. Nothing folds (a nearest place of the arm would: beside the horn's foot the arm bends, and places
        0.03 to 0.05 off it are nearest to two stretches of it);
    the horn's own places are laid by the arm alone: on the arms' line, as far along as the arm's place nearest
        to them, as high as they lie off the arm. Wholly from 0.88 of the arm's length on (ARM_END), where a
        place lies no further off the arm than the horn is wide (ARM_FULL).

Both less and less from the middle of the wedge towards its ray to Q, where the two halves meet as before. On the
Twisted fractal the horn's places from 0.88 of the arm on now lie within 0.001 of the flat horn rotated a quarter
about its middle (from 0.82 on: 0.007; from 0.76 on, at the horn's foot: 0.025), and the line is as thick there
as the flat horn is high (0.998 of it). Basilica and Rabbit: the arm is the straight line (0.0003, 0.0014 off it).
The rim (the red line, and which way a side bulb points) is the edge's own points as laid, straight between them.

Then the skin itself is raised to the lines (LOFT). For the lines across the spine (loft): a place of the bulb lies
on one such line. Seen from above every one of them goes as the yz line does: it leaves the spine square to it,
over the place its xz bulbs stand at, and bends over to its partner point of the edge on that side, which lies
before or behind that place of the spine (_mix: how far it has bent over at each share of the way across; _rays:
the lines, evened out so that no two of them cross inside the bulb; _chord: the line a place lies on). Over the
place the skin stands as the rim's copy would in a line put there. How high such a line stands is known at the pairs (as high as their xz bulbs
stand); between two pairs it goes evenly, evened out: a tent over the lines of the pairs, its ridge over the spine.
The raised skin never stands lower than the swollen flat body (raise_skin). For the other two families (lofts) the copies' outlines are laid
for every point of the edge. The three skins are not one surface (they would be if the rim were an ellipse or a
diamond), so the skin of slide 3 is the highest of the three (loft3): no copy stands out of it.

    a PAIR     two side bulbs of the body (COLUMNS) that hang at partner points of its edge (wish.pairs), one on
               either side, with the xz bulbs approach 3 makes of them
    a QUARTER  of the body: (the end of the spine it reaches to, the side it lies on), SECS. A copy is laid on four
               places of space: where the two ends of the spine go (A) and where the roots of the bulbs over and
               under the middle go (V), counted from the copy's middle P0 (halfway between the two ends). The rim
               point at lam of a quarter goes to P0 + r(lam) (cos(90 lam) A + sin(90 lam) V); of a line across the
               spine, how far along the spine it lies is mixed anew (FROM XY SPACE TO XZ SPACE).

    import skin
    for pair in skin.pairs_of(G, b): skin.put(Sc, b, pair)       # the lines of body b across its spine, into the Scene Sc
    M = skin.more_lines(G, b)
    for ln in M['y'] + M['z']: skin.put_line(Sc, b, ln)          # the lines along the spine and the level ones
    skin.raise_skin(Sc, b)                                       # the skin raised to them (the lines then with thick=0:
                                                                 # the copies' own bodies would stand out of it)
"""
import os, sys, math
import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wish as W

WAY = 3                      # the approach the vertical bulbs are stood upright by (wish.WAYS)
SAME_AT = 4.0                # side bulbs that hang within this many grid steps of each other hang at one point: one column
PAIR_T = 1.0 / 100           # two columns are a pair when their angles of the edge are t and 1 - t, this near
TOP_T = 0.06                 # a bulb's 90 bulbs hang within this of a quarter (three quarters) round its edge
RING = 1.0                   # the part of the body that is copied with the bulbs: its own places no further from its edge than this share of its half-width (1: all of it, so that the copy has no open cut)
LEAST = 0.004                # a pair whose vertical bulbs stand lower than this (units): no line
CHORD_PAST = 1.35            # the lines across the spine may not cross each other this far past the partner points of the edge (1: up to them)
RAY_EVEN = 2.0               # which way a line across the spine runs is evened out over this many partner points of the edge,
RAY_FINE = 16                # and known at this many places from one partner point to the next
SPINE_EVEN = 6.0             # how far along the spine a place lies is evened out over this many grid steps, for the raised skin
BINS = 360                   # the rim's shape in a quarter is kept at this many places
LOFT_EVEN = 2.0              # the raised skin is evened out over this many grid steps
LOFT_FINE = 1.6              # the outlines of the copies along the spine and level with the plate are laid into the grid at this many places to a grid step
LOFT_GAP = 3.0               # a place that no such outline came over, and none within this many grid steps: the skin of the lines across the spine stands there
RED = (198, 40, 40)          # the colour of the lines drawn on the solids (the seam, the stretch of the edge, the line)
SECS = [(1, 1), (0, 1), (0, -1), (1, -1)]      # the four quarters of a body, in their order round its middle from the far end: (the end of the spine, the side)
KNOTS = 16                   # a quarter of the edge is known at this many steps of the angle, evenly (the partner points of wish.pairs)
RIM_N = 257                  # how far out the laid rim lies is kept at this many angles of a quarter,
RIM_EVEN = 1.0               # evened out over this many of the KNOTS' steps
STRETCH = 2.0                # a side bulb goes with the stretch of the edge this many of the KNOTS' steps to either side of its root (WHOLE BULBS)
REACH_EVEN = 1.0             # how far the body reaches along the lines across its spine is evened out over this many 32nds of the spine's length
CREST_EVEN = 0.35            # how high the lines across the spine stand between two pairs is evened out over this share of the way from pair to pair
SLOPE = 3.0                  # over the body's own edge the raised skin stands no steeper than this,
FOOT_EVEN = 4.0              # the distance from the edge evened out over this many grid steps (a ragged edge would fold the skin's foot)


def layout(G, b, way=WAY):
    """the side bulbs of body b that have a spine of their own, as approach `way` measures them -> None (the body has
    no partner points), or {'kids': [{'q', 't', 'side' (1 left of b's spine, -1 right), 'size', 'at', 'C', 'DL', 'F',
    'AD', 'HANG'}], 'cols': the kids that are columns, 'top': {1: the size of the bulb over the middle, -1: under it}}"""
    Bd = G['bodies'][b]; key = '_skin%d' % way
    if key in Bd: return Bd[key]
    Bd[key] = None; K = W.pairs(G, b); Pl = W.plan(G, b, way)
    if K is None or Pl is None: return None
    n = float(len(K['x']) - 1); kids = []
    for q, at, kind in Bd['kids']:
        if kind != 'side' or q not in G['bodies']: continue
        s_, o_, _ok = W.chart(Bd, np.array([at])); s_ = float(np.clip(s_[0], 0.0, Bd['long'])); left = o_[0] >= 0
        x = float(np.interp(s_, K['sl'] if left else K['sr'], K['x'])); t = 0.5 * x / n if left else 1.0 - 0.5 * x / n
        kids.append({'q': int(q), 't': t, 'side': 1.0 if left else -1.0, 'size': float(G['bodies'][q]['long']), 'at': complex(at),
                     'C': complex(Pl['C'][q]), 'DL': complex(Pl['DL'][q]), 'F': complex(Pl['F'][q]), 'AD': complex(Pl['AD'][q]), 'HANG': float(Pl['HANG'][q])})
    if not kids: return None
    top = {}
    for side, t0 in ((1.0, 0.25), (-1.0, 0.75)):
        near = [e for e in kids if e['side'] == side and abs(e['t'] - t0) <= 0.06]
        if near: top[side] = max(e['size'] for e in near)
    if len(top) < 2: return None
    cols = []
    for e in sorted(kids, key=lambda e: -e['size']):                       # of the bulbs that hang at one point the biggest is the column
        if all(abs(e['at'] - c['at']) > SAME_AT * G['step'] for c in cols): cols.append(e)
    Bd[key] = {'kids': kids, 'cols': cols, 'top': top}; return Bd[key]


def _cells(G, q):
    """how many places of the grid the bulb q has, with all that hangs on it"""
    if '_cells' not in G: G['_cells'] = np.bincount(G['full'].ravel(), minlength=G['n'] + 1)
    n = 0; stack = [int(q)]
    while stack: a = stack.pop(); n += int(G['_cells'][a]); stack.extend(G['kids'].get(a) or ())
    return n


def tops(G, b, way=WAY, direct=False):
    """the roots of body b's two 90 bulbs (the bulbs over and under the middle of its spine: a quarter and three
    quarters round its edge) -> {1: on the left of the spine, -1: on the right}, or None. Where the two bulbs have
    spines of their own in the grid they are layout's columns (direct). A smaller bulb's 90 bulbs are too small for
    that; its own coordinates say where they hang all the same (own.chart: taken from a bigger bulb by the formula's
    own steps), so the roots are the two points of its edge at i and -i there."""
    Bd = G['bodies'][b]; key = '_skintops%d' % way
    if key not in Bd:
        Bd[key] = None; Lo = layout(G, b, way)
        if Lo is not None:
            tl = [c for c in Lo['cols'] if c['side'] > 0 and abs(c['t'] - 0.25) <= TOP_T]; tr = [c for c in Lo['cols'] if c['side'] < 0 and abs(c['t'] - 0.75) <= TOP_T]
            if tl and tr: Bd[key] = {1: complex(min(tl, key=lambda c: abs(c['t'] - 0.25))['at']), -1: complex(min(tr, key=lambda c: abs(c['t'] - 0.75))['at'])}
    if Bd[key] is not None or direct or layout(G, b, way) is not None: return Bd[key]
    import own
    C = own.chart(G, b, way); return None if C is None else C['R']


def tops_near(G, b, way=WAY):
    """for a bulb without columns over and under its middle: the roots of the biggest side bulbs the grid shows
    within TOP_T of a quarter and of three quarters round its edge, by the edge's count of wish.pairs -> {1: , -1: }
    or None (none on one of the sides)"""
    Bd = G['bodies'][b]; K = W.pairs(G, b)
    if K is None or W.plan(G, b, way) is None: return None
    n = float(len(K['x']) - 1); best = {}
    for q, at, kind in Bd['kids']:
        if kind != 'side': continue
        s_, o_, _ok = W.chart(Bd, np.array([at])); s_ = float(np.clip(s_[0], 0.0, Bd['long'])); left = o_[0] >= 0
        x = float(np.interp(s_, K['sl'] if left else K['sr'], K['x'])); t = 0.5 * x / n if left else 1.0 - 0.5 * x / n; side = 1 if left else -1
        if abs(t - (0.25 if left else 0.75)) > TOP_T: continue
        c = _cells(G, q)
        if side not in best or c > best[side][0]: best[side] = (c, complex(at))
    return {1: best[1][1], -1: best[-1][1]} if len(best) == 2 else None


def pairs_of(G, b, way=WAY, least=LEAST):
    """the pairs of body b: [(the column on the left, its partner on the right)], the pair over and under the middle
    of the spine first, then by how far from it"""
    Lo = layout(G, b, way)
    if Lo is None or source(G, b, way) is None: return []
    right = [c for c in Lo['cols'] if c['side'] < 0]; out = []
    for cl in Lo['cols']:
        if cl['side'] < 0 or not right: continue
        cr = min(right, key=lambda c: abs(c['t'] - (1.0 - cl['t'])))
        if abs(cr['t'] - (1.0 - cl['t'])) <= PAIR_T and min(abs(cl['HANG']), abs(cr['HANG'])) >= least: out.append((cl, cr))
    return sorted(out, key=lambda p: abs(p[0]['t'] - 0.25))


def top_pair(G, b, way=WAY):
    """the pair over and under the middle of body b's spine, or None"""
    P = pairs_of(G, b, way)
    return P[0] if P and abs(P[0][0]['t'] - 0.25) <= 0.06 else None


def _box(m):
    rows = np.nonzero(m.any(axis=1))[0]; cols = np.nonzero(m.any(axis=0))[0]
    return (max(rows[0] - 3, 0), min(rows[-1] + 4, m.shape[0]), max(cols[0] - 3, 0), min(cols[-1] + 4, m.shape[1])) if len(rows) else (0, 0, 0, 0)


def _snap(t):
    """the edge angle t, or the angle of the KNOTS it lies within PAIR_T of (a column hangs at such a point)"""
    n = 4.0 * KNOTS; r = round(float(t) * n) / n; return r if abs(r - float(t)) <= PAIR_T else float(t)


def _quarter(t):
    """the quarter (its number in SECS) the edge angles t lie in, and how far round it they lie (lam: 0 at the
    quarter's end of the spine, 1 at the root of the bulb over or under the middle)"""
    t = np.asarray(t, float) % 1.0
    qi = np.where(t <= 0.25, 1, np.where(t <= 0.5, 0, np.where(t <= 0.75, 3, 2)))
    return qi, np.where(t <= 0.25, t, np.where(t <= 0.5, 0.5 - t, np.where(t <= 0.75, t - 0.5, 1.0 - t))) / 0.25


def source(G, b, way=WAY, middle=None):
    """body b as its lines copy it -> None (no pair over the middle), or
        'M'            the middle: halfway between the roots of the bulbs over and under the middle of the spine
        'E', 'R'       {1: the far end of the spine, 0: its root end}, {1: the root of the bulb on the left, -1: on the right}
        'secs'         the four quarters, in their order round M from the far end: [(end, side)]
        'poly'         for each quarter the edge's points at lam = 0, 1 / KNOTS, ..., 1 (plate places; _poly)
        'rim'          (lam, how far out the laid rim lies there: _rim)
        'kid'          by body number: the number of the side bulb it belongs to (-1: none; the body's own places)
        'kids'         by side bulb: 'quarter', 'lam' (where its root hangs), 'at' (the root), 'ts', 'ns' (the
                       directions along the edge there, as lam grows, and out of the body: complex, length 1),
                       'long' (how long the stretch of the edge about the root is, straight from its one end 'l0'
                       to its other 'l1'): see WHOLE BULBS
        'sM'           how far along the spine the middle lies
        'part'         (the places that are copied: the body and every side bulb but those over and under the middle; their part of the grid)
        'own'          the body's own places (bool grid)"""
    Bd = G['bodies'][b]; key = '_skinsrc%d' % way if middle is None else '_skinsrc%d_m' % way          # middle: a middle that is given (across.src), not the one halfway between the two roots
    if key in Bd: return Bd[key]
    Bd[key] = None; Lo = layout(G, b, way); Rt = tops(G, b, way)
    if Rt is None: return None
    RL, RR = Rt[1], Rt[-1]
    z = Bd['line']; E = {0: complex(z[0]), 1: complex(z[-1])}; R = {1: complex(RL), -1: complex(RR)}; M = 0.5 * (RL + RR) if middle is None else complex(middle)
    e1 = E[1] - M

    def ang(p): return float(np.angle((p - M) / e1) % (2 * math.pi))
    cuts = [ang(R[1]), ang(E[0]), ang(R[-1])]
    if not (0.0 < cuts[0] < cuts[1] < cuts[2] < 2 * math.pi): return None
    poly = _poly(G, b, E, R, way); lk = np.arange(KNOTS + 1) / float(KNOTS)
    segA = np.concatenate([p[:-1] for p in poly]); segD = np.concatenate([p[1:] - p[:-1] for p in poly]); segQ = np.repeat(np.arange(4), KNOTS); segL = np.tile(lk[:-1], 4)

    def hangs(at):                                                          # the quarter and lam of the edge's point nearest a root
        u = np.clip(((at - segA) * np.conj(segD)).real / np.maximum(np.abs(segD) ** 2, 1e-18), 0.0, 1.0); i = int(np.argmin(np.abs(at - segA - u * segD)))
        return int(segQ[i]), float(segL[i] + u[i] / KNOTS)
    cols = {int(c['q']): c for c in Lo['cols']} if Lo is not None else {}; n = G['n']; kid = np.full(n + 1, -1, np.int64); rows = []; near = SAME_AT * G['step']; d = STRETCH / float(KNOTS)
    for q, at, kind in Bd['kids']:
        if kind != 'side' or min(abs(at - R[1]), abs(at - R[-1])) <= near: continue
        if int(q) in cols: qi, lam = _quarter(_snap(cols[int(q)]['t'])); qi = int(qi); lam = float(lam)
        else: qi, lam = hangs(complex(at))
        l0 = max(0.0, lam - d); l1 = min(1.0, lam + d); p = poly[qi]
        ch = complex(np.interp(l1, lk, p.real) - np.interp(l0, lk, p.real), np.interp(l1, lk, p.imag) - np.interp(l0, lk, p.imag)); ts = ch / max(abs(ch), 1e-12)
        stack = [int(q)]
        while stack: a = stack.pop(); kid[a] = len(rows); stack.extend(G['kids'].get(a, ()))
        rows.append((qi, lam, complex(at), ts, (-1j if qi in (0, 2) else 1j) * ts, max(abs(ch), 1e-12), l0, l1))
    kids = {nm: np.array([r[i] for r in rows], tp) for i, (nm, tp) in enumerate((('quarter', np.int64), ('lam', float), ('at', complex), ('ts', complex), ('ns', complex), ('long', float), ('l0', float), ('l1', float)))}
    own = (G['full'] == b) & G['inside']; half = 0.5 * abs(RL - RR)
    m = ((kid[G['full']] >= 0) & G['inside']) | (own & (G['far'] <= RING * half))
    sM = float(np.clip(W.chart(Bd, np.array([M]))[0][0], 0.0, Bd['long']))
    Bd[key] = {'M': M, 'E': E, 'R': R, 'secs': SECS, 'poly': poly, 'rim': _rim(poly, M, E, R), 'kid': kid, 'kids': kids, 'sM': sM, 'part': (m, _box(m)), 'own': own, 'half': half}
    return Bd[key]


def _poly(G, b, E, R, way=WAY):
    """the edge of body b in its four quarters: for each (SECS) the plate places of its points at lam = 0,
    1 / KNOTS, ..., 1, by the angle the flat fractal counts its bulbs by: the roots of the columns that hang there,
    the edge's own points elsewhere (_edge); the first is the quarter's end of the spine, the last the root of the
    bulb over (under) the middle"""
    out = []
    for end, side in SECS:
        pts = [E[end]]
        for j in range(1, KNOTS):
            l = j / float(KNOTS); pts.append(_edge(G, b, (((0.5 - 0.25 * l) if end else 0.25 * l) if side > 0 else ((0.5 + 0.25 * l) if end else 1.0 - 0.25 * l)), way))
        pts.append(R[side]); out.append(np.array(pts, complex))
    return out


def _rim(poly, M, E, R):
    """how far from the middle the rim lies as it is laid (EVENLY ROUND in the head) -> (lam at RIM_N places, how
    far out there: 1 at a quarter's two ends). A point of the edge is M + al (E - M) + be (R - M) in its quarter;
    how far out it lies: the length of (al, be). The mean of the four quarters and of lam and 1 - lam, evened out."""
    lg = np.linspace(0.0, 1.0, RIM_N); lk = np.arange(KNOTS + 1) / float(KNOTS); got = []
    for (end, side), p in zip(SECS, poly):
        eE = E[end] - M; eR = R[side] - M; det = (np.conj(eE) * eR).imag; v = p - M
        rho = np.hypot((np.conj(v) * eR).imag / det, (np.conj(eE) * v).imag / det); rho[0] = rho[-1] = 1.0
        got.append(0.5 * (np.interp(lg, lk, rho) + np.interp(1.0 - lg, lk, rho)))
    rg = np.mean(got, axis=0); rg = 1.0 + ndi.gaussian_filter1d(rg - 1.0, RIM_EVEN * (RIM_N - 1) / float(KNOTS), mode='constant'); rg[0] = rg[-1] = 1.0
    return lg, rg


def _copy(So, A, V, across=False, swap=False):
    """a copy of the body laid on four places of space (HOW A COPY IS LAID in the head). A: {end: where that end of
    the spine goes}, V: {side: where the root of the bulb over (under) the middle goes}, three numbers each, counted
    from the copy's middle. across: the copy is a line across the spine and its places are counted from the spine
    (the first of the three numbers: how far along it): its points go from xy space to xz space (_laid). swap: the
    copy is flipped over about the middle of each quarter (_laid) -> 'A', 'V',
    'N' (by quarter: A, V and the direction the copy is thick in, length 1), 'across', 'swap', 'tree' (the laid rim's
    points, to ask how far a place lies from it), 'root', 'tab' (by side bulb: where its root goes, and the 3 x 3
    table that takes a place of it, counted from the root: along the edge, out of the body, up, to the same of its
    copy)"""
    lg, rg = So['rim']
    Aq = np.array([A[e] for e, d in SECS], float); Vq = np.array([V[d] for e, d in SECS], float); Nq = np.cross(Aq, Vq)
    Nq = Nq / np.maximum(np.linalg.norm(Nq, axis=1), 1e-12)[:, None] * np.array([1.0, -1.0, 1.0, -1.0])[:, None]
    if swap: Nq = -Nq                     # (flipped over, not mirrored: what was the copy's one face is its other)
    Cp = {'A': Aq, 'V': Vq, 'N': Nq, 'across': bool(across), 'swap': bool(swap)}
    Cp['tree'] = cKDTree(np.concatenate([_rim3(So, Cp, np.full(len(lg), i), lg) for i in range(4)]))
    Kd = So['kids']; q = Kd['quarter']
    if len(q):
        root = _rim3(So, Cp, q, Kd['lam']); ch = _rim3(So, Cp, q, Kd['l1']) - _rim3(So, Cp, q, Kd['l0']); ln = np.maximum(np.linalg.norm(ch, axis=1), 1e-12); T = ch / ln[:, None]
        Nk = Nq[q] - np.sum(Nq[q] * T, axis=1)[:, None] * T; Nk = Nk / np.maximum(np.linalg.norm(Nk, axis=1), 1e-12)[:, None]      # (the laid rim of a line across the spine does not lie in one plane: the bulb's three directions stay square to each other)
        Wd = np.cross(T, Nk); Wd = Wd / np.maximum(np.linalg.norm(Wd, axis=1), 1e-12)[:, None]; Wd = Wd * np.where(np.sum(Wd * root, axis=1) < 0, -1.0, 1.0)[:, None]
        Cp['root'] = root; Cp['tab'] = (ln / Kd['long'])[:, None, None] * np.stack([T, Wd, Nk], axis=2)
    else: Cp['root'] = np.zeros((0, 3)); Cp['tab'] = np.zeros((0, 3, 3))
    return Cp


def _laid(So, Cp, qi, al, be):
    """where the point with the two numbers al, be (see QUARTER) of the quarters qi lies in the copy Cp: three
    numbers each, counted from the copy's middle: al A + be V. Of a line across the spine (FROM XY SPACE TO XZ
    SPACE in the head) the first of the three, how far along the spine, is mixed anew for a point of the rim: by the
    angle a round the middle of the cut, cos(a) squared of A's and sin(a) squared of V's. Inside the rim: as much
    of that as the point lies out towards the rim, squared (the copy's own body stays whole across its middle).
    Of a copy that is flipped over (swap) the two numbers change places: what lay towards the bulb over (under) the
    middle lies towards the end of the spine, and the middle of the quarter stays where it is."""
    al = np.abs(np.asarray(al, float)); be = np.abs(np.asarray(be, float)); A = Cp['A'][qi]; V = Cp['V'][qi]
    if Cp.get('swap'): al, be = be, al
    X = al[:, None] * A + be[:, None] * V
    if Cp.get('across'):
        lg, rg = So['rim']; r2 = al * al + be * be; c2 = al * al / np.maximum(r2, 1e-18)
        m = np.clip(r2 / np.maximum(np.interp(np.arctan2(be, al) / (0.5 * math.pi), lg, rg), 1e-9) ** 2, 0.0, 1.0)
        X[:, 0] += m * ((c2 - al) * A[:, 0] + (1.0 - c2 - be) * V[:, 0])
    return X


def _rim3(So, Cp, qi, lam):
    """the points of a copy's rim at lam of the quarters qi: three numbers each, counted from the copy's middle"""
    lg, rg = So['rim']; lam = np.asarray(lam, float); r = np.interp(lam, lg, rg); ph = 0.5 * math.pi * lam
    return _laid(So, Cp, qi, r * np.cos(ph), r * np.sin(ph))


def _lens(G, b, So, P, way=WAY):
    """where the body's own places P lie in a copy (A LENS in the head): two numbers each. al: how far along the
    spine, -1 the root end, 0 the middle, 1 the far end; be: how far across, as a share of how far the laid rim
    reaches there (profile), left of the spine +. How far across: how far the place lies from the spine, against
    that and how far it lies from the body's edge together (0 on the spine, 1 on the edge, however ragged the edge)"""
    Bd = G['bodies'][b]; kept = Bd.setdefault('_skinlens%d' % way, {}); key = (P.size, complex(P[0]), complex(P[-1]), complex(P[P.size // 2])) if P.size else None
    if key in kept: return kept[key]
    s, o, _ok = W.chart(Bd, P); s = np.clip(s, 0.0, Bd['long']); sM = So['sM']
    al = np.where(s >= sM, (s - sM) / max(Bd['long'] - sM, 1e-9), (s - sM) / max(sM, 1e-9))
    far = np.maximum(W.Level(G).at(G['far'], P.real, P.imag), 0.0); ab, prof = profile(G, b, way)
    out = (al, o / np.maximum(np.abs(o) + far, 1e-9) * np.interp(al, ab, prof[1]))
    if len(kept) > 256: kept.clear()
    if key is not None: kept[key] = out
    return out


def _target(G, b, So, Cp, P, h, labs, thick=1.0, way=WAY):
    """where the places P (heights h, body numbers labs; all in one row) of body b's family go in the copy Cp ->
    (base, more), three numbers each, counted from the copy's middle; a place goes to base + more. Of a side bulb's
    place base is where the bulb's root goes and more the place counted from the root; of the body's own places
    base is all (their thickness: `thick` of it)"""
    n = len(P); kid = So['kid'][labs] if labs is not None else np.full(n, -1, np.int64); rg = kid >= 0; own = ~rg
    base = np.zeros((n, 3)); more = np.zeros((n, 3))
    if own.any():
        al, be = _lens(G, b, So, P[own], way); qi = np.where(al >= 0, np.where(be >= 0, 0, 3), np.where(be >= 0, 1, 2))
        X = _laid(So, Cp, qi, al, be)
        base[own] = X + (thick * np.sign(h[own]) * Cp['tree'].query(X)[0])[:, None] * Cp['N'][qi]
    if rg.any():
        k = kid[rg]; Kd = So['kids']; rel = P[rg] - Kd['at'][k]
        base[rg] = Cp['root'][k]; more[rg] = np.einsum('nij,nj->ni', Cp['tab'][k], np.stack([(rel * np.conj(Kd['ts'][k])).real, (rel * np.conj(Kd['ns'][k])).real, h[rg]], axis=-1))
    return base, more


def _row(P, h, labs):
    """a call of wish.Scene.graft's function as rows: (places, heights, body numbers or None, the shape to give back)"""
    P = np.asarray(P, complex); shape = P.shape
    return P.ravel(), np.array(np.broadcast_to(np.asarray(h, float), shape)).ravel(), (None if labs is None else np.array(np.broadcast_to(np.asarray(labs), shape)).ravel()), shape


def _about(axis, th):
    """the turn by th about the direction `axis` (three numbers, length 1): a 3 x 3 table"""
    x, y, z = axis; c, s = math.cos(th), math.sin(th); C = 1.0 - c
    return np.array([[c + x * x * C, x * y * C - z * s, x * z * C + y * s], [y * x * C + z * s, c + y * y * C, y * z * C - x * s], [z * x * C - y * s, z * y * C + x * s, c + z * z * C]])


def _pair_ln(G, b, pair):
    """the copy of body b for the pair (a copy: see firsts): the far end of the spine goes to the xy bulb on the left"""
    cl, cr = pair; up = float(G['bodies'][b]['up'])
    return {'tag': ('pair', int(cl['q']), int(cr['q'])), 'ends': {1: (complex(cl['at']), 0.0), 0: (complex(cr['at']), 0.0)},
            'sides': {1: (complex(cl['F']), cl['HANG'] * up), -1: (complex(cr['F']), cr['HANG'] * up)}, 'across': True}


def fit(G, b, pair, way=WAY):
    """the head's steps 1 and 2 for the pair -> {'P0' (the middle of the cut: halfway between the two xy bulbs'
    roots, a plate place), 'stand', 'turn' (the two turns: about which direction and how far)}"""
    So = source(G, b, way); cl, cr = pair; up = float(G['bodies'][b]['up'])
    T = (So['E'][1] - So['E'][0]); T = T / abs(T); a1 = complex(cl['at']) - complex(cr['at']); a1 = a1 / abs(a1)
    return {'P0': 0.5 * (complex(cl['at']) + complex(cr['at'])), 'stand': ((T.real, T.imag, 0.0), up * math.pi / 2.0), 'turn': ((0.0, 0.0, 1.0), float(np.angle(a1 / T)))}


def where(G, b, pair, way=WAY, turn=2.0, thick=1.0):
    """for the copy of body b's rim for the pair: the function wish.Scene.graft asks where the source's places go.
    turn: how far the copy has come: 0 it lies where it is copied from, 1 it stands upright about the spine, 2 it is
    turned round and fitted (the head's steps 1, then 2 and 3 together; fitted: laid by the body's own spine,
    where_own). thick: what is left of the thickness of the body's own places (1 all; 0 the body is a sheet with its
    bulbs on its edge: for when the skin is raised to it)"""
    So = source(G, b, way); lay = where_own(G, b, _pair_ln(G, b, pair), way, thick)
    if float(turn) >= 2.0: return lay
    Ft = fit(G, b, pair, way); M = So['M']; u = min(1.0, max(0.0, float(turn))); w = min(1.0, max(0.0, float(turn) - 1.0))
    whole = _about(*Ft['turn']) @ _about(*Ft['stand']); now = _about(Ft['turn'][0], w * Ft['turn'][1]) @ _about(Ft['stand'][0], u * Ft['stand'][1]); P1 = M + w * (Ft['P0'] - M)

    def fn(P, h, labs):
        # on its way: evenly from where it lies, stood up, to where it is laid
        P, h, labs, shape = _row(P, h, labs); q, z = lay(P, h, labs); rel = P - M; own = np.ones(len(P), bool) if labs is None else So['kid'][labs] < 0
        Y = np.stack([q.real - Ft['P0'].real, q.imag - Ft['P0'].imag, z], axis=-1)
        Y = ((1.0 - w) * np.stack([rel.real, rel.imag, np.where(own, thick * h, h)], axis=-1) + w * (Y @ whole)) @ now.T
        return (P1 + Y[:, 0] + 1j * Y[:, 1]).reshape(shape), Y[:, 2].reshape(shape)
    return fn


def small(G, b, ln, way=WAY):
    """how large the copy `ln` of body b's rim is laid against the rim it is copied from (1: as large): the larger
    of how long and how wide. A copy laid small is drawn in the 3D view from fewer places of the grid
    (wish.Scene.graft, size)"""
    So = source(G, b, way); P0, Cp = fit4(G, b, ln, way, own=bool(own_frame(G, b, way))); A, V = Cp['A'], Cp['V']
    return float(max(np.linalg.norm(A[0] - A[1]) / max(abs(So['E'][1] - So['E'][0]), 1e-12), np.linalg.norm(V[0] - V[2]) / max(2.0 * So['half'], 1e-12)))


def put(Sc, b, pair, a=1.0, turn=2.0, way=WAY, thick=1.0, moves=False):
    """draws body b's rim, with the bulbs on it, as the line of the pair into the Scene Sc (turn, thick: see where).
    moves: the slide also draws this copy on its way (turn < 2), where it is as large as the rim: every picture of
    it is then made from as many places of the grid as the rim itself (see small)"""
    So = source(Sc.G, b, way)
    if So is None: return
    thick = min(1.0, max(0.0, float(thick))); size = 1.0 if moves else small(Sc.G, b, _pair_ln(Sc.G, b, pair), way)
    Sc.graft(b, None, where(Sc.G, b, pair, way, turn, thick), ('line', int(b), pair[0]['q'], pair[1]['q'], way), a, part=So['part'], phase=turn + 8.0 * (1.0 - thick), size=size)


# ------------------------------------------------------------------------------------------------ the other two families of lines
def _edge(G, b, t, way=WAY):
    """the point of body b's edge at the angle t (0 and 1: the root end of the spine, 0.25: over the middle, 0.5: the
    far end, 0.75: under the middle): the root of the column that hangs there, or the edge's own point where none does"""
    Lo = layout(G, b, way); t = t % 1.0
    if Lo is None:                                                         # a bulb whose 90 bulbs the grid does not show: by its own coordinates
        import own
        C = own.chart(G, b, way)
        if C is not None and C.get('pulled'): return complex(own.place(C, np.array([1.0]), np.array([t]))[0])
    near = [c for c in Lo['cols'] if abs(c['t'] - t) <= PAIR_T] if Lo is not None else []
    if near: return complex(min(near, key=lambda c: abs(c['t'] - t))['at'])
    K = W.pairs(G, b); n = float(len(K['x']) - 1)
    return complex(W._cinterp(2.0 * t * n, K['x'], K['zl']) if t <= 0.5 else W._cinterp(2.0 * (1.0 - t) * n, K['x'], K['zr']))


def first_at(G, b, t, way=WAY):
    """where the yz line (the copy for the pair over the middle) carries the points of body b's edge at
    the angles t -> (plate places, heights)"""
    So = source(G, b, way); t = np.asarray(t, float); qi, lam = _quarter(np.ravel(t)); bent = own_frame(G, b, way)
    P0, Cp = fit4(G, b, _pair_ln(G, b, top_pair(G, b, way)), way, own=bent); Y = P0 + _rim3(So, Cp, qi, lam)
    if bent: z, nl = W.on_line(G['bodies'][b], Y[:, 0]); q = z + Y[:, 1] * nl
    else: q = Y[:, 0] + 1j * Y[:, 1]
    return q.reshape(t.shape), Y[:, 2].reshape(t.shape)


def firsts(G, b, way=WAY):
    """the three lines that bound the bare skin after part C, each as a copy of body b's rim: {'x': the yz
    line (across the spine, through the pair over the middle), 'y': the line the vertical bulbs stand on (the rim
    upright over the spine), 'z': the edge the flat bulbs hang on (the rim as it lies)}; a copy: {'tag', 'ends': {1:
    where the far end of the spine goes, 0: the root end}, 'sides': {1: where the root of the bulb over the middle
    goes, -1: of the one under it}}, each a (plate place, height)"""
    So = source(G, b, way); cl, cr = top_pair(G, b, way); up = float(G['bodies'][b]['up'])
    E = {e: (complex(So['E'][e]), 0.0) for e in (1, 0)}; V = {1: (complex(cl['F']), cl['HANG'] * up), -1: (complex(cr['F']), cr['HANG'] * up)}
    return {'x': {'tag': ('x', 0), 'ends': {1: (complex(cl['at']), 0.0), 0: (complex(cr['at']), 0.0)}, 'sides': V, 'across': True},
            'y': {'tag': ('y', 0), 'ends': E, 'sides': V},
            'z': {'tag': ('z', 0), 'ends': E, 'sides': {1: (complex(cl['at']), 0.0), -1: (complex(cr['at']), 0.0)}}}


def more_lines(G, b, way=WAY, least=LEAST):
    """the lines of body b that do not run across its spine -> {'y': [copies], 'z': [copies]} (a copy: see firsts;
    and 'half': 1 on the left of the spine or above the plate, -1 on the right or below; 't': the angle of the edge
    its column hangs at, counted from the root end on either side).

    Two columns of one side that hang as far from the two ends of the spine (at the angles t and 0.5 - t on the
    left) are joined twice:
      'y'  ALONG the spine. The rim stands upright as the vertical bulbs do, moved to that side: its two ends on the
           roots of the two flat bulbs, its top and its bottom on the yz line, as far down that line from
           the vertical bulb as the two columns hang from the ends of the spine (the angle 0.25 + t of the rim that
           the yz line laid there).
      'z'  LEVEL with the plate. The rim lies as the flat fractal does, lifted: its two ends on the roots of the two
           columns' vertical bulbs, its two sides on the yz line, where it laid the two columns' roots.
    With the lines across the spine (pairs_of) these are three families. Each is one of the three lines that bound
    an eighth of the bulb's skin (firsts), again and again, smaller towards the corner that lies across from it."""
    Bd = G['bodies'][b]; key = '_skinmore%d' % way
    if key in Bd: return Bd[key]
    out = {'y': [], 'z': []}; Bd[key] = out; Lo = layout(G, b, way)
    if Lo is None or source(G, b, way) is None or top_pair(G, b, way) is None: return out
    up = float(Bd['up'])

    def col(t, side):
        c = [c for c in Lo['cols'] if c['side'] == side and abs(c['t'] - t) <= PAIR_T]; return min(c, key=lambda c: abs(c['t'] - t)) if c else None

    def flat(c): return (complex(c['at']), 0.0)

    def vert(c): return (complex(c['F']), c['HANG'] * up)

    def first(t): q, h = first_at(G, b, np.array([_snap(t)]), way); return (complex(q[0]), float(h[0]))
    for c0 in sorted(Lo['cols'], key=lambda c: (-c['side'], c['t'])):
        s = c0['side']; t = c0['t'] if s > 0 else 1.0 - c0['t']
        if not (PAIR_T < t < 0.25) or abs(t - 0.25) <= 0.06: continue          # the columns between the root end and the middle
        c1 = col(0.5 - t if s > 0 else 0.5 + t, s)                            # ... and the one as far from the far end
        if c1 is None: continue
        y = {'tag': ('y', c0['q'], c1['q']), 'half': s, 't': t, 'ends': {1: flat(c1), 0: flat(c0)},
             'sides': {1: first(0.25 + s * t), -1: first(0.75 - s * t)}}
        z = {'tag': ('z', c0['q'], c1['q']), 'half': s, 't': t, 'ends': {1: vert(c1), 0: vert(c0)}, 'sides': {1: first(c1['t']), -1: first(c0['t'])}}
        if min(abs(y['sides'][1][1]), abs(y['sides'][-1][1])) >= least: out['y'].append(y)
        if min(abs(z['ends'][1][1]), abs(z['ends'][0][1])) >= least: out['z'].append(z)
    return out


def fit4(G, b, ln, way=WAY, own=False):
    """where the copy `ln` of body b goes (see firsts) -> (P0: the middle between the copy's two ends, three
    numbers; the copy: _copy). own: every place counted from body b's spine (how far along it, how far to its
    left, how high): P0 and the copy say where it goes in those three numbers (where_own)"""
    Bd = G['bodies'][b]; kept = Bd.setdefault('_skinfit%d' % way, {}); key = (tuple(ln['tag']), bool(own))
    if key not in kept:
        def p3(e): v = to_own(G, b, e[0])[0] if own else complex(e[0]); return np.array([v.real, v.imag, float(e[1])])
        E3 = {e: p3(ln['ends'][e]) for e in (1, 0)}; S3 = {d: p3(ln['sides'][d]) for d in (1, -1)}; P0 = 0.5 * (E3[1] + E3[0])
        kept[key] = (P0, _copy(source(G, b, way), {e: E3[e] - P0 for e in (1, 0)}, {d: S3[d] - P0 for d in (1, -1)}, across=bool(own and ln.get('across'))))
    return kept[key]


def where4(G, b, ln, way=WAY, thick=1.0):
    """for the copy `ln` of body b's rim: the function wish.Scene.graft asks (thick: see where)"""
    So = source(G, b, way); P0, Cp = fit4(G, b, ln, way)

    def fn(P, h, labs):
        P, h, labs, shape = _row(P, h, labs); base, more = _target(G, b, So, Cp, P, h, labs, thick, way); Y = P0 + base + more
        return (Y[:, 0] + 1j * Y[:, 1]).reshape(shape), Y[:, 2].reshape(shape)
    return fn


def own_frame(G, b, way=WAY):
    """whether body b's copies along its spine are laid by the spine (where_own): not if, seen from its spine, the
    body's four quarters do not lie round its middle in their order (such a body is copied straight)"""
    Bd = G['bodies'][b]; key = '_skinown%d' % way
    if key not in Bd:
        So = source(G, b, way); Bd[key] = False
        if So is not None:
            M = to_own(G, b, So['M'])[0]; a = [np.angle(to_own(G, b, p)[0] - M) for p in (So['E'][1], So['R'][1], So['E'][0], So['R'][-1])]
            cuts = [float((x - a[0]) % (2 * math.pi)) for x in a[1:]]; Bd[key] = bool(0.0 < cuts[0] < cuts[1] < cuts[2] < 2 * math.pi)
    return Bd[key]


def to_own(G, b, p):
    """plate places p seen from body b's spine: how far along it + i how far to its left (wish.chart)"""
    p = np.atleast_1d(np.asarray(p, complex)); s_, o_, _ok = W.chart(G['bodies'][b], p); return s_ + 1j * o_


def from_own(G, b, u):
    """the other way round: the plate places that lie u.real along body b's spine and u.imag to its left"""
    u = np.asarray(u, complex); z, nl = W.on_line(G['bodies'][b], np.ravel(u.real)); return z.reshape(u.shape) + u.imag * nl.reshape(u.shape)


def where_own(G, b, ln, way=WAY, thick=1.0):
    """for the copy `ln` of body b's rim, laid by the body's own spine: the function wish.Scene.graft asks.

    where4 lays the rim straight. A copy that runs along a bent spine (Twisted) would leave the bulb, and one that
    runs across it would not stand highest over the spine. So here the copy's four places are counted from the
    spine: how far along it, how far to its left, how high. The copy is laid in those three numbers (fit4, own) and
    laid back along the spine, so it bends as the spine does where it comes to lie. A side bulb of the rim is not
    bent: it goes with its root, whole. Where the spine is straight (Basilica, Rabbit) this is where4. Every line
    is laid this way: those across the spine (the yz line, the pairs: where, first_at), those along it and the
    level ones (put_line)."""
    if not own_frame(G, b, way): return where4(G, b, ln, way, thick)
    So = source(G, b, way); P0, Cp = fit4(G, b, ln, way, own=True); Bd = G['bodies'][b]

    def fn(P, h, labs):
        P, h, labs, shape = _row(P, h, labs); base, more = _target(G, b, So, Cp, P, h, labs, thick, way); Y = P0 + base
        z, nl = W.on_line(Bd, Y[:, 0])
        return (z + (Y[:, 1] + more[:, 1]) * nl + more[:, 0] * (-1j * nl)).reshape(shape), (Y[:, 2] + more[:, 2]).reshape(shape)
    return fn


def lay_of(G, b, ln, way=WAY, thick=1.0):
    """the function that lays the copy `ln`: by the body's own spine (where_own)"""
    return where_own(G, b, ln, way, thick)


def put_line(Sc, b, ln, a=1.0, way=WAY, thick=1.0):
    """draws body b's rim, with the bulbs on it, as the copy `ln` into the Scene Sc (see more_lines)"""
    So = source(Sc.G, b, way)
    if So is None: return
    thick = min(1.0, max(0.0, float(thick)))
    Sc.graft(b, None, lay_of(Sc.G, b, ln, way, thick), ('line', int(b)) + tuple(ln['tag']) + (way,), a, part=So['part'], phase=2.0 + 8.0 * (1.0 - thick), size=small(Sc.G, b, ln, way))


def line4(G, b, ln, end=1, side=1, way=WAY):
    """the stretch rim(end, side) as it lies in the copy `ln` -> (plate places, heights)"""
    p = rim(G, b, end, side, way=way); return lay_of(G, b, ln, way)(p, np.zeros(len(p)), np.full(len(p), int(b)))


# ------------------------------------------------------------------------------------------------ lines to draw on the solids
def rim(G, b, end=1, side=1, n=120, way=WAY):
    """the edge of body b from the root of the bulb over (side 1) or under (-1) the middle of its spine to the end
    `end` of the spine (1 far, 0 root): plate places, in that order. (The edge as wish.half_wide has it: without the
    small dents at each pinch point.)"""
    So = source(G, b, way); Bd = G['bodies'][b]; W.half_wide(Bd, G, b)
    s0 = float(np.clip(W.chart(Bd, np.array([So['R'][side]]))[0][0], 0.0, Bd['long'])); s = np.linspace(s0, Bd['long'] if end else 0.0, n)
    z, nl = W.on_line(Bd, s); wide = np.interp(s, Bd['ws'], Bd['wl'] if side > 0 else Bd['wr'])
    p = z + side * wide * nl; p[0] = So['R'][side]; p[-1] = So['E'][end]; return p


def line(G, b, pair, end=1, side=1, turn=2.0, way=WAY):
    """the stretch rim(end, side) as it lies in the copy for the pair -> (plate places, heights)"""
    p = rim(G, b, end, side, way=way); return where(G, b, pair, way, turn)(p, np.zeros(len(p)), np.full(len(p), int(b)))


def seam(pair, flat_side=1, vert_side=1, up=1.0, n=2):
    """the seam of the cut through the pair: the straight stretch from the root of a vertical bulb (vert_side: 1
    the left bulb's, -1 the right one's) to a flat bulb's root (flat_side: 1 left, -1 right) -> (plate places, heights)"""
    cl, cr = pair; v = cl if vert_side > 0 else cr; t = np.linspace(0.0, 1.0, n)
    return v['F'] + ((cl if flat_side > 0 else cr)['at'] - v['F']) * t, v['HANG'] * up * (1.0 - t)


def along(G, b, off=0.0, way=WAY):
    """how far round the eye stands (degrees, as wish.View counts them) when it looks along body b's spine from the
    far end, turned `off` degrees further round towards looking straight down on the bulb's left: at 0 the cut
    across the spine is seen flat on, with the flat bulb of the left side at the right; at 90 the eye looks from
    above along the plate at the spine lying across the picture, the far end at the right"""
    So = source(G, b, way); T = So['E'][1] - So['E'][0]; d = -T / abs(T) * np.exp(-1j * math.radians(off))
    return math.degrees(math.atan2(d.real, d.imag))


# ------------------------------------------------------------------------------------------------ the skin raised to the lines
def profile(G, b, way=WAY):
    """the rim of body b as a line's copy lays it: (al: -1 the root end of the spine ... 1 the far end, at 2 BINS + 1
    places; {1: be over those places on the left side, -1: on the right}): how far to the side the laid rim reaches,
    by the two numbers al and be of a quarter (see QUARTER): 0 at the ends, 1 at the roots of the bulbs over and
    under the middle. It is the same in all four quarters (EVENLY ROUND)."""
    Bd = G['bodies'][b]; key = '_skinprof%d' % way
    if key in Bd: return Bd[key]
    lg, rg = source(G, b, way)['rim']
    al = rg * np.cos(0.5 * math.pi * lg); be = np.maximum.accumulate(rg * np.sin(0.5 * math.pi * lg)); o = np.argsort(al, kind='stable')
    ab = np.linspace(-1.0, 1.0, 2 * BINS + 1); half = np.interp(np.abs(ab), al[o], be[o]); half[0] = half[-1] = 0.0
    Bd[key] = (ab, {1: half, -1: half.copy()}); return Bd[key]


def crest(G, b, way=WAY):
    """how high the lines across body b's spine stand, by the place of the spine they stand over -> (lengths along
    the spine, heights). At a pair's chord: as high as the pair's vertical bulbs stand. Between two pairs: evenly
    from the one to the other, evened out (CREST_EVEN). Nothing at the two ends of the spine."""
    Bd = G['bodies'][b]; key = '_skincrest%d' % way
    if key in Bd: return Bd[key]
    K = W.pairs(G, b); n = float(len(K['x']) - 1); pts = {0.0: 0.0, float(Bd['long']): 0.0}
    for cl, cr in pairs_of(G, b, way): pts[float(np.interp(2.0 * n * _snap(cl['t']), K['x'], K['cc']))] = 0.5 * (abs(cl['HANG']) + abs(cr['HANG']))
    xs = np.array(sorted(pts)); ys = np.array([pts[x] for x in xs]); s = np.linspace(0.0, float(Bd['long']), 513); y = np.interp(s, xs, ys)
    sm = ndi.gaussian_filter1d(y, CREST_EVEN * 512.0 / max(len(xs) - 1, 1), mode='nearest'); sm = sm + np.interp(s, xs, ys - np.interp(xs, s, sm))
    Bd[key] = (s, np.maximum(sm, 0.0)); return Bd[key]


def _mix(G, b, way=WAY):
    """for a line across body b's spine, as it is seen from above: (u: the share of the way from the spine to the
    edge, at 513 places; how much of the way from the place of the spine its xz bulb stands over to the place its
    xy bulb hangs at the line has gone there: 0 over the spine, 1 at the edge). It is _laid's mix for the points of
    the rim: at the share u across the rim stands be(u) high (profile), so the angle round the cut has the cosine
    squared u * u / (u * u + be * be)."""
    ab, prof = profile(G, b, way); u = np.linspace(0.0, 1.0, 513); be = np.interp(u, ab, prof[1]); return u, u * u / np.maximum(u * u + be * be, 1e-18)


RAY_ACROSS = 65              # a line across the spine, seen from above, is known at this many distances from the spine


def _rays(G, b, way=WAY):
    """the lines across body b's spine as the skin is raised to them (loft), seen from the spine -> (x: chord numbers,
    finely; cc: the place of the spine the chord's xz bulbs stand over; a: RAY_ACROSS distances from the spine,
    evenly; {1: off on the left side, -1: on the right}). The chord x leaves the spine at cc(x) to either side and
    at the distance a from the spine it lies off(x, a) further along the spine. It reaches R(x) across, to its
    partner point of the edge, which lies m(x) R(x) further along; on the way it goes as the yz line does: at the
    share u of the way across, m R mix(u) further along (_mix). m and R are evened out over RAY_EVEN partner points
    (the edge is ragged: chords laid to its every dent cross each other, and the skin would stand in steps where
    they do). And if chords still cross inside the body, all of them are made more like one another (as the chord
    whose m and R are the means) until none do."""
    Bd = G['bodies'][b]; key = '_skinrays%d' % way
    if key in Bd: return Bd[key]
    K = W.pairs(G, b); n = len(K['x']) - 1; ul = to_own(G, b, K['zl']); ur = to_own(G, b, K['zr']); cc = np.asarray(K['cc'], float)
    xf = np.linspace(0.0, float(n), RAY_FINE * n + 1); ccf = np.interp(xf, K['x'], cc); ccf = np.maximum.accumulate(ccf) + 1e-9 * xf; off = {}; um, mx = _mix(G, b, way)
    wide = CHORD_PAST * float(max(np.abs(ul.imag).max(), np.abs(ur.imag).max())); ag = np.linspace(0.0, wide, RAY_ACROSS); even = {}
    for side, u in ((1, ul), (-1, ur)):
        v = (u.real - cc) / np.maximum(np.abs(u.imag), 1e-9); v[0] = v[1]; v[-1] = v[-2]
        mf = np.interp(xf, K['x'], ndi.gaussian_filter1d(v, RAY_EVEN, mode='nearest'))
        Rf = np.maximum(np.interp(xf, K['x'], ndi.gaussian_filter1d(np.abs(u.imag), RAY_EVEN, mode='nearest')), 2.0 * G['step'])
        full = (mf * Rf)[:, None] * np.interp(np.minimum(ag[None, :] / Rf[:, None], 1.0), um, mx)
        one = float(mf.mean()) * float(Rf.mean()) * np.interp(np.minimum(ag / float(Rf.mean()), 1.0), um, mx)[None, :]
        f = 1.0
        while f > 1e-3 and (np.diff(ccf)[:, None] + f * np.diff(full, axis=0) <= 0).any(): f *= 0.8      # never so uneven that two chords cross inside the body
        f = f if f > 1e-3 else 0.0; off[side] = one + f * (full - one); even[side] = f
    Bd[key] = (xf, ccf, ag, off); Bd[key + 'even'] = even; return Bd[key]


def _chord(G, b, s, o, way=WAY):
    """the number of the line across body b's spine through the places that lie s along the spine and o to its left"""
    xf, ccf, ag, off = _rays(G, b, way); s = np.asarray(s, float); o = np.asarray(o, float); a = np.abs(o); x = np.zeros(s.shape); dx = float(xf[1] - xf[0]); da = float(ag[1] - ag[0])
    for side in (1, -1):
        sel = (o >= 0) if side > 0 else (o < 0)
        if not sel.any(): continue
        lo = np.zeros(int(sel.sum())); hi = np.full(len(lo), float(xf[-1])); ss = s[sel]; aa = np.minimum(a[sel], float(ag[-1])) / da
        for _ in range(26):                                                 # where along the spine a chord lies grows with its number, at any distance from the spine
            mid = 0.5 * (lo + hi)
            go = np.interp(mid, xf, ccf) + ndi.map_coordinates(off[side], [mid / dx, aa], order=1, mode='nearest') < ss; lo = np.where(go, mid, lo); hi = np.where(go, hi, mid)
        x[sel] = 0.5 * (lo + hi)
    return x


def loft(G, b, way=WAY):
    """how high the skin of body b stands over each of its places when it is raised to the lines across its spine
    -> None, or (the height above the plate, the depth below it: grids like the flat fractal's, 0 where the body is
    not). Over the place that lies on the chord x (chord_of), at the share al of the way from the spine to where
    the body ends along that chord, the skin stands as high as the rim's copy would in a line put there: the height
    of such a line (crest) times the laid rim's height be(al) (profile). Over the body's own edge it stands no
    steeper than SLOPE: the edge has dents the chords know nothing of."""
    Bd = G['bodies'][b]; key = '_loft%d' % way
    if key in Bd: return Bd[key]
    Bd[key] = None; So = source(G, b, way); K = W.pairs(G, b)
    if So is None or K is None: return None
    step = G['step']; own = So['own']; r0, r1, c0, c1 = _box(own); sub = (slice(r0, r1), slice(c0, c1)); o = own[sub]; shape = o.shape
    # 1. every place of the body: on which chord it lies, and how far across. Seen from the spine (how far along it:
    #    evened out, SPINE_EVEN; where the spine bends, places on the inner side of the bend lie as near to two
    #    stretches of it, and how far along jumps between them)
    iy, ix = np.nonzero(o); sp, A, _ok = W.chart(Bd, (G['x0'] + (ix + c0) * step) + 1j * (G['y0'] - (iy + r0) * step)); n = len(K['x']) - 1
    sg = np.zeros(shape, np.float32); sg[iy, ix] = sp; wt = ndi.gaussian_filter(o.astype(np.float32), SPINE_EVEN); sp = (ndi.gaussian_filter(sg, SPINE_EVEN) / np.maximum(wt, 1e-6))[iy, ix]
    X = _chord(G, b, sp, A, way)
    # 2. how far the body reaches along each chord, on either side: the furthest of the chords that leave the spine
    #    about where it does, evened out along the spine (REACH_EVEN; not chord by chord: where many chords leave the
    #    spine close together their reaches would change within a few grid steps, and the skin stand in a step);
    #    and at least as far as from the place to the body's edge (a spike of the body that reaches out past its
    #    neighbours: the skin goes down to its edge, and not to the plate where the neighbours end)
    xf, ccf, _a, _off = _rays(G, b, way); C = np.interp(X, xf, ccf); nb = 8 * n + 1; long_ = float(Bd['long']); i = np.clip(np.round(C / long_ * (nb - 1)).astype(np.int64), 0, nb - 1)
    wd = int(round(8 * REACH_EVEN)) | 1; cb = np.linspace(0.0, long_, nb); reach = np.zeros(len(X))
    for side in (1, -1):
        sel = (A >= 0) if side > 0 else (A < 0); far_ = np.full(nb, 2.0 * step); np.maximum.at(far_, i[sel], np.abs(A[sel]))
        far_ = ndi.gaussian_filter1d(ndi.maximum_filter1d(far_, wd), 4.0 * REACH_EVEN, mode='nearest'); reach[sel] = np.interp(C[sel], cb, far_)
    al = np.clip(np.abs(A) / np.maximum(np.maximum(reach, np.abs(A) + np.maximum(G['far'][sub][iy, ix], 0.0)), 1e-9), 0.0, 1.0)
    # 3. as high as a line across would stand there, times the laid rim's height; and no steeper over the body's own edge
    cs, ch = crest(G, b, way); ab, prof = profile(G, b, way); g = np.zeros(shape, np.float32); g[iy, ix] = np.interp(C, cs, ch) * np.interp(al, ab, prof[1])
    wt = ndi.gaussian_filter(o.astype(np.float32), FOOT_EVEN); far = ndi.gaussian_filter(np.where(o, G['far'][sub], 0.0).astype(np.float32), FOOT_EVEN) / np.maximum(wt, 1e-6)
    g = np.minimum(g, SLOPE * far)
    wt = ndi.gaussian_filter(o.astype(np.float32), LOFT_EVEN)                  # evened out over the body's own places
    full = np.zeros(G['inside'].shape, np.float32); full[sub] = np.where(o, ndi.gaussian_filter(np.where(o, g, 0.0).astype(np.float32), LOFT_EVEN) / np.maximum(wt, 1e-6), 0.0)
    Bd[key] = (full, full.copy()); return Bd[key]


def _fill(G, box, P, z, over, under):
    """lays places of space (plate places P, heights z) into the two grids of the part `box` of the flat fractal's
    grid: the highest above the plate at each grid place into `over`, the deepest below it into `under`"""
    step = G['step']; r0, r1, c0, c1 = box; P = np.ravel(P); z = np.ravel(z)
    ix = np.round((P.real - G['x0']) / step).astype(np.int64) - c0; iy = np.round((G['y0'] - P.imag) / step).astype(np.int64) - r0
    ok = (ix >= 0) & (ix < c1 - c0) & (iy >= 0) & (iy < r1 - r0); at = iy[ok] * (c1 - c0) + ix[ok]; z = z[ok]
    for grid, v in ((over, z), (under, -z)):
        m = v >= 0; o = np.argsort(v[m], kind='stable'); grid.ravel()[at[m][o]] = np.maximum(grid.ravel()[at[m][o]], v[m][o])     # the highest is written last


def lofts(G, b, way=WAY):
    """how high the skin of body b stands over each of its places when it is raised to the lines of one family
    -> None, or {'x': loft (the lines across the spine), 'y': ..., 'z': ...}, each (the height above the plate, the
    depth below it), as loft gives them.

    'y' and 'z' are found as more_lines lays its copies, for every point of the edge in place of the columns only:
    the copy's outline is laid into the grid for every such point, and each grid place keeps the highest that came
    over it. (They are three skins and not one: only where the rim is an ellipse or a diamond do the three families
    of copies sweep out the same surface. Where the spine bends hard some of the body is reached by no outline: there
    the skin of the lines across the spine stands, see LOFT_GAP.)"""
    Bd = G['bodies'][b]; key = '_lofts%d' % way
    if key in Bd: return Bd[key]
    Bd[key] = None; Lx = loft(G, b, way); K = W.pairs(G, b)
    if Lx is None or top_pair(G, b, way) is None: return None
    So = source(G, b, way); own = So['own']; box = _box(own); r0, r1, c0, c1 = box; sub = (slice(r0, r1), slice(c0, c1)); o = own[sub]; shape = o.shape
    n = len(K['x']) - 1; nx = int(LOFT_FINE * max(shape)); up = float(Bd['up']); bent = own_frame(G, b, way); ab, prof = profile(G, b, way)
    xx = np.linspace(0.0, 0.5 * n, nx)[:, None]; al = np.linspace(-1.0, 1.0, nx | 1)[None, :]; be = {d: np.interp(al, ab, prof[d]) for d in (1, -1)}

    def spined(p): return to_own(G, b, np.ravel(p)).reshape(p.shape) if bent else p          # as the copies are laid: by the body's own spine (where_own)

    def back(u): return from_own(G, b, u) if bent else u

    def edge(x, left): return W._cinterp(x, K['x'], K['zl'] if left else K['zr'])

    def first(x, left): q, h = first_at(G, b, 0.5 * x / n if left else 1.0 - 0.5 * x / n, way); return spined(q), h          # where the yz line carries the edge's point at the chord x

    def over_spine(x):                                                      # where a pair hanging at the chord x would have its vertical bulbs: over which place of the spine, and how high
        return spined(W._over(Bd, np.interp(np.ravel(x), K['x'], K['cc']))[0].reshape(x.shape)), np.interp(np.interp(x, K['x'], K['cc']), *crest(G, b, way))
    out = {'x': Lx}
    for fam in ('y', 'z'):
        over = np.full(shape, -1.0, np.float32); under = np.full(shape, -1.0, np.float32)
        for half in (1, -1):
            if fam == 'y':                                                  # upright along the spine, on the side `half` of it
                e0 = spined(edge(xx, half > 0)); e1 = spined(edge(n - xx, half > 0)); z0 = z1 = np.zeros(xx.shape)
                S = {1: first(0.5 * n + half * xx, True), -1: first(0.5 * n + half * xx, False)}
            else:                                                           # level, above (half 1) or below the plate
                (e0, z0), (e1, z1) = over_spine(xx), over_spine(n - xx); z0 = half * up * z0; z1 = half * up * z1
                S = {1: first(n - xx, half * up > 0), -1: first(xx, half * up > 0)}
            p0 = 0.5 * (e0 + e1); zm = 0.5 * (z0 + z1)
            for d in (1, -1):
                _fill(G, box, back(p0 + al * 0.5 * (e1 - e0) + be[d] * (S[d][0] - p0)), zm + al * 0.5 * (z1 - z0) + be[d] * (S[d][1] - zm), over, under)
        wt = ndi.gaussian_filter(o.astype(np.float32), LOFT_EVEN); got = []
        wf = ndi.gaussian_filter(o.astype(np.float32), FOOT_EVEN); foot = SLOPE * ndi.gaussian_filter(np.where(o, G['far'][sub], 0.0).astype(np.float32), FOOT_EVEN) / np.maximum(wf, 1e-6)      # no steeper over the body's own edge, as in loft
        for i, grid in enumerate((over, under)):
            miss = grid < 0
            if miss.all(): got.append(Lx[i]); continue
            if miss.any():                                                  # a few places between the outlines: as the nearest; a part none came over: as the lines across the spine have it
                dist, idx = ndi.distance_transform_edt(miss, return_indices=True); grid = np.where(dist > LOFT_GAP, Lx[i][sub], grid[idx[0], idx[1]])
            grid = np.minimum(grid, foot)
            full = np.zeros(G['inside'].shape, np.float32); full[sub] = np.where(o, ndi.gaussian_filter(np.where(o, grid, 0.0).astype(np.float32), LOFT_EVEN) / np.maximum(wt, 1e-6), 0.0)
            got.append(full)
        out[fam] = tuple(got)
    Bd[key] = out; return out


def loft3(G, b, way=WAY):
    """how high the skin of body b stands when it is raised to the lines of all three families -> None, or (the
    height above the plate, the depth below it): at every place the highest of the three skins (lofts), so that no
    copy stands out of it"""
    Bd = G['bodies'][b]; key = '_loft3%d' % way
    if key not in Bd:
        L = lofts(G, b, way); Bd[key] = None if L is None else tuple(np.maximum(np.maximum(L['x'][i], L['y'][i]), L['z'][i]) for i in (0, 1))
    return Bd[key]


def raise_skin(Sc, b, rise=1.0, way=WAY, across=False):
    """draws the skin of body b raised to its lines (loft3) into the Scene Sc: the body's own places, as high as
    loft3 says. rise: how far it has risen, from the swollen body as it is (0) to the lines (1). across: raised to
    the lines across the spine alone (loft): one even skin, for the fillings that set no lines into it (fill.py)"""
    G = Sc.G; Lf = loft(G, b, way) if across else loft3(G, b, way); So = source(G, b, way)
    if Lf is None: return
    over, under = Lf; step = G['step']; shape = over.shape; r = min(1.0, max(0.0, float(rise)))

    Lv = W.Level(G); fine = W.ZOOM is not None and W.ZOOM.get('asks') is not None

    def fn(P, h, labs):
        P = np.asarray(P, complex); h = np.broadcast_to(np.asarray(h, float), P.shape)
        if fine:
            # places of a finer grid (zoom.py): between four places of the grid evenly, so that they do not stand in steps
            o = Lv.at(over, P.real, P.imag); u = Lv.at(under, P.real, P.imag)
        else:
            ix = np.clip(np.round((P.real - G['x0']) / step).astype(np.int64), 0, shape[1] - 1); iy = np.clip(np.round((G['y0'] - P.imag) / step).astype(np.int64), 0, shape[0] - 1)
            o = over[iy, ix]; u = under[iy, ix]
        return P, (1.0 - r) * h + r * np.where(h > 0, np.maximum(o, h), np.where(h < 0, -np.maximum(u, -h), 0.0))      # never lower than the swollen body it is raised from (the ends of the spine: no line stands there)
    Sc.graft(b, None, fn, ('loft', int(b), way) + (('across',) if across else ()), 1.0, part=(So['own'], _box(So['own'])), phase=r)


# ================================================================================================ the yz line: 90, 45, 90
# THE LINE, THE BULB'S OWN ARMS and THE ROUND PICTURE in the head: the line as part C's slide 3 shows it. (Part D's slides 3 and 4 still
# stand on the line as it was before: put, first_at, loft: the whole stretch of the edge from the bulb over the middle
# to the end of the spine, laid by the spine. They are to be made anew on this one.)
INNER_GRID = 0.0013          # a body's inside is worked out on a grid of its own about this coarse (units), whatever grid the pictures have
INNER_ROOM = 8               # ... with this many of its places of room round the body (places a surface is drawn from lie a little outside the body)
ARM_NECK = 5.0               # an arm is walked from where the body has this many of that grid's steps to its edge on either side
ARM_N = 257                  # an arm is kept at this many places, evenly apart,
ARM_EVEN = 0.012             # evened out over this much of its length (units)
ARM_MID = (0.55, 0.75)       # THE ARM IN THE MIDDLE OF ITS NECK: an arm is moved onto the middle of the body it runs in from the first of these shares of its length on, wholly from the second (nearer the bulb's middle the body is no neck)
ARM_MID_REACH = 0.02         # ... the middle is looked for across the arm, as far to either side as the place lies from the edge, and this share of the arm's length at least,
ARM_MID_TOP = 0.8            # as the middle of the places that lie more than this share as far from the edge as the furthest of them does,
ARM_MID_TIMES = 4            # this many times over (from where the time before found it);
ARM_MID_EVEN = 0.003         # how far it is moved is evened out over this much of the arm's length (units)
HALF_NEAR = 0.02             # a side bulb that hangs this near the middle of a quarter (lam 1/2) goes with the bulb that hangs there
ROOT_NEAR = 0.03             # a side bulb that hangs this near the root of the bulb over (under) the middle hangs AT that root with it (a share of how far that root lies from the middle): the line's two ends have those bulbs already
LINE_N = 31                  # a red line on a half of the line has this many places
CUT_FULL = 6.0               # a piece of the line on its way holds the body's places this many steps of the surface's grid past a side of its wedges as high as they are (laid ON the side: the surface stands whole up to the cut),
CAP_SLOPE = 7.0              # and further past lower by this many times how much further: the face of the cut (a piece is a closed solid, and no patch of that face is long enough to be taken for a tear)
SEAM_FAR = 3.0               # THE TWO SPACES OF THE LINE: where the xz copy has the ray to the bulb in the middle of a quarter is kept out to this many times as far as that bulb lies from the body's middle,
SEAM_N = 769                 # at this many places
ARM_ACROSS = 257             # THE LINE'S END AT AN XY BULB: where the arm lies against the straight line from the middle to the root is kept at this many places of that line
ARM_END = (0.76, 0.88)       # ... the neck is laid by the arm alone (the flat neck rotated a quarter about its arm) from the second of these shares of the arm's length on, not at all before the first,
ARM_FULL = 1.6               # where a place lies no further off the arm than this many times as far as the arm's place there lies from the edge (the neck's own places do),
ARM_NONE = 2.5               # and not at all from this many times on (what lies there is not the neck: the lay by the arm does not tell such places apart),
ARM_LEAST = 3.0              # that distance from the edge taken as this many grid steps at least,
ARM_PAST = 0.05              # and past the arm's end less and less, not at all this share of its length past it (there is no arm there: only the root's own few places lie past it)
FOLD_ROOM = 2                # THE LINE AT ITS END: its surface has this many grid places more than it needs round the far side of a wedge (they stand 0 high)


def inner(G, b, way=WAY):
    """the inside of body b as its edge has it, worked out once on a grid of its own (about INNER_GRID coarse) ->
    None (no pair over the middle), or
        'o', 'z', 'tz'  the body's own line ACROSS its spine (THE BULB'S OWN ARMS in the head): lengths along it (0
                        at the middle, + towards the xy bulb on the left), its places, its directions (length 1)
        'wide'          how far each of those places lies from the body's edge
        'long'          {1: how long the arm to the xy bulb on the left is, -1: to the one on the right}
        'M', 't', 'n'   the middle, the spine's direction there and the direction to its left (length 1)"""
    Bd = G['bodies'][b]; key = '_skininner%d' % way
    if key in Bd: return Bd[key]
    Bd[key] = None; So = source(G, b, way)
    if So is None: return None
    from scipy import sparse
    from scipy.sparse.linalg import splu
    step = G['step']; st = max(1, int(round(INNER_GRID / step))); h = st * step; r0, r1, c0, c1 = _box(So['own']); pad = INNER_ROOM
    ins = np.pad(So['own'][r0:r1:st, c0:c1:st], pad); x0 = G['x0'] + (c0 - pad * st) * step; y0 = G['y0'] - (r0 - pad * st) * step
    ys, xs = np.nonzero(ins); n = len(ys); num = np.full(ins.shape, -1, np.int64); num[ys, xs] = np.arange(n); zc = x0 + xs * h + 1j * (y0 - ys * h)
    rows = [np.arange(n)]; cols = [np.arange(n)]; vals = [np.full(n, 4.0)]
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        nb = num[ys + dy, xs + dx]; ok = nb >= 0; rows.append(np.nonzero(ok)[0]); cols.append(nb[ok]); vals.append(np.full(int(ok.sum()), -1.0))
    lu = splu(sparse.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)))
    # the arms: the way from each xy bulb's root straight up the warmth to the middle (as lines.py finds a bent spine)
    M = complex(So['M']); e = np.zeros(n); e[int(np.argmin(np.abs(zc - M)))] = 1.0; Wm = np.zeros(ins.shape); Wm[ys, xs] = lu.solve(e)
    gy, gx = np.gradient(Wm); far2 = ndi.distance_transform_edt(ins) * h; far = far2[ys, xs]

    def slope(z): c = [[(y0 - z.imag) / h], [(z.real - x0) / h]]; return complex(ndi.map_coordinates(gx, c, order=1)[0], -ndi.map_coordinates(gy, c, order=1)[0])

    def arm(side):
        R = complex(So['R'][side]); d = np.abs(zc - R); start = None
        for rad in np.arange(4.0 * h, 0.5 * abs(R - M), 1.5 * h):
            ring = (d > 0.9 * rad) & (d < 1.1 * rad)
            if ring.any() and far[ring].max() >= ARM_NECK * h: start = complex(zc[ring][int(np.argmax(far[ring]))]); break
        if start is None: return None
        w = [start]; z = start; ds = 0.5 * h
        for _ in range(int(8.0 * abs(R - M) / ds)):
            g1 = slope(z)
            if abs(g1) == 0: return None
            g2 = slope(z + 0.5 * ds * g1 / abs(g1)); g2 = g1 if abs(g2) == 0 else g2
            z = z + ds * g2 / abs(g2); w.append(z)
            if abs(z - M) < 6.0 * h: return np.array([M] + w[::-1] + [R])       # from the middle out to the root
        return None

    def even(z, over=ARM_EVEN):
        s = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(z)))]); z = W._cinterp(np.linspace(0.0, s[-1], ARM_N), s, z); sig = over / max(s[-1] / (ARM_N - 1), 1e-12)
        zs = ndi.gaussian_filter1d(z.real, sig, mode='nearest') + 1j * ndi.gaussian_filter1d(z.imag, sig, mode='nearest')
        zs = zs + (z[0] - zs[0]) + (z[-1] - zs[-1] - z[0] + zs[0]) * np.linspace(0.0, 1.0, ARM_N)
        return np.concatenate([[0.0], np.cumsum(np.abs(np.diff(zs)))]), zs

    def centred(s, z):
        """THE ARM IN THE MIDDLE OF ITS NECK. The way up the warmth runs in the neck that ends in the xy bulb, but
        not in its middle where the neck is bent (Twisted: a sixth of the neck's width off it, and the last stretch
        to the root straight, outside the neck). The line's end at an xy bulb is the neck rotated about the arm
        (_yz_lay), so the arm is to be the neck's own middle: each place of the arm's outer part (ARM_MID) is moved
        across the arm to where the body is as far from its edge on one side as on the other. What then lies past
        the root is left out: the arm ends in the root, coming along the neck."""
        kk = np.linspace(-1.0, 1.0, 161); t = np.gradient(z, s); nu = -1j * t / np.maximum(np.abs(t), 1e-12); mv = np.zeros(len(z)); R = z[-1]

        def far_at(p): return ndi.map_coordinates(far2, [(y0 - p.imag) / h, (p.real - x0) / h], order=1)
        for _ in range(ARM_MID_TIMES):
            p = z + mv * nu; off = np.maximum(far_at(p), ARM_MID_REACH * s[-1])[:, None] * kk[None, :]; F = far_at(p[:, None] + off * nu[:, None]); top = F.max(axis=1)
            wt = np.maximum(F - ARM_MID_TOP * top[:, None], 0.0); mv = mv + np.where(top > 0, (wt * off).sum(axis=1) / np.maximum(wt.sum(axis=1), 1e-30), 0.0)
        x = np.clip((s / s[-1] - ARM_MID[0]) / (ARM_MID[1] - ARM_MID[0]), 0.0, 1.0); mv = ndi.gaussian_filter1d(mv * x * x * (3.0 - 2.0 * x), ARM_MID_EVEN / max(s[-1] / (len(s) - 1), 1e-12), mode='nearest'); zc = z + mv * nu
        i = int(np.argmin(np.where(x[:-1] >= 1.0, np.abs(zc[:-1] - R), np.inf))); zc = np.concatenate([zc[:i + (1 if abs(zc[i] - R) > 0.25 * h else 0)], [R]])
        s = np.concatenate([[0.0], np.cumsum(np.abs(np.diff(zc)))]); return np.linspace(0.0, s[-1], ARM_N), W._cinterp(np.linspace(0.0, s[-1], ARM_N), s, zc)
    got = {}
    for side in (1, -1):
        a = arm(side); got[side] = even(a if a is not None else np.array([M, complex(So['R'][side])]))     # (no way up the warmth: straight)
        if a is not None: got[side] = centred(*got[side])
    o = np.concatenate([-got[-1][0][::-1][:-1], got[1][0]]); z = np.concatenate([got[-1][1][::-1][:-1], got[1][1]]); tz = np.gradient(z, o); tz = tz / np.maximum(np.abs(tz), 1e-12)
    tz[0] = tz[1]; tz[-1] = tz[-2]                                           # (the last step into a root is too short to say which way the arm comes)
    nl = complex(W.on_line(Bd, np.array([So['sM']]))[1][0]); wide = ndi.map_coordinates(far2, [(y0 - z.imag) / h, (z.real - x0) / h], order=1)
    Bd[key] = {'o': o, 'z': z, 'tz': tz, 'wide': wide, 'long': {1: float(got[1][0][-1]), -1: float(got[-1][0][-1])}, 'M': M, 't': -1j * nl, 'n': nl}
    return Bd[key]


def _frame(G, b, Y, high, way=WAY):
    """the places Y of a copy that lies across body b along its arms (three numbers each: how far off the arms'
    line, towards the far end of the spine; how far along it, 0 at the middle and + to the left; how high) ->
    (plate places, the direction along the line there, the direction off it: complex, length 1).
    FROM XY SPACE TO XZ SPACE: on the plate the line is the body's own arms; at the height `high` of the xz bulbs'
    roots it runs straight, square to the spine. Between: by the height, as a share of `high`, squared: that much
    of the straight line (on the laid rim that is about sin(a) squared, a the angle round the middle of the cut;
    and it is even through the plate and through the middle, where the copy's own body is thickest)."""
    In = inner(G, b, way); o = Y[:, 1]; oc = np.clip(o, In['o'][0], In['o'][-1])
    tg = W._cinterp(oc, In['o'], In['tz']); g = W._cinterp(oc, In['o'], In['z']) + (o - oc) * tg
    w = np.clip(np.abs(Y[:, 2]) / max(float(high), 1e-12), 0.0, 1.0) ** 2; tau = (1.0 - w) * tg + w * In['n']; tau = tau / np.maximum(np.abs(tau), 1e-12); nu = -1j * tau
    return g + w * (In['M'] + o * In['n'] - g) + Y[:, 0] * nu, tau, nu


def _space(G, b, Y, high, way=WAY):
    """_frame's places as three numbers of space each"""
    q = _frame(G, b, Y, high, way)[0]; return np.stack([q.real, q.imag, Y[:, 2]], axis=-1)


def _wedges(So):
    """THE WEDGES of the body (the yz line; see the head) -> by quarter (R - M, Q - M): from the body's middle to
    the root of the bulb over (under) the middle of the spine, and to the root of the bulb in the middle of the
    quarter (plate, complex)"""
    if 'wedges' not in So: So['wedges'] = np.array([(complex(So['R'][d] - So['M']), complex(So['poly'][i][KNOTS // 2] - So['M'])) for i, (e, d) in enumerate(SECS)])
    return So['wedges']


def _wedge_ab(So, qi, P):
    """the plate places P by the wedges qi (one each) -> (a, b): the place is M + a (R - M) + b (Q - M)"""
    Wg = _wedges(So)[qi]; eR = Wg[..., 0]; eQ = Wg[..., 1]; v = np.asarray(P, complex) - So['M']; det = (np.conj(eR) * eQ).imag
    return (np.conj(v) * eQ).imag / det, (np.conj(eR) * v).imag / det


def _in_wedge(So, P, qs=(0, 1, 2, 3)):
    """the plate places P in the wedges qs -> (which of them each lies in, or nearest to; a, b (_wedge_ab) there:
    below 0 past a side of the wedge; how far past the side it lies, units: 0 in the wedge)"""
    P = np.asarray(P, complex); n = len(P); Wg = _wedges(So); qi = np.zeros(n, np.int64); A = np.zeros(n); Bv = np.zeros(n); ms = np.full(n, np.inf)
    for i in qs:
        eR, eQ = Wg[i]; a, b = _wedge_ab(So, i, P); m = abs((np.conj(eR) * eQ).imag) * np.maximum(np.maximum(-a, 0.0) / abs(eQ), np.maximum(-b, 0.0) / abs(eR)); t = m < ms
        qi[t] = i; A[t] = a[t]; Bv[t] = b[t]; ms[t] = m[t]
    return qi, A, Bv, ms


def _yz_side(So, P, qs, Hown, Lv):
    """the plate places P for a piece of the yz line on its way, made of the wedges qs -> (j, a, b: the place is
    laid as the wedge j's place M + a (R - M) + b (Q - M); past: it lies past a side of the wedges, and that place
    is the nearest one ON the side; H: how high the flat solid stands over that place (where `past`); ms: how far
    past the sides it lies).
    THE CUT. A piece on its way ends at the sides of its wedges. The body's places a little past a side are laid
    ON the side: as high as the solid stands there up to CUT_FULL steps past, then lower and lower (CAP_SLOPE):
    they are the face of the cut, upright on the side, and the piece is a closed solid."""
    Wg = _wedges(So); j, a, b, ms = _in_wedge(So, P, qs); past = (a < 0) | (b < 0); a = np.maximum(a, 0.0); b = np.maximum(b, 0.0); H = np.zeros(len(a))
    if past.any(): z = So['M'] + a[past] * Wg[j[past], 0] + b[past] * Wg[j[past], 1]; H[past] = Lv.at(Hown, z.real, z.imag)
    return j, a, b, past, H, ms


def _yz_base(G, b, way=WAY):
    """where the yz line of body b lies, before its side bulbs (yz_fit; THE TWO SPACES OF THE LINE in the head).
    In the three numbers of _frame, counted from the line's middle 'P0' (halfway between the ends of the two arms):
        'A', 'V'       by quarter: the end of the arm on the quarter's side of the cut (where the xy bulb hangs), and
                       the root of the xz bulb over (under) the middle; 'high': how high those roots stand
        'Pr'           by quarter: where the root Q of the bulb in the middle of the quarter lies when the wedge is
                       rotated up about the arm as it is (R on the arm's end): the lower half in the real xy space
        'hang', 'sR'   by quarter: how high the xz copy has the root R, and how far along the spine from the middle
        'upq'          by quarter, at SEAM_N places rho = 0 .. SEAM_FAR: where the xz copy, rotated about the
                       upright through R, has the wedge's place M + rho (Q - M) (the upper half in the warped xz
                       space)
        'Pq'           by quarter: where Q goes, the root of the bulb in the middle: onto the cut's diagonal, as far
                       out against R as the XZ COPY has it. The two halves meet on the straight line to it.
        'loc', 'sig'   by quarter: what takes the wedge's places (counted from the body's middle, complex) to the
                       arm its flipped half is laid at (1, or half a turn: the body is its own image under half
                       a turn about its middle); which way is up for what lies off an arm towards the far end
                       of the spine (1 or -1)
        'dir', 'far',  by quarter, for the flipped half (THE LINE'S END AT AN XY BULB): the direction of the
        'arm'          straight line from the middle to the root the half is laid at (complex, length 1) and its
                       length; at ARM_ACROSS places of that line, evenly: what the arm's place across from it is
                       to be moved by, so that it is laid ON the arms' line, as far along it as it lies along
                       the arm (the half rotated up as it is has it where the straight line's lay puts it)"""
    Bd = G['bodies'][b]; key = '_skinyzbase%d' % way
    if key not in Bd:
        So = source(G, b, way); In = inner(G, b, way); cl, cr = top_pair(G, b, way); up = float(Bd['up']); Wg = _wedges(So); M = So['M']

        def top(c): d = complex(c['F']) - In['M']; return np.array([(d * np.conj(In['t'])).real, (d * np.conj(In['n'])).real, c['HANG'] * up])
        E3 = {1: np.array([0.0, In['long'][1], 0.0]), 0: np.array([0.0, -In['long'][-1], 0.0])}; S3 = {1: top(cl), -1: top(cr)}; P0 = 0.5 * (E3[1] + E3[0])
        Aq = np.array([E3[e] - P0 for e, d in SECS], float); Vq = np.array([S3[d] - P0 for e, d in SECS], float); hang = {1: float(cl['HANG']), -1: float(cr['HANG'])}
        sR = {d: float(W.upright(G, b, way, np.array([So['R'][d]]))[2][0]) - So['sM'] for d in (1, -1)}
        Ba = {'P0': P0, 'A': Aq, 'V': Vq, 'high': 0.5 * (abs(S3[1][2]) + abs(S3[-1][2])), 'hang': np.array([hang[d] for e, d in SECS]), 'sR': np.array([sR[d] for e, d in SECS])}
        la = np.linalg.norm(Aq, axis=1); ah = Aq / la[:, None]; vh = Vq - np.sum(Vq * ah, axis=1)[:, None] * ah; vh = vh / np.linalg.norm(vh, axis=1)[:, None]; th = np.abs(np.angle(Wg[:, 1] / Wg[:, 0]))
        Ba['Pr'] = (la / np.abs(Wg[:, 0]) * np.abs(Wg[:, 1]))[:, None] * (np.cos(th)[:, None] * ah + np.sin(th)[:, None] * vh)
        rho = np.linspace(0.0, SEAM_FAR, SEAM_N); Ba['upq'] = np.stack([_yz_up(G, b, Ba, np.full(SEAM_N, i), M + rho * Wg[i, 1], way) for i in range(4)])
        q1 = _yz_up(G, b, Ba, np.arange(4), M + Wg[:, 1], way); Ba['Pq'] = (np.linalg.norm(q1, axis=1) / np.linalg.norm(Vq, axis=1))[:, None] * (Aq + Vq) / math.sqrt(2.0)
        Ba['loc'] = np.array([complex(So['R'][1 if e == 1 else -1] - M) / Wg[i, 0] for i, (e, d) in enumerate(SECS)]); Ba['sig'] = float(np.sign(Vq[0, 2]))
        Ba['dir'] = np.zeros(4, complex); Ba['far'] = np.zeros(4); Ba['arm'] = np.zeros((4, ARM_ACROSS, 3))
        for i, (e, d) in enumerate(SECS):
            sd = 1 if e == 1 else -1; c = complex(So['R'][sd] - M); m = (In['o'] * sd >= 0); od = np.argsort(np.abs(In['o'][m])); oo = In['o'][m][od]; zz = In['z'][m][od]
            xm = np.maximum.accumulate(((zz - M) * np.conj(c / abs(c))).real) + 1e-12 * np.arange(len(zz)); xs = np.linspace(0.0, abs(c), ARM_ACROSS)
            a, bb = _wedge_ab(So, np.full(ARM_ACROSS, i), M + (W._cinterp(xs, xm, zz) - M) / Ba['loc'][i]); Cq = a[:, None] * Aq[i] + bb[:, None] * Ba['Pr'][i]
            Ba['dir'][i] = c / abs(c); Ba['far'][i] = abs(c); Ba['arm'][i, :, 1] = np.interp(xs, xm, oo) - P0[1] - Cq[:, 1]; Ba['arm'][i, :, 2] = -Cq[:, 2]
            Ba['arm'][i, 0] = 0.0; Ba['arm'][i, -1] = 0.0
        Bd[key] = Ba
    return Bd[key]


def _yz_up(G, b, Ba, j, P, way=WAY):
    """the plate places P of the wedges j as the xz copy has them (wish.upright), rotated about the upright through
    the xz bulb's root: what the copy has along the spine lies along the cut, towards the arm of the quarter's end
    of the spine; what it has high is as high. The body's middle goes to the middle of the cut and R to the xz
    bulb's root, exactly -> three numbers each, counted from the line's middle"""
    s1, b1 = W.upright(G, b, way, P)[2:]; r = b1 / Ba['hang'][j]; Y = r[:, None] * Ba['V'][j]; Y[:, 1] += (s1 - source(G, b, way)['sM']) - Ba['sR'][j] * r
    return Y


def _arm_at(G, b, P, way=WAY):
    """the plate places P by body b's arms (inner) -> (o: how far along the arms' line the place of it nearest to P
    lies, as _frame counts, past an end straight on; s: how far off the line P lies there, + towards the far end
    of the spine). _frame the other way round, on the plate."""
    In = inner(G, b, way); P = np.asarray(P, complex); z = In['z']; o = In['o']; n = len(z)
    if '_tree' not in In: In['_tree'] = cKDTree(np.stack([z.real, z.imag], axis=-1))
    i = In['_tree'].query(np.stack([P.real, P.imag], axis=-1))[1]; best = np.full(len(P), np.inf); oo = np.zeros(len(P))
    for i0 in (np.clip(i - 1, 0, n - 2), np.clip(i, 0, n - 2)):
        d = z[i0 + 1] - z[i0]; t = ((P - z[i0]) * np.conj(d)).real / np.maximum(np.abs(d) ** 2, 1e-30)
        t = np.clip(t, np.where(i0 == 0, -np.inf, 0.0), np.where(i0 == n - 2, np.inf, 1.0)); dist = np.abs(P - (z[i0] + t * d)); m = dist < best
        best[m] = dist[m]; oo[m] = (o[i0] + t * (o[i0 + 1] - o[i0]))[m]
    oc = np.clip(oo, o[0], o[-1]); tg = W._cinterp(oc, o, In['tz']); tg = tg / np.maximum(np.abs(tg), 1e-12); g = W._cinterp(oc, o, z) + (oo - oc) * tg
    return oo, ((P - g) * np.conj(-1j * tg)).real


def _yz_lay(G, b, fl, j, a, bb, way=WAY):
    """THE TWO SPACES OF THE LINE (the head): the wedges' places M + a (R - M) + bb (Q - M) (j: their quarters) as a
    half of the yz line lays them (fl: the half that is flipped over; one for all, or one each) -> three numbers
    each, counted from the line's middle. A place is laid as its half's own space has it (flipped over: the wedge
    rotated up about the arm; else: the xz copy, _yz_up), and moved by its share of what the place of the ray to Q
    as far out (a + bb) is moved by, to where the two halves meet (the straight line from the cut's middle to
    'Pq' of _yz_base): no share on the ray to R, all of it on the ray to Q, evenly between (by bb against a + bb,
    eased at both rays).
    THE LINE'S END AT AN XY BULB (the head): the flipped half follows the arm. Each place is moved by what the
    arm's place ACROSS from it (as far along the straight line from the middle to R) is to be moved by to lie on
    the arms' line, as far along as it lies along the arm ('arm' of _yz_base): the wedge sheared along the
    straight line, no fold in it. And the neck's own places (ARM_END, ARM_FULL) are laid by the arm alone
    (_arm_at: on the arms' line, as far along it as the arm's place nearest to them, as high as they lie off the
    arm): the flat neck rotated a quarter about its arm, as it is. Neither on the half of the wedge next to the
    ray to Q (less and less from the middle of the wedge on): there the two halves meet."""
    Ba = _yz_base(G, b, way); So = source(G, b, way); Wg = _wedges(So); j = np.asarray(j, np.int64); a = np.asarray(a, float); bb = np.asarray(bb, float); n = len(a)
    fl = np.broadcast_to(np.asarray(fl, bool), (n,)); rho = a + bb; u = np.clip(bb / np.maximum(rho, 1e-12), 0.0, 1.0); f = (u * u * (3.0 - 2.0 * u))[:, None]
    rc = np.clip(rho, 0.0, SEAM_FAR); x = rc / SEAM_FAR * (SEAM_N - 1); i0 = np.minimum(x.astype(np.int64), SEAM_N - 2); t = (x - i0)[:, None]; on = (np.maximum(rho, 0.0) / np.maximum(rc, 1e-12))[:, None]     # (past the table: straight on)

    def at(tab): return ((1.0 - t) * tab[j, i0] + t * tab[j, i0 + 1]) * on
    seam = np.maximum(rho, 0.0)[:, None] * Ba['Pq'][j]; Y = np.zeros((n, 3)); m = fl; k = ~fl
    if m.any():
        def ease(x): x = np.clip(x, 0.0, 1.0); return x * x * (3.0 - 2.0 * x)
        jm = j[m]; In = inner(G, b, way); pl = Ba['loc'][jm] * (a[m] * Wg[jm, 0] + bb[m] * Wg[jm, 1]); o_, s_ = _arm_at(G, b, So['M'] + pl, way); lo = np.where(o_ > 0, In['long'][1], In['long'][-1])
        x = np.clip((pl * np.conj(Ba['dir'][jm])).real / Ba['far'][jm], 0.0, 1.0) * (ARM_ACROSS - 1); k0 = np.minimum(x.astype(np.int64), ARM_ACROSS - 2); x = (x - k0)[:, None]; near = (1.0 - ease(2.0 * u[m] - 1.0))[:, None]
        own = a[m, None] * Ba['A'][jm] + bb[m, None] * Ba['Pr'][jm] + near * ((1.0 - x) * Ba['arm'][jm, k0] + x * Ba['arm'][jm, k0 + 1]) + f[m] * (seam[m] - rho[m, None] * Ba['Pr'][jm])
        wd = np.maximum(np.interp(o_, In['o'], In['wide']), ARM_LEAST * G['step'])
        g = near * (ease((np.abs(o_) / lo - ARM_END[0]) / (ARM_END[1] - ARM_END[0])) * (1.0 - ease((np.abs(s_) / wd - ARM_FULL) / (ARM_NONE - ARM_FULL))) * (1.0 - ease((np.abs(o_) - lo) / (ARM_PAST * lo))))[:, None]
        Y[m] = own + g * (np.stack([np.zeros(len(o_)), o_ - Ba['P0'][1], Ba['sig'] * s_], axis=-1) - own)         # (the line's numbers count from its middle, the arms' from the body's)
    if k.any(): Y[k] = _yz_up(G, b, Ba, j[k], So['M'] + a[k] * Wg[j[k], 0] + bb[k] * Wg[j[k], 1], way) + f[k] * (seam[k] - at(Ba['upq'])[k])
    return Y


def _yz_rim(G, b, fl, qi, lam, way=WAY):
    """the points of the line's rim at lam of the quarters qi as a half lays them (fl: the half that is flipped
    over): three numbers each, counted from the line's middle. The rim is the edge's own points (poly) as the
    half lays them, straight between them (in the line's three numbers: between two of them the edge itself does
    not run straight on the plate, and the lay is not straight everywhere). Below lam 1/2 the rim goes on as the
    other half has it (its point at 1 - lam): the line is the stretch twice, about the bulb in the middle"""
    So = source(G, b, way); Bd = G['bodies'][b]; key = '_skinyzrim%d' % way; qi = np.asarray(qi, np.int64); lam = np.asarray(lam, float); hi = lam >= 0.5; l2 = np.where(hi, lam, 1.0 - lam); n0 = KNOTS // 2
    if key not in Bd:
        qq = np.repeat(np.arange(4), KNOTS + 1 - n0); a, bb = _wedge_ab(So, qq, np.concatenate([So['poly'][i][n0:] for i in range(4)]))
        Bd[key] = {h: _yz_lay(G, b, h, qq, a, bb, way).reshape(4, KNOTS + 1 - n0, 3) for h in (False, True)}
    x = np.clip(l2 * KNOTS - n0, 0.0, KNOTS - n0); i0 = np.minimum(x.astype(np.int64), KNOTS - n0 - 1); t = (x - i0)[:, None]; Y = np.zeros((len(lam), 3))
    for h in (False, True):
        m = (hi == bool(fl)) == h
        if m.any(): T = Bd[key][h]; Y[m] = (1.0 - t[m]) * T[qi[m], i0[m]] + t[m] * T[qi[m], i0[m] + 1]
    return Y


def yz_fold(G, b, way=WAY):
    """THE LINE AT ITS END IS ONE SOLID. On its way the line is pieces (yz_parts): what is flipped over moves apart
    from what is not. Where it lies at its end, its body is drawn once more as one surface, so that nothing shows
    where two wedges meet: there is no edge there. A wedge laid as it is is drawn from its own places. Its mirror
    image, the flipped wedge, is drawn from the grid's places on the FAR side of the bulb in the middle of the
    quarter: a place there, M + c u + b (Q - M), is laid where the flipped wedge has the wedge's place
    M + c (R - M) + b (Q - M), as high as the flat solid stands over THAT place (whatever stands at the place it
    is drawn from: wish.Scene.graft, anywhere). On the ray to the bulb in the middle (c = 0) that is the same
    place for both: the surface goes on across it. u is one ray for the two quarters of an end of the spine, and
    the two flipped wedges that meet along an arm are as high there: one surface too.
    -> by quarter u (plate, complex): towards the spine's end, as long as R lies out"""
    Bd = G['bodies'][b]; key = '_skinyzfold%d' % way
    if key not in Bd:
        So = source(G, b, way); Wg = _wedges(So); Bd[key] = np.array([abs(Wg[i, 0]) * (So['E'][e] - So['M']) / abs(So['E'][e] - So['M']) for i, (e, d) in enumerate(SECS)])
    return Bd[key]


def _fold(So, P, rays):
    """the plate places P in the line at its end (yz_fold; rays: by quarter u) -> (j: the quarter whose wedge each
    is drawn into; mir: into the flipped one; a, b: it is drawn as the wedge's place M + a (R - M) + b (Q - M)).
    Round the body's middle lie eight stretches: of each quarter the wedge, from the ray to R to the ray to Q, and
    its far side, from the ray to Q to u."""
    P = np.asarray(P, complex); n = len(P); Wg = _wedges(So); v = P - So['M']; j = np.zeros(n, np.int64); mir = np.zeros(n, bool); A = np.zeros(n); Bv = np.zeros(n); best = np.full(n, -np.inf)
    for i in range(4):
        eQ = Wg[i, 1]
        for m, e1 in ((False, Wg[i, 0]), (True, rays[i])):
            det = (np.conj(e1) * eQ).imag; a = (np.conj(v) * eQ).imag / det; bb = (np.conj(e1) * v).imag / det
            ins = abs(det) * np.minimum(a / abs(eQ), bb / abs(e1)); t = ins > best; j[t] = i; mir[t] = m; A[t] = a[t]; Bv[t] = bb[t]; best[t] = ins[t]
    return j, mir, np.maximum(A, 0.0), np.maximum(Bv, 0.0)


def _yz_copy(G, b, fl, tau, way=WAY):
    """a half of the yz line of body b (_yz_base). fl: the half that is flipped over -> 'A', 'V' (by quarter),
    'P' (by quarter: where the root of the bulb in the middle goes: the two halves meet there), 'N' (by quarter: the
    direction the line is thick in, length 1; flipped over, not mirrored: what was the wedge's one face is its
    other), 'fl', 'tau' (how many times as thick the wedges are laid), 'root', 'tab' (by side bulb, see _copy:
    WHOLE BULBS)"""
    So = source(G, b, way); Ba = _yz_base(G, b, way); Aq = Ba['A']; Vq = Ba['V']; Nq = np.cross(Aq, Vq)
    Nq = Nq / np.maximum(np.linalg.norm(Nq, axis=1), 1e-12)[:, None] * np.array([1.0, -1.0, 1.0, -1.0])[:, None]
    if fl: Nq = -Nq
    Cy = {'A': Aq, 'V': Vq, 'P': _yz_lay(G, b, False, np.arange(4), np.zeros(4), np.ones(4), way), 'N': Nq, 'fl': bool(fl), 'tau': float(tau)}
    Kd = So['kids']; q = Kd['quarter']
    if len(q):
        a, bb = _wedge_ab(So, q, Kd['at']); root = _yz_lay(G, b, fl, q, a, bb, way)
        ch = _yz_rim(G, b, fl, q, Kd['l1'], way) - _yz_rim(G, b, fl, q, Kd['l0'], way); ln = np.maximum(np.linalg.norm(ch, axis=1), 1e-12); T = ch / ln[:, None]
        Nk = Nq[q] - np.sum(Nq[q] * T, axis=1)[:, None] * T; Nk = Nk / np.maximum(np.linalg.norm(Nk, axis=1), 1e-12)[:, None]
        Wd = np.cross(T, Nk); Wd = Wd / np.maximum(np.linalg.norm(Wd, axis=1), 1e-12)[:, None]; Wd = Wd * np.where(np.sum(Wd * root, axis=1) < 0, -1.0, 1.0)[:, None]
        Cy['root'] = root; Cy['tab'] = (ln / Kd['long'])[:, None, None] * np.stack([T, Wd, Nk], axis=2)
    else: Cy['root'] = np.zeros((0, 3)); Cy['tab'] = np.zeros((0, 3, 3))
    return Cy


def yz_fit(G, b, way=WAY):
    """where the yz line of body b goes -> (P0: the middle between its two ends; {False: the half that is laid as
    it is, True: the half that is flipped over} (_yz_copy); how high the xz bulbs' roots stand), in the three
    numbers of _frame (_yz_base, _yz_lay). The line is laid as many times as thick as its flat sides are made
    larger (the root of that: one number for the whole line, so the halves fit)"""
    Bd = G['bodies'][b]; key = '_skinyz%d' % way
    if key not in Bd:
        So = source(G, b, way); Ba = _yz_base(G, b, way); Wg = _wedges(So); Pq = _yz_lay(G, b, False, np.arange(4), np.zeros(4), np.ones(4), way)
        laid = sum(float(np.linalg.norm(np.cross(Ba[u][i], Pq[i]))) for i in range(4) for u in ('A', 'V')); flat = 2.0 * sum(abs(float((np.conj(eR) * eQ).imag)) for eR, eQ in Wg)
        tau = math.sqrt(laid / max(flat, 1e-18))
        Bd[key] = (Ba['P0'], {False: _yz_copy(G, b, False, tau, way), True: _yz_copy(G, b, True, tau, way)}, Ba['high'])
    return Bd[key]


def yz_parts(G, b, way=WAY):
    """the pieces the yz line of body b is made of -> [{'fl' (it is flipped over), 'qs' (its wedges: quarters),
    'part' (its places: a bool grid and its part of the grid, for wish.Scene.graft), 'carry' (by side bulb, and
    one more for no bulb: it goes with this piece), 'end' (it is drawn where the line lies at its end, not on
    its way), 'fold' (it is the line's body as one solid, yz_fold)}].
    On its way the line is three pieces:
        the four wedges as they are, with the side bulbs from the bulb in the middle of each quarter to the bulb
        over (under) the middle of the spine (lam from 1/2 to 1). They are one piece: two wedges meet along each arm;
        the two wedges of the spine's far end flipped over, with those side bulbs but for the bulb in the middle of
        a quarter and what hangs within HALF_NEAR of it (that bulb stands on the line the others are flipped
        about, and is there once); and the two of its root end.
    Such a piece holds the body's places a little past the sides of its wedges too (CUT_FULL, CAP_SLOPE): the face
    of the cut (_yz_side).
    At its end the line is: the side bulbs of each of those three, as pieces of their own; and its body as ONE
    solid (yz_fold): the wedges' own places and, for their mirror images, the places these are drawn from."""
    Bd = G['bodies'][b]; key = '_skinyzparts%d' % way
    if key not in Bd:
        So = source(G, b, way); kid = So['kid'][G['full']]; hang = (kid >= 0) & G['inside']; Kd = So['kids']; at = Kd['at']; Wg = _wedges(So)
        lam = np.where(np.minimum(np.abs(at - So['R'][1]), np.abs(at - So['R'][-1])) <= ROOT_NEAR * So['half'], -1.0, Kd['lam'])     # (where a root is a whirl, Twisted, its bulbs' own roots lie a little apart)
        r0, r1, c0, c1 = _box(So['own']); ys, xs = np.nonzero(So['own'][r0:r1, c0:c1]); P = (G['x0'] + (c0 + xs) * G['step']) + 1j * (G['y0'] - (r0 + ys) * G['step'])
        Hm = np.where(So['own'], np.maximum(G['far'], G['rise']), 0.0); Lv = W.Level(G); out = []
        for fl, qs in ((False, (0, 1, 2, 3)), (True, tuple(i for i, (e, d) in enumerate(SECS) if e == 1)), (True, tuple(i for i, (e, d) in enumerate(SECS) if e == 0))):
            carry = np.concatenate([(lam >= (0.5 + HALF_NEAR if fl else 0.5 - HALF_NEAR)) & np.isin(Kd['quarter'], qs), [False]])
            H2, ms = _yz_side(So, P, qs, Hm, Lv)[4:]
            keep = ms <= CUT_FULL * W.MESH_STRIDE * G['step'] + np.maximum(Hm[r0 + ys, c0 + xs], H2) / CAP_SLOPE
            m = hang & carry[kid]; m[r0 + ys[keep], c0 + xs[keep]] = True; bx = _box(m)
            out.append({'fl': fl, 'qs': qs, 'part': (m, (bx[0] - bx[0] % 12, bx[1], bx[2] - bx[2] % 12, bx[3])), 'carry': carry, 'end': False, 'fold': False})      # (every piece's surface from the same places of the grid, whatever stride it takes: two pieces meet with the same points)
        for Pc in list(out):                                                  # at the end: each piece's side bulbs alone,
            m = hang & Pc['carry'][kid]
            if m.any(): out.append(dict(Pc, part=(m, _box(m)), end=True))
        reach = 1.5 * float(np.max(np.abs(Wg))); M = So['M']; nr, nc = So['own'].shape                               # and the body as one solid (yz_fold): the wedges' own places, and for their mirror images the places these are drawn from
        f0 = max(int((G['y0'] - M.imag - reach) / G['step']), 0); f1 = min(int((G['y0'] - M.imag + reach) / G['step']) + 2, nr); g0 = max(int((M.real - reach - G['x0']) / G['step']), 0); g1 = min(int((M.real + reach - G['x0']) / G['step']) + 2, nc)
        fy, fx = np.mgrid[f0:f1, g0:g1]; Pf = ((G['x0'] + fx * G['step']) + 1j * (G['y0'] - fy * G['step'])).ravel(); j, mir, a_, b_ = _fold(So, Pf, yz_fold(G, b, way)); S = M + a_ * Wg[j, 0] + b_ * Wg[j, 1]
        m = np.zeros(So['own'].shape, bool); far = (mir & (Lv.at(Hm, S.real, S.imag) > 0)).reshape(fy.shape); far = ndi.binary_dilation(far, structure=np.ones((3, 3), bool), iterations=FOLD_ROOM) & mir.reshape(fy.shape)
        m[f0:f1, g0:g1] = far | (So['own'][f0:f1, g0:g1] & ~mir.reshape(fy.shape))
        out.append({'fl': False, 'qs': (0, 1, 2, 3), 'part': (m, _box(m)), 'carry': np.zeros(len(Kd['lam']) + 1, bool), 'end': True, 'fold': True})
        Bd[key] = out
    return Bd[key]


def _yz_marks(G, b, way=WAY):
    """for the flip (where_yz) -> (the middle of the line; by quarter the direction from it to the root of the bulb
    in the middle of the quarter, length 1; by quarter which way round the half is flipped, 1 or -1: it comes over
    on the side of the spine's far end), places and directions as three numbers of space"""
    Bd = G['bodies'][b]; key = '_skinyzmarks%d' % way
    if key not in Bd:
        In = inner(G, b, way); P0, Cys, high = yz_fit(G, b, way); Cy = Cys[False]
        C0 = _space(G, b, P0[None, :], high, way)[0]; d = _space(G, b, P0 + Cy['P'], high, way) - C0
        d = d / np.maximum(np.linalg.norm(d, axis=1), 1e-12)[:, None]; top = _space(G, b, P0 + Cy['V'], high, way) - C0
        sg = np.sign(np.cross(d, top) @ np.array([In['t'].real, In['t'].imag, 0.0])); Bd[key] = (C0, d, np.where(sg == 0, 1.0, sg))
    return Bd[key]


def _yz_on_way(G, b, turn, flip, S, qi, Xp, Xs, way=WAY):
    """places of the yz line on their way (where_yz: turn) -> three numbers of space each. S: where they are
    copied from (plate x and y, counted from the body's middle, and their height); qi: their quarters; Xp: where
    the half that is laid as it is puts them; Xs: where the flipped half does. (What a turn does not use may be None.)
    The flip: half a turn about the line from the middle of the cut through the root of the bulb in the middle of
    the quarter, and on the way what is left to where the flipped half lies (the cut is not a square, and it is not flat)."""
    So = source(G, b, way); turn = float(turn)
    if flip and turn >= 3.0: return Xs
    if turn >= 2.0 and not flip: return Xp
    if turn < 2.0:
        Ft = fit(G, b, top_pair(G, b, way), way); M = So['M']; u = min(1.0, max(0.0, turn)); w = min(1.0, max(0.0, turn - 1.0))
        whole = _about(*Ft['turn']) @ _about(*Ft['stand']); now = _about(Ft['turn'][0], w * Ft['turn'][1]) @ _about(Ft['stand'][0], u * Ft['stand'][1]); P1 = M + w * (Ft['P0'] - M)
        Y = ((1.0 - w) * S + w * ((Xp - np.array([Ft['P0'].real, Ft['P0'].imag, 0.0])) @ whole)) @ now.T
        return Y + np.array([P1.real, P1.imag, 0.0])
    C0, d, sg = _yz_marks(G, b, way); u = turn - 2.0; ph = (math.pi * u * sg[qi])[:, None]; dq = d[qi]; v = Xp - C0; par = np.sum(v * dq, axis=1)[:, None] * dq
    return C0 + par + np.cos(ph) * (v - par) + np.sin(ph) * np.cross(dq, v) + (u * u * (3.0 - 2.0 * u)) * (Xs - C0 - (2.0 * par - v))


def where_yz(G, b, piece=0, way=WAY, turn=3.0, thick=1.0, heights=None, a=1.0, sharp=None):
    """for a piece of the yz line of body b (yz_parts): the function wish.Scene.graft asks where the source's
    places go. turn: how far the line has come: 0 its places lie where they are copied from; 1 they stand upright
    about the spine; 2 they are turned round and laid between the bulb in the middle and the xz bulb (every piece
    lies there); 3 the flipped pieces are flipped over and lie between the bulb in the middle and the xy bulb.
    thick: see where. heights: how high the flat solid stands over its places (the Scene's heights; none: as high as
    a place is far from the edge); a: how far the piece is swollen (graft's).
    THE WEDGES: one of the body's own places is laid by its wedge (yz_fit), as high as the flat solid stands there.
    THE CUT (_yz_side): a place past a side of the piece's wedges is laid on the side, as the face of the cut: a
    piece on its way is a closed solid.
    The piece that is the line's body at its end (yz_parts: 'fold'; yz_fold) has a function of its own. sharp:
    (the fractal's row, what the Scene's bodies swell into: Scene.pointed): while a view is sharpened (wish.ZOOM)
    the mirror images get their heights from a grid as fine as the wedges get theirs from."""
    So = source(G, b, way); Pc = yz_parts(G, b, way)[int(piece)]; fl = Pc['fl']; qs = Pc['qs']; carry = Pc['carry']; turn = float(turn) if fl else min(float(turn), 2.0)
    P0, Cys, high = yz_fit(G, b, way); Lv = W.Level(G); Hown = np.where(So['own'], G['far'] if heights is None else heights, 0.0); M = So['M']; Kd = So['kids']; a = float(a)

    def swollen(H): return np.where(H > 0, np.maximum((1.0 - a) * W.PLATE / 2.0, a * H), 0.0)
    if Pc['fold']:
        rays = yz_fold(G, b, way); Wg = _wedges(So); Cp = Cys[False]; kept = {}

        def high_at(S, j):
            """how high the flat solid stands over the plate places S of the wedges j. While a view is sharpened
            (wish.ZOOM): from the finer grid the sharpened places themselves have their heights from"""
            Z = W.ZOOM
            if sharp is None or Z is None or Z.get('asks') is None: return Lv.at(Hown, S.real, S.imag)
            out = np.zeros(len(S))
            for i in range(4):
                m = j == i
                if not m.any(): continue
                box = (float(S[m].real.min()), float(S[m].real.max()), float(S[m].imag.min()), float(S[m].imag.max())); key = (i,) + tuple(round(v, 10) for v in box)
                if key not in kept:
                    if len(kept) >= 8: kept.clear()                       # (both sides of the surface ask for the same places, one after the other)
                    lv = W.finer(sharp[0], G, box, int(Z['fine']), rounded=sharp[1] < 1)
                    if lv is not None:
                        p = sharp[1]; hts = lv.far if p >= 1 else (lv.rise if p <= 0 else (1.0 - p) * lv.rise + p * lv.far)
                        bi = np.clip(np.round((G['y0'] - (lv.y0 - np.arange(lv.ins.shape[0]) * lv.step)) / G['step']).astype(np.int64), 0, So['own'].shape[0] - 1)
                        bj = np.clip(np.round((lv.x0 + np.arange(lv.ins.shape[1]) * lv.step - G['x0']) / G['step']).astype(np.int64), 0, So['own'].shape[1] - 1)
                        lv = (lv, np.where(lv.ins & So['own'][np.ix_(bi, bj)], hts, 0.0))
                    kept[key] = lv
                out[m] = Lv.at(Hown, S[m].real, S[m].imag) if kept[key] is None else kept[key][0].at(kept[key][1], S[m].real, S[m].imag)
            return out

        def whole(P, h, labs):                                                # THE LINE AT ITS END IS ONE SOLID (yz_fold)
            P, h, labs, shape = _row(P, h, labs); sg = 1.0 if float(np.sum(h)) >= 0 else -1.0; j, mir, a_, b_ = _fold(So, P, rays); T = thick * np.abs(h).astype(np.float64)
            if mir.any(): T[mir] = thick * swollen(high_at(M + a_[mir] * Wg[j[mir], 0] + b_[mir] * Wg[j[mir], 1], j[mir]))
            Y = P0 + _yz_lay(G, b, mir, j, a_, b_, way) + (Cp['tau'] * sg * T)[:, None] * Cp['N'][j]; q = _frame(G, b, Y, high, way)[0]
            return q.reshape(shape), Y[:, 2].reshape(shape)
        return whole

    def fn(P, h, labs):
        P, h, labs, shape = _row(P, h, labs); n = len(P); kid = So['kid'][labs] if labs is not None else np.full(n, -1, np.int64)
        car = carry[kid]; own = ~car; sg = 1.0 if float(np.sum(h)) >= 0 else -1.0; qi = np.zeros(n, np.int64); rel = P - M; Po = P[own]; ho = np.abs(h[own]).astype(np.float64)
        dx = np.abs(np.diff(P.real)); dx = dx[dx > 1e-12]; ds = float(dx.min()) if len(dx) else float(G['step'])         # how far apart the surface's places lie on the plate
        if car.any():
            k = kid[car]; qi[car] = Kd['quarter'][k]; rk = P[car] - Kd['at'][k]; comp = np.stack([(rk * np.conj(Kd['ts'][k])).real, (rk * np.conj(Kd['ns'][k])).real, h[car]], axis=-1)
        if own.any():
            j, a_, b_, past, H, ms = _yz_side(So, Po, qs, Hown, Lv); qi[own] = j; low = CAP_SLOPE * np.maximum(ms - CUT_FULL * ds, 0.0)

        def lay(half):
            Cy = Cys[half]; base = np.zeros((n, 3)); more = np.zeros((n, 3))
            if own.any():
                T = thick * np.where(ho > 0, np.maximum(np.where(past, swollen(H), ho) - low, 0.0), 0.0)
                base[own] = _yz_lay(G, b, half, j, a_, b_, way) + (Cy['tau'] * sg * T)[:, None] * Cy['N'][j]
            if car.any(): base[car] = Cy['root'][k]; more[car] = np.einsum('nij,nj->ni', Cy['tab'][k], comp)
            Y = P0 + base; q, tau, nu = _frame(G, b, Y, high, way); q = q + more[:, 0] * nu + more[:, 1] * tau
            return np.stack([q.real, q.imag, Y[:, 2] + more[:, 2]], axis=-1)
        Xp = lay(False) if turn < 3.0 else None; Xs = lay(True) if (fl and turn >= 2.0) else None; S = None
        if turn < 2.0 or (fl and turn < 3.0):
            hs = np.array(h, np.float64)
            if own.any(): hs[own] = sg * thick * np.where(ho > 0, np.maximum(ho - low, 0.0), 0.0)
            S = np.stack([rel.real, rel.imag, hs], axis=-1)
        X = _yz_on_way(G, b, turn, fl, S, qi, Xp, Xs, way)
        return (X[:, 0] + 1j * X[:, 1]).reshape(shape), X[:, 2].reshape(shape)
    return fn


def yz_small(G, b, way=WAY):
    """how large the yz line is laid against the body it is copied from (see small)"""
    So = source(G, b, way); Cy = yz_fit(G, b, way)[1][False]; A, V = Cy['A'], Cy['V']
    return float(max(np.linalg.norm(A[0] - A[1]) / max(abs(So['E'][1] - So['E'][0]), 1e-12), np.linalg.norm(V[0] - V[2]) / max(2.0 * So['half'], 1e-12)))


def put_yz(Sc, b, a=1.0, turn=3.0, way=WAY, thick=1.0, moves=False, body=True):
    """draws the yz line of body b into the Scene Sc: its pieces (yz_parts), each a solid of its own (turn,
    thick: see where_yz; moves: see put). What is flipped over is drawn from where it leaves the other (turn > 2).
    At its end (turn 3) the line is drawn as its body in one solid and its side bulbs (yz_fold). body False (at its
    end): the side bulbs alone, for a skin that passes through the line's rim (mid.py): the line's own body lies
    under that skin."""
    G = Sc.G
    if source(G, b, way) is None or top_pair(G, b, way) is None or inner(G, b, way) is None: return
    thick = min(1.0, max(0.0, float(thick))); turn = float(turn); size = 1.0 if moves else yz_small(G, b, way)
    for i, Pc in enumerate(yz_parts(G, b, way)):
        if (Pc['fl'] and turn <= 2.0) or Pc['end'] != (turn >= 3.0) or (Pc['fold'] and not body): continue
        t = turn if Pc['fl'] else min(turn, 2.0)
        Sc.graft(b, None, where_yz(G, b, i, way, t, thick, Sc.heights, a, (Sc.k, Sc.pointed)), ('line', int(b), 'yz', i, way), a, part=Pc['part'], phase=t + 8.0 * (1.0 - thick), size=size, anywhere=Pc['fold'])


def yz_way(G, b, way=WAY):
    """the approach the yz line of body b is laid by in a picture whose bulbs are stood upright by approach `way`
    (wish.WAYS) -> None: such a picture has no yz line. Approaches 2 and 3 stand the bulb over the middle of the
    spine straight over the bulb under it: the line is laid by the picture's own approach. Approach 1 slides no
    bulb along the spine. Where it stands the bulbs as approach 3 does, or very nearly (a spine that is drawn as it
    is: wish.plan has nothing to plan; the Basilica, the Rabbit, the Mandelbrot set), the line is laid by
    approach 3. Where the upright bulbs lean (Twisted) the bulb on top does not stand over the bulb underneath:
    there is no cut across the bulb for the line to lie in."""
    way = int(way)
    if way >= 2: return way
    return WAY if W.plan(G, b, 1) is None else None


def yz_bulbs(G, way=WAY):
    """the bulbs of the spine on which a picture of the WHOLE fractal draws the yz line (part C's slides after the
    one that tells the line; put_yz_all): the first bulb of the spine that has one. That is the middle bulb of each
    of the three fractals, and on the Mandelbrot set the round bulb beside the heart.
    Not yet the others:
        the smaller bulbs of the spine. The bulbs over and under their middle hang nearer one end of the spine than
        the bulb is wide there (python ..: source: |E - M| against 'half'). The line is the bulb laid across
        itself, so its own body is then longer than the room it has, and comes out through the bulb's skin.
        the Mandelbrot set's heart. Its bulbs at a quarter of the way round hang straight across from its cusp,
        where its spine ends: the cut across it has no middle inside the body (source finds none)."""
    for b in W.spine(G):
        w = yz_way(G, b, way)
        if w is not None and source(G, b, w) is not None and top_pair(G, b, w) is not None and inner(G, b, w) is not None: return [int(b)]
    return []


def put_yz_all(Sc, a=1.0, thick=1.0):
    """draws the yz line into the Scene Sc on every bulb a picture of the whole fractal has it on (yz_bulbs), laid
    by the approach that goes with the Scene's (yz_way) and as high as the Scene's solids stand (its heights: the
    inflation picked) -> the bulbs it was drawn on"""
    got = yz_bulbs(Sc.G, Sc.way)
    for b in got: put_yz(Sc, b, a=a, way=yz_way(Sc.G, b, Sc.way), thick=thick)
    return got


def yz_edge(G, b, end=1, side=1, n=LINE_N, way=WAY):
    """the stretch of body b's edge that the yz line is made of, in the quarter (end, side): from the root of the
    bulb over (under) the middle of the spine to the root of the bulb in the middle of the quarter -> (plate places,
    lam of each): the edge's points at the KNOTS' angles, straight between them"""
    So = source(G, b, way); lam = np.linspace(1.0, 0.5, n)
    return W._cinterp(lam, np.arange(KNOTS + 1) / float(KNOTS), So['poly'][SECS.index((int(end), int(side)))]), lam


def yz_line(G, b, end=1, side=1, turn=3.0, n=LINE_N, way=WAY):
    """that stretch as it lies in the yz line at `turn` (where_yz) -> [(plate places, heights)]: one line while
    only the half that is laid as it is is there; two while the other half is flipped over; and at the end one line,
    from the xz bulb's root over the bulb in the middle to the xy bulb's root"""
    So = source(G, b, way); P0, Cps, high = yz_fit(G, b, way); qi = np.full(n, SECS.index((int(end), int(side)))); p, lam = yz_edge(G, b, end, side, n, way); turn = float(turn)
    rel = p - So['M']; S = np.stack([rel.real, rel.imag, np.zeros(n)], axis=-1)
    Xp = _space(G, b, P0 + _yz_rim(G, b, False, qi, lam, way), high, way); Xs = _space(G, b, P0 + _yz_rim(G, b, True, qi, lam, way), high, way)
    A = _yz_on_way(G, b, min(turn, 2.0), False, S, qi, Xp, None, way)
    if turn <= 2.0: return [(A[:, 0] + 1j * A[:, 1], A[:, 2])]
    F = _yz_on_way(G, b, turn, True, S, qi, Xp, Xs, way)
    if turn < 3.0: return [(A[:, 0] + 1j * A[:, 1], A[:, 2]), (F[:, 0] + 1j * F[:, 1], F[:, 2])]
    X = np.concatenate([A, F[::-1][1:]]); return [(X[:, 0] + 1j * X[:, 1], X[:, 2])]


def yz_at(G, b, side, u, mu, way=WAY):
    """the yz line (90, 45, 90) on the side `side` of body b's spine (1 left, -1 right), above the plate (u 1) or
    below it (-1): the points of its rim at mu of the way from the xy bulb's root (0) over the 45 bulb (1/2) to the
    xz bulb's root (1), evenly by the angle the flat fractal counts its bulbs by -> (plate places, heights)"""
    P0, Cys, high = yz_fit(G, b, way); Ba = _yz_base(G, b, way); mu = np.clip(np.ravel(np.asarray(mu, float)), 0.0, 1.0)
    i = next(i for i, (e, d) in enumerate(SECS) if (e == 1) == (side > 0) and (Ba['V'][i][2] > 0) == (u > 0))
    qi = np.full(len(mu), i); lo = mu < 0.5; Y = np.zeros((len(mu), 3))
    if lo.any(): Y[lo] = _yz_rim(G, b, True, qi[lo], 1.0 - mu[lo], way)
    if (~lo).any(): Y[~lo] = _yz_rim(G, b, False, qi[~lo], mu[~lo], way)
    X = _space(G, b, P0 + Y, high, way); return X[:, 0] + 1j * X[:, 1], X[:, 2]
