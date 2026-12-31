module

public import E827FiveAnchorLean.PackedProjection

/-! Evaluate the packed identity in factored form. Bounds for the product
coefficients are calculated from the operand lists separately. -/

@[expose] public section

namespace E827.FiveAnchor.Certificate

open Packed

theorem budget_append (p q : Sparse) : budget (p++q) = budget p + budget q := by
  simp [budget]

theorem budget_timesTerm (a : Term) (p : Sparse) : budget (timesTerm a p) = a.2.natAbs * budget p := by
  induction p with
  | nil => simp [timesTerm,budget]
  | cons b p ih =>
    change (a.2*b.2).natAbs + budget (timesTerm a p) =
      a.2.natAbs * (b.2.natAbs + budget p)
    rw [ih,Int.natAbs_mul,Nat.mul_add]

theorem budget_rawProduct (p q : Sparse) : budget (rawProduct p q) = budget p * budget q := by
  induction p with
  | nil => simp [budget,rawProduct]
  | cons a p ih =>
    change budget (timesTerm a q ++ rawProduct p q) = (a.2.natAbs+budget p)*budget q
    rw [budget_append,budget_timesTerm,ih,Nat.add_mul]

theorem firstDegree_mul (a b : Term) : firstDegree (a.mul b) = firstDegree a + firstDegree b := by
  rcases a with ⟨a,m⟩
  rcases b with ⟨b,n⟩
  cases a <;> cases b <;> simp [Term.mul,firstDegree,Exponents.plus]

theorem arity_plus (a b : Exponents) (ha : a.length ≤ 2) (hb : b.length ≤ 2) :
    (a.plus b).length ≤ 2 := by
  have aux (a b : Exponents) : (a.plus b).length = max a.length b.length := by
    induction a generalizing b with
    | nil => simp [Exponents.plus]
    | cons i a ih =>
      cases b with
      | nil => simp [Exponents.plus]
      | cons j b =>
        simp only [Exponents.plus,List.length_cons,ih]
        omega
  rw [aux]
  exact max_le ha hb

theorem mem_rawProduct {p q : Sparse} {t : Term} (h : t ∈ rawProduct p q) :
    ∃ a ∈ p, ∃ b ∈ q, a.mul b = t := by
  obtain ⟨a,ha,hm⟩ := List.mem_flatMap.mp h
  obtain ⟨b,hb,e⟩ := List.mem_map.mp hm
  exact ⟨a,ha,b,hb,e⟩

theorem firstDegree_product_lt {p q : Sparse} {t : Term} (h : t ∈ rawProduct p q) :
    firstDegree t < width p + width q := by
  obtain ⟨a,ha,b,hb,rfl⟩ := mem_rawProduct h
  rw [firstDegree_mul]
  exact Nat.add_lt_add (first_lt_width p ha) (first_lt_width q hb)

theorem arity_product {p q : Sparse} (hp : ∀ t ∈ p, t.1.length ≤ 2)
    (hq : ∀ t ∈ q, t.1.length ≤ 2) {t : Term} (h : t ∈ rawProduct p q) :
    t.1.length ≤ 2 := by
  obtain ⟨a,ha,b,hb,rfl⟩ := mem_rawProduct h
  exact arity_plus a.1 b.1 (hp a ha) (hq b hb)

def bivariate (p : Sparse) : Bool := p.all (fun t => decide (t.1.length ≤ 2))

def factoredIdentity (a p b q out : Sparse) : Bool :=
  let k := max (width a+width p) (max (width b+width q) (width out))
  let B : ℤ := (budget a*budget p + budget b*budget q + budget out + 2 : ℕ)
  bivariate (a ++ p ++ b ++ q ++ out) &&
    decide (evalAt a k B * evalAt p k B + evalAt b k B * evalAt q k B = evalAt out k B)

