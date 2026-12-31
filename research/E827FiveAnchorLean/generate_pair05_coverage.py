"""Bind the 0/5 projections to ten specific ordered rows in the saved table."""
from argparse import ArgumentParser
from ast import literal_eval
from fractions import Fraction
from functools import cache
from pathlib import Path
import json
import re
from flint import ctx
from generate_circle_line_cuts import family, axis_sparse, pool
from generate_circle_line_projection import exponents
from generate_root_covers import HERE, lean_list, make_cover

INDEXES = (11, 12, 13, 15, 34)
PREFIX = "rational0And5"
ROWS = json.loads((HERE / "certified_root_cover_inputs.json").read_text())
POLYS = {tuple(ROWS[i]["coefficients"]): i for i in INDEXES}


def mul(a, b):
    products = [x*y for x in a for y in b]
    return min(products), max(products)


@cache
def power(interval, n):
    return (1, 1) if n == 0 else mul(power(interval, n-1), interval)


def separated(factor, left, right):
    low = high = 0
    for (i, j), c in exponents(factor):
        a, b = mul((c,c), mul(power(left, i), power(right, j)))
        low += a
        high += b
    return high < 0 or 0 < low


def header(imports):
    return ["module", "", *["public import E827FiveAnchorLean." + m for m in imports],
            "", "@[expose] public section", "", "open EuclideanGeometry", "open scoped EuclideanGeometry",
            "namespace E827.FiveAnchor", "open Certificate Certificate.Dense",
            "set_option maxHeartbeats 0", "set_option maxRecDepth 65536", ""]


def emit_boxes(directory, windows):
    ctx.prec = 256
    code = header(["PairBoxCoverage", "RationalPair0And5"])
    for p, index in POLYS.items():
        den, start, chain, roots = make_cover(list(p), min_bits=20)
        low, high = sorted((l,h) for _,l,h in roots)
        a, b = [tuple(Fraction(x,den) for x in band) for band in (low,high)]
        forward, backward = [next(w for w,fs in windows.items() if all(separated(f,x,y) for f in fs))
                             for x,y in ((a,b),(b,a))]
        segment = "[" + ",".join(f"⟨{r},{str(flag).lower()}⟩" for r,flag in chain) + "]"
        name = f"pair05Bands{index}"
        fs,gs = [f"({PREFIX}Window{w}.candidates {PREFIX}Guards)" for w in (forward,backward)]
        code.extend([f"def {name} : SavedTwoBands :=",
                     f"  ⟨{index},{lean_list(p)},⟨{den},{start},{segment}⟩,({low[0]},{low[1]}),({high[0]},{high[1]})⟩",
                     f"theorem {name}_valid : {name}.valid 0 5 {fs} {gs} = true := by decide +kernel",
                     f"theorem pair05_match{index} {{s t : ℝ}} (h : {PREFIX}Family.hits s t)",
                     f"    (zs : value s {lean_list(p)} = 0) (zt : value t {lean_list(p)} = 0) : TwoRefMatch 0 5 s t :=",
                     f"  SavedTwoBands.match_of_roots {name}_valid zs zt",
                     *[f"    (h {PREFIX}Window{w} (by simp [{PREFIX}Family,{PREFIX}Windows]))" for w in (forward,backward)], ""])
    (directory / "Pair0And5Boxes.lean").write_text("\n".join(code+["end E827.FiveAnchor",""]))


def emitted_factors(source):
    return sorted(tuple(p) for p in literal_eval(re.search(
        r"\(windows : rational0And5Family.hits s t\) : HasRoot [st] (\[.*?\]) := by",source)[1]))


