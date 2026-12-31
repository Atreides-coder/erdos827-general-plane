"""Lift and eliminate a supplement from circle and common-edge equations."""

from itertools import combinations, product

import sympy as sp


T, v = sp.symbols("T v", real=True)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def rotate(a):
    return -a[1], a[0]


def common_edge_row(a, b, c):
    """Coefficients on (x²-y², 2xy, x, y, 1) for R(q,a,b)=R(q,a,c)."""
    ab = tuple(x - y for x, y in zip(a, b))
    ac = tuple(x - y for x, y in zip(a, c))
    alpha = ab[0] * ac[0] - ab[1] * ac[1]
    beta = -ab[0] * ac[1] - ab[1] * ac[0]
    sx, sy = (x + y for x, y in zip(b, c))
    px = b[0] * c[0] - b[1] * c[1]
    py = b[0] * c[1] + b[1] * c[0]
    return beta, alpha, -beta * sx - alpha * sy, -alpha * sx + beta * sy, beta * px + alpha * py


def shared_anchor_direction(anchor, first_row, second_row, direction):
    """Return the homogeneous direction cubic and the two distance equations.

    Both edge rows vanish at anchor. Along q = anchor + v * direction,
    a nonzero v must satisfy h_i * v + l_i = 0 for each returned pair.
    """
    x, y = anchor
    dx, dy = direction
    coefficients = []
    for beta, alpha, lx, ly, _ in (first_row, second_row):
        h = beta*(dx*dx - dy*dy) + 2*alpha*dx*dy
        l = (2*beta*x + 2*alpha*y + lx)*dx + (2*alpha*x - 2*beta*y + ly)*dy
        coefficients.append((h, l))
    return det(*coefficients), tuple(coefficients)


def circle_equation(q, q_norm, a, b, radius_squared):
    chord = tuple(x - y for x, y in zip(a, b))
    distance_a = q_norm + dot(a, a) - 2 * dot(q, a)
    distance_b = q_norm + dot(b, b) - 2 * dot(q, b)
    area = det(a, b) + det(q, chord)
    return dot(chord, chord) * distance_a * distance_b - 4 * radius_squared * area**2


def circle_row(a, b, radius_squared):
    """Circle equation divided by squared chord length, in the same lift as the edge row."""
    normal = a[1] - b[1], b[0] - a[0]
    h = det(a, b)
    k = 4 * sp.sympify(radius_squared) / dot(normal, normal)
    qxx = 4 * a[0] * b[0] - k * normal[0]**2
    qyy = 4 * a[1] * b[1] - k * normal[1]**2
    qxy = 4 * (a[0] * b[1] + a[1] * b[0]) - 2 * k * normal[0] * normal[1]
    t_a, t_b = T + dot(a, a), T + dot(b, b)
    linear = tuple(-2 * (t_a*y + t_b*x + k*h*n) for x, y, n in zip(a, b, normal))
    return ((qxx - qyy)/2, qxy/2, *linear, t_a*t_b - k*h*h + (qxx + qyy)*T/2)


def lifted_minor(rows):
    """Any five witness rows yield a necessary polynomial of degree at most four in T."""
    return sp.Poly(sp.Matrix(rows).det(), T, domain="EX")


def lifted_rank_four_residuals(pivot_rows, other_rows, old_differences=()):
    """Equations for an invertible pivot, retaining unspecialized old coordinates."""
    matrix = sp.Matrix([row[:4] for row in pivot_rows])
    constant = sp.Matrix([-row[4] for row in pivot_rows])
    denominator = matrix.det()
    if denominator == 0:
        raise ValueError("The pivot is identically singular")
    numerators = matrix.adjugate() * constant
    s, u, x, y = numerators
    residuals = [*old_differences, x*x - y*y - s*denominator,
                 2*x*y - u*denominator, x*x + y*y - T*denominator**2]
    residuals.extend(dot(row[:4], numerators) + row[4]*denominator for row in other_rows)
    return residuals, denominator, numerators


