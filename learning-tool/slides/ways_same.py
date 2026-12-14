# -*- coding: utf-8 -*-
"""ways_same.py : the shapes a slide keeps for the three ways of standing a bulb upright (wish.WAYS), held against
each other. Nothing a slide shows is made here.

    python ways_same.py                 every slide with the Way menu, every fractal
    python ways_same.py c2 c5           these slides only

On the Basilica and the Rabbit the two sides of a bulb lie straight across its spine, so ways 1 and 2 must give the
same shape there, or very nearly: that is the check that each is carried out right. Way 3 straightens the arms
(wish.py: WAY 3): there it has the same outline and side bulbs, and moves the places inside a bulb onto the arms'
straight lines, so flat sheets come out the same and swollen ones a little apart (the swelling goes with the
places). It is held against way 1 and reported, and need not agree. On Twisted the ways differ, and by how much is
the point of slide 2.

What is compared is what the page shows, not what wish.py would work out again: the solids of the frames the steps
end on, as they are kept in the slide's folder (fine_<k>_<n>.json for way 1, fine_<k>w<way>_<n>.json for the other
ways, the finest n both ways have; where a fractal keeps no finer solids in its other ways, the solids of those frames
in shapes_<k>.json and shapes_<k>w<way>.json). For each such frame every corner of every solid is one place of
space. A way is held against way 1 by the distance from each place to the nearest place of the other, both directions:

  most     the largest such distance in any frame, in units of space (the flat fractal is about 3 across) and as a
           share of the frame's own size
  mean     the mean distance, over all frames
  frames   the frames compared, and how many of them have places further apart than NEAR

It ends with exit code 1 if a fractal of SAME is further apart than NEAR in any frame of a way of AGREE.
"""
import os, sys, json, base64, zlib
import numpy as np
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cslide as C

SAME = (0, 1)                        # the fractals on which the ways of AGREE have to agree with way 1
AGREE = (2,)                         # (way 3 straightens the arms: see the head)
NEAR = 0.02                          # ... to within this, in units of space
NAMES = {0: 'Basilica', 1: 'Rabbit', 3: 'Twisted'}


def opened(path):
    """a kept block -> (its table, its bytes)"""
    with open(path, encoding='utf-8') as fh: J = json.load(fh)
    raw = zlib.decompress(base64.b64decode(J['block'])); n = int.from_bytes(raw[:4], 'little')
    return json.loads(raw[4:4 + n].decode('utf-8')), raw[4 + n:]


def corners(T, data, m):
    """the places of space of one solid of a table: every corner of each of its sides"""
    nv = m['nv']; out = []
    for s in m['sides']:
        a = np.frombuffer(data, np.uint8, 6 * nv, s['at']).reshape(6, nv).astype(np.int64)
        P = [np.cumsum(a[2 * j] + 256 * a[2 * j + 1]) % 65536 for j in range(3)]
        out.append(np.stack(P, axis=1) / float(T['scale']) - float(T['shift']))
    return np.concatenate(out) if out else np.zeros((0, 3))


def frames(path):
    """{frame: the places of all its solids}"""
    T, data = opened(path); got = {}
    for f, ids in T['at'].items():
        P = [corners(T, data, T['meshes'][i]) for i in ids]
        got[int(f)] = np.concatenate(P) if P else np.zeros((0, 3))
    return got


def frames_std(path):
    """the same from a slide's own shapes (shapes_<k>.json): the solids of the frames its steps end on, each the
    blend of its key solids that the page shows"""
    T, data = opened(path); got = {}; kept = {}

    def key(i):
        if i not in kept: kept[i] = corners(T, data, T['meshes'][i])
        return kept[i]

    for f in sorted({int(v) for v in T['steps'].values()}):
        P = [sum(w * key(i) for i, w in zip(it['k'], it['w'])) for it in (T['items'][j] for j in T['sets'][T['frames'][f][1]]) if it['t'] == 'm']
        got[f] = np.concatenate(P) if P else np.zeros((0, 3))
    return got


def held(A, B):
    """two frames' places -> (the largest distance to the nearest place of the other, the mean one)"""
    if not len(A) or not len(B): return (0.0, 0.0) if len(A) == len(B) else (float('inf'), float('inf'))
    a = cKDTree(B).query(A)[0]; b = cKDTree(A).query(B)[0]
    return max(a.max(), b.max()), (a.sum() + b.sum()) / (len(a) + len(b))


def slide(folder):
    S = C.words(os.path.join(HERE, folder)); bad = 0
    if not getattr(S, 'WAYS', None): print('%s has no Way menu' % folder); return 0
    ways = [w for w, word in S.WAYS if w != 1]
    for k, name, word in S.FRACTALS:
        if k not in S.WAY_FRACTALS: continue
        for way in ways:
            both = [n for n, w in C.way_fine(S, 1, k) if n in [m for m, v in C.way_fine(S, way, k)]]
            if both: one, two, read = 'fine_%d_%d.json' % (k, min(both)), 'fine_%d%s_%d.json' % (k, C.way_tag(way), min(both)), frames
            else: one, two, read = 'shapes_%d.json' % k, 'shapes_%d%s.json' % (k, C.way_tag(way)), frames_std
            one = os.path.join(HERE, folder, one); two = os.path.join(HERE, folder, two)
            if not (os.path.isfile(one) and os.path.isfile(two)): print('%s  %-8s way %d: not worked out yet' % (folder, NAMES.get(k, k), way)); continue
            A = read(one); B = read(two); most = 0.0; share = 0.0; total = 0.0; far = 0
            if sorted(A) != sorted(B): print('%s  %-8s way %d: OTHER FRAMES than way 1' % (folder, NAMES.get(k, k), way)); bad += 1; continue
            for f in sorted(A):
                d, mean = held(A[f], B[f]); size = float(np.ptp(A[f], axis=0).max()) if len(A[f]) else 1.0
                most = max(most, d); share = max(share, d / max(size, 1e-9)); total += mean; far += d > NEAR
            off = k in SAME and way in AGREE and far > 0; bad += off
            print('%s  %-8s way %d against way 1: most %.4f (%.2f%% of the frame), mean %.5f; %d frames, %d further apart than %.2f%s' % (
                folder, NAMES.get(k, k), way, most, 100 * share, total / max(len(A), 1), len(A), far, NEAR, '   <-- NOT THE SAME' if off else ''), flush=True)
    return bad


def main(argv):
    folders = argv or [d for d in sorted(os.listdir(HERE)) if os.path.isfile(os.path.join(HERE, d, 'slide_common.py')) and d.startswith('c')]
    bad = 0
    for d in folders:
        if not os.path.isfile(os.path.join(HERE, d, 'slide_common.py')): raise SystemExit('no slide in %s' % d)
        bad += slide(d)
    print('ways 1 and 2 agree on %s wherever they were compared' % ' and '.join(NAMES[k] for k in SAME) if not bad else 'NOT THE SAME in %d places' % bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
