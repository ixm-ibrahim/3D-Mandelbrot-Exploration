# -*- coding: utf-8 -*-
"""more_facts.py : the numbers three rules of the sentences of slides 8 and 9 (called R4, R7 and R8 here) need beyond shapes8\\facts8.json.

    python more_facts.py            writes more_facts.json beside this file and prints it as a table
    python more_facts.py --print    only prints (nothing is written)

Slides 8 and 9 read more_facts.json; neither works these numbers out a second way for its sentences (slide 8's
checks count them once more and compare). Everything is kept under the FRACTAL (its number 0, 1, 3 as text, as in
facts8.json; the fractal's word is in 'fractals') and under the OPTION'S KEY ('circle', the five picks' keys, the
six pairs' keys): json['facts']['1']['sides0']. Never under an option's number: a number is a place in a list
and moves when the list's order changes.

WHAT EACH NUMBER IS AND HOW IT IS COUNTED

  For all twelve options (the whole circle, the five picks, the six pairs):

  the cut      the cut through the fractal's middle from left to right, as the picture from the side shows it:
               pairshape's own cut (PQ._cut_of: for a pair PQ.count(pair, k)['cut'], for a pick pickshape's
               count, for the whole circle the distance from the flat fractal's edge). It is a table [across, up]:
               across the 1732 columns of the window's middle row (every column, in the flat fractal or not), up
               the heights PS.cut_heights(k), the middles of the drawn points from the flat plane to the cut-off
               height PS.CUT[k]. The cut's HIGHEST HEIGHT is the last of them, half a grid step under PS.CUT[k]:
               a column kept there is one where the picture from the side shows the shape running into the faded
               upper edge ("cut off here").

  'cut_columns'        how many columns the cut has
  'cut_kept_columns'   how many of them have something kept at any height of the cut
  'cut_on_columns'     how many of them are kept at the cut's highest height
  'cut_share_at_cut'   R8's NEW NUMBER: cut_on_columns / cut_kept_columns: of the cut's columns with something
                       kept, the share kept at the cut-off height. (It is the fact 'at_cut' of facts8.json taken on
                       the cut alone: 'at_cut' is the same share over every spot of the window.) 0.0 where nothing
                       is kept on the cut.
  'cut_share_of_all'   the same count over ALL the cut's columns (cut_on_columns / cut_columns): not used by any
                       rule; kept so that the other reading of "the share of the cut's columns" can be compared.
  'at_cut', 'goes_on'  copied from PQ.facts(k, option): the share of the shape's spots kept at the cut-off height,
                       and whether the shape goes on above the picture (its 'top' is None).
  'r8'                 True where R8 holds: cut_share_at_cut >= 0.25 and at_cut < 0.02 (the limits are in
                       'limits'). Slide 8 and slide 9 take this.

  'cut_top'            R7's NUMBER: the highest kept height on the cut, or None when the cut is kept at its highest
                       height somewhere (then the picture from the side is lettered `cut off here`). It is the
                       number pairshape letters the picture from the side with (`0.29 high`).
  'cut_label'          the words of that label as kept beside the finished picture (PQ.note(k, option, 'side')):
                       `0.29 high` or `cut off here`. This script stops if cut_top and the label disagree.
  'cut_bodies_top'     the highest 'top' of the bodies of facts8.json's 'bodies' (the cut's bodies are the stretches
                       of the flat fractal on the cut; cut_top also sees what is kept between and beside them).
  'r7'                 True where R7 holds: the shape goes on above the picture ('goes_on') and the cut does not
                       (cut_top is a number).

  For the six pairs only ('column' is None for the whole circle and the five picks: the number belongs to slide
  8's step 3, the upright line over the slides' starting spot, which only the pairs have there):

  'column'     R4's NUMBERS. Over the slides' starting spot B.F[k]['spot'] the heights from the flat plane (0) to
               the height of the picture's upper edge over that spot in base's view B.view3(k) are judged at 1200
               heights evenly apart by pairs.column, exactly as slide 8's step 3 draws its upright line (dark
               where kept, red where discarded). A STRETCH is an unbroken run of kept heights among the 1200.
      'edge'        the height of the picture's upper edge over the spot
      'point'       the slides' point's own height B.F[k]['height']
      'per_point'   how much height one finished point of the picture (one point of the 960 x 600 frame) is
      'stretches'   a list, from the plate up: for each stretch 'from' and 'to' (its lowest and highest kept height
                    among the 1200), 'heights' (how many of the 1200 it holds), 'points' (how thick the picture
                    draws it, in finished points: heights times the distance between two of the 1200, divided by
                    per_point; the lowest stretch from the plate, the last up to the edge), 'ends' (its two ends
                    found finer, by 40 halvings between the last kept and the first discarded height: 'ends'[0]
                    is 0.0 for a stretch that begins at the plate, 'ends'[1] is None for one that runs out of the
                    picture) and 'points_fine' (its thickness between these finer ends, in finished points; for one
                    that runs out of the picture: from its lower end to the picture's edge).
      'kept_up_to'  the upper end of the stretch that begins at the plate, found finer ('ends'[1] of the first
                    stretch): the height the sentence and the label say. None when no stretch begins at the plate
                    or when that stretch runs out of the picture (slide 8 then counts on above the picture itself).
      'thickest_above'   the thickest of the stretches above the one that begins at the plate, in finished points
                    (the greatest 'points_fine' among them). None where there is
                    no stretch above it, or where no stretch begins at the plate. Slide 8 takes THIS number and
                    asks itself whether it is under one point.
      'hair'        R4: True where there are two stretches or more, the lowest begins at the plate, and EVERY
                    stretch above the lowest is thinner than one finished point: its own thickness, between its two
                    finer ends ('points_fine' < 1.0). False where there are two or more and one of them is a point
                    thick or more. None where the kept heights are one unbroken stretch from the plate (R4 has
                    nothing to say).
                    The thickness is the stretch's own, not the drawn one, because the drawn one depends on where
                    the 1200 heights happen to fall: a stretch 0.99 points thick that holds four of them is drawn
                    1.10 points thick, one that holds three 0.82.
      'hair_as_drawn'   the same question asked of the drawn thickness ('points' < 1.0): not used by any rule;
                    kept so that the one case where the two differ can be seen (the Rabbit, the furthest and the
                    nearest point found again after each reset: 0.988 against 1.10 points).

Read only: base.py, more.py, pairs.py, picks.py, pickshape.py, pairshape.py, shapes8\\facts8.json and the kept
counts and notes in cache\\. Written: more_facts.json beside this file, nothing else.
"""
import os, sys, json, math, hashlib
sys.dont_write_bytecode = True
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SLIDE = os.path.dirname(HERE)
sys.path.insert(0, SLIDE)
import base as B
import picks as P
import pairs as Q
import pickshape as PS
import pairshape as PQ

