"""Propose bivariate factorization tables for supports 10 and 17."""
from argparse import ArgumentParser
from itertools import combinations
import sys

from generate_root_covers import HERE

sys.path.insert(0,str(HERE.parent))
from Erdos827FiveAnchorClosure import FIXED, ST, S, T, parameterization, from_sympy

def convert(expr):
    return ST.from_dict({(i,j):int(c) for (i,j,a),c in from_sympy(expr).terms() if not a})

def sparse(p):
    return "[" + ",".join(f"([{i},{j}],{int(a)})" for (i,j),a in p.terms()) + "]"

def norm(p,q):
    return (q[0]*p[2]-p[0]*q[2])**2+(q[1]*p[2]-p[1]*q[2])**2

def area(p,q,r):
    return (p[0]*(q[1]*r[2]-r[1]*q[2])-p[1]*(q[0]*r[2]-r[0]*q[2])
            +p[2]*(q[0]*r[1]-r[0]*q[1]))

def score(p,q,r):
    return norm(p,q)*norm(q,r)*norm(p,r), (p[2]*q[2]*r[2]*area(p,q,r))**2

def circle_num(p,q,r,s):
    return (norm(p,s)*q[2]*r[2]*area(q,r,s)-norm(q,s)*p[2]*r[2]*area(p,r,s)
            +norm(r,s)*p[2]*q[2]*area(p,q,s))

def guard_polynomials(points):
    for i,p in enumerate(points):
        yield f".finite {i}",p[2]
    for a,b in combinations(range(7),2):
        yield f".distinct {a} {b}",norm(points[a],points[b])
    for a,b,c in combinations(range(7),3):
        yield f".noncollinear {a} {b} {c}",area(points[a],points[b],points[c])
    for a,b,c,d in combinations(range(7),4):
        yield f".nonconcyclic {a} {b} {c} {d}",circle_num(points[a],points[b],points[c],points[d])
    for i in (5,6):
        x,y,z=points[i]
        yield f".offHyperbola {i}",x*y-36*z*z

def factor_rows(polys, factors_by_name):
    rows=[]
    for i,j,f in polys:
        scale, factors = f.factor()
        parts=[sparse(g) for g,n in factors for _ in range(n)]
        factors_by_name.update((sparse(g),g) for g,_ in factors)
        rows.append(f"  ⟨{i},{j},{int(scale)},[{','.join(parts)}]⟩")
    return ",\n".join(rows)

def guard_rows(points, factors_by_name):
    divisions=[]
    guards=list(guard_polynomials(points))
    for name,f in sorted(factors_by_name.items()):
        for origin,poly in guards:
            if not poly:
                continue
            qd,rem=divmod(poly,f)
            if not rem:
                divisions.append(f"  ⟨{name},{origin},{sparse(qd)}⟩")
                break
    return ",\n".join(divisions)

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--all",action="store_true")
    args=parser.parse_args()
    p=tuple(map(convert,parameterization(10,S,{})))
    q=tuple(map(convert,parameterization(17,T,{})))
    anchor_points=[tuple(map(ST.constant,(*a,1))) for a in FIXED]
    trials=[]
    for window,old in enumerate(combinations(anchor_points,3)):
        scores=[score(*t) for t in combinations((*old,p,q),3)]
        polys=[(i,j,a*d-c*b) for (i,(a,b)),(j,(c,d)) in combinations(enumerate(scores),2)]
        if all(f for _,_,f in polys):
            trials.append((sum(sum(1 for _ in f.terms()) for _,_,f in polys),window,polys))

    factors_by_name={}
    if args.all:
        write_all(trials,(*anchor_points,p,q),factors_by_name)
        return
    _,window,polys=min(trials)
    make_rows=factor_rows(polys,factors_by_name)
    make_guards=guard_rows((*anchor_points,p,q),factors_by_name)
    (HERE/"SupportWindowExampleData.lean").write_text(f"""module

public import E827FiveAnchorLean.SupportGuards

@[expose] public section

namespace E827.FiveAnchor

def circleTenPoly : HPoly := ⟨{','.join(map(sparse,p))}⟩
def lineSeventeenPoly : HPoly := ⟨{','.join(map(sparse,q))}⟩

def exampleWindow : Fin 10 := {window}

def exampleFactors : List PairFactorization := [
{make_rows}]

def exampleGuards : List GuardDivision := [
{make_guards}]

end E827.FiveAnchor
""")
    print("Window",window,"proposed rows",len(polys))

def write_all(trials, points, factors_by_name):
    body=[]
    members=[]
    for _,window,polys in trials:
        name=f"circleLineWindow{window}"
        members.append(name)
        rows=factor_rows(polys,factors_by_name)
        body.append(f"""def {name} : GuardedWindow := ⟨{window},[
{rows}]⟩

theorem {name}_ok : {name}.valid circleTenPoly lineSeventeenPoly = true := by decide
""")
    definitions="\n".join(body)
    guards=guard_rows(points,factors_by_name)
    names=",".join(members)
    checks=", ".join(f"{name}_ok" for name in members)
    (HERE/"SupportCircleLineData.lean").write_text(f"""module

public import E827FiveAnchorLean.GuardedWindow
public import E827FiveAnchorLean.SupportWindowExample

@[expose] public section

namespace E827.FiveAnchor

set_option maxHeartbeats 0
set_option maxRecDepth 32768

{definitions}
def circleLineWindows : List GuardedWindow := [{names}]

theorem circleLineWindows_checked :
    circleLineWindows.all (GuardedWindow.valid circleTenPoly lineSeventeenPoly) = true := by
  simp only [circleLineWindows,List.all_cons,List.all_nil,Bool.true_and,{checks}]

def circleLineGuards : List GuardDivision := [
{guards}]

theorem circleLineGuards_checked :
    circleLineGuards.all (GuardDivision.check (HPoly.configuration circleTenPoly lineSeventeenPoly)) =
      true := by decide

end E827.FiveAnchor
""")
    print(len(trials),"nontrivial windows,",sum(len(rows) for _,_,rows in trials),"factorizations")

if __name__ == "__main__":
    main()