theorem factoredIdentity_sound {a p b q out : Sparse} (h : factoredIdentity a p b q out = true)
    (x : ℕ → ℝ) : eval x a * eval x p + eval x b * eval x q = eval x out := by
  let k := max (width a+width p) (max (width b+width q) (width out))
  let B : ℤ := (budget a*budget p + budget b*budget q + budget out + 2 : ℕ)
  let v := rawProduct a p ++ rawProduct b q ++ neg out
  obtain ⟨ht,hz⟩ : (∀ t ∈ a ++ p ++ b ++ q ++ out, t.1.length ≤ 2) ∧
      evalAt a k B * evalAt p k B + evalAt b k B * evalAt q k B = evalAt out k B := by
    simpa only [factoredIdentity,bivariate,Bool.and_eq_true,List.all_eq_true,decide_eq_true_eq,k,B]
      using h
  have width_out : width out ≤ k := (le_max_right ..).trans (le_max_right ..)
  have width_l : width a+width p ≤ k := le_max_left ..
  have width_r : width b+width q ≤ k := (le_max_left ..).trans (le_max_right ..)
  have hk : 0 < k := by
    apply lt_of_lt_of_le _ width_out
    simp [width]
  have hv : (budget v : ℤ) < B := by
    have hh : budget v = budget a*budget p + budget b*budget q + budget out := by
      simp only [v,budget_append,budget_rawProduct,neg,budget_timesTerm]
      simp
    simp [hh,B]
  have hf (t : Term) (mem : t ∈ v) : firstDegree t < k := by
    simp only [v,List.mem_append] at mem
    rcases mem with (l | r) | o
    · exact (firstDegree_product_lt l).trans_le width_l
    · exact (firstDegree_product_lt r).trans_le width_r
    · obtain ⟨j,hj,rfl⟩ := List.mem_map.mp o
      rw [firstDegree_mul,show firstDegree (([], -1) : Term) = 0 from rfl,zero_add]
      exact (first_lt_width out hj).trans_le width_out
  have ha (t : Term) (mem : t ∈ v) : t.1.length ≤ 2 := by
    simp only [v,List.mem_append] at mem
    rcases mem with (l | r) | o
    · exact arity_product (fun j hj => ht j (by simp [hj])) (fun j hj => ht j (by simp [hj])) l
    · exact arity_product (fun j hj => ht j (by simp [hj])) (fun j hj => ht j (by simp [hj])) r
    · obtain ⟨j,hj,rfl⟩ := List.mem_map.mp o
      exact ht j (by simp [hj])
  have hb : evalAt v k B = 0 := by
    simpa only [evalAt, v, eval_append, eval_rawProduct, eval_neg, ← sub_eq_add_neg, sub_eq_zero]
      using hz
  have res := eval_zero_of_bounded_pack hk hv hf ha hb x
  simpa only [v, eval_append, eval_rawProduct, eval_neg, ← sub_eq_add_neg, sub_eq_zero] using res

def Projection.compactValid (w : Projection) (p q : Sparse) (second : Bool) : Bool :=
  factoredIdentity w.firstMultiplier p w.secondMultiplier q (embed second w.output) &&
    decide (w.output.value w.nonzeroSample ≠ 0)

theorem Projection.compactSound {w : Projection} {p q : Sparse} {second : Bool}
    (h : w.compactValid p q second = true) (x y : ℝ)
    (hp : eval (coordinateAssignment x y) p = 0) (hq : eval (coordinateAssignment x y) q = 0) :
    w.output.poly.IsRoot (if second then y else x) ∧ w.output.poly ≠ 0 := by
  have hh : factoredIdentity w.firstMultiplier p w.secondMultiplier q (embed second w.output) = true ∧
      decide (w.output.value w.nonzeroSample ≠ 0) = true := by
    simpa [Projection.compactValid] using h
  refine ⟨?_,w.output.poly_ne_zero_of_sample w.nonzeroSample (of_decide_eq_true hh.2)⟩
  have e := factoredIdentity_sound hh.1 (coordinateAssignment x y)
  simpa [Polynomial.IsRoot,Uni.eval_poly,eval_embed,hp,hq,eq_comm] using e

end E827.FiveAnchor.Certificate
