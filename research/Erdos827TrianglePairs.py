import Erdos827TriangleNodes as n
from itertools import permutations, combinations_with_replacement
from collections import Counter

m = n.m


def orientation(f, p):
    return m.l.transform(f, p)


P = list(permutations(range(3)))


def prod(a, b):
    return tuple(a[i] for i in b)


def inv(a):
    return tuple(a.index(i) for i in range(3))


def glued(name, S):
    N, T = m.nameid(name)
    L = list(T) + sorted(set(range(5)) - set(T))
    t = m.P[N][0]
    D = dict(zip(L, S))
    return {
        tuple(sorted(set(range(7)) - set(S) | {D[k]})): m.l.pair(D[i], D[j])
        for k, (i, j) in enumerate(t)
    }


def count():
    names = sorted(set(n.F) - {"2034", "7014", "8024"})
    F = {a: m.l.parse(n.F[a]) for a in names}
    G = {
        a: [p for p in P if orientation(F[a], p) == orientation(F[a], P[0])]
        for a in names
    }
    assert {a for a in names if len(G[a]) > 1} == {"2012"} and len(G["2012"]) == 2
    total = Counter()
    for a, b in combinations_with_replacement(names, 2):
        for p in P:
            orbit = {
                prod(i, prod(x, j))
                for x in ([p, inv(p)] if a == b else [p])
                for i in G[a]
                for j in G[b]
            }
            if p != min(orbit):
                continue
            total["all"] += 1
            if a == b and p == P[0]:
                total["same"] += 1
                continue
            A = glued(a, (0, 1, 2, 3, 4))
            B = glued(b, p + (5, 6))
            assert len(A | B) == 10
            if not m.s.possible(A | B, 7):
                total["over"] += 1
                continue
            total["remaining"] += 1
    assert total == dict(all=13002, over=7419, remaining=5517, same=66)
    print(total)


if __name__ == "__main__":
    count()
