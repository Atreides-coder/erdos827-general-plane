"""No seven magnitudes with nonzero four-log sums support seven equal Fano line radii.

All lines of the labeled binary Fano plane are {i,j,k} with i XOR j XOR k = 0,
where i,j,k run from 1 to 7. Every five points contain exactly two lines: the
two omitted points meet five of the seven lines. Thus a proposed realization
forces a specific equality of radii on every five-set. Check all possible
relabelings and every upward-closed sign pattern of the 35 four-sums.
"""

from itertools import combinations, permutations

from Erdos827EightMagnitudeOrderCheck import order_check


def main():
    points = range(7)
    lines = [triple for triple in combinations(points, 3)
             if ((triple[0] + 1) ^ (triple[1] + 1) ^ (triple[2] + 1)) == 0]
    if len(lines) != 7 or any(sum(set(q) <= set(five) for q in lines) != 2
                              for five in combinations(points, 5)):
        raise ArithmeticError("Invalid Fano plane")
    systems = {frozenset(tuple(sorted(p[i] for i in q)) for q in lines) for p in permutations(points)}
    total, survivors = order_check(7, systems)
    print("Fano labelings, four-sum patterns, surviving patterns:", len(systems), total, len(survivors))
    if (len(systems), total, survivors) != (30, 352, []):
        raise ArithmeticError("Unexpected Fano order-certificate outcome")


if __name__ == "__main__":
    main()
