module

public import E827FiveAnchorLean.Dense
public import E827FiveAnchorLean.SupportChart

/-! From the positive square roots of the two support discriminants to the
one-variable coefficient field used for the elimination witnesses. -/

@[expose] public section

namespace E827.FiveAnchor

open E827.FiveAnchor.Certificate.Dense

noncomputable def joinedRoot (d e : ℤ) : ℝ := Real.sqrt (d : ℝ) + Real.sqrt (e : ℝ)

def joinedPolynomial (d e : ℤ) : Coeffs := [(d-e)^2,0,-2*(d+e),0,1]

theorem joinedPolynomial_root (d e : ℤ) (hd : 0 ≤ d) (he : 0 ≤ e) :
    value (joinedRoot d e) (joinedPolynomial d e) = 0 := by
  have ds : Real.sqrt (d : ℝ)^2 = d := Real.sq_sqrt (by exact_mod_cast hd)
  have es : Real.sqrt (e : ℝ)^2 = e := Real.sq_sqrt (by exact_mod_cast he)
  simp [joinedPolynomial,joinedRoot]
  linear_combination
    (Real.sqrt (d : ℝ)^2 - (d : ℝ) + 4*Real.sqrt (d : ℝ)*Real.sqrt (e : ℝ)
      + 6*Real.sqrt (e : ℝ)^2 - 2*(e : ℝ))*ds +
    (4*(d : ℝ)+Real.sqrt (e : ℝ)^2-(e : ℝ)+4*Real.sqrt (d : ℝ)*Real.sqrt (e : ℝ))*es

def firstRadicalNumerator (d e : ℤ) : Coeffs := [0,3*d+e,0,-1]

def secondRadicalNumerator (d e : ℤ) : Coeffs := [0,d+3*e,0,-1]

theorem firstRadical_eq (d e : ℤ) (hd : 0 ≤ d) (he : 0 ≤ e) (hne : d ≠ e) :
    Real.sqrt (d : ℝ) =
      value (joinedRoot d e) (firstRadicalNumerator d e) / (2*((d : ℝ)-e)) := by
  have ds : Real.sqrt (d : ℝ)^2 = d := Real.sq_sqrt (by exact_mod_cast hd)
  have es : Real.sqrt (e : ℝ)^2 = e := Real.sq_sqrt (by exact_mod_cast he)
  have ne : (d : ℝ) ≠ e := by exact_mod_cast hne
  apply (eq_div_iff (mul_ne_zero (by norm_num) (sub_ne_zero.mpr ne))).mpr
  simp [firstRadicalNumerator,joinedRoot]
  linear_combination
    (Real.sqrt (d : ℝ)+3*Real.sqrt (e : ℝ))*ds +
    (3*Real.sqrt (d : ℝ)+Real.sqrt (e : ℝ))*es

theorem secondRadical_eq (d e : ℤ) (hd : 0 ≤ d) (he : 0 ≤ e) (hne : d ≠ e) :
    Real.sqrt (e : ℝ) =
      value (joinedRoot d e) (secondRadicalNumerator d e) / (2*((e : ℝ)-d)) := by
  simpa [firstRadicalNumerator,secondRadicalNumerator,joinedRoot,add_comm,mul_comm] using
    firstRadical_eq e d he hd hne.symm

theorem singleRadical_root (d : ℤ) (hd : 0 ≤ d) :
    value (Real.sqrt (d : ℝ)) [-d,0,1] = 0 := by
  have ds : Real.sqrt (d : ℝ)^2 = d := Real.sq_sqrt (by exact_mod_cast hd)
  simp
  linear_combination ds

end E827.FiveAnchor
