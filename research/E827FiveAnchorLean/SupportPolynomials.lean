module

public import E827FiveAnchorLean.SupportWindow
public import E827FiveAnchorLean.ProjectionCompact

/-! Compute support-pair windows over the integer polynomial representation.
Polynomial evaluation agrees with the denominator-cleared planar predicates. -/

@[expose] public section

open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

abbrev HPoly := HPoint Sparse

def HPoly.eval (env : ℕ → ℝ) (p : HPoly) : HPoint ℝ :=
  ⟨Certificate.eval env p.x,Certificate.eval env p.y,Certificate.eval env p.z⟩

def HPoly.anchor (i : Fin 5) : HPoly :=
  ⟨c (anchorCoords i).1,c (anchorCoords i).2,c 1⟩

theorem HPoly.eval_anchor (env : ℕ → ℝ) (i : Fin 5) :
    (HPoly.anchor i).eval env = HPoint.ofPlane (E827.FiveAnchor.anchor i) := by
  simp [HPoly.eval,HPoly.anchor,HPoint.ofPlane,E827.FiveAnchor.anchor]

def HPoly.normNumerator (p q : HPoly) : Sparse :=
  add (sq (sub (mul q.x p.z) (mul p.x q.z))) (sq (sub (mul q.y p.z) (mul p.y q.z)))

@[simp] theorem HPoly.eval_normNumerator (env : ℕ → ℝ) (p q : HPoly) :
    Certificate.eval env (HPoly.normNumerator p q) = HPoint.normNumerator (p.eval env) (q.eval env) := by
  simp [HPoly.normNumerator,HPoint.normNumerator,HPoly.eval,pow_two]

def HPoly.determinant (p q r : HPoly) : Sparse :=
  add (sub (mul p.x (sub (mul q.y r.z) (mul r.y q.z))) (mul p.y (sub (mul q.x r.z) (mul r.x q.z))))
    (mul p.z (sub (mul q.x r.y) (mul r.x q.y)))

@[simp] theorem HPoly.eval_determinant (env : ℕ → ℝ) (p q r : HPoly) :
    Certificate.eval env (HPoly.determinant p q r) = HPoint.determinant (p.eval env) (q.eval env) (r.eval env) := by
  simp [HPoly.determinant,HPoint.determinant,HPoly.eval]

def HPoly.pairWindow (w : Fin 10) (p q : HPoly) (i : Fin 5) : HPoly :=
  if h : i.val < 3 then HPoly.anchor (tripleIndex w ⟨i.val,h⟩)
  else if i = 3 then p else q

@[simp] theorem HPoly.eval_pairWindow (env : ℕ → ℝ) (w : Fin 10) (p q : HPoly) (i : Fin 5) :
    (HPoly.pairWindow w p q i).eval env = homogeneousPairWindow w (p.eval env) (q.eval env) i := by
  unfold HPoly.pairWindow homogeneousPairWindow
  split
  · simp [HPoly.eval_anchor]
  · split <;> rfl

structure PairFactorization where
  first : Fin 10
  second : Fin 10
  scale : ℤ
  factors : List Sparse

end E827.FiveAnchor
