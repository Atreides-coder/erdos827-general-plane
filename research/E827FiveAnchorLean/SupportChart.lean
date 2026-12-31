module

public import E827FiveAnchorLean.PairWindows
public import E827FiveAnchorLean.Conic

/-! Kernel-checked chord charts for all eighteen supports. The coefficients
come straight from the checked equations of the common factors. -/

@[expose] public section

namespace E827.FiveAnchor

open E827.FiveAnchor.Certificate
open scoped EuclideanGeometry

namespace QCoeff

abbrev Data := ℤ × ℤ

def add (a b : Data) : Data := (a.1+b.1,a.2+b.2)
def neg (a : Data) : Data := (-a.1,-a.2)
def scale (k : ℤ) (a : Data) : Data := (k*a.1,k*a.2)
def mul (d : ℤ) (a b : Data) : Data := (a.1*b.1+d*a.2*b.2,a.1*b.2+a.2*b.1)
def norm (d : ℤ) (a : Data) : ℤ := a.1^2-d*a.2^2

def atRoot (r : ℝ) (a : Data) : ℝ := a.1 + a.2*r

@[simp] theorem eval_add (r : ℝ) (a b : Data) :
    atRoot r (add a b) = atRoot r a + atRoot r b := by
  simp [atRoot,add]
  ring

@[simp] theorem eval_neg (r : ℝ) (a : Data) :
    atRoot r (neg a) = -atRoot r a := by simp [atRoot,neg,neg_add_rev,add_comm]

@[simp] theorem eval_scale (r : ℝ) (k : ℤ) (a : Data) :
    atRoot r (scale k a) = (k : ℝ)*atRoot r a := by
  simp [atRoot,scale]
  ring

theorem eval_mul (r : ℝ) (d : ℤ) (hr : r^2 = d) (a b : Data) :
    atRoot r (mul d a b) = atRoot r a * atRoot r b := by
  simp [atRoot,mul]
  linear_combination -((a.2 : ℝ)*b.2)*hr

theorem eval_ne_of_norm_ne (r : ℝ) (d : ℤ) (hr : r^2 = d) {a : Data}
    (h : norm d a ≠ 0) : atRoot r a ≠ 0 := by
  have e : atRoot r a * atRoot (-r) a = (norm d a : ℝ) := by
    simp [atRoot,norm]
    linear_combination -((a.2 : ℝ)^2)*hr
  intro hz
  rw [hz,zero_mul] at e
  exact h (Int.cast_eq_zero.mp e.symm)

end QCoeff

structure SupportModel where
  rad : ℤ
  xx : QCoeff.Data
  xy : QCoeff.Data
  yy : QCoeff.Data
  lx : QCoeff.Data
  ly : QCoeff.Data
  c : QCoeff.Data

noncomputable def SupportModel.sqrt (m : SupportModel) : ℝ := Real.sqrt (m.rad : ℝ)

noncomputable def SupportModel.conic (m : SupportModel) : Conic :=
  ⟨QCoeff.atRoot m.sqrt m.xx,QCoeff.atRoot m.sqrt m.xy,QCoeff.atRoot m.sqrt m.yy,
    QCoeff.atRoot m.sqrt m.lx,QCoeff.atRoot m.sqrt m.ly,QCoeff.atRoot m.sqrt m.c⟩

def SupportModel.valueInt (m : SupportModel) (x y : ℤ) : QCoeff.Data :=
  QCoeff.add (QCoeff.add (QCoeff.add (QCoeff.scale (x^2) m.xx)
    (QCoeff.scale (x*y) m.xy)) (QCoeff.add (QCoeff.scale (y^2) m.yy) (QCoeff.scale x m.lx)))
    (QCoeff.add (QCoeff.scale y m.ly) m.c)

theorem SupportModel.valueInt_sound (m : SupportModel) (x y : ℤ) :
    QCoeff.atRoot m.sqrt (m.valueInt x y) = m.conic.value x y := by
  simp only [SupportModel.valueInt,SupportModel.conic,Conic.value,QCoeff.eval_add,
    QCoeff.eval_scale,Int.cast_mul,Int.cast_pow]
  ring

def SupportModel.qInt (m : SupportModel) (x y : ℤ) : QCoeff.Data :=
  QCoeff.add (QCoeff.add (QCoeff.scale (x^2) m.xx) (QCoeff.scale (x*y) m.xy))
    (QCoeff.scale (y^2) m.yy)

