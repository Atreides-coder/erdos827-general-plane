module

public import E827FiveAnchorLean.SupportCheck
public import E827FiveAnchorLean.Statement

/-! Use the checked window reductions on any bad set containing the five
scaled anchors. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
open E827.FiveAnchor.Certificate

namespace E827.FiveAnchor

theorem quartetIndex_inj (b : Bool) : Function.Injective (quartetIndex b) := by
  revert b
  decide

theorem window_injective (b : Bool) (x y : ℝ) (hf : ∀ i, anchor i ≠ xy x y) :
    Function.Injective (window b x y) := by
  intro i j h
  by_cases hi : i.val < 4 <;> by_cases hj : j.val < 4
  · unfold window at h
    rw [dite_eq_left hi,dite_eq_left hj] at h
    have eq := quartetIndex_inj b (anchor_injective h)
    exact Fin.ext (congrArg (fun n : Fin 4 => n.val) eq)
  · exact False.elim (hf _ (by simpa only [window,dite_eq_left hi,dite_eq_right hj] using h))
  · exact False.elim (hf _ (by simpa only [window,dite_eq_right hi,dite_eq_left hj] using h.symm))
  · exact Fin.ext (by omega)

theorem window_in_set {S : Finset ℝ²} (b : Bool) {x y : ℝ} (ha : ∀ i, anchor i ∈ S)
    (hp : xy x y ∈ S) (i : Fin 5) : window b x y i ∈ S := by
  unfold window
  split
  · exact ha _
  · exact hp

theorem bad_window_collision {S : Finset ℝ²} (bad : Bad S)
    (ha : ∀ i, anchor i ∈ S) {x y : ℝ} (hp : xy x y ∈ S)
    (hn : ∀ i, anchor i ≠ xy x y) (b : Bool) :
    ∃ i j, i < j ∧ windowCollision (window b x y) i j = 0 := by
  let p : Fin 5 ↪ ℝ² := ⟨window b x y, window_injective b x y hn⟩
  have sub : Finset.univ.map p ⊆ S := by
    intro q hq
    obtain ⟨i,_,rfl⟩ := Finset.mem_map.mp hq
    exact window_in_set b ha hp i
  have card : (Finset.univ.map p).card = 5 := by simp
  exact window_collision_of_notDistinct p (bad _ sub card)

noncomputable def scaledAnchors : Finset ℝ² := by
  classical
  exact Finset.univ.map ⟨anchor,anchor_injective⟩

theorem anchor_mem_scaledAnchors (i : Fin 5) : anchor i ∈ scaledAnchors := by
  classical
  exact Finset.mem_map.mpr ⟨i,Finset.mem_univ _,rfl⟩

theorem scaledAnchors_card : scaledAnchors.card = 5 := by
  classical
  simp [scaledAnchors]

/-- Suppose the two outstanding geometric certificates have been supplied:
every same-block pair forbids a third supported point, and at most one
additional point is outside all supports. The counting conclusion is eleven. -/
theorem off_curve_card_bound_of_pair_and_singleton
    (S : Finset ℝ²) (ha : scaledAnchors ⊆ S)
    (isSupport : ℝ² → Prop)
    (label : ℝ² → Fin 5)
    (noTriple : ∀ a ∈ S \ scaledAnchors, ∀ b ∈ S \ scaledAnchors,
      ∀ c ∈ S \ scaledAnchors, isSupport a → isSupport b → isSupport c →
      a ≠ b → a ≠ c → b ≠ c → label a ≠ label b)
    (atMostOne : ∀ a ∈ S \ scaledAnchors, ∀ b ∈ S \ scaledAnchors,
      ¬isSupport a → ¬isSupport b → a = b) : S.card ≤ 11 := by
  classical
  let U := S \ scaledAnchors
  have hs : (U.filter isSupport).card ≤ 5 := by
    apply card_le_five_of_no_sameBlock_triple (U.filter isSupport) label
    intro a ha b hb c hc
    exact noTriple a (Finset.mem_filter.mp ha).1 b (Finset.mem_filter.mp hb).1
      c (Finset.mem_filter.mp hc).1 (Finset.mem_filter.mp ha).2 (Finset.mem_filter.mp hb).2
      (Finset.mem_filter.mp hc).2
  have ho : (U.filter (fun a => ¬isSupport a)).card ≤ 1 := by
    apply Finset.card_le_one.mpr
    intro a ha b hb
    exact atMostOne a (Finset.mem_filter.mp ha).1 b (Finset.mem_filter.mp hb).1
      (Finset.mem_filter.mp ha).2 (Finset.mem_filter.mp hb).2
  have hpart : (U.filter isSupport).card + (U.filter (fun a => ¬isSupport a)).card = U.card :=
    Finset.card_filter_add_card_filter_not isSupport
  have hU : U.card = S.card - 5 := by
    rw [Finset.card_sdiff_of_subset ha,scaledAnchors_card]
  omega

end E827.FiveAnchor
