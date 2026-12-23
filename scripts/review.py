"""Second check using closed segments, dense sums and exact mixed crossings."""
import json
from itertools import pairwise, product
from pathlib import Path


def check(condition):
    if not condition:
        raise ValueError("review check failed")


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def det(a, b, c):
    return sum(a[i]*(b[j]*c[k]-b[k]*c[j]) for i,j,k in
               ((0,1,2), (1,2,0), (2,0,1)))


def box(a, b):
    return [(min(i,j), max(i,j)) for i,j in zip(a,b)]


def raster(edges):
    points = set()
    for a,b in edges:
        check(sum(i != j for i,j in zip(a,b)) == 1)
        points.update(product(*(range(l,h+1) for l,h in box(a,b))))
    check(len(points) == sum(sum(map(abs, sub(a,b))) for a,b in edges))
    for p in points:
        check(sum(sum(abs(d) for d in sub(p,q)) == 1 for q in points) == 2)
    return points


def crossing_sum(fixed, moving, view=(1,3,101)):
    # Solve a + s*u - (b + t*v) = depth*view by Cramer's rule.
    total = 0
    for (a,aa),(b,bb) in product(fixed,moving):
        u,v,r = sub(aa,a), sub(bb,b), sub(b,a)
        d = det(u,v,view)
        if not d:
            check(det(u,r,view) != 0)  # parallel and on distinct projected lines
            continue
        s,t = det(r,v,view), det(r,u,view)
        if all(min(0,d) <= n <= max(0,d) for n in (s,t)):
            check(s not in (0,d) and t not in (0,d))
            sign = -det(u,v,r)  # depth times oriented projected area
            check(sign != 0)
            total += 1 if sign > 0 else -1
    return total


data = json.loads(Path("docs/rings.json").read_text())
for k in range(2, 13):
    def edges(name):
        corners = [(x,y, k if name == 'fixed' else z//4*(k+2))
                   for x,y,z in data[name]]
        if k == 2:
            check(corners == list(map(tuple, data[name])))
        return list(pairwise(corners+corners[:1]))

    f,a,b = map(edges, ('fixed','linked','split'))
    fp,ap,bp = map(raster, (f,a,b))
    check(len(fp)+len(ap) == 8*k+58 and len(ap) == len(bp))
    check(all(sum(map(abs, sub(p,q))) > 1 for p,q in product(fp, ap|bp)))
    # Every line of the bounding grid, including empty ones.
    bounds = [range(min(c), max(c)+1) for c in zip(*(fp|ap|bp))]
    for axis in range(3):
        for other in product(*(bounds[:axis]+bounds[axis+1:])):
            line = {other[:axis]+(i,)+other[axis:] for i in bounds[axis]}
            check(len(line & (fp|ap)) == len(line & (fp|bp)))
    sums = crossing_sum(f,a), crossing_sum(f,b)
    check(sums == (2,0) and crossing_sum(f, [(q,p) for p,q in reversed(a)]) == -2)
    # Closed box enclosing the fixed square, doubled coordinates for half steps.
    enclosure = [(-5,5), (-5,5), (2*k-1,2*k+1)]
    check(all(l < 2*i < h for p in fp for i,(l,h) in zip(p,enclosure)))
    for p,q in b:
        check(any(2*y < l or 2*x > h for (x,y),(l,h) in zip(box(p,q),enclosure)))
    print(k, len(fp)+len(ap), 'edges, mixed sums', sums, 'split box clear')


def compact():
    data = json.loads(Path('docs/compact.json').read_text())
    f,a,b = [list(pairwise(p+p[:1])) for p in
             (data[key] for key in ('fixed','linked','split'))]
    fp,ap,bp = map(raster,(f,a,b))
    check((len(fp),len(ap),len(bp)) == (16,40,40))
    check(all(sum(map(abs,sub(v,w))) > 1 for v,w in product(fp,ap|bp)))
    check(bp == {(x,y,-z) for x,y,z in ap})
    # Recover the boundaries of the base plus the four flaps by edge parity.
    def boundary(rectangles):
        rim = set()
        for corners in rectangles:
            for v,w in pairwise(corners+corners[:1]):
                points = list(product(*(range(l,h+1) for l,h in box(v,w))))
                rim.symmetric_difference_update(pairwise(points))
        return rim
    rectangles = [[(0,0,0),(8,0,0),(8,4,0),(0,4,0)]]
    for x,y,h in [(0,0,2),(4,0,-2),(0,4,-2),(4,4,2)]:
        rectangles.append([(x,y,0),(x+4,y,0),(x+4,y,h),(x,y,h)])
    check(boundary(rectangles)=={(v,w) for v,w in product(ap,ap)
                               if v<w and sum(map(abs,sub(v,w)))==1})
    check(fp == {(2,y,z) for y,z in product(range(-2,3),range(5))
                 if max(abs(y),abs(z-2))==2})
    def diff(other):
        bounds = [range(min(c),max(c)+1) for c in zip(*(fp|ap|other))]
        result = []
        for i in range(3):
            wrong = 0
            for t in product(*(bounds[:i]+bounds[i+1:])):
                line = {t[:i]+(j,)+t[i:] for j in bounds[i]}
                wrong += len(line & (fp|ap)) != len(line & (fp|other))
            result.append(wrong)
        return result
    check(diff(bp)==[0,0,0])
    bad = diff({(x+1,y,z) for x,y,z in bp})
    check(bad[0]==0 and min(bad[1:])>0)
    sums = tuple(crossing_sum(f,g,(11,17,101)) for g in (a,b))
    check(sums==(2,0))
    enclosure = [(3,5),(-5,5),(-1,9)]
    check(all(l<2*i<h for p in fp for i,(l,h) in zip(p,enclosure)))
    for p,q in b:
        check(any(2*y<l or 2*x>h for (x,y),(l,h) in zip(box(p,q),enclosure)))
    print('compact: 56 edges, mismatches',diff(bp),'shifted',bad,'mixed sums',sums,'split box clear')


compact()
