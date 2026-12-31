"""Check plane extension results for subsets of the twelve-point obstructions.

Label 2*i means the positive point at squared magnitude x_i; label 2*i+1
means its negative. The accompanying proof explains the joint covering test.
Requires python-flint 0.9.0; run with Python assertions enabled.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product

from Erdos827TwelvePlaneSaturation import (
    Certificate, cell, family_magnitudes, magnitude_box, pasch_ratio_magnitudes, score,
    six_squared_magnitudes,
)


def deletion_sets(case):
    if case in ("all-eleven", "all-ten", "all-nine"):
        count = {"all-eleven": 1, "all-ten": 2, "all-nine": 3}[case]
        return list(combinations(range(12), count))
    if case == "single-eight":
        return [(0, 2, 4, 6)]
    if case == "six-magnitude-eight":
        return [tuple(2*i+s for i, s in zip(mags, signs))
                for mags in combinations(range(6), 4) for signs in product((0, 1), repeat=4)]
    raise ValueError(f"Unknown core list {case}")


def local_masks(proof, window_masks, full):
    """Find all cores proved isolated in each old point's nested neighborhoods."""
    neighborhoods = [[] for _ in range(3)]
    for label in range(12):
        previous = 0
        for exponent in range(9, 31):
            chart, u, v = proof.local_rectangle(label, exponent)
            rows = list(proof.local_equations(label, chart, u, v))
            covered = 0
            for (j, g), (k, h) in combinations(rows, 2):
                if not (g[0]*h[1]-g[1]*h[0]).contains(0):
                    covered |= window_masks[j] & window_masks[k]
            if covered & ~previous:
                neighborhoods[chart].append((u, v, covered))
                previous |= covered
            if previous == full:
                break
        assert previous == full, f"Some cores have no local certificate at {label}"
    return neighborhoods


def verify_cores(deletions, squared=None):
    proof = Certificate(squared)
    window_masks = []
    for indices, _, _ in proof.windows:
        window = set(indices)
        mask = sum(1 << n for n, deleted in enumerate(deletions) if window.isdisjoint(deleted))
        window_masks.append(mask)
    full = (1 << len(deletions))-1
    neighborhoods = local_masks(proof, window_masks, full)
    total = Counter()

    def cover(chart, left, bottom, depth, missing):
        total["nodes"] += 1
        total["depth"] = max(depth, total["depth"])
        u, v = cell(left, depth), cell(bottom, depth)
        for a, b, mask in neighborhoods[chart]:
            if a.contains(u) and b.contains(v):
                missing &= ~mask
        if missing:
            values, z_squared = proof.moving_scores(chart, u, v)
            candidates = (j for j, mask in enumerate(window_masks) if mask & missing)
            for j in proof.separated_windows(values, z_squared, candidates):
                missing &= ~window_masks[j]
                if not missing:
                    break
        if not missing:
            total["leaves"] += 1
            return
        assert depth < 38, f"Unresolved box {(chart,left,bottom,depth)}, cores {missing:x}"
        for di, dj in product((0, 1), repeat=2):
            cover(chart, 2*left+di, 2*bottom+dj, depth+1, missing)

    for chart in range(3):
        cover(chart, 0, 0, 0, full)
        print(f'Chart {chart} closed; {total["nodes"]} cumulative nodes.', flush=True)
    assert 4*total["leaves"] == 3*total["nodes"] + 3
    print(f'{len(deletions)} cores verified, {total["nodes"]} nodes, '
          f'{total["leaves"]} leaves, maximum depth {total["depth"]}.')


def four_pair_alternatives():
    """Find a fresh antipodal pair on the same hyperbola for each four-pair core."""
    xs = six_squared_magnitudes()
    quadruples = [q for q in combinations_with_replacement(range(5), 4)
                  if max(Counter(q).values()) <= 2]
    assert len(quadruples) == 45
    for core in combinations(range(6), 4):
        def alternatives():
            for a, d, b, c in permutations(core):
                if b > c:
                    continue
                k = score(xs[a], xs[b], xs[c])
                s = k/(1+xs[a]*xs[d]) - 1/xs[a] - 1/xs[d]
                delta = s*s - 4/(xs[a]*xs[d])
                if not delta > 0:
                    continue
                for sign in (1, -1):
                    y = (s+sign*delta.sqrt())/2
                    if not y > 0 or any(y.overlaps(x) for x in xs):
                        continue
                    vals = [xs[i] for i in core] + [y]
                    if all(not (vals[i]*vals[j]*vals[k]*vals[l]).contains(1)
                           for i, j, k, l in quadruples):
                        yield (a, d, b, c, sign)
        witness = next(alternatives(), None)
        assert witness is not None, f"No alternate pair for {core}"
        print(f"Four-pair core {core}: quadratic witness {witness}.")
    print("All 15 four-pair cores have a ten-point obstruction with two new points.")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    choices = ("all-eleven", "all-ten", "all-nine", "single-eight",
               "six-magnitude-eight", "four-pair-alternatives")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=choices)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--family", choices=("ivt", "reflection"), default="ivt")
    source.add_argument("--pasch-ratios", type=Fraction, nargs=3, metavar=("R01", "R25", "R34"))
    neighborhood = parser.add_mutually_exclusive_group()
    neighborhood.add_argument("--neighborhood", dest="radius", action="store_const",
                              const=Fraction(1, 100000),
                              help="enlarge all six squared-magnitude intervals by 1/100000")
    neighborhood.add_argument("--neighborhood-radius", dest="radius", type=Fraction,
                              help="enlarge all six squared-magnitude intervals by this rational amount")
    args = parser.parse_args()
    if args.radius is not None and args.radius <= 0:
        parser.error("the neighborhood radius must be positive")
    if args.case == "four-pair-alternatives":
        if args.family != "ivt" or args.pasch_ratios is not None or args.radius is not None:
            parser.error("four-pair-alternatives uses the exact IVT model")
        four_pair_alternatives()
    else:
        if args.pasch_ratios is not None:
            squared = pasch_ratio_magnitudes(args.pasch_ratios)
        else:
            squared = family_magnitudes(args.family)
        verify_cores(deletion_sets(args.case), magnitude_box(squared, args.radius) if args.radius is not None else squared)


if __name__ == "__main__":
    main()
