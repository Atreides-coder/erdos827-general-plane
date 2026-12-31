"""Check compatibility and the exceptional matching in the third template.
Uses the explicit representative, not a new covering classification.
Run with python3 Erdos827DeletionGluing.py and keep assertions enabled.
"""

if not __debug__:
    raise RuntimeError("Verification needs assertions")

from collections import Counter
from itertools import combinations, product
from Erdos827CoverRepresentatives import examples

B = list(examples(12))[-1]
V = set(range(12))


def iso(a, b):
    def marks(S):
        return {f for f in B if set(f) <= S}

    X, Y = marks(a), marks(b)
    if len(X) != len(Y):
        return

    def features(S, L):
        A = Counter(t for f in L for t in combinations(f, 2))
        return {i: tuple(sorted(A[tuple(sorted([i, j]))] for j in S - {i})) for i in S}

    x, y = features(a, X), features(b, Y)
    dom = {i: [j for j in b if y[j] == x[i]] for i in a}
    order = sorted(a, key=lambda i: len(dom[i]))
    d = {}

    def step():
        if len(d) == len(order):
            yield dict(d)
            return
        i = order[len(d)]
        for j in dom[i]:
            if j in d.values():
                continue
            if not all(
                (tuple(sorted([i, *t])) in X)
                == (tuple(sorted([j, *(d[h] for h in t)])) in Y)
                for t in combinations(d, 3)
            ):
                continue
            d[i] = j
            yield from step()
            del d[i]

    yield from step()


def link(i, S):
    return frozenset(
        tuple(t for t in f if t != i) for f in B if i in f and set(f) <= (S | {i})
    )


z = 11


def extension(j):
    S = V - {j, z}
    return {
        frozenset(tuple(sorted(p[t] for t in f)) for f in link(i, V - {i, z}))
        for i in V - {z}
        for p in iso(V - {i, z}, S)
    }


def cut(l, i):
    return frozenset(t for t in l if i not in t)


def private_counts():
    # Imported classification is used only for exhaustiveness of these types.
    for n in (11, 12, 13):
        for blocks in examples(n):
            hits = Counter({b: 0 for b in blocks})
            for w in combinations(range(n), 5):
                inside = [f for f in combinations(w, 4) if f in blocks]
                assert inside
                if len(inside) == 1:
                    hits[inside[0]] += 1
            if n == 11:
                if blocks == list(examples(11))[-1]:
                    assert min(hits.values()) >= 4
                else:
                    assert any(
                        all(hits[f] >= 5 for f in combinations(X, 4))
                        for X in combinations(range(n), 6)
                    )
            elif n == 12 and blocks == B:
                assert min(hits.values()) >= 5
            elif n == 13:
                assert min(hits.values()) >= 5 and any(
                    all(f in blocks for f in combinations(X, 4))
                    for X in combinations(range(n), 7)
                )


def check():
    for j in V:
        assert next(iso(V - {j}, V - {z}))
    options = {j: extension(j) for j in V - {z}}
    print([len(options[j]) for j in range(z)])
    a = Counter()
    for i, j in combinations(range(11), 2):
        fit = [(u, v) for u in options[i] for v in options[j] if cut(u, j) == cut(v, i)]
        a[len(fit)] += 1
        assert fit == [(link(z, V - {i, z}), link(z, V - {j, z}))], (i, j, len(fit))
    print(a)


def special_pairs():
    assert len(B) == 126
    assert {f for f in B if z not in f} == list(examples(11))[-1]
    assert all(any(t in B for t in combinations(w, 4)) for w in combinations(V, 5))
    assert all(sum(i in f for f in B) == 42 for i in V)
    M = {e for e in combinations(range(12), 2) if sum(set(e) <= set(f) for f in B) == 8}
    assert len(M) == 6 and len(set().union(*M)) == 12

    def count(f):
        return sum(e in M for e in combinations(f, 2))

    F = [f for f in combinations(range(12), 4) if f not in B and not count(f)]
    sizes = Counter(
        sum(set(t) <= set(f) for f in F) for t in combinations(range(12), 3)
    )
    assert len(F) == 156 and sizes == {0: 60, 3: 88, 5: 72}
    print(
        "Special pairs",
        sorted(M),
        "unmarked avoiding them",
        len(F),
        "triple capacities",
        sizes,
    )


