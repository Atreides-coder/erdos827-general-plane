"""Exact local packing check for two possible positions over the same seven anchors.

Python 3.10+ standard library only. See Erdos827-七锚两位置与平行四边形双占用.md.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, gcd

V = tuple(range(7))


def partitions(n, top=(2, 2)):
    if not n:
        yield ()
    for part in ((2, 2), (2, 1), (2, 0), (1, 1), (1, 0)):
        if part <= top and sum(part) <= n:
            for tail in partitions(n - sum(part), part):
                yield (part,) + tail


def templates():
    # Two right angles are encoded by a zero pair. Isolated angles,
    # including a collinear or a single right angle, are a singleton.
    for right in (0, 2):
        for parts in partitions(7 - right):
            ph = [0] * right
            for j, (p, q) in enumerate(parts, 1):
                ph += [j] * p + [-j] * q
            yield tuple(ph)


def matching(pairs):
    return 2 * len(pairs) == len({x for e in pairs for x in e})


def mixed(a, b):
    # Each parallelogram is given by its two opposite vertex pairs.
    common = {i for e in a for i in e} & {i for e in b for i in e}
    return len(common) == 2 and ((tuple(sorted(common)) in a) !=
                                 (tuple(sorted(common)) in b))


def contribution(A, edges):
    k = len(A)
    old = [0] * 7
    new = [0] * 7
    for e in edges:
        for i in A:
            old[i] += comb(k - 2, 2) if i in e else k - 3
            new[i] += k - 2 if i in e else 1
    return old, new


def all_blocks(opposite):
    # A is the whole set of old labels on this trace-zero conic.
    by = [[] for _ in opposite]
    for k in range(3, 8):
        for A in map(frozenset, combinations(V, k)):
            pairs = [e for e in opposite if A.issuperset(e)]
            for r in range(1, min(k // 2, len(pairs)) + 1):
                for obs in combinations(pairs, r):
                    must = set(pairs) - set(obs)
                    if matching(obs) and matching(must):
                        d, s = contribution(A, obs)
                        by[opposite.index(obs[0])].append(
                            (A, obs, r * (k - 2), d, s, must))
    return by


def check_blocks(ph, result, profiles):
    opposite = [(i, j) for i, j in combinations(V, 2) if ph[i] == -ph[j]]
    by = all_blocks(opposite)
    occ = [int(ph.count(v) == 2) for v in ph]
    m = sum(occ) // 2

    def visit(start, blocks, used, q, old, new, orth):
        S = q + m
        assert sum(old) % 4 == 0
        if S >= 14:
            caps = [S - old[i] - new[i] - occ[i] for i in V]
            for target in range(14, S + 1):
                left = target - sum(old) // 4
                if min(caps) < 0 or left < 0:
                    continue
                if sum(min(left, c) for c in caps) < 4 * left:
                    continue
                para = [p for _, obs, *_ in blocks
                        for p in combinations(obs, 2)]
                count = sum(mixed(a, b) for a, b in combinations(para, 2))
                result[target, S, count] += 1
                assert target <= 15 and count >= 1
                profiles[target].append((S, occ, new, para, blocks))
        # Each unused pair contributes at most five more labels.
        if S + 5 * (len(opposite) - len(used)) < 14:
            return
        for v in range(start, len(opposite)):
            if opposite[v] in used:
                continue
            for b in by[v]:
                A, obs, add_q, add_d, add_s, must = b
                if not used.isdisjoint(obs):
                    continue
                intersections = [A & c[0] for c in blocks]
                if any(len(J) > 2 for J in intersections):
                    continue
                rigid = orth | must | {tuple(sorted(J)) for J in intersections
                                       if len(J) == 2}
                if not rigid.issubset(opposite) or not matching(rigid):
                    continue
                if any(ph[i] == ph[j] for i, j in rigid):
                    continue
                newblocks = blocks + [b]
                if any((i in c[0]) != (j in c[0])
                       for i, j in rigid for c in newblocks):
                    continue
                smaller = {(abs(ph[i]), abs(ph[h]))
                           for c in newblocks
                           for i, j in rigid.intersection(c[1])
                           for h in c[0] if h != i and h != j}
                if any((r, l) in smaller for l, r in smaller):
                    continue
                visit(v + 1, newblocks, used | set(obs), q + add_q,
                      [i + j for i, j in zip(old, add_d)],
                      [i + j for i, j in zip(new, add_s)], rigid)
    visit(0, [], set(), 0, [0] * 7, [0] * 7, set())


def unit(i):
    return tuple(int(j == i) for j in V)


def diff(i, j):
    return tuple(a - b for a, b in zip(unit(i), unit(j)))


def row(para):
    a, b = para
    return tuple(int(i in a) - int(i in b) for i in V)


def clear(x, y):
    k = next(i for i in V if y[i])
    z = tuple(x[i] * y[k] - y[i] * x[k] for i in V)
    g = gcd(*z)
    return tuple(i // g for i in z) if g else z


def reduce_row(rows, x):
    for y in rows:
        x = clear(x, y)
    return x


def forces_collinear(rows):
    for i, j, k in combinations(V, 3):
        x = reduce_row(rows, diff(i, j))
        y = reduce_row(rows, diff(i, k))
        if not any(x) or not any(clear(y, x)):
            return True
    return False


def arrange(p, q):
    """All orderings for a mixed pair, with p on the diagonal side."""
    edge = set(p[0] + p[1]) & set(q[0] + q[1])
    if tuple(sorted(edge)) not in p:
        return
    partner = {x: y for e in q for x, y in permutations(e)}
    outside = next(iter(set(V) - set(p[0] + p[1]) - set(q[0] + q[1])))
    for a, b in permutations(edge):
        for c, d in permutations(set(p[0] + p[1]) - edge):
            yield a, b, partner[a], partner[b], c, d, outside


def diagonal_first(paras):
    for p, q in permutations(paras, 2):
        if mixed(p, q) and next(arrange(p, q), None):
            yield p, q


def capacity(target, forced, bound):
    left = target - len(forced)
    if left < 0:
        return False
    caps = [bound[i] - sum(i in a + b for a, b in forced) for i in V]
    return min(caps) >= 0 and sum(min(left, v) for v in caps) >= 4 * left


def plans(para, target, family):
    # Every forced parallelogram contributes both choices of the
    # observer pair. The actual labels must be common to all outsiders.
    old_base = {(a, b) for p in para for a, b in permutations(p)}
    out = set()
    for S, occ, new, forced_para, blocks in family:
        src = next(diagonal_first(forced_para))
        source_order = next(arrange(*src))
        for pair in diagonal_first(para):
            for order in arrange(*pair):
                f = dict(zip(source_order, order))
                def edge(e):
                    return tuple(sorted(f[i] for i in e))
                image = frozenset(tuple(sorted(map(edge, p))) for p in forced_para)
                if not image.issubset(para):
                    continue
                occupied = frozenset(diagonal_first(image))
                bound = [0] * 7
                for i in V:
                    bound[f[i]] = S - occ[i] - new[i]
                forced = old_base.copy()
                forbidden = set()
                for A, obs, *_ in blocks:
                    for e in obs:
                        forced.update((edge(e), edge(y)) for y in combinations(A - set(e), 2))
                        forbidden.update((edge(e), edge(y))
                                         for y in product(A - set(e), set(V) - A))
                if forbidden.isdisjoint(forced) and capacity(target, forced, bound):
                    out.add((occupied, tuple(bound), frozenset(forced), frozenset(forbidden)))
    return out


def check_coupling(para, target, family):
    eligible = plans(para, target, family)
    for a, b in combinations(eligible, 2):
        if not a[0].isdisjoint(b[0]):
            continue
        if a[2] & b[3] or a[3] & b[2]:
            continue
        bound = tuple(map(min, zip(a[1], b[1])))
        assert not capacity(target, a[2] | b[2], bound)
    return bool(eligible)


def check_parallelograms(profiles):
    # Fix one mixed pair up to relabelling. Extend by independent
    # parallelogram relations only. Dependent ones are counted as well.
    paras = [(e, tuple(i for i in A if i not in e))
             for A in combinations(V, 4) for e in combinations(A, 2)
             if e[0] == A[0]]
    assert len(paras) == 105
    start = ()
    for p in [((0, 1), (2, 3)), ((0, 4), (1, 5))]:
        z = reduce_row(start, row(p))
        assert any(z)
        start += (z,)
    result = Counter()

    def visit(rows, low):
        para = [a for a in paras if not any(reduce_row(rows, row(a)))]
        n = sum(mixed(a, b) for a, b in combinations(para, 2))
        possible = tuple(int(check_coupling(para, t, profiles[t])) for t in (14, 15))
        result[len(rows), len(para), n, *possible] += 1
        assert n <= 3
        for i in range(low, len(paras)):
            x = reduce_row(rows, row(paras[i]))
            if any(x) and not forces_collinear(rows + (x,)):
                visit(rows + (x,), i + 1)
    visit(start, 0)
    return result


if __name__ == '__main__':
    assert __debug__, 'run without -O'
    result = Counter()
    profiles = {14: [], 15: []}
    forms = list(templates())
    for ph in forms:
        check_blocks(ph, result, profiles)
    print('angle templates', len(forms))
    print('(t, S, mixed pairs among forced parallelograms): nodes')
    for k, v in sorted(result.items()):
        print(k, v)
    print('(rank, forced parallelograms, mixed pairs, possible single at 14, possible single at 15): nodes')
    for k, v in sorted(check_parallelograms(profiles).items()):
        print(k, v)
