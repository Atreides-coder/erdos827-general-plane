"""Two finite checks for six distinct squared moduli on xy = 1.

Run with Python 3.11+, python-flint 0.9.0, and assertions enabled.
The order check implements the six-label version of the inequalities in
Erdos827EightMagnitudeOrderCheck.py. Its survivors need not be realizable.

For fixed a,b,c, clear Laurent denominators in three five-label comparisons
to get A(d,e), B(d,f), C(e,f), each of bidegree at most (2,2). For each
allowed choice, the scalar computed modulo 10007 implicitly tests
Res_e(A, Res_f(B,C)). The inner resultant has degrees at most (4,4) in
(d,e), and the outer has degree at most 16 in d. At d=17 all first and
second polynomials have full degree 2 and nonzero finite roots, so testing
C at each root pair also tests projective nonvanishing, even if C drops
degree. This proves that the eliminant is nonzero over Q(a,b,c) for every
choice. The last three five-label comparisons are still required.
"""

from itertools import combinations, permutations, product

from flint import fq_default_ctx, fq_default_poly_ctx


LABELS = tuple(range(6))
TRIANGLES = list(combinations(LABELS, 3))
INDEX = {triangle: i for i, triangle in enumerate(TRIANGLES)}
FIVES = list(combinations(LABELS, 5))
FOURS = list(combinations(LABELS, 4))


def comparisons(labels):
    triangles = combinations(labels, 3)
    return [(a, b) for a, b in combinations(triangles, 2) if len(set(a) | set(b)) == 5]


def check_three_windows():
    field = fq_default_ctx(10007, 2, "v", fq_type="FQ_NMOD")
    ring = fq_default_poly_ctx(field)
    z = ring.gen()
    base = [field(v) for v in (2, 5, 11, 17)]

    def score(points, triangle):
        a, b, c = (points[j] for j in triangle)
        return (1 + a*b)*(1 + a*c)*(1 + b*c)/(a*b*c)

    def scaled_score(triangle, moving):
        if moving not in triangle:
            return z * score(base, triangle)
        a, b = [base[j] for j in triangle if j != moving]
        return (1 + a*b)*(1 + a*z)*(1 + b*z)/(a*b)

    def root_options(moving):
        out = []
        for a, b in comparisons((0, 1, 2, 3, moving)):
            poly = scaled_score(a, moving) - scaled_score(b, moving)
            assert poly.degree() == 2
            roots = poly.roots()
            assert sum(m for _, m in roots) == 2 and all(r for r, _ in roots)
            out.append(((a, b), [r for r, _ in roots]))
        return out

    tested = 0
    last = comparisons((0, 1, 2, 4, 5))
    for (ab, e_roots), (cd, f_roots) in product(root_options(4), root_options(5)):
        for pair in last:
            if len(set(ab + cd + pair)) != 6:
                continue
            for e, f in product(e_roots, f_roots):
                points = [*base, e, f]
                assert score(points, pair[0]) != score(points, pair[1])
            tested += 1
    assert tested == 1965
    print(f"{tested} three-window systems have nonzero specialized resultants.")


def triangle_id(apex, legs):
    return INDEX[tuple(sorted((apex, *legs)))]


def sorted_order_options(five):
    outside, = set(LABELS) - set(five)
    options = []
    for apex in five:
        a, b, c, d = [i for i in five if i != apex]
        for left, right in [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]:
            nested = left[1] > right[1]
            for sign in ((-1, 1) if nested else (-1,)):
                pair = (triangle_id(apex, left), triangle_id(apex, right))
                strict = (triangle_id(outside, left), triangle_id(outside, right))
                if (outside - apex) * sign > 0:
                    strict = strict[::-1]
                options.append((pair, strict, (left, right), sign, nested))
    return options


def order_templates():
    four_index = {v: i for i, v in enumerate(FOURS)}
    above = [sum(1 << j for j, w in enumerate(FOURS) if all(a <= b for a, b in zip(v, w)))
             for v in FOURS]
    options = [sorted_order_options(five) for five in FIVES]
    labelled = set()

    def walk(rows, chosen, used, comparisons_so_far, signs):
        # Equality pairs are disjoint in the all-binary case.
        rep = list(range(len(TRIANGLES)))
        for i, j in chosen:
            rep[j] = i
        reach = [0] * len(rep)
        for i, j in comparisons_so_far:
            reach[rep[i]] |= 1 << rep[j]
        for k in range(len(rep)):
            for i in range(len(rep)):
                if reach[i] >> k & 1:
                    reach[i] |= reach[k]
        if any(bits >> i & 1 for i, bits in enumerate(reach)):
            return
        if not rows:
            labelled.add(tuple(sorted(tuple(sorted(edge)) for edge in chosen)))
            return

        valid_rows = []
        for row in rows:
            valid = []
            for opt in row:
                (i, j), (u, v), legs, sign, _ = opt
                if i in used or j in used or signs.get(legs, sign) != sign:
                    continue
                if (reach[i] >> j & 1) or (reach[j] >> i & 1):
                    continue
                if rep[u] == rep[v] or reach[rep[v]] >> rep[u] & 1:
                    continue
                valid.append(opt)
            if not valid:
                return
            valid_rows.append(valid)
        k = min(range(len(valid_rows)), key=lambda i: len(valid_rows[i]))
        remaining = valid_rows[:k] + valid_rows[k+1:]
        for edge, strict, legs, sign, _ in valid_rows[k]:
            walk(remaining, chosen + [edge], used | set(edge),
                 comparisons_so_far + [strict], signs | {legs: sign})

    for mask in range(1 << len(FOURS)):
        if any(mask >> i & 1 and upper & ~mask for i, upper in enumerate(above)):
            continue
        strict = []
        for i, four in enumerate(FOURS):
            for common in combinations(four, 2):
                lo, hi = (x for x in four if x not in common)
                edge = (triangle_id(lo, common), triangle_id(hi, common))
                strict.append(edge if mask >> i & 1 else edge[::-1])
        rows = []
        for five, row in zip(FIVES, options):
            quad_signs = {mask >> four_index[q] & 1 for q in combinations(five, 4)}
            if len(quad_signs) == 1:
                required = -1 if 1 in quad_signs else 1
                row = [opt for opt in row if opt[4] and opt[3] == required]
            rows.append(row)
        walk(rows, [], set(), strict, {})

    actions = [[INDEX[tuple(sorted(p[i] for i in t))] for t in TRIANGLES]
               for p in permutations(LABELS)]
    seen = set()
    representatives = []
    for template in sorted(labelled):
        if template in seen:
            continue
        orbit = {tuple(sorted(tuple(sorted((perm[i], perm[j]))) for i, j in template))
                 for perm in actions}
        seen.update(orbit)
        representatives.append(min(orbit))
    assert (len(labelled), len(representatives)) == (1239, 395)
    return tuple(sorted(representatives))


def check_order_templates():
    templates = order_templates()
    print(f"1239 sorted witness templates survive the order test, in {len(templates)} orbits.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_three_windows()
    check_order_templates()
