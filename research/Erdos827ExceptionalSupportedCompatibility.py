"""Bound all planar extensions of B with an extra point on xy=1.

All coordinates for the planar computations are scaled by six. Resultants and
exact real-root identifiers cover the curves. Arb is only used to discard
impossible comparisons or to identify an already certified root.
Requires python-flint 0.9.0 and the adjacent Erdős 827 certificates.
"""
from functools import cache
from itertools import combinations
from math import prod

from flint import arb, ctx, fmpq_poly, fmpz_mpoly_ctx, fmpz_poly

import Erdos827ExceptionalBaseOnCurve as curve
import Erdos827ExceptionalFifth as base
import Erdos827ExceptionalIsolatedOnCurve as outside
from Erdos827ExceptionalIsolated import possible_collision
from Erdos827ExceptionalSixth import SPECIAL

RING = fmpz_mpoly_ctx.get(("X", "Y", "T"))
X, Y, T = RING.gens()
TRIPLES = tuple(combinations(range(5), 3))
HOMOGENEOUS = [tuple(map(RING.constant, (*p, 1))) for p in base.FIXED]
HOMOGENEOUS += [(6*T*T, 6, T), (X, Y, 1)]


def distance_numerator(p, q):
    return sum((p[i]*q[2]-q[i]*p[2])**2 for i in (0, 1))


def determinant(p, q, r):
    a,b,c = p
    d,e,f = q
    g,h,i = r
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


@cache
def radius(ids):
    a,b,c = (HOMOGENEOUS[i] for i in ids)
    num = distance_numerator(a,b)*distance_numerator(b,c)*distance_numerator(a,c)
    den = (determinant(a,b,c)*a[2]*b[2]*c[2])**2
    g = num.gcd(den)
    return num//g, den//g


def coefficients(poly):
    return tuple(map(int, poly.coeffs()))


@cache
def norms(parameter, triple):
    m = sum(c*T**i for i,c in enumerate(parameter))
    comparisons = {}
    triangles = tuple(combinations((*triple, 5, 6), 3))
    for first, second in combinations(triangles, 2):
        a,b = radius(first)
        c,d = radius(second)
        g = (a*d-b*c).resultant(m, 2)
        if not g:
            return None
        g //= g.content()
        comparisons[str(g)] = g
    return tuple(comparisons.values())


def factors_of_support():
    good, _ = base.check_fixed()
    groups = [base.alternatives(s, base.forbidden()) for s in good]
    common = set(groups[0]) & set(groups[1])
    assert len(common) == 14
    return [sum(int(c)*X**i*Y**j for (i,j),c in groups[0][k].terms())
            for k in sorted(common)]


def root_pairs(f, g):
    def project(eliminated):
        res = f.resultant(g, eliminated)
        assert res
        deg = res.degrees()[1-eliminated]
        terms = res.to_dict()
        out = [0]*(deg+1)
        for (i,j,k), value in terms.items():
            assert k == 0 and (i, j)[eliminated] == 0
            out[(i,j)[1-eliminated]] = int(value)
        for h, _ in fmpz_poly(out).factor()[1]:
            coeffs = coefficients(h)
            for nth, (ball, _) in enumerate(outside.roots(coeffs)):
                yield (coeffs, nth), ball

    xs, ys = list(project(1)), list(project(0))
    for (xid,x) in xs:
        for (yid,y) in ys:
            if all(sum((int(c)*x**int(i)*y**int(j) for (i,j,k),c in poly.terms()),
                       arb(0)).contains(0) for poly in (f,g)):
                yield (xid,yid), (x,y)


def covers(q, parameter, modulus, support, fixed):
    v = fmpq_poly([0,1]) % modulus
    one, inv, _ = v.xgcd(modulus)
    assert one == 1
    assert parameter == tuple(map(int, modulus.coeffs()))
    old = [(arb(x), arb(y), fmpq_poly([x]), fmpq_poly([y])) for x,y in (*base.FIXED,*SPECIAL)]
    old += [(s*q[0],s*q[1],s*6*v,s*6*inv) for s in (-1,1)]
    windows = tuple(combinations(fixed + (q,), 4))
    candidates = {}
    used_windows = set()
    for f in support:
        for triple in TRIPLES:
            r = norms(parameter, triple)
            if r is not None and all(g % f for g in r):
                used_windows.add(triple)
                break
        else:
            raise RuntimeError(f"Some candidate may move on {f}")
        for g in r:
            for (xid,yid), (x,y) in root_pairs(f,g):
                if (xid,yid) in candidates:
                    continue
                if any(outside.same_root(x,xid[0],a,aa,modulus)
                       and outside.same_root(y,yid[0],b,bb,modulus) for a,b,aa,bb in old):
                    continue
                if all(possible_collision((*s,(x,y))) for s in windows):
                    candidates[(xid,yid)] = (x,y)
    return [*candidates.values(), (-q[0], -q[1])], len(used_windows)


def clique_layers(pool, fixed):
    triples = list(combinations(fixed, 3))
    neighbors = [set() for _ in pool]
    for i,j in combinations(range(len(pool)), 2):
        if all(possible_collision((*s,pool[i],pool[j])) for s in triples):
            neighbors[i].add(j)
    layer = [(i,) for i in range(len(pool))]
    while layer:
        yield layer
        layer = [(*ids,j) for ids in layer for j in neighbors[ids[-1]]
                 if all(j in neighbors[i] for i in ids[:-1])]


def admissible_parameters():
    prohibited = set(curve.BASE) | curve.EXCEPTIONAL | {
        1/prod(s) for s in combinations(curve.BASE, 3)}
    z = fmpz_poly([0,1])
    for w,h in curve.projected_weights():
        rational = curve.rational_sqrt(h)
        factors = fmpz_poly(list(h))(z*z).factor()[1]
        for sign in (-1,1):
            if rational is not None and sign*rational in prohibited:
                continue
            t = sign*w.sqrt()
            matches = [f for f,_ in factors
                       if any(r.overlaps(t) for r,_ in outside.roots(coefficients(f)))]
            assert len(matches) == 1
            yield t, matches[0]


def main():
    if not __debug__:
        raise RuntimeError("This certificate requires assertions")
    ctx.prec = 240
    support = factors_of_support()
    fixed = tuple(tuple(map(arb,p)) for p in base.FIXED)
    upper = []
    for i, (t, m) in enumerate(admissible_parameters()):
        q = 6*t,6/t
        if m.degree() == 1:
            # The four rational cases have their own tighter independent certificate.
            continue
        pool, windows = covers(q, coefficients(m), fmpq_poly(m.coeffs()), support, fixed)
        counts = [len(layer) for layer in clique_layers(pool, fixed + (q,))]
        upper.append(len(counts))
        print(i, str(t)[:18], windows, counts, flush=True)
    assert len(upper) == 30 and max(upper) == 2
    print("最多只能在六锚之外再加", max(upper), "点。")


if __name__ == "__main__":
    main()
