"""Translate the unnormalised hard-case inputs to the corresponding real geometric lemmas."""
import argparse
from pathlib import Path
from hard_inputs import model
from order_support import Q

REPRESENTATIVES = (34293612544,34327166976,34327199744,34343976960,34327200256)


def numbers(items):
    return " ".join(map(str, items))


def logsum(indices):
    return " + ".join(f"L (realVars x) {i}" for i in indices)


def sign_name(q):
    return "four" + "".join(map(str,q))


def row_proof(mark, mask, idx, first_window):
    kind, *args = mark
    if kind == "window":
        return f"exact windows {idx-first_window}"
    if kind == "sign":
        return f"exact {sign_name(args[1])} matched"
    if kind == "increasing":
        return f"exact geoInc x hp ord (show ({args[0]} : Fin 7) < {args[0]+1} by decide)"
    if kind == "monge":
        return f"exact geoMonge x hp ord {numbers(args)} (by decide) (by decide)"
    if kind.startswith("swap"):
        proj = "1" if kind == "swap_lt" else "2"
        return f"exact (geoSwap x hp ord {numbers(args)} (by decide)).{proj}"
    if kind != "base":
        raise ValueError(mark)
    a,b,u,v,sg,q = args
    dest = sorted((a,b,u,v))
    lo,hi = (q,dest) if sg == 1 else (dest,q)
    assert all(s <= t for s,t in zip(lo,hi))
    facts = [sign_name(q)+" matched"]
    for s,t in zip(lo,hi):
        if s != t:
            facts.append(f"geoInc x hp ord (show ({s} : Fin 7) < {t} by decide)")
    premise = f"(geoSwap x hp ord {u} {v} {a} {b} (by decide)).1.mpr" if sg == 1 else f"geoSwap_negative x hp ord {u} {v} {a} {b} (by decide)"
    return f"apply {premise}\n    linarith only [{', '.join(facts)}]"


def generate(mask, output):
    rows = model(mask)
    start = len(rows) - 21
    name = f"HardRealInputs{mask}"
    body = [f"import HardInput{mask}\nimport E827UpperHardCoordinates\n",
            f"namespace E827Hard.M{mask}\n\nset_option maxRecDepth 20000\n"]
    for n,q in enumerate(Q):
        high = bool(mask >> n & 1)
        term = logsum(q)
        prop = f"0 < {term}" if high else f"{term} < 0"
        body.append(f"private theorem {sign_name(q)} {{x : Fin 7 → ℝ}} (matched : Matches x {mask}) :\n"
                    f"    {prop} :=\n  sign{'High' if high else 'Low'} matched {numbers(q)} (by decide) (by decide) (by decide) (by decide)\n")
    body.append(f"def Windows (v : Vars) : Prop := ∀ k : Fin 21, Input v ({start}+k.val)\n")
    chunks = [rows[j:j+32] for j in range(0,len(rows),32)]
    for k,chunk in enumerate(chunks):
        uses = {m[0][0] for m in chunk}
        needed = (" (hp : ∀ i, 0 < x i) (ord : StrictMono x)" if uses-{"sign","window"} else "")
        needed += (f" (matched : Matches x {mask})" if uses & {"sign","base"} else "")
        needed += (" (windows : Windows (realVars x))" if "window" in uses else "")
        body.append(f"private theorem validBlock{k} (x : Fin 7 → ℝ){needed} :\n"
                    f"    ∀ j, block{k} (realVars x) j\n")
        for j,(mark,_) in enumerate(chunk):
            proof=row_proof(mark,mask,32*k+j,start)
            body.append(f"  | {j} => by\n    {proof}\n")
        body.append(f"  | _ + {len(chunk)} => trivial\n")
    body.append(f"theorem all_inputs (x : Fin 7 → ℝ) (hp : ∀ i, 0 < x i) (ord : StrictMono x)\n"
                f"    (matched : Matches x {mask}) (windows : Windows (realVars x)) : ∀ j, Input (realVars x) j := by\n"
                "  intro j\n  unfold Input\n  generalize j/32 = n\n  match n with\n")
    for k,chunk in enumerate(chunks):
        uses={m[0][0] for m in chunk}
        needed=(" hp ord" if uses-{"sign","window"} else "")
        needed+=(" matched" if uses & {"sign","base"} else "")
        needed+=(" windows" if "window" in uses else "")
        body.append(f"  | {k} => exact validBlock{k} x{needed} _\n")
    body.append(f"  | _ + {len(chunks)} => trivial\n\nend E827Hard.M{mask}\n")
    output.mkdir(exist_ok=True,parents=True)
    (output/(name+".lean")).write_text("".join(body))


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mask", type=int)
    parser.add_argument("--output", type=Path, required=True)
    ns=parser.parse_args()
    generate(ns.mask, ns.output)
