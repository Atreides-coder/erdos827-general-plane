import E827Orthocentric

/-! Direction constraints for common-edge equal-circumradius comparisons.
The plane, general position and circle predicate are those of Proof.Framework.
Directions modulo π are encoded as twice the angle in Real.Angle.
-/

open EuclideanGeometry Erdos827
open scoped EuclideanGeometry
noncomputable section

namespace E827.Direction

local instance planeDim : Fact (Module.finrank ℝ ℝ² = 2) := ⟨by simp⟩
local instance oriented : Module.Oriented ℝ ℝ² (Fin 2) :=
  ⟨(EuclideanSpace.basisFun (Fin 2) ℝ).toBasis.orientation⟩

private abbrev ori : Orientation ℝ ℝ² (Fin 2) := Module.Oriented.positiveOrientation
private def axis : ℝ² := (EuclideanSpace.basisFun (Fin 2) ℝ) 0
private theorem axis_ne : axis ≠ 0 :=
  (EuclideanSpace.basisFun (Fin 2) ℝ).toBasis.ne_zero 0

/-- Line direction modulo π represented by a doubled angle modulo 2π. -/
def θ (a p : ℝ²) : Real.Angle := (2 : ℤ) • ori.oangle axis (a - p)

/-- A common-edge collision. The first two arguments are the shared edge. -/
def Hit (a b p q : ℝ²) : Prop :=
  ∃ r : ℝ, OnCircleOfRadius {a,b,p} r ∧ OnCircleOfRadius {a,b,q} r

theorem θ_symm (a b : ℝ²) : θ a b = θ b a := by
  unfold θ
  rw [show a - b = -(b-a) by abel, ori.two_zsmul_oangle_neg_right]

theorem θ_sub {a b p : ℝ²} (ha : a ≠ p) (hb : b ≠ p) :
    θ a p - θ b p = (2 : ℤ) • ∡ b p a := by
  unfold θ
  rw [← smul_sub, ori.oangle_sub_left axis_ne (sub_ne_zero.mpr hb) (sub_ne_zero.mpr ha)]
  rfl

private theorem at_center {a b p u : ℝ²} {r : ℝ} (ha : a ≠ p) (hb : b ≠ p)
    (au : dist a u = r) (bu : dist b u = r) (pu : dist p u = r) :
    θ a p - θ b p = ∡ b u a := by
  rw [θ_sub ha hb]
  exact (Sphere.oangle_center_eq_two_zsmul_oangle (s := ⟨u,r⟩)
    (mem_sphere.mpr bu) (mem_sphere.mpr pu) (mem_sphere.mpr au) hb.symm ha.symm).symm

