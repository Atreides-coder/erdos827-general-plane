"""Exact arithmetic for the (2, 3) Pasch centre slice.

Replay with python-flint, SymPy, and assertions enabled. The curve-wide
candidate divisor is defined by the two signed sums' homogeneous resultant in the
companion proof note. This program certifies its nonvanishing, the complete
vertical fibre r=17, and the equations of the recovery and projective edges.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import prod
from unittest.mock import patch

from flint import fmpz_mpoly_ctx, fq_default_ctx, fq_default_poly_ctx, nmod_mpoly_ctx, nmod_poly

from Erdos827IsoscelesPaschComponent import windows
import Erdos827PaschFamilyProjection as projection
from Erdos827PaschFamilyProjection import dot, sub
from Erdos827PaschGapPolynomial import centre_polynomial


PRIME = 10007
CORE = (1, 2, 3, 5)
ELIMINATING_QUARTETS = ((0, 1, 2, 3), (2, 3, 4, 5))
BLOCKS = ((0, 1), (2, 5), (3, 4))
PASCH = ((0, 2, 4), (0, 3, 5), (1, 2, 3), (1, 4, 5))
PAIRS = ((1, 2), (0, 2), (0, 1))


def recover(rho, z):
    shifts = []
    for i, (j, k) in enumerate(PAIRS):
        a = (rho[j]+1/rho[j])*(rho[k]+1/rho[k])/4
        b = (rho[i]**2+1)/(rho[i]**2-1)*(rho[j]-1/rho[j])*(rho[k]-1/rho[k])/4
        shifts.append(-a*(z-1/z)-b*(z+1/z))

    l = z+1/z
    means = []
    for i, (j, k) in enumerate(PAIRS):
        s, v, w = shifts[i], shifts[j], shifts[k]
        h = l*(s*(1/z-z)-v*w)
        b = l*l+z*z*s*s+z*s*v*w-v*v-w*w-4
        assert h
        means.append(-b/h)
    assert prod(means) == z
    assert all(w*w-s*w-1 == 0 for s, w in zip(shifts, means))
    return tuple(means)


def mean_shift_fractions(rho, z):
    n = []
    d = []
    for i, (j, k) in enumerate(PAIRS):
        a = (rho[j]**2+1)*(rho[k]**2+1)*(rho[i]**2-1)
        b = (rho[j]**2-1)*(rho[k]**2-1)*(rho[i]**2+1)
        n.append(-a*(z*z-1)-b*(z*z+1))
        d.append(4*z*rho[j]*rho[k]*(rho[i]**2-1))
    return n, d


def recover_pole_numerators(rho, z):
    n, d = mean_shift_fractions(rho, z)
    for i, (j, k) in enumerate(PAIRS):
        yield (z*z+1)*((1-z*z)*n[i]*d[j]*d[k]-z*n[j]*n[k]*d[i])


def window_value(terms):
    return prod((polynomial for polynomial, _ in terms), start=projection.RING.one())


def no_common_root(xyz, old_windows, seed):
    quartets, data = zip(*old_windows)
    gcd = projection.RING.zero()
    finds_full_degree = False
    with patch.object(projection, "QUARTETS", quartets):
        for terms in windows(xyz, data, seed, map_degree=2):
            finds_full_degree |= all(p.degree() == degree for p, degree in terms)
            if gcd.degree() != 0 or not gcd:
                gcd = gcd.gcd(window_value(terms))
    return finds_full_degree and gcd.degree() == 0


def check_two_sums(xyz, old_windows, seed):
    selected = dict(old_windows)
    sums = []
    for quartet in ELIMINATING_QUARTETS:
        with patch.object(projection, "QUARTETS", (quartet,)):
            polynomials = [window_value(terms)
                           for terms in windows(xyz, (selected[quartet],), seed, map_degree=2)]
        assert len(polynomials) == 16
        sums.append(sum(polynomials, projection.RING.zero()))
    bound = 180 if seed is None else 120
    assert max(polynomial.degree() for polynomial in sums) == bound
    assert sums[0].gcd(sums[1]).degree() == 0


def check_windows(field, rho, means, *, check_eliminant=False):
    squares = [None]*6
    for (lo, hi), w, r in zip(BLOCKS, means, rho):
        squares[lo], squares[hi] = w/r, w*r
    assert all(squares[i] != squares[j] for i, j in combinations(range(6), 2))
    for labels in combinations_with_replacement(range(6), 4):
        if max(labels.count(i) for i in labels) <= 2:
            assert prod(squares[i] for i in labels) != 1
    roots = [v.sqrt() for v in squares]

    def point(i, sign):
        t = sign*roots[i]
        return t, 1/t

    def radius(labels):
        a, b, c = (squares[i] for i in labels)
        return (1+a*b)*(1+a*c)*(1+b*c)/(4*a*b*c)

    assert len({str(radius(labels)) for labels in PASCH}) == 1
    good_quartets = tuple(quartet for quartet in projection.QUARTETS
                          if len({str(radius(labels)) for labels in combinations(quartet, 3)}) == 4)
    assert len(good_quartets) == 15 and CORE in good_quartets
    ring = fq_default_poly_ctx(field)
    with patch.multiple(projection, FIELD=field, RING=ring, T=ring.gen(),
                        point=point, radius_squared=radius):
        data = [(quartet, (tuple(projection.circles(quartet)), tuple(projection.coedges(quartet))))
                for quartet in good_quartets]
        coedges = circles = 0
        for support, a, b, c, coeff in projection.coedges(CORE):
            assert dot(sub(a, b), sub(a, b)) != dot(sub(a, c), sub(a, c))
            xyz = projection.coedge_projection(a, b, c, coeff)
            assert no_common_root(xyz, data, None), support
            if check_eliminant:
                check_two_sums(xyz, data, None)
            coedges += 1
        for support, a, b, r in projection.circles(CORE):
            assert dot(sub(a, b), sub(a, b))
            for center in projection.circle_centers(a, b, r):
                seed = center, dot(center, center)-r
                xyz = projection.circle_projection(a, center)
                assert no_common_root(xyz, data, seed), support
                if check_eliminant:
                    check_two_sums(xyz, data, seed)
                circles += 1
        assert (coedges, circles) == (96, 96)


def check_slice():
    ring = nmod_mpoly_ctx.get(("r", "z"), PRIME)
    r, z = ring.gens()
    rho = ring.constant(2), ring.constant(3), r
    old = centre_polynomial(rho, z)
    _, factors = old.factor()
    assert old.degrees() == (16, 12) and len(factors) == 1 and factors[0][1] == 1
    pieces = old.subs({"r": 17}).factor()[1]
    assert sorted((f.degrees()[1], m) for f, m in pieces) == [
        (1, 1), (1, 1), (2, 1), (2, 1), (6, 1)]
    found_sample = False
    for factor, _ in pieces:
        degree = factor.degrees()[1]
        field = fq_default_ctx(PRIME, 4*degree, "v", fq_type="FQ_NMOD")
        univariate = fq_default_poly_ctx(field)
        coeff = factor.to_dict()
        polynomial = univariate([coeff.get((0, i), 0) for i in range(degree+1)])
        algebraic_roots = polynomial.roots()
        assert len(algebraic_roots) == degree
        root = algebraic_roots[0][0]
        gaps = tuple(field(x) for x in (2, 3, 17))
        means = recover(gaps, root)
        check_windows(field, gaps, means, check_eliminant=(root == field(4016)))
        if root == field(4016):
            assert means == tuple(field(x) for x in (6295, 8004, 7328))
            found_sample = True
        print(f"{factor}: all {degree} conjugates cleared on all 192 seed sheets.", flush=True)
    assert found_sample
    print("At the supplied sample the two signed sums have nonzero homogeneous resultant on all seeds.")

    poles = ring.constant(1)
    for h in recover_pole_numerators(rho, z):
        result = old.resultant(h, "z")
        assert result and result.degrees()[1] == 0
        poles *= result
    _, factors = poles.factor()
    old_domain_exclusions = (r, r-1, r+1)
    pole_support = prod(f for f, _ in factors
                        if not any(not g % f for g in old_domain_exclusions))
    assert len(factors) == 35 and pole_support.degrees() == (52, 0)
    print("Affine poles lie above the roots of", pole_support.factor()[1])


def check_imaginary_poles():
    ring = nmod_mpoly_ctx.get(("r", "z"), PRIME)
    r, z = ring.gens()
    old = centre_polynomial((ring.constant(2), ring.constant(3), r), z)
    _, factors = (old % (z*z+1)).factor()
    assert {str(f): m for f, m in factors} == {
        str(r*r+1757): 2, str(r*r+8361): 2, str(r+1): 4, str(r-1): 4}
    field = fq_default_ctx(PRIME, 8, "v", fq_type="FQ_NMOD")
    univariate = fq_default_poly_ctx(field)
    total = 0
    for imaginary, _ in univariate([1, 0, 1]).roots():
        for constant in (1757, 8361):
            for r0, _ in univariate([constant, 0, 1]).roots():
                rho = field(2), field(3), r0
                shifts = [-(rho[j]+1/rho[j])*(rho[k]+1/rho[k])*(imaginary-1/imaginary)/4
                          for j, k in PAIRS]
                roots = [tuple(root for root, _ in univariate([-1, -s, 1]).roots())
                         for s in shifts]
                assert [len(values) for values in roots] == [2, 2, 2]
                means_list = [means for means in product(*roots) if prod(means) == imaginary]
                assert len(means_list) == 2
                for means in means_list:
                    check_windows(field, rho, means)
                    total += 1
                print(f"Recovery pole at r^2={-constant % PRIME}, Z^2=-1: both lifts cleared.",
                      flush=True)
    assert total == 16


def check_edges():
    ring = fmpz_mpoly_ctx.get(("r", "z"))
    r, z = ring.gens()
    old = centre_polynomial((ring.constant(2), ring.constant(3), r), z)
    line = old.subs({"r": 1})
    c = line.to_dict()[0, 2]
    assert c and line == c*z*z*(z*z+1)**4
    assert old.subs({"r": -1}) == line
    print(f"Characteristic zero: P(1,Z)=P(-1,Z)={c} Z^2 (Z^2+1)^4.")
    imaginary_section = -89060441849856*(625*r**4-674*r*r+625)**2*(r*r-1)**4
    assert old % (z*z+1) == imaginary_section
    assert old.subs({"r": 17}).degrees() == (0, 12)

    coefficients = old.to_dict()
    for edge, next_z, leading in ((0, 2, Fraction(12, 25)),
                                  (12, 10, Fraction(-12, 25))):
        derivative = sum(i*value for (i, j), value in coefficients.items() if j == edge)
        value = sum(value for (_, j), value in coefficients.items() if j == next_z)
        assert Fraction(-int(value), int(derivative)) == leading

    mod_ring = nmod_mpoly_ctx.get(("r", "z"), PRIME)
    rr, zz = mod_ring.gens()
    gaps = (mod_ring.constant(2), mod_ring.constant(3), rr)
    reduced_old = centre_polynomial(gaps, zz)
    numerators, denominators = mean_shift_fractions(gaps, zz)

    def face(polynomial, axis, upper):
        terms = polynomial.to_dict()
        height = (max if upper else min)(powers[axis] for powers in terms)
        data = {powers[1-axis]: v for powers, v in terms.items() if powers[axis] == height}
        return height, nmod_poly([data.get(j, 0) for j in range(max(data)+1)], PRIME)

    for axis, edge_degree in ((0, 12), (1, 16)):
        for upper in (False, True):
            _, edge = face(reduced_old, axis, upper)
            assert edge[0] and edge.degree() == edge_degree
            assert edge.gcd(edge.derivative()).degree() == 0
            for i, (n, d) in enumerate(zip(numerators, denominators)):
                np, nf = face(n, axis, upper)
                dp, df = face(d, axis, upper)
                assert edge.gcd(nf).degree() == 0
                margin = np-dp if not upper else dp-np
                assert margin == (0 if axis == 0 and i == 2 else -1)
                if axis == 0:
                    assert edge.gcd(df).degree() == 0
                    if i == 2:
                        assert edge.gcd(nf*nf+4*df*df).degree() == 0
                elif i == 2:
                    assert edge.gcd(df).degree() == 2
                else:
                    assert edge.gcd(df).degree() == 0
    print("All four old projective edges are simple, with mean valuations certified.")


def check_boundary_jet():
    from sympy import I, Rational, Symbol, expand, series

    t = Symbol("t")

    def cut(expression, order):
        return expand(series(expression, t, 0, order).removeO())

    z = I*(1+t-Rational(35, 12)*t*t)
    rho = (Rational(2), Rational(3), 1+t)
    means = (-3*I*(1+Rational(35, 12)*t*t),
             -2*I*(1+Rational(35, 12)*t*t),
             -I/6*(1+t-Rational(35, 4)*t*t))
    assert cut(prod(means)-z, 3) == 0
    for i, (j, k) in enumerate(PAIRS):
        a = (rho[j]+1/rho[j])*(rho[k]+1/rho[k])/4
        b = (rho[i]**2+1)/(rho[i]**2-1)*(rho[j]-1/rho[j])*(rho[k]-1/rho[k])/4
        residue = means[i]-1/means[i]+a*(z-1/z)+b*(z+1/z)
        assert cut(residue, 2 if i == 2 else 3) == 0

    q = [None]*6
    for (lo, hi), w, r in zip(BLOCKS, means, rho):
        q[lo], q[hi] = cut(w/r, 3), cut(w*r, 3)

    def radius(labels):
        a, b, c = (q[i] for i in labels)
        return (1+a*b)*(1+a*c)*(1+b*c)/(4*a*b*c)

    assert cut(1+1/(q[0]*q[2]), 3) == Rational(35, 6)*t*t
    assert cut(radius((0, 1, 3)), 3) == 35*I*t*t/6
    assert cut(1+1/(q[3]*q[5]), 3) == -Rational(35, 6)*t*t
    assert cut(radius((2, 4, 5)), 2) == -2*I*t
    print("Characteristic-zero leading orders checked for both collapsing circle witnesses.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_edges()
    check_boundary_jet()
    check_slice()
    check_imaginary_poles()
