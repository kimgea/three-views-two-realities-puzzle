"""Small witness search. Run from the repository root."""
import json
from itertools import product
from pathlib import Path


def moving(w, d, h, sign):
    path = []
    for y, s in [(0, sign), (d, -sign)]:
        side = []
        for x, z in [(0, s*h), (w+1, -s*h)]:
            side.extend([(x, y, 0), (x, y, z), (x+w, y, z), (x+w, y, 0)])
        path.extend(side if y == 0 else reversed(side))
    return path


def points(path):
    for a, b in zip(path, path[1:] + path[:1]):
        n = sum(abs(i-j) for i, j in zip(a, b))
        for t in range(n):
            yield tuple(i + (j-i)*t//n for i, j in zip(a, b))


def clear(path, fixed):
    return all(sum(abs(i-j) for i, j in zip(a, b)) > 1
               for a in points(path) for b in points(fixed))


fixed = [(-2,-2,2), (2,-2,2), (2,2,2), (-2,2,2)]
hits = []
for w, d, h in product(range(2, 6), range(2, 6), range(3, 6)):
    a, b = (moving(w, d, h, s) for s in (1, -1))
    if all(clear(p, fixed) for p in (a, b)):
        hits.append((2*(2*w+1+d)+8*h+16, w, d, h, a, b))
length, w, d, h, a, b = min(hits)
print(len(hits), "clear candidates; best (length, w, d, h)", (length, w, d, h))
Path("docs/rings.json").write_text(json.dumps(dict(fixed=fixed, linked=a, split=b), indent=1)+"\n")