theorem SupportModel.qInt_sound (m : SupportModel) (x y : ℤ) :
    QCoeff.atRoot m.sqrt (m.qInt x y) = m.conic.quadratic x y := by
  simp only [SupportModel.qInt,SupportModel.conic,Conic.quadratic,QCoeff.eval_add,
    QCoeff.eval_scale,Int.cast_mul,Int.cast_pow]
  ring

def SupportModel.gradInt (m : SupportModel) (x y : ℤ) : QCoeff.Data × QCoeff.Data :=
  (QCoeff.add (QCoeff.add (QCoeff.scale (2*x) m.xx) (QCoeff.scale y m.xy)) m.lx,
   QCoeff.add (QCoeff.add (QCoeff.scale (2*y) m.yy) (QCoeff.scale x m.xy)) m.ly)

theorem SupportModel.gradInt_sound (m : SupportModel) (x y : ℤ) :
    QCoeff.atRoot m.sqrt (m.gradInt x y).1 = 2*m.conic.xx*x + m.conic.xy*y + m.conic.lx ∧
    QCoeff.atRoot m.sqrt (m.gradInt x y).2 = m.conic.xy*x + 2*m.conic.yy*y + m.conic.ly := by
  simp only [SupportModel.gradInt,SupportModel.conic,QCoeff.eval_add,QCoeff.eval_scale,
    Int.cast_mul,Int.cast_ofNat]
  constructor <;> ring

def SupportModel.qRad (m : SupportModel) (x y : QCoeff.Data) : QCoeff.Data :=
  let mul := QCoeff.mul m.rad
  QCoeff.add (QCoeff.add (mul m.xx (mul x x)) (mul m.xy (mul x y))) (mul m.yy (mul y y))

theorem SupportModel.qRad_sound (m : SupportModel) (h : m.sqrt^2 = m.rad)
    (x y : QCoeff.Data) : QCoeff.atRoot m.sqrt (m.qRad x y) =
      m.conic.quadratic (QCoeff.atRoot m.sqrt x) (QCoeff.atRoot m.sqrt y) := by
  simp only [SupportModel.qRad,QCoeff.eval_mul _ _ h,QCoeff.eval_add,SupportModel.conic,Conic.quadratic]
  ring

def coefficient (p : Sparse) (exps : Exponents) : ℤ :=
  (p.filterMap fun (e,c) => if e = exps then some c else none).sum

def supportModel (i : SupportID) : SupportModel :=
  let (r,p) := supportEquation i
  let get := fun a b => (coefficient p [a,b,0],coefficient p [a,b,1])
  ⟨r,get 2 0,get 1 1,get 0 2,get 1 0,get 0 1,get 0 0⟩

def SupportModel.toSparse (m : SupportModel) : Sparse :=
  [([2,0,0],m.xx.1),([2,0,1],m.xx.2),([1,1,0],m.xy.1),([1,1,1],m.xy.2),
   ([0,2,0],m.yy.1),([0,2,1],m.yy.2),([1,0,0],m.lx.1),([1,0,1],m.lx.2),
   ([0,1,0],m.ly.1),([0,1,1],m.ly.2),([0,0,0],m.c.1),([0,0,1],m.c.2)]

theorem SupportModel.eval_sparse (m : SupportModel) (x y : ℝ) :
    eval (extendedAssignment x y m.sqrt) m.toSparse = m.conic.value x y := by
  simp [SupportModel.toSparse,SupportModel.conic,Conic.value,QCoeff.atRoot,Term.eval,
    Exponents.eval,extendedAssignment,coordinateAssignment]
  ring

theorem supportModel_agrees (i : SupportID) :
    agrees (supportEquation i).2 (supportModel i).toSparse = true := by
  revert i
  decide

theorem onSupport_iff_model (i : SupportID) (x y : ℝ) :
    onSupport i x y ↔ (supportModel i).conic.value x y = 0 := by
  unfold onSupport
  have e := agrees_sound (supportModel_agrees i) (extendedAssignment x y (supportModel i).sqrt)
  change eval (extendedAssignment x y (supportModel i).sqrt) (supportEquation i).2 = 0 ↔ _
  rw [e,SupportModel.eval_sparse]

