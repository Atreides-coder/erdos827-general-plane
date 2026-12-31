module

public import E827FiveAnchorLean.Dense

/-! Root covers certified by positive homogeneous transforms on the gaps.
A straddling interval has exactly one root by continuity and Rolle's theorem. -/

@[expose] public section

open Set

namespace E827.FiveAnchor.Certificate.Dense

def scaledValue (p : Coeffs) (a d : ℤ) : ℤ := value 0 (hom a 0 d 0 p).1

theorem scaledValue_relation (p : Coeffs) (a d : ℤ) (hd : 0 < d) :
    (scaledValue p a d : ℝ)*(d : ℝ) = (d : ℝ)^p.length * value ((a : ℝ)/(d : ℝ)) p := by
  have hd' : 0 < (d : ℝ) := by exact_mod_cast hd
  have hn := value_hom_cross (R := ℝ) 0 ((a : ℝ)/(d : ℝ)) a 0 d 0 p
    (by simp [div_mul_cancel₀ _ hd'.ne'])
  rw [value_hom_den] at hn
  simp [scaledValue,value_int_cast] at hn ⊢
  exact hn

theorem value_pos_of_scaledValue_pos (p : Coeffs) (a d : ℤ) (hd : 0 < d)
    (h : 0 < scaledValue p a d) : 0 < value ((a : ℝ)/(d : ℝ)) p := by
  have hp : 0 < (scaledValue p a d : ℝ)*(d : ℝ) :=
    mul_pos (by exact_mod_cast h) (by exact_mod_cast hd)
  rw [scaledValue_relation p a d hd] at hp
  exact pos_of_mul_pos_right hp (by positivity)

theorem value_neg_of_scaledValue_neg (p : Coeffs) (a d : ℤ) (hd : 0 < d)
    (h : scaledValue p a d < 0) : value ((a : ℝ)/(d : ℝ)) p < 0 := by
  have hn : (scaledValue p a d : ℝ)*(d : ℝ) < 0 :=
    mul_neg_of_neg_of_pos (by exact_mod_cast h) (by exact_mod_cast hd)
  rw [scaledValue_relation p a d hd] at hn
  exact neg_of_mul_neg_right hn (by positivity)

theorem value_ne_zero_of_scaledValue_ne_zero (p : Coeffs) (a d : ℤ) (hd : 0 < d)
    (h : scaledValue p a d ≠ 0) : value ((a : ℝ)/(d : ℝ)) p ≠ 0 := by
  rcases lt_or_gt_of_ne h with h | h
  · exact (value_neg_of_scaledValue_neg p a d hd h).ne
  · exact (value_pos_of_scaledValue_pos p a d hd h).ne'

def gap (p : Coeffs) (a b d : ℤ) : Bool :=
  sameSign (hom a b d d p).1 && decide (scaledValue p b d ≠ 0)

def lowerTail (p : Coeffs) (a d : ℤ) : Bool := sameSign (hom a (-d) d 0 p).1

def upperTail (p : Coeffs) (b d : ℤ) : Bool := sameSign (hom b d d 0 p).1

theorem transform_noroot {p : Coeffs} {a b c d : ℤ} {x t : ℝ} (ht : 0 ≤ t)
    (hden : (c : ℝ)+(d : ℝ)*t ≠ 0)
    (hrel : (a : ℝ)+(b : ℝ)*t = x*((c : ℝ)+(d : ℝ)*t))
    (check : sameSign (hom a b c d p).1 = true) : value x p ≠ 0 := by
  intro h
  have e := value_hom_cross t x a b c d p hrel
  rw [h,mul_zero] at e
  exact value_ne_zero_of_sameSign ht _ check ((mul_eq_zero.mp e).resolve_right hden)

theorem gap_noroot {p : Coeffs} {a b d : ℤ} (hd : 0 < d) {x : ℝ}
    (hx : x ∈ Icc ((a : ℝ)/(d : ℝ)) ((b : ℝ)/(d : ℝ))) (check : gap p a b d = true) :
    value x p ≠ 0 := by
  have hc : sameSign (hom a b d d p).1 = true ∧ scaledValue p b d ≠ 0 := by
    simpa [gap] using check
  have hD : 0 < (d : ℝ) := by exact_mod_cast hd
  rcases eq_or_lt_of_le hx.2 with eql | less
  · rw [eql]
    exact value_ne_zero_of_scaledValue_ne_zero p b d hd hc.2
  · let t := ((d : ℝ)*x-a)/((b : ℝ)-(d : ℝ)*x)
    have hbelow : (d : ℝ)*x < b := by
      have e := (lt_div_iff₀ hD).mp less
      simpa [mul_comm] using e
    have hge : (a : ℝ) ≤ (d : ℝ)*x := by
      have e := (div_le_iff₀ hD).mp hx.1
      simpa [mul_comm] using e
    have ht : 0 ≤ t := div_nonneg (sub_nonneg.mpr hge) (sub_pos.mpr hbelow).le
    refine transform_noroot ht (by positivity) ?_ hc.1
    try dsimp [t]
    field_simp [ne_of_gt (sub_pos.mpr hbelow)]
    ring

