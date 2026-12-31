module

public import E827FiveAnchorLean.Geometry

/-! Finite indexing of five-point collision windows and the last pigeonhole step. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

/-- The lexicographically ordered triples in a five-point window. -/
def triple (i : Fin 10) : Fin 5 × Fin 5 × Fin 5 :=
  ![(0,1,2),(0,1,3),(0,1,4),(0,2,3),(0,2,4),
    (0,3,4),(1,2,3),(1,2,4),(1,3,4),(2,3,4)] i

def triangle (i : Fin 10) : Finset (Fin 5) :=
  {(triple i).1,(triple i).2.1,(triple i).2.2}

theorem triangle_card (i : Fin 10) : (triangle i).card = 3 := by
  revert i
  decide

theorem triangle_surj (T : Finset (Fin 5)) (h : T.card = 3) :
    ∃ i, triangle i = T := by
  revert T
  decide

def windowNum (p : Fin 5 → ℝ²) (i : Fin 10) : ℝ :=
  radiusNum (p (triple i).1) (p (triple i).2.1) (p (triple i).2.2)

def windowDen (p : Fin 5 → ℝ²) (i : Fin 10) : ℝ :=
  radiusDen (p (triple i).1) (p (triple i).2.1) (p (triple i).2.2)

def windowCollision (p : Fin 5 → ℝ²) (i j : Fin 10) : ℝ :=
  windowNum p i * windowDen p j - windowNum p j * windowDen p i

theorem windowCollision_swap (p : Fin 5 → ℝ²) (i j : Fin 10) :
    windowCollision p i j = -windowCollision p j i := by
  unfold windowCollision
  ring

theorem window_radius_identity (p : Fin 5 ↪ ℝ²) (i : Fin 10) {r : ℝ}
    (hr : Erdos827.OnCircleOfRadius ((triangle i).map p) r) :
    windowNum p i = 4 * r^2 * windowDen p i := by
  unfold windowNum windowDen
  apply radius_identity_of_onCircle
  simpa [triangle] using hr

/-- A five-set without the requested distinctness has a zero among the 45
strictly ordered cross-products. -/
theorem window_collision_of_notDistinct (p : Fin 5 ↪ ℝ²)
    (bad : ¬Erdos827.HasDistinctCircumradii (Finset.univ.map p)) :
    ∃ i j : Fin 10, i < j ∧ windowCollision p i j = 0 := by
  classical
  by_contra! none
  apply bad
  intro T hT U hU hTc hUc hTU r hrT hrU
  have lift (V : Finset ℝ²) (hV : V ⊆ Finset.univ.map p) (hc : V.card = 3) :
      ∃ i, (triangle i).map p = V := by
    let W := Finset.univ.filter (fun i => p i ∈ V)
    have eq : W.map p = V := by
      ext x
      simp only [W, Finset.mem_map, Finset.mem_filter, Finset.mem_univ, true_and]
      constructor
      · rintro ⟨i,hi,rfl⟩
        exact hi
      · intro hx
        obtain ⟨i,_,rfl⟩ := Finset.mem_map.mp (hV hx)
        exact ⟨i,hx,rfl⟩
    obtain ⟨i,hi⟩ := triangle_surj W (by rwa [← eq, Finset.card_map] at hc)
    exact ⟨i,by rwa [hi]⟩
  obtain ⟨i,rfl⟩ := lift T hT hTc
  obtain ⟨j,rfl⟩ := lift U hU hUc
  have hij : i ≠ j := fun e => hTU (congrArg (fun j => (triangle j).map p) e)
  have hzero : windowCollision p i j = 0 := by
    unfold windowCollision
    rw [window_radius_identity p i hrT,window_radius_identity p j hrU]
    ring
  rcases lt_or_gt_of_ne hij with lt | gt
  · exact none _ _ lt hzero
  · apply none _ _ gt
    rw [windowCollision_swap, hzero, neg_zero]

/-- Curve numbers used by the independent elimination generator. -/
def block (i : Fin 18) : Fin 5 :=
  ![3,0,0,3,3,3,1,1,2,2,4,4,4,0,0,4,4,4] i

/-- Three or more selected points, with no same-block pair extendible by a third
point, inject into the five blocks. -/
theorem card_le_five_of_no_sameBlock_triple {α : Type*} [DecidableEq α]
    (points : Finset α) (label : α → Fin 5)
    (obstruction : ∀ a ∈ points, ∀ b ∈ points, ∀ c ∈ points,
       a ≠ b → a ≠ c → b ≠ c → label a ≠ label b) :
    points.card ≤ 5 := by
  by_contra! big
  have inj : Set.InjOn label (points : Set α) := by
    intro a ha b hb same
    by_contra ne
    let rest := points.erase a |>.erase b
    have large : 0 < rest.card := by
      have hba : b ∈ points.erase a := Finset.mem_erase.mpr ⟨fun h => ne h.symm, hb⟩
      simp only [rest, Finset.card_erase_of_mem hba, Finset.card_erase_of_mem ha]
      omega
    obtain ⟨c,hc⟩ := Finset.card_pos.mp large
    have hc' : c ≠ b ∧ c ≠ a ∧ c ∈ points := by simpa [rest,Finset.mem_erase] using hc
    exact obstruction a ha b hb c hc'.2.2 ne hc'.2.1.symm hc'.1.symm same
  have eq := (Finset.card_image_iff).2 inj
  have bd := Finset.card_le_univ (points.image label)
  rw [eq] at bd
  exact (not_le_of_gt big) (by simpa using bd)

end E827.FiveAnchor
