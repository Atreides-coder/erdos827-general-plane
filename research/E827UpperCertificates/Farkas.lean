import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum

/-! A kernel-level Farkas certificate for homogeneous linear real inequalities.
An untrusted search program supplies natural coefficients. The checker only
needs the integer column sums and one strictly positive summand. -/
namespace E827Upper.Farkas

open Finset

def value {n : ℕ} (a : Fin n → ℤ) (x : Fin n → ℝ) : ℝ :=
  ∑ j, (a j : ℝ) * x j

theorem contradiction {m n : ℕ} (a : Fin m → Fin n → ℤ) (c : Fin m → ℕ)
    (x : Fin n → ℝ) (hc : ∀ j, ∑ i, (c i : ℤ) * a i j = 0)
    (hn : ∀ i, 0 ≤ value (a i) x)
    (hp : ∃ i, 0 < c i ∧ 0 < value (a i) x) : False := by
  obtain ⟨k, hk, hval⟩ := hp
  have positive : 0 < ∑ i, (c i : ℝ) * value (a i) x := by
    apply Finset.sum_pos'
    · exact fun i _ => mul_nonneg (Nat.cast_nonneg _) (hn i)
    · exact ⟨k, Finset.mem_univ _, mul_pos (Nat.cast_pos.mpr hk) hval⟩
  have zero : ∑ i, (c i : ℝ) * value (a i) x = 0 := by
    simp only [value, Finset.mul_sum, ← mul_assoc]
    rw [Finset.sum_comm]
    apply Finset.sum_eq_zero
    intro j _
    rw [← Finset.sum_mul]
    have hj : ∑ i, (c i : ℝ) * (a i j : ℝ) = 0 := by exact_mod_cast hc j
    rw [hj, zero_mul]
  exact (ne_of_gt positive) zero

end E827Upper.Farkas
