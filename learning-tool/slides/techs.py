# -*- coding: utf-8 -*-
"""techs.py : the words of the menu of techniques, for part D's slides 1 and 2 (dt: the techniques themselves; dm:
what each of them puts on the skin). The six techniques to fill a bare triangle of a bulb's skin, numbered as mid.py
numbers them (mid.TECHS); its head tells each in full, and the two things that are the same for all of them (which
bulb a point gets, which bulbs a line gets). For cslide.py they are the slide's "ways" (WAYS): the menu is not about
how a bulb is stood upright (that is approach 3 throughout)."""
WAY_MENU = 'Technique'
WAYS = ((1, 'To the corners'), (2, 'To the sides'), (3, 'To both'), (4, 'Split in four'), (5, 'A triangle in the middle'), (6, 'Circles'))
WAY_LINE = {
    1: 'To the corners: one bulb in the middle of the triangle, joined to its three corners.',
    2: 'To the sides: one bulb in the middle, joined to the largest bulb of each side.',
    3: 'To both: one bulb in the middle, joined to the three corners and to the largest bulb of each side.',
    4: 'Split in four: no bulb in the middle. The largest bulbs of the three sides are joined to each other.',
    5: 'A triangle in the middle: three bulbs in place of one, each between two corners and joined to both, and the three joined to each other.',
    6: 'Circles: no lines. The largest circle that fits between the three sides holds a bulb, then the largest circle in each gap that is left.',
}
