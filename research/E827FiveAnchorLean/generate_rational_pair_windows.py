"""Propose rational charts and guarded collision windows for the remaining rational starting pairs."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from generate_support_window_example import (
    HERE, FIXED, ST, S, T, convert, parameterization, score, sparse, factor_rows, guard_rows,
)

RATIONAL_IDS=(0,3,4,5,10,11,12,15,16,17)
# Integral quadratic and linear terms in the model's normalization.
MODEL={0:(1,0,1,9,-9),3:(1,0,1,29,1),4:(1,0,1,-47,-37),5:(1,0,1,-3,-3),
       10:(1,0,1,-9,9),11:(1,0,1,-7,13),12:(1,0,1,-29,-31),
       15:(3,2,-3,-45,45),16:(3,-2,-3,-45,45)}

def emit_charts(dest):
    lines=["module","","public import E827FiveAnchorLean.RationalPairWindows","",
           "@[expose] public section","","namespace E827.FiveAnchor","open Certificate",
           "set_option maxHeartbeats 0","set_option maxRecDepth 32768",""]
    for i in RATIONAL_IDS:
        for symbol,var in ((S,"s"),(T,"t")):
            name=f"rationalChart{i}{var.upper()}"
            p=tuple(map(convert,parameterization(i,symbol,{})))
            lines.extend([f"def {name} : HPoly := ⟨{','.join(map(sparse,p))}⟩","",
                          f"theorem {name}_eval (s t : ℝ) : {name}.eval (coordinateAssignment s t) = supportChart {i} {var} := by"])
            if i==17:
                lines.extend([f"  norm_num [{name},HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart]",""])
                continue
            xx,xy,yy,lx,ly=MODEL[i]
            lines.extend([f"  have data : (supportModel {i}).rad = 0 ∧ (supportModel {i}).xx = ({xx},0) ∧",
                          f"      (supportModel {i}).xy = ({xy},0) ∧ (supportModel {i}).yy = ({yy},0) ∧",
                          f"      (supportModel {i}).lx = ({lx},0) ∧ (supportModel {i}).ly = ({ly},0) := by decide",
                          "  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data",
                          f"  norm_num [{name},HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,",
                          "    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,",
                          "    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]",
                          "  constructor","  · ring","  · constructor <;> ring",""])
    (dest/"RationalCharts.lean").write_text("\n".join(lines)+"end E827.FiveAnchor\n")

def emit(job):
    i,j,dest=job
    p,q=(tuple(map(convert,parameterization(k,x,{}))) for k,x in ((i,S),(j,T)))
    anchors=tuple(tuple(map(ST.constant,(*a,1))) for a in FIXED)
    prefix=f"rational{i}And{j}"
    factors={}
    names=[]
    head=f"rationalChart{i}S rationalChart{j}T"
    lines=["module","","public import E827FiveAnchorLean.RationalCharts","","@[expose] public section","",
           "namespace E827.FiveAnchor","open Certificate","set_option maxHeartbeats 0","set_option maxRecDepth 32768",""]
    for w,anc in enumerate(combinations(anchors,3)):
        scores=[score(*tr) for tr in combinations((*anc,p,q),3)]
        rows=[(k,l,a*d-b*c) for (k,(a,b)),(l,(c,d)) in combinations(enumerate(scores),2)]
        if any(not value for _,_,value in rows):
            continue
        win=f"{prefix}Window{w}"
        names.append(win)
        lines.extend([f"def {win} : GuardedWindow := ⟨{w},[",factor_rows(rows,factors)+"]⟩","",
                      f"theorem {win}_ok : {win}.valid {head} = true := by decide",""])
    lines.extend([f"def {prefix}Windows : List GuardedWindow := [{','.join(names)}]","",
                  f"def {prefix}Guards : List GuardDivision := [",guard_rows((*anchors,p,q),factors)+"]","",
                  f"theorem {prefix}Guards_checked : {prefix}Guards.all (GuardDivision.check (HPoly.configuration {head})) = true := by decide","",
                  f"def {prefix}Family : PairWindowCatalogue := ⟨rationalChart{i}S,rationalChart{j}T,{prefix}Windows,{prefix}Guards⟩","",
                  f"theorem {prefix}_valid : {prefix}Family.valid = true := by",
                  f"  simp only [PairWindowCatalogue.valid,{prefix}Family,{prefix}Windows,{prefix}Guards_checked,",
                  f"    {','.join(n+'_ok' for n in names)},List.all_cons,List.all_nil,Bool.true_and]","",
                  "end E827.FiveAnchor",""])
    (dest/f"RationalPair{i}And{j}.lean").write_text("\n".join(lines))
    return i,j,len(names)

def pairs():
    return [(i,j) for group in ((0,3,4,5),(10,11,12,15,16,17))
            for i,j in combinations_with_replacement(group,2) if (i!=j or i in (15,16))
            and (i,j) not in ((10,17),(11,17),(12,17))]

if __name__=="__main__":
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("--directory",type=Path,default=HERE)
    ap.add_argument("--jobs",type=int,default=2)
    a=ap.parse_args()
    a.directory.mkdir(parents=True,exist_ok=True)
    emit_charts(a.directory)
    with ProcessPoolExecutor(a.jobs) as ex:
        for row in ex.map(emit,[(i,j,a.directory) for i,j in pairs()]):
            print(*row,flush=True)
