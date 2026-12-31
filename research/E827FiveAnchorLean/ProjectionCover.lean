module

public import E827FiveAnchorLean.ProjectionSemantic
public import E827FiveAnchorLean.ProjectionBatch0
public import E827FiveAnchorLean.ProjectionBatch1
public import E827FiveAnchorLean.ProjectionBatch2
public import E827FiveAnchorLean.ProjectionBatch3
public import E827FiveAnchorLean.ProjectionBatch4
public import E827FiveAnchorLean.ProjectionBatch5
public import E827FiveAnchorLean.ProjectionBatch6
public import E827FiveAnchorLean.ProjectionBatch7
public import E827FiveAnchorLean.ProjectionBatch8
public import E827FiveAnchorLean.ProjectionBatch9
public import E827FiveAnchorLean.ProjectionBatch10
public import E827FiveAnchorLean.ProjectionBatch11
public import E827FiveAnchorLean.ProjectionBatch12
public import E827FiveAnchorLean.ProjectionBatch13
public import E827FiveAnchorLean.ProjectionBatch14
public import E827FiveAnchorLean.ProjectionBatch15
public import E827FiveAnchorLean.ProjectionBatch16
public import E827FiveAnchorLean.ProjectionBatch17
public import E827FiveAnchorLean.ProjectionBatch18
public import E827FiveAnchorLean.ProjectionBatch19
public import E827FiveAnchorLean.ProjectionBatch20
public import E827FiveAnchorLean.ProjectionBatch21
public import E827FiveAnchorLean.ProjectionBatch22
public import E827FiveAnchorLean.ProjectionBatch23
public import E827FiveAnchorLean.ProjectionBatch24
public import E827FiveAnchorLean.ProjectionBatch25
public import E827FiveAnchorLean.ProjectionBatch26
public import E827FiveAnchorLean.ProjectionBatch27
public import E827FiveAnchorLean.ProjectionBatch28
public import E827FiveAnchorLean.ProjectionBatch29
public import E827FiveAnchorLean.ProjectionBatch30
public import E827FiveAnchorLean.ProjectionBatch31
public import E827FiveAnchorLean.ProjectionBatch32
public import E827FiveAnchorLean.ProjectionBatch33
public import E827FiveAnchorLean.ProjectionBatch34
public import E827FiveAnchorLean.ProjectionBatch35
public import E827FiveAnchorLean.ProjectionBatch36
public import E827FiveAnchorLean.ProjectionBatch37
public import E827FiveAnchorLean.ProjectionBatch38
public import E827FiveAnchorLean.ProjectionBatch39
public import E827FiveAnchorLean.ProjectionBatch40
public import E827FiveAnchorLean.ProjectionBatch41
public import E827FiveAnchorLean.ProjectionBatch42
public import E827FiveAnchorLean.ProjectionBatch43
public import E827FiveAnchorLean.ProjectionBatch44
public import E827FiveAnchorLean.ProjectionBatch45
public import E827FiveAnchorLean.ProjectionBatch46
public import E827FiveAnchorLean.ProjectionBatch47
public import E827FiveAnchorLean.ProjectionBatch48
public import E827FiveAnchorLean.ProjectionBatch49
public import E827FiveAnchorLean.ProjectionBatch50
public import E827FiveAnchorLean.ProjectionBatch51
public import E827FiveAnchorLean.ProjectionBatch52
public import E827FiveAnchorLean.ProjectionBatch53
public import E827FiveAnchorLean.ProjectionBatch54
public import E827FiveAnchorLean.ProjectionBatch55
public import E827FiveAnchorLean.ProjectionBatch56
public import E827FiveAnchorLean.ProjectionBatch57
public import E827FiveAnchorLean.ProjectionBatch58
public import E827FiveAnchorLean.ProjectionBatch59
public import E827FiveAnchorLean.ProjectionBatch60
public import E827FiveAnchorLean.ProjectionBatch61
public import E827FiveAnchorLean.ProjectionBatch62
public import E827FiveAnchorLean.ProjectionBatch63
public import E827FiveAnchorLean.ProjectionBatch64
public import E827FiveAnchorLean.ProjectionBatch65
public import E827FiveAnchorLean.ProjectionBatch66
public import E827FiveAnchorLean.ProjectionBatch67
public import E827FiveAnchorLean.ProjectionBatch68
public import E827FiveAnchorLean.ProjectionBatch69
public import E827FiveAnchorLean.ProjectionBatch70
public import E827FiveAnchorLean.ProjectionBatch71

/-! Kernel-checked finite projection cover away from the common factors. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
open E827.FiveAnchor.Certificate

namespace E827.FiveAnchor

set_option maxRecDepth 16384
set_option maxHeartbeats 0