def lifted_rank_four(pivot_rows, other_rows, old_differences=()):
    """Find the common-root modulus after fixing the old coordinates."""
    residuals, denominator, numerators = lifted_rank_four_residuals(
        pivot_rows, other_rows, old_differences)
    gcd = sp.Poly(0, T, domain="EX")
    for residual in residuals:
        gcd = gcd.gcd(sp.Poly(residual, T, domain="EX"))
        if gcd.degree() == 0:
            break
    return gcd, denominator, numerators


def line_residuals(point, edge_rows, circles, old_differences):
    x, y = point
    lifted = x*x - y*y, 2*x*y, x, y, 1
    return [*old_differences, *(dot(row, lifted) for row in edge_rows),
            *(circle_equation(point, dot(point, point), a, b, r2) for a, b, r2 in circles)]


def affine_charts(edge_rows):
    """Eliminate the two common quadratic columns before specializing old parameters.

    Yield (nonzero coefficients, zero coefficients, affine rows). The first
    column of the first edge row is nonzero for distinct old magnitudes.
    """
    if not edge_rows:
        raise ValueError("Expected at least one common-edge row")
    pivot = edge_rows[0]
    first = pivot[0]
    reductions = [tuple(first * value - row[0] * fixed
                        for value, fixed in zip(row[1:], pivot[1:])) for row in edge_rows[1:]]
    prior = []
    for index, row in enumerate(reductions):
        second = row[0]
        affine = tuple(tuple(second * value - other[0] * fixed
                             for value, fixed in zip(other[1:], row[1:]))
                       for i, other in enumerate(reductions) if i != index)
        yield (first, second), tuple(prior), affine
        prior.append(second)
    yield (first,), tuple(prior), tuple(row[1:] for row in reductions)


def line_root_conditions(pivot, residuals):
    """Remove T from a common root with one linear or quadratic pivot.

    The returned equalities and optional nonnegative discriminant are exact
    on the chart where the pivot's leading coefficient is nonzero. If that
    coefficient vanishes, use a new chart with the specialized degree.
    """
    pivot = sp.Poly(pivot, T, domain="EX")
    if pivot.degree() not in (1, 2):
        raise ValueError("Expected a linear or quadratic pivot")
    remainders = [sp.Poly(residual, T, domain="EX").prem(pivot) for residual in residuals]
    if pivot.degree() == 1:
        return [r.nth(0) for r in remainders], None

    a, b, c = pivot.all_coeffs()
    linear = [(r.nth(1), r.nth(0)) for r in remainders]
    equalities = [a * v*v - b * u*v + c * u*u for u, v in linear]
    for i, (u, v) in enumerate(linear):
        equalities.extend(u * y - x * v for x, y in linear[:i])
    return equalities, b*b - 4*a*c


def line_system(edges, circles=(), old_differences=()):
    """Use a nonzero affine consequence of the edge equations to eliminate q.

    Return the gcd in the line parameter T and the parametrized point.
    A missing affine consequence is reported as None. A nonzero constant
    gcd rules out all candidates; the remaining roots need a geometry check.
    """
    rows = sp.Matrix([common_edge_row(*edge) for edge in edges])
    if not rows.rows:
        return None
    for relation in rows[:, :2].T.nullspace():
        a, b, c = relation.T * rows[:, 2:]
        if a == 0 and b == 0:
            if c != 0:
                return sp.Poly(1, T, domain="EX"), None
            continue
        q = (T, -(a*T + c) / b) if b != 0 else (-c/a, T)
        gcd = sp.Poly(0, T, domain="EX")
        for residual in line_residuals(q, rows.tolist(), circles, old_differences):
            gcd = gcd.gcd(sp.Poly(residual, T, domain="EX"))
            if gcd.degree() == 0:
                break
        return gcd, q
    return None


