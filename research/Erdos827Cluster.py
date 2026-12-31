"""Check the three marked-block orientations in an equality five-set."""
from itertools import combinations, permutations, product
from collections import Counter

V = frozenset(range(5))
A = frozenset((0, 1))
B = V - A
F = tuple(V - {i} for i in sorted(B))
triples = set(map(frozenset, combinations(V, 3)))
inner = {A | {x} for x in B}
outer = triples - inner - {B}
G = tuple(p + q for p in permutations(A) for q in permutations(B))

def sig(s):
    return ''.join(map(str, sorted(s)))

def orbit(E):
    for g in G:
        z = sorted((g[k], sig(g[i] for i in e)) for k, e in enumerate(E, 2))
        yield tuple(e for _, e in z)

def matched(E):
    for D, e in zip(F, E):
        e = frozenset(e)
        yield from (e | {i} for i in D - e)

out = Counter()
for E in product(*(combinations(D, 2) for D in F)):
    M = set(matched(E))
    if len(M) != 6 or not inner <= M:
        continue
    assert len(outer - M) == 3
    out[min(orbit(E))] += 1
assert out == {('01','02','23'):12, ('03','04','02'):4, ('03','04','12'):12}

for k, n in sorted(out.items()):
    E = tuple(tuple(map(int, e)) for e in k)
    assert len(set(orbit(E))) == n
    U = sorted(map(sig, outer - set(matched(E))))
    assert '134' in U
    print(*k, n, *U)
