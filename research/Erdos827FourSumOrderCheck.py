"""Integer order certificate for seven log-magnitudes on a rectangular hyperbola.

Assume s0 < ... < s6 and s0 + s1 + s2 + s3 > 0. Every four distinct
logarithms have positive sum. The claimed conclusion is a five-set in which
the ten triangle circumradii are all different. This finite check uses the
circumradius identity and strict convexity described in the research notes.

On a six-set obtained by omitting one point, use local indices 0,...,5.
If that six-set has no rainbow five-set, each omitted point m has a witness
apex f(m). The legs are the other four indices a < b < c < d.  The triples
(f(m),a,d) and (f(m),b,c) have equal squared radius. Their outer-minus-inner
difference is strictly decreasing in the apex, including at repeated indices.
"""

from itertools import combinations, combinations_with_replacement, product


def triple(*indices):
    return tuple(sorted(indices))


def six_patterns():
    indices = range(6)
    triples = list(combinations_with_replacement(indices, 3))
    numbers = {t: k for k, t in enumerate(triples)}
    edges = []
    for a, b in combinations_with_replacement(indices, 2):
        for u, v in combinations(indices, 2):
            # The swap sign is exactly the sign of s_a + s_b + s_u + s_v.
            # This test also handles repeated indices without assuming s_0 >= 0.
            if all(i <= j for i, j in enumerate(sorted((a, b, u, v)))):
                edges.append((numbers[triple(a, b, u)], numbers[triple(a, b, v)]))

    witnesses = {}
    for omitted in indices:
        for apex in indices:
            if apex == omitted:
                continue
            a, b, c, d = (i for i in indices if i not in (omitted, apex))
            comparisons = [(numbers[triple(t, a, d)], numbers[triple(t, b, c)]) for t in indices]
            strict = [pair[::-1] if t < apex else pair
                      for t, pair in enumerate(comparisons) if t != apex]
            witnesses[omitted, apex] = comparisons[apex], strict

    def consistent(f):
        if any(f[i] == m for m, i in enumerate(f)):
            # Same four legs cannot collide at two different apexes.
            return False
        parents = list(range(len(triples)))

        def find(i):
            while parents[i] != i:
                i = parents[i]
            return i

        strict = edges.copy()
        for m, apex in enumerate(f):
            (p, q), extra = witnesses[m, apex]
            parents[find(p)] = find(q)
            strict.extend(extra)
        outgoing = [set() for _ in triples]
        for u, v in strict:
            outgoing[find(u)].add(find(v))
        remaining = {find(i) for i in range(len(triples))}
        while remaining:
            sinks = {u for u in remaining if outgoing[u].isdisjoint(remaining)}
            if not sinks:
                return False
            remaining -= sinks
        return True

    return [f for f in product(*[[i for i in indices if i != m] for m in indices])
            if consistent(f)]


def main():
    patterns = six_patterns()
    domains = []
    for omitted in range(7):
        keep = [j for j in range(7) if j != omitted]
        domains.append([{j: keep[f[k]] for k, j in enumerate(keep)} for f in patterns])
    counts = [0] * 8

    def visit(rows):
        m = len(rows)
        counts[m] += 1
        if m == 7:
            return
        for row in domains[m]:
            # Omitting i and j in either order gives the same five-set;
            # one fixed witness per five-set must agree on both six-sets.
            if all(row[i] == previous[m] for i, previous in enumerate(rows)):
                visit(rows + [row])

    visit([])
    print("Admissible six-point order patterns:", len(patterns))
    print("Compatible rows through depths 0 to 7:", counts)
    if len(patterns) != 47 or counts != [1, 47, 681, 1512, 850, 0, 0, 0]:
        raise ArithmeticError("Unexpected certificate counts")


if __name__ == "__main__":
    main()
