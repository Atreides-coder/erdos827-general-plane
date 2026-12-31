"""Exact order certificate for nine distinct magnitudes on a rectangular hyperbola.

If no four log-magnitudes sum to zero, there must be a five-set with all ten
triangle circumradii different. The check below proves the seven-point lemma
s0 + s1 + s3 + s4 > 0 for s0 < ... < s6. Omitting index 0, 1 or 2 leaves a
six-point set with positive four-sums, so the preceding order certificate
applies. Each surviving triple of six-set patterns imposes inconsistent
radius comparisons on the entire seven-point set.

For nine logarithms x0 < ... < x8 use D = x2 + x3 + x5 + x6. If D > 0 take
the seven largest. If D < 0, negate the seven smallest and reverse order.
Seventeen signed hyperbola parameters in general position have nine of the
same sign, among which D cannot vanish (four such points would be concyclic).
"""

from itertools import combinations_with_replacement, product

from Erdos827FourSumOrderCheck import six_patterns


def compatible_rows(patterns):
    domains = []
    for m in range(3):
        other = [j for j in range(7) if j != m]
        domains.append([{tuple(sorted((m, j))): other[f[k]] for k, j in enumerate(other)}
                        for f in patterns])
    for first, second, third in product(*domains):
        if (first[0, 1] == second[0, 1] and first[0, 2] == third[0, 2]
                and second[1, 2] == third[1, 2]):
            yield first | second | third


def acyclic(witnesses, numbers):
    all_ids = list(range(len(numbers)))
    parents = all_ids.copy()

    def root(i):
        while parents[i] != i:
            i = parents[i]
        return i

    strict = []
    for omitted, apex in witnesses.items():
        a, b, c, d = (i for i in range(7) if i != apex and i not in omitted)
        for t in range(7):
            outer = numbers[tuple(sorted((t, a, d)))]
            inner = numbers[tuple(sorted((t, b, c)))]
            if t == apex:
                parents[root(inner)] = root(outer)
            elif t < apex:
                strict.append((inner, outer))
            else:
                strict.append((outer, inner))

    available = {root(i) for i in all_ids}
    successors = {i: set() for i in available}
    for i, j in strict:
        successors[root(i)].add(root(j))
    while available:
        sinks = {i for i in available if successors[i].isdisjoint(available)}
        if not sinks:
            return False
        available -= sinks
    return True


def main():
    numbers = {t: i for i, t in enumerate(combinations_with_replacement(range(7), 3))}
    patterns = six_patterns()
    compatible = 0
    consistent = 0
    for witnesses in compatible_rows(patterns):
        compatible += 1
        consistent += acyclic(witnesses, numbers)
    print("Six-point patterns, compatible triples of rows, acyclic triples:",
          len(patterns), compatible, consistent)
    if (len(patterns), compatible, consistent) != (47, 1512, 0):
        raise ArithmeticError("Unexpected order-certificate counts")


if __name__ == "__main__":
    main()
