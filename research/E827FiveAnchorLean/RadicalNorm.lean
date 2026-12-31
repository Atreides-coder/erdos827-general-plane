module

public import E827FiveAnchorLean.FactoredExpressions
public import E827FiveAnchorLean.JoinedRadicals

/-! Norm certificates for bivariate window factors with one or two square
roots in their coefficients. All output factor multiplicities are retained. -/

@[expose] public section

namespace E827.FiveAnchor

open Certificate

structure RadicalFactor where
  constantTerm : Sparse
  linearTerm : Sparse
  squareTerm : Sparse
  cubeTerm : Sparse
  unit : ℤ
  factors : List Sparse

def RadicalFactor.value (g : RadicalFactor) (env : ℕ → ℝ) (a : ℝ) : ℝ :=
  eval env g.constantTerm + a*(eval env g.linearTerm + a*(eval env g.squareTerm + a*eval env g.cubeTerm))

def RadicalFactor.scalarProduct (g : RadicalFactor) : Expr := .literal (c g.unit)*Expr.product g.factors

def RadicalFactor.singleNorm (g : RadicalFactor) (d : ℤ) : Expr :=
  let u := Expr.literal g.constantTerm + Expr.literal (c d)*Expr.literal g.squareTerm
  let v := Expr.literal g.linearTerm + Expr.literal (c d)*Expr.literal g.cubeTerm
  u*u - Expr.literal (c d)*(v*v)

def RadicalFactor.singleCheck (d : ℤ) (g : RadicalFactor) : Bool :=
  decide (g.unit ≠ 0) && (g.singleNorm d - g.scalarProduct).checkZero

theorem RadicalFactor.product_root {g : RadicalFactor} {env : ℕ → ℝ} (unit : g.unit ≠ 0)
    (z : g.scalarProduct.value env = 0) : ∃ f ∈ g.factors, eval env f = 0 := by
  simp only [scalarProduct,Expr.value_mul,Expr.value,eval_c,Expr.value_product] at z
  have hu : (g.unit : ℝ) ≠ 0 := by exact_mod_cast unit
  exact exists_zero_of_eval_product_eq_zero ((mul_eq_zero.mp z).resolve_left hu)

private theorem single_norm_zero (a u v w z d : ℝ) (h : a^2 = d)
    (zero : u+a*(v+a*(w+a*z)) = 0) : (u+d*w)^2-d*(v+d*z)^2 = 0 := by
  subst d
  linear_combination (u+a^2*w-a*(v+a^2*z))*zero

theorem RadicalFactor.single_root {g : RadicalFactor} {d : ℤ} (ok : g.singleCheck d = true)
    (env : ℕ → ℝ) {a : ℝ} (radical : a^2 = d) (hit : g.value env a = 0) :
    ∃ f ∈ g.factors, eval env f = 0 := by
  have h := Bool.and_eq_true_iff.mp ok
  apply g.product_root (of_decide_eq_true h.1)
  have eq := Expr.checkZero_sound h.2 env
  rw [Expr.value_sub,sub_eq_zero] at eq
  rw [← eq]
  simpa only [singleNorm,Expr.value_sub,Expr.value_add,Expr.value_mul,Expr.value,eval_c,← pow_two]
    using single_norm_zero a _ _ _ _ _ radical hit

/-- Reduce a cubic in r+s to the basis 1,r,s,r*s, then take two quadratic norms. -/
def RadicalFactor.doubleNorm (g : RadicalFactor) (d e : ℤ) : Expr :=
  let a := Expr.literal g.constantTerm
  let b := Expr.literal g.linearTerm
  let c' := Expr.literal g.squareTerm
  let z := Expr.literal g.cubeTerm
  let D := Expr.literal (c d)
  let E := Expr.literal (c e)
  let two := Expr.literal (c 2)
  let u := a+(D+E)*c'
  let v := b+(D+two*E+E)*z
  let w := b+(D+two*D+E)*z
  let k := two*c'
  let l := u*u+D*(v*v)-E*(w*w+D*(k*k))
  let n := two*(u*v-E*(w*k))
  l*l-D*(n*n)

def RadicalFactor.doubleCheck (d e : ℤ) (g : RadicalFactor) : Bool :=
  decide (g.unit ≠ 0) && (g.doubleNorm d e - g.scalarProduct).checkZero

private theorem quadratic_step {u v r D : ℝ} (hr : r^2 = D) (z : u+r*v = 0) :
    u*u-D*(v*v) = 0 := by
  subst D
  linear_combination (u-r*v)*z

theorem RadicalFactor.double_root {g : RadicalFactor} {d e : ℤ} (ok : g.doubleCheck d e = true)
    (env : ℕ → ℝ) {r s : ℝ} (hr : r^2 = d) (hs : s^2 = e) (hit : g.value env (r+s) = 0) :
    ∃ f ∈ g.factors, eval env f = 0 := by
  have h := Bool.and_eq_true_iff.mp ok
  apply g.product_root (of_decide_eq_true h.1)
  have eq := Expr.checkZero_sound h.2 env
  rw [Expr.value_sub,sub_eq_zero] at eq
  rw [← eq]
  let a := eval env g.constantTerm
  let b := eval env g.linearTerm
  let c' := eval env g.squareTerm
  let z := eval env g.cubeTerm
  let D := (d : ℝ)
  let E := (e : ℝ)
  let u := a+(D+E)*c'
  let v := b+(D+2*E+E)*z
  let w := b+(D+2*D+E)*z
  let k := 2*c'
  have zero : (u+r*v)+s*(w+r*k) = 0 := by
    change a+(r+s)*(b+(r+s)*(c'+(r+s)*z)) = 0 at hit
    dsimp only [u,v,w,k,D,E]
    rw [← hr,← hs]
    linear_combination hit
  have first := quadratic_step hs zero
  have second : u*u+D*(v*v)-E*(w*w+D*(k*k)) + r*(2*(u*v-E*(w*k))) = 0 := by
    change r^2 = D at hr
    change _ - E * _ = 0 at first
    rw [← hr]
    linear_combination first
  have last := quadratic_step hr second
  simpa only [doubleNorm,Expr.value_mul,Expr.value_sub,Expr.value_add,Expr.value,eval_c,
    Int.cast_ofNat,u,v,w,k,a,b,c',z,D,E] using last

end E827.FiveAnchor
