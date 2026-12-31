"""Rule out exactly sixteen triangles in radius classes of size >=3.

This file checks the integer enumeration for the one-class case with
support size 10..13. The small-support cut uses T(13,5,4) = 185 and
T(9,5,4) = 30 from Applegate, Rains & Sloane, Table V. See the research
note for the geometric reduction and the proof for other cases.
Run with Python 3.10 or later, with assertions enabled.
"""
from collections import Counter
from itertools import combinations
from math import comb


def graphical_test(sequence):
    """Necessary cut inequalities on all initial segments of the sorted list."""
    d = sorted(sequence, reverse=True)
    return all(sum(d[:h]) <= h*(h-1) + sum(min(v, h) for v in d[h:])
               for h in range(1, len(d)+1))


def profiles(n, total=48, prefix=()):
    """Nonincreasing positive point degrees, with codegree at most two."""
    left = n - len(prefix)
    if not left:
        if total == 0 and graphical_test(prefix):
            yield prefix
        return
    cap = prefix[-1] if prefix else n-1
    if not left <= total <= left*cap:
        return
    h = len(prefix)+1
    for d in range(min(cap, total), 0, -1):
        # A triple with k points in the first h contributes k <= 1+C(k,2).
        if 48-total+d <= 16+h*(h-1):
            yield from profiles(n, total-d, prefix+(d,))


def doubled(d, remaining, w=()):
    """w_i of the pairs at point i have codegree two."""
    i, n = len(w), len(d)
    if not 0 <= remaining <= sum(d[i:]):
        return
    if i == n:
        if all(graphical_test(seq) for seq in (
            w, [2*(v-z) for v, z in zip(d, w)], [2*v-z for v,z in zip(d,w)]
        )):
            yield w
        return
    # A nonempty link with every vertex of degree 2 needs >=4 edges,
    # since the unique large class has no orthocentric system here.
    cap = d[i] if d[i] >= 4 else d[i]-1
    if i and d[i] == d[i-1]:
        cap = min(cap, w[-1])
    for z in range(max(0, 2*d[i]+1-n), min(cap, remaining)+1):
        yield from doubled(d, remaining-z, w+(z,))


def pressure(d, lam):
    """Budget remaining before the degree correction, E, and partial five-sets."""
    disjoint = max([0] + [(16-v)*(v-6) for v in d])
    one = min(120-lam-disjoint, sum(comb(v, 2) for v in d)-2*lam)
    return 3432+58*135+58*lam+10*(one-4*lam+48)-12870


def enumerate_cases():
    for n in range(10, 14):
        counts = Counter()
        after_graphs, after_partial = {}, set()
        for d in profiles(n):
            if 2*d[0] > sum(min(2, v) for v in d[1:]):
                continue
            counts["point profiles"] += 1
            for lam in range(25):
                if 48-2*lam in (1, 2) or 48-lam > comb(n, 2):
                    continue
                budget = pressure(d, lam)
                if budget < 0:
                    continue
                counts["profiles with lambda"] += 1
                for w in doubled(d, 2*lam):
                    delta = sum(max(0, v-2*z) for v,z in zip(d,w))
                    four = sum(v == z == 4 for v,z in zip(d,w))
                    # A four-cycle needs a parallelogram, used at most twice
                    # in one class. Charge 18 units per repeat after refund.
                    emin = (four+1)//2
                    left = budget - 10*delta
                    if left < 18*emin:
                        continue
                    key = (d, lam)
                    after_graphs[key] = max(after_graphs.get(key, -1), left)
                    if left >= 18:
                        after_partial.add(key)
                    else:
                        # Here E=0 and all 135 other pairs are adjacent;
                        # at most two partial five-sets. See the six-set lemma.
                        assert lam >= 18 and d[2] >= 6
                        assert 4*(135+lam)-572 > 20+16*comb(left//6, 2)
        print(n, dict(counts), "before six-set test", len(after_graphs),
              "after", len(after_partial))
        yield from sorted(after_partial)


def cut(d, lam):
    # Keep eight points. Each outside incidence accounts for at most five
    # four-blocks against core faces. Buy one block per pair of outside faces.
    u = sum(d[8:])
    return 135 + lam + 14 + 5*u + comb(u, 2)


def six_set_check():
    """Triangles require either K6 or at least two partial vertices."""
    pairs = list(combinations(range(6), 2))
    for mask in range(2**15 - 1):
        edges = {e for j, e in enumerate(pairs) if (mask>>j)&1}
        degree = Counter(i for e in edges for i in e)
        triangles = sum((i,j) in edges and (i,k) in edges and (j,k) in edges
                        for i,j,k in combinations(range(6),3))
        assert triangles <= 16
        if triangles:
            assert sum(2 <= x <= 4 for x in degree.values()) >= 2


if __name__ == "__main__":
    six_set_check()
    cases = list(enumerate_cases())
    print("Remaining profiles:", cases)
    print("Costs with an eight-point core:", [cut(*case) for case in cases])
    assert all(cut(*case) < 185 for case in cases)
