"""Propose exact circle-line certificates for the slope 6*s + 7 = 0."""
from ast import literal_eval
from fractions import Fraction
from itertools import combinations
import re

from flint import ctx, fmpz_poly
from generate_root_covers import HERE, lean_list, make_cover
from generate_support_window_example import ST, sparse


def read_windows(source_path=HERE/"SupportCircleLineData.lean", prefix="circleLine"):
    source = source_path.read_text()
    forbidden = source.split(f"def {prefix}Guards",1)[1].split(f"theorem {prefix}Guards_checked",1)[0]
    excluded = set(re.findall(r"^  ⟨(\[.*?\]),\.",forbidden,re.M))
    windows={}
    for k,body in re.findall(r"def "+re.escape(prefix)+r"Window(\d) : GuardedWindow := ⟨\d,\[(.*?)\]⟩\n\ntheorem",
                             source,re.S):
        factors=[]
        for line in body.splitlines():
            if line.strip():
                s=line.strip().removesuffix(",")
                ls=literal_eval(s[1:-1].split(",",3)[3])
                factors.extend(filter(lambda f:f not in excluded,
                    (sparse(ST.from_dict({tuple(e):z for e,z in row})) for row in ls)))
        windows[int(k)]=factors
    assert len(windows) == 9
    return windows


def row_data(text):
    g=ST.from_dict({tuple(e):z for e,z in literal_eval(text)})
    m=g.degrees()[0]
    univariate=[0]*(g.degrees()[1]+1)
    for (i,j),z in g.terms():
        univariate[j]+=int(z)*(-7)**i*6**(m-i)
    r=fmpz_poly(univariate)
    if not r:
        return None
    unit,factors=r.factor()
    ps=[tuple(map(int,h.coeffs())) for h,n in factors for _ in range(n)]
    output=list(map(int,r.coeffs()))
    res=ST.from_dict({(0,j):z for j,z in enumerate(output) if z})
    anchor=6*ST.gen(0)+7
    quo,rem=divmod(res-6**m*g,anchor)
    assert not rem
    nonzero=next(t for t in range(len(output)+1) if r(t))
    row=f"⟨{text},{lean_list(output)},{sparse(quo)},[([0,0],{6**m})],{nonzero},{int(unit)},"
    row+="["+",".join(map(lean_list,ps))+"]⟩"
    return row,ps


def make_window(rows):
    ps=sorted({p for _,ls in rows for p in ls})
    covers=[]
    intervals=[]
    for p in ps:
        d,a,chain,bands=make_cover(list(p),min_bits=20)
        chain_code="["+",".join(f"⟨{b},{str(r).lower()}⟩" for b,r in chain)+"]"
        covers.append(f"({lean_list(p)},⟨{d},{a},{chain_code}⟩)")
        intervals.extend((Fraction(l,d),Fraction(h,d)) for _,l,h in bands)
    return [code for code,_ in rows],covers,intervals


def main():
    ctx.prec=256
    possible={}
    for k,factors in read_windows().items():
        rows=[row_data(g) for g in factors]
        if all(r is not None for r in rows):
            possible[k]=make_window(rows)
    eligible=[]
    for (i,a),(j,b) in combinations(possible.items(),2):
        if all(r < l2 or r2 < l for l,r in a[2] for l2,r2 in b[2]):
            eligible.append((sum(map(len,a))+sum(map(len,b)),i,j))
    _,i,j=min(eligible)
    sections=[]
    for k in (i,j):
        rows,covers,_=possible[k]
        r=",\n  ".join(rows)
        c=",\n  ".join(covers)
        sections.append(f"""def fiberWindow{k} : RationalWindow := {{
  rows := [
  {r}]
  covers := [
  {c}]
}}

theorem fiberWindow{k}_checked :
    fiberWindow{k}.check exampleSlope (circleLineWindow{k}.candidates circleLineGuards) = true := by
  decide
""")
    body="\n".join(sections)
    (HERE/"SupportCircleLineFiberData.lean").write_text(f"""module

public import E827FiveAnchorLean.RationalFiber
public import E827FiveAnchorLean.SupportCircleLine

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

set_option maxRecDepth 32768
set_option maxHeartbeats 0

def exampleSlope : Sparse := [([1,0],6),([0,0],7)]

{body}
theorem exampleSlopesBands_separate : (AllBands fiberWindow{i}.covers).separated
    (AllBands fiberWindow{j}.covers) = true := by decide

theorem circleLineSlope_excluded (s t : ℝ) (hs : eval (coordinateAssignment s t) exampleSlope = 0)
    (h₁ : ∃ f ∈ circleLineWindow{i}.candidates circleLineGuards, eval (coordinateAssignment s t) f = 0)
    (h₂ : ∃ f ∈ circleLineWindow{j}.candidates circleLineGuards, eval (coordinateAssignment s t) f = 0) :
    False := by
  obtain ⟨f,hf,hz⟩ := h₁
  obtain ⟨g,hg,hzero⟩ := h₂
  obtain ⟨a,ha,hta⟩ := fiberWindow{i}.projected_band fiberWindow{i}_checked hs hf hz
  obtain ⟨b,hb,htb⟩ := fiberWindow{j}.projected_band fiberWindow{j}_checked hs hg hzero
  exact Bands.no_shared_point exampleSlopesBands_separate ha hb hta htb

theorem circleLine_slope_ne {{S : Finset ℝ²}} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ i, anchor i ∈ S) (s t : ℝ)
    (hp : (supportChart 10 s).toPlane ∈ S) (hq : (supportChart 17 t).toPlane ∈ S)
    (hna : ∀ i, anchor i ≠ (supportChart 10 s).toPlane)
    (hnb : ∀ i, anchor i ≠ (supportChart 17 t).toPlane)
    (hne : (supportChart 10 s).toPlane ≠ (supportChart 17 t).toPlane)
    (offp : (supportChart 10 s).toPlane 0 * (supportChart 10 s).toPlane 1 ≠ 36)
    (offq : (supportChart 17 t).toPlane 0 * (supportChart 17 t).toPlane 1 ≠ 36) :
    s ≠ -(7/6) := by
  intro h
  have hz : eval (coordinateAssignment s t) exampleSlope = 0 := by
    norm_num [exampleSlope,Term.eval,Exponents.eval,coordinateAssignment,h]
  exact circleLineSlope_excluded s t hz
    (circleLine_candidate_zero gp bad ha s t hp hq hna hnb hne offp offq (w := circleLineWindow{i}) (by simp [circleLineWindows]))
    (circleLine_candidate_zero gp bad ha s t hp hq hna hnb hne offp offq (w := circleLineWindow{j}) (by simp [circleLineWindows]))

end E827.FiveAnchor
""")
    print("Windows",i,j,"checks",len(possible[i][0]),len(possible[j][0]),
          "real root bands",len(possible[i][2]),len(possible[j][2]))

if __name__ == "__main__":
    main()
