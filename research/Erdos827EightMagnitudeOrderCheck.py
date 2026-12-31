"""An eight-magnitude certificate for Erdős 827 on rectangular hyperbolas.

For x_0 < ... < x_7 assume no sum of four distinct x_i is zero. Write
G(t,a,b) = h(t) + h(a) + h(b) + h(t+a+b), where h(u) = cosh(2u).
The checker proves some five indices have ten different G values.
Only integer order comparisons are used. Python 3.9+; no dependencies.

1. The sign of G(a,b,v)-G(a,b,u), for u<v, is the sign of a+b+u+v.
2. For distinct legs, the difference G(t,a,b)-G(t,c,d) is strictly
   monotone in t with the sign of a+b-c-d. If the pair sums equal one
   another, strict convexity gives different values for the two pairs.
3. On five indices whose four-sums are all positive, a collision must pair
   the smallest and largest legs against the middle two. The outer pair sum
   is smaller. Indeed other pairings are ordered by (1). If, writing the
   legs a<b<c<d, we had b-a<=d-c, strict convexity at fixed pair sum gives
   G(t,a,d)>G(t,b,d-(b-a)), and the latter is at least G(t,b,c) because
   t+b+2c>t+a+b+c>0. Negating all logs treats all negative four-sums.
"""

from functools import lru_cache
from itertools import combinations


def order_check(n, line_systems=None, *, zero_extension=False):
    indices = range(n)
    triples = list(combinations(indices, 3))
    tri = {t: i for i, t in enumerate(triples)}
    quads = list(combinations(indices, 4))
    four = {q: i for i, q in enumerate(quads)}
    five_sets = list(combinations(indices, 5))

    def number(apex, pair):
        return tri[tuple(sorted((apex, *pair)))]

    # Every positive four-sum remains positive after raising sorted indices.
    upper = [sum(1 << j for j, q in enumerate(quads) if all(a <= b for a, b in zip(p, q)))
             for p in quads]

    @lru_cache(maxsize=None)
    def upsets(i, forced):
        if i == len(quads):
            return (0,)
        bit = 1 << i
        if forced & bit:
            return tuple(m | bit for m in upsets(i + 1, forced ^ bit))
        positive = upsets(i + 1, (forced | upper[i]) ^ bit)
        return upsets(i + 1, forced) + tuple(m | bit for m in positive)

    swaps = []
    for q in quads:
        edges = []
        for common in combinations(q, 2):
            low, high = (i for i in q if i not in common)
            edges.append((number(low, common), number(high, common)))
        swaps.append(edges)

    # Each possible collision consists of one equality, its forced strict
    # comparisons at other apexes, and a putative sign for the pair-sum difference.
    witnesses = []
    for five in five_sets:
        options = []
        for apex in five:
            a, b, c, d = (i for i in five if i != apex)
            for left, right in [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]:
                nested = left[1] > right[1]
                for sign in ((-1, 1) if nested else (-1,)):
                    equal = (number(apex, left), number(apex, right))
                    edges = []
                    for t in indices:
                        if t in five:
                            continue
                        u, v = number(t, left), number(t, right)
                        edges.append((u, v) if (t - apex) * sign < 0 else (v, u))
                    options.append((equal, tuple(edges), left, right, sign))
        witnesses.append(options)

    def reachability(strict, equal):
        parents = list(range(len(triples)))

        def root(i):
            while parents[i] != i:
                i = parents[i]
            return i

        for a, b in equal:
            parents[root(a)] = root(b)
        representative = [root(i) for i in range(len(triples))]
        vertices = sorted(set(representative))
        reach = [0] * len(triples)
        for a, b in strict:
            reach[representative[a]] |= 1 << representative[b]
        for via in vertices:
            bit = 1 << via
            for start in vertices:
                if reach[start] & bit:
                    reach[start] |= reach[via]
        if any(reach[i] & (1 << i) for i in vertices):
            return None
        return representative, reach

    def possible(rows, strict, equal, pair_signs):
        path = reachability(strict, equal)
        if path is None:
            return False
        reps, reach = path

        def less(i, j):
            return bool(reach[reps[i]] & (1 << reps[j]))

        def viable(w):
            (u, v), edges, left, right, sign = w
            return (pair_signs.get((left, right), sign) == sign
                    and not less(u, v) and not less(v, u)
                    and all(reps[a] != reps[b] and not less(b, a) for a, b in edges))

        remaining = [[w for w in row if viable(w)] for row in rows]
        if any(not row for row in remaining):
            return False
        if not remaining:
            return True

        forced = [row[0] for row in remaining if len(row) == 1]
        if forced:
            signs = pair_signs.copy()
            for _, _, left, right, sign in forced:
                if signs.get((left, right), sign) != sign:
                    return False
                signs[left, right] = sign
            return possible([r for r in remaining if len(r) > 1],
                            strict + [ij for _, edges, *_ in forced for ij in edges],
                            equal + [ij for ij, *_ in forced], signs)

        pos = min(range(len(remaining)), key=lambda i: len(remaining[i]))
        other = remaining[:pos] + remaining[pos + 1:]
        for eq, edges, left, right, sign in remaining[pos]:
            if possible(other, strict + list(edges), equal + [eq], pair_signs | {(left, right): sign}):
                return True
        return False

    def consistent_mask(mask, zeros):
        edges = [(a, b) if mask & (1 << j) else (b, a)
                 for j, group in enumerate(swaps) if j not in zeros for a, b in group]
        equal = [edge for j in zeros for edge in swaps[j]]
        rows = []
        for five, options in zip(five_sets, witnesses):
            quad_ids = [four[q] for q in combinations(five, 4)]
            if any(j in zeros for j in quad_ids):
                continue
            signs = {bool(mask & (1 << j)) for j in quad_ids}
            if len(signs) == 1:
                required = -1 if True in signs else 1
                options = [w for w in options if w[2][1] > w[3][1] and w[4] == required]
            rows.append(options)
        if line_systems is None:
            return possible(rows, edges, equal, {})
        for lines in line_systems:
            # In a Fano plane each five-set contains exactly two of its lines.
            restricted = [[w for w in row if triples[w[0][0]] in lines and triples[w[0][1]] in lines]
                          for row in rows]
            if all(restricted) and possible(restricted, edges, equal, {}):
                return True
        return False

    masks = upsets(0, 0)
    if not zero_extension:
        return len(masks), [mask for mask in masks if consistent_mask(mask, ())]

    if n != 7 or line_systems is not None:
        raise ValueError("The zero extension check uses six old magnitudes and one new magnitude.")
    total = 0
    survivors = []
    for mask in masks:
        # A zero sum must sit at the maximal nonpositive boundary of the upset.
        border = [j for j, higher in enumerate(upper) if (higher & ~mask) == 1 << j]
        # Reversing and negating the order covers the other three positions.
        for new_index in range(4):
            available = [j for j in border if new_index in quads[j]]
            for count in (1, 2, 3):
                for zeros in combinations(available, count):
                    overlaps = [len(set(quads[i]) & set(quads[j])) for i, j in combinations(zeros, 2)]
                    if any(size > 2 or (count == 3 and size < 2) for size in overlaps):
                        continue
                    total += 1
                    if consistent_mask(mask, zeros):
                        survivors.append((new_index, mask, zeros))
    return total, survivors


if __name__ == "__main__":
    total, unresolved = order_check(8)
    print("Upward-closed four-sum sign patterns:", total)
    print("Patterns with a consistent choice of a collision in every five-set:", len(unresolved))
    if (total, unresolved) != (9304, []):
        raise ArithmeticError("Unexpected order-certificate outcome")
