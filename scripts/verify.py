"""Independent certificate check for docs/rings.json. No generator imports."""
import json
from collections import Counter
from itertools import combinations, pairwise
from math import dist
from pathlib import Path


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def expand(corners):
    vertices = []
    for a, b in pairwise(corners + corners[:1]):
        require(len(a) == 3 and all(type(v) is int for v in a), "integer triple")
        axes = [i for i in range(3) if a[i] != b[i]]
        require(len(axes) == 1, "nonzero axial segment")
        i = axes[0]
        p = a.copy()
        while p != b:
            vertices.append(tuple(p))
            p[i] += 1 if p[i] < b[i] else -1
    return vertices


def validate(loop, fixed):
    vertices = loop + fixed
    require(len(set(vertices)) == len(vertices), "repeat or overlap")
    neighbors = {frozenset(edge) for ring in (loop, fixed)
                 for edge in pairwise(ring + ring[:1])}
    actual = {frozenset((a,b)) for a,b in combinations(vertices, 2) if dist(a,b) == 1}
    require(neighbors == actual, "unintended contact or broken edge")


def counts(vertices):
    return [Counter(p[:i]+p[i+1:] for p in vertices) for i in range(3)]


def compare(a, b):
    return [sum(x[k] != y[k] for k in x.keys() | y.keys())
            for x, y in zip(counts(a), counts(b))]


def check_disk(loop):
    # Each off-base excursion bounds a rectangular flap with its base chord.
    require(loop[0][2] == 0, "start on base")
    footprints = set()
    base = []
    path = loop + loop[:1]
    indices = [i for i, p in enumerate(path) if p[2] == 0]
    for i, j in pairwise(indices):
        a, b = path[i][:2], path[j][:2]
        if j == i+1:
            base.append(a)
            continue
        height = max((p[2] for p in path[i:j+1]), key=abs)
        require(a[1] == b[1] and a[0] != b[0], "flap direction")
        step = 1 if b[0] > a[0] else -1
        chord = [(x,a[1]) for x in range(a[0], b[0]+step, step)]
        require(footprints.isdisjoint(chord), "touching flaps")
        footprints.update(chord)
        up = list(range(0, height, 1 if height > 0 else -1))
        expected = [(*a,z) for z in up] + [(*p,height) for p in chord]
        expected += [(*b,z) for z in reversed(up)]
        require(path[i:j+1] == expected, "flap shape")
        base.extend(chord[:-1])
    rim = {(x,y) for x in range(10) for y in range(5) if x in (0,9) or y in (0,4)}
    require(len(base) == len(rim) and set(base) == rim, "base rectangle")


data = json.loads(Path("docs/rings.json").read_text())
fixed, linked, split = (expand(data[k]) for k in ("fixed","linked","split"))
square = {(x,y,2) for x in range(-2,3) for y in range(-2,3) if max(abs(x),abs(y)) == 2}
require(set(fixed) == square, "fixed square")
for ring in (linked, split):
    validate(ring, fixed)
    check_disk(ring)
require(split == [(x,y,-z) for x,y,z in linked], "reflection")
require((len(fixed),len(linked)) == (16,58), "lengths")
diff = compare(linked+fixed, split+fixed)
require(diff == [0]*3, "line counts")
print("fixed 16, moving 58; differing lines", diff)
print("nonempty lines and maximum counts", [(len(c), max(c.values())) for c in counts(linked+fixed)])

# Slide fixed down by 1/2 to avoid vertex hits. Then use twice the disk height.
require(not any(max(abs(x),abs(y)) == 2 and z == 1 for x,y,z in linked), "slide")
hits = []
for (x,y,z), (_,_,t) in pairwise(linked+linked[:1]):
    if min(z,t)*2 < 3 < max(z,t)*2 and max(abs(x),abs(y)) < 2:
        hits.append((x,y,t-z))
require(hits == [(0,0,1)], "signed intersections")
# Entire swept disk of a translation towards negative y.
require(not any(abs(x) <= 2 and y <= 2 and z == 2 for x,y,z in split), "escape")
print("disk hits (x,y,sign)", hits, "split escape clear")
altered = [(x+1,y,z) for x,y,z in split]
validate(altered, fixed)
bad = compare(linked+fixed, altered+fixed)
require(bad[0] == 0 and min(bad[1:]) > 0, "negative control missed")
print("shifted moving loop, differing lines", bad)
