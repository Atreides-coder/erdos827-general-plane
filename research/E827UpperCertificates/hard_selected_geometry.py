"""Generate the real interpretation of each original constraint needed by an LRAT refutation."""
import argparse
import json
from pathlib import Path
from hard_inputs import model
from hard_real_inputs import logsum, numbers, row_proof, sign_name
from order_support import Q, FIVE


def generate(mask, used_file, output):
    indices=json.loads(used_file.read_text())
    assert sorted(set(indices)) == indices
    rows=model(mask)
    offset=len(rows)-len(FIVE)
    body=[f"import HardUsed{mask}\nimport E827UpperPackedWindows\n\n",
          "/-! Actual geometric interpretations for the constraints occurring in this chamber's certificate. -/\n",
          f"namespace E827Hard.M{mask}\nset_option maxRecDepth 50000\nset_option maxHeartbeats 5000000\n"]
    relevant=set()
    for n in indices:
        typ,*args=rows[n][0]
        if typ=="base": relevant.add(tuple(args[-1]))
        if typ=="sign": relevant.add(tuple(args[1]))
    for q in sorted(relevant):
        high=bool(mask>>Q.index(q)&1)
        term=logsum(q)
        prop=f"0 < {term}" if high else f"{term} < 0"
        body.append(f"private theorem {sign_name(q)} {{x : Fin 7 → ℝ}} (matched : Matches x {mask}) :\n"
                    f"    {prop} :=\n  sign{'High' if high else 'Low'} matched {numbers(q)} "
                    "(by decide) (by decide) (by decide) (by decide)\n")
    body.append(f"theorem real_selected_inputs (x : Fin 7 → ℝ) (hp : ∀ i, 0 < x i) (ord : StrictMono x)\n"
                f"    (matched : Matches x {mask}) (ng : ¬Good x) :\n"
                f"    ∀ i : Fin {len(indices)}, Input (realVars x) (used i)\n")
    for i,n in enumerate(indices):
        mark,_=rows[n]
        if mark[0]=="window":
            five=", ".join(map(str,FIVE[mark[1]]))
            p=f"exact packed_window x hp ord matched ng ![{five}] (Fin.strictMono_iff_lt_succ.mpr (by decide))"
        else:
            p=row_proof(mark,mask,n,offset)
        body.append(f"  | ⟨{i}, _⟩ => by\n    {p}\n")
    body.append(f"  | ⟨_ + {len(indices)}, h⟩ => by omega\nend E827Hard.M{mask}\n")
    output.mkdir(exist_ok=True,parents=True)
    (output/f"HardRealSelected{mask}.lean").write_text("".join(body))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mask",type=int)
    p.add_argument("--used",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    generate(a.mask,a.used,a.output)
