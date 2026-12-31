"""Propose quadratic norm factorizations for the nonrational starting support pairs."""
from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

from generate_root_covers import HERE
from generate_support_window_example import ST,sparse
from Erdos827FiveAnchorClosure import parse_polynomial,singular_groups,field_polynomial,norm_factors

def read_groups(i,j,work):
    path=work/f"{i:02}-{j:02}.log"
    lines=path.read_text().splitlines() if path.exists() else singular_groups(i,j,work)
    assert "RESULT 1" in lines
    windows=[]
    for line in lines:
        if line=="WINDOW":
            windows.append([])
        elif line.startswith("POLY "):
            windows[-1].append(line[5:])
    return windows

def record(text,d):
    parsed=parse_polynomial(text)
    assert all(k<2 for (i,j,k),c in parsed.terms())
    a,b=[ST.from_dict({(i,j):c for (i,j,k),c in parsed.terms() if k==n}) for n in (0,1)]
    unit,parts=(a*a-d*b*b).factor()
    assert unit and set(norm_factors(text,(-d,0,1)))=={str(p) for p,n in parts}
    fs=",".join(sparse(p) for p,n in parts for _ in range(n))
    return f"⟨{sparse(a)},{sparse(b)},[],[],{int(unit)},[{fs}]⟩"

def emit(i,j,d,work,output):
    windows=read_groups(i,j,work)
    texts=sorted(set().union(*map(set,windows)))
    ids={text:k for k,text in enumerate(texts)}
    prefix=f"radical{i}And{j}"
    code=["module","","public import E827FiveAnchorLean.RadicalBlocks","","@[expose] public section","",
          "namespace E827.FiveAnchor","open Certificate","set_option maxHeartbeats 0","set_option maxRecDepth 32768",""]
    for k,text in enumerate(texts):
        name=f"{prefix}R{k}"
        code.extend([f"def {name} : RadicalFactor := {record(text,d)}",
                     f"theorem {name}_ok : {name}.singleCheck {d} = true := by decide +kernel"])
    for w,group in enumerate(windows):
        name=f"{prefix}W{w}"
        names=[f"{prefix}R{ids[text]}" for text in group]
        code.extend(["",f"def {name} : List RadicalFactor := [{','.join(names)}]",
                     f"theorem {name}_ok : {name}.all (RadicalFactor.singleCheck {d}) = true := by",
                     f"  simp only [{name},List.all_cons,List.all_nil,Bool.true_and,{','.join(t+'_ok' for t in names)}]"])
    names=[f"{prefix}W{w}" for w in range(len(windows))]
    code.extend(["",f"def {prefix}Windows : List (List RadicalFactor) := [{','.join(names)}]",
                 f"theorem {prefix}_checked : {prefix}Windows.all (fun w => w.all (RadicalFactor.singleCheck {d})) = true := by",
                 f"  simp only [{prefix}Windows,List.all_cons,List.all_nil,Bool.true_and,{','.join(w+'_ok' for w in names)}]","",
                 f"theorem {prefix}_norm_root {{w : List RadicalFactor}} (hw : w ∈ {prefix}Windows)",
                 f"    {{env : ℕ → ℝ}} (hit : ∃ g ∈ w, g.value env (Real.sqrt {d}) = 0) :",
                 "    ∃ p ∈ w.flatMap RadicalFactor.factors, eval env p = 0 :=",
                 f"  single_window_root (List.all_eq_true.mp {prefix}_checked w hw) (Real.sq_sqrt (by norm_num)) hit",
                 "","end E827.FiveAnchor",""])
    (output/f"NormPair{i}And{j}.lean").write_text("\n".join(code))
    print(i,j,d,len(windows),len(texts),sum(map(len,windows)),flush=True)

def main():
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("--singular-dir",type=Path)
    ap.add_argument("--directory",type=Path,default=HERE)
    a=ap.parse_args()
    a.directory.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory() as tmp:
        work=a.singular_dir or Path(tmp)
        for pts,d in [((1,2,13,14),4585),((6,7),61),((8,9),211)]:
            for i,j in combinations(pts,2):
                assert field_polynomial(i,j)==(-d,0,1)
                emit(i,j,d,work,a.directory)
if __name__=="__main__":
    main()
