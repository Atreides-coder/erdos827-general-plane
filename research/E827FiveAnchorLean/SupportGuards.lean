module

public import E827FiveAnchorLean.SupportPolynomials

/-! Forbidden factors in the support-pair systems must divide a polynomial
already known to be nonzero by general position or the off-hyperbola branch. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

def HPoly.circleNumerator (p q r s : HPoly) : Sparse :=
  add
    (sub (mul (mul (mul (HPoly.normNumerator p s) q.z) r.z) (HPoly.determinant q r s))
      (mul (mul (mul (HPoly.normNumerator q s) p.z) r.z) (HPoly.determinant p r s)))
    (mul (mul (mul (HPoly.normNumerator r s) p.z) q.z) (HPoly.determinant p q s))

@[simp] theorem HPoly.eval_circleNumerator (env : ℕ → ℝ) (p q r s : HPoly) :
    Certificate.eval env (HPoly.circleNumerator p q r s) =
      HPoint.circleNumerator (p.eval env) (q.eval env) (r.eval env) (s.eval env) := by
  simp [HPoly.circleNumerator,HPoint.circleNumerator,HPoly.eval]

def HPoly.configuration (p q : HPoly) (i : Fin 7) : HPoly :=
  if h : i.val < 5 then HPoly.anchor ⟨i.val,h⟩ else if i = 5 then p else q

noncomputable def HPoint.configuration (p q : HPoint ℝ) (i : Fin 7) : HPoint ℝ :=
  if h : i.val < 5 then HPoint.ofPlane (anchor ⟨i.val,h⟩) else if i = 5 then p else q

@[simp] theorem HPoly.eval_configuration (env : ℕ → ℝ) (p q : HPoly) (i : Fin 7) :
    (HPoly.configuration p q i).eval env = HPoint.configuration (p.eval env) (q.eval env) i := by
  unfold HPoly.configuration HPoint.configuration
  split
  · exact HPoly.eval_anchor _ _
  · split <;> rfl

inductive SupportGuard where
  | finite (i : Fin 7)
  | distinct (i j : Fin 7)
  | noncollinear (i j k : Fin 7)
  | nonconcyclic (i j k l : Fin 7)
  | offHyperbola (i : Fin 7)
  deriving DecidableEq

def SupportGuard.valid : SupportGuard → Bool
  | .finite _ => true
  | .distinct i j => decide (i < j)
  | .noncollinear i j k => decide (i < j ∧ j < k)
  | .nonconcyclic i j k l => decide (i < j ∧ j < k ∧ k < l)
  | .offHyperbola i => decide (5 ≤ i.val)

def SupportGuard.poly (ps : Fin 7 → HPoly) : SupportGuard → Sparse
  | .finite i => (ps i).z
  | .distinct i j => HPoly.normNumerator (ps i) (ps j)
  | .noncollinear i j k => HPoly.determinant (ps i) (ps j) (ps k)
  | .nonconcyclic i j k l => HPoly.circleNumerator (ps i) (ps j) (ps k) (ps l)
  | .offHyperbola i => sub (mul (ps i).x (ps i).y) (mul (c 36) (sq (ps i).z))

theorem SupportGuard.eval_ne_zero {ps : Fin 7 → HPoly} (env : ℕ → ℝ) {S : Set ℝ²}
    (gp : InGeneralPosition S) (hm : ∀ i, ((ps i).eval env).toPlane ∈ S)
    (hfin : ∀ i, ((ps i).eval env).z ≠ 0)
    (hd : Function.Injective (fun i => ((ps i).eval env).toPlane))
    (hoff : ∀ (i : Fin 7), 5 ≤ i.val → ((ps i).eval env).toPlane 0 * ((ps i).eval env).toPlane 1 ≠ 36)
    (g : SupportGuard) (ht : g.valid = true) : eval env (g.poly ps) ≠ 0 := by
  cases g with
  | finite i => exact hfin i
  | distinct i j =>
    have h : i < j := of_decide_eq_true ht
    simpa only [SupportGuard.poly,HPoly.eval_normNumerator] using
      HPoint.normNumerator_ne_zero (hfin i) (hfin j) (hd.ne h.ne)
  | noncollinear i j k =>
    obtain ⟨ij,jk⟩ : i < j ∧ j < k := of_decide_eq_true ht
    simpa only [SupportGuard.poly,HPoly.eval_determinant] using
      HPoint.determinant_ne_zero gp (hfin i) (hfin j) (hfin k) (hm i) (hm j) (hm k)
        (hd.ne ij.ne) (hd.ne (ij.trans jk).ne) (hd.ne jk.ne)
  | nonconcyclic i j k l =>
    obtain ⟨ij,jk,kl⟩ : i < j ∧ j < k ∧ k < l := of_decide_eq_true ht
    simpa only [SupportGuard.poly,HPoly.eval_circleNumerator] using
      HPoint.circleNumerator_ne_zero gp (hfin i) (hfin j) (hfin k) (hfin l) (hm i) (hm j) (hm k) (hm l)
        (hd.ne ij.ne) (hd.ne (ij.trans jk).ne) (hd.ne ((ij.trans jk).trans kl).ne)
        (hd.ne jk.ne) (hd.ne (jk.trans kl).ne) (hd.ne kl.ne)
  | offHyperbola i =>
    have h := mt (HPoint.xy_product_eq (hfin i) 36).mp (hoff i (of_decide_eq_true ht))
    simpa only [SupportGuard.poly,eval_sub,eval_mul,eval_c,eval_sq,HPoly.eval,Int.cast_ofNat] using h