def projectionRows : List ProjectionRow :=
  [projectionBatch0,
    projectionBatch1,
    projectionBatch2,
    projectionBatch3,
    projectionBatch4,
    projectionBatch5,
    projectionBatch6,
    projectionBatch7,
    projectionBatch8,
    projectionBatch9,
    projectionBatch10,
    projectionBatch11,
    projectionBatch12,
    projectionBatch13,
    projectionBatch14,
    projectionBatch15,
    projectionBatch16,
    projectionBatch17,
    projectionBatch18,
    projectionBatch19,
    projectionBatch20,
    projectionBatch21,
    projectionBatch22,
    projectionBatch23,
    projectionBatch24,
    projectionBatch25,
    projectionBatch26,
    projectionBatch27,
    projectionBatch28,
    projectionBatch29,
    projectionBatch30,
    projectionBatch31,
    projectionBatch32,
    projectionBatch33,
    projectionBatch34,
    projectionBatch35,
    projectionBatch36,
    projectionBatch37,
    projectionBatch38,
    projectionBatch39,
    projectionBatch40,
    projectionBatch41,
    projectionBatch42,
    projectionBatch43,
    projectionBatch44,
    projectionBatch45,
    projectionBatch46,
    projectionBatch47,
    projectionBatch48,
    projectionBatch49,
    projectionBatch50,
    projectionBatch51,
    projectionBatch52,
    projectionBatch53,
    projectionBatch54,
    projectionBatch55,
    projectionBatch56,
    projectionBatch57,
    projectionBatch58,
    projectionBatch59,
    projectionBatch60,
    projectionBatch61,
    projectionBatch62,
    projectionBatch63,
    projectionBatch64,
    projectionBatch65,
    projectionBatch66,
    projectionBatch67,
    projectionBatch68,
    projectionBatch69,
    projectionBatch70,
    projectionBatch71].flatten

theorem projectionRowsChecked : projectionRows.all rowCheck = true := by
  simp only [projectionRows, List.flatten_cons, List.flatten_nil, List.all_append,
    List.all_nil, Bool.true_and,
    checked_projectionBatch0,
    checked_projectionBatch1,
    checked_projectionBatch2,
    checked_projectionBatch3,
    checked_projectionBatch4,
    checked_projectionBatch5,
    checked_projectionBatch6,
    checked_projectionBatch7,
    checked_projectionBatch8,
    checked_projectionBatch9,
    checked_projectionBatch10,
    checked_projectionBatch11,
    checked_projectionBatch12,
    checked_projectionBatch13,
    checked_projectionBatch14,
    checked_projectionBatch15,
    checked_projectionBatch16,
    checked_projectionBatch17,
    checked_projectionBatch18,
    checked_projectionBatch19,
    checked_projectionBatch20,
    checked_projectionBatch21,
    checked_projectionBatch22,
    checked_projectionBatch23,
    checked_projectionBatch24,
    checked_projectionBatch25,
    checked_projectionBatch26,
    checked_projectionBatch27,
    checked_projectionBatch28,
    checked_projectionBatch29,
    checked_projectionBatch30,
    checked_projectionBatch31,
    checked_projectionBatch32,
    checked_projectionBatch33,
    checked_projectionBatch34,
    checked_projectionBatch35,
    checked_projectionBatch36,
    checked_projectionBatch37,
    checked_projectionBatch38,
    checked_projectionBatch39,
    checked_projectionBatch40,
    checked_projectionBatch41,
    checked_projectionBatch42,
    checked_projectionBatch43,
    checked_projectionBatch44,
    checked_projectionBatch45,
    checked_projectionBatch46,
    checked_projectionBatch47,
    checked_projectionBatch48,
    checked_projectionBatch49,
    checked_projectionBatch50,
    checked_projectionBatch51,
    checked_projectionBatch52,
    checked_projectionBatch53,
    checked_projectionBatch54,
    checked_projectionBatch55,
    checked_projectionBatch56,
    checked_projectionBatch57,
    checked_projectionBatch58,
    checked_projectionBatch59,
    checked_projectionBatch60,
    checked_projectionBatch61,
    checked_projectionBatch62,
    checked_projectionBatch63,
    checked_projectionBatch64,
    checked_projectionBatch65,
    checked_projectionBatch66,
    checked_projectionBatch67,
    checked_projectionBatch68,
    checked_projectionBatch69,
    checked_projectionBatch70,
    checked_projectionBatch71]

def projectionKeys : List (FactorID × FactorID) :=
  (List.finRange 75).flatMap fun i =>
    if i ∈ allowed false then
      ((List.finRange 75).filter fun j => decide (j ∈ allowed true ∧ i ≠ j)).map (i,·)
    else []

theorem projectionRowsKeys :
    projectionRows.map (fun r => (r.1,r.2.1)) = projectionKeys := by
  decide

theorem projectionRows_count : projectionRows.length = 1430 := by decide

theorem projection_lookup {i j : FactorID} (hi : i ∈ allowed false)
    (hj : j ∈ allowed true) (hne : i ≠ j) :
    ∃ r ∈ projectionRows, r.1 = i ∧ r.2.1 = j := by
  have key : (i,j) ∈ projectionKeys := by
    unfold projectionKeys
    refine List.mem_flatMap.mpr ⟨i,by simp,?_⟩
    simp [hi,hj,hne]
  rw [← projectionRowsKeys] at key
  obtain ⟨r,hr,he⟩ := List.mem_map.mp key
  exact ⟨r,hr,congrArg Prod.fst he,congrArg Prod.snd he⟩

theorem checkedFactorCoverage : CoversFactorPairs projectionRows :=
  fun _ hi _ hj hne => projection_lookup hi hj hne

/-- In a bad set with these five anchors, each new point lies on one of the
eighteen named supports or belongs to the finite projected grid. -/
theorem bad_window_support_or_candidates {S : Finset ℝ²}
    (gp : InGeneralPosition (S : Set ℝ²)) (bad : Bad S)
    (ha : ∀ i, anchor i ∈ S) {x y : ℝ} (hp : xy x y ∈ S)
    (hn : ∀ i, anchor i ≠ xy x y) :
    (∃ i, onSupport i x y) ∨ (x,y) ∈ projectedGrid projectionRows :=
  bad_window_support_or_projectedGrid projectionRowsChecked checkedFactorCoverage gp bad ha hp hn

end E827.FiveAnchor
