"""Decide the 14 specified circumradii / 56 bad five-sets problem over the reals.

Run: python Erdos827EightCoreDecision.py
Dependencies: python-flint, SymPy, and Singular on PATH. Integer factorizations,
modular rejection with preserved degree, and final characteristic-zero checks.
"""
from functools import cache
from itertools import combinations, count
from math import prod
from pathlib import Path
import subprocess
import tempfile

from flint import fmpz_mpoly_ctx, fmpz_poly, nmod_poly
from sympy import Matrix, nextprime

FACES = [tuple(map(int, s)) for s in
         "014 024 026 035 056 127 134 136 167 236 247 345 457 567".split()]
GROUPS = "03467 12456 01257 01357 02357 12357".split()
COORDS = Matrix([
    [0, 0, 0, 0, 0], [1, -1, 0, 0, 0], [1, -1, 0, 1, -1], [0, 0, 0, 1, -1],
    [1, 0, -1, 0, 0], [0, 1, 0, 1, 0], [1, 0, 1, 1, -1], [2, -1, 0, 1, 0],
])


def verify_reduction():
    remainder = [q for q in combinations(range(8), 5)
                 if sum(set(f) <= set(q) for f in FACES) < 2]
    assert set(remainder) == {tuple(map(int, s)) for s in GROUPS + ["01235", "01237"]}
    assert COORDS.row(0) + COORDS.row(2) == COORDS.row(1) + COORDS.row(3)

    rows, edges = [[1] + [0]*21], []
    for i, j in combinations(range(14), 2):
        chord = set(FACES[i]) & set(FACES[j])
        if len(chord) == 2:
            s, r = sorted(chord)
            row = [0]*22
            row[8+i] = row[8+j] = 1
            row[s] = row[r] = -1
            rows.append(row)
            edges.append((i, j, s, r))
    centers = {0: Matrix([[1, 0, 0, 0, 0]])}
    while len(centers) < 14:
        before = len(centers)
        for i, j, s, r in edges:
            for source, target in ((i, j), (j, i)):
                if source in centers and target not in centers:
                    centers[target] = COORDS.row(s) + COORDS.row(r) - centers[source]
        assert len(centers) > before
    basis = COORDS.col_join(Matrix.vstack(*(centers[i] for i in range(14))))
    equations = Matrix(rows)
    assert len(edges) == 19 and equations.rank() == 17 and basis.rank() == 5
    assert (equations*basis).is_zero_matrix
    def unsigned(v):
        return min(tuple(v), tuple(-x for x in v))
    actual = {unsigned(centers[i]-COORDS.row(j)) for i, face in enumerate(FACES) for j in face}
    axes = {unsigned(Matrix.eye(5).row(i)) for i in range(5)}
    assert actual == axes | {unsigned((1, -1, s, s, -s)) for s in (1, -1)}


# Rotate A to 1. B=b, C=c, D=d, W=w, U=c+d-w (complex notation).
# t=(w-1)/b, b=B/L, w=W/L. Uppercase below denotes a numerator.
ring = fmpz_mpoly_ctx.get(("t", "c", "d"))
t, c, d = ring.gens()
one = ring.constant(1)
L, B, W = 1-t*t, 2*t+1, t*t+t+1
surface = ((c+d)*B-W*c*d)*(L*(c+d)-W)-B*L*c*d
z = [0*L, L-B, L-B+W-L*c, W-L*c, L*(1-c), B+L*d, L+W, 2*L-B+L*d]
bc = B*c*d
bar = [0*L, (B-L)*c*d, (B-L+W)*c*d-B*d, W*c*d-B*d,
       bc-B*d, L*c*d+B*c, bc+W*c*d, (2*B-L)*c*d+B*c]


@cache
def radius(triple):
    i, j, k = triple
    def side(a, b):
        return (z[a]-z[b])*(bar[a]-bar[b])
    area = (z[i]-z[k])*(bar[j]-bar[k])-(z[j]-z[k])*(bar[i]-bar[k])
    num, den = side(i, j)*side(j, k)*side(i, k), area**2
    common = num.gcd(den)
    return num//common, den//common


@cache
def collisions(group):
    result = []
    for f, g in combinations(combinations(tuple(map(int, group)), 3), 2):
        n, s = radius(f)
        m, r = radius(g)
        result.append(n*r-m*s)
    return result


def factors(poly):
    assert poly
    return [f for f, _ in poly.factor()[1]]


polys = {}


def projection(group):
    result = set()
    for comparison in collisions(group):
        for f in factors(comparison):
            norm = surface.resultant(f, "d") if f.degrees()[2] else f
            for g in factors(norm):
                assert g.degrees()[2] == 0
                polys[str(g)] = g
                result.add(str(g))
    return result


