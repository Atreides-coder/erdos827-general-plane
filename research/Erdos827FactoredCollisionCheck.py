"""Check all seven-parameter four-product sign patterns with factored witnesses.

For a candidate F(t,a,z)=F(t,b,c), substitute z'=bc/a.  The sign of
F(t,a,z)-F(t,a,z') is sign(az-bc) times sign(tbcz-1), and the sign of
F(t,a,z')-F(t,b,c) is sign((b-a)(c-a)).  They must be opposite.  Check
this for each of the four possible choices of a, then test the surviving
witnesses against strict ordering and equality of the 35 triangle scores.
All decisions below are comparisons of integers or Boolean constraints.
"""

from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations

from Erdos827EightMagnitudeOrderCheck import order_check

INDEX = range(7)
TRIPLES = list(combinations(INDEX, 3))
TRIPLE_INDEX = {row: i for i, row in enumerate(TRIPLES)}
QUADS = list(combinations(INDEX, 4))
QUAD_INDEX = {row: i for i, row in enumerate(QUADS)}
FIVES = list(combinations(INDEX, 5))


def sign(a):
    return (a > 0) - (a < 0)


def triangle(apex, legs):
    return TRIPLE_INDEX[tuple(sorted((apex, *legs)))]


def sign_patterns():
    upper = [sum(1 << j for j, row in enumerate(QUADS)
                 if all(x <= y for x, y in zip(base, row))) for base in QUADS]

    @lru_cache(maxsize=None)
    def generate(i, required):
        if i == len(QUADS):
            return (0,)
        bit = 1 << i
        if required & bit:
            return tuple(bit | m for m in generate(i + 1, required ^ bit))
        return (generate(i + 1, required) +
                tuple(bit | m for m in generate(i + 1, (required | upper[i]) ^ bit)))

    return generate(0, 0)


@dataclass(frozen=True)
class Witness:
    equal: tuple
    propagated: tuple
    left: tuple
    right: tuple
    slope: int
    # (mask bit of the omitted-leg product, required sign)
    tests: tuple


def candidates(five):
    for apex in five:
        legs = tuple(i for i in five if i != apex)
        a, b, c, d = legs
        for left, right in (((a,b),(c,d)), ((a,c),(b,d)), ((a,d),(b,c))):
            for slope in ((-1, 1) if left[1] > right[1] else (-1,)):
                tests = []
                for pair, other, oriented in ((left, right, slope), (right, left, -slope)):
                    for omitted in pair:
                        bit = QUAD_INDEX[tuple(i for i in five if i != omitted)]
                        sign_of_product = -oriented * sign((other[0]-omitted)*(other[1]-omitted))
                        tests.append((bit, sign_of_product))
                propagate = []
                for t in INDEX:
                    if t not in five:
                        u, v = triangle(t, left), triangle(t, right)
                        propagate.append((u,v) if (t-apex)*slope < 0 else (v,u))
                yield Witness((triangle(apex,left), triangle(apex,right)), tuple(propagate),
                              left, right, slope, tuple(tests))


def product_sign(mask, bit):
    return 1 if (mask >> bit) & 1 else -1


def strict_swaps(mask):
    edges = []
    for bit, four in enumerate(QUADS):
        for legs in combinations(four, 2):
            a, b = (i for i in four if i not in legs)
            edge = (triangle(a, legs), triangle(b, legs))
            edges.append(edge if product_sign(mask, bit) == 1 else edge[::-1])
    return edges


def closure(strict, equal):
    parents = list(range(len(TRIPLES)))

    def root(i):
        while parents[i] != i:
            i = parents[i]
        return i

    for a, b in equal:
        parents[root(a)] = root(b)
    reps = [root(i) for i in range(len(parents))]
    vertices = sorted(set(reps))
    after = [0] * len(reps)
    for a, b in strict:
        after[reps[a]] |= 1 << reps[b]
    for via in vertices:
        for i in vertices:
            if after[i] & (1 << via):
                after[i] |= after[via]
    if any(after[i] & (1 << i) for i in vertices):
        return None
    return reps, after


def possible(rows, strict, equal, slopes, count, *, exhaustive=False):
    count['nodes'] += 1
    state = closure(strict, equal)
    if state is None:
        return False
    reps, after = state

    def less(a, b):
        return bool(after[reps[a]] & (1 << reps[b]))

    def viable(w):
        i, j = w.equal
        return (not less(i,j) and not less(j,i) and slopes.get((w.left,w.right),w.slope) == w.slope
                and all(reps[a] != reps[b] and not less(b,a) for a,b in w.propagated))

    remaining = [[w for w in row if viable(w)] for row in rows]
    if any(not row for row in remaining):
        return False
    if not remaining:
        count['leaves'] += 1
        return True

    def extend(selected, others):
        s = slopes.copy()
        for w in selected:
            key = (w.left,w.right)
            if s.get(key,w.slope) != w.slope:
                return False
            s[key] = w.slope
        return possible(others, strict + [e for w in selected for e in w.propagated],
                        equal + [w.equal for w in selected], s, count, exhaustive=exhaustive)

    forced = [r[0] for r in remaining if len(r) == 1]
    if forced:
        return extend(forced, [r for r in remaining if len(r)>1])
    index = min(range(len(remaining)), key=lambda k: len(remaining[k]))
    choices = remaining[index]
    others = remaining[:index] + remaining[index+1:]
    if exhaustive:
        return any([extend([w],others) for w in choices])
    return any(extend([w],others) for w in choices)


def main():
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--exhaustive', action='store_true', help='Count all consistent leaves in surviving masks')
    args = parser.parse_args()
    all_rows = [list(candidates(five)) for five in FIVES]
    masks = sign_patterns()
    baseline_total, baseline = order_check(7)
    assert len(set(masks)) == len(masks) == baseline_total == 352
    assert len(baseline) == 10
    count = Counter()
    local = []
    complete = []
    baseline_counts = {}
    for mask in masks:
        rows = [[w for w in row if all(product_sign(mask, i) == v for i,v in w.tests)] for row in all_rows]
        if not all(rows):
            continue
        local.append(mask)
        by_mask = Counter()
        if possible(rows, strict_swaps(mask), [], {}, by_mask, exhaustive=args.exhaustive):
            complete.append(mask)
        count.update(by_mask)
        if mask in baseline:
            baseline_counts[mask] = dict(by_mask)
    print('Total patterns:', len(masks))
    print('Ruled out by an empty five-set row:', len(masks)-len(local))
    print('Survive row test:', len(local))
    print('Eliminated during propagation/search:', len(local)-len(complete))
    print('DFS nodes (excluding empty-row patterns):', count['nodes'])
    print('Returned consistent leaves:', count['leaves'])
    print('Survive full order test:', complete)
    print('Original ten versus row survivors:', sorted(set(baseline) & set(local)))
    print('Original ten versus full survivors:', sorted(set(baseline) & set(complete)))
    print('DFS on original ten surviving local rows:', baseline_counts)
    if not set(complete) <= set(baseline):
        raise AssertionError('The factored order constraints must refine the original search.')


if __name__ == '__main__':
    main()
