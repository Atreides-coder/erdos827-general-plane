"""Specialise the checked twenty-option lemma to the 21 actual five-subsets."""
from argparse import ArgumentParser
from pathlib import Path
from hard_inputs import model
from order_support import FIVE


def generate(mask, out):
    start = len(model(mask))-len(FIVE)
    name=f"HardWindows{mask}"
    header=f"""import E827UpperPackedWindows
import HardInput{mask}

namespace E827Hard.M{mask}

set_option maxRecDepth 30000
set_option maxHeartbeats 3000000

theorem all_windows (x : Fin 7 → ℝ) (hp : ∀ i, 0 < x i) (ord : StrictMono x)
    (matched : Matches x {mask}) (ng : ¬Good x) :
    ∀ k : Fin 21, Input (realVars x) ({start} + k.val) := by
  intro k
  fin_cases k
"""
    rows=[]
    for five in FIVE:
        entry=", ".join(map(str,five))
        rows.append(f"  · exact packed_window x hp ord matched ng ![{entry}] (Fin.strictMono_iff_lt_succ.mpr (by decide))")
    out.mkdir(exist_ok=True,parents=True)
    (out/(name+".lean")).write_text(header+"\n".join(rows)+f"\n\nend E827Hard.M{mask}\n")


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("mask",type=int)
    p.add_argument("--output",type=Path,required=True)
    arg=p.parse_args()
    generate(arg.mask,arg.output)
