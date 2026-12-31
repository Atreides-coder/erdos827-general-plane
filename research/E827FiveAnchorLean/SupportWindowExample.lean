module

public import E827FiveAnchorLean.SupportWindowExampleData
public import E827FiveAnchorLean.FactoredExpressions

/-! A complete factorization check for one window of the circle 10 / line 17
support pairing, with the resulting necessary collision constraint. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

set_option maxHeartbeats 0
set_option maxRecDepth 32768

theorem circleTen_eval (s t : ℝ) :
    circleTenPoly.eval (coordinateAssignment s t) = supportChart 10 s := by
  have data : (supportModel 10).rad = 0 ∧
      (supportModel 10).xx = (1,0) ∧ (supportModel 10).xy = (0,0) ∧
      (supportModel 10).yy = (1,0) ∧ (supportModel 10).lx = (-9,0) ∧
      (supportModel 10).ly = (9,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [circleTenPoly,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

theorem lineSeventeen_eval (s t : ℝ) :
    lineSeventeenPoly.eval (coordinateAssignment s t) = supportChart 17 t := by
  norm_num [lineSeventeenPoly,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart]

theorem circleTen_finite (s : ℝ) : (supportChart 10 s).z ≠ 0 := by
  rw [← circleTen_eval s 0]
  norm_num [circleTenPoly,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval]
  nlinarith [sq_nonneg s]

theorem exampleFactors_checked :
    exampleFactors.all (PairFactorization.fastCheck circleTenPoly lineSeventeenPoly exampleWindow) = true := by
  decide

theorem exampleFactors_keys :
    exampleFactors.map (fun r => (r.first,r.second)) =
      ((List.finRange 10).flatMap fun i => (List.finRange 10).map (i,·)).filter
        (fun r => decide (r.1 < r.2)) := by decide

theorem circleTen_lineSeventeen_factor_zero {S : Finset ℝ²} (hb : Bad S)
    (ha : ∀ n, anchor n ∈ S) (s t : ℝ)
    (hp : (supportChart 10 s).toPlane ∈ S) (hq : (supportChart 17 t).toPlane ∈ S)
    (hnp : ∀ n, anchor n ≠ (supportChart 10 s).toPlane)
    (hnq : ∀ n, anchor n ≠ (supportChart 17 t).toPlane)
    (hne : (supportChart 10 s).toPlane ≠ (supportChart 17 t).toPlane) :
    ∃ r ∈ exampleFactors, ∃ f ∈ r.factors, eval (coordinateAssignment s t) f = 0 := by
  have hz := circleTen_finite s
  have hw : (supportChart 17 t).z ≠ 0 := by simp [supportChart]
  obtain ⟨i,j,hij,hz'⟩ := bad_homogeneousPair_collision hb ha hp hq hz hw hnp hnq hne exampleWindow
  have hk : (i,j) ∈ exampleFactors.map (fun r => (r.first,r.second)) := by
    rw [exampleFactors_keys]
    simp [hij]
  obtain ⟨r,hr,he⟩ := List.mem_map.mp hk
  replace he := Prod.mk.inj he
  refine ⟨r,hr,PairFactorization.fast_factor_zero (List.all_eq_true.mp exampleFactors_checked r hr)
    (coordinateAssignment s t) ?_⟩
  rw [circleTen_eval,lineSeventeen_eval,he.1,he.2]
  exact hz'

theorem exampleGuards_checked :
    exampleGuards.all (GuardDivision.check (HPoly.configuration circleTenPoly lineSeventeenPoly)) =
      true := by decide

def circleTen_lineSeventeen_allowed : List Sparse :=
  (exampleFactors.flatMap PairFactorization.factors).filter fun f =>
    !exampleGuards.any (fun g => g.factor == f)

theorem circleTen_lineSeventeen_allowed_zero {S : Finset ℝ²}
    (gp : InGeneralPosition (S : Set ℝ²)) (hb : Bad S)
    (ha : ∀ n, anchor n ∈ S) (s t : ℝ)
    (hp : (supportChart 10 s).toPlane ∈ S) (hq : (supportChart 17 t).toPlane ∈ S)
    (hnp : ∀ n, anchor n ≠ (supportChart 10 s).toPlane)
    (hnq : ∀ n, anchor n ≠ (supportChart 17 t).toPlane)
    (hne : (supportChart 10 s).toPlane ≠ (supportChart 17 t).toPlane)
    (offp : (supportChart 10 s).toPlane 0*(supportChart 10 s).toPlane 1 ≠ 36)
    (offq : (supportChart 17 t).toPlane 0*(supportChart 17 t).toPlane 1 ≠ 36) :
    ∃ f ∈ circleTen_lineSeventeen_allowed, eval (coordinateAssignment s t) f = 0 := by
  obtain ⟨r,hr,f,hf,hzero⟩ := circleTen_lineSeventeen_factor_zero hb ha s t hp hq hnp hnq hne
  let e := coordinateAssignment s t
  have hz : (supportChart 17 t).z ≠ 0 := by simp [supportChart]
  have guard (g : SupportGuard) (hg : g.valid = true) :
      eval e (g.poly (HPoly.configuration circleTenPoly lineSeventeenPoly)) ≠ 0 := by
    apply configuration_guards_ne_zero e gp ha _ _ _ _ _ _ _ _ _ g hg <;>
      simp only [e,circleTen_eval,lineSeventeen_eval]
    · exact hp
    · exact hq
    · exact circleTen_finite s
    · exact hz
    · exact hnp
    · exact hnq
    · exact hne
    · exact offp
    · exact offq
  refine ⟨f,List.mem_filter.mpr ⟨List.mem_flatMap.mpr ⟨r,hr,hf⟩,?_⟩,hzero⟩
  cases h : (exampleGuards.any fun g => g.factor == f) <;> simp
  obtain ⟨g,hg,equal⟩ := List.any_eq_true.mp h
  have ne := GuardDivision.factor_ne_zero (List.all_eq_true.mp exampleGuards_checked g hg) e guard
  exact ne ((beq_iff_eq.mp equal).symm ▸ hzero)

end E827.FiveAnchor