def old_radius_modulus(magnitudes, first, second, parameter):
    """The quartic for a variable positive magnitude of the first old triangle.

    All other magnitudes are held fixed. The variable may be shared by the
    second triangle or appear only in the first.
    """
    magnitudes = tuple(map(sp.sympify, magnitudes))
    shared = set(first) & set(second)
    variable = next(i for i in first if magnitudes[i] == parameter)
    if len(shared) > 1:
        raise ValueError("The old triangles cannot share an edge")

    def s(x):
        return x + 1/x

    a, b = (magnitudes[i]**2 for i in first if i != variable)
    p = a*b
    if variable in shared:
        c, d = (magnitudes[i]**2 for i in second if i != variable)
        q = c*d
        if p == q:
            return sp.Poly(1, parameter, domain="EX")
        coefficient = (s(a) + s(b) - s(c) - s(d)) / (p - q)
        constant = -1/(p*q)
    else:
        c, d, e = (magnitudes[i]**2 for i in second)
        right = s(c) + s(d) + s(e) + s(c*d*e)
        coefficient = (s(a) + s(b) - right) / (1 + p)
        constant = 1/p
    return sp.Poly(parameter**4 + coefficient*parameter**2 + constant, parameter, domain="EX")


def shared_pair_apex_modulus(a, b, c, d, parameter):
    """Old equation for three edge witnesses sharing signed anchors a and b.

    The known comparisons have apex a on (a,b,c) and apex b on (a,b,d).
    The candidate comparison uses its third old parameter as apex.
    The signed old anchor parameters come from a general-position paired set.
    """
    a, b, c, d = map(sp.sympify, (a, b, c, d))
    p, s = a*b, a+b
    t_c, t_d = c - 1/(p*c), d - 1/(p*d)
    delta_c = (a*a*b*c - 1) / (a*(b+c)) - p*t_c/s
    delta_d = (a*b*b*d - 1) / (b*(a+d)) - p*t_d/s
    slope = delta_d - delta_c
    constant = t_c*delta_d - t_d*delta_c
    return sp.Poly(slope*(parameter**2 - 1/p) - constant*parameter, parameter, domain="EX")


def antipodal_edge_lines(edges):
    """Linear constraints contributed by pairs of opposite signed witnesses."""
    keys = {(a, frozenset((b, c))) for a, b, c in edges}
    for a, b, c in edges:
        opposite_apex = tuple(-x for x in a)
        opposite_ends = frozenset(tuple(-x for x in p) for p in (b, c))
        if (opposite_apex, opposite_ends) in keys:
            yield common_edge_row(a, b, c)[2:4]


def doubled_system(a, b, radius_squared, circles=(), edges=(), old_differences=()):
    """Return a gcd in T and the data needed to recover all choices of q.

    The old anchors and squared radii are exact. The formula for q is
    v * direction, with v² = T / (radius_squared - T). Keep only roots
    0 < T < radius_squared and check general position after recovery.
    """
    denominator = 2 * det(a, b)
    if denominator == 0:
        raise ValueError("The doubled anchors must span the plane")
    direction = tuple(((dot(a, a) - T) * y - (dot(b, b) - T) * x) / denominator
                      for x, y in zip(a, b))
    remaining_norm = radius_squared - T
    quadratic = sp.Poly(dot(direction, direction) - remaining_norm, T, domain="EX").monic()
    edges = tuple(edges)
    for line in antipodal_edge_lines(edges):
        quadratic = quadratic.gcd(sp.Poly(dot(line, direction), T, domain="EX"))
    return radial_system(direction, remaining_norm, quadratic, circles, edges, old_differences)


def diagonal_system(pairs, circles=(), edges=(), old_differences=()):
    """Use two or more diagonal collisions, without prescribing their radii.

    Each signed pair supplies a direction for q at squared norm T. Keep
    positive roots, recover q in the returned direction with the two possible
    signs, and verify general position and all original comparisons.
    """
    if len(pairs) < 2:
        raise ValueError("At least two diagonal pairs are needed")
    directions = [tuple((dot(a, a) - T) * y - (dot(b, b) - T) * x
                        for x, y in zip(a, b)) for a, b in pairs]
    direction = directions[0]
    modulus = sp.Poly(0, T, domain="EX")
    for other in directions[1:]:
        modulus = modulus.gcd(sp.Poly(det(direction, other), T, domain="EX"))
    if modulus.is_zero:
        raise ValueError("The diagonal directions give no nonzero norm constraint")
    return radial_system(direction, dot(direction, direction), modulus,
                         circles, edges, old_differences)


