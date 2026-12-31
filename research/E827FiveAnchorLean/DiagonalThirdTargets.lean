module

public import E827FiveAnchorLean.CircleLineThirdTargets
public import E827FiveAnchorLean.Diagonal11Excluded
public import E827FiveAnchorLean.Diagonal12Excluded

/-! Remove all three same-block circle–diagonal pairs and propagate their
exclusions to the table of possible third supports. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate.Dense

set_option maxRecDepth 32768
set_option maxHeartbeats 0

def blockedDiagonalCircle (i : SupportID) : Bool := i == 10 || i == 11 || i == 12

theorem diagonal_pair_impossible {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ k, anchor k ∈ S) {i : SupportID} (hi : blockedDiagonalCircle i = true)
    {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S) (hna : ∀ k, anchor k ≠ xy x y)
    (hnb : ∀ k, anchor k ≠ xy u v) (hne : xy x y ≠ xy u v) (op : x*y ≠ 36) (oq : u*v ≠ 36)
    (hs : onSupport i x y) (ht : onSupport 17 u v) : False := by
  have which : i = 10 ∨ i = 11 ∨ i = 12 := by simpa [blockedDiagonalCircle,or_assoc] using hi
  rcases which with rfl | rfl | rfl
  · exact circleLine_pair_impossible gp bad ha hp hq hna hnb hne op oq hs ht
  · exact diagonal11_pair_impossible gp bad ha hp hq hna hnb hne op oq hs ht
  · exact diagonal12_pair_impossible gp bad ha hp hq hna hnb hne op oq hs ht

def remainingAfterDiagonal : List (SupportID × SupportID) :=
  sameBlockPairs.filter fun ij => !(ij.2 == 17 && blockedDiagonalCircle ij.1)

theorem remainingAfterDiagonal_count : remainingAfterDiagonal.length = 28 := by decide

theorem remainingAfterDiagonal_complete {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ k, anchor k ∈ S) {i j : SupportID} (hord : i ≤ j) (hb : block i = block j)
    {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)
    (hna : ∀ k, anchor k ≠ xy x y) (hnb : ∀ k, anchor k ≠ xy u v) (hne : xy x y ≠ xy u v)
    (op : x*y ≠ 36) (oq : u*v ≠ 36) (hs : onSupport i x y) (ht : onSupport j u v) :
    (i,j) ∈ remainingAfterDiagonal := by
  apply List.mem_filter.mpr
  refine ⟨ordered_support_pair_mem gp ha hord hb hp hq hna hnb hne hs ht,?_⟩
  by_cases hj : j = 17
  · subst j
    cases hi : blockedDiagonalCircle i
    · simp [hi]
    · exact False.elim (diagonal_pair_impossible gp bad ha hi hp hq hna hnb hne op oq hs ht)
  · simp [hj]

def diagonalTarget (r : PointRef × PointRef) (i : SupportID) : Bool :=
  i == 17 && (blockedDiagonalCircle r.1.support || blockedDiagonalCircle r.2.support)

def blocksWithThreeCircles (r : PointRef × PointRef) (i : SupportID) : Bool :=
  occupancyBlocks r i || diagonalTarget r i

theorem thirdTargets_three_circles_count :
    (pairRefs.map fun r => ((List.finRange 18).filter (blocksWithThreeCircles r)).length).sum = 794 := by
  decide +kernel

theorem thirdTargets_three_circles_new :
    (pairRefs.map fun r =>
      ((List.finRange 18).filter fun i => diagonalTarget r i && !occupancyBlocks r i).length).sum = 61 := by
  decide +kernel

theorem third_support_impossible_with_three_circles {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ j, anchor j ∈ S) {r : PointRef × PointRef} {i : SupportID}
    (hit : blocksWithThreeCircles r i = true) {x y u v a b : ℝ}
    (hp : xy x y ∈ S) (hq : xy u v ∈ S) (ht : xy a b ∈ S)
    (hp' : ∀ j, anchor j ≠ xy x y) (hq' : ∀ j, anchor j ≠ xy u v)
    (ht' : ∀ j, anchor j ≠ xy a b) (np : xy x y ≠ xy a b) (nq : xy u v ≠ xy a b)
    (op : x*y ≠ 36) (oq : u*v ≠ 36) (ot : a*b ≠ 36)
    (sp : onSupport r.1.support x y) (sq : onSupport r.2.support u v) (st : onSupport i a b) : False := by
  rcases Bool.or_eq_true_iff.mp hit with occ | diag
  · exact blocked_third_support gp ha occ hp hq ht hp' hq' ht' np nq sp sq st
  obtain ⟨hi,circ⟩ := Bool.and_eq_true_iff.mp diag
  obtain rfl : i = 17 := beq_iff_eq.mp hi
  rcases Bool.or_eq_true_iff.mp circ with left | right
  · exact diagonal_pair_impossible gp bad ha left hp ht hp' ht' np op ot sp st
  · exact diagonal_pair_impossible gp bad ha right hq ht hq' ht' nq oq ot sq st

end E827.FiveAnchor
