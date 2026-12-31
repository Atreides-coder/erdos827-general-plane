"""Test finite transverse X limits at the imaginary edges of the Pasch curve.

Reduce the remaining guard-line limits to sixteen points in the null grid.
"""

from itertools import combinations, product

import sympy as sp

from Erdos827PaschCentralInfinity import T, base_jets, leading, truncate


U, V = sp.symbols("U V")
SIGNS = tuple(product((1, -1), repeat=4))


def factors(p):
    assert p != 0
    return {sp.Poly(f, U, V, domain=sp.QQ).monic().as_expr()
            for f, _ in sp.factor_list(p, U, V)[1]}


def signed_points(points, signs):
    return [tuple(e*z for z in point) for point, e in zip(points, signs)]


def numerator(expr):
    return sp.fraction(sp.cancel(expr))[0]


def guard_lines(points, choices=SIGNS):
    lines = set()
    for signs in choices:
        limits = [tuple(z.subs(T, 0) for z in p) for p in signed_points(points, signs)]
        for u, v in limits:
            lines.update(factors((U-u)*(V-v)))
        for (u, v), (x, y) in combinations(limits, 2):
            lines.update(factors((v-y)*(U-u)-(u-x)*(V-v)))
    return lines


def limiting_window(points, old_radii, signs, guard):
    quartets = signed_points(points, signs)
    values = {0: [], 2: []}
    for (x1, y1), (x2, y2) in combinations(quartets, 2):
        a, l = leading(x2-x1)
        b, m = leading(y2-y1)
        u, v, x, y = (z.subs(T, 0) for z in (x1, y1, x2, y2))
        den = (y-v)*(U-u)-(x-u)*(V-v)
        num = -l*m*(U-u)*(U-x)*(V-v)*(V-y)
        values[a+b].append(sp.cancel(num/den**2))

    relevant = [r-s for collection in values.values() for r, s in combinations(collection, 2)]
    relevant.extend(r-s for r in values[2] for s in old_radii)
    if 0 in relevant:
        return None
    return set.union(*(factors(numerator(r)) for r in relevant))-guard


def projected_candidates(rows):
    first = min(rows, key=len)
    candidates = []
    for factor in sorted(first, key=str):
        g = sp.Poly(0, U, domain=sp.QQ)
        for row in rows:
            if factor in row:
                continue
            value = sp.Poly(1, U, domain=sp.QQ)
            for other in row:
                resultant = sp.Poly(sp.resultant(factor, other, V), U, domain=sp.QQ)
                assert resultant
                value *= resultant.sqf_part()
            g = g.gcd(value)
            if g.degree() == 0:
                break
        assert g
        for x in g.sqf_part().all_roots():
            candidates.append((factor, x))
    return candidates


def recover_v(factor, x, rows, guard):
    domain = sp.QQ if x.is_Rational else sp.QQ.algebraic_field(x)
    def at(poly):
        return sp.Poly(poly.subs(U, x), V, domain=domain)

    g = at(factor)
    for row in rows:
        value = sp.Poly(1, V, domain=domain)
        for f in row:
            value *= at(f)
            if g:
                value %= g
        g = g.gcd(value)
        if g.degree() == 0:
            return ()
    assert g
    for line in guard:
        h = at(line)
        while (d := g.gcd(h)).degree() > 0:
            g = g.exquo(d)
        if g.degree() == 0:
            return ()
    return tuple(sp.Poly(g.as_expr(), V, extension=True).all_roots())


def old_radii(squares):
    radii = {}
    for labels in combinations(range(6), 3):
        a, b, c = (squares[i] for i in labels)
        value = truncate(6*sp.I*(1+a*b)*(1+a*c)*(1+b*c)/(4*a*b*c), 3)
        radii[labels] = next(((j, value.coeff(T, j)) for j in range(3)
                              if value.coeff(T, j)), (3, sp.Integer(0)))
    return radii


