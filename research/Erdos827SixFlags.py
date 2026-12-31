"""Integer certificates for the six-set and paired deletion bounds on thirteen points.

J counts marked four-sets. q0 counts five-sets containing none of them.
Assume every six-set contains at most thirteen marks. If a marked four-set
is a bad quartet and every circumradius occurs at most three times, the
assumption follows from floor(2*20/3) = 13 on each six-set.

Each six-set U has graph G with xy an edge precisely when U minus {x,y}
is marked. Its isolated vertices correspond to uncovered five-sets.
All graph tests below use only Python integers. Run with python3.
"""

from fractions import Fraction
from itertools import combinations, permutations
from math import comb

# A flag consists of a mark h on an ordered four-set F, an integer ell and
# a vector a. The index of a is a mask: bit j is one when replacing label j
# of F by the extension point produces a mark.
FLAGS = (
    (0, 2, (0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1)),
    (1, 7, (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0)),
    (0, -1, (-1, 0, 0, 0, 0, 0, 0, -2, 0, 0, 0, -2, 0, -2, -2, 5)),
    (0, -1, (-3, 0, 0, 0, 0, 0, 0, -3, 0, 0, 0, -3, 0, -3, -3, 10)),
    (0, 2, (0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1)),
    (1, 1, (0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1)),
    (0, 2, (0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, -1, 1)),
    (0, -3, (0, -1, 0, -1, 0, -1, 0, 0, 0, -1, 0, 0, 0, 0, 1, -1)),
    (0, 2, (0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1)),
    (1, 1, (0, -1, 0, -2, 0, -2, 2, 0, 0, -2, 2, 0, 2, 0, 1, 1)),
    (1, 1, (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1)),
    (1, 1, (0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1)),
    (0, -3, (0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1)),
    (0, -9, (0, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -3)),
)
D = 10_000_000
# Each row is (V, M, weights). For e edges and z isolates we certify
# 72*D*(8*e+9*z) - 72*V*z - sum_j weights[j]*Phi_j(G) >= M.
ROWS = (
    (-5396555, 20090586048,
     (0, 2049079, 41531, 14714, 0, 3361839, 158946, 370751, 2139428, 69626, 774512, 0, 0, 0)),
    (10079170, 19997741184,
     (223036, 0, 76216, 0, 467933, 0, 0, 0, 1757407, 0, 5253611, 0, 0, 0)),
    (21600000, 19904445072,
     (1314085, 1297183, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2952113, 912911, 0)),
)
# Two additional inequalities use T = sum of max(z-1,0), over all six-sets.
MATCH_WEIGHTS = (117, 0, 0, 0, 0, 182, 0, 0, 0, 0, 0, 0, 0, 28)
SECOND_MATCH = (299145, 0, 0, 0, 0, 380769, 0, 0, 0, 0, 175641, 0, 0, 78846)
EDGES = tuple(combinations(range(6), 2))


def pair_term(ell, s, t):
    # Sum over all 36 pairs from nine integer scores s_i gives
    # 72*(sum(s_i)-ell)*(sum(s_i)-ell-1), always nonnegative.
    return (144*s*t + 9*(s*s+t*t) - 9*(2*ell+1)*(s+t) + 2*ell*(ell+1))


def mask(order, neighbors):
    return sum(((neighbors >> i) & 1) << j for j, i in enumerate(order))


def pair_table():
    """Pre-sum over all 24 orders of F. The two masks swap because
    the complement of F-i+x is {i,y}; the summand is symmetric.
    """
    orderings = [[mask(order, k) for k in range(16)]
                 for order in permutations(range(4))]
    lookup = {}
    for h in (0, 1):
        for a in range(16):
            for b in range(16):
                phi = [
                    sum(pair_term(ell, scores[p[a]], scores[p[b]]) for p in orderings)
                    if h == required else 0
                    for required, ell, scores in FLAGS
                ]
                lookup[h, a, b] = tuple(
                    sum(w*v for w, v in zip(weights, phi))
                    for weights in [*(weights for _, _, weights in ROWS), MATCH_WEIGHTS, SECOND_MATCH]
                )
    return lookup


