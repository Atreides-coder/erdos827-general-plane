module

public import E827FiveAnchorLean.Geometry

/-! The exact five-anchor conjecture as stated in the original Erdős 827
predicates, and the final logical combination of the two geometric branches. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

noncomputable def prescribed : Finset ℝ² :=
  {E827.point (1/2),E827.point 1,E827.point 2,E827.point 3,E827.point (-3)}

def Bad (S : Finset ℝ²) : Prop :=
  ∀ T ⊆ S, T.card = 5 → ¬ Erdos827.HasDistinctCircumradii T

def ExtraHyperbolaPoint (S : Finset ℝ²) : Prop :=
  ∃ p ∈ S, p ∉ prescribed ∧ p 0 * p 1 = 1

/-- The statement to be compared by any eventual registry submission.
Every added point may be anywhere in the Euclidean plane. -/
def FiveAnchorThirteen : Prop :=
  ∀ S : Finset ℝ², S.card = 13 → prescribed ⊆ S → InGeneralPosition (S : Set ℝ²) →
    ∃ T ⊆ S, T.card = 5 ∧ Erdos827.HasDistinctCircumradii T

theorem fiveAnchorThirteen_of_branch_bounds
    (onCurve : ∀ S : Finset ℝ², prescribed ⊆ S → InGeneralPosition (S : Set ℝ²) →
      Bad S → ExtraHyperbolaPoint S → S.card ≤ 12)
    (offCurve : ∀ S : Finset ℝ², prescribed ⊆ S → InGeneralPosition (S : Set ℝ²) →
      Bad S → ¬ ExtraHyperbolaPoint S → S.card ≤ 11) :
    FiveAnchorThirteen := by
  intro S hs ha hg
  by_contra noFive
  have hb : Bad S := by
    intro T hT hcard hd
    exact noFive ⟨T,hT,hcard,hd⟩
  by_cases h : ExtraHyperbolaPoint S
  · have bound := onCurve S ha hg hb h
    omega
  · have bound := offCurve S ha hg hb h
    omega

end E827.FiveAnchor
