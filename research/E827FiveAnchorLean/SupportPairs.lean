module

public import E827FiveAnchorLean.SupportChart

/-! General position limits occupancy of a circle or line support to one
new point. The same-block ordered pairs reduce to 31 unordered curve choices. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
open E827.FiveAnchor.Certificate

namespace E827.FiveAnchor

def CircleTest (i : SupportID) : Prop :=
  let m := supportModel i
  m.xx = m.yy ∧ m.xy = (0,0) ∧ m.xx = (m.xx.1,0) ∧ m.xx.1 ≠ 0

instance (i : SupportID) : Decidable (CircleTest i) := by
  unfold CircleTest
  infer_instance

theorem circleTest_checked (i : SupportID) (h : i.val < 15) : CircleTest i := by
  revert i
  decide

theorem cospherical_of_circleConic {F : Conic}
    (he : F.xx = F.yy) (hm : F.xy = 0) (hn : F.xx ≠ 0)
    (a b p q : ℝ²) (ha : F.value (a 0) (a 1) = 0) (hb : F.value (b 0) (b 1) = 0)
    (hp : F.value (p 0) (p 1) = 0) (hq : F.value (q 0) (q 1) = 0) :
    Cospherical ({a,b,p,q} : Set ℝ²) := by
  let o := xy (-F.lx / (2*F.xx)) (-F.ly / (2*F.xx))
  have same (z : ℝ²) (hz : F.value (z 0) (z 1) = 0) : dist z o = dist a o := by
    apply (sq_eq_sq₀ dist_nonneg dist_nonneg).mp
    rw [dist_sq,dist_sq]
    simp only [normSq,o,xy_zero,xy_one]
    field_simp
    unfold Conic.value at ha hz
    rw [← he,hm] at ha hz
    linear_combination -4*F.xx*(ha-hz)
  refine ⟨o,dist a o,?_⟩
  intro z hz
  simp only [Set.mem_insert_iff,Set.mem_singleton_iff] at hz
  rcases hz with rfl | rfl | rfl | rfl
  · rfl
  · exact same _ hb
  · exact same _ hp
  · exact same _ hq

theorem chord_model_zeros (i : SupportID) (hi : i ≠ 17) :
    (supportModel i).conic.value (anchor (chordIndices i).1 0) (anchor (chordIndices i).1 1) = 0 ∧
    (supportModel i).conic.value (anchor (chordIndices i).2 0) (anchor (chordIndices i).2 1) = 0 := by
  let m := supportModel i
  let A := anchorCoords (chordIndices i).1
  let B := anchorCoords (chordIndices i).2
  have hc := chartTests_checked i hi
  unfold ChartTests at hc
  change m.conic.value (A.1 : ℝ) (A.2 : ℝ) = 0 ∧ m.conic.value (B.1 : ℝ) (B.2 : ℝ) = 0
  rw [← m.valueInt_sound,← m.valueInt_sound,hc.2.2.1,hc.2.2.2.1]
  simp [QCoeff.atRoot]

theorem on_line_iff (x y : ℝ) : onSupport 17 x y ↔ x = y := by
  rw [← sub_eq_zero]
  simp [onSupport,supportEquation,Term.eval,Exponents.eval,extendedAssignment,
    coordinateAssignment,sub_eq_add_neg,mul_comm]

theorem support_no_two {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (ha : ∀ j, anchor j ∈ S) {i : SupportID} (hc : i.val < 15 ∨ i = 17)
    {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)
    (hp' : ∀ j, anchor j ≠ xy x y) (hq' : ∀ j, anchor j ≠ xy u v)
    (hne : xy x y ≠ xy u v) (hs : onSupport i x y) (ht : onSupport i u v) : False := by
  rcases hc with hc | rfl
  · let m := supportModel i
    let a := anchor (chordIndices i).1
    let b := anchor (chordIndices i).2
    have hi : i ≠ 17 := by intro e; subst i; omega
    have test := circleTest_checked i hc
    change m.xx = m.yy ∧ m.xy = (0,0) ∧ m.xx = (m.xx.1,0) ∧ m.xx.1 ≠ 0 at test
    obtain ⟨he,hm,hn,hz⟩ := test
    have hE : m.conic.xx = m.conic.yy := congrArg (QCoeff.atRoot m.sqrt) he
    have hM : m.conic.xy = 0 := by
      change QCoeff.atRoot m.sqrt m.xy = 0
      simp [hm,QCoeff.atRoot]
    have hN : m.conic.xx ≠ 0 := by
      change QCoeff.atRoot m.sqrt m.xx ≠ 0
      rw [hn]
      simpa [QCoeff.atRoot] using hz
    have hab : a ≠ b := fun eq => (chartTests_checked i hi).2.1 (anchor_injective eq)
    obtain ⟨hA,hB⟩ := chord_model_zeros i hi
    have co := cospherical_of_circleConic hE hM hN a b (xy x y) (xy u v) hA hB
      ((onSupport_iff_model i x y).mp hs) ((onSupport_iff_model i u v).mp ht)
    have mem : a ∈ S ∧ b ∈ S ∧ xy x y ∈ S ∧ xy u v ∈ S :=
      ⟨ha _,ha _,hp,hq⟩
    exact gp.2 _ (by simpa [Set.insert_subset_iff] using mem)
      (Set.ncard_eq_four.mpr ⟨a,b,xy x y,xy u v,hab,hp' _,hq' _,hp' _,hq' _,hne,rfl⟩) co
  · have hxy := (on_line_iff x y).mp hs
    have huv := (on_line_iff u v).mp ht
    have z : area (anchor 1) (xy x y) (xy u v) = 0 := by
      simp [area,anchor,anchorCoords,hxy,huv]
    exact area_ne_zero_of_generalPosition gp (ha 1) hp hq (hp' 1) (hq' 1) hne z

def SameBlockPair (i j : SupportID) : Prop :=
  i ≤ j ∧ block i = block j ∧ (i ≠ j ∨ i = 15 ∨ i = 16)

instance (i j : SupportID) : Decidable (SameBlockPair i j) := by
  unfold SameBlockPair
  infer_instance

def sameBlockPairs : List (SupportID × SupportID) :=
  ((List.finRange 18).flatMap fun i => (List.finRange 18).map (i,·)).filter
    fun ij => decide (SameBlockPair ij.1 ij.2)

theorem sameBlockPairs_count : sameBlockPairs.length = 31 := by decide

theorem mem_sameBlockPairs {i j : SupportID} :
    (i,j) ∈ sameBlockPairs ↔ SameBlockPair i j := by
  simp [sameBlockPairs, Prod.mk.injEq]

theorem ordered_support_pair_mem {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (ha : ∀ j, anchor j ∈ S) {i j : SupportID} (hord : i ≤ j) (hblock : block i = block j)
    {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)
    (hp' : ∀ k, anchor k ≠ xy x y) (hq' : ∀ k, anchor k ≠ xy u v)
    (hne : xy x y ≠ xy u v) (hs : onSupport i x y) (ht : onSupport j u v) :
    (i,j) ∈ sameBlockPairs := by
  apply mem_sameBlockPairs.mpr
  refine ⟨hord,hblock,?_⟩
  by_cases h : i = j
  · subst j
    right
    by_contra! hh
    have limits : ∀ k : SupportID, k ≠ 15 → k ≠ 16 → k.val < 15 ∨ k = 17 := by decide
    exact support_no_two gp ha (limits i hh.1 hh.2) hp hq hp' hq' hne hs ht
  · exact Or.inl h

end E827.FiveAnchor