def verify_local():
    lookup = pair_table()
    projections = [[mask([i for i in range(6) if i != x and i != y], n)
                    for n in range(64)] for x, y in EDGES]
    mins = [None]*len(ROWS)
    match_min = [[None, None] for _ in range(3)]
    count = 0
    for graph in range(1 << len(EDGES)):
        e = graph.bit_count()
        count += e <= 13
        nb = [0]*6
        for i, (x, y) in enumerate(EDGES):
            if graph >> i & 1:
                nb[x] |= 1 << y
                nb[y] |= 1 << x
        z = nb.count(0)
        totals = [0]*(len(ROWS)+2)
        for i, (x, y) in enumerate(EDGES):
            projection = projections[i]
            costs = lookup[graph >> i & 1, projection[nb[x]], projection[nb[y]]]
            for j, cost in enumerate(costs):
                totals[j] += cost
        for i, (v, m, _) in enumerate(ROWS if e <= 13 else ()):
            value = 72*D*(8*e+9*z) - 72*v*z - totals[i]
            if value < m:
                raise ArithmeticError((i, graph, value, m))
            if mins[i] is None or value < mins[i]:
                mins[i] = value
        values = (343200*e + 112320*z + 659880*max(z-1, 0) - totals[-2],
                  72*D*2*e + 324*D*z - 20378846*(32*e+144*z-72*max(0,z-1)) - totals[-1])
        group = max(0, e-13)
        for i, value in enumerate(values):
            if match_min[group][i] is None or value < match_min[group][i]:
                match_min[group][i] = value
    if count != 32752 or mins != [row[1] for row in ROWS]:
        raise ArithmeticError((count, mins))
    print("Labeled graphs checked", count, "minima", mins)
    if match_min != [[1179360, 2720307264], [562464, -1710453344], [-2190240, -10616297280]]:
        raise ArithmeticError(match_min)
    for weights in (MATCH_WEIGHTS, SECOND_MATCH):
        if min(weights) < 0 or len(weights) != len(FLAGS):
            raise ArithmeticError(weights)
    print("Matching inequality minima for <=13, 14, 15 edges", match_min)


def verify_global():
    for _, _, weights in ROWS:
        if len(weights) != len(FLAGS) or min(weights) < 0:
            raise ArithmeticError("Invalid weights")
    # Sum e = 36 J, sum z = 8 q0. The sum of every Phi is nonnegative.
    def lower_bound(i, q0):
        v, m, _ = ROWS[i]
        return Fraction(comb(13, 6)*m + 72*v*8*q0, 72*72*D)
    for q0 in range(comb(13, 5)+1):
        lo = max(lower_bound(i, q0) for i in range(2))
        largest_below_goal = 664 - ((664 - q0) % 4)
        if lo <= largest_below_goal:
            raise ArithmeticError((q0, lo))
    print("Bounds at 17, 18, 19", lower_bound(0, 17), lower_bound(0, 18),
          lower_bound(1, 19))
    print("All q0 pass. 4 J + q0 >= 665.")
    if Fraction(ROWS[2][0], 9*D) != Fraction(6, 25):
        raise ArithmeticError("Incorrect uncovered-set coefficient")
    value = lower_bound(2, 0)
    print("Third row. 4 J + (19/25) q0 >=", value)
    # Assuming a separate covering lower bound of 187, for multiplicity
    # at most three we have u + v + 3 w >= 88. Then 4J + (19/25)q0
    # is at most 572 + 2u - (12/25)v - (93/25)w.
    if value <= 572 + 2*52 - Fraction(12, 25)*(88-52):
        raise ArithmeticError("Third row too weak")
    # If J + q0 - matching >= 187, then T <= 16*(J+q0-187).
    lhs = 343200*36 + 659880*16
    if lhs != 2*(112320*8 + 659880*16):
        raise ArithmeticError("Mismatch in matching bound")
    lower = Fraction(1716*1179360 + 659880*16*187, lhs)
    if lower != Fraction(8899, 51):
        raise ArithmeticError(lower)
    print("With the 187-block hypothesis, J + q0/2 >=", lower)
    strong = Fraction(1716*2720307264+72*20378846*16*187, 72**2*D)
    if strong != Fraction(1965742141, 11250000) or 2*strong <= 349:
        raise ArithmeticError(strong)
    print("Second matching bound, J + q0/2 >=", strong)


