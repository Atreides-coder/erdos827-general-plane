"""Join the verified window projections for circle 11 or 12 with the diagonal."""
from argparse import ArgumentParser
from ast import literal_eval
from pathlib import Path
import re

from generate_circle_line_cuts import axis_sparse, family, pool
from generate_root_covers import HERE,lean_list

def root_factors(source):
    return {tuple(p) for p in literal_eval(re.search(
        r"theorem diag\d+Cut\d+_root .*?: HasRoot [st] (\[.*?\]) := by",source,re.S)[1])}

def emit(circle,source_dir,out_dir):
    prefix,hits,defs,module,filename,ident,windows=family(circle)
    first=min(windows,key=lambda w:len(windows[w]))
    count=len(windows[first])
    left_sources=[(source_dir/f"{filename}{k}.lean").read_text() for k in range(count)]
    factors=sorted(set.union(*(root_factors(s) for s in left_sources)))
    residual=[p for p in factors if p not in ((-6,1),(6,1))]
    reverse={}
    files=sorted(source_dir.glob(f"{filename}[0-9]*.lean"))
    total=len(files)
    pending={axis_sparse(p,0):p for p in residual}
    for k in range(count,total):
        source=(source_dir/f"{filename}{k}.lean").read_text()
        base=re.search(rf"def {ident}{k}Base : Sparse := (.*)\n",source)[1]
        if base in pending:
            reverse[pending[base]]=(k,sorted(root_factors(source)))
    assert set(reverse)==set(residual)
    pols=prefix+"LineFactors"
    lines=["module","",*(f"public import E827FiveAnchorLean.{filename}{k}" for k in range(total)),
           "public import E827FiveAnchorLean.DiagonalElimination","","@[expose] public section","",
           "open EuclideanGeometry","open scoped EuclideanGeometry","namespace E827.FiveAnchor",
           "open Certificate Certificate.Dense","set_option maxHeartbeats 0","set_option maxRecDepth 65536","",
           f"def {pols} : List Coeffs := {pool(factors)}","",
           f"theorem {prefix}_line_candidates {{s t : ℝ}} (h : {hits} s t) : HasRoot t {pols} := by",
           f"  obtain ⟨f,hf,hz⟩ := h {prefix}Window{first} (by simp [{defs}])",
           f"  have keys : {prefix}Window{first}.candidates {prefix}Guards = [{','.join(f'{ident}{k}Base' for k in range(count))}] := by decide",
           f"  change f ∈ {prefix}Window{first}.candidates {prefix}Guards at hf","  rw [keys] at hf","  simp only [List.mem_cons,List.not_mem_nil,or_false] at hf",
           f"  have inc {{ps : List Coeffs}} (z : HasRoot t ps) (ok : ps.all (fun p => {pols}.contains p) = true) : HasRoot t {pols} := by",
           "    obtain ⟨p,hp,zp⟩ := z",
           "    exact ⟨p,by simpa using List.all_eq_true.mp ok p hp,zp⟩",
           "  rcases hf with "+" | ".join(["rfl"]*count),
           *(f"  · exact inc ({ident}{k}_root hz h) (by decide)" for k in range(count)),"",
           f"theorem {prefix}_degenerate {{s t : ℝ}} (h : {hits} s t) : diagonalDegeneracy {circle} s t := by",
           f"  obtain ⟨p,hp,z⟩ := {prefix}_line_candidates h",
           f"  simp only [{pols},List.mem_cons,List.not_mem_nil,or_false] at hp",
           "  rcases hp with "+" | ".join(["rfl"]*len(factors))]
    for p in factors:
        if p in ((-6,1),(6,1)):
            lines.extend(["  · left","    norm_num [value] at z",
                          f"    obtain rfl : t = {-p[0]} := by linarith","    norm_num"])
            continue
        k,s_factors=reverse[p]
        lines.extend([f"  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)",
                      f"        (f := {ident}{k}Base) (p := {lean_list(p)}) (by decide) z",
                      f"    obtain ⟨q,hq,qs⟩ := {ident}{k}_root base h"])
        if not s_factors:
            lines.append("    contradiction")
        elif circle==11 and p==(-36,1) and s_factors==[(-11,3)]:
            lines.extend(["    simp only [List.mem_singleton] at hq","    subst q",
                          "    right; left","    norm_num [value] at qs",
                          "    obtain rfl : s = 11/3 := by linarith","    exact circle11_at_eleven_thirds"])
        elif (circle,p) in ((11,(9,1)),(12,(-24,1))) and s_factors==[(-1,3)]:
            lines.extend(["    simp only [List.mem_singleton] at hq","    subst q","    right; right",
                          "    norm_num [value] at qs z","    obtain rfl : s = 1/3 := by linarith",
                          f"    obtain rfl : t = {-p[0]} := by linarith",f"    exact circle{circle}_at_one_third"])
        else:
            raise ValueError((p,s_factors))
    lines.extend(["",f"theorem {prefix}_pair_impossible {{S : Finset ℝ²}} (gp : InGeneralPosition (S : Set ℝ²))",
                  "    (bad : Bad S) (ha : ∀ j, anchor j ∈ S) {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)",
                  "    (hna : ∀ j, anchor j ≠ xy x y) (hnb : ∀ j, anchor j ≠ xy u v) (hne : xy x y ≠ xy u v)",
                  f"    (op : x*y ≠ 36) (oq : u*v ≠ 36) (sp : onSupport {circle} x y) (sq : onSupport 17 u v) : False :=",
                  f"  no_diagonal_pair_of_degeneracy {prefix}_valid {prefix}_eval {prefix}_degenerate",
                  "    gp bad ha hp hq hna hnb hne op oq sp sq","","end E827.FiveAnchor",""])
    (out_dir/f"Diagonal{circle}Excluded.lean").write_text("\n".join(lines))
    print(circle,count,total,len(factors))

if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--circle",type=int,choices=(11,12),required=True)
    parser.add_argument("--directory",type=Path,default=HERE)
    args=parser.parse_args()
    emit(args.circle,args.directory,args.directory)
