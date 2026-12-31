from itertools import combinations
import sys
roots = [list(map(int, row.split()))[3:] for row in open(sys.argv[1]) if row.startswith(('6 2 ', '6 3 '))]
assert len(roots) == 62927
tested = regular = total_pairs = hits = 0
for line in open(sys.argv[2]):
    tag, index, *rest = line.split()
    assert tag == "answer" and len(rest) == 12
    labels = roots[int(index)-1] + list(map(int,rest))
    curves = []
    for i,(a,b) in enumerate(zip(labels[::2],labels[1::2])):
        a |= (i<6) << 12
        b |= (b.bit_count()==1) << 12
        assert a.bit_count()==6 and b.bit_count()==2 and a&b==b
        curves.append((a,b))
    tested += 1
    if any(sum(a>>i & 1 for a,b in curves)%3 for i in range(13)):
        continue
    regular += 1
    # A side is two degree-three triples xab,xcd.
    triples = [(a,b | (1<<i)) for a,b in curves for i in range(13) if (a^b)>>i & 1]
    assert len(triples)==48
    sides = [(a,b,t,u) for (a,t),(b,u) in combinations(triples,2)
             if (t&u).bit_count()==1 and a&u==b&t==(t&u)]
    total_pairs += len(sides)
    for (a,b,t,u),(c,d,v,w) in combinations(sides,2):
        if (t|u)&(v|w): continue
        if (a|b)&(v&w) or (c|d)&(t&u): continue
        # Two observers of the common-edge pair must be outside the union.
        if (a|b|c|d).bit_count()<=11: hits += 1
print("A=12 completions", tested, "degree-compatible", regular, "sides", total_pairs, "two sides", hits)
assert (tested,regular,total_pairs,hits)==(12,4,480,0)
