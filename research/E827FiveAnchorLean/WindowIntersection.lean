module

public import E827FiveAnchorLean.RationalFiber
public import E827FiveAnchorLean.SupportCircleLine

/-! One-coordinate projections of collision windows and exact intersections
of their univariate root sets. Cancellation works from the constant terms.
The root zero is tested separately. -/

@[expose] public section

namespace E827.FiveAnchor

open Certificate Certificate.Dense

def HasRoot (x : ℝ) (ps : List Coeffs) : Prop := ∃ p ∈ ps, value x p = 0

def CircleLineHits (s t : ℝ) : Prop := ∀ w ∈ circleLineWindows,
  ∃ f ∈ w.candidates circleLineGuards, eval (coordinateAssignment s t) f = 0

structure AxisRow where
  factor : Sparse
  output : Coeffs
  left : Sparse
  right : Sparse
  unit : ℤ
  parts : List Coeffs

def AxisRow.valid (second : Bool) (base : Sparse) (r : AxisRow) : Bool :=
  factoredIdentity r.left base r.right r.factor (embed second (shiftedUni 0 r.output)) &&
  decide (r.unit ≠ 0) &&
  (plus r.output (Dense.scale (-r.unit) (productCoeffs r.parts))).all (· == 0)

theorem AxisRow.hasRoot {second : Bool} {base : Sparse} {r : AxisRow}
    (h : r.valid second base = true) {s t : ℝ}
    (hf : eval (coordinateAssignment s t) base = 0)
    (hg : eval (coordinateAssignment s t) r.factor = 0) : HasRoot (if second then t else s) r.parts := by
  obtain ⟨hid,hu,hprod⟩ : factoredIdentity r.left base r.right r.factor
      (embed second (shiftedUni 0 r.output)) = true ∧ r.unit ≠ 0 ∧
      (plus r.output (Dense.scale (-r.unit) (productCoeffs r.parts))).all (· == 0) = true := by
    simpa [AxisRow.valid,and_assoc] using h
  have e := factoredIdentity_sound hid (coordinateAssignment s t)
  simp only [hf,hg,mul_zero,add_zero,eval_embed,value_shiftedUni,pow_zero,one_mul] at e
  have eq := value_zero_of_allZero _ hprod (if second then t else s)
  rw [value_plus,← e,zero_add,value_scale,Int.cast_neg,neg_mul,neg_eq_zero,value_productCoeffs] at eq
  have hn : (r.unit : ℝ) ≠ 0 := by exact_mod_cast hu
  exact List.mem_map.mp (List.prod_eq_zero_iff.mp ((mul_eq_zero.mp eq).resolve_left hn))