theorem lowerTail_noroot {p : Coeffs} {a d : ℤ} (hd : 0 < d) {x : ℝ}
    (hx : x ≤ (a : ℝ)/(d : ℝ)) (check : lowerTail p a d = true) : value x p ≠ 0 := by
  let t := (a : ℝ)/(d : ℝ)-x
  have hD : 0 < (d : ℝ) := by exact_mod_cast hd
  refine transform_noroot (sub_nonneg.mpr hx : 0 ≤ t) ?_ ?_ check
  · simpa using hD.ne'
  · push_cast
    field_simp
    ring

theorem upperTail_noroot {p : Coeffs} {b d : ℤ} (hd : 0 < d) {x : ℝ}
    (hx : (b : ℝ)/(d : ℝ) ≤ x) (check : upperTail p b d = true) : value x p ≠ 0 := by
  let t := x-(b : ℝ)/(d : ℝ)
  have hD : 0 < (d : ℝ) := by exact_mod_cast hd
  refine transform_noroot (sub_nonneg.mpr hx : 0 ≤ t) ?_ ?_ check
  · simpa using hD.ne'
  · field_simp
    ring

def straddles (p : Coeffs) (a b d : ℤ) : Bool :=
  decide (scaledValue p a d * scaledValue p b d < 0)

def isolating (p : Coeffs) (a b d : ℤ) : Bool :=
  straddles p a b d && gap (derivative p) a b d

/-- An interval checked as isolating contains precisely one root. -/
theorem isolating_unique {p : Coeffs} {a b d : ℤ} (hd : 0 < d) (hab : a < b)
    (check : isolating p a b d = true) :
    ∃! x : ℝ, x ∈ Icc ((a : ℝ)/(d : ℝ)) ((b : ℝ)/(d : ℝ)) ∧ value x p = 0 := by
  have hc : scaledValue p a d * scaledValue p b d < 0 ∧ gap (derivative p) a b d = true := by
    simpa [isolating,straddles] using check
  have hD : 0 < (d : ℝ) := by exact_mod_cast hd
  have hab' : (a : ℝ)/(d : ℝ) < (b : ℝ)/(d : ℝ) :=
    div_lt_div_of_pos_right (by exact_mod_cast hab) hD
  have hex : ∃ x : ℝ, x ∈ Icc ((a : ℝ)/(d : ℝ)) ((b : ℝ)/(d : ℝ)) ∧ value x p = 0 := by
    have hcont : ContinuousOn (fun x => value x p) (Icc ((a : ℝ)/(d : ℝ)) ((b : ℝ)/(d : ℝ))) :=
      (by simpa only [eval_asPoly] using (asPoly p).continuous.continuousOn)
    rcases mul_neg_iff.mp hc.1 with ⟨ha,hb⟩ | ⟨ha,hb⟩
    · exact intermediate_value_Icc' hab'.le hcont
        ⟨(value_neg_of_scaledValue_neg p b d hd hb).le,(value_pos_of_scaledValue_pos p a d hd ha).le⟩
    · exact intermediate_value_Icc hab'.le hcont
        ⟨(value_neg_of_scaledValue_neg p a d hd ha).le,(value_pos_of_scaledValue_pos p b d hd hb).le⟩
  obtain ⟨x,hx,hzero⟩ := hex
  refine ⟨x,⟨hx,hzero⟩,?_⟩
  intro y hy
  by_contra hne
  have rule (u v : ℝ) (hu : u ∈ Icc ((a : ℝ)/(d : ℝ)) ((b : ℝ)/(d : ℝ)))
      (hv : v ∈ Icc ((a : ℝ)/(d : ℝ)) ((b : ℝ)/(d : ℝ))) (h : u < v)
      (hu' : value u p = 0) (hv' : value v p = 0) : False := by
    have heq : (asPoly p).eval u = (asPoly p).eval v := by simp [hu',hv']
    obtain ⟨z,hz,hder⟩ := exists_deriv_eq_zero h (asPoly p).continuousOn heq
    rw [(asPoly p).deriv,← asPoly_derivative,eval_asPoly] at hder
    apply gap_noroot hd ?_ hc.2 hder
    exact ⟨hu.1.trans hz.1.le,hz.2.le.trans hv.2⟩
  rcases lt_or_gt_of_ne hne with hyx | hxy
  · exact rule y x hy.1 hx hyx hy.2 hzero
  · exact rule x y hx hy.1 hxy hzero hy.2

structure Segment where
  right : ℤ
  root : Bool
  deriving DecidableEq

