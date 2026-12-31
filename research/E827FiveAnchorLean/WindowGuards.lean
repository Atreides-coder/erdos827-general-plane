module

public import E827FiveAnchorLean.WindowCheck

/-! Sound exclusion of the forbidden factors in the two anchor windows. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
open E827.FiveAnchor.Certificate

namespace E827.FiveAnchor

set_option maxRecDepth 8192
set_option maxHeartbeats 0

inductive GuardSpec where
  | distance (i : Fin 5)
  | collinear (i j : Fin 5)
  | concyclic (i j k : Fin 5)
  deriving DecidableEq

def guardSpec (g : GuardID) : GuardSpec :=
  let p : Fin 10 → GuardSpec :=
    ![.collinear 0 1,.collinear 0 2,.collinear 0 3,.collinear 0 4,
      .collinear 1 2,.collinear 1 3,.collinear 1 4,
      .collinear 2 3,.collinear 2 4,.collinear 3 4]
  if h₁ : g.val < 5 then .distance ⟨g.val,h₁⟩
  else if h₂ : g.val < 15 then p ⟨g.val - 5,by omega⟩
  else
    let (i,j,k) := triple ⟨g.val - 15,by omega⟩
    .concyclic i j k

def guardSpecPoly : GuardSpec → Sparse
  | .distance i => normPoly (constPoint (anchorCoords i)) (var 0,var 1)
  | .collinear i j => areaPoly (constPoint (anchorCoords i)) (constPoint (anchorCoords j))
      (var 0,var 1)
  | .concyclic i j k => circlePoly (constPoint (anchorCoords i)) (constPoint (anchorCoords j))
      (constPoint (anchorCoords k)) (var 0,var 1)

def GuardSpec.ordered : GuardSpec → Prop
  | .distance _ => True
  | .collinear i j => i < j
  | .concyclic i j k => i < j ∧ j < k

instance (g : GuardSpec) : Decidable g.ordered :=
  match g with
  | .distance _ => inferInstanceAs (Decidable True)
  | .collinear i j => inferInstanceAs (Decidable (i < j))
  | .concyclic i j k => inferInstanceAs (Decidable (i < j ∧ j < k))

theorem guard_ordered (g : GuardID) : (guardSpec g).ordered := by
  revert g
  decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem guards_checked (g : GuardID) : agrees (guard g) (guardSpecPoly (guardSpec g)) = true := by
  revert g
  decide

theorem anchor_injective : Function.Injective anchor := by
  intro i j e
  have h := congrArg (fun p : ℝ² => p 0) e
  fin_cases i <;> fin_cases j <;> norm_num [anchor,anchorCoords] at h <;> rfl

theorem guard_ne_zero {S : Set ℝ²} (hg : InGeneralPosition S)
    (ha : ∀ i, anchor i ∈ S) {x y : ℝ} (hp : xy x y ∈ S)
    (hn : ∀ i, anchor i ≠ xy x y) (g : GuardID) :
    eval (coordinateAssignment x y) (guard g) ≠ 0 := by
  rw [agrees_sound (guards_checked g)]
  generalize eg : guardSpec g = spec
  have ho := guard_ordered g
  rw [eg] at ho
  cases spec with
  | distance i =>
    simpa [guardSpecPoly, evalPoint, constPoint, coordinateAssignment, anchor] using
      normSq_ne_zero (hn i)
  | collinear i j =>
    have hij : i < j := ho
    simpa [guardSpecPoly, evalPoint, constPoint, coordinateAssignment, anchor] using
      area_ne_zero_of_generalPosition hg (ha i) (ha j) hp
        (anchor_injective.ne hij.ne) (hn i) (hn j)
  | concyclic i j k =>
    have hijk : i < j ∧ j < k := ho
    simpa [guardSpecPoly, evalPoint, constPoint, coordinateAssignment, anchor] using
      concyclicity_ne_zero_of_generalPosition hg (ha i) (ha j) (ha k) hp
        (anchor_injective.ne hijk.1.ne) (anchor_injective.ne (hijk.1.trans hijk.2).ne)
        (hn i) (anchor_injective.ne hijk.2.ne) (hn j) (hn k)

def windowFactorIDs (second : Bool) : Finset FactorID :=
  (((List.finRange 10).flatMap fun i =>
    ((List.finRange 10).filter fun j => decide (i < j)).flatMap fun j => (row second i j).2)).toFinset

def allowed (second : Bool) : Finset FactorID :=
  (windowFactorIDs second).filter
    (fun f => f ∉ (forbiddenFactors.map Prod.fst))

def common : Finset FactorID := allowed false ∩ allowed true

theorem allowed_false_card : (allowed false).card = 38 := by decide

theorem allowed_true_card : (allowed true).card = 38 := by decide

theorem common_card : common.card = 14 := by decide

theorem zero_allowed_of_window_collision {S : Set ℝ²} (hg : InGeneralPosition S)
    (ha : ∀ i, anchor i ∈ S) {x y : ℝ} (hp : xy x y ∈ S)
    (hn : ∀ i, anchor i ≠ xy x y) (second : Bool) (i j : Fin 10) (hij : i < j)
    (hz : windowCollision (window second x y) i j = 0) :
    ∃ f ∈ allowed second, eval (coordinateAssignment x y) (factor f) = 0 := by
  obtain ⟨f,hf,hz⟩ := row_zero_factor second x y i j hij hz
  refine ⟨f,Finset.mem_filter.mpr ⟨?_,?_⟩,hz⟩
  · unfold windowFactorIDs
    exact List.mem_toFinset.mpr (List.mem_flatMap.mpr ⟨i,by simp,
      List.mem_flatMap.mpr ⟨j,by simp [hij],hf⟩⟩)
  · intro hf'
    obtain ⟨g,hg',rfl⟩ := List.mem_map.mp hf'
    exact factor_ne_zero (checked_forbidden g hg') (coordinateAssignment x y)
      (guard_ne_zero hg ha hp hn g.2.1) hz

/-- Away from the common components, any two witnessed anchor-window
collisions yield zeros of two different factors, one from each table. -/
theorem zero_distinctFactors_off_common {S : Set ℝ²} (hg : InGeneralPosition S)
    (ha : ∀ i, anchor i ∈ S) {x y : ℝ} (hp : xy x y ∈ S)
    (hn : ∀ i, anchor i ≠ xy x y)
    (h0 : ∃ i j, i < j ∧ windowCollision (window false x y) i j = 0)
    (h1 : ∃ i j, i < j ∧ windowCollision (window true x y) i j = 0)
    (hoff : ∀ f ∈ common, eval (coordinateAssignment x y) (factor f) ≠ 0) :
    ∃ f ∈ allowed false, ∃ g ∈ allowed true, f ≠ g ∧
      eval (coordinateAssignment x y) (factor f) = 0 ∧
      eval (coordinateAssignment x y) (factor g) = 0 := by
  obtain ⟨i,j,hij,he⟩ := h0
  obtain ⟨k,l,hkl,hf⟩ := h1
  obtain ⟨f,hf',hfz⟩ := zero_allowed_of_window_collision hg ha hp hn false i j hij he
  obtain ⟨g,hg',hgz⟩ := zero_allowed_of_window_collision hg ha hp hn true k l hkl hf
  refine ⟨f,hf',g,hg',?_ ,hfz,hgz⟩
  rintro rfl
  exact hoff f (Finset.mem_inter.mpr ⟨hf',hg'⟩) hfz

end E827.FiveAnchor
