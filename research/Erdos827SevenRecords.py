"""All seven-point five-triangle cores and the auxiliary six-point pair bound."""
import itertools as it
from collections import Counter
assert __debug__
comb = it.combinations
rows = [
    "012 013 024 356 456", "012 013 045 236 456", "012 013 045 246 356",
    "012 013 234 256 456", "012 034 056 135 246",
]
V = range(7)
def code(ts):
    return tuple(sorted(sum(1 << i for i in t) for t in ts))
bycode = {}
for label, row in enumerate(rows):
    ts = [set(map(int, word)) for word in row.split()]
    for p in it.permutations(V):
        key = code([{p[i] for i in t} for t in ts])
        assert bycode.setdefault(key, label) == label

cnt = Counter()
for c in comb([sum(1 << i for i in t) for t in comb(V, 3)], 5):
    if all((s[0]|s[1]|s[2]|s[3]) == 127 for s in comb(c, 4)):
        cnt[bycode[tuple(sorted(c))]] += 1
assert sum(cnt.values()) == len(bycode)
print("labelled cores:", [cnt[i] for i in range(len(rows))])
# A triangle meeting all its counted external partners on its own three
# points sees a multiset of two-element subsets of the six outside points.
for m in (5, 6):
    min_records = 100
    for E in it.combinations_with_replacement(list(comb(range(6), 2)), m):
        S = {frozenset().union(*x) for x in comb(E, 3)}
        if min(map(len, S)) >= 4:
            min_records = min(min_records, sum(len(x)==4 for x in S))
    print("partners:", m, "minimum additional records:", min_records)
    assert min_records >= m-4

for i,row in enumerate(rows):
    A = [set(map(int, w)) for w in row.split()]
    pairs = list(comb(range(5), 2))
    J = [p for p in pairs if len(A[p[0]] & A[p[1]]) == 2]
    marks = [A[a] | A[b] for a,b in J]
    Z = [(a,b) for a,b in pairs if len(A[a]&A[b])==1
         and not any(d <= (A[a]|A[b]) for d in marks)]
    active = {x for p in J for x in p}
    def loss(p, bound):
        return (90*sum(not p.isdisjoint(e) for e in J)
                +18*(sum(not p.isdisjoint(e) for e in Z)+bound)
                +6*len(p-active)-124)
    if i in (0,1,3):
        # First pair is in a 5-point triple. The other record may add
        # at most one external partner to each of the two.
        assert any(len(A[0]|A[1]|x)==5 for x in A[2:])
        best = loss({0,1}, 2)
    else:
        best = max(min(loss({a,b},8+(special in (a,b))) for a,b in pairs)
                   for special in range(5))
    assert best <= 140
    print(row, "cost <=", best)
