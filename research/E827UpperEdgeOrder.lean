import E827UpperAnalytic

/-! Exact order of the edge weights in the linear relaxation. The lemmas
apply equally to distinct and repeated indices, since only positivity of
the four magnitudes is required. -/

namespace E827Upper

theorem twice_logEdge {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    2 * logEdge a b = Real.log ((1+a*b)^2/(a*b)) := by
  rw [Real.log_div (by positivity) (by positivity), Real.log_pow, Real.log_mul ha.ne' hb.ne']
  unfold logEdge
  ring

/-- Compare the squared arguments of the two logarithms by factoring
the numerator after clearing their positive denominators. -/
theorem logEdge_lt_iff_product {a b c d : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hd : 0 < d) :
    logEdge a b < logEdge c d ↔ 0 < (c*d-a*b)*(a*b*c*d-1) := by
  calc
    logEdge a b < logEdge c d ↔ 2*logEdge a b < 2*logEdge c d := by
      constructor <;> intro h <;> linarith only [h]
    _ ↔ (1+a*b)^2/(a*b) < (1+c*d)^2/(c*d) := by
      rw [twice_logEdge ha hb, twice_logEdge hc hd, Real.log_lt_log_iff (by positivity) (by positivity)]
    _ ↔ 0 < (c*d-a*b)*(a*b*c*d-1) := by
      rw [div_lt_div_iff₀ (mul_pos ha hb) (mul_pos hc hd)]
      constructor <;> intro h <;> nlinarith only [h]

theorem logEdge_eq_iff_product {a b c d : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hd : 0 < d) :
    logEdge a b = logEdge c d ↔ a*b = c*d ∨ a*b*c*d = 1 := by
  calc
    logEdge a b = logEdge c d ↔ 2*logEdge a b = 2*logEdge c d := by
      constructor <;> intro h <;> linarith only [h]
    _ ↔ (1+a*b)^2/(a*b) = (1+c*d)^2/(c*d) := by
      rw [twice_logEdge ha hb, twice_logEdge hc hd]
      exact Real.log_injOn_pos.eq_iff (show 0 < (1+a*b)^2/(a*b) by positivity)
        (show 0 < (1+c*d)^2/(c*d) by positivity)
    _ ↔ (c*d-a*b)*(a*b*c*d-1) = 0 := by
      rw [div_eq_div_iff (mul_ne_zero ha.ne' hb.ne') (mul_ne_zero hc.ne' hd.ne')]
      constructor <;> intro h <;> nlinarith only [h]
    _ ↔ a*b = c*d ∨ a*b*c*d = 1 := by
      rw [mul_eq_zero, sub_eq_zero, sub_eq_zero]
      exact or_congr eq_comm Iff.rfl

private theorem log_four_product {a b c d : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hd : 0 < d) :
    Real.log (a*b*c*d) = (Real.log a + Real.log b) + (Real.log c + Real.log d) := by
  rw [Real.log_mul (by positivity) hd.ne', Real.log_mul (by positivity) hc.ne',
    Real.log_mul ha.ne' hb.ne']
  ring

/-- Boolean linear comparisons in the seven log variables, as used in the
order model. The two pair sums may be negative or zero. -/
theorem logEdge_lt_iff_logSums {a b c d : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hd : 0 < d) :
    let p := Real.log a + Real.log b
    let q := Real.log c + Real.log d
    logEdge a b < logEdge c d ↔ (p < q ∧ 0 < p+q) ∨ (q < p ∧ p+q < 0) := by
  dsimp only
  have hab := mul_pos ha hb
  have hcd := mul_pos hc hd
  rw [logEdge_lt_iff_product ha hb hc hd, mul_pos_iff, sub_pos, sub_pos, sub_neg, sub_neg,
    ← log_four_product ha hb hc hd, Real.log_pos_iff (by positivity), Real.log_neg_iff (by positivity),
    ← Real.log_mul ha.ne' hb.ne', ← Real.log_mul hc.ne' hd.ne',
    Real.log_lt_log_iff hab hcd, Real.log_lt_log_iff hcd hab]

theorem logEdge_eq_iff_logSums {a b c d : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hd : 0 < d) :
    let p := Real.log a + Real.log b
    let q := Real.log c + Real.log d
    logEdge a b = logEdge c d ↔ p=q ∨ p+q=0 := by
  dsimp only
  rw [logEdge_eq_iff_product ha hb hc hd, ← log_four_product ha hb hc hd,
    ← Real.log_mul ha.ne' hb.ne', ← Real.log_mul hc.ne' hd.ne',
    Real.log_injOn_pos.eq_iff (mul_pos ha hb) (mul_pos hc hd)]
  constructor
  · rintro (h | h)
    · exact Or.inl h
    · exact Or.inr (by rw [h, Real.log_one])
  · rintro (h | h)
    · exact Or.inl h
    · exact Or.inr (Real.eq_one_of_pos_of_log_eq_zero (by positivity) h)

end E827Upper