OUT = os.path.join(HERE, 'more_facts.json')
FACTS8 = os.path.join(SLIDE, 'shapes8', 'facts8.json')
CUT_SHARE_LEAST = 0.25               # R8: the cut's share kept at the cut-off height is at least this ...
AT_CUT_UNDER = 0.02                  # ... and the shape's share kept there is under this
HAIR_UNDER = 1.0                     # R4: a stretch drawn thinner than this many finished points cannot be seen as a stretch
COLUMN_N = 1200                      # the heights of slide 8's upright line, from the plate to the picture's upper edge
HALVINGS = 40


def kept_runs(kp):
    """the unbroken stretches of kept heights in a column: [(index of the lowest, index of the highest)]"""
    ends = np.flatnonzero(np.diff(np.concatenate([[0], np.asarray(kp).astype(np.int8), [0]])))
    return [(int(a), int(b) - 1) for a, b in zip(ends[0::2], ends[1::2])]


def edge_height(k):
    """how high over the slides' spot the frame's upper edge is, in base's view of the steps 0 to 3"""
    v = B.view3(k); return v.at(B.F[k]['spot'])[1] / (v.u * v.cos)


def _end(pair, z0, c, kept_h, off_h):
    """the end of a kept stretch between a kept height and a discarded one, by halving"""
    lo, hi = float(kept_h), float(off_h)
    for _ in range(HALVINGS):
        mid = (lo + hi) / 2.0
        if Q.kept(pair, np.array([z0]), np.array([mid]), c)[0]: lo = mid
        else: hi = mid
    return lo


