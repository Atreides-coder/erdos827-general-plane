"""Propose dyadic root isolators and gap subdivisions for the saved point pairs.

Arb proposes the intervals. Every interval, including the gaps and the two
unbounded tails, is checked again in Lean using exact integer arithmetic.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
from itertools import groupby
import argparse
import json

from flint import ctx, fmpz_poly

HERE = Path(__file__).resolve().parent


def add(a, b):
    small, large = (a, b) if len(a) <= len(b) else (b, a)
    return [u+v for u,v in zip(small,large)] + large[len(small):]


def times_lin(a, b, p):
    return add([a*c for c in p], [0]+[b*c for c in p])


def hom(p, a, b, c, d):
    q, r = [], [1]
    for u in reversed(p):
        q = add([u*v for v in r], times_lin(a,b,q))
        r = times_lin(c,d,r)
    return q


def same_sign(p):
    return bool(p) and ((p[0] > 0 and all(x >= 0 for x in p)) or
                        (p[0] < 0 and all(x <= 0 for x in p)))


def at(p,a,d):
    val, power = 0, 1
    for c in reversed(p):
        val = c*power + a*val
        power *= d
    return val


def gap(p,a,b,d):
    return same_sign(hom(p,a,b,d,d)) and at(p,b,d) != 0


def nonzero_bands(p,a,b,d):
    if a == b:
        return []
    if gap(p,a,b,d):
        return [(b,False)]
    if b-a == 1:
        raise ValueError("subdivision requires finer dyadic endpoints")
    mid = (a+b)//2
    return nonzero_bands(p,a,mid,d)+nonzero_bands(p,mid,b,d)


def make_cover(p, min_bits=8):
    proposed = [(index,z.real) for index,(z,_) in
                enumerate((item for item in fmpz_poly(p).complex_roots() if item[0].imag.is_zero()))]
    ordered = sorted(proposed,key=lambda item:item[1].mid())
    deriv = [i*a for i,a in enumerate(p) if i]
    for bits in range(min_bits,55,4):
        d = 1<<bits
        bands=[]
        for i,r in ordered:
            ctr=int((r.mid()*d).floor().unique_fmpz())
            a,b=ctr-1,ctr+2
            if at(p,a,d)*at(p,b,d)>=0 or not gap(deriv,a,b,d):
                break
            if bands and a<=bands[-1][2]:
                break
            bands.append((i,a,b))
        else:
            a = (bands[0][1]//d-1)*d if bands else -d
            b = (bands[-1][2]//d+2)*d if bands else d
            while not same_sign(hom(p,a,-d,d,0)):
                a = min(-d,2*a)
            while not same_sign(hom(p,b,d,d,0)):
                b = max(d,2*b)
            cursor=a
            chain=[]
            try:
                for i,l,r in bands:
                    chain += nonzero_bands(p,cursor,l,d)
                    chain.append((r,True))
                    cursor=r
                chain += nonzero_bands(p,cursor,b,d)
            except ValueError:
                continue
            return (d,a,chain,sorted(bands))
    raise RuntimeError(f"no cover found: {p}")


def lean_list(rows):
    return "["+",".join(map(str,rows))+"]"


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit",type=int)
    options=parser.parse_args()
    data=json.loads((HERE/"same_group_candidate_data.json").read_text())
    polynomials=sorted({tuple(v["coefficients_ascending"]) for pair in data["pairs"] for v in pair},
                       key=lambda p:(len(p),p))
    if options.limit:
        polynomials=polynomials[:options.limit]
    ctx.prec=256
    result=[]
    for p in polynomials:
        result.append((p,make_cover(list(p))))
    for k in range(0,len(result),8):
        batch=result[k:k+8]
        ident=k//8
        records=[]
        for p,(d,a,chain,_) in batch:
            rows="["+",".join(f"⟨{r},{str(b).lower()}⟩" for r,b in chain)+"]"
            records.append(f"  ({lean_list(p)},⟨{d},{a},{rows}⟩)")
        (HERE/f"RootBatch{ident}.lean").write_text(f"""module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch{ident} : List (Coeffs × Cover) := [
"""+",\n".join(records)+f"""]

theorem rootBatch{ident}_checked : rootBatch{ident}.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
""")
    (HERE/"certified_root_cover_inputs.json").write_text(json.dumps(
        [{"coefficients":p,"denominator":d,"root_bands_by_original_index":bands}
         for p,(d,a,chain,bands) in result],separators=(",",":"))+"\n")
    print(len(result),"polynomials,",sum(len(w[3]) for _,w in result),"isolators,",
          sum(len(w[2]) for _,w in result),"bands in all.")
    print("Subdivisions per polynomial",sorted(Counter(len(w[2]) for _,w in result).items()))


if __name__=="__main__":
    main()