structure GuardDivision where
  factor : Sparse
  guard : SupportGuard
  quotient : Sparse

def GuardDivision.check (ps : Fin 7 → HPoly) (r : GuardDivision) : Bool :=
  r.guard.valid && Packed.vanishes (r.guard.poly ps ++ neg (mul r.factor r.quotient))

theorem GuardDivision.factor_ne_zero {ps : Fin 7 → HPoly} {r : GuardDivision}
    (check : r.check ps = true) (env : ℕ → ℝ)
    (hn : ∀ g : SupportGuard, g.valid = true → eval env (g.poly ps) ≠ 0) : eval env r.factor ≠ 0 := by
  have e : r.guard.valid = true ∧
      Packed.vanishes (r.guard.poly ps ++ neg (mul r.factor r.quotient)) = true := by
    simpa [GuardDivision.check] using check
  have h := Packed.vanishes_sound e.2 env
  intro hf
  simp only [eval_append,eval_neg,eval_mul,hf,zero_mul,neg_zero,add_zero] at h
  exact hn _ e.1 h

theorem configuration_injective {p q : HPoint ℝ}
    (hp : ∀ i, anchor i ≠ p.toPlane) (hq : ∀ i, anchor i ≠ q.toPlane)
    (hne : p.toPlane ≠ q.toPlane) :
    Function.Injective (fun n => (HPoint.configuration p q n).toPlane) := by
  intro i j eq
  by_cases hi : i.val < 5 <;> by_cases hj : j.val < 5
  · simp only [HPoint.configuration,dite_eq_left hi,dite_eq_left hj,HPoint.toPlane_ofPlane] at eq
    exact Fin.ext (congrArg (fun k : Fin 5 => k.val) (anchor_injective eq))
  · simp only [HPoint.configuration,dite_eq_left hi,dite_eq_right hj,HPoint.toPlane_ofPlane] at eq
    split at eq
    · exact (hp _ eq).elim
    · exact (hq _ eq).elim
  · simp only [HPoint.configuration,dite_eq_right hi,dite_eq_left hj,HPoint.toPlane_ofPlane] at eq
    split at eq
    · exact (hp _ eq.symm).elim
    · exact (hq _ eq.symm).elim
  · simp only [HPoint.configuration,dite_eq_right hi,dite_eq_right hj] at eq
    by_cases hi' : i = 5 <;> by_cases hj' : j = 5 <;> simp only [hi',hj',ite_true,ite_false] at eq
    · exact hi'.trans hj'.symm
    · exact (hne eq).elim
    · exact (hne eq.symm).elim
    · exact Fin.ext (by omega)

theorem configuration_guards_ne_zero {p q : HPoly} (env : ℕ → ℝ) {S : Set ℝ²}
    (gp : InGeneralPosition S) (ha : ∀ i, anchor i ∈ S)
    (hp : (p.eval env).toPlane ∈ S) (hq : (q.eval env).toPlane ∈ S)
    (zp : (p.eval env).z ≠ 0) (zq : (q.eval env).z ≠ 0)
    (hna : ∀ i, anchor i ≠ (p.eval env).toPlane) (hnb : ∀ i, anchor i ≠ (q.eval env).toPlane)
    (hne : (p.eval env).toPlane ≠ (q.eval env).toPlane)
    (offp : (p.eval env).toPlane 0 * (p.eval env).toPlane 1 ≠ 36)
    (offq : (q.eval env).toPlane 0 * (q.eval env).toPlane 1 ≠ 36)
    (g : SupportGuard) (hg : g.valid = true) :
    eval env (g.poly (HPoly.configuration p q)) ≠ 0 := by
  apply g.eval_ne_zero env gp _ _ _ _ hg
  · intro i
    rw [HPoly.eval_configuration]
    unfold HPoint.configuration
    split
    · simpa using ha _
    · split
      · exact hp
      · exact hq
  · intro i
    rw [HPoly.eval_configuration]
    unfold HPoint.configuration
    split
    · simp
    · split
      · exact zp
      · exact zq
  · simpa only [HPoly.eval_configuration] using configuration_injective hna hnb hne
  · intro i hi
    rw [HPoly.eval_configuration]
    unfold HPoint.configuration
    split
    · omega
    · split
      · exact offp
      · exact offq

end E827.FiveAnchor
