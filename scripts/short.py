"""Enumerate short induced polygons and seek contractions inside their one-step neighborhoods."""
from collections import Counter, deque
from functools import lru_cache
from itertools import pairwise

# Radix 128 keeps the three coordinates separate for every operation below.
axes = (1,128,16384)
steps = tuple(i*s for i in axes for s in (1,-1))


@lru_cache(None)
def norm(v):
    x = (v+64)%128-64
    v = (v-x)//128
    y = (v+64)%128-64
    return abs(x)+abs(y)+abs((v-y)//128)


def polygons(limit):
    def walk(path, used):
        u = path[-1]
        for s in steps:
            # Order axes and choose signs by first use.
            if abs(s) not in axes[:used+1] or (used<3 and s == -axes[used]):
                continue
            v = u+s
            if v in path or len(path)+norm(v)>limit:
                continue
            if any(norm(v-q)==1 for q in path[1:-1]):
                continue
            if norm(v)==1:
                yield path+(v,)
            else:
                yield from walk(path+(v,), max(used,axes.index(abs(s))+1))
    yield from walk((0,1,129),2)


def orbit(p):
    for q in (p, p[::-1]):
        for i in range(len(q)):
            r = q[i:]+q[:i]
            if r[1]-r[0] == r[2]-r[1]:
                continue
            mapping = {}
            out = [0]
            for a,b in zip(r,r[1:]):
                if b-a not in mapping:
                    step = axes[len(mapping)//2]
                    mapping[b-a], mapping[a-b] = step, -step
                out.append(out[-1]+mapping[b-a])
            yield tuple(out)


def replay(p, q, parent):
    # Recheck the successful path using triples, not packed arithmetic.
    def decode(v):
        t = tuple(((v+a//2)//a+64)%128-64 for a in axes)
        if sum(a*b for a,b in zip(t,axes)) != v:
            raise ValueError("bad coordinate")
        return t
    def neighbors(v):
        return {v[:i]+(v[i]+s,)+v[i+1:] for i in range(3) for s in (-1,1)}
    safe = set(map(decode,p))
    safe |= set().union(*map(neighbors,safe))
    while True:
        extra = {v for v in set().union(*map(neighbors,safe))-safe
                 if len(neighbors(v)-safe)<2}
        if not extra:
            break
        safe.update(extra)
    previous = None
    while q is not None:
        t = tuple(map(decode,q))
        if len(set(t)) != len(t) or not set(t)<=safe:
            raise ValueError("unsafe path")
        edges = {frozenset((a,b)) for a,b in pairwise(t+t[:1]) if b in neighbors(a)}
        if len(edges) != len(t):
            raise ValueError("broken path")
        face = edges if previous is None else edges ^ previous
        corners = set().union(*face)
        if (len(face)!=4 or len(corners)!=4 or
                sorted(max(c)-min(c) for c in zip(*corners)) != [0,1,1]):
            raise ValueError("not a square move")
        previous = edges
        q = parent[q]


def contract(p, cap=30000):
    safe = {v+s for v in p for s in steps+(0,)}
    # The second cycle needs two available neighbors at every vertex.
    for v in sorted({w+s for w in safe for s in steps} - safe):
        if sum(v+s not in safe for s in steps) < 2:
            safe.add(v)
    seen = {p: None}
    queue = deque([p])
    while queue and len(seen)<cap:
        q = queue.popleft()
        if len(q)==4:
            replay(p, q, seen)
            return len(seen)
        for i in range(len(q)):
            a,b,c,d = q[i-3],q[i-2],q[i-1],q[i]
            r = q[i:]+q[:i]
            if norm(d-a)==1:
                nxt = r[:-2]
            else:
                v = a+c-b
                if v in q or v not in safe or norm(a-c)!=2 or a-b==b-c:
                    continue
                nxt = r[:-2]+(v,c)
            start = nxt.index(min(nxt))
            nxt = nxt[start:]+nxt[:start]
            if nxt not in seen:
                seen[nxt] = q
                (queue.appendleft if len(nxt)<len(q) else queue.append)(nxt)
    return 0


if __name__=='__main__':
    counts = Counter()
    worst = 0
    seen = set()
    for p in polygons(14):
        if p in seen:
            continue
        seen.update(orbit(p))
        cost = contract(p)
        if not cost and counts[len(p),False]<2:
            print('unresolved',p)
        counts[len(p),bool(cost)] += 1
        worst=max(worst,cost)
    print(counts,worst,len(seen))
    if any(not ok for length,ok in counts):
        raise ValueError("unresolved shapes")
