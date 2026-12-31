module

public import E827FiveAnchorLean.AnchorWindowUse

/-! The ten windows containing three anchors and two moving points, with
denominator-cleared equations in homogeneous coordinates. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

def tripleIndex (w : Fin 10) (i : Fin 3) : Fin 5 :=
  ![(triple w).1,(triple w).2.1,(triple w).2.2] i

theorem tripleIndex_injective (w : Fin 10) : Function.Injective (tripleIndex w) := by
  revert w
  decide

noncomputable def pairWindow (w : Fin 10) (p q : ℝ²) (i : Fin 5) : ℝ² :=
  if h : i.val < 3 then anchor (tripleIndex w ⟨i.val,h⟩)
  else if i = 3 then p else q

theorem pairWindow_injective (w : Fin 10) {p q : ℝ²}
    (hp : ∀ i, anchor i ≠ p) (hq : ∀ i, anchor i ≠ q) (hne : p ≠ q) :
    Function.Injective (pairWindow w p q) := by
  intro i j eq
  by_cases hi : i.val < 3 <;> by_cases hj : j.val < 3
  · simp only [pairWindow,dite_eq_left hi,dite_eq_left hj] at eq
    exact Fin.ext (congrArg (fun k : Fin 3 => k.val) (tripleIndex_injective w (anchor_injective eq)))
  · simp only [pairWindow,dite_eq_left hi,dite_eq_right hj] at eq
    split at eq
    · exact (hp _ eq).elim
    · exact (hq _ eq).elim
  · simp only [pairWindow,dite_eq_right hi,dite_eq_left hj] at eq
    split at eq
    · exact (hp _ eq.symm).elim
    · exact (hq _ eq.symm).elim
  · simp only [pairWindow,dite_eq_right hi,dite_eq_right hj] at eq
    by_cases hi' : i = 3 <;> by_cases hj' : j = 3 <;> simp only [hi',hj',ite_true,ite_false] at eq
    · exact hi'.trans hj'.symm
    · exact (hne eq).elim
    · exact (hne eq.symm).elim
    · exact Fin.ext (by omega)

theorem bad_pairWindow_collision {S : Finset ℝ²} (bad : Bad S)
    (ha : ∀ i, anchor i ∈ S) {p q : ℝ²} (hp : p ∈ S) (hq : q ∈ S)
    (hna : ∀ i, anchor i ≠ p) (hnb : ∀ i, anchor i ≠ q) (hne : p ≠ q) (w : Fin 10) :
    ∃ i j, i < j ∧ windowCollision (pairWindow w p q) i j = 0 := by
  let f : Fin 5 ↪ ℝ² := ⟨pairWindow w p q,pairWindow_injective w hna hnb hne⟩
  have sub : Finset.univ.map f ⊆ S := by
    intro r hr
    obtain ⟨i,_,rfl⟩ := Finset.mem_map.mp hr
    change pairWindow w p q i ∈ S
    unfold pairWindow
    split
    · exact ha _
    · split
      · exact hp
      · exact hq
  exact window_collision_of_notDistinct f (bad _ sub (by simp))

structure HPoint (R : Type*) where
  x : R
  y : R
  z : R

namespace HPoint

noncomputable def toPlane (p : HPoint ℝ) : ℝ² := xy (p.x / p.z) (p.y / p.z)

def normNumerator {R : Type*} [CommRing R] (p q : HPoint R) : R :=
  (q.x*p.z-p.x*q.z)^2 + (q.y*p.z-p.y*q.z)^2

def determinant {R : Type*} [CommRing R] (p q r : HPoint R) : R :=
  p.x*(q.y*r.z-r.y*q.z) - p.y*(q.x*r.z-r.x*q.z) + p.z*(q.x*r.y-r.x*q.y)

def numerator {R : Type*} [CommRing R] (p q r : HPoint R) : R :=
  normNumerator p q * normNumerator q r * normNumerator p r

def denominator {R : Type*} [CommRing R] (p q r : HPoint R) : R :=
  determinant p q r ^ 2 * (p.z*q.z*r.z)^2