def column(k, pair):
    """R4's numbers for a pair: see the head of this file"""
    row = B.F[k]; z0, h0, c = complex(row['spot']), float(row['height']), complex(row['c']); v = B.view3(k); edge = edge_height(k)
    ch, ck = Q.column(pair, z0, c, edge, COLUMN_N); runs = kept_runs(ck); step = float(ch[1] - ch[0]); per = 1.0 / (v.pxu * v.cos); out = []
    for a, b in runs:
        lo_drawn = 0.0 if a == 0 else (ch[a - 1] + ch[a]) / 2.0; hi_drawn = edge if b == COLUMN_N - 1 else (ch[b] + ch[b + 1]) / 2.0
        e0 = 0.0 if a == 0 else _end(pair, z0, c, ch[a], ch[a - 1]); e1 = None if b == COLUMN_N - 1 else _end(pair, z0, c, ch[b], ch[b + 1])
        out.append({'from': round(float(ch[a]), 6), 'to': round(float(ch[b]), 6), 'heights': b - a + 1, 'points': round(float(hi_drawn - lo_drawn) / per, 4),
                    'ends': [round(e0, 6), None if e1 is None else round(e1, 6)], 'points_fine': round(((edge if e1 is None else e1) - e0) / per, 4)})
    at_plate = bool(runs) and runs[0][0] == 0
    def thin(which):
        if (len(runs) == 1 and at_plate) or not runs: return None
        return bool(at_plate and len(runs) >= 2 and all(s[which] < HAIR_UNDER for s in out[1:]))
    thickest = max([s['points_fine'] for s in out[1:]]) if at_plate and len(out) >= 2 else None
    return {'edge': round(float(edge), 6), 'point': h0, 'per_point': round(per, 8), 'heights': COLUMN_N, 'step': round(step, 8), 'stretches': out,
            'kept_up_to': out[0]['ends'][1] if at_plate else None, 'thickest_above': thickest, 'hair': thin('points_fine'), 'hair_as_drawn': thin('points')}


def cut(k, option):
    """R7's and R8's numbers for an option: see the head of this file"""
    K, best = PQ._cut_of(k, option); f = PQ.facts(k, option); n = int(K.shape[0]); some = K.any(axis=1); on = K[:, -1]
    kept_cols, on_cols = int(some.sum()), int(on.sum()); share = round(on_cols / float(kept_cols), 6) if kept_cols else 0.0
    nt = PQ.note(k, option, 'side')
    if nt is None: raise SystemExit('the picture from the side of %s, fractal %d is not kept: run python pairshape.py first' % (option, k))
    texts = [L['text'] for L in nt['labels'] if isinstance(L, dict)]; high = [t for t in texts if t.endswith(' high')]; off = [t for t in texts if t == PQ.TEXT_CUT_OFF]
    if on.any():
        cut_top = None
        if not off or high: raise SystemExit('%s, fractal %d: the cut is kept at its highest height, but the picture from the side is lettered %r' % (option, k, texts))
        label = off[0]
    else:
        cut_top = None if best is None else float(best[0])
        if cut_top is None: raise SystemExit('%s, fractal %d: nothing is kept on the cut' % (option, k))
        if off or high != [PQ.TEXT_HIGH % cut_top]: raise SystemExit('%s, fractal %d: the cut is %.4f high at most, but the picture from the side is lettered %r' % (option, k, cut_top, texts))
        label = high[0]
    goes_on = f['top'] is None; bodies = f.get('bodies') or []
    return {'cut_columns': n, 'cut_kept_columns': kept_cols, 'cut_on_columns': on_cols, 'cut_share_at_cut': share, 'cut_share_of_all': round(on_cols / float(n), 6),
            'at_cut': float(f['at_cut']), 'goes_on': bool(goes_on), 'r8': bool(share >= CUT_SHARE_LEAST and float(f['at_cut']) < AT_CUT_UNDER),
            'cut_top': None if cut_top is None else round(cut_top, 4), 'cut_label': label, 'cut_bodies_top': max([float(b['top']) for b in bodies]) if bodies else None,
            'r7': bool(goes_on and cut_top is not None)}


def facts8_by_key():
    """shapes8\\facts8.json read by the options' keys: {k as text: {key: facts}}; the file's sha1"""
    with open(FACTS8, 'rb') as fh: raw = fh.read()
    J = json.loads(raw.decode('utf-8')); keys = list(J['options'])
    return {k: {key: J['facts'][k][str(keys.index(key))] for key in keys} for k in J['facts']}, hashlib.sha1(raw).hexdigest()


