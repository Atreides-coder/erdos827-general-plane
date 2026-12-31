"""Compute polynomial Bézout witnesses for the two-window projections.

The generated equations are replayed by Lean. SymPy's elimination result is
only a proposed witness, and no claim of primality or irreducibility is trusted.
"""
from argparse import ArgumentParser
from functools import cache
from itertools import product
from math import lcm
from pathlib import Path
import ast

from sympy import QQ, Poly, symbols

from generate_windows import RING, catalogue

X, Y = symbols("X Y")
K = QQ.frac_field(X)


@cache
def univariate(terms, second):
    coefficients={}
    for (i,j),c in terms:
        if second:
            i,j=j,i
        coefficients[j]=coefficients.get(j,0)+c*X**i
    return Poly.from_dict({(j,):c for j,c in coefficients.items()},Y,domain=K)


def witness(f,g,second):
    a=univariate(f,second)
    b=univariate(g,second)
    s,t,d=a.gcdex(b)
    assert d.is_one
    Ss=[K.from_sympy(c) for c in s.all_coeffs()]
    Ts=[K.from_sympy(c) for c in t.all_coeffs()]
    d=K.field.ring.one
    for a in Ss+Ts:
        d=d.lcm(a.denom)

    def clear(v):
        coeffs={}
        for j,z in enumerate(reversed(v)):
            n=z.numer*d.exquo(z.denom)
            for (i,),c in n.items():
                coeffs[(j,i) if second else (i,j)]=c
        return coeffs

    ss,tt=clear(Ss),clear(Ts)
    scale=lcm(*(int(x.denominator) for x in [*ss.values(),*tt.values(),*d.values()]))
    terms=[(i,int(c*scale)) for (i,),c in d.items()]
    k=next(k for k in range(len(terms)+1) if sum(c*k**i for i,c in terms))
    def code(v):
        return "["+",".join(f"([{i},{j}],{int(c*scale)})" for (i,j),c in sorted(v.items()))+"]"

    return ("⟨["+",".join(f"({i},{c})" for i,c in terms)+"],"
            +code(ss)+","+code(tt)+f",{k}⟩")


def get_tables():
    factors,rows,guards,exclusions=catalogue()
    factors=[tuple(((int(i),int(j)),int(c)) for (i,j),c in p.terms()) for ident,p in factors.values()]
    ex={int(row[1:].split(",",1)[0]) for row in exclusions}
    allowed=[]
    for table in rows:
        rows_list=ast.literal_eval(table.replace("#[","["))
        allowed.append(sorted({i for row in rows_list for _,factor_ids in row for i in factor_ids}-ex))
    return factors,allowed


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--limit",type=int,default=None,help="Generate a restricted check for development.")
    parser.add_argument("--directory",type=Path,default=Path(__file__).resolve().parent)
    args=parser.parse_args()
    factors,allowed=get_tables()
    pairs=[(i,j) for i,j in product(*allowed) if i!=j]
    if args.limit is not None:
        pairs=pairs[:args.limit]
    print(len(pairs),"factor pairs",flush=True)
    for offset in range(0,len(pairs),20):
        rows=[]
        for i,j in pairs[offset:offset+20]:
            w1=witness(factors[i],factors[j],False)
            w2=witness(factors[i],factors[j],True)
            rows.append(f"  ({i},{j},{w1},{w2})")
        n=offset//20
        (args.directory/f"ProjectionBatch{n}.lean").write_text(batch_source(n, rows))


def batch_source(n, rows):
    name=f"projectionBatch{n}"
    definitions=[]
    checks=[]
    names=[]
    for k,row in enumerate(rows):
        ident=f"{name}Row{k}"
        names.append(ident)
        definitions.append(f"def {ident} : ProjectionRow := {row.strip()}")
        checks.append(f"theorem {ident}_ok : rowCheck {ident} = true := by decide")
    records=",\n  ".join(names)
    checked=",\n    ".join(f"{i}_ok" for i in names)
    return f"""module

public import E827FiveAnchorLean.ProjectionSemantic

@[expose] public section

namespace E827.FiveAnchor

set_option maxHeartbeats 0
set_option maxRecDepth 32768

{chr(10).join(definitions)}

{chr(10).join(checks)}

def {name} : List ProjectionRow := [
  {records}]

theorem checked_{name} : {name}.all rowCheck = true := by
  simp only [{name},List.all_cons,List.all_nil,Bool.true_and,
    {checked}]

end E827.FiveAnchor
"""


if __name__=="__main__":
    main()
