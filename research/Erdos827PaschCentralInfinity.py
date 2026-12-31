"""Characteristic-zero infinity certificate at the imaginary Pasch edges."""

from itertools import combinations, product

import sympy as sp


T = sp.Symbol("t")
LABELS = range(4)
NONISOTROPIC_SIGNS = ((1, 1, 1, 1), (1, 1, 1, -1),
                      (1, 1, -1, 1), (1, -1, 1, 1))


def truncate(expr, order):
    return sp.series(expr, T, 0, order).removeO().expand()


def base_jets(sigma, tau):
    """Return six scaled null coordinates and four stable labels."""
    i = sp.I
    a, b = sp.Integer(2), sp.Integer(3)
    rho = (a, b, 1+T)
    parity = sigma*tau
    coefficient = sigma*(b*b+1)/(b*b-1)+tau*(a*a+1)/(a*a-1)
    second = -coefficient+sp.Rational(1-parity, 2)
    z = i*(1+parity*T+second*T*T)
    w1 = -i*b**sigma*(1+coefficient*T*T)
    w2 = -i*a**tau*(1+coefficient*T*T)
    w3 = truncate(z/(w1*w2), 3)
    for index, (j, k) in enumerate(((1, 2), (0, 2), (0, 1))):
        aa = (rho[j]+1/rho[j])*(rho[k]+1/rho[k])/4
        bb = (rho[index]**2+1)/(rho[index]**2-1)*(rho[j]-1/rho[j])*(rho[k]-1/rho[k])/4
        w = (w1, w2, w3)[index]
        assert truncate(w-1/w+aa*(z-1/z)+bb*(z+1/z), 2 if index == 2 else 3) == 0

    squares = [None]*6
    for (lo, hi), w, r in zip(((0, 1), (2, 5), (3, 4)), (w1, w2, w3), rho):
        squares[lo], squares[hi] = truncate(w/r, 3), truncate(w*r, 3)
    targets = (sp.Rational(3, 2), sp.Integer(6), sp.Rational(2, 3), sp.Rational(1, 6))
    selected = tuple(next(j for j, q in enumerate(squares)
                          if i*q.subs(T, 0) == target and q.coeff(T, 1) == 0)
                     for target in targets)
    active = [squares[j] for j in selected]
    for x, y, z in combinations(active, 3):
        radius = truncate((1+x*y)*(1+x*z)*(1+y*z)/(4*x*y*z), 3)
        assert leading(radius)[0] == 2

    points = []
    for q in squares:
        x = truncate(sp.sqrt(6*i*q), 3)
        y = truncate(6/x, 3)
        points.append((x-y, x+y))
    assert [tuple(v.subs(T, 0) for v in points[j]) for j in selected] == [
        (1, 5), (5, 7), (-1, 5), (-5, 7)]
    return selected, points, squares


def anchor_jets(sigma, tau):
    selected, points, _ = base_jets(sigma, tau)
    return selected, [points[j] for j in selected]


def chord_jets(points, signs, swap=False):
    rows = [tuple(sign*x for x in (p[::-1] if swap else p))
            for p, sign in zip(points, signs)]
    return {(i, j): (rows[j][0]-rows[i][0], rows[j][1]-rows[i][1])
            for i, j in combinations(LABELS, 2)}


def leading(poly):
    for i in range(3):
        value = poly.expand().coeff(T, i)
        if value:
            return i, value
    raise ValueError("Chord jet vanishes through degree two")


def check_nonisotropic(points):
    m = sp.Symbol("m")
    gcd = sp.Poly(0, m, domain=sp.QQ)
    degrees = []
    for signs in NONISOTROPIC_SIGNS:
        factors = []
        orders = {0: [], 2: []}
        for u, v in chord_jets(points, signs).values():
            (j, a), (k, b) = leading(u), leading(v)
            den = v.subs(T, 0)-m*u.subs(T, 0)
            factors.append(den)
            orders[j+k].append((a*b, den))
        for entries in orders.values():
            factors.extend(a*d*d-c*b*b for (a, b), (c, d) in combinations(entries, 2))
        f = sp.Poly(sp.prod(factors), m, domain=sp.QQ)
        assert f
        while f.eval(0) == 0:
            f = f.exquo(sp.Poly(m, m))
        gcd = gcd.gcd(f)
        degrees.append(gcd.sqf_part().degree())
    assert degrees == [12, 4, 1, 0]
    print("Four signed windows exclude every nonisotropic direction at infinity.")


