"""Propose two-coordinate elimination for one complete circle-line window pair."""
from argparse import ArgumentParser
from ast import literal_eval
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path

from generate_circle_line_fiber import read_windows
from generate_projections import witness
from generate_root_covers import HERE


def exponents(text):
    return tuple((tuple(e),z) for e,z in literal_eval(text))


def complexity(text):
    data=exponents(text)
    return (max(e[0] for e,_ in data)+1)*(max(e[1] for e,_ in data)+1)


def select_windows():
    available=read_windows()
    options=[
        (sum(map(complexity,a))*sum(map(complexity,b)),i,j,a,b)
        for (i,a),(j,b) in combinations(available.items(),2)
        if set(a).isdisjoint(b)
    ]
    _,i,j,a,b=min(options)
    return i,j,a,b


def emit_fiber(job):
    k,f,gs,destination,kernel=job
    decision="decide +kernel" if kernel else "decide"
    rows=[]
    proofs=[]
    names=[]
    f_terms=exponents(f)
    for j,g in enumerate(gs):
        g_terms=exponents(g)
        a,b=(witness(f_terms,g_terms,axis) for axis in (False,True))
        name=f"circleLineBranch{k}_{j}"
        names.append(name)
        rows.append(f"def {name} : SupportProjectionBranch := ⟨{g},{a},{b}⟩")
        proofs.append(f"theorem {name}_ok : {name}.check circleLineFactor{k} = true := by {decision}")
    prefix=f"circleLineFiber{k}"
    defs="\n".join(rows)
    checks="\n".join(proofs)
    ids=",\n  ".join(names)
    witnesses=", ".join(f"{name}_ok" for name in names)
    (destination/f"CircleLineProjectionBatch{k}.lean").write_text(f"""module

public import E827FiveAnchorLean.SupportProjectionCover

@[expose] public section

namespace E827.FiveAnchor

open Certificate

set_option maxHeartbeats 0
set_option maxRecDepth 32768

def circleLineFactor{k} : Sparse := {f}

{defs}

{checks}

def {prefix} : SupportProjectionFiber := ⟨circleLineFactor{k},1,[
  {ids}]⟩

theorem {prefix}_checked : {prefix}.branches.all (SupportProjectionBranch.check {prefix}.factor) = true := by
  simp only [{prefix},List.all_cons,List.all_nil,Bool.true_and,{witnesses}]

end E827.FiveAnchor
""")
    return k,len(gs)


def emit_summary(i,j,a,b,destination):
    lookups="\n".join(f"public import E827FiveAnchorLean.CircleLineProjectionBatch{k}" for k in range(len(a)))
    members=", ".join(f"circleLineFiber{k}" for k in range(len(a)))
    checks=",\n    ".join(f"fiberCheck{k}" for k in range(len(a)))
    key_proofs=[]
    for k in range(len(a)):
        name=f"circleLineFiber{k}"
        key_proofs.append(f"""  have fiberCheck{k} : {name}.check circleLineProjectionWindows = true := by
    change (decide ({name}.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow{j}.candidates circleLineGuards) &&
      {name}.branches.all (SupportProjectionBranch.check {name}.factor)) = true
    have key : {name}.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow{j}.candidates circleLineGuards := by decide
    rw [key,{name}_checked]
    rfl
""")
    keys="".join(key_proofs)
    (destination/"SupportCircleLineProjection.lean").write_text(f"""module

public import E827FiveAnchorLean.SupportCircleLineFiberData
{lookups}

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

set_option maxHeartbeats 0
set_option maxRecDepth 32768

def circleLineProjectionWindows : List (List Sparse) :=
  [circleLineWindow{i}.candidates circleLineGuards,circleLineWindow{j}.candidates circleLineGuards]

def circleLineTable : SupportProjectionTable := ⟨0,[{members}]⟩

theorem circleLineTable_count :
    (circleLineTable.fibers.map fun f => f.branches.length).sum = {len(a)*len(b)} := by decide

theorem circleLineTable_keys : circleLineTable.fibers.map SupportProjectionFiber.factor =
    circleLineWindow{i}.candidates circleLineGuards := by decide

theorem circleLineTable_checked : circleLineTable.check circleLineProjectionWindows = true := by
{keys}  change (decide (circleLineTable.fibers.map SupportProjectionFiber.factor =
    circleLineWindow{i}.candidates circleLineGuards) &&
    circleLineTable.fibers.all (SupportProjectionFiber.check circleLineProjectionWindows)) = true
  rw [circleLineTable_keys]
  simp only [decide_true,Bool.true_and,circleLineTable,List.all_cons,List.all_nil,{checks}]

theorem circleLine_finite_parameters {{S : Finset ℝ²}} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ i, anchor i ∈ S) (s t : ℝ)
    (hp : (supportChart 10 s).toPlane ∈ S) (hq : (supportChart 17 t).toPlane ∈ S)
    (hna : ∀ i, anchor i ≠ (supportChart 10 s).toPlane)
    (hnb : ∀ i, anchor i ≠ (supportChart 17 t).toPlane)
    (hne : (supportChart 10 s).toPlane ≠ (supportChart 17 t).toPlane)
    (offp : (supportChart 10 s).toPlane 0 * (supportChart 10 s).toPlane 1 ≠ 36)
    (offq : (supportChart 17 t).toPlane 0 * (supportChart 17 t).toPlane 1 ≠ 36) :
    (s,t) ∈ circleLineTable.grid := by
  apply circleLineTable.mem_grid circleLineTable_checked
  intro fs hfs
  simp only [circleLineProjectionWindows,List.mem_cons,List.not_mem_nil,or_false] at hfs
  rcases hfs with rfl | rfl
  · exact circleLine_candidate_zero gp bad ha s t hp hq hna hnb hne offp offq
      (w := circleLineWindow{i}) (by simp [circleLineWindows])
  · exact circleLine_candidate_zero gp bad ha s t hp hq hna hnb hne offp offq
      (w := circleLineWindow{j}) (by simp [circleLineWindows])

end E827.FiveAnchor
""")


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--directory",type=Path,default=HERE)
    parser.add_argument("--jobs",type=int,default=4)
    args=parser.parse_args()
    i,j,a,b=select_windows()
    args.directory.mkdir(parents=True,exist_ok=True)
    print("Windows",i,j,"selected factor pairs",len(a)*len(b),flush=True)
    jobs=[(k,f,b,args.directory,k==len(a)-1) for k,f in enumerate(a)]
    with ProcessPoolExecutor(args.jobs) as executor:
        for k,n in executor.map(emit_fiber,jobs):
            print(k,n,flush=True)
    emit_summary(i,j,a,b,args.directory)


if __name__ == "__main__":
    main()
