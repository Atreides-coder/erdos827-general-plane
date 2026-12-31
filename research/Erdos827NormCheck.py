"""Independent check of the fixed-divisor step on every type-2 template.
Run after Erdos827QuadraticLink. No finite field evaluations here."""

from functools import reduce
from itertools import combinations, permutations
from collections import Counter
import Erdos827QuadraticLink as q


def primitive_norm_bound(rows, degree, norm):
    # Deterministic specializations of the coefficient variables to a
    # moment curve. The proof is independent of the extension degree.
    common = q.Z([])
    highest = -1
    for k in range(degree * (len(rows) - 1) + 1):
        row = [q.Z([]) for _ in rows[0]]
        for a in reversed(rows):
            row = [x * k + y for x, y in zip(row, a)]
        v = norm(row)
        common = common.gcd(v)
        highest = max(highest, v.degree())
    assert common
    return highest, common


def norm(row):
    x, y = row
    return x * x - q.D * y * y


def check():
    q.base2 = q.r.el.base(2, *q.r.D[2][1:])[0]
    q.pts = q.points()
    counts = Counter()
    # All 60 ordered roles, 6 possible marks. Check the monomial
    # remainder is congruent, then deduplicate the list
    # of residue coefficients to avoid testing dependent combinations.
    checked = set()
    for p, r in permutations(range(5), 2):
        for i, j in combinations(sorted(set(range(5)) - {p, r}), 2):
            for m in combinations((0, 3, 4, 5), 2):
                for A, B, c in q.co(p, r, i, j):
                    for e in c:
                        if (e, m) not in checked:
                            diff = q.r.R.from_dict(
                                {(0, 0, 0, 0) + e: 1}
                            ) - q.r.R.from_dict(
                                {(0, 0, 0, 0) + h: k for h, k in q.canon(m, e)}
                            )
                            assert not diff % q.r.mark(*m)
                            checked.add((e, m))
                    rows = list(q.reducec(c, m).values())
                    # Coefficients are integral. Removing exact duplicates or
                    # their negatives preserves every valuation minimum.
                    uniq = {}
                    for a, b in rows:
                        h = tuple(map(int, a.coeffs())), tuple(map(int, b.coeffs()))
                        neg = tuple(tuple(-v for v in z) for z in h)
                        if h not in uniq and neg not in uniq:
                            uniq[h] = (a, b)
                    rows = list(uniq.values())
                    high, content = primitive_norm_bound(rows, 2, norm)
                    assert content.leading_coefficient() % q.P
                    # Check the bilinear bound by an independent set of
                    # generators for the primitive divisor, over Q.
                    polys = [norm(x) for x in rows]
                    polys.extend(
                        a * d - q.D * b * e for (a, b), (d, e) in combinations(rows, 2)
                    )
                    g = reduce(q.Z.gcd, polys)
                    assert high == max(v.degree() for v in polys)
                    assert (
                        g * content.leading_coefficient()
                        == content * g.leading_coefficient()
                    )
                    counts[high - g.degree()] += 1
            q.co.cache_clear()
    assert sum(counts.values()) == 16200
    print(
        "Norm check PASS",
        sum(counts.values()),
        "max degree",
        max(counts),
        "monomial tests",
        len(checked),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions on")
    check()
