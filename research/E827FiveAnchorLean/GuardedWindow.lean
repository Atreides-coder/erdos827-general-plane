module

public import E827FiveAnchorLean.SupportGuards
public import E827FiveAnchorLean.FactoredExpressions

/-! A verified window yields one zero among its factors after removing the
factors forbidden by general position and the off-hyperbola condition. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

structure GuardedWindow where
  index : Fin 10
  rows : List PairFactorization

def comparisonKeys : List (Fin 10 × Fin 10) :=
  ((List.finRange 10).flatMap fun i => (List.finRange 10).map (i,·)).filter
    (fun r => decide (r.1 < r.2))

def GuardedWindow.valid (p q : HPoly) (w : GuardedWindow) : Bool :=
  decide (w.rows.map (fun r => (r.first,r.second)) = comparisonKeys) &&
    w.rows.all (PairFactorization.fastCheck p q w.index)

def GuardedWindow.candidates (w : GuardedWindow) (guards : List GuardDivision) : List Sparse :=
  (w.rows.flatMap PairFactorization.factors).filter fun f => !guards.any (fun g => g.factor == f)

theorem GuardedWindow.candidate_zero {p q : HPoly} {w : GuardedWindow} {guards : List GuardDivision}
    (check : w.valid p q = true)
    (checkedGuards : guards.all (GuardDivision.check (HPoly.configuration p q)) = true)
    (env : ℕ → ℝ) (guard : ∀ g : SupportGuard, g.valid = true →
      eval env (g.poly (HPoly.configuration p q)) ≠ 0)
    {i j : Fin 10} (hij : i < j)
    (h : HPoint.collision (homogeneousPairWindow w.index (p.eval env) (q.eval env)) i j = 0) :
    ∃ f ∈ w.candidates guards, eval env f = 0 := by
  have v : w.rows.map (fun r => (r.first,r.second)) = comparisonKeys ∧
      w.rows.all (PairFactorization.fastCheck p q w.index) = true := by
    simpa [GuardedWindow.valid] using check
  have key : (i,j) ∈ w.rows.map (fun r => (r.first,r.second)) := by
    rw [v.1]
    simp [comparisonKeys,hij]
  obtain ⟨r,hr,he⟩ := List.mem_map.mp key
  rcases Prod.mk.inj he with ⟨hi,hj⟩
  have hz : HPoint.collision (homogeneousPairWindow w.index (p.eval env) (q.eval env)) r.first r.second = 0 :=
    hi.symm ▸ hj.symm ▸ h
  obtain ⟨f,hf,zero⟩ := PairFactorization.fast_factor_zero (List.all_eq_true.mp v.2 r hr) env hz
  refine ⟨f,List.mem_filter.mpr ⟨List.mem_flatMap.mpr ⟨r,hr,hf⟩,?_⟩,zero⟩
  cases h : (guards.any fun g => g.factor == f) <;> simp
  obtain ⟨g,hg,equal⟩ := List.any_eq_true.mp h
  exact GuardDivision.factor_ne_zero (List.all_eq_true.mp checkedGuards g hg) env guard
    ((beq_iff_eq.mp equal).symm ▸ zero)

theorem GuardedWindow.candidate_zero_of_bad {p q : HPoly} {w : GuardedWindow}
    {guards : List GuardDivision} (check : w.valid p q = true)
    (checkedGuards : guards.all (GuardDivision.check (HPoly.configuration p q)) = true)
    (env : ℕ → ℝ) {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²)) (bad : Bad S)
    (ha : ∀ i, anchor i ∈ S)
    (hp : (p.eval env).toPlane ∈ S) (hq : (q.eval env).toPlane ∈ S)
    (zp : (p.eval env).z ≠ 0) (zq : (q.eval env).z ≠ 0)
    (hna : ∀ i, anchor i ≠ (p.eval env).toPlane) (hnb : ∀ i, anchor i ≠ (q.eval env).toPlane)
    (hne : (p.eval env).toPlane ≠ (q.eval env).toPlane)
    (offp : (p.eval env).toPlane 0 * (p.eval env).toPlane 1 ≠ 36)
    (offq : (q.eval env).toPlane 0 * (q.eval env).toPlane 1 ≠ 36) :
    ∃ f ∈ w.candidates guards, eval env f = 0 := by
  obtain ⟨i,j,hij,h⟩ := bad_homogeneousPair_collision bad ha hp hq zp zq hna hnb hne w.index
  exact w.candidate_zero check checkedGuards env
    (configuration_guards_ne_zero env gp ha hp hq zp zq hna hnb hne offp offq) hij h

end E827.FiveAnchor