def chainCheck (p : Coeffs) (d : ℤ) : ℤ → List Segment → Bool
  | a, [] => upperTail p a d
  | a, s::ss =>
    decide (a < s.right) &&
      (if s.root then isolating p a s.right d else gap p a s.right d) &&
      chainCheck p d s.right ss

def intervals : ℤ → List Segment → List (ℤ × ℤ)
  | _, [] => []
  | a, s::ss => if s.root then (a,s.right)::intervals s.right ss else intervals s.right ss

theorem chain_covers {p : Coeffs} {d : ℤ} (hd : 0 < d) (ss : List Segment) (a : ℤ)
    (check : chainCheck p d a ss = true) {x : ℝ} (hx : (a : ℝ)/(d : ℝ) ≤ x)
    (h : value x p = 0) :
    ∃ q ∈ intervals a ss, x ∈ Icc ((q.1 : ℝ)/(d : ℝ)) ((q.2 : ℝ)/(d : ℝ)) := by
  induction ss generalizing a with
  | nil =>
    exact False.elim (upperTail_noroot hd hx check h)
  | cons s ss ih =>
    have hc :
        a < s.right ∧ (if s.root then isolating p a s.right d else gap p a s.right d) = true ∧
          chainCheck p d s.right ss = true := by simpa [chainCheck, and_assoc] using check
    by_cases hle : x ≤ (s.right : ℝ)/(d : ℝ)
    · by_cases hr : s.root = true
      · exact ⟨(a,s.right),by simp [intervals,hr],hx,hle⟩
      · have ng : gap p a s.right d = true := by simpa [hr] using hc.2.1
        exact False.elim (gap_noroot hd ⟨hx,hle⟩ ng h)
    · obtain ⟨q,hq,hxq⟩ := ih s.right hc.2.2 (le_of_lt (lt_of_not_ge hle))
      exact ⟨q,by cases hb : s.root <;> simp [intervals,hb,hq],hxq⟩

theorem chain_isolates {p : Coeffs} {d : ℤ} (hd : 0 < d) (ss : List Segment) (a : ℤ)
    (check : chainCheck p d a ss = true) (q : ℤ × ℤ) (hq : q ∈ intervals a ss) :
    ∃! x : ℝ, x ∈ Icc ((q.1 : ℝ)/(d : ℝ)) ((q.2 : ℝ)/(d : ℝ)) ∧ value x p = 0 := by
  induction ss generalizing a with
  | nil => simp [intervals] at hq
  | cons s ss ih =>
    have hc :
        a < s.right ∧ (if s.root then isolating p a s.right d else gap p a s.right d) = true ∧
          chainCheck p d s.right ss = true := by simpa [chainCheck, and_assoc] using check
    by_cases hr : s.root = true
    · have mem : q = (a,s.right) ∨ q ∈ intervals s.right ss := by simpa [intervals,hr] using hq
      rcases mem with eq | tail
      · subst q
        exact isolating_unique hd hc.1 (by simpa [hr] using hc.2.1)
      · exact ih s.right hc.2.2 tail
    · exact ih s.right hc.2.2 (by simpa [intervals,hr] using hq)

structure Cover where
  denominator : ℤ
  start : ℤ
  segments : List Segment

def Cover.check (p : Coeffs) (w : Cover) : Bool :=
  decide (0 < w.denominator) && lowerTail p w.start w.denominator &&
    chainCheck p w.denominator w.start w.segments

theorem Cover.covers {p : Coeffs} {w : Cover} (good : w.check p = true) {x : ℝ}
    (hz : value x p = 0) : ∃ q ∈ intervals w.start w.segments,
      x ∈ Icc ((q.1 : ℝ)/(w.denominator : ℝ)) ((q.2 : ℝ)/(w.denominator : ℝ)) := by
  have h : 0 < w.denominator ∧ lowerTail p w.start w.denominator = true ∧
      chainCheck p w.denominator w.start w.segments = true := by
    simpa [Cover.check,and_assoc] using good
  rcases le_total x ((w.start : ℝ)/(w.denominator : ℝ)) with lt | gt
  · exact False.elim (lowerTail_noroot h.1 lt h.2.1 hz)
  · exact chain_covers h.1 w.segments w.start h.2.2 gt hz

theorem Cover.isolates {p : Coeffs} {w : Cover} (good : w.check p = true)
    (q : ℤ × ℤ) (hq : q ∈ intervals w.start w.segments) :
    ∃! x : ℝ, x ∈ Icc ((q.1 : ℝ)/(w.denominator : ℝ)) ((q.2 : ℝ)/(w.denominator : ℝ)) ∧
      value x p = 0 := by
  have h : 0 < w.denominator ∧ lowerTail p w.start w.denominator = true ∧
      chainCheck p w.denominator w.start w.segments = true := by
    simpa [Cover.check,and_assoc] using good
  exact chain_isolates h.1 w.segments w.start h.2.2 q hq

end E827.FiveAnchor.Certificate.Dense
