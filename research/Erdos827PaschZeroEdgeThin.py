"""Thin bounded limits and comparable nonisotropic infinity on the zero corner."""

from functools import reduce
from itertools import combinations, product

import sympy as sp

from Erdos827PaschZeroEdge import FIELD, HEIGHTS, all_roots


X, K = sp.symbols("x k")
SIGNS = tuple(product((1, -1), repeat=4))
EDGES = tuple(combinations(range(4), 2))
TRIANGLES = tuple(combinations(range(4), 3))
OPPOSITE = (((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2)))


def poly(value, variable=X):
    return sp.Poly(value, variable, domain=FIELD)


def factors(value, first=X, second=K):
    p = sp.Poly(value, first, second, domain=FIELD)
    assert p
    return {f.monic().as_expr() for f, _ in p.factor_list()[1]}


def signed(signs):
    return tuple(a*s for a, s in zip(HEIGHTS, signs))


def bounded_window(signs):
    pts = signed(signs)
    num = {(i,j):pts[i]*pts[j]*(X-pts[i])*(X-pts[j]) for i,j in EDGES}
    den = {(i,j):pts[i]*pts[j]*K+X-pts[i]-pts[j] for i,j in EDGES}
    row = set()
    for p in EDGES:
        for i in p:
            old = sp.prod(pts[j] for j in range(4) if j == i or j not in p)
            for sign in (-1, 1):
                row.update(factors(num[p]+sign*old*den[p]))
    for p,q in combinations(EDGES,2):
        common = set(p)&set(q)
        for sign in (-1,1):
            value = num[p]*den[q]+sign*num[q]*den[p]
            if common:
                # This is the limit of canceling the common squared distance
                # to the shared old vertex in the squared-radius equality.
                value = sp.cancel(value/(X-pts[next(iter(common))]))
            row.update(factors(value))
    return row


def project(rows, first=X, second=K):
    parts = {f:(poly(f.coeff(second,0), first),poly(f.coeff(second,1), first))
             for row in rows for f in row}
    assert all(sp.degree(f,second) <= 1 for f in parts)

    def resultant(f,g):
        a,b = parts[f]
        c,d = parts[g]
        return b*c-a*d if b or d else a.gcd(c)

    for f in sorted(rows[0],key=str):
        possible = {parts[f][0].monic()} if not parts[f][1] else None
        for row in rows:
            if f in row:
                continue
            if possible is None:
                possible = set()
                for g in row:
                    p = resultant(f,g)
                    assert p
                    possible.update(h.monic() for h,_ in p.factor_list()[1])
            else:
                possible = {h for h in possible if any(not resultant(f,g)%h for g in row)}
            if not possible:
                break
        assert possible is not None
        for h in sorted(possible,key=str):
            yield f,h


def common_points(rows, first=X, second=K, omit_zero=False):
    points = set()
    for f,projected in project(rows,first,second):
        for x in all_roots(projected):
            if omit_zero and not x:
                continue
            try:
                FIELD.from_sympy(x)
                domain = FIELD
            except sp.polys.polyerrors.CoercionFailed:
                domain = sp.QQ.algebraic_field(sp.sqrt(2),x)
            def at(g):
                return sp.Poly(g.subs(first,x),second,domain=domain)
            possible = at(f)
            for row in rows:
                remaining = at(sp.S.One)
                for g in row:
                    remaining *= at(g)
                    if possible:
                        remaining %= possible
                    if not remaining:
                        break
                possible = possible.gcd(remaining)
                if possible.degree() == 0:
                    break
            for slope in all_roots(possible):
                points.add((sp.simplify(x),sp.simplify(slope)))
    return points


def check_bounded():
    rows = tuple(bounded_window(signs) for signs in SIGNS)
    assert len(rows) == 16 and all(len(row) == 46 for row in rows)
    points = common_points(rows)
    ratios = {}
    q = tuple(a*a for a in HEIGHTS)
    for i,j in EDGES:
        c,d = (k for k in range(4) if k not in (i,j))
        ratios[q[c]*q[d]/q[j]] = (i,j,(i,c,d))
        ratios[q[c]*q[d]/q[i]] = (j,i,(j,c,d))
    assert len(ratios) == 12
    expected = {(sign*sp.sqrt(r),sign/sp.sqrt(r)) for r in ratios for sign in (-1,1)}
    assert points == expected and len(points) == 24
    assert len({a*b for a,b in combinations(q,2)}) == 6
    for x,slope in points:
        assert all(x != a for signs in SIGNS for a in signed(signs))
        for signs in SIGNS:
            # No simultaneous denominator-zero point was deleted in elimination.
            assert all(sp.simplify(a*b*slope+x-a-b) != 0
                       for a,b in combinations(signed(signs),2))
    print("All 24 bounded candidates have x*k=1 and a unique one-vertex collision.",
          flush=True)
    print("Squared x-coordinates:", sorted(ratios), flush=True)


def diagonal_values(pts):
    out = set()
    for (a,b),(c,d) in OPPOSITE:
        x,y,u,v = (pts[j] for j in (a,b,c,d))
        out.add(sp.simplify((u+v-x-y)/(1/(x*y)-1/(u*v))))
    return out


def check_comparable_infinity():
    assert len({a+b for a,b in combinations(HEIGHTS,2)}) == 6
    pts = tuple(signed(signs) for signs in SIGNS)
    values = tuple(diagonal_values(p) for p in pts)
    assert not reduce(set.intersection,values)
    possible = {e*sp.prod(a) for a in combinations(HEIGHTS,3) for e in (-1,1)}
    for q in possible:
        metric = [{sp.simplify(a+b+q/(a*b)) for a,b in combinations(p,2)}
                  for p,diag in zip(pts,values) if q not in diag]
        assert any(a.isdisjoint(b) for a,b in combinations(metric,2))
    print("All comparable, nonisotropic projective directions are excluded.",
          flush=True)


if __name__ == "__main__":
    assert __debug__
    check_bounded()
    check_comparable_infinity()