def check_candidate(x, y, points, old, stable):
    field = sp.QQ.algebraic_field(x, y)
    a, b = map(field.from_sympy, (x, y))
    zero = field.zero

    def first(jet):
        return next(((j, c) for j, c in enumerate(jet) if c), None)

    signed = {(i, e): tuple(tuple(field.from_sympy(e*z.coeff(T, j)) for j in range(3))
                            for z in p) for i, p in enumerate(points) for e in (1, -1)}

    def new_radius(s, r):
        u, v = signed[s]
        x, y = signed[r]
        du = tuple(j-i for i, j in zip(u, x))
        dv = tuple(j-i for i, j in zip(v, y))
        f, g = first(du), first(dv)
        if f is None or g is None:
            return None
        j, l = f
        k, m = g
        d = min(j, k)
        area = dv[d]*(a-u[0])-du[d]*(b-v[0])
        num = (a-u[0])*(a-x[0])*(b-v[0])*(b-y[0])
        if area == zero or num == zero:
            return None
        return j+k-2*d, -l*m*num/(area*area)

    def old_terms(labels):
        return {(j, field.from_sympy(r))
                for j, r in (old[tuple(sorted(l))] for l in combinations(labels, 3))}

    for labels in combinations(range(6), 4):
        old_values = old_terms(labels)
        for signs in SIGNS:
            terms = [new_radius(p, q) for p, q in combinations(zip(labels, signs), 2)]
            if None in terms or len(set(terms)) != 6:
                continue
            if any(j >= 3 for j, _ in terms) or set(terms) & old_values:
                continue
            return "good window", labels, signs

    # Replace the stable representative of the missing corner with the moving
    # anchor. The two windows have the same limiting cross-edge radii.
    moving = next(j for j, point in enumerate(points)
                  if any(z.coeff(T, 1) for z in point))
    corner = next(i for i, j in enumerate(stable)
                  if all((u-v).subs(T, 0) == 0 for u, v in zip(points[j], points[moving])))
    replaced = tuple(moving if i == corner else label for i, label in enumerate(stable))
    edges = tuple(combinations(range(4), 2))

    def sole_cross_collision(labels, signs):
        values = [new_radius((labels[i], signs[i]), (labels[j], signs[j])) for i, j in edges]
        if None in values or set(values) & old_terms(labels):
            return None
        equals = [(e, f) for e, f in combinations(range(6), 2) if values[e] == values[f]]
        if len(equals) != 1 or values[equals[0][0]][0] != 0:
            return None
        return equals[0]

    for signs in SIGNS:
        comparison = sole_cross_collision(stable, signs)
        if comparison is None or comparison != sole_cross_collision(replaced, signs):
            continue
        changed = [edge for edge in (edges[i] for i in comparison) if corner in edge]
        if len(changed) != 1:
            continue
        i, j = changed[0]
        u, v = signed[replaced[i], signs[i]]
        x, y = signed[replaced[j], signs[j]]
        du, dv = x[0]-u[0], y[0]-v[0]
        pu, pv = x[1]-u[1], y[1]-v[1]
        area = dv*(a-u[0])-du*(b-v[0])
        area_prime = pv*(a-u[0])-dv*u[1]-pu*(b-v[0])+du*v[1]
        log_derivative = (pu/du+pv/dv-u[1]/(a-u[0])-x[1]/(a-x[0])
                          -v[1]/(b-v[0])-y[1]/(b-y[0])-2*area_prime/area)
        if log_derivative != zero:
            return "replacement", stable, replaced, comparison
    return None


def check_guard(points, old_stable, lines):
    """Restrict to each guard line, retaining intersections where a window degenerates."""
    local = [(signs, guard_lines(points, (signs,))) for signs in SIGNS]
    rows = [(guard, row) for signs, guard in local
            if (row := limiting_window(points, old_stable, signs, guard)) is not None]
    candidates = set()
    for line in sorted(lines, key=str):
        eliminated, remaining = (U, V) if line.has(U) else (V, U)
        substitution = {eliminated: sp.solve(line, eliminated)[0]}
        g = sp.Poly(0, remaining, domain=sp.QQ)
        for guard, row in rows:
            if line in guard:
                continue
            value = sp.Poly(1, remaining, domain=sp.QQ)
            for f in row | guard:
                restricted = sp.Poly(f.subs(substitution).expand(), remaining, domain=sp.QQ)
                value *= restricted.sqf_part()
            g = g.gcd(value)
            if g.degree() == 0:
                break
        assert g
        for point in g.sqf_part().all_roots():
            x, y = (sp.sympify(z.subs(substitution)).subs(remaining, point) for z in (U, V))
            candidates.add((x, y))
    return candidates


def check_branch(sigma, tau):
    guard_labels, all_points, squares = base_jets(sigma, tau)
    stable_points = [all_points[i] for i in guard_labels]
    old = old_radii(squares)
    old_stable = {old[tuple(sorted(labels))][1] for labels in combinations(guard_labels, 3)}
    guard = guard_lines(stable_points)
    rows = [row for signs in SIGNS
            if (row := limiting_window(stable_points, old_stable, signs, guard)) is not None]
    selected = {(x, y) for f, x in projected_candidates(rows)
                for y in recover_v(f, x, rows, guard)}
    assert {(sp.expand(x*x), sp.expand(y*y)) for x, y in selected} == {
        (13, 37), (-3, 21), (4, 28)}
    survivors = []
    moves = 0
    for x, y in sorted(selected, key=str):
        reason = check_candidate(x, y, all_points, old, guard_labels)
        if reason is None:
            survivors.append((x, y))
        elif reason[0] == "replacement":
            moves += 1
    on_guard = check_guard(stable_points, old_stable, guard)
    squares = {(a, b) for a, b in product((1, 25), (25, 49))}
    squares |= {(1, 37), (25, 37), (13, 25), (13, 49)}
    expected = {(s*sp.sqrt(a), t*sp.sqrt(b)) for a, b in squares
                for s, t in product((1, -1), repeat=2)}
    assert on_guard == expected
    unresolved = [p for p in sorted(on_guard, key=str)
                  if check_candidate(*p, all_points, old, guard_labels) is None]
    assert set(unresolved) == set(product((-5, -1, 1, 5), (-7, -5, 5, 7)))
    print(f"({sigma}, {tau}): {len(on_guard)} guard-line candidates, "
          f"{len(unresolved)} still unresolved.", flush=True)
    print(unresolved, flush=True)
    assert len(selected) == 12 and moves == 8
    print(f"({sigma}, {tau}): {len(guard)} guard lines; "
          f"{len(selected)} points off them, all excluded ({moves} by replacement).", flush=True)
    return survivors


if __name__ == "__main__":
    assert __debug__
    for sigma, tau in product((1, -1), repeat=2):
        assert not check_branch(sigma, tau)