theorem axis_window_sound {second : Bool} {base : Sparse} {rows : List AxisRow} {g : List Sparse}
    {pool : List Coeffs} {s t : ℝ}
    (keys : rows.map AxisRow.factor = g) (ok : rows.all (AxisRow.valid second base) = true)
    (cover : rows.all (fun r => r.parts.all fun p => pool.contains p) = true)
    (hf : eval (coordinateAssignment s t) base = 0)
    (hz : ∃ f ∈ g, eval (coordinateAssignment s t) f = 0) : HasRoot (if second then t else s) pool := by
  obtain ⟨f,hf',hg⟩ := hz
  obtain ⟨r,hr,rfl⟩ := List.mem_map.mp (keys.symm ▸ hf')
  obtain ⟨p,hp,hz⟩ := AxisRow.hasRoot (List.all_eq_true.mp ok r hr) hf hg
  exact ⟨p,by simpa using List.all_eq_true.mp (List.all_eq_true.mp cover r hr) p hp,hz⟩

def content (p : Coeffs) := p.foldr (fun z n => z.natAbs.gcd n) 0

private theorem content_dvd {z : ℤ} {p : Coeffs} (h : z ∈ p) : (content p : ℤ) ∣ z := by
  have h' : content p ∣ z.natAbs := by
    induction p with
    | nil => simp at h
    | cons a p ih =>
      rcases List.mem_cons.mp h with rfl | hp
      · exact Nat.gcd_dvd_left .. 
      · exact (Nat.gcd_dvd_right ..).trans (ih hp)
  exact Int.natCast_dvd.mpr h'

def primitive (p : Coeffs) : Coeffs :=
  let d := content p
  if d ≤ 1 then p else p.map (· / (d : ℤ))

private theorem primitive_zero {x : ℝ} {p : Coeffs} (h : value x p = 0) : value x (primitive p) = 0 := by
  unfold primitive
  dsimp only
  split
  · exact h
  · rename_i hd
    have eq : Dense.scale (content p : ℤ) (p.map (· / (content p : ℤ))) = p := by
      simp only [Dense.scale,List.map_map]
      calc
        _ = p.map id := List.map_congr_left fun a ha => Int.mul_ediv_cancel' (content_dvd ha)
        _ = p := by simp
    rw [← eq,value_scale] at h
    exact (mul_eq_zero.mp h).resolve_left (by exact_mod_cast (show content p ≠ 0 by omega))

def remainderTail (a b : ℤ) (p q : Coeffs) :=
  primitive (plus (Dense.scale b p) (Dense.scale (-a) q))

private theorem remainderTail_zero {a b : ℤ} {p q : Coeffs} {x : ℝ} (hx : x ≠ 0)
    (hp : value x (a::p) = 0) (hq : value x (b::q) = 0) : value x (remainderTail a b p q) = 0 := by
  apply primitive_zero
  rw [value_plus,value_scale,value_scale,Int.cast_neg]
  apply (mul_eq_zero.mp (show x * ((b : ℝ) * value x p + - (a : ℝ) * value x q) = 0 from ?_)).resolve_left hx
  simp only [value_cons] at hp hq
  linear_combination (b : ℝ)*hp - (a : ℝ)*hq

def apartAux : ℕ → Coeffs → Coeffs → Bool
  | 0, _, _ => false
  | _+1, [a], _ => a != 0
  | _+1, _, [b] => b != 0
  | k+1, a::p, b::q =>
    if a = 0 then apartAux k p (b::q)
    else if b = 0 then apartAux k (a::p) q
    else if q.length ≤ p.length then apartAux k (remainderTail a b p q) (b::q)
    else apartAux k (a::p) (remainderTail b a q p)
  | _+1, _, _ => false

theorem apartAux_sound {n : ℕ} {p q : Coeffs} (check : apartAux n p q = true) {x : ℝ}
    (hx : x ≠ 0) (hp : value x p = 0) (hq : value x q = 0) : False := by
  induction n generalizing p q with
  | zero => simp [apartAux] at check
  | succ n ih =>
    unfold apartAux at check
    split at check <;> first | contradiction | (exfalso; solve | simp_all) | skip
    rename_i k a p b q _ _ he
    cases Nat.succ.inj he
    split at check
    · rename_i ha
      exact ih check (by simpa [ha,hx] using hp) hq
    · split at check
      · rename_i hb
        exact ih check hp (by simpa [hb,hx] using hq)
      · split at check
        · exact ih check (remainderTail_zero hx hp hq) hq
        · exact ih check hp (remainderTail_zero hx hq hp)

def apart (p q : Coeffs) : Bool :=
  (p.headD 0 != 0 || q.headD 0 != 0) && apartAux (p.length+q.length+1) p q

theorem apart_sound {p q : Coeffs} (h : apart p q = true) {x : ℝ}
    (hp : value x p = 0) (hq : value x q = 0) : False := by
  have tests := Bool.and_eq_true_iff.mp h
  by_cases hx : x = 0
  · subst x
    have head (p : Coeffs) : value (0 : ℝ) p = (p.headD 0 : ℤ) := by cases p <;> simp
    rw [head] at hp hq
    have z := tests.1
    rw [Int.cast_eq_zero.mp hp,Int.cast_eq_zero.mp hq] at z
    contradiction
  · exact apartAux_sound tests.2 hx hp hq

def cutCheck (prior other keep : List Coeffs) : Bool :=
  prior.all fun p => keep.contains p || other.all (apart p)

theorem cut_sound {prior other keep : List Coeffs} {x : ℝ} (ok : cutCheck prior other keep = true)
    (h₁ : HasRoot x prior) (h₂ : HasRoot x other) : HasRoot x keep := by
  obtain ⟨p,hp,z⟩ := h₁
  obtain ⟨q,hq,z'⟩ := h₂
  rcases Bool.or_eq_true_iff.mp (List.all_eq_true.mp ok p hp) with h | h
  · exact ⟨p,by simpa using h,z⟩
  · exact False.elim (apart_sound (List.all_eq_true.mp h q hq) z z')

end E827.FiveAnchor
