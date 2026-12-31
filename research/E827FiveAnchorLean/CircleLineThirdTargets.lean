module

public import E827FiveAnchorLean.SupportCircleLineExcluded
public import E827FiveAnchorLean.SupportPairRoots

/-! Exact propagation of the circle–diagonal obstruction to the saved
third-support tests. It is applied only in the off-hyperbola branch. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate.Dense

set_option maxRecDepth 32768
set_option maxHeartbeats 0

def pairBlocksDiagonal (r : PointRef × PointRef) (i : SupportID) : Bool :=
  decide (i = 17 ∧ (r.1.support = 10 ∨ r.2.support = 10))

def blocksWithDiagonal (r : PointRef × PointRef) (i : SupportID) : Bool :=
  occupancyBlocks r i || pairBlocksDiagonal r i

theorem thirdTargets_withDiagonal_count :
    (pairRefs.map fun r => ((List.finRange 18).filter (blocksWithDiagonal r)).length).sum = 746 := by
  decide +kernel

theorem thirdTargets_newDiagonal_count :
    (pairRefs.map fun r =>
      ((List.finRange 18).filter fun i => pairBlocksDiagonal r i && !occupancyBlocks r i).length).sum = 13 := by
  decide +kernel

theorem third_support_impossible_with_diagonal {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ j, anchor j ∈ S) {r : PointRef × PointRef} {i : SupportID}
    (hit : blocksWithDiagonal r i = true) {x y u v a b : ℝ}
    (hp : xy x y ∈ S) (hq : xy u v ∈ S) (ht : xy a b ∈ S)
    (hp' : ∀ j, anchor j ≠ xy x y) (hq' : ∀ j, anchor j ≠ xy u v)
    (ht' : ∀ j, anchor j ≠ xy a b) (np : xy x y ≠ xy a b) (nq : xy u v ≠ xy a b)
    (op : x*y ≠ 36) (oq : u*v ≠ 36) (ot : a*b ≠ 36)
    (sp : onSupport r.1.support x y) (sq : onSupport r.2.support u v) (st : onSupport i a b) : False := by
  rcases Bool.or_eq_true_iff.mp hit with occ | diag
  · exact blocked_third_support gp ha occ hp hq ht hp' hq' ht' np nq sp sq st
  obtain ⟨rfl,left | right⟩ := of_decide_eq_true diag
  · exact circleLine_pair_impossible gp bad ha hp ht hp' ht' np op ot (left ▸ sp) st
  · exact circleLine_pair_impossible gp bad ha hq ht hq' ht' nq oq ot (right ▸ sq) st

end E827.FiveAnchor