def radial_system(direction, direction_norm, modulus, circles, edges, old_differences):
    """Reduce all equations at q = v*direction, with v² = T/direction_norm."""
    q = tuple(v * c for c in direction)
    x, y = q
    equations = [circle_equation(q, T, c, d, r2) for c, d, r2 in circles]
    for common, c, d in edges:
        equations.append(dot(common_edge_row(common, c, d), (x*x-y*y, 2*x*y, x, y, 1)))

    def reduce(equation):
        return sp.Poly(equation, T, domain="EX").rem(modulus)

    rows = []
    for equation in equations:
        coeffs = sp.Poly(equation, v)
        if coeffs.degree() > 2:
            raise ArithmeticError("Expected at most a quadratic in the direction parameter")
        even = direction_norm * coeffs.nth(0) + T * coeffs.nth(2)
        odd = direction_norm * coeffs.nth(1)
        rows.append((reduce(even), reduce(odd)))
    constraints = [reduce(difference) for difference in old_differences]
    constraints.extend(reduce(direction_norm * e.as_expr()**2 - T * o.as_expr()**2)
                       for e, o in rows)
    for index, (e, o) in enumerate(rows):
        constraints.extend((e * other_o - other_e * o).rem(modulus)
                           for other_e, other_o in rows[:index])
    gcd = modulus
    for constraint in constraints:
        gcd = gcd.gcd(constraint)
    return gcd, direction, rows


def check_three_triangle_radius_sample():
    """Separate every extra old radius tie on each positive-root branch."""
    shared = tuple(map(sp.Integer, (2, 3, 7)))
    score = sp.Integer(121)
    z = sp.Symbol("z")
    pairs = tuple(combinations(range(3), 2))
    radius_class = {(i, j, k + 3) for k, (i, j) in enumerate(pairs)}
    roots = []
    for i, j in pairs:
        a, b = shared[i], shared[j]
        p = a*b
        polynomial = sp.Poly((1 + p)*z*z + (a + 1/a + b + 1/b - score)*z + 1 + 1/p, z)
        intervals = polynomial.intervals(eps=sp.Rational(1, 10**10))
        assert len(intervals) == 2 and all(lo > 0 and count == 1 for (lo, _), count in intervals)
        roots.append(tuple(bounds for bounds, _ in intervals))

    def score_bounds(squares, triangle):
        intervals = [squares[i] for i in triangle]
        intervals.append((sp.prod(lo for lo, _ in intervals), sp.prod(hi for _, hi in intervals)))
        return (sum(lo + 1/hi for lo, hi in intervals), sum(hi + 1/lo for lo, hi in intervals))

    for choice in product(*roots):
        squares = (*((x, x) for x in shared), *choice)
        scores = {triangle: score_bounds(squares, triangle)
                  for triangle in combinations(range(6), 3)}
        for a, b in combinations(scores, 2):
            if a in radius_class and b in radius_class:
                continue
            lo_a, hi_a = scores[a]
            lo_b, hi_b = scores[b]
            assert max(lo_a - hi_b, lo_b - hi_a) > sp.Rational(1, 10000)