def verify_deletions():
    """Arithmetic for the 78 joint deletions. Uses the eleven-point
    private-set property and the 187 lower bound proved in the note.
    C is J+q0-nu, B is 2J+q0, t is q0-2nu.
    """
    # At cost <= 85, take the optimal 84-block subcover.  If an
    # unmatched five-set remains there is at least one deficient block,
    # and at least one added purchase is assigned only one five-set.
    for outside in (0, 1):
        for private, kmin in ((3, 2), (4, 1)):
            for k in range(kmin, 85):
                if k*(private-outside) <= 2*(k+1-outside)-1:
                    raise ArithmeticError((outside, private, k))
    if (comb(9,2), comb(8,2), 2*comb(8,2)-comb(7,2)) != (36,28,35):
        raise ArithmeticError("deletion costs")
    for local, denom, penalties in (
        ((1179360,562464,-2190240),(343200*36+659880*16)//2,
         (Fraction(7,130), Fraction(5,17))),
        ((2720307264,-1710453344,-10616297280),2592*D,
         (Fraction(138461269,810000000), Fraction(34730741,67500000)))
    ):
        if tuple(Fraction(local[0]-m,denom) for m in local[1:]) != penalties:
            raise ArithmeticError("local penalties")
    def lower(c):
        return Fraction(1716*2720307264 + 1152*20378846*c, 2592*D)
    if lower(193)+193 <= 547:
        raise ArithmeticError("large C")
    # Check the cutoff t>=3C-547. The geometric packing arguments for
    # counts r_i in the note give upper bounds on twice the missing pairs.
    for c in range(187,193):
        t = 3*c-547
        needed = 78*86-36*c+8*t
        if c <= 189:
            assert t-5 > 3
            allowed = 156-11*9
        elif c <= 191:
            assert t-18 > 2 and t-5 > 12
            allowed = 156-9-10*11
        else:
            assert t > max(18+5, 4*5)
            assert t-18-4 >= 5 and 8*t > t+11*15+4
            allowed = max(2*(12+1),156-7-12*10-2,156-13*10)
        if needed <= allowed:
            raise ArithmeticError((c,t,needed,allowed))
        print("C, minimum t, required and upper bound for twice absent pairs",
              c,t,needed,allowed)
    if min(m for m in range(96) if 858+3*m >= 2*548) != 80:
        raise ArithmeticError("three-class bound")
    for m in range(96):
        for single in range((286-3*m)%2,287-3*m,2):
            for repeats in range(8+1):
                if 858+3*(m-single)-6*repeats < 2*548:
                    continue
                assert single <= 11 and repeats <= 7
                if m == 80:
                    assert not single and not repeats
    for c, upper in ((187,57),(188,57),(189,46)):
        t = 3*c-549
        assert (t-5+2)//3 >= (5 if c==189 else 2)
        assert 78*86-36*c+8*t > upper
    assert lower(194)+194 > 549
    for w in range(81):
        for u in range(81-w):
            v = 80-u-w
            if 183+w < 190 or 366-w+193 < 548:
                continue
            if (572 + 2*u - Fraction(12*v+93*w,25)
                    < Fraction(19766219759,30000000)):
                continue
            assert 7 <= w <= 11 and u >= 60
    print("At 80: no singletons or repeats, >=60 paths, >=6 common-point triples.")
    print("B+C >= 548 under the six-set cap. With all five-sets bad and")
    print("radius multiplicity at most three: >=80 triples, >=53 paths.")


if __name__ == "__main__":
    verify_local()
    verify_global()
    verify_deletions()
