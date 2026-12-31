"""Certify that the IVT twelve-point example is inclusion-maximal in the whole plane.

For every distinct additional real point, four original points and the new
point span ten noncollinear triangles with pairwise different circumradii.
See Erdos827-十二点的平面扩张.md for the argument.

Requires python-flint 0.9.0 (Arb real balls). Run without Python's -O flag.
All inputs are integers or rationals. A failed bound causes a failed check.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product

from flint import arb, ctx, fmpq


ctx.prec = 132
K = arb(fmpq(495, 16))
PASCH = {(0, 2, 4), (0, 3, 5), (1, 2, 3), (1, 4, 5)}


def exact(q):
    return arb(fmpq(q.numerator, q.denominator))


def score(a, b, c):
    return (1+a*b)*(1+a*c)*(1+b*c)/(a*b*c)


def roots_and_derivatives(b):
    roots = []
    derivatives = []
    for r, sign in [(arb(fmpq(1, 2)), -1), (arb(4), 1)]:
        s = K/(1+r*b) - 1/r - 1/b
        slope = -K*r/(1+r*b)**2 + 1/b**2
        discriminant = s*s - 4/(r*b)
        assert discriminant > 0
        delta = discriminant.sqrt()
        roots.append((s+sign*delta)/2)
        derivatives.append((slope+sign*(2*s*slope+4/(r*b*b))/(2*delta))/2)
    return (*roots, *derivatives)


def six_squared_magnitudes():
    a = arb(fmpq(1, 16))
    lo, hi = Fraction(5, 64), Fraction(2, 25)

    def residual(x):
        d, f, _, _ = roots_and_derivatives(exact(x))
        return score(a, d, f)-K

    assert residual(lo) < 0 < residual(hi)
    d, f, dd, df = roots_and_derivatives(exact(lo).union(exact(hi)))
    assert d > 0 and f > 0
    slope = (1+a*f)*(1-1/(a*f*d*d))*dd + (1+a*d)*(1-1/(a*d*f*f))*df
    assert slope > 19
    for _ in range(75):
        mid = (lo+hi)/2
        value = residual(mid)
        if value < 0:
            lo = mid
        else:
            assert value > 0
            hi = mid
    b = exact(lo).union(exact(hi))
    d, f, _, _ = roots_and_derivatives(b)
    squared = [a, b, arb(fmpq(1, 2)), d, arb(4), f]
    assert all(x < y for x, y in zip(squared, squared[1:]))
    return squared


def charts(which, u, v):
    """Normalized homogeneous coordinates, all parameters in [-1,1]."""
    if which == 0:
        return u, v, arb(1)
    if which == 1:
        return arb(1), u, v
    assert which == 2
    return u, arb(1), v


class Certificate:
    def __init__(self, squared=None):
        if squared is None:
            squared = six_squared_magnitudes()
        self.points = [(s*k.sqrt(), s/k.sqrt()) for k in squared for s in (1, -1)]
        self.pairs = []
        self.windows = []
        pair_number = {}
        for i, j in combinations(range(12), 2):
            if i//2 == j//2:
                continue
            dx = self.points[i][0]-self.points[j][0]
            dy = self.points[i][1]-self.points[j][1]
            pair_number[i, j] = len(self.pairs)
            self.pairs.append((i, j, dx, dy, dx*dx+dy*dy))
        for four in combinations(range(6), 4):
            old = [1/score(*(squared[i] for i in tri)) for tri in combinations(four, 3)]
            assert all(s > 0 for s in old)
            assert all(not a.overlaps(b) for a, b in combinations(old, 2))
            for signs in product((0, 1), repeat=4):
                indices = [2*k+s for k, s in zip(four, signs)]
                pairs = [pair_number[i, j] for i, j in combinations(indices, 2)]
                self.windows.append((indices, old, pairs))
        assert len(self.windows) == 240

    def geometry(self, which, u, v):
        x, y, z = charts(which, u, v)
        delta = [(x-z*a, y-z*b) for a, b in self.points]
        norm = [a*a+b*b for a, b in delta]
        inverse = [None if value.contains(0) else 1/value for value in norm]
        return delta, inverse, z

    def moving_scores(self, which, u, v):
        """H_ab = D_ab^2 / (L_ab*N_a*N_b); the actual 1/(4R²) is Z² H_ab."""
        delta, inverse, z = self.geometry(which, u, v)
        values = []
        for i, j, dx, dy, length_squared in self.pairs:
            if inverse[i] is None or inverse[j] is None:
                values.append(None)
                continue
            area = delta[i][0]*dy - delta[i][1]*dx
            values.append(area*area*inverse[i]*inverse[j]/length_squared)
        return values, z*z

    def separated_windows(self, values, z_squared, candidates=None):
        if candidates is None:
            candidates = range(len(self.windows))
        for number in candidates:
            _, old, pairs = self.windows[number]
            previous = []
            for pair in pairs:
                h = values[pair]
                if h is None or h.contains(0) or any(h.overlaps(k) for k in previous):
                    break
                actual = h*z_squared
                if any(actual.overlaps(k) for k in old):
                    break
                previous.append(h)
            else:
                yield number

    def regular_window(self, values, z_squared):
        return next(self.separated_windows(values, z_squared), None) is not None

    def actual_score_derivatives(self, which, u, v):
        """Enclose (Z² H_ab, ∂u(Z² H_ab), ∂v(Z² H_ab)) on one local rectangle."""
        assert which in (1, 2)
        delta, inverse, z = self.geometry(which, u, v)
        ux, uy = (0, 1) if which == 1 else (1, 0)
        log_norm_gradients = []
        for (e, f), (a, b), inv in zip(delta, self.points, inverse):
            if inv is None:
                log_norm_gradients.append(None)
            else:
                log_norm_gradients.append((2*(e*ux+f*uy)*inv, -2*(e*a+f*b)*inv))
        result = []
        for i, j, dx, dy, length_squared in self.pairs:
            if inverse[i] is None or inverse[j] is None:
                result.append(None)
                continue
            a, b = self.points[i]
            area = delta[i][0]*dy - delta[i][1]*dx
            factor = inverse[i]*inverse[j]/length_squared
            h = area*area*factor
            gi, gj = log_norm_gradients[i], log_norm_gradients[j]
            du = 2*area*(ux*dy-uy*dx)*factor - h*(gi[0]+gj[0])
            dv = 2*area*(-a*dy+b*dx)*factor - h*(gi[1]+gj[1])
            result.append((z*z*h, z*z*du, 2*z*h+z*z*dv))
        return result

    def local_rectangle(self, label, exponent=None):
        """Prove that all-bad points in this rectangle can only be this original."""
        x, y = self.points[label]
        if abs(x) > 1:
            which, u0, v0 = 1, y/x, 1/x
        else:
            assert abs(y) > 1
            which, u0, v0 = 2, x/y, 1/y
        if exponent is None:
            exponent = 9 if label < 10 else 10
        radius = fmpq(1, 2**exponent)
        u = u0 + arb(0, radius)
        v = v0 + arb(0, radius)
        assert not v.contains(0)
        return which, u, v

    def local_equations(self, label, which, u, v):
        vals = self.actual_score_derivatives(which, u, v)
        for number,(inds, old, pairs) in enumerate(self.windows):
            if any(i//2 == label//2 for i in inds):
                continue
            triples = [(k, arb(0), arb(0)) for k in old] + [vals[k] for k in pairs]
            if any(t is None or t[0].contains(0) for t in triples):
                continue
            possible = [(a, b) for a, b in combinations(range(10), 2)
                        if triples[a][0].overlaps(triples[b][0])]
            if len(possible) != 1:
                continue
            a, b = possible[0]
            labels = list(combinations(inds, 3)) + [(*self.pairs[k][:2], label) for k in pairs]
            assert all(tuple(sorted(i//2 for i in labels[k])) in PASCH for k in (a, b))
            gradient = (triples[a][1]-triples[b][1], triples[a][2]-triples[b][2])
            yield number, gradient

    def isolated_original(self, label):
        which, u, v = self.local_rectangle(label)
        gradients = []
        for _, gradient in self.local_equations(label, which, u, v):
            for first in gradients:
                if not (first[0]*gradient[1]-first[1]*gradient[0]).contains(0):
                    return which, u, v
            gradients.append(gradient)
        raise AssertionError(f"No transverse pair at original label {label}")


def cell(index, depth):
    """Exact dyadic midpoint and radius of this closed subinterval of [-1,1]."""
    n = 1 << depth
    return arb(fmpq(2*index+1-n, n), fmpq(1, n))


def verify(squared=None):
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    proof = Certificate(squared)
    neighborhoods = [[] for _ in range(3)]
    for label in range(12):
        which, u, v = proof.isolated_original(label)
        neighborhoods[which].append((label, u, v))
    print("Certified transverse isolation at each of the twelve original points.", flush=True)
    counts = Counter()
    local = Counter()
    deepest = 0

    def cover(which, i, j, depth):
        nonlocal deepest
        deepest = max(deepest, depth)
        counts["nodes"] += 1
        u, v = cell(i, depth), cell(j, depth)
        for label, a, b in neighborhoods[which]:
            if a.contains(u) and b.contains(v):
                local[label] += 1
                return
        values, z_squared = proof.moving_scores(which, u, v)
        if proof.regular_window(values, z_squared):
            counts["regular"] += 1
            return
        assert depth < 25, f"Unresolved box {(which, i, j, depth)}"
        for a, b in product((0, 1), repeat=2):
            cover(which, 2*i+a, 2*j+b, depth+1)

    for chart in range(3):
        cover(chart, 0, 0, 0)
        print(f"Completed projective chart {chart}.", flush=True)
    local_count = sum(local.values())
    assert set(local) == set(range(12))
    assert 4*(counts["regular"]+local_count) == 3*counts["nodes"]+3
    print(f'{counts["nodes"]} visited boxes, {counts["regular"]} regular leaves, '
          f'{local_count} local leaves, maximum depth {deepest}.')


def magnitude_box(squared, radius=None):
    if radius is not None:
        assert radius > 0
        uncertainty = arb(0, fmpq(radius.numerator, radius.denominator))
        squared = [x + uncertainty for x in squared]
    assert all(x > 0 for x in squared) and all(x < y for x, y in zip(squared, squared[1:]))
    for indices in combinations_with_replacement(range(6), 4):
        if max(Counter(indices).values()) <= 2:
            a, b, c, d = (squared[i] for i in indices)
            assert not (a*b*c*d).contains(1), indices
    return squared


def pasch_ratio_magnitudes(ratios):
    """Enclose the positive Pasch solution for the pairs (01), (25), (34)."""
    assert len(ratios) == 3 and all(ratio > 1 for ratio in ratios)
    sinh = [(r-1/r)/2 for r in ratios]
    cosh = [(r+1/r)/2 for r in ratios]
    coefficients = []
    for i in range(3):
        j, k = (index for index in range(3) if index != i)
        coefficients.append((exact(cosh[j]*cosh[k]), exact(cosh[i]*sinh[j]*sinh[k]/sinh[i])))

    def pair_centers(z):
        sz, cz = (z-1/z)/2, (z+1/z)/2
        result = []
        for a, b in coefficients:
            u = -a*sz-b*cz
            result.append(u+(1+u*u).sqrt())
        return result

    def below_root(z):
        point = exact(z)
        a, b, c = pair_centers(point)
        residual = a*b*c-point
        assert residual > 0 or residual < 0
        return residual > 0

    lo, hi = Fraction(1, 2), Fraction(2)
    while not below_root(lo):
        lo /= 2
    while below_root(hi):
        hi *= 2
    for _ in range(62):
        midpoint = (lo+hi)/2
        if below_root(midpoint):
            lo = midpoint
        else:
            hi = midpoint
    a, b, c = pair_centers(exact(lo).union(exact(hi)))
    r, s, t = map(exact, ratios)
    return magnitude_box([a/r, a*r, b/s, c/t, c*t, b*s])


def family_magnitudes(family, neighborhood=False):
    if family == "ivt":
        squared = six_squared_magnitudes()
    else:
        assert family == "reflection"
        from Erdos827TwelvePointCheck import BOX, TRIANGLES, certify_zero, certify_geometry
        assert set(TRIANGLES) == PASCH
        certify_zero()
        certify_geometry()
        b, c, z = [exact(lo).union(exact(hi)) for lo, hi in BOX]
        scale = z.sqrt()
        squared = [scale/c, scale/b, scale/2, 2*scale, scale*b, scale*c]
    return magnitude_box(squared, Fraction(1, 100000) if neighborhood else None)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family", choices=("ivt", "reflection"), default="ivt")
    parser.add_argument("--neighborhood", action="store_true",
                        help="allow each squared magnitude to move by 1/100000 while keeping the four Pasch scores equal")
    args = parser.parse_args()
    verify(family_magnitudes(args.family, args.neighborhood))


if __name__ == "__main__":
    main()
