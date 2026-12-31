"""Propose nine necessary collision windows for each of the circles 11 and 12."""
from itertools import combinations
from generate_support_window_example import (
    HERE, FIXED, ST, S, T, convert, parameterization, score, sparse, factor_rows, guard_rows,
)

def emit(i,lx,ly):
    p=tuple(map(convert,parameterization(i,S,{})))
    q=tuple(map(convert,parameterization(17,T,{})))
    anchors=tuple(tuple(map(ST.constant,(*a,1))) for a in FIXED)
    prefix=f"diagonal{i}"
    factors={}
    indices=[]
    out=["module","", "public import E827FiveAnchorLean.DiagonalWindows","",
         "@[expose] public section","", "namespace E827.FiveAnchor","open Certificate",
         "set_option maxHeartbeats 0","set_option maxRecDepth 32768","",
         f"def {prefix}Chart : HPoly := ⟨{','.join(map(sparse,p))}⟩",""]
    for w,anc in enumerate(combinations(anchors,3)):
        scores=[score(*tr) for tr in combinations((*anc,p,q),3)]
        rows=[(j,k,a*d-b*c) for (j,(a,b)),(k,(c,d)) in combinations(enumerate(scores),2)]
        if any(not poly for _,_,poly in rows): continue
        indices.append(w)
        win=f"{prefix}Window{w}"
        out.extend([f"def {win} : GuardedWindow := ⟨{w},[",factor_rows(rows,factors)+"]⟩","",
                    f"theorem {win}_ok : {win}.valid {prefix}Chart lineSeventeenPoly = true := by decide",""])
    wins=[f"{prefix}Window{w}" for w in indices]
    out.extend([f"def {prefix}Windows : List GuardedWindow := [{','.join(wins)}]","",
                f"def {prefix}Guards : List GuardDivision := [",guard_rows((*anchors,p,q),factors)+"]","",
                f"theorem {prefix}Guards_checked : {prefix}Guards.all (GuardDivision.check (HPoly.configuration {prefix}Chart lineSeventeenPoly)) = true := by decide","",
                f"def {prefix}Family : DiagonalWindows := ⟨{prefix}Chart,{prefix}Windows,{prefix}Guards⟩","",
                f"theorem {prefix}_valid : {prefix}Family.valid = true := by",
                f"  simp only [DiagonalWindows.valid,{prefix}Family,{prefix}Windows,{prefix}Guards_checked,",
                f"    {','.join(w+'_ok' for w in wins)},List.all_cons,List.all_nil,Bool.true_and]","",
                f"theorem {prefix}_eval (s t : ℝ) : {prefix}Chart.eval (coordinateAssignment s t) = supportChart {i} s := by",
                f"  have data : (supportModel {i}).rad = 0 ∧ (supportModel {i}).xx = (1,0) ∧",
                f"      (supportModel {i}).xy = (0,0) ∧ (supportModel {i}).yy = (1,0) ∧",
                f"      (supportModel {i}).lx = ({lx},0) ∧ (supportModel {i}).ly = ({ly},0) := by decide",
                "  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data",
                f"  norm_num [{prefix}Chart,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,",
                "    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,",
                "    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]",
                "  constructor","  · ring","  · constructor <;> ring","",
                f"theorem {prefix}_finite (s : ℝ) : (supportChart {i} s).z ≠ 0 := by",
                f"  rw [← {prefix}_eval s 0]",
                f"  norm_num [{prefix}Chart,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval]",
                "  nlinarith [sq_nonneg s]","","end E827.FiveAnchor",""])
    (HERE/f"DiagonalCircle{i}.lean").write_text("\n".join(out))
    print(i,indices,len(factors))

if __name__=="__main__":
    emit(11,-7,13)
    emit(12,-29,-31)