def matching_data(points, swap):
    """Check the two same-small-coordinate chords and the four cross chords."""
    doubles = (5, 7, 4, 6) if not swap else (1, 5, 2, 12)
    c0, d0, e0, e1 = doubles
    k0 = None
    for a, b in product((1, -1), repeat=2):
        signs = (a, b, a, b) if not swap else (a, b, -a, -b)
        chords = chord_jets(points, signs, swap)
        u, v = chords[0, 2]
        order, coef = leading(v)
        assert order == 2
        k = coef/u.subs(T, 0)
        if k0 is None:
            k0 = k
        assert k == k0 and k
        u, v = chords[1, 3]
        order, coef = leading(v)
        assert order == 2 and coef/u.subs(T, 0) == -k
        c, d = a*c0, b*d0
        ratios = {u.subs(T, 0)/v.subs(T, 0) for edge, (u, v) in chords.items()
                  if edge not in ((0, 2), (1, 3))}
        assert ratios == {sp.Rational(e, d-c) for e in (e0, -e0, e1, -e1)}
    return doubles


def check_finite_small_coordinate(c0, d0, e0, e1):
    h, m, invert = sp.symbols("h m invert")
    equations = []
    for a, b in product((1, -1), repeat=2):
        c, d = a*c0, b*d0
        v, w = h-c, h-d
        ratios = [sp.Rational(e, d-c) for e in (e0, -e0, e1, -e1)]
        equations.append((c, d, (
            sp.prod(m-ratio*v*w for ratio in ratios),
            v*v*(m+w)**2+w*w*(m-v)**2,
            v*v+w*w
        )))
    guard = (h*h-c0*c0)*(h*h-d0*d0)
    for index in range(3):
        polys = [eq[index] for _, _, eq in equations]
        assert list(sp.groebner([*polys, invert*guard-1], invert, m, h, domain=sp.QQ)) == [1]
        for limit in (c0, -c0, d0, -d0):
            eligible = [sp.Poly(eq[index].subs(h, limit), m, domain=sp.QQ)
                        for c, d, eq in equations if limit not in (c, d)]
            assert len(eligible) == 2 and eligible[0].gcd(eligible[1]).degree() == 0



def check_infinite_small_coordinate(points, swap, c0, d0, e0, e1):
    left = {sp.Rational(k, d0-c0) for k in (e0, -e0, e1, -e1)}
    right = {sp.Rational(k, d0+c0) for k in (e0, -e0, e1, -e1)}
    assert left.isdisjoint(right)

    signs = (1, 1, -1, 1) if swap else (1, 1, 1, -1)
    chords = chord_jets(points, signs, swap)
    a, b = chords[0, 2]
    assert leading(a)[0] == 0 and leading(b)[0] == 2
    a, b = chords[1, 3]
    assert leading(a)[0] == 2 and leading(b)[0] == 0
    ratios = [a.subs(T, 0)/b.subs(T, 0) for edge, (a, b) in chords.items()
              if edge not in ((0, 2), (1, 3))]
    assert len(set(ratios)) == 4 and all(v and v.is_finite for v in ratios)


def verify():
    for sigma, tau in product((1, -1), repeat=2):
        labels, points = anchor_jets(sigma, tau)
        check_nonisotropic(points)
        for swap in (False, True):
            data = matching_data(points, swap)
            check_finite_small_coordinate(*data)
            check_infinite_small_coordinate(points, swap, *data)
        print(f"Branch ({sigma}, {tau}), active anchors {labels}: all infinity excluded.")


if __name__ == "__main__":
    assert __debug__
    verify()
