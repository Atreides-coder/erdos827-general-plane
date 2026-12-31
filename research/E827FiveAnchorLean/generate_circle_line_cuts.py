"""Generate one-axis projections and intersections of collision windows for (10,17).

All proposed identities, window choices, factorizations and root-set intersections
are checked in Lean. The resultants used for planning are not hypotheses.
"""
from argparse import ArgumentParser
from ast import literal_eval
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from math import lcm
from pathlib import Path
import re

from flint import fmpz_poly
from sympy import Poly, QQ
from generate_circle_line_projection import exponents
from generate_circle_line_fiber import read_windows
from generate_projections import witness, X
from generate_root_covers import HERE, lean_list
from generate_modular_separation import emit_separation
from generate_support_window_example import ST, sparse
from Erdos827FiveAnchorClosure import univariate

@cache
def polynomial(f):
    return ST.from_dict(dict(exponents(f)))

def factors(p):
    unit,parts=p.factor()
    return int(unit),[tuple(map(int,f.coeffs())) for f,n in parts for _ in range(n)]

@cache
def estimate(f,g,axis):
    a,b=polynomial(f),polynomial(g)
    if not a.degrees()[axis] and not b.degrees()[axis]:
        p=univariate(a,axis).gcd(univariate(b,axis))
    else:
        r=a.resultant(b,axis)
        if not r:
            return None
        p=univariate(r,axis)
    return set(factors(p)[1])

def axis_sparse(p,axis):
    return sparse(ST.from_dict({(0,i) if axis==0 else (i,0):z for i,z in enumerate(p) if z}))

def project(f,g,axis):
    a,b=polynomial(f),polynomial(g)
    second=axis==0
    if not a.degrees()[axis] and not b.degrees()[axis]:
        ps=[Poly(list(reversed(list(map(int,univariate(p,axis).coeffs())))),X,domain=QQ) for p in (a,b)]
        u,v,d=ps[0].gcdex(ps[1])
        scale=lcm(*(int(z.q) for p in (u,v,d) for z in p.all_coeffs()))
        def dense(p):
            return list(reversed([int(z*scale) for z in p.all_coeffs()]))
        coeff=dense(d)
        lft,rgt=(axis_sparse(dense(p),axis) for p in (u,v))
    else:
        src=witness(exponents(f),exponents(g),second)
        match=re.fullmatch(r"⟨(\[.*?\]),(\[.*?\]),(\[.*?\]),\d+⟩",src)
        terms=literal_eval(match[1])
        coeff=[0]*(1+max(i for i,c in terms))
        for i,c in terms: coeff[i]=c
        lft,rgt=match[2],match[3]
    unit,parts=factors(fmpz_poly(coeff))
    return f"⟨{g},{lean_list(coeff)},{lft},{rgt},{unit},{pool(parts)}⟩",set(parts)

def pool(ps):
    return "["+",".join(lean_list(p) for p in ps)+"]"

def stages(f,axis,ws,first):
    choices={}
    for w,gs in ws.items():
        if f not in gs:
            parts=[estimate(f,g,axis) for g in gs]
            if all(p is not None for p in parts):
                choices[w]=set().union(*parts)
    w=first if first is not None else min(choices,key=lambda k:len(choices[k]))
    remaining=choices[w]
    chosen=[w]
    while True:
        w=min(choices,key=lambda k:len(remaining&choices[k]))
        narrowed=remaining&choices[w]
        if narrowed==remaining:
            return chosen
        chosen.append(w)
        remaining=narrowed

def family(circle):
    if circle==(0,5):
        mod="RationalPair0And5"
        prefix="rational0And5"
        return (prefix,f"{prefix}Family.hits",f"{prefix}Family,{prefix}Windows",mod,
                "Pair0And5Cut","pair05Cut",read_windows(HERE/f"{mod}.lean",prefix))
    if circle==10:
        return ("circleLine","CircleLineHits","circleLineWindows","SupportCircleLine",
                "CircleLineCut","cut",read_windows())
    prefix=f"diagonal{circle}"
    module=f"DiagonalCircle{circle}"
    return (prefix,f"{prefix}Family.hits",f"{prefix}Family,{prefix}Windows",module,
            f"Diagonal{circle}Cut",f"diag{circle}Cut",read_windows(HERE/f"{module}.lean",prefix))

