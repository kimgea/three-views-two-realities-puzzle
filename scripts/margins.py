"""Filter moving cycles by whether their margins permit any change."""
from collections import Counter, defaultdict
from itertools import combinations, product
from short import polygons, orbit, contract


def flexible(p):
    xyz = [tuple(((v+a//2)//a+64)%128-64 for a in (1,128,16384)) for v in p]
    assert [x+128*y+16384*z for x,y,z in xyz] == list(p)
    xy = {(x,y) for x,y,z in xyz}
    xz = {(x,z) for x,y,z in xyz}
    yz = {(y,z) for x,y,z in xyz}
    candidates = {(x,y,z) for x,y in xy for z in {q[2] for q in xyz}
                  if (x,z) in xz and (y,z) in yz}
    # Any changed vertex needs an opposite change on all three of its lines.
    while len(candidates) >= 8:
        mixed = defaultdict(set)
        for point in candidates:
            for i in range(3):
                mixed[i,point[:i]+point[i+1:]].add(point in xyz)
        left = {point for point in candidates if all(
            len(mixed[i,point[:i]+point[i+1:]]) == 2 for i in range(3))}
        if left == candidates:
            return alternative(set(xyz), left)
        candidates = left
    return False


def alternative(original, variable):
    # Assign the remaining points line by line along z, then check x and y.
    groups = defaultdict(set)
    for p in variable:
        groups[p[:2]].add(p)
    choices = [list(combinations(g, len(g & original))) for g in groups.values()]
    def margins(points):
        return Counter((i,p[:i]+p[i+1:]) for p in points for i in (0,1))
    target = margins(original)
    for batch in product(*choices):
        q = (original-variable).union(*batch)
        if q == original or margins(q)!=target:
            continue
        if all(sum(sum(abs(a-b) for a,b in zip(v,w))==1 for w in q)==2 for v in q):
            return True
    return False


def audit(length):
    # One byte per step, independent of the packed coordinate origin.
    codes = {s*i: j*2+(i>0) for j,s in enumerate((1,128,16384)) for i in (-1,1)}
    def key(p):
        return bytes(codes[b-a] for a,b in zip(p,p[1:]))
    seen = set()
    counts = Counter()
    for p in polygons(length):
        if len(p)!=length or key(p) in seen:
            continue
        seen.update(map(key,orbit(p)))
        if not flexible(p):
            counts['forced'] += 1
        elif contract(p, 50000):
            counts['contracts'] += 1
        else:
            counts['unknown'] += 1
            if counts['unknown']<=3:
                print(p)
    print(length, counts, len(seen))
    if counts['unknown']:
        raise ValueError("unresolved shapes")


if __name__ == '__main__':
    audit(16)
    audit(18)
