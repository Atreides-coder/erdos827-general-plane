module

public import E827FiveAnchorLean.GuardedWindow

/-! Rational two-point charts, independently of which two supports were chosen. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

structure PairWindowCatalogue where
  first : HPoly
  second : HPoly
  windows : List GuardedWindow
  guards : List GuardDivision

def PairWindowCatalogue.valid (d : PairWindowCatalogue) : Bool :=
  d.windows.all (GuardedWindow.valid d.first d.second) &&
  d.guards.all (GuardDivision.check (HPoly.configuration d.first d.second))

def PairWindowCatalogue.hits (d : PairWindowCatalogue) (s t : ℝ) : Prop :=
  ∀ w ∈ d.windows, ∃ f ∈ w.candidates d.guards, eval (coordinateAssignment s t) f = 0

theorem PairWindowCatalogue.hits_of_bad {i j : SupportID} {d : PairWindowCatalogue} (checked : d.valid = true)
    {s t : ℝ} (pChart : d.first.eval (coordinateAssignment s t) = supportChart i s)
    (qChart : d.second.eval (coordinateAssignment s t) = supportChart j t)
    (zp : (supportChart i s).z ≠ 0) (zq : (supportChart j t).z ≠ 0)
    {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²)) (bad : Bad S) (ha : ∀ k, anchor k ∈ S)
    (hp : (supportChart i s).toPlane ∈ S) (hq : (supportChart j t).toPlane ∈ S)
    (hna : ∀ k, anchor k ≠ (supportChart i s).toPlane)
    (hnb : ∀ k, anchor k ≠ (supportChart j t).toPlane)
    (hne : (supportChart i s).toPlane ≠ (supportChart j t).toPlane)
    (offp : (supportChart i s).toPlane 0 * (supportChart i s).toPlane 1 ≠ 36)
    (offq : (supportChart j t).toPlane 0 * (supportChart j t).toPlane 1 ≠ 36) : d.hits s t := by
  obtain ⟨rows,guards⟩ := Bool.and_eq_true_iff.mp checked
  intro w hw
  apply w.candidate_zero_of_bad (List.all_eq_true.mp rows w hw) guards (coordinateAssignment s t) gp bad ha
  all_goals simpa only [pChart,qChart]

end E827.FiveAnchor
