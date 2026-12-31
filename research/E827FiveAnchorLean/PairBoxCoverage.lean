module

public import E827FiveAnchorLean.SupportPairRoots
public import E827FiveAnchorLean.GuardedWindow

/-! Bind real solutions to the original 499-row table. A refined root
interval must lie inside the endpoint interval of the actual saved row. -/

@[expose] public section

namespace E827.FiveAnchor

open Certificate Certificate.Dense

def bandInterval (d : ℤ) (b : ℤ × ℤ) : Interval :=
  ⟨(b.1 : ℚ)/(d : ℚ),(b.2 : ℚ)/(d : ℚ)⟩

theorem bandInterval_contains {d : ℤ} {b : ℤ × ℤ} {x : ℝ} :
    (bandInterval d b).contains x ↔ x ∈ Set.Icc ((b.1 : ℝ)/d) ((b.2 : ℝ)/d) := by
  simp [bandInterval,Interval.contains,Set.mem_Icc]

def Represents (r : PointRef) (x : ℝ) : Prop :=
  ∃ e, endpoint r = some e ∧ x ∈ endpointSet e ∧ value x e.coeffs = 0

def refIncludes (r : PointRef) (p : Coeffs) (B : Interval) : Bool :=
  match endpoint r with
  | none => false
  | some e =>
    let saved := bandInterval e.cover.denominator e.band
    decide (e.coeffs = p ∧ saved.lo ≤ B.lo ∧ B.hi ≤ saved.hi)

theorem represents_of_includes {r : PointRef} {p : Coeffs} {B : Interval}
    (ok : refIncludes r p B = true) {x : ℝ} (hx : B.contains x) (hz : value x p = 0) : Represents r x := by
  unfold refIncludes at ok
  cases he : endpoint r with
  | none => simp [he] at ok
  | some e =>
    obtain ⟨eq,lo,hi⟩ : e.coeffs = p ∧ (bandInterval e.cover.denominator e.band).lo ≤ B.lo ∧
        B.hi ≤ (bandInterval e.cover.denominator e.band).hi := by simpa [he] using ok
    refine ⟨e,he,bandInterval_contains.mp ⟨?_,?_⟩,eq.symm ▸ hz⟩
    · exact (by exact_mod_cast lo : ((bandInterval e.cover.denominator e.band).lo : ℝ) ≤ B.lo).trans hx.1
    · exact hx.2.trans (by exact_mod_cast hi)

def windowBox (A B : Interval) (fs : List Sparse) : Bool :=
  fs.all (fun f => (bound (fun i => if i = 0 then A else B) f).excludesZero)

theorem windowBox_no_hit {A B : Interval} {fs : List Sparse} (ok : windowBox A B fs = true)
    {s t : ℝ} (hs : A.contains s) (ht : B.contains t)
    (hit : ∃ f ∈ fs, eval (coordinateAssignment s t) f = 0) : False := by
  obtain ⟨f,hf,z⟩ := hit
  apply no_root_in_box (fun i => if i = 0 then A else B) (coordinateAssignment s t) ?_ f
    (List.all_eq_true.mp ok f hf) z
  intro i
  by_cases h : i = 0 <;> simp [coordinateAssignment,h,hs,ht]

def TwoRefMatch (i j : SupportID) (s t : ℝ) : Prop :=
  ∃ r ∈ pairRefs, r.1.support = i ∧ r.2.support = j ∧ Represents r.1 s ∧ Represents r.2 t

structure SavedTwoBands where
  index : ℕ
  p : Coeffs
  cover : Cover
  low : ℤ × ℤ
  high : ℤ × ℤ

def SavedTwoBands.refMatch (r : SavedTwoBands) (i j : SupportID) (k : ℕ) (b : ℤ × ℤ) : Bool :=
  let u : PointRef := ⟨i,r.index,k⟩
  let v : PointRef := ⟨j,r.index,k⟩
  let B := bandInterval r.cover.denominator b
  decide ((u,v) ∈ pairRefs) && refIncludes u r.p B && refIncludes v r.p B

theorem SavedTwoBands.refMatch_sound {r : SavedTwoBands} {i j : SupportID} {k : ℕ} {b : ℤ × ℤ}
    (ok : r.refMatch i j k b = true) {s t : ℝ}
    (hs : (bandInterval r.cover.denominator b).contains s) (ht : (bandInterval r.cover.denominator b).contains t)
    (zs : value s r.p = 0) (zt : value t r.p = 0) : TwoRefMatch i j s t := by
  let u : PointRef := ⟨i,r.index,k⟩
  let v : PointRef := ⟨j,r.index,k⟩
  let B := bandInterval r.cover.denominator b
  obtain ⟨mem,left,right⟩ : (u,v) ∈ pairRefs ∧ refIncludes u r.p B = true ∧ refIncludes v r.p B = true := by
    simpa [refMatch,u,v,B,and_assoc] using ok
  exact ⟨(u,v),mem,rfl,rfl,represents_of_includes left hs zs,represents_of_includes right ht zt⟩

def SavedTwoBands.valid (r : SavedTwoBands) (i j : SupportID) (fs gs : List Sparse) : Bool :=
  let A := bandInterval r.cover.denominator r.low
  let B := bandInterval r.cover.denominator r.high
  r.cover.check r.p && decide (intervals r.cover.start r.cover.segments = [r.low,r.high]) &&
    r.refMatch i j 0 r.low && r.refMatch i j 1 r.high && windowBox A B fs && windowBox B A gs

theorem SavedTwoBands.match_of_roots {r : SavedTwoBands} {i j : SupportID} {fs gs : List Sparse}
    (ok : r.valid i j fs gs = true) {s t : ℝ} (zs : value s r.p = 0) (zt : value t r.p = 0)
    (fHit : ∃ f ∈ fs, eval (coordinateAssignment s t) f = 0)
    (gHit : ∃ g ∈ gs, eval (coordinateAssignment s t) g = 0) : TwoRefMatch i j s t := by
  let A := bandInterval r.cover.denominator r.low
  let B := bandInterval r.cover.denominator r.high
  obtain ⟨cover,bands,lo,hi,ab,ba⟩ : r.cover.check r.p = true ∧
      intervals r.cover.start r.cover.segments = [r.low,r.high] ∧
      r.refMatch i j 0 r.low = true ∧ r.refMatch i j 1 r.high = true ∧
      windowBox A B fs = true ∧ windowBox B A gs = true := by simpa [valid,A,B,and_assoc] using ok
  have split {x : ℝ} (z : value x r.p = 0) : A.contains x ∨ B.contains x := by
    obtain ⟨b,hb,hx⟩ := Cover.covers cover z
    rw [bands] at hb
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hb
    rcases hb with rfl | rfl
    · exact Or.inl (bandInterval_contains.mpr hx)
    · exact Or.inr (bandInterval_contains.mpr hx)
  rcases split zs with sa | sb <;> rcases split zt with ta | tb
  · exact refMatch_sound lo sa ta zs zt
  · exact False.elim (windowBox_no_hit ab sa tb fHit)
  · exact False.elim (windowBox_no_hit ba sb ta gHit)
  · exact refMatch_sound hi sb tb zs zt

end E827.FiveAnchor
