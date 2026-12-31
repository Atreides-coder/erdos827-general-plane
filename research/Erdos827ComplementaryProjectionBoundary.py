"""Certify absence of torus escape in two transposition projection fibres."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import lcm
from subprocess import run

import sympy as sp
import z3

from Erdos827ComplementarySupplementComponents import comparisons


PERMUTATION = (1, 0, 2)
SAMPLE = (Fraction(2), Fraction(5))


def singular(source):
    output = run(["Singular", "-q"], input=source, text=True,
                 capture_output=True, check=True)
    assert not output.stderr and "error occurred" not in output.stdout, output
    return [line.strip() for line in output.stdout.splitlines()
            if line.strip() and not line.startswith("//")]


def laurent_equations(pi):
    equations = []
    for left, right in comparisons(pi):
        terms = Counter()
        for tri, sign in ((left, 1), (right, -1)):
            for support in (*((i,) for i in tri), tri):
                for power in (-1, 1):
                    terms[tuple(power*int(i in support) for i in range(6))] += sign
        equations.append({p: k for p, k in terms.items() if k})
    return equations


def restrict(equations, fixed, sample):
    moving = [i for i in range(6) if i not in fixed]
    polys = []
    for full in equations:
        terms = Counter()
        for p, k in full.items():
            terms[tuple(p[i] for i in moving)] += k*sample[0]**p[fixed[0]]*sample[1]**p[fixed[1]]
        assert all(terms.values())  # the sample has the same supports as the generic equations
        polys.append(terms)
    return polys


def patterns(polys):
    weights = z3.Reals("w0 w1 w2 w3")
    minima = z3.Reals("m0 m1 m2 m3")
    solver = z3.SolverFor("QF_LRA")
    solver.add(z3.Or(*(w != 0 for w in weights)))
    tests = []
    for poly, target in zip(polys, minima):
        degrees = [sum(a*w for a, w in zip(p, weights) if a) for p in poly]
        active = [degree == target for degree in degrees]
        solver.add(*(degree >= target for degree in degrees))
        solver.add(z3.PbGe([(flag, 1) for flag in active], 2))
        tests.append(active)
    while (answer := solver.check()) == z3.sat:
        model = solver.model()
        flags = [[z3.is_true(model.eval(t)) for t in row] for row in tests]
        w = tuple(Fraction(str(model.eval(x))) for x in weights)
        scale = lcm(*(x.denominator for x in w))
        initials = [{p: k for (p, k), flag in zip(poly.items(), active) if flag}
                    for poly, active in zip(polys, flags)]
        yield tuple(int(scale*x) for x in w), initials
        solver.add(z3.Or(*(z3.Not(t) if flag else t
                           for row, rr in zip(tests, flags) for t, flag in zip(row, rr))))
    assert answer == z3.unsat, solver.reason_unknown()


def polynomial(terms, names):
    shifts = [min(p[i] for p in terms) for i in range(len(names))]
    return "+".join("(" + str(k) + ")" + "".join(
        f"*{name}^{e-lo}" for name, e, lo in zip(names, p, shifts) if e > lo
    ) for p, k in terms.items())


def initial_rays(polys):
    rows = list(patterns(polys))
    script = ['ring r=0,(z0,z1,z2,U),dp;', 'ideal I,G;']
    for w, initials in rows:
        j = next(i for i, v in enumerate(w) if v)
        dropped = [{p[:j]+p[j+1:]: k for p, k in poly.items()} for poly in initials]
        assert all(len(p) == len(q) for p, q in zip(initials, dropped))
        inputs = [polynomial(poly, ("z0", "z1", "z2")) for poly in dropped]
        script.append("I=" + ",".join((*inputs, "U*z0*z1*z2-1")) + "; G=std(I); dim(G);")
    dimensions = list(map(int, singular("\n".join((*script, "quit;")))))
    assert len(dimensions) == len(rows)
    for (w, initials), d in zip(rows, dimensions):
        if d == -1:
            continue
        matrix = [tuple(a-b for a, b in zip(p, next(iter(poly))))
                  for poly in initials for p in poly]
        rank = sp.Matrix(matrix).rank()
        yield w, rank, d


def chart(equations, fixed, w):
    moving = [i for i in range(6) if i not in fixed]
    anchor = moving[next(j for j, power in enumerate(w) if abs(power) == 1)]
    other = [i for i in moving if i != anchor]
    order = (*fixed, *other)
    mapped = [{tuple(p[i] for i in order)+(sum(p[i]*k for i, k in zip(moving, w)),): s
               for p, s in eq.items()} for eq in equations]
    assert all(len(a) == len(b) for a, b in zip(equations, mapped))
    names = ("A", "B", "z0", "z1", "z2", "t")
    return ",".join([*(polynomial(poly, names) for poly in mapped), "U*z0*z1*z2-1"])


def deflate(equations, fixed, w, sample):
    # With only y0 unbounded, invert first and use the sparser reciprocal chart.
    if w == (0, -1, 0, 0):
        w = tuple(-i for i in w)
        sample = tuple(1/x for x in sample)
    source = f"""
ring r=0,(z0,z1,z2,U,t,A,B),(dp(5),dp(2));
ideal I={chart(equations, fixed, w)};
ideal P,J,R;
poly f;
module M;
int i,j,k;
for(k=0;k<3;k++)
{{
  P=subst(I,t,0);
  J=std(subst(subst(P,A,{sample[0]}),B,{sample[1]}));
  if (J[1]==1) {{ print(k); break; }}
  if (k==2) {{ ERROR("The boundary was not excluded."); }}
  M=syz(P);
  R=0;
  for(i=1;i<=ncols(M);i++)
  {{
    f=0;
    for(j=1;j<=size(I);j++) {{ f=f+M[j,i]*I[j]; }}
    if (subst(f,t,0)!=0) {{ ERROR("Not divisible by the chart parameter."); }}
    if(f!=0) {{ R=R,f/t; }}
  }}
  I=simplify(I+R,2);
}}
quit;
"""
    steps, = singular(source)
    return int(steps)


def verify():
    eqs = laurent_equations(PERMUTATION)
    for fixed, count in (((0, 1), 14), ((0, 2), 8)):
        polys = restrict(eqs, fixed, SAMPLE)
        rows = list(initial_rays(polys))
        assert len(rows) == count and all(rank == 3 and d == 0 for _, rank, d in rows)
        result = Counter(deflate(eqs, fixed, w, SAMPLE) for w, _, _ in rows)
        assert sum(result.values()) == count
        print(f"{fixed}: all {count} surviving valuation rays excluded; {dict(sorted(result.items()))}.",
              flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    verify()