def check_example():
    def point(u):
        return u, 1/u

    a, b, c, d = map(point, map(sp.Rational, ("1/12", "9", "1/2", "3")))
    q = sp.Rational(61, 78), sp.Rational(-15, 26)
    t = dot(q, q)

    def radius_squared(c, d):
        area = det(tuple(x-y for x, y in zip(c, q)), tuple(x-y for x, y in zip(d, q)))
        return circle_equation(q, t, c, d, 0) / (4 * area**2)

    r2 = radius_squared(a, b)
    assert r2 == radius_squared(tuple(-x for x in a), tuple(-x for x in b))
    s2 = radius_squared(c, d)
    assert r2 != s2
    x, y = q
    lift = (x*x - y*y, 2*x*y, x, y, 1)
    assert dot(circle_row(c, d, s2), lift).subs(T, t) == 0
    assert dot(circle_row(c, d, s2 + 1), lift).subs(T, t) != 0
    rows = [circle_row(a, b, r2), circle_row(c, d, s2),
            circle_row(c, a, radius_squared(c, a)), circle_row(b, d, radius_squared(b, d)),
            circle_row(a, d, radius_squared(a, d))]
    minor = lifted_minor(rows)
    assert not minor.is_zero and 1 <= minor.degree() <= 4 and minor.eval(t) == 0
    gcd, denominator, numerators = lifted_rank_four(rows[:4], rows[4:])
    assert not gcd.is_zero and gcd.eval(t) == 0 and denominator.subs(T, t) != 0
    assert lift[:4] == tuple((item / denominator).subs(T, t) for item in numerators)
    assert lifted_rank_four(rows[:4], [*rows[4:], common_edge_row(a, c, d)])[0].eval(t) != 0
    difference = tuple(bi - ai for ai, bi in zip(rows[0], rows[1]))
    constant_rows = ((1, 0, 0, 0, -lift[0]), (0, 1, 0, 0, -lift[1]), (0, 0, 1, 0, -lift[2]))
    rest = (rows[0], *(tuple(bi - ai for ai, bi in zip(rows[0], row)) for row in rows[2:]))
    old_condition = sp.Symbol("old_condition")
    residuals, denominator, numerators = lifted_rank_four_residuals(
        (*constant_rows, difference), rest, (old_condition,))
    assert residuals[0] == old_condition
    assert 0 <= sp.Poly(denominator, T).degree() <= 1 and denominator.subs(T, t) != 0
    assert all(sp.Poly(equation, T).degree() <= 3 and equation.subs(T, t) == 0
               for equation in residuals[1:])
    assert lift[:4] == tuple((item / denominator).subs(T, t) for item in numerators)
    assert radius_squared(a, c) != radius_squared(a, d)
    gcd, direction, rows = doubled_system(a, b, r2, circles=((c, d, s2),))
    assert gcd.monic().as_expr() == T - t and t < r2
    even, odd = rows[0]
    recovered = -even.eval(t) / odd.eval(t)
    assert q == tuple(recovered * value.subs(T, t) for value in direction)
    assert doubled_system(a, b, r2, circles=((c, d, s2),), edges=((a, c, d),))[0].degree() == 0
    assert doubled_system(a, b, r2, circles=((c, d, s2),), old_differences=(1,))[0].degree() == 0
    antipodal = ((a, c, d), tuple(tuple(-x for x in p) for p in (a, c, d)))
    line = common_edge_row(a, c, d)[2:4]
    assert tuple(antipodal_edge_lines(antipodal)) == (line, tuple(-x for x in line))
    linear = sp.Poly(dot(line, direction), T)
    assert not linear.is_zero and linear.degree() <= 1
    assert doubled_system(a, b, r2, edges=antipodal)[0].degree() <= 1
    x, y = sp.symbols("x y")
    lift = x*x - y*y, 2*x*y, x, y, 1
    first = common_edge_row(a, c, d)
    second = common_edge_row(c, a, d)
    difference = sp.Poly(dot(first, lift) / first[0] - dot(second, lift) / second[0], x, y)
    assert difference.degree_list() == (1, 1)
    assert difference.as_expr() == difference.coeff_monomial(x*y) * (x*y - 1)
    gcd, parametrized = line_system(((a, b, c), (c, b, d), (b, a, d)), ((c, d, s2),))
    assert gcd.degree() == 0 and parametrized is not None
    first_row = common_edge_row(a, b, c)
    second_row = common_edge_row(b, a, d)
    cubic, coefficients = shared_anchor_direction(a, first_row, second_row, (1, T))
    assert 1 <= sp.Poly(cubic, T).degree() <= 3
    slope = (b[1] - a[1]) / (b[0] - a[0])
    assert cubic.subs(T, slope) == 0
    assert all(h.subs(T, slope)*(b[0] - a[0]) + l.subs(T, slope) == 0
               for h, l in coefficients)
    edge_rows = [common_edge_row(*edge) for edge in ((a, b, c), (c, b, d), (b, a, d))]
    charts = [rows for nonzero, zeros, rows in affine_charts(edge_rows)
              if all(nonzero) and not any(zeros)]
    assert len(charts) == 1
    for lx, ly, constant in charts[0]:
        assert sp.expand(lx * parametrized[0] + ly * parametrized[1] + constant) == 0

    r = sp.symbols("r", real=True)
    pivot = (T - 1) * (T - 2)
    conditions, discriminant = line_root_conditions(pivot, (T - 1, T**4 - 1, r - 2))
    assert discriminant == 1 and all(condition.subs(r, 2) == 0 for condition in conditions)
    assert any(condition.subs(r, 3) != 0 for condition in conditions)
    conflict, _ = line_root_conditions(pivot, (T - 1, T - 2))
    assert any(conflict)
    assert line_root_conditions(T**2 + 1, ()) == ([], -4)

    a0, b0, c0, d0 = map(sp.Rational, (1, 2, 3, -5))
    e0 = sp.symbols("e", real=True)
    def normalized_xy(apex, other, third):
        lead, xy, *_ = common_edge_row(*(point(w) for w in (apex, other, third)))
        return sp.cancel(xy / lead)
    def t_of(z):
        return z - 1/(a0*b0*z)
    points = sp.Matrix([[1, t_of(c0), normalized_xy(a0, b0, c0)],
                        [1, t_of(d0), normalized_xy(b0, a0, d0)],
                        [1, t_of(e0), normalized_xy(e0, a0, b0)]])
    apex_modulus = shared_pair_apex_modulus(a0, b0, c0, d0, e0)
    assert apex_modulus.degree() == 2
    assert sp.cancel(e0*points.det() + apex_modulus.as_expr()) == 0

    u = sp.symbols("u", positive=True)
    magnitudes = (u, *map(sp.Rational, ("1/12", "9", "1/2", "3", "5")))

    def old_score(triangle):
        a, b, c = (magnitudes[i]**2 for i in triangle)
        return (1 + a*b) * (1 + a*c) * (1 + b*c) / (a*b*c)

    first = (0, 1, 2)
    for second in ((0, 3, 4), (1, 3, 4), (3, 4, 5)):
        quartic = old_radius_modulus(magnitudes, first, second, u)
        numerator = sp.cancel(old_score(first) - old_score(second)).as_numer_denom()[0]
        assert quartic == sp.Poly(numerator, u, domain="EX").monic()

    pairs = ((point(sp.Integer(1)), point(sp.Integer(2))),
             (point(sp.Integer(3)), point(sp.Integer(5))))
    t = sp.Rational(322, 65)
    gcd, direction, _ = diagonal_system(pairs)
    assert gcd.as_expr() == (sp.Poly((T + 22)*(T - t), T).as_expr())
    d = tuple(value.subs(T, t) for value in direction)
    norm = sp.sqrt(t / dot(d, d))
    q = tuple(norm * value for value in d)
    for a, b in pairs:
        assert sp.simplify(radius_squared(a, b)
                           - radius_squared(tuple(-x for x in a), tuple(-x for x in b))) == 0
    a, c = pairs[0][0], pairs[1][0]
    s2 = sp.simplify(radius_squared(a, c))
    gcd, _, rows = diagonal_system(pairs, circles=((a, c, s2),))
    assert gcd.monic().as_expr() == T - t
    even, odd = rows[0]
    assert sp.simplify(-even.eval(t) / odd.eval(t) - norm) == 0
    assert diagonal_system(pairs, circles=((a, c, s2),), old_differences=(1,))[0].degree() == 0
    print("Exact line charts, shared real roots, lifted equations and diagonal recovery verified.")


if __name__ == "__main__":
    check_three_triangle_radius_sample()
    check_example()