def uni(poly):
    assert not poly or max(poly.degrees()[1:]) == 0
    return fmpz_poly([int(poly[(i, 0, 0)]) for i in range(poly.degrees()[0]+1)])


@cache
def projected_resultant(f, g):
    return uni(polys[f].resultant(polys[g], "c"))


excluded_t = [uni(v) for v in (t, t-1, t+1, t+2, B, W)]


def off_curve_parameters(groups):
    # For a chosen irreducible component f of the first projection, an input
    # that does not lie on a universal curve must meet a component of every
    # other projection. Skip groups containing f (a necessary-condition sieve).
    out = set()
    for f in sorted(groups[0]):
        if polys[f].degrees()[1] == 0:
            out.add(tuple(uni(polys[f])))
            continue
        others = sorted((g for g in groups[1:] if f not in g), key=len)
        assert others
        candidates = set()
        for g in others[0]:
            r = projected_resultant(f, g)
            assert r
            for p in excluded_t:
                while not r % p:
                    r //= p
            if r.degree() > 0:
                candidates.add(tuple(r))
        for group in others[1:]:
            if not candidates:
                break
            resultants = [projected_resultant(f, g) for g in group]
            candidates = {tuple(h) for candidate in candidates for r in resultants
                          if (h := fmpz_poly(list(candidate)).gcd(r)).degree() > 0}
        for candidate in candidates:
            out.update(tuple(h) for h, _ in fmpz_poly(list(candidate)).factor()[1])
    return out


def substitute_d(h, numerator):
    # Substitute d=numerator/L and multiply by L^deg_d(h).
    terms, degree = h.to_dict(), int(h.degrees()[2])
    return sum(ring.from_dict({(i, j, 0): v for (i, j, k), v in terms.items() if k == l})
               *numerator**l*L**(degree-l) for l in range(degree+1))


def on_curve_parameters(shared):
    simple = (t, c, c+1, t+1, c-1, t+2, t-1, B, (t+1)*c-1,
              (t-1)*c+B, -L*c-B, -L*c+B, -L*c+W, W*c-B)
    simple_keys = {str(factors(p)[0]) for p in simple}
    curves = shared - simple_keys
    assert simple_keys <= shared and len(curves) == 2
    seen, out = set(), set()
    for k in (-(W+L-B), -(W-L+B)):
        curve, = [g for g in factors(surface.resultant(L*d-k, "d")) if g.degrees()[1] == 2]
        seen.add(str(curve))
        # On the curve, k/L is one root of the quadratic; its mate is w-c-k/L.
        for numerator in (k, W-L*c-k):
            constraining_groups = []
            for group in GROUPS:
                keys = set()
                for comparison in collisions(group):
                    eq = substitute_d(comparison, numerator)
                    res = uni(curve.resultant(eq, "c")) if eq else fmpz_poly([])
                    if not res:
                        break
                    keys.update(tuple(h) for h, _ in res.factor()[1])
                else:
                    constraining_groups.append(keys)
            assert len(constraining_groups) == 2
            out.update(set.intersection(*constraining_groups))
    assert seen == curves
    return out, curves


def possible_real_parameter(coeffs):
    h = fmpz_poly(list(coeffs))
    if h.degree() <= 1 or any(h == p for p in excluded_t):
        return False
    # |t+1|=1. The irreducible polynomial of t+1 must be reciprocal up to sign.
    p = h(fmpz_poly([-1, 1]))
    rev = fmpz_poly(list(p)[::-1])
    return p == rev or p == -rev


@cache
def coefficients_in_c(f):
    data = polys[f].to_dict()
    return [uni(ring.from_dict({(i, 0, 0): v for (i, j, _), v in data.items() if j == l}))
            for l in range(polys[f].degrees()[1]+1)]


def modular_candidates(h, groups):
    # f is a polynomial in c over Q[t]/h. Preserve every c-degree, including
    # genuine degree drops at h. A common algebraic root must specialize to a
    # common root over an algebraic closure of the residue field: the chosen
    # first polynomial has invertible leading coefficient in the local ring.
    keys = set.union(*groups)
    coeff = {f: [p % h if abs(int(h[h.degree()])) == 1 else p for p in coefficients_in_c(f)]
             for f in keys}
    degrees = {f: max((i for i, q in enumerate(vs) if q and q % h), default=-1)
               for f, vs in coeff.items()}
    prime = 1008
    while True:
        prime = int(nextprime(prime))
        hmod = nmod_poly(list(map(int, h)), prime)
        if hmod.degree() != h.degree():
            continue
        for linear, power in hmod.factor()[1]:
            if linear.degree() != 1 or power != 1:
                continue
            root = int(-linear[0]/linear[1])
            values = {f: nmod_poly([int(q(root)) % prime for q in vs], prime)
                      for f, vs in coeff.items()}
            if all(values[f].degree() == degrees[f] for f in keys):
                break
        else:
            continue
        break
    active = [g for g in groups if all(values[f] for f in g)]
    assert active
    active.sort(key=lambda g: sum(degrees[f] for f in g))
    remaining = []
    for f in sorted(active[0]):
        q = values[f]
        if q.degree() <= 0:
            continue
        for group in active[1:]:
            product = nmod_poly([1], prime)
            for g in group:
                product = product*values[g] % q
            q = q.gcd(product)
            if q.degree() == 0:
                break
        if q.degree() > 0:
            remaining.append(f)
    return remaining