def price(t, extra):
    # r counts how many special pairs are inside a group, k how many
    # special pairs hit all groups. At most one group equals two fixed pairs.
    for k in range(5):
        for r0 in range(t + 1):
            for r2 in range(t - r0 + 1):
                r1 = t - r0 - r2
                if k >= 2 and r2 > (1 if k == 2 else 0):
                    continue
                if k == 4 and r1:
                    continue
                H = r1 + 2 * r2
                # 6*50, extra mark hits at most four deletions, L other blocks.
                L = 61 - t - extra
                y = 516 - 2 * k - 300 - 4 * extra - 3 * L - 2 * t - H
                if y > L:
                    continue
                assert 5 * (L - max(0, y)) + r0 < 156 - extra, (k, t, r0, r2, y)
    print("Template excluded for t, extra", t, extra)


def calc(rows, orig):
    # Known surviving groups bound the number of hitting partners.

    h = 0
    for i in range(13):
        f = sum(i not in a for a in rows)
        avoid = [a for a in rows + orig if i not in a]
        cap = 0 if avoid else 1
        partners = len(set.intersection(*avoid)) if avoid else 12
        h += min(cap, (2 * partners - f) // 8)
    return h


def test(t):
    counts = Counter()
    total = Counter()

    def visit(rows):
        n = len(rows)
        # A prefix can only lose hitting pairs and gain groups avoiding i.
        if n and calc(rows, []) < t - 6:
            return
        if n == t:

            opts = []
            for a, b in ((rows[0], rows[1]), (rows[2], rows[3])):
                opts.append([(a ^ b) | {o} for o in a & b])
            for p, q in product(*opts):
                if p == q or p in rows or q in rows:
                    continue
                d = calc(rows, [p, q])
                total[d] += 1
                if d >= t - 6:
                    counts[len(set.intersection(*rows)), d] += 1
            return
        V = [sum((i in a) << j for j, a in enumerate(rows)) for i in range(13)]

        def add(p, r, S):
            if r == 0:
                if all(len(a & S) <= 3 for a in rows) and (
                    n not in [1, 3] or len(rows[-1] & S) == 3
                ):
                    visit(rows + [S])
                return
            while p + r <= 13:
                add(p + 1, r - 1, S | {p})
                p += 1
                while p < 13 and V[p] == V[p - 1]:
                    p += 1

        add(0, 5, set())

    visit([])
    print(
        t,
        "tested at final stage",
        sum(total.values()),
        "upper bounds",
        sorted(total.items()),
        flush=True,
    )
    assert not counts
    assert (sum(total.values()), max(total)) == {
        4: (295, -5),
        5: (6475, -5),
        6: (252, -8),
    }[t]


def verify_boundary():
    # R>=84, 2v+5w+3d<=2R-158. Check final arithmetic independently.
    left = set()
    for R in range(0, 87, 2):
        for w, v, d in product(range(8), range(10), range(7)):
            if 2 * v + 5 * w + 3 * d > 2 * R - 158:
                continue
            J = 143 + R // 2 - v - 2 * w - d
            for q in range(2 * v + 3 * w + d + 1):
                if 4 * J + q < 730 or 2 * J + q < 368:
                    continue
                for nu in range(q // 2 + 1):
                    C = J + q - nu
                    if not (187 <= C <= 143 + R // 2 + w):
                        continue
                    t = q - 2 * nu
                    loss = 143 + R // 2 + w - C
                    if t < 3 * w - 2 * loss:
                        continue
                    if C == 187:
                        assert (loss == 0 and 1 <= w <= 2 and 3 <= t <= 6) or (
                            loss == 1 and w == 2 and 4 <= t <= 6
                        )
                        continue
                    assert (R, C, w) == (86, 188, 2)
                    left.add((t, nu, v, d))
    assert left == {(6, j, j, 0) for j in range(3)} | {(7, 0, 1, 0), (7, 0, 0, 1)}
    print("Remaining arithmetic (t, nu, v, d)", sorted(left))


if __name__ == "__main__":
    verify_boundary()
    private_counts()
    check()
    special_pairs()
    for T in range(3, 7):
        price(T, 0)
        if T >= 4:
            price(T, 1)
            test(T)
