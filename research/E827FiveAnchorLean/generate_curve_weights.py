"""Propose the positive weight cover for a sixth point on the anchor hyperbola."""
from fractions import Fraction as F
from itertools import combinations
from math import lcm

from flint import ctx, fmpz_poly

from generate_root_covers import HERE, lean_list, make_cover

weights = [F(1, 4), F(1), F(4), F(9)]

def score(a, b, c):
    return (1+a*b)*(1+b*c)*(1+c*a)/(a*b*c)

def mass(triple):
    i,j,k = triple
    a,b = weights[i],weights[j]
    if k < 4:
        return [F(0),score(a,b,weights[k])]
    c = (1+a*b)/(a*b)
    return [c,c*(a+b),1+a*b]

def main():
    rows = [mass(t) for t in combinations(range(5), 3)]
    scale = lcm(*(c.denominator for row in rows for c in row))
    rows = [list(map(int,(scale*c for c in row))) for row in rows]
    factors = set()
    certificates = []
    for i,j in combinations(range(10),2):
        p = fmpz_poly(rows[i])-fmpz_poly(rows[j])
        unit,fac = p.factor()
        fs = [tuple(map(int,q.coeffs())) for q,n in fac for _ in range(n)]
        factors.update(fs)
        certificates.append(f"  ⟨{i},{j},{int(unit)},[{','.join(map(lean_list,fs))}]⟩")
    ctx.prec = 256
    covers=[]
    for p in sorted(factors):
        d,a,chain,_=make_cover(list(p))
        cs = "["+",".join(f"⟨{r},{str(b).lower()}⟩" for r,b in chain)+"]"
        covers.append(f"  ({lean_list(p)},⟨{d},{a},{cs}⟩)")
    model = ",\n".join(map(lean_list,rows))
    factors_code = ",\n".join(certificates)
    covers_code = ",\n".join(covers)
    (HERE/"CurveWeightData.lean").write_text(f"""module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor

open Certificate.Dense
set_option maxRecDepth 16384
set_option maxHeartbeats 0

def weightScale : ℤ := {scale}

def curveScoreMass (i : Fin 10) : Coeffs := ![{model}] i

structure WeightComparison where
  first : Fin 10
  second : Fin 10
  scale : ℤ
  factors : List Coeffs

def weightComparisons : List WeightComparison := [
{factors_code}]

def curveWeightCovers : List (Coeffs × Cover) := [
{covers_code}]

end E827.FiveAnchor
""")

if __name__ == "__main__":
    main()
