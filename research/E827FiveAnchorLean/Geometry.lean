module

public import Proof.Erdos827PlaneGeometry

/-! Coordinate polynomials for circumradius and general position in the Euclidean plane. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

noncomputable def xy (x y : ℝ) : ℝ² := WithLp.toLp 2 ![x,y]

@[simp] theorem xy_zero (x y : ℝ) : xy x y 0 = x := rfl

@[simp] theorem xy_one (x y : ℝ) : xy x y 1 = y := rfl

def normSq (a b : ℝ²) : ℝ :=
  (b 0 - a 0)^2 + (b 1 - a 1)^2

def area (a b c : ℝ²) : ℝ :=
  (b 0 - a 0) * (c 1 - a 1) - (b 1 - a 1) * (c 0 - a 0)

def radiusNum (a b c : ℝ²) : ℝ := normSq a b * normSq b c * normSq a c

def radiusDen (a b c : ℝ²) : ℝ := area a b c ^ 2

def concyclicity (a b c d : ℝ²) : ℝ :=
  normSq a d * area b c d - normSq b d * area a c d + normSq c d * area a b d

theorem dist_sq (a b : ℝ²) : dist a b ^ 2 = normSq a b := by
  rw [dist_comm, EuclideanSpace.dist_sq_eq, Fin.sum_univ_two]
  simp [Real.dist_eq, sq_abs, normSq]

theorem normSq_ne_zero {a b : ℝ²} (h : a ≠ b) : normSq a b ≠ 0 := by
  rw [← dist_sq]
  exact pow_ne_zero _ (dist_ne_zero.mpr h)

theorem area_eq_zero_of_collinear {a b c : ℝ²}
    (h : Collinear ℝ ({a,b,c} : Set ℝ²)) : area a b c = 0 := by
  obtain ⟨v,hv⟩ := (collinear_iff_of_mem
    (show a ∈ ({a,b,c} : Set ℝ²) by simp)).mp h
  obtain ⟨u,hub⟩ := hv b (by simp)
  obtain ⟨w,hwc⟩ := hv c (by simp)
  have h0 : b 0 = u * v 0 + a 0 := congrArg (fun p : ℝ² => p 0) hub
  have h1 : b 1 = u * v 1 + a 1 := congrArg (fun p : ℝ² => p 1) hub
  have k0 : c 0 = w * v 0 + a 0 := congrArg (fun p : ℝ² => p 0) hwc
  have k1 : c 1 = w * v 1 + a 1 := congrArg (fun p : ℝ² => p 1) hwc
  unfold area
  rw [h0,h1,k0,k1]
  ring

theorem collinear_of_area_eq_zero {a b c : ℝ²} (hab : a ≠ b)
    (h : area a b c = 0) : Collinear ℝ ({a,b,c} : Set ℝ²) := by
  apply (collinear_iff_of_mem (show a ∈ ({a,b,c} : Set ℝ²) by simp)).mpr
  refine ⟨b-a, ?_⟩
  intro p hp
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hp
  rcases hp with hpa | hpb | hpc
  · subst p
    exact ⟨0, by simp⟩
  · subst p
    exact ⟨1, by simp⟩
  · subst p
    by_cases h0 : b 0 - a 0 = 0
    · have h1 : b 1 - a 1 ≠ 0 := by
        intro h1
        apply hab
        apply PiLp.ext
        intro i
        fin_cases i
        · exact (sub_eq_zero.mp h0).symm
        · exact (sub_eq_zero.mp h1).symm
      have h2 : c 0 - a 0 = 0 := by
        unfold area at h
        rw [h0,zero_mul,zero_sub,neg_eq_zero] at h
        exact (mul_eq_zero.mp h).resolve_left h1
      refine ⟨(c 1 - a 1) / (b 1 - a 1), ?_⟩
      apply PiLp.ext
      intro i
      fin_cases i
      · change c 0 = (c 1 - a 1) / (b 1 - a 1) * (b 0 - a 0) + a 0
        rw [h0,mul_zero,zero_add]
        exact sub_eq_zero.mp h2
      · change c 1 = (c 1 - a 1) / (b 1 - a 1) * (b 1 - a 1) + a 1
        rw [div_mul_cancel₀ _ h1,sub_add_cancel]
    · refine ⟨(c 0 - a 0) / (b 0 - a 0), ?_⟩
      apply PiLp.ext
      intro i
      fin_cases i
      · change c 0 = (c 0 - a 0) / (b 0 - a 0) * (b 0 - a 0) + a 0
        rw [div_mul_cancel₀ _ h0,sub_add_cancel]
      · change c 1 = (c 0 - a 0) / (b 0 - a 0) * (b 1 - a 1) + a 1
        field_simp
        unfold area at h
        linear_combination h

theorem area_ne_zero_of_generalPosition {S : Set ℝ²} (hg : InGeneralPosition S)
    {a b c : ℝ²} (ha : a ∈ S) (hb : b ∈ S) (hc : c ∈ S)
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) : area a b c ≠ 0 :=
  fun h => hg.1 ha hb hc hab hbc hac (collinear_of_area_eq_zero hab h)