def work():
    kept8, sha = facts8_by_key(); out = {}
    for k in B.K_ALL:
        out[str(k)] = {}
        for option in PQ.OPTIONS:
            d = cut(k, option); f8 = kept8[str(k)][option]
            if float(f8['at_cut']) != d['at_cut'] or (f8['top'] is None) != d['goes_on']:
                raise SystemExit('%s, fractal %d: shapes8\\facts8.json is not what pairshape.py gives now (run python pairshape.py)' % (option, k))
            d['column'] = column(k, option) if option in Q.PAIRS else None
            out[str(k)][option] = d
    return {'what': 'the numbers the rules R4, R7 and R8 need beyond shapes8/facts8.json; the head of more_facts.py says what each is and how it is counted',
            'made_from': {'facts8_sha1': sha, 'cut': {str(k): round(float(PQ.CUT[k]), 5) for k in B.K_ALL}},
            'limits': {'r8_cut_share_at_cut_at_least': CUT_SHARE_LEAST, 'r8_at_cut_under': AT_CUT_UNDER, 'r4_points_under': HAIR_UNDER, 'r4_heights': COLUMN_N},
            'options': list(PQ.OPTIONS), 'pairs': list(Q.PAIRS), 'picks': list(P.PICKS),
            'fractals': {str(k): B.F[k]['name'] for k in B.K_ALL}, 'facts': out}


def table(J, say=print):
    for k in J['facts']:
        say('==== %s (%s): the cut-off height %s' % (J['fractals'][k], k, J['made_from']['cut'][k]))
        say('  %-7s %9s %9s %9s  %-8s %-8s %-5s  %-8s %-13s %-8s %-5s' % ('option', 'cut kept', 'cut on', 'share', 'of all', 'at_cut', 'R8', 'cut_top', 'label', 'bodies', 'R7'))
        for key in J['options']:
            d = J['facts'][k][key]
            say('  %-7s %9d %9d %9.4f  %-8.4f %-8.6f %-5s  %-8s %-13s %-8s %-5s' % (key, d['cut_kept_columns'], d['cut_on_columns'], d['cut_share_at_cut'], d['cut_share_of_all'], d['at_cut'],
                'yes' if d['r8'] else '-', '-' if d['cut_top'] is None else '%.4f' % d['cut_top'], d['cut_label'], '-' if d['cut_bodies_top'] is None else '%.4f' % d['cut_bodies_top'],
                'yes' if d['r7'] else '-'))
        for key in J['pairs']:
            c = J['facts'][k][key]['column']
            say('  %-7s over the spot: the point %.2f high, the picture\'s edge %.4f, one finished point is %.5f of height; kept up to %s; %d stretch%s; hair-thin above the lowest (R4): %s' % (
                key, c['point'], c['edge'], c['per_point'], '-' if c['kept_up_to'] is None else '%.4f' % c['kept_up_to'], len(c['stretches']), '' if len(c['stretches']) == 1 else 'es',
                {None: 'one stretch, nothing to say', True: 'YES', False: 'no'}[c['hair']] + ('' if c['hair'] == c['hair_as_drawn'] else ' (by the drawn thickness: %s)' % ('yes' if c['hair_as_drawn'] else 'no'))))
            if len(c['stretches']) > 1:
                for s in c['stretches']:
                    say('            from %.4f to %.4f: %3d of the %d heights, drawn %.2f points thick; finer ends %s to %s, %s points' % (
                        s['from'], s['to'], s['heights'], c['heights'], s['points'], '%.5f' % s['ends'][0], '-' if s['ends'][1] is None else '%.5f' % s['ends'][1],
                        '%.3f' % s['points_fine']))


def main(argv):
    for a in argv:
        if a != '--print': raise SystemExit('unknown switch %s (known here: --print)' % a)
    J = work(); table(J)
    if '--print' not in argv:
        tmp = OUT + '.part'
        with open(tmp, 'w', encoding='utf-8') as fh: json.dump(J, fh, indent=1)
        os.replace(tmp, OUT); print('written: %s (%d bytes)' % (OUT, os.path.getsize(OUT)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