def gp_polynomials():
    for i, j, k in combinations(range(8), 3):
        yield (z[i]-z[k])*(bar[j]-bar[k])-(z[j]-z[k])*(bar[i]-bar[k])
    for i, j, k, l in combinations(range(8), 4):
        x = [z[m]-z[l] for m in (i, j, k)]
        y = [bar[m]-bar[l] for m in (i, j, k)]
        yield sum(x[a]*y[a]*(x[(a+1)%3]*y[(a+2)%3]-x[(a+2)%3]*y[(a+1)%3])
                  for a in range(3))


def singular_procedure(shared, curves, groups):
    banned = [polys[f] for f in shared-curves if polys[f].degrees()[1] > 0]
    lines = [
        "proc verify(poly q,int oncurve){",
        "poly ban="+str(prod(banned, start=one))+";",
        "if(!oncurve){ban=ban*("+")*(".join(sorted(curves))+");}",
        "while(deg(gcd(q,ban))>0){q=q/gcd(q,ban);}",
        "if(deg(q)==0){return(1);}",
        "poly g;poly zq; if(!oncurve){",
    ]
    for group in groups:
        lines.append("g=1;")
        for f in sorted(group, key=lambda x:(len(x), x)):
            lines.append("if(deg(g)<deg(q)){zq=gcd(q,"+f+");g=g*(zq/gcd(g,zq));}")
        lines.append("q=g;if(deg(q)==0){return(1);}")
    lines += ["}", "ideal I=std(ideal(q,"+str(surface)+"));poly u;"]
    for group in GROUPS:
        lines.append("u=1;")
        for eq in collisions(group):
            lines.append("if(u!=0){u=reduce(u*reduce("+str(eq)+",I),I);}")
        lines.append("if(u!=0){I=std(I+ideal(u));if(I[1]==1){return(1);}}")
    lines.append("u=1;")
    for g in gp_polynomials():
        lines.append("if(u!=0){u=reduce(u*reduce("+str(g)+",I),I);}")
    # Over a finite-dimensional algebra, u vanishes at every geometric point
    # iff it is nilpotent. The dimension bounds its nilpotence index.
    lines += ["int n=vdim(I);if(n<1){return(-1);}",
              "u=reduce(u^n,I);if(u==0){return(1);}return(0);}"]
    return lines


def main():
    verify_reduction()
    projections = [projection(g) for g in GROUPS]
    shared = set.intersection(*projections)
    groups = [group-shared for group in projections]
    outside = off_curve_parameters(groups)
    on, curves = on_curve_parameters(shared)
    outside = {h for h in outside if possible_real_parameter(h)}
    on = {h for h in on if possible_real_parameter(h)}
    print("Rational kernel rank 5; 48 automatic five-sets plus two from 0123.")
    print("Universal projected factors:", len(shared),
          "; admissible curves requiring lifts:", len(curves))
    print("Reciprocal t factors outside/on those curves:", len(outside), len(on), flush=True)
    commands = ["option(redSB);"] + singular_procedure(shared, curves, groups)
    checked = 0
    for idx, coeffs in enumerate(sorted(outside|on)):
        h = fmpz_poly(list(coeffs))
        candidates = [(f, 0) for f in modular_candidates(h, groups)] if coeffs in outside else []
        if coeffs in on:
            candidates += [(f, 1) for f in sorted(curves)]
        if candidates:
            commands.append(f"ring r{idx}=(0,t),(d,c),dp;minpoly="+str(h).replace("x","t")+";")
        for f, mode in candidates:
            commands.append(f'print("CHECK {checked} "+string(verify({f},{mode})));')
            checked += 1
    commands.append("quit;")
    with tempfile.TemporaryDirectory() as folder:
        script = Path(folder)/"fibres.sing"
        script.write_text("\n".join(commands)+"\n")
        proc = subprocess.run(["Singular", "-q", str(script)], capture_output=True, text=True, check=True)
    expected = [f"CHECK {i} 1" for i in range(checked)]
    assert not proc.stderr.strip() and proc.stdout.splitlines() == expected, (proc.stderr, proc.stdout)
    assert checked > 0
    print(f"All {checked} characteristic-zero fibre checks passed. No general-position solution.")


if __name__ == "__main__":
    main()