theorem normNumerator_eq (p q : HPoint ℝ) (hp : p.z ≠ 0) (hq : q.z ≠ 0) :
    normNumerator p q = (p.z*q.z)^2 * normSq p.toPlane q.toPlane := by
  simp only [normNumerator,normSq,toPlane,xy_zero,xy_one]
  field_simp

theorem determinant_eq (p q r : HPoint ℝ) (hp : p.z ≠ 0) (hq : q.z ≠ 0) (hr : r.z ≠ 0) :
    determinant p q r = (p.z*q.z*r.z) * area p.toPlane q.toPlane r.toPlane := by
  simp only [determinant,area,toPlane,xy_zero,xy_one]
  field_simp
  ring

def circleNumerator {R : Type*} [CommRing R] (p q r s : HPoint R) : R :=
  normNumerator p s * q.z * r.z * determinant q r s -
    normNumerator q s * p.z * r.z * determinant p r s +
    normNumerator r s * p.z * q.z * determinant p q s

theorem circleNumerator_eq (p q r s : HPoint ℝ)
    (hp : p.z ≠ 0) (hq : q.z ≠ 0) (hr : r.z ≠ 0) (hs : s.z ≠ 0) :
    circleNumerator p q r s = (p.z*q.z*r.z)^2 * s.z^3 *
      concyclicity p.toPlane q.toPlane r.toPlane s.toPlane := by
  rw [circleNumerator,normNumerator_eq p s hp hs,normNumerator_eq q s hq hs,
    normNumerator_eq r s hr hs,determinant_eq q r s hq hr hs,determinant_eq p r s hp hr hs,
    determinant_eq p q s hp hq hs,concyclicity]
  ring

theorem numerator_eq (p q r : HPoint ℝ) (hp : p.z ≠ 0) (hq : q.z ≠ 0) (hr : r.z ≠ 0) :
    numerator p q r = (p.z*q.z*r.z)^4 * radiusNum p.toPlane q.toPlane r.toPlane := by
  rw [numerator,normNumerator_eq p q hp hq,normNumerator_eq q r hq hr,
    normNumerator_eq p r hp hr,radiusNum]
  ring

theorem denominator_eq (p q r : HPoint ℝ) (hp : p.z ≠ 0) (hq : q.z ≠ 0) (hr : r.z ≠ 0) :
    denominator p q r = (p.z*q.z*r.z)^4 * radiusDen p.toPlane q.toPlane r.toPlane := by
  rw [denominator,determinant_eq p q r hp hq hr,radiusDen]
  ring

def triangleScale (f : Fin 5 → HPoint ℝ) (i : Fin 10) : ℝ :=
  (f (triple i).1).z * (f (triple i).2.1).z * (f (triple i).2.2).z

def collision {R : Type*} [CommRing R] (f : Fin 5 → HPoint R) (i j : Fin 10) : R :=
  let a := triple i
  let b := triple j
  numerator (f a.1) (f a.2.1) (f a.2.2) * denominator (f b.1) (f b.2.1) (f b.2.2) -
    numerator (f b.1) (f b.2.1) (f b.2.2) * denominator (f a.1) (f a.2.1) (f a.2.2)

theorem collision_eq (f : Fin 5 → HPoint ℝ) (hz : ∀ i, (f i).z ≠ 0) (i j : Fin 10) :
    collision f i j = (triangleScale f i)^4 * (triangleScale f j)^4 *
      windowCollision (fun n => (f n).toPlane) i j := by
  simp only [collision,numerator_eq _ _ _ (hz _) (hz _) (hz _),
    denominator_eq _ _ _ (hz _) (hz _) (hz _),triangleScale,windowCollision,windowNum,windowDen]
  ring

theorem collision_eq_zero_iff (f : Fin 5 → HPoint ℝ) (hz : ∀ i, (f i).z ≠ 0) (i j : Fin 10) :
    collision f i j = 0 ↔ windowCollision (fun n => (f n).toPlane) i j = 0 := by
  have nz (k : Fin 10) : triangleScale f k ≠ 0 := by
    unfold triangleScale
    exact mul_ne_zero (mul_ne_zero (hz _) (hz _)) (hz _)
  rw [collision_eq f hz, mul_eq_zero]
  simp [nz i,nz j]

end HPoint

end E827.FiveAnchor