def emit(job):
    k,f,axis,first,destination,circle=job
    prefix,hits,defs,module,filename,ident,ws=family(circle)
    chosen=stages(f,axis,ws,first)
    side=str(axis==0).lower()
    axisvar="t" if axis==0 else "s"
    name=f"{ident}{k}"
    code=["module","", "public import E827FiveAnchorLean.ModularWindowCut",
          f"public import E827FiveAnchorLean.{module}","", "@[expose] public section","",
          "namespace E827.FiveAnchor","open Certificate Certificate.Dense",
          "set_option maxHeartbeats 0","set_option maxRecDepth 65536","",
          f"def {name}Base : Sparse := {f}",""]
    proof=[]
    remain=None
    for level,w in enumerate(chosen):
        stage=f"{name}W{w}"
        buf=[]
        parts=set()
        ids=[]
        for j,g in enumerate(ws[w]):
            row,ps=project(f,g,axis)
            rid=f"{stage}R{j}"
            buf.extend([f"def {rid} : AxisRow := {row}",
                        f"theorem {rid}_ok : {rid}.valid {side} {name}Base = true := by decide +kernel"])
            ids.append(rid)
            parts.update(ps)
        code.extend(buf)
        code.extend([f"def {stage}Pool : List Coeffs := {pool(sorted(parts))}",
                     f"def {stage}Rows : List AxisRow := [{','.join(ids)}]",
                     f"theorem {stage}_root {{s t : ℝ}} (hb : eval (coordinateAssignment s t) {name}Base = 0)",
                     f"    (windows : {hits} s t) : HasRoot {axisvar} {stage}Pool := by",
                     f"  apply axis_window_sound (second := {side}) (base := {name}Base) (pool := {stage}Pool) (rows := {stage}Rows) (g := {prefix}Window{w}.candidates {prefix}Guards) (s := s) (t := t)",
                     "  · decide",
                     f"  · simp only [{stage}Rows,List.all_cons,List.all_nil,Bool.true_and,{','.join(r+'_ok' for r in ids)}]",
                     "  · decide","  · exact hb",
                     f"  · exact windows {prefix}Window{w} (by simp [{defs}])",""])
        proof.append(f"  have h{level} := {stage}_root hb windows")
        if remain is not None:
            keep=remain&parts
            code.append(f"def {name}Keep{level} : List Coeffs := {pool(sorted(keep))}")
            code.extend(emit_separation(f"{name}Step{level}",remain,parts,keep,previous,
                                        f"{stage}Pool",f"{name}Keep{level}"))
            proof.append(f"  have narrowed{level} := {name}Step{level} {previous_proof} h{level}")
            previous=f"{name}Keep{level}"
            previous_proof=f"narrowed{level}"
            remain=keep
        else:
            previous=f"{stage}Pool"
            previous_proof=f"h{level}"
            remain=parts
    code.extend([f"theorem {name}_root {{s t : ℝ}} (hb : eval (coordinateAssignment s t) {name}Base = 0)",
                 f"    (windows : {hits} s t) : HasRoot {axisvar} {pool(sorted(remain))} := by",
                 *proof,f"  exact {previous_proof}","","end E827.FiveAnchor",""])
    (destination/f"{filename}{k}.lean").write_text("\n".join(code))
    return k,len(chosen),sorted(remain)

def tasks(circle):
    *_,ws=family(circle)
    if circle!=10:
        first=min(ws,key=lambda w:len(ws[w]))
        initial=[(i,f,0,None) for i,f in enumerate(ws[first])]
        axis_factors=set()
        for _,f,axis,_ in initial:
            chosen=stages(f,axis,ws,None)
            axis_factors.update(set.intersection(*(
                set().union(*(estimate(f,g,axis) for g in ws[w])) for w in chosen)))
        if circle==(0,5):
            axis_factors-={(-4,3),(1,3),(1,0,1),(347,117,428)}
        else:
            axis_factors-={(-6,1),(6,1)}
        return initial+[(len(initial)+k,axis_sparse(p,0),1,None)
                        for k,p in enumerate(sorted(axis_factors))]

    linears=[(-36,1),(-12,7),(-11,1),(4,1),(9,1),(54,1)]
    return [(i,f,0,7) for i,f in enumerate(ws[1])] + [
        (40+i,axis_sparse(p,0),1,None) for i,p in enumerate(linears)]

if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=4)
    parser.add_argument("--directory",type=Path,default=HERE)
    target=parser.add_mutually_exclusive_group()
    target.add_argument("--circle",type=int,choices=(10,11,12),default=10)
    target.add_argument("--pair",choices=("0-5",))
    args=parser.parse_args()
    args.directory.mkdir(parents=True,exist_ok=True)
    case=(0,5) if args.pair else args.circle
    with ProcessPoolExecutor(args.jobs) as executor:
        for info in executor.map(emit,[(*job,args.directory,case) for job in tasks(case)]):
            print(*info,flush=True)
