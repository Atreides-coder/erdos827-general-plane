"""Exact support checks for the 7+6 cut. Only Python standard library."""
from collections import Counter
from itertools import combinations as choose, product, combinations_with_replacement

if not __debug__:
    raise SystemExit("run without -O")


def triple_costs():
    # R absent. If seven singletons have at most six of one radius,
    # at least six pairs need an additional one-candidate face.
    for k in combinations_with_replacement(range(4), 7):
        ell = sum(k)
        u = sum(max(0, 2-i-j) for i, j in choose(k, 2))
        if k == (1,)*7:
            u = max(u, 6)
        assert u + 3*ell >= 24
        if u + 3*ell == 24:
            assert (u, ell) in [(6, 6), (0, 8)]
        # R present. Ignore anchors having a selected same-radius
        # two-candidate partner of R. There are at most three.
        for m in range(4):
            for remove in choose(range(7), m):
                if any(k[i] == 0 for i in remove):
                    continue
                keep = [a for i, a in enumerate(k) if i not in remove]
                q = sum(max(0, 2-i-j) for i, j in choose(keep, 2))
                assert q + 3*ell >= 21
    print("candidate triple costs: 24, 21")


def eight():
    old = range(6)
    pairs = list(choose(old, 2))
    triples = list(choose(old, 3))
    def count(F, W):
        return sum(set(t) <= set(W) for t in F)
    reps = {}
    for H in choose(triples, 4):
        if all(count(H, w) == 2 for w in choose(old, 5)):
            m = max(sum(set(e) <= set(t) for t in H) for e in pairs)
            reps.setdefault(m, H)
    assert set(reps) == {1, 2}
    for m, H in sorted(reps.items()):
        def goods(k):
            for F in choose(pairs, k):
                if all(count(H, w)+count(F, w) >= 2 for w in choose(old, 4)):
                    yield [count(F, t) for t in triples]
        four, five = list(goods(4)), list(goods(5))
        for left, right, both in [(four, four, 1), (four, five, 0)]:
            passed = 0
            for A, B in product(left, right):
                for joint in (old if both else [None]):
                    if all((t in H)+i+j+(joint in t) >= 2
                           for i, j, t in zip(A, B, triples)):
                        passed += 1
            assert passed == 0
            print("old type, choices for u and v, joint, passed:",
                  m, len(left), len(right), both, passed)


def pair_minimum(n):
    graph = [0]*n
    pairs = list(choose(range(n), 2))
    def dfs(i, size):
        if i == len(pairs):
            twice = 0
            for a, b in pairs:
                common = graph[a] & graph[b]
                twice += (common & (common-1)) != 0
            return len(pairs)-size+twice
        a, b = pairs[i]
        answer = dfs(i+1, size)
        if not graph[a] & graph[b]:
            graph[a] |= 1 << b
            graph[b] |= 1 << a
            answer = min(answer, dfs(i+1, size+1))
            graph[a] ^= 1 << b
            graph[b] ^= 1 << a
        return answer
    return dfs(0, 0)


def partitions(s, left=6, lo=0):
    if left == 0:
        if s == 0:
            yield ()
        return
    for v in range(lo, min(s//left, 21)+1):
        for rest in partitions(s-v, left-1, v):
            yield (v,)+rest


def joint():
    f = [pair_minimum(n) for n in range(8)]
    print("zero graph minima:", f)
    assert f == [0, 0, 0, 1, 3, 5, 9, 13]
    need = [min(d for d in range(8) if f[7-d] <= i) for i in range(43)]
    tested = triples = survivors = 0
    for x in range(48):
        yz = [(y, z) for y in range(52-x) for z in range(4, 21)
              if x+y+z <= 51 and 10*x+24*y+21*z >= 840
              and x+6*y+21*z >= 294]
        if not yz:
            continue
        triples += len(yz)
        for a in partitions(x):
            y0 = sum(need[b+c] for b, c in choose(a, 2))
            tested += len(yz)
            survivors += sum(y >= y0 for y, z in yz)
    print("support triples, partitions with triples, survivors:",
          triples, tested, survivors)
    assert tested and not survivors

def control():
    V = range(13)
    C = {1, 3, 5, 7, 9, 11}
    def label(t):
        return sum(t) % 10
    def partners(w):
        return [(t, u) for t, u in choose(choose(w, 3), 2)
                if label(t) == label(u)]
    for i, j in choose(V, 2):
        assert max(Counter(label((i, j, k)) for k in V
                           if k not in (i, j)).values()) <= 2
    for w in choose(V, 4):
        assert max(Counter(label(t) for t in choose(w, 3)).values()) <= 2
    total = missed = 0
    chosen, records = set(), set()
    for w in choose(V, 5):
        total += 1
        p = partners(w)
        if not p:
            missed += 1
            continue
        if len(C.intersection(w)) < 3:
            continue
        u, t = p[0]
        chosen.update((u, t))
        for a, b in [(u,t),(t,u)]:
            for i in (C.intersection(a) - set(b)):
                records.add((i, b))
    assert total == 1287 and not missed
    assert len(records) >= 63 and len(chosen) >= 45
    print("abstract mod 10 only, windows, missed, first-pair records, faces:",
          total, missed, len(records), len(chosen))
    # For each parity, use just the ten distinct labels, unique witnesses only.
    for parity in [1, 0]:
        I = [a for a in range(10) if a % 2 == parity]
        A = [a for a in range(10) if a % 2 != parity]
        sizes = Counter()
        for r in A:
            nodes = {tuple(sorted((i, j, (r-i-j) % 10))) for i, j in choose(I, 2)}
            assert len(nodes) == 10
            links = []
            for w in choose(range(10), 5):
                pairs = partners(w)
                if len(pairs) == 1 and label(pairs[0][0]) == r:
                    u, v = pairs[0]
                    assert u in nodes and v in nodes
                    assert len(set(u) & set(v)) == 1
                    links.append((u, v))
                    sizes[len(set(I).intersection(w))] += 1
            assert len(links) == 9
            seen = {min(nodes)}
            for _ in range(9):
                for u, v in links:
                    if u in seen or v in seen:
                        seen.update((u, v))
            assert seen == nodes
        assert sizes == {3:20, 4:25}
        print("parity, unique five-point comparisons by support:", parity, sorted(sizes.items()))


if __name__ == "__main__":
    triple_costs()
    eight()
    joint()
    control()
