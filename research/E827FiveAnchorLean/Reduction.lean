module

public import E827FiveAnchorLean.ProjectionCover
public import E827FiveAnchorLean.Scale

/-! The finite off-support reduction stated in the original coordinates. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

set_option maxHeartbeats 0
set_option maxRecDepth 16384

theorem anchor_mem_prescribed_iff {p : ℝ²} :
    p ∈ prescribed ↔ ∃ i, E827.point (anchorParameter i) = p := by
  constructor
  · intro h
    simp only [prescribed,Finset.mem_insert,Finset.mem_singleton] at h
    rcases h with rfl | rfl | rfl | rfl | rfl
    · exact ⟨0,rfl⟩
    · exact ⟨1,rfl⟩
    · exact ⟨2,rfl⟩
    · exact ⟨3,rfl⟩
    · exact ⟨4,rfl⟩
  · rintro ⟨i,rfl⟩
    exact prescribed_parameter i

def IsWindowCover (A : Finset (ℝ × ℝ)) : Prop :=
  ∀ {S : Finset ℝ²}, InGeneralPosition (S : Set ℝ²) → Bad S →
    (∀ i, anchor i ∈ S) → ∀ {x y : ℝ}, xy x y ∈ S →
    (∀ i, anchor i ≠ xy x y) → (∃ i, onSupport i x y) ∨ (x,y) ∈ A

theorem bad_sets_supported_or_finite_of_cover {A : Finset (ℝ × ℝ)} (cover : IsWindowCover A) :
    ∃ exceptional : Finset ℝ², ∀ S : Finset ℝ², prescribed ⊆ S →
      InGeneralPosition (S : Set ℝ²) → Bad S →
      ∀ p ∈ S, p ∉ prescribed →
        (∃ i, onSupport i (6*(p 0)) (6*(p 1))) ∨ p ∈ exceptional := by
  classical
  let restore := fun (v : ℝ × ℝ) => xy (v.1/6) (v.2/6)
  refine ⟨A.image restore,?_⟩
  intro S ha hg hb p hp hnot
  let f := scaleEmbedding 6 (by norm_num)
  let V := S.map f
  have hf : f p = xy (6*(p 0)) (6*(p 1)) := by
    apply PiLp.ext
    intro i
    fin_cases i <;> rfl
  have hgp : InGeneralPosition (V : Set ℝ²) := by
    change InGeneralPosition (↑(S.map f) : Set ℝ²)
    rw [Finset.coe_map]
    exact generalPosition_scale (by norm_num) hg
  have hV : xy (6*(p 0)) (6*(p 1)) ∈ V := by
    rw [← hf]
    exact Finset.mem_map.mpr ⟨p,hp,rfl⟩
  have hA (i : Fin 5) : anchor i ∈ V := scaledAnchors_subset ha (anchor_mem_scaledAnchors i)
  have hnew (i : Fin 5) : anchor i ≠ xy (6*(p 0)) (6*(p 1)) := by
    rw [← scaledAnchor_parameter i,← hf]
    intro e
    have eq : E827.point (anchorParameter i) = p := f.injective e
    exact hnot (eq ▸ prescribed_parameter i)
  rcases cover hgp (bad_scale (by norm_num) hb) hA hV hnew with
    support | grid
  · exact Or.inl support
  · right
    refine Finset.mem_image.mpr ⟨(6*(p 0),6*(p 1)),grid,?_⟩
    apply PiLp.ext
    intro i
    fin_cases i
    · change (6*(p 0))/6 = p 0
      ring
    · change (6*(p 1))/6 = p 1
      ring

/-- One finite set suffices for all counterexamples containing the five anchors.
Every point outside the anchors is in that set or on one of the eighteen supports. -/
theorem bad_sets_supported_or_finite :
    ∃ exceptional : Finset ℝ², ∀ S : Finset ℝ², prescribed ⊆ S →
      InGeneralPosition (S : Set ℝ²) → Bad S →
      ∀ p ∈ S, p ∉ prescribed →
        (∃ i, onSupport i (6*(p 0)) (6*(p 1))) ∨ p ∈ exceptional :=
  bad_sets_supported_or_finite_of_cover (A := projectedGrid projectionRows) (by
    intro S gp bad ha x y hp hn
    exact bad_window_support_or_candidates gp bad ha hp hn)

end E827.FiveAnchor