/-- Directed line equation for a nonconcyclic common-edge collision. -/
theorem direction_sum {a b p q : ℝ²} (hab : a ≠ b)
    (hap : a ≠ p) (hbp : b ≠ p) (haq : a ≠ q) (hbq : b ≠ q)
    (hn : ¬Cospherical ({a,b,p,q} : Set ℝ²)) (h : Hit a b p q) :
    θ a p - θ b p + (θ a q - θ b q) = 0 := by
  obtain ⟨r,⟨u,hu⟩,⟨v,hv⟩⟩ := h
  have au := hu a (by simp)
  have bu := hu b (by simp)
  have pu := hu p (by simp)
  have av := hv a (by simp)
  have bv := hv b (by simp)
  have qv := hv q (by simp)
  have huv : u ≠ v := by
    intro e
    subst v
    apply hn
    refine ⟨u,r,?_⟩
    intro w hw
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hw
    rcases hw with rfl | rfl | rfl | rfl
    · exact au
    · exact bu
    · exact pu
    · exact qv
  have s := E827.Orthocentric.chord_sum hab huv au bu av bv
  have ea : a - v = -(b - u) := by rw [eq_sub_of_add_eq s]; abel
  have eb : b - v = -(a - u) := by rw [eq_sub_of_add_eq' s]; abel
  rw [at_center hap hbp au bu pu, at_center haq hbq av bv qv]
  change ori.oangle (b-u) (a-u) + ori.oangle (b-v) (a-v) = 0
  rw [ea, eb, ori.oangle_neg_neg]
  exact oangle_add_oangle_rev b u a

/-- A label on an angle with distinguished vertex a. -/
def τ (a b c : ℝ²) : Real.Angle := θ a b + θ a c - θ b c

theorem τ_swap (a b c : ℝ²) : τ a b c = τ a c b := by
  unfold τ
  rw [θ_symm b c, add_comm (θ a b)]

theorem transfer {a b p q : ℝ²}
    (h : θ a p - θ b p + (θ a q - θ b q) = 0) :
    τ a b p = τ b a q ∧ τ a b q = τ b a p ∧ τ a p q = τ b p q := by
  unfold τ
  rw [θ_symm b a]
  constructor
  · apply sub_eq_zero.mp
    exact (show _ = θ a p - θ b p + (θ a q - θ b q) by abel).trans h
  constructor <;> apply sub_eq_zero.mp <;>
    exact (show _ = θ a p - θ b p + (θ a q - θ b q) by abel).trans h

/-- A collision of labels at a fixed vertex and a fixed leg forces a circle. -/
theorem same_label_circle {f a d e : ℝ²}
    (had : a ≠ d) (hae : a ≠ e) (hfd : f ≠ d) (hfe : f ≠ e)
    (hn : ¬Collinear ℝ ({a,d,f} : Set ℝ²)) (h : τ f a d = τ f a e) :
    Cospherical ({a,d,e,f} : Set ℝ²) := by
  apply cospherical_of_two_zsmul_oangle_eq_of_not_collinear _ hn
  rw [← θ_sub hfd had, ← θ_sub hfe hae]
  apply add_left_cancel (a := θ f a)
  simpa only [τ, ← add_sub_assoc] using h

/-- The equalities propagate even when the two collisions have different radii. -/
theorem path {a b c d f : ℝ²}
    (h₁ : θ a c - θ b c + (θ a d - θ b d) = 0)
    (h₂ : θ b a - θ f a + (θ b d - θ f d) = 0) :
    τ a b c = τ f a d :=
  (transfer h₁).1.trans (transfer h₂).2.2

theorem four_direction_circle {a b c d e f : ℝ²}
    (had : a ≠ d) (hae : a ≠ e) (hfd : f ≠ d) (hfe : f ≠ e)
    (hn : ¬Collinear ℝ ({a,d,f} : Set ℝ²))
    (h₁ : θ a c - θ b c + (θ a d - θ b d) = 0)
    (h₂ : θ a b - θ c b + (θ a e - θ c e) = 0)
    (h₃ : θ b a - θ f a + (θ b d - θ f d) = 0)
    (h₄ : θ c a - θ f a + (θ c e - θ f e) = 0) :
    Cospherical ({a,d,e,f} : Set ℝ²) :=
  same_label_circle had hae hfd hfe hn
    ((path h₁ h₃).symm.trans ((τ_swap a b c).trans (path h₂ h₄)))

private theorem no_circle {S : Set ℝ²} (hg : InGeneralPosition S)
    {a b c d : ℝ²} (ha : a ∈ S) (hb : b ∈ S) (hc : c ∈ S) (hd : d ∈ S)
    (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d)
    (hbc : b ≠ c) (hbd : b ≠ d) (hcd : c ≠ d) :
    ¬Cospherical ({a,b,c,d} : Set ℝ²) := by
  apply hg.2 _ (by simp [Set.insert_subset_iff, ha, hb, hc, hd])
  rw [Set.ncard_insert_of_notMem (by simp [hab, hac, had] : a ∉ ({b,c,d} : Set ℝ²)),
    Set.ncard_insert_of_notMem (by simp [hbc, hbd] : b ∉ ({c,d} : Set ℝ²)),
    Set.ncard_insert_of_notMem (by simp [hcd] : c ∉ ({d} : Set ℝ²)),
    Set.ncard_singleton]

/-- In one label class at f, a has at most one partner. -/
theorem label_matching {S : Set ℝ²} (hg : InGeneralPosition S)
    {f a d e : ℝ²} (hf : f ∈ S) (ha : a ∈ S) (hd : d ∈ S) (he : e ∈ S)
    (haf : a ≠ f) (had : a ≠ d) (hae : a ≠ e) (hfd : f ≠ d) (hfe : f ≠ e)
    (h : τ f a d = τ f a e) : d = e := by
  by_contra hde
  exact no_circle hg ha hd he hf had hae haf hde hfd.symm hfe.symm
    (same_label_circle had hae hfd hfe (hg.1 ha hd hf had hfd.symm haf) h)

/-- The P-pattern with two further collisions is impossible on six distinct
points in general position. The last two radii need not equal the first. -/
theorem six_forbidden {S : Set ℝ²} (hg : InGeneralPosition S)
    {a b c d e f : ℝ²}
    (ha : a ∈ S) (hb : b ∈ S) (hc : c ∈ S) (hd : d ∈ S) (he : e ∈ S) (hf : f ∈ S)
    (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d) (hae : a ≠ e) (haf : a ≠ f)
    (hbc : b ≠ c) (hbd : b ≠ d) (hbe : b ≠ e) (hbf : b ≠ f)
    (hcd : c ≠ d) (hce : c ≠ e) (hcf : c ≠ f)
    (hde : d ≠ e) (hdf : d ≠ f) (hef : e ≠ f)
    (h₁ : Hit a b c d) (h₂ : Hit a c b e)
    (h₃ : Hit b f a d) (h₄ : Hit c f a e) : False := by
  have k₁ := direction_sum hab hac hbc had hbd
    (no_circle hg ha hb hc hd hab hac had hbc hbd hcd) h₁
  have k₂ := direction_sum hac hab hbc.symm hae hce
    (no_circle hg ha hc hb he hac hab hae hbc.symm hce hbe) h₂
  have k₃ := direction_sum hbf hab.symm haf.symm hbd hdf.symm
    (no_circle hg hb hf ha hd hbf hab.symm hbd haf.symm hdf.symm had) h₃
  have k₄ := direction_sum hcf hac.symm haf.symm hce hef.symm
    (no_circle hg hc hf ha he hcf hac.symm hce haf.symm hef.symm hae) h₄
  exact no_circle hg ha hd he hf had hae haf hde hdf hef
    (four_direction_circle had hae hdf.symm hef.symm (hg.1 ha hd hf had hdf haf) k₁ k₂ k₃ k₄)

/-- The sine-rule radius in the same finset predicate, for an actual triangle. -/
private theorem on_sine_circle {a b p : ℝ²}
    (hab : a ≠ b) (hap : a ≠ p) (hbp : b ≠ p)
    (hp : ¬Collinear ℝ ({b,p,a} : Set ℝ²)) :
    OnCircleOfRadius {a,b,p} (dist b a / |Real.Angle.sin (∡ b p a)| / 2) := by
  obtain ⟨u,r,g⟩ := cospherical_of_two_zsmul_oangle_eq_of_not_collinear (p₃ := p) rfl hp
  have bu := g b (by simp)
  have pu := g p (by simp)
  have au := g a (by simp)
  have heq : dist b a / |Real.Angle.sin (∡ b p a)| / 2 = r :=
    Sphere.dist_div_sin_oangle_div_two_eq_radius (s := ⟨u,r⟩)
      (mem_sphere.mpr bu) (mem_sphere.mpr pu) (mem_sphere.mpr au)
      hbp hab.symm hap.symm
  rw [heq]
  refine ⟨u, ?_⟩
  intro x hx
  simp only [Finset.mem_insert, Finset.mem_singleton] at hx
  rcases hx with rfl | rfl | rfl
  · exact au
  · exact bu
  · exact pu

/-- Converse used when closing the direction constraints. -/
theorem hit_of_direction {a b p q : ℝ²} (hab : a ≠ b)
    (hap : a ≠ p) (hbp : b ≠ p) (haq : a ≠ q) (hbq : b ≠ q)
    (hp : ¬Collinear ℝ ({b,p,a} : Set ℝ²)) (hq : ¬Collinear ℝ ({b,q,a} : Set ℝ²))
    (h : θ a p - θ b p + (θ a q - θ b q) = 0) : Hit a b p q := by
  rw [θ_sub hap hbp, θ_sub haq hbq] at h
  have h' : (2 : ℤ) • ∡ b p a = (2 : ℤ) • (-∡ b q a) := by
    rw [smul_neg]
    exact eq_neg_of_add_eq_zero_left h
  have he := Real.Angle.abs_sin_eq_of_two_zsmul_eq h'
  rw [Real.Angle.sin_neg, abs_neg] at he
  refine ⟨_,on_sine_circle hab hap hbp hp,?_⟩
  rw [he]
  exact on_sine_circle hab haq hbq hq

/-- At distinct observers f and g, the direction differences of the old points
are injective. Thus common observer pairs must be a matching. -/
theorem observer_matching {S : Set ℝ²} (hg : InGeneralPosition S)
    {f g a d e : ℝ²} (hf : f ∈ S) (hg' : g ∈ S) (hd : d ∈ S) (he : e ∈ S)
    (hfg : f ≠ g) (hfd : f ≠ d) (hfe : f ≠ e) (hgd : g ≠ d) (hge : g ≠ e)
    (h₁ : θ f a - θ g a + (θ f d - θ g d) = 0)
    (h₂ : θ f a - θ g a + (θ f e - θ g e) = 0) : d = e := by
  have h : θ f d - θ g d = θ f e - θ g e :=
    add_left_cancel (h₁.trans h₂.symm)
  by_contra hde
  apply no_circle hg hg' hd he hf hgd hge hfg.symm hde hfd.symm hfe.symm
  apply cospherical_of_two_zsmul_oangle_eq_of_not_collinear _ (hg.1 hg' hd hf hgd hfd.symm hfg.symm)
  rwa [θ_sub hfd hgd, θ_sub hfe hge] at h

/-- Two outside points using the same center for a common pair. -/
theorem reuse {b f g a d : ℝ²}
    (h₁ : θ b a - θ f a + (θ b d - θ f d) = 0)
    (h₂ : θ b a - θ g a + (θ b d - θ g d) = 0) :
    θ f a - θ g a + (θ f d - θ g d) = 0 := by
  calc
    _ = (θ b a - θ g a + (θ b d - θ g d)) -
        (θ b a - θ f a + (θ b d - θ f d)) := by abel
    _ = 0 := by rw [h₁,h₂,sub_zero]

end E827.Direction

#print axioms E827.Direction.direction_sum
#print axioms E827.Direction.label_matching
#print axioms E827.Direction.four_direction_circle
#print axioms E827.Direction.six_forbidden

#print axioms E827.Direction.hit_of_direction
#print axioms E827.Direction.reuse
#print axioms E827.Direction.observer_matching