def chordIndices (i : SupportID) : Fin 5 × Fin 5 :=
  if i.val < 5 then (0,1) else if i.val < 10 ∨ i = 15 ∨ i = 16 then (0,2) else (1,2)

def ChartTests (i : SupportID) : Prop :=
  let m := supportModel i
  let a := anchorCoords (chordIndices i).1
  let b := anchorCoords (chordIndices i).2
  let g := m.gradInt a.1 a.2
  0 ≤ m.rad ∧ (chordIndices i).1 ≠ (chordIndices i).2 ∧
    m.valueInt a.1 a.2 = (0,0) ∧ m.valueInt b.1 b.2 = (0,0) ∧
    QCoeff.norm m.rad (m.qInt (b.1-a.1) (b.2-a.2)) ≠ 0 ∧
    QCoeff.norm m.rad g.1 ≠ 0 ∧
    QCoeff.norm m.rad (m.qRad (QCoeff.neg g.2) g.1) ≠ 0

instance (i : SupportID) : Decidable (ChartTests i) := by
  unfold ChartTests
  infer_instance

theorem chartTests_checked (i : SupportID) (h : i ≠ 17) : ChartTests i := by
  revert i
  decide

theorem quadratic_nonzero_of_linear_zero (F : Conic) (a b u v : ℝ) (ha : a ≠ 0)
    (hq : F.quadratic (-b) a ≠ 0) (h : a*u+b*v = 0) (hdir : u ≠ 0 ∨ v ≠ 0) :
    F.quadratic u v ≠ 0 := by
  intro zero
  have e : F.quadratic u v*a^2 - F.quadratic (-b) a*v^2 =
      (a*u+b*v)*(F.xx*(a*u-b*v)+F.xy*a*v) := by
    unfold Conic.quadratic
    ring
  rw [zero,h,zero_mul,zero_sub,zero_mul,neg_eq_zero] at e
  have hv : v = 0 := by
    simpa using (mul_eq_zero.mp e).resolve_left hq
  have hu : u = 0 := by simpa [hv,ha] using h
  exact hdir.elim (fun hn => hn hu) (fun hn => hn hv)

theorem direction_nonzero {a b : ℝ²} (h : a ≠ b) (t : ℝ) :
    (direction a b t).1 ≠ 0 ∨ (direction a b t).2 ≠ 0 := by
  by_contra! z
  have e : (b 0-a 0)^2+(b 1-a 1)^2 = 0 := by
    have e₁ : -(b 1-a 1)+t*(b 0-a 0) = 0 := z.1
    have e₂ : (b 0-a 0)+t*(b 1-a 1) = 0 := z.2
    linear_combination -(b 1-a 1)*e₁+(b 0-a 0)*e₂
  exact normSq_ne_zero h e

noncomputable def supportChart (i : SupportID) (t : ℝ) : HPoint ℝ :=
  if i = 17 then ⟨t,t,1⟩ else
  let a := anchor (chordIndices i).1
  let b := anchor (chordIndices i).2
  let F := (supportModel i).conic
  let d := direction a b t
  let q := F.quadratic d.1 d.2
  let l := F.linearAt (a 0) (a 1) d.1 d.2
  ⟨a 0*q-d.1*l, a 1*q-d.2*l, q⟩

theorem chart_eq_conicSlopePoint {i : SupportID} (hi : i ≠ 17) (t : ℝ)
    (hq : (supportChart i t).z ≠ 0) :
    (supportChart i t).toPlane =
      conicSlopePoint (supportModel i).conic (anchor (chordIndices i).1) (anchor (chordIndices i).2) t := by
  rw [supportChart,ite_eq_right hi] at hq ⊢
  apply PiLp.ext
  intro j
  let a := anchor (chordIndices i).1
  let b := anchor (chordIndices i).2
  let F := (supportModel i).conic
  let d := direction a b t
  let q := F.quadratic d.1 d.2
  let l := F.linearAt (a 0) (a 1) d.1 d.2
  have nz : q ≠ 0 := hq
  fin_cases j
  · change (a 0*q-d.1*l)/q = a 0+(-l/q)*d.1
    field_simp
    ring
  · change (a 1*q-d.2*l)/q = a 1+(-l/q)*d.2
    field_simp
    ring

