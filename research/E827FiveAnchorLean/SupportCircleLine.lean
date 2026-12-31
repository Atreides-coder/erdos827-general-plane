module

public import E827FiveAnchorLean.SupportCircleLineData

/-! The complete rational window constraints for support pair (10,17). -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

theorem circleLineWindowIndices :
    circleLineWindows.map GuardedWindow.index = [1,2,3,4,5,6,7,8,9] := by decide

theorem circleLineWindowZero (s t : ℝ) :
    HPoint.collision (homogeneousPairWindow 0 (supportChart 10 s) (supportChart 17 t)) 2 7 = 0 := by
  let f := HExpr.collision (fun k => HExpr.ofPoly (HPoly.pairWindow 0 circleTenPoly lineSeventeenPoly k)) 2 7
  have h : f.checkZero = true := by decide
  simpa [f,HExpr.value_collision,HExpr.value_ofPoly,HPoly.eval_pairWindow,circleTen_eval,lineSeventeen_eval]
    using Expr.checkZero_sound h (coordinateAssignment s t)

theorem circleLine_candidate_zero {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²)) (bad : Bad S)
    (ha : ∀ i, anchor i ∈ S) (s t : ℝ)
    (hp : (supportChart 10 s).toPlane ∈ S) (hq : (supportChart 17 t).toPlane ∈ S)
    (hna : ∀ i, anchor i ≠ (supportChart 10 s).toPlane)
    (hnb : ∀ i, anchor i ≠ (supportChart 17 t).toPlane)
    (hne : (supportChart 10 s).toPlane ≠ (supportChart 17 t).toPlane)
    (offp : (supportChart 10 s).toPlane 0 * (supportChart 10 s).toPlane 1 ≠ 36)
    (offq : (supportChart 17 t).toPlane 0 * (supportChart 17 t).toPlane 1 ≠ 36)
    {w : GuardedWindow} (hw : w ∈ circleLineWindows) :
    ∃ f ∈ w.candidates circleLineGuards, eval (coordinateAssignment s t) f = 0 := by
  let e := coordinateAssignment s t
  have hz : (supportChart 17 t).z ≠ 0 := by simp [supportChart]
  exact w.candidate_zero_of_bad (List.all_eq_true.mp circleLineWindows_checked w hw)
    circleLineGuards_checked e gp bad ha
    (by simpa only [e,circleTen_eval] using hp)
    (by simpa only [e,lineSeventeen_eval] using hq)
    (by simpa only [e,circleTen_eval] using circleTen_finite s)
    (by simpa only [e,lineSeventeen_eval] using hz)
    (by simpa only [e,circleTen_eval] using hna)
    (by simpa only [e,lineSeventeen_eval] using hnb)
    (by simpa only [e,circleTen_eval,lineSeventeen_eval] using hne)
    (by simpa only [e,circleTen_eval] using offp)
    (by simpa only [e,lineSeventeen_eval] using offq)

end E827.FiveAnchor
