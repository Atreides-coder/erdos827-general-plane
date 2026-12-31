module

public import E827FiveAnchorLean.EndpointChart
public import E827FiveAnchorLean.PairBoxCoverage

/-! A certified dyadic box for any point represented by a stored root. -/

@[expose] public section

open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate Certificate.Dense

def refinedParameter (r : PointRef) (d a b : ℤ) : Bool :=
  match endpoint r with
  | none => false
  | some e => decide (0 < d ∧ a < b) && isolating e.coeffs a b d &&
      refIncludes r e.coeffs (bandInterval d (a,b))

theorem refinedParameter_contains {r : PointRef} {s : ℝ} (hs : Represents r s) {d a b : ℤ}
    (good : refinedParameter r d a b = true) : (bandInterval d (a,b)).contains s := by
  obtain ⟨e,he,old,z⟩ := hs
  obtain ⟨⟨hd,hab⟩,iso,inc⟩ : (0 < d ∧ a < b) ∧ isolating e.coeffs a b d = true ∧
      refIncludes r e.coeffs (bandInterval d (a,b)) = true := by simpa [refinedParameter,he,and_assoc] using good
  obtain ⟨t,⟨ht,zt⟩,_⟩ := isolating_unique hd hab iso
  have inside := bandInterval_contains.mpr ht
  obtain ⟨f,hf,ft,fz⟩ := represents_of_includes inc inside zt
  rw [he] at hf
  obtain rfl := Option.some.inj hf
  have st : s = t := (endpoint_unique he).unique ⟨old,z⟩ ⟨ft,fz⟩
  exact st ▸ inside

def boundsSqrt (rad : ℤ) (B : Interval) : Bool :=
  decide (0 ≤ B.lo ∧ 0 ≤ B.hi ∧ B.lo^2 ≤ (rad : ℚ) ∧ (rad : ℚ) ≤ B.hi^2 ∧ 0 ≤ rad)

theorem boundsSqrt_contains {rad : ℤ} {B : Interval} (h : boundsSqrt rad B = true) :
    B.contains (Real.sqrt (rad : ℝ)) := by
  obtain ⟨lo,hi,l,u,r⟩ := of_decide_eq_true h
  have L : (B.lo : ℝ)^2 ≤ (rad : ℝ) := by exact_mod_cast l
  have U : (rad : ℝ) ≤ (B.hi : ℝ)^2 := by exact_mod_cast u
  have H : 0 ≤ (B.hi : ℝ) := by exact_mod_cast hi
  have R := Real.sq_sqrt (by exact_mod_cast r : (0:ℝ) ≤ rad)
  have N := Real.sqrt_nonneg (rad : ℝ)
  constructor <;> nlinarith

def ratioFits (X Z B : Interval) : Bool :=
  let l := (Interval.point B.lo).mul Z
  let u := (Interval.point B.hi).mul Z
  decide ((0 < Z.lo ∧ l.hi ≤ X.lo ∧ X.hi ≤ u.lo) ∨ (Z.hi < 0 ∧ X.hi ≤ l.lo ∧ u.hi ≤ X.lo))

theorem ratioFits_contains {X Z B : Interval} {x z : ℝ} (good : ratioFits X Z B = true)
    (hx : X.contains x) (hz : Z.contains z) : B.contains (x/z) := by
  let l := (Interval.point B.lo).mul Z
  let u := (Interval.point B.hi).mul Z
  have L : l.contains ((B.lo : ℝ)*z) := Interval.mul_contains (Interval.point_contains B.lo) hz
  have U : u.contains ((B.hi : ℝ)*z) := Interval.mul_contains (Interval.point_contains B.hi) hz
  obtain ⟨pos,low,high⟩ | ⟨neg,low,high⟩ := of_decide_eq_true good
  · have zpos : 0 < z := (by exact_mod_cast pos : 0 < (Z.lo : ℝ)).trans_le hz.1
    exact ⟨(le_div_iff₀ zpos).mpr (L.2.trans ((by exact_mod_cast low : (l.hi : ℝ) ≤ X.lo).trans hx.1)),
      (div_le_iff₀ zpos).mpr (hx.2.trans ((by exact_mod_cast high : (X.hi : ℝ) ≤ u.lo).trans U.1))⟩
  · have zneg : z < 0 := hz.2.trans_lt (by exact_mod_cast neg : (Z.hi : ℝ) < 0)
    exact ⟨(le_div_iff_of_neg zneg).mpr (hx.2.trans ((by exact_mod_cast low : (X.hi : ℝ) ≤ l.lo).trans L.1)),
      (div_le_iff_of_neg zneg).mpr (U.2.trans ((by exact_mod_cast high : (u.hi : ℝ) ≤ X.lo).trans hx.1))⟩

structure EndpointBox where
  ref : PointRef
  paramLow : ℤ
  radicalLow : ℤ
  xLow : ℤ
  yLow : ℤ

def boxFineScale : ℤ := 2^144
def boxScale : ℤ := 2^64

def EndpointBox.parameter (e : EndpointBox) : Interval :=
  bandInterval boxFineScale (e.paramLow,e.paramLow+3)
def EndpointBox.radical (e : EndpointBox) : Interval :=
  bandInterval boxFineScale (e.radicalLow,e.radicalLow+1)
def EndpointBox.x (e : EndpointBox) : Interval := bandInterval boxScale (e.xLow,e.xLow+3)
def EndpointBox.y (e : EndpointBox) : Interval := bandInterval boxScale (e.yLow,e.yLow+3)

def EndpointBox.valid (e : EndpointBox) : Bool :=
  let i := e.ref.support
  let chart := endpointChart i
  let env := fun j : ℕ => if j = 0 then e.parameter else e.radical
  let z := bound env chart.z
  refinedParameter e.ref boxFineScale e.paramLow (e.paramLow+3) &&
    boundsSqrt (supportModel i).rad e.radical &&
    ratioFits (bound env chart.x) z e.x && ratioFits (bound env chart.y) z e.y

theorem EndpointBox.encloses {e : EndpointBox} (ok : e.valid = true) {t : ℝ} (h : Represents e.ref t) :
    e.x.contains ((supportChart e.ref.support t).toPlane 0) ∧
    e.y.contains ((supportChart e.ref.support t).toPlane 1) := by
  let i := e.ref.support
  let env := fun j : ℕ => if j = 0 then e.parameter else e.radical
  let assignment := coordinateAssignment t (supportModel i).sqrt
  let p := endpointChart i
  obtain ⟨par,rad,X,Y⟩ : refinedParameter e.ref boxFineScale e.paramLow (e.paramLow+3) = true ∧
      boundsSqrt (supportModel i).rad e.radical = true ∧
      ratioFits (bound env p.x) (bound env p.z) e.x = true ∧
      ratioFits (bound env p.y) (bound env p.z) e.y = true := by simpa [valid,i,env,p,and_assoc] using ok
  have ht : e.parameter.contains t := refinedParameter_contains h par
  have hr : e.radical.contains (supportModel i).sqrt := boundsSqrt_contains rad
  have all (j : ℕ) : (env j).contains (assignment j) := by
    by_cases h0 : j = 0 <;> simp [env,assignment,coordinateAssignment,h0,ht,hr]
  have z := bound_sound env assignment all p.z
  have x := ratioFits_contains X (bound_sound env assignment all p.x) z
  have y := ratioFits_contains Y (bound_sound env assignment all p.y) z
  change e.x.contains ((supportChart i t).toPlane 0) ∧ e.y.contains ((supportChart i t).toPlane 1)
  rw [← endpointChart_eval]
  exact ⟨x,y⟩

end E827.FiveAnchor
