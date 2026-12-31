"""Verify clique upper bounds for the nine rational bases of the common-anchor-pair example."""
from itertools import combinations, product
from math import lcm

from flint import arb, ctx

from Erdos827ExceptionalIsolated import (
    CollisionData, X, Y, evaluate, general_position_tests, possible_collision,
    projection_boxes, zero_proof,
)
from Erdos827ExceptionalFifth import factors
from Erdos827ExceptionalOutsideSupportsGraph import certified_zero


def four_point_factors(data, triple, forbidden):
    allowed = {}
    for left, right in combinations(combinations((*triple, data.n), 3), 2):
        n, d = data.radius(left)
        m, e = data.radius(right)
        allowed.update(factors(n*e - m*d))
    return {key: poly for key, poly in allowed.items() if key not in forbidden}


def clique_counts(pool, fixed, on_mirror):
    neighbors = [set() for _ in pool]
    for i, j in combinations(range(len(pool)), 2):
        if all(possible_collision((fixed[u], fixed[2], fixed[3], pool[i], pool[j]))
               for u in (0, 1)):
            neighbors[i].add(j)
    mirror_filtered = [{j for j in adjacent if not (on_mirror[i] and on_mirror[j])}
                       for i, adjacent in enumerate(neighbors)]
    raw = layers(neighbors)
    if len(raw) >= 6:
        inside = layers([{j for j in adjacent if on_mirror[i] and on_mirror[j]}
                         for i, adjacent in enumerate(neighbors)])
        assert len(inside) >= 6 and inside[5] == raw[5]
    return raw, layers(mirror_filtered), layers([
        {j for j in adjacent if all(possible_collision((*old, pool[i], pool[j]))
                                     for old in combinations(fixed, 3))}
        for i, adjacent in enumerate(neighbors)
    ])


def layers(neighbors):
    sizes = []
    layer = [(i,) for i in range(len(neighbors))]
    while layer:
        sizes.append(len(layer))
        layer = [(*clique, j) for clique in layer
                 for j in set.intersection(*(neighbors[i] for i in clique))]
    return sizes


def check_base(t):
    scale = lcm(5, 2*t)
    points = ((-scale, 0), (scale, 0), (-scale, 2*scale), (7*scale//5, -4*scale//5),
              ((t*t+1)*(scale//(2*t)), (t*t-1)*(scale//(2*t))))
    data = CollisionData(points)
    full_windows = data.equations()
    forbidden = set()
    for n, test in ((1, data.dist), (2, data.area), (3, data.circle)):
        for indices in combinations(range(data.n), n):
            forbidden.update(factors(test(*indices, data.n)))
    bad = {(u, z): four_point_factors(data, (u, z, 4), forbidden)
           for u, z in product((0, 1), (2, 3))}
    conic = X**2 - Y**2 - scale**2
    branches = [[{str(conic): conic}]]
    branches.extend([bad[u, 2], bad[v, 3]] for u, v in product((0, 1), repeat=2))

    tests = general_position_tests(data)
    for u in (0, 1):
        for f in four_point_factors(data, (u, 2, 3), forbidden).values():
            tests.append(f.compose(X, Y-X))
    fixed = [tuple(map(arb, point)) for point in points]
    n, den = data.radius((2, 3, 4))
    m, other = data.radius((2, 3, data.n))
    equal_on_ab = (n*other - m*den).compose(X, Y-X)
    pool = []
    on_mirror = []
    for branch in branches:
        for x, u, h, k in projection_boxes(branch + full_windows):
            # u = x+y. Discard a box only for a certified forbidden equality
            # or a window whose every comparison is separated from zero.
            if any((value := evaluate(f, x, u)).contains(0)
                   and zero_proof(f, x, u, h, k, value) for f in tests):
                continue
            candidate = x, u-x
            if all(possible_collision((*old, candidate)) for old in combinations(fixed, 4)):
                pool.append(candidate)
                on_mirror.append(certified_zero(equal_on_ab, (x,u), (h,k)))
    return clique_counts(pool, fixed, on_mirror)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O for the exact projection checks.")
    ctx.prec = 512
    for parameter in range(2, 11):
        counts = check_base(parameter)
        assert len(counts[1]) < 6
        assert len(counts[2]) <= (4 if parameter == 3 else 1)
        print(parameter, counts, flush=True)
