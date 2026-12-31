module

public import E827FiveAnchorLean.SupportCircleLine

/-! Transfer a checked collection of windows for a rational circle and the
diagonal to two arbitrary points of a bad set in general position. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

structure DiagonalWindows where
  chart : HPoly
  windows : List GuardedWindow
  guards : List GuardDivision

def DiagonalWindows.valid (d : DiagonalWindows) : Bool :=
  d.windows.all (GuardedWindow.valid d.chart lineSeventeenPoly) &&
  d.guards.all (GuardDivision.check (HPoly.configuration d.chart lineSeventeenPoly))

def DiagonalWindows.hits (d : DiagonalWindows) (s t : ℝ) : Prop :=
  ∀ w ∈ d.windows, ∃ f ∈ w.candidates d.guards, eval (coordinateAssignment s t) f = 0

theorem DiagonalWindows.hits_of_bad {i : SupportID} {d : DiagonalWindows} (checked : d.valid = true)
    {s t : ℝ} (rep : d.chart.eval (coordinateAssignment s t) = supportChart i s)
    (finite : (supportChart i s).z ≠ 0) {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ k, anchor k ∈ S)
    (hp : (supportChart i s).toPlane ∈ S) (hq : (supportChart 17 t).toPlane ∈ S)
    (hna : ∀ k, anchor k ≠ (supportChart i s).toPlane)
    (hnb : ∀ k, anchor k ≠ (supportChart 17 t).toPlane)
    (hne : (supportChart i s).toPlane ≠ (supportChart 17 t).toPlane)
    (offp : (supportChart i s).toPlane 0 * (supportChart i s).toPlane 1 ≠ 36)
    (offq : (supportChart 17 t).toPlane 0 * (supportChart 17 t).toPlane 1 ≠ 36) : d.hits s t := by
  obtain ⟨rows,guards⟩ := Bool.and_eq_true_iff.mp checked
  intro w hw
  apply w.candidate_zero_of_bad (List.all_eq_true.mp rows w hw) guards (coordinateAssignment s t) gp bad ha
  all_goals first | simpa only [rep,lineSeventeen_eval] | simp [lineSeventeen_eval,supportChart]

end E827.FiveAnchor