def emit_cover(directory, windows):
    first = min(windows, key=lambda w:len(windows[w]))
    count = len(windows[first])
    files = list(directory.glob("Pair0And5Cut[0-9]*.lean"))
    assert len(files) == 51
    modules = [f"Pair0And5Cut{k}" for k in range(len(files))]
    results = [emitted_factors((directory/(m+".lean")).read_text()) for m in modules]
    factors = sorted({p for a in results[:count] for p in a})
    skip = {(-4,3), (1,3), (1,0,1), (347,117,428)}
    reverse = {p:k for k,p in enumerate((p for p in factors if p not in skip), count)}
    for p,k in reverse.items():
        assert f"def pair05Cut{k}Base : Sparse := {axis_sparse(p,0)}\n" in (directory/(modules[k]+".lean")).read_text()
    code = header(modules + ["Pair0And5Boxes", "Pair0And5Translation", "DiagonalElimination"])
    code += [f"def pair05Factors : List Coeffs := {pool(factors)}", "",
             "theorem pair05_t_candidates {s t : ℝ} (h : rational0And5Family.hits s t) : HasRoot t pair05Factors := by",
             f"  obtain ⟨f,hf,z⟩ := h {PREFIX}Window{first} (by simp [{PREFIX}Family,{PREFIX}Windows])",
             f"  have keys : {PREFIX}Window{first}.candidates {PREFIX}Guards = [{','.join(f'pair05Cut{k}Base' for k in range(count))}] := by decide",
             f"  change f ∈ {PREFIX}Window{first}.candidates {PREFIX}Guards at hf", "  rw [keys] at hf",
             "  simp only [List.mem_cons,List.not_mem_nil,or_false] at hf",
             "  have inc {ps : List Coeffs} (z : HasRoot t ps) (ok : ps.all (fun p => pair05Factors.contains p) = true) : HasRoot t pair05Factors := by",
             "    obtain ⟨p,hp,zp⟩ := z", "    exact ⟨p,by simpa using List.all_eq_true.mp ok p hp,zp⟩",
             "  rcases hf with "+" | ".join(["rfl"]*count),
             *(f"  · exact inc (pair05Cut{k}_root z h) (by decide)" for k in range(count)), "",
             "theorem pair05_t_exception {t : ℝ} (ht : t = 4/3 ∨ t = -1/3) :",
             "    (supportChart 5 t).toPlane 0 * (supportChart 5 t).toPlane 1 = 36 := by",
             "  rw [← rationalChart5T_eval 0 t]", "  rcases ht with rfl | rfl <;>",
             "    norm_num [rationalChart5T,HPoly.eval,HPoint.toPlane,coordinateAssignment,eval,Term.eval,Exponents.eval]", "",
             "theorem pair05_match {s t : ℝ} (h : rational0And5Family.hits s t)",
             "    (offq : (supportChart 5 t).toPlane 0 * (supportChart 5 t).toPlane 1 ≠ 36) : TwoRefMatch 0 5 s t := by",
             "  obtain ⟨p,hp,z⟩ := pair05_t_candidates h",
             "  simp only [pair05Factors,List.mem_cons,List.not_mem_nil,or_false] at hp",
             "  rcases hp with "+" | ".join(["rfl"]*len(factors))]
    for p in factors:
        if p in ((-4,3),(1,3)):
            side = "inl" if p==(-4,3) else "inr"
            code.extend(["  · norm_num [value] at z",f"    exact (offq (pair05_t_exception (Or.{side} (by linarith)))).elim"])
        elif p in skip:
            term = "t" if p==(1,0,1) else "(856*t+117)"
            code.extend(["  · norm_num [value] at z", f"    exfalso",f"    nlinarith [sq_nonneg {term}]"])
        else:
            k=reverse[p]
            code.extend([f"  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)",
                         f"        (f := pair05Cut{k}Base) (p := {lean_list(p)}) (by decide) z",
                         f"    obtain ⟨q,hq,qs⟩ := pair05Cut{k}_root base h"])
            if p in POLYS:
                assert results[k]==[p]
                code.extend(["    simp only [List.mem_singleton] at hq","    subst q", f"    exact pair05_match{POLYS[p]} h qs z"])
            else:
                assert not results[k]
                code.append("    contradiction")
    code += ["", "theorem pair05_table_complete {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))",
             "    (bad : Bad S) (ha : ∀ k, anchor k ∈ S) {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)",
             "    (hna : ∀ k, anchor k ≠ xy x y) (hnb : ∀ k, anchor k ≠ xy u v) (hne : xy x y ≠ xy u v)",
             "    (op : x*y ≠ 36) (oq : u*v ≠ 36) (sp : onSupport 0 x y) (sq : onSupport 5 u v) :",
             "    ∃ s t, (supportChart 0 s).toPlane = xy x y ∧ (supportChart 5 t).toPlane = xy u v ∧ TwoRefMatch 0 5 s t := by",
             "  obtain ⟨s,zp,ps⟩ := exists_supportChart 0 sp hna",
             "  obtain ⟨t,zq,qt⟩ := exists_supportChart 5 sq hnb",
             "  refine ⟨s,t,ps,qt,pair05_match ?_ ?_⟩",
             "  · apply PairWindowCatalogue.hits_of_bad rational0And5_valid (rationalChart0S_eval s t) (rationalChart5T_eval s t) zp zq gp bad ha",
             "    all_goals simpa only [ps,qt,xy_zero,xy_one]",
             "  · simpa only [qt,xy_zero,xy_one] using oq", "",
             "theorem pair05_table_count : (pairRefs.filter (fun r => r.1.support == 0 && r.2.support == 5)).length = 10 := by decide",
             "", "end E827.FiveAnchor",""]
    a = next(i for i,line in enumerate(code) if line.startswith("theorem pair05_table_complete"))
    b = next(i for i in range(a,len(code)) if code[i].lstrip().startswith("∃ s t,"))
    extra = [code[a].replace("pair05_table_complete","pair05_parallelogram"),*code[a+1:b],
             "    u = x+6 ∧ v = y-3 := by",
             "  obtain ⟨s,t,ps,qt,matchRows⟩ := pair05_table_complete gp bad ha hp hq hna hnb hne op oq sp sq",
             "  simpa only [ps,qt,xy_zero,xy_one] using pair05_refs_translate matchRows",""]
    code[-2:-2] = extra
    (directory/"Pair0And5Cover.lean").write_text("\n".join(code))

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("part",choices=("boxes","cover"))
    parser.add_argument("--directory",type=Path,default=HERE)
    args = parser.parse_args()
    windows = family((0,5))[-1]
    (emit_boxes if args.part=="boxes" else emit_cover)(args.directory,windows)