/-- Every circumcircle, including one specified only by the original problem predicate,
satisfies the polynomial squared-radius identity. -/
theorem radius_identity_of_onCircle {a b c : ℝ²} {r : ℝ}
    (hr : Erdos827.OnCircleOfRadius {a,b,c} r) :
    radiusNum a b c = 4 * r^2 * radiusDen a b c := by
  classical
  obtain ⟨o,ho⟩ := hr
  have ha : normSq o a = r^2 := by
    rw [← dist_sq, dist_comm, ho a (by simp)]
  have hb : normSq o b = r^2 := by
    rw [← dist_sq, dist_comm, ho b (by simp)]
  have hc : normSq o c = r^2 := by
    rw [← dist_sq, dist_comm, ho c (by simp)]
  let ax := a 0 - o 0
  let ay := a 1 - o 1
  let ux := b 0 - a 0
  let uy := b 1 - a 1
  let vx := c 0 - a 0
  let vy := c 1 - a 1
  let u := ux^2 + uy^2
  let v := vx^2 + vy^2
  let w := ux*vx + uy*vy
  have hu : 2*(ax*ux+ay*uy) = -u := by
    dsimp [ax,ay,ux,uy,u]
    unfold normSq at ha hb
    linear_combination hb-ha
  have hv : 2*(ax*vx+ay*vy) = -v := by
    dsimp [ax,ay,vx,vy,v]
    unfold normSq at ha hc
    linear_combination hc-ha
  have gram :
      4 * (ax^2 + ay^2) * (ux*vy-uy*vx)^2 =
        v*(2*(ax*ux+ay*uy))^2 + u*(2*(ax*vx+ay*vy))^2 -
          2*w*(2*(ax*ux+ay*uy))*(2*(ax*vx+ay*vy)) := by
    dsimp [u,v,w]
    ring
  rw [hu,hv] at gram
  change ax^2 + ay^2 = r^2 at ha
  have hubs : normSq b c = u+v-2*w := by
    dsimp [normSq,u,v,w,ux,uy,vx,vy]
    ring
  change u * normSq b c * v = 4 * r^2 * (ux*vy-uy*vx)^2
  rw [← ha, gram, hubs]
  ring

theorem collision_of_common_radius {a b c d e f : ℝ²} {r : ℝ}
    (h₁ : Erdos827.OnCircleOfRadius {a,b,c} r)
    (h₂ : Erdos827.OnCircleOfRadius {d,e,f} r) :
    radiusNum a b c * radiusDen d e f = radiusNum d e f * radiusDen a b c := by
  rw [radius_identity_of_onCircle h₁, radius_identity_of_onCircle h₂]
  ring

/-- In general position the signed circle determinant for four distinct points is nonzero.
Only the direction from a zero determinant to cosphericity is needed by the checker. -/
theorem cospherical_of_concyclicity_eq_zero {a b c d : ℝ²} (hn : area a b c ≠ 0)
    (h : concyclicity a b c d = 0) : Cospherical ({a,b,c,d} : Set ℝ²) := by
  let k := normSq a b * (c 1-a 1) - normSq a c * (b 1-a 1)
  let l := (b 0-a 0)*normSq a c - (c 0-a 0)*normSq a b
  let o := xy (a 0 + k / (2 * area a b c)) (a 1 + l / (2 * area a b c))
  have hb : k*(b 0-a 0)+l*(b 1-a 1) = area a b c * normSq a b := by
    dsimp [k,l,area,normSq]
    ring
  have hc : k*(c 0-a 0)+l*(c 1-a 1) = area a b c * normSq a c := by
    dsimp [k,l,area,normSq]
    ring
  have hd : k*(d 0-a 0)+l*(d 1-a 1) = area a b c * normSq a d + concyclicity a b c d := by
    dsimp [k,l,area,normSq,concyclicity]
    ring
  rw [h,add_zero] at hd
  have same (p : ℝ²) (hp : k*(p 0-a 0)+l*(p 1-a 1) = area a b c*normSq a p) :
      dist p o = dist a o := by
    apply (sq_eq_sq₀ dist_nonneg dist_nonneg).mp
    rw [dist_sq, dist_sq]
    dsimp [normSq,o]
    field_simp
    unfold normSq at hp
    linear_combination -4 * area a b c * hp
  refine ⟨o,dist a o, ?_⟩
  intro p hp
  simp only [Set.mem_insert_iff,Set.mem_singleton_iff] at hp
  rcases hp with ha | hbb | hcc | hdd
  · simp [ha]
  · simpa [hbb] using same b hb
  · simpa [hcc] using same c hc
  · simpa [hdd] using same d hd

theorem concyclicity_ne_zero_of_generalPosition {S : Set ℝ²} (hg : InGeneralPosition S)
    {a b c d : ℝ²} (ha : a ∈ S) (hb : b ∈ S) (hc : c ∈ S) (hd : d ∈ S)
    (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d) (hbc : b ≠ c) (hbd : b ≠ d)
    (hcd : c ≠ d) : concyclicity a b c d ≠ 0 := by
  intro h
  exact hg.2 _ (by simpa [Set.insert_subset_iff] using And.intro ha (And.intro hb (And.intro hc hd)))
    (Set.ncard_eq_four.mpr ⟨a,b,c,d,hab,hac,had,hbc,hbd,hcd,rfl⟩)
    (cospherical_of_concyclicity_eq_zero (area_ne_zero_of_generalPosition hg ha hb hc hab hac hbc) h)

end E827.FiveAnchor
