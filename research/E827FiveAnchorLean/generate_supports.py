"""Generate checked identities splitting the common factors into 18 real conics."""
import sys
from pathlib import Path
from math import lcm
from sympy import Poly, Pow, symbols
from flint import fmpz_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from Erdos827FiveAnchorClosure import CURVES, FIXED
from generate_projections import get_tables

X,Y,A = symbols("X Y A")
R = fmpz_mpoly_ctx.get(("X","Y","A"))
a = R.gen(2)


def as_sparse(p):
    return "[" + ",".join(f"([{i},{j},{k}],{int(c)})" for (i,j,k),c in p.terms()) + "]"


def main():
    factors,allowed=get_tables()
    common=set(allowed[0])&set(allowed[1])
    equations=[]
    grouped={}
    for i,((a0,b0),coeffs,radical) in enumerate(CURVES):
        s,t=FIXED[a0]
        if coeffs is None:
            expr=X-Y
        else:
            u,v,w,z,h=coeffs
            expr=u*X**2+v*X*Y+w*Y**2+z*X+h*Y-(u*s**2+v*s*t+w*t**2+z*s+h*t)
        if radical and not radical.is_Rational:
            sqrt_d=next(iter(radical.atoms(Pow)))
            radicand=int(sqrt_d**2)
            expr=expr.subs(sqrt_d,A)
        else:
            radicand=0
        pol=Poly(expr,X,Y,A)
        scale=lcm(*(int(c.q) for c in pol.coeffs()))
        q=R.from_dict({k:int(c*scale) for k,c in pol.terms()})
        equations.append((radicand,q))
        m=(a*a-radicand) if radicand else None
        if m is None:
            product=q
        else:
            conjugate=R.from_dict({k:int(c)*(-1)**k[2] for k,c in q.terms()})
            product=(q*conjugate)%m
        key=str(product//product.content())
        grouped.setdefault(key,[]).append(i)

    rows=[]
    for k in sorted(common):
        f=R.from_dict({(i,j,0):c for (i,j),c in factors[k]})
        key=str(f)
        assert key in grouped,(k,key)
        indices=grouped[key]
        rs={equations[i][0] for i in indices}
        assert len(rs)==1 and len(indices) in (1,2)
        d=rs.pop()
        m=a*a-d
        p=R.constant(1)
        for i in indices:
            p*=equations[i][1]
        reduced=p%m
        scale=int(reduced.leading_coefficient())//int(f.leading_coefficient())
        assert scale and reduced==scale*f
        witness=(scale*f-p)//m
        assert scale*f==p+witness*m
        rows.append(f"⟨{k},[{','.join(map(str,indices))}],{d},{scale},{as_sparse(witness)}⟩")
    assert len(rows)==14
    (HERE/"SupportData.lean").write_text("""module

public import E827FiveAnchorLean.WindowGuards

@[expose] public section

open E827.FiveAnchor.Certificate

namespace E827.FiveAnchor

set_option maxHeartbeats 0
set_option maxRecDepth 8192

abbrev SupportID := Fin 18

def supportEquation (i : SupportID) : ℤ × Sparse := (#[\n  """+",\n  ".join(
        f"({d},{as_sparse(p)})" for d,p in equations)+"""] : Array (ℤ × Sparse)).getD i.val (0,[])

structure SupportRow where
  id : FactorID
  parts : List SupportID
  radicand : ℤ
  scale : ℤ
  quotient : Sparse

def supportRows : List SupportRow := [\n  """+",\n  ".join(rows)+"""]

end E827.FiveAnchor
""")


if __name__=="__main__":
    main()