theorem exists_supportChart (i : SupportID) {x y : ℝ} (hs : onSupport i x y)
    (hn : ∀ j, anchor j ≠ xy x y) :
    ∃ t, (supportChart i t).z ≠ 0 ∧ (supportChart i t).toPlane = xy x y := by
  by_cases hl : i = 17
  · subst i
    have e : x - y = 0 := by
      simpa [onSupport,supportEquation,Term.eval,Exponents.eval,extendedAssignment,
        coordinateAssignment,sub_eq_add_neg,mul_comm] using hs
    exact ⟨x,by simp [supportChart],by simp [supportChart,HPoint.toPlane,sub_eq_zero.mp e]⟩
  · let m := supportModel i
    let ai := (chordIndices i).1
    let bi := (chordIndices i).2
    let a := anchor ai
    let b := anchor bi
    let A := anchorCoords ai
    let B := anchorCoords bi
    let g := m.gradInt A.1 A.2
    have tests : 0 ≤ m.rad ∧ ai ≠ bi ∧ m.valueInt A.1 A.2 = (0,0) ∧
        m.valueInt B.1 B.2 = (0,0) ∧
        QCoeff.norm m.rad (m.qInt (B.1-A.1) (B.2-A.2)) ≠ 0 ∧
        QCoeff.norm m.rad g.1 ≠ 0 ∧
        QCoeff.norm m.rad (m.qRad (QCoeff.neg g.2) g.1) ≠ 0 := chartTests_checked i hl
    obtain ⟨hRad,hIdx,ha,hb,hq,hg,hperp⟩ := tests
    have ha' : m.conic.value (a 0) (a 1) = 0 := by
      change m.conic.value (A.1 : ℝ) (A.2 : ℝ) = 0
      rw [← m.valueInt_sound,ha]
      simp [QCoeff.atRoot]
    have hb' : m.conic.value (b 0) (b 1) = 0 := by
      change m.conic.value (B.1 : ℝ) (B.2 : ℝ) = 0
      rw [← m.valueInt_sound,hb]
      simp [QCoeff.atRoot]
    have hRad' : m.sqrt^2 = (m.rad : ℝ) := Real.sq_sqrt (by exact_mod_cast hRad)
    have hab : a ≠ b := fun eq => hIdx (anchor_injective eq)
    have hq' : m.conic.quadratic (b 0-a 0) (b 1-a 1) ≠ 0 := by
      change m.conic.quadratic ((B.1 : ℝ)-A.1) ((B.2 : ℝ)-A.2) ≠ 0
      simpa only [m.qInt_sound,Int.cast_sub] using QCoeff.eval_ne_of_norm_ne _ _ hRad' hq
    have line (t : ℝ) (zero : m.conic.quadratic (direction a b t).1 (direction a b t).2 = 0) :
        m.conic.linearAt (a 0) (a 1) (direction a b t).1 (direction a b t).2 ≠ 0 := by
      intro he
      obtain ⟨e₁,e₂⟩ := m.gradInt_sound A.1 A.2
      change QCoeff.atRoot m.sqrt g.1 = 2*m.conic.xx*(a 0)+m.conic.xy*(a 1)+m.conic.lx at e₁
      change QCoeff.atRoot m.sqrt g.2 = m.conic.xy*(a 0)+2*m.conic.yy*(a 1)+m.conic.ly at e₂
      have hg' := QCoeff.eval_ne_of_norm_ne _ _ hRad' hg
      have hp' := QCoeff.eval_ne_of_norm_ne _ _ hRad' hperp
      rw [m.qRad_sound hRad',QCoeff.eval_neg] at hp'
      apply quadratic_nonzero_of_linear_zero m.conic _ _ _ _ hg' hp' _ (direction_nonzero hab t) zero
      rw [e₁,e₂]
      exact he
    have hp : m.conic.value ((xy x y) 0) ((xy x y) 1) = 0 := (onSupport_iff_model i x y).mp hs
    obtain ⟨t,ht,he⟩ := exists_conicSlopePoint m.conic hab (Ne.symm (hn ai)) (Ne.symm (hn bi))
      ha' hb' hp hq' line
    have hz : (supportChart i t).z ≠ 0 := by
      simpa only [supportChart,ite_eq_right hl] using ht
    exact ⟨t,hz,(chart_eq_conicSlopePoint hl t hz).trans he.symm⟩

end E827.FiveAnchor
