module

public import E827FiveAnchorLean.Geometry

/-! Completeness of the chord-slope chart used for the support conics. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

structure Conic where
  xx : ℝ
  xy : ℝ
  yy : ℝ
  lx : ℝ
  ly : ℝ
  c : ℝ

def Conic.value (F : Conic) (x y : ℝ) : ℝ :=
  F.xx*x^2 + F.xy*x*y + F.yy*y^2 + F.lx*x + F.ly*y + F.c

def Conic.quadratic (F : Conic) (u v : ℝ) : ℝ :=
  F.xx*u^2 + F.xy*u*v + F.yy*v^2

def Conic.linearAt (F : Conic) (x y u v : ℝ) : ℝ :=
  (2*F.xx*x+F.xy*y+F.lx)*u + (F.xy*x+2*F.yy*y+F.ly)*v

theorem Conic.expand_line (F : Conic) (x y u v t : ℝ) :
    F.value (x+t*u) (y+t*v) =
      F.value x y + t*(F.linearAt x y u v + t*F.quadratic u v) := by
  unfold Conic.value Conic.linearAt Conic.quadratic
  ring

def direction (a b : ℝ²) (t : ℝ) : ℝ × ℝ :=
  (-(b 1-a 1)+t*(b 0-a 0),(b 0-a 0)+t*(b 1-a 1))

noncomputable def conicSlopePoint (F : Conic) (a b : ℝ²) (t : ℝ) : ℝ² :=
  let (u,v) := direction a b t
  let s := -F.linearAt (a 0) (a 1) u v / F.quadratic u v
  xy (a 0+s*u) (a 1+s*v)

/-- The chord joining the chosen old points is the only direction omitted by the
affine slope chart. The missing chord supplies no new point. -/
theorem exists_conicSlopePoint (F : Conic) {a b p : ℝ²} (hab : a ≠ b)
    (hap : p ≠ a) (hbp : p ≠ b)
    (ha : F.value (a 0) (a 1) = 0) (hb : F.value (b 0) (b 1) = 0)
    (hp : F.value (p 0) (p 1) = 0)
    (chord : F.quadratic (b 0-a 0) (b 1-a 1) ≠ 0)
    (noLine : ∀ t, F.quadratic (direction a b t).1 (direction a b t).2 = 0 →
      F.linearAt (a 0) (a 1) (direction a b t).1 (direction a b t).2 ≠ 0) :
    ∃ t, F.quadratic (direction a b t).1 (direction a b t).2 ≠ 0 ∧
      p = conicSlopePoint F a b t := by
  let u := b 0-a 0
  let v := b 1-a 1
  let dx := p 0-a 0
  let dy := p 1-a 1
  let n := u^2+v^2
  have hn : n ≠ 0 := normSq_ne_zero hab
  let along := (u*dx+v*dy)/n
  let across := (u*dy-v*dx)/n
  have hx : a 0 + along*u-across*v = p 0 := by
    dsimp [along,across,dx,dy]
    field_simp
    dsimp [n]
    ring
  have hy : a 1 + along*v+across*u = p 1 := by
    dsimp [along,across,dx,dy]
    field_simp
    dsimp [n]
    ring
  have hL : F.linearAt (a 0) (a 1) u v = -F.quadratic u v := by
    have e := F.expand_line (a 0) (a 1) u v 1
    rw [show a 0+1*u = b 0 by dsimp [u]; ring,
        show a 1+1*v = b 1 by dsimp [v]; ring, hb,ha] at e
    linarith
  have across_ne : across ≠ 0 := by
    intro h
    rw [h,zero_mul,sub_zero] at hx
    rw [h,zero_mul,add_zero] at hy
    have e := F.expand_line (a 0) (a 1) u v along
    rw [hx,hy,hp,ha,zero_add,hL] at e
    have e' : along*(along-1)*F.quadratic u v = 0 := by linear_combination -e
    rcases mul_eq_zero.mp ((mul_eq_zero.mp e').resolve_right chord) with h0 | h1
    · apply hap
      rw [h0,zero_mul,add_zero] at hx hy
      apply PiLp.ext
      intro i
      fin_cases i
      · exact hx.symm
      · exact hy.symm
    · apply hbp
      have one : along = 1 := sub_eq_zero.mp h1
      rw [one,one_mul] at hx hy
      apply PiLp.ext
      intro i
      fin_cases i
      · change p 0 = b 0
        dsimp [u] at hx
        linarith
      · change p 1 = b 1
        dsimp [v] at hy
        linarith
  let t := along / across
  let U := (direction a b t).1
  let V := (direction a b t).2
  have hX : a 0+across*U = p 0 := by
    rw [← hx]
    change a 0+across*(-v+(along/across)*u) = _
    field_simp
    ring
  have hY : a 1+across*V = p 1 := by
    rw [← hy]
    change a 1+across*(u+(along/across)*v) = _
    field_simp
    ring
  have e := F.expand_line (a 0) (a 1) U V across
  rw [hX,hY,hp,ha,zero_add,eq_comm] at e
  have e' := (mul_eq_zero.mp e).resolve_left across_ne
  have hQ : F.quadratic U V ≠ 0 := by
    intro h
    apply noLine t h
    simpa [h] using e'
  have hs : across = -F.linearAt (a 0) (a 1) U V / F.quadratic U V := by
    apply (eq_div_iff hQ).mpr
    linarith
  refine ⟨t,hQ,?_⟩
  apply PiLp.ext
  intro i
  fin_cases i
  · change p 0 = a 0 + (-F.linearAt (a 0) (a 1) U V / F.quadratic U V)*U
    rw [← hs,hX]
  · change p 1 = a 1 + (-F.linearAt (a 0) (a 1) U V / F.quadratic U V)*V
    rw [← hs,hY]

end E827.FiveAnchor
