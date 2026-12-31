"""Check the relabeling orbits in Erdos827-四维反例的唯一五点见证.md."""

from itertools import combinations, permutations

from Erdos827MixedFive import cases

if not __debug__:
    raise SystemExit("Enable assertions")
S = range(5)


def canon(a, b):
    return tuple(sorted([tuple(sorted(a)), tuple(sorted(b))]))


def act(p, W):
    return canon(*[[p[i] for i in t] for t in W])


full = {
    canon(a, b) for a, b in combinations(combinations(S, 3), 2) if len(set(a + b)) == 5
}
M = canon((0, 1, 2), (0, 1, 3))
g = [p for p in permutations(S) if act(p, M) == M]
assert {min(act(p, W) for p in g) for W in full} == set(cases) | {
    canon((0, 1, 2), (0, 3, 4))
}
allpairs = {
    tuple(sorted([a, b])) for a, b in combinations(full, 2) if not set(a) & set(b)
}
templates = [
    (canon((0, 1, 2), (0, 3, 4)), canon((0, 1, 3), v)) for v in ((0, 2, 4), (1, 2, 4))
]
orbits = [
    {tuple(sorted([act(p, a), act(p, b)])) for p in permutations(S)}
    for a, b in templates
]
assert allpairs == orbits[0] | orbits[1] and not orbits[0] & orbits[1]
print(
    "double counts",
    len(allpairs),
    [len(v) for v in orbits],
    "mixed",
    len(full),
    [len({act(p, W) for p in g}) for W in cases + [canon((0, 1, 2), (0, 3, 4))]],
)
