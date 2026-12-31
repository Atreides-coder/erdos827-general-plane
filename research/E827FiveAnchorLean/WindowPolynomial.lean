module

public import E827FiveAnchorLean.Finite
public import E827FiveAnchorLean.Sparse

/-! The integer-polynomial counterparts of the five-point windows. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
open E827.FiveAnchor.Certificate

namespace E827.FiveAnchor

def anchorCoords (i : Fin 5) : ℤ × ℤ :=
  ![(3,12),(6,6),(12,3),(18,2),(-18,-2)] i

noncomputable def anchor (i : Fin 5) : ℝ² :=
  xy (anchorCoords i).1 (anchorCoords i).2

def quartetIndex (second : Bool) (i : Fin 4) : Fin 5 :=
  if i = 3 ∧ second then 4 else i.castSucc

def coordinateAssignment (x y : ℝ) (i : ℕ) : ℝ := if i = 0 then x else y

noncomputable def window (second : Bool) (x y : ℝ) (i : Fin 5) : ℝ² :=
  if h : i.val < 4 then anchor (quartetIndex second ⟨i.val,h⟩) else xy x y

abbrev PolyPoint := Sparse × Sparse

def constPoint (a : ℤ × ℤ) : PolyPoint := (Certificate.c a.1,Certificate.c a.2)

def windowPoly (second : Bool) (i : Fin 5) : PolyPoint :=
  if h : i.val < 4 then constPoint (anchorCoords (quartetIndex second ⟨i.val,h⟩))
  else (var 0,var 1)

noncomputable def evalPoint (v : ℕ → ℝ) (p : PolyPoint) : ℝ² :=
  xy (eval v p.1) (eval v p.2)

theorem evalPoint_windowPoly (second : Bool) (x y : ℝ) (i : Fin 5) :
    evalPoint (coordinateAssignment x y) (windowPoly second i) = window second x y i := by
  unfold windowPoly window
  split
  · simp [evalPoint, constPoint, anchor]
  · simp [evalPoint,coordinateAssignment]

def normPoly (a b : PolyPoint) : Sparse :=
  add (sq (sub b.1 a.1)) (sq (sub b.2 a.2))

def areaPoly (a b c : PolyPoint) : Sparse :=
  sub (mul (sub b.1 a.1) (sub c.2 a.2)) (mul (sub b.2 a.2) (sub c.1 a.1))

def circlePoly (a b c d : PolyPoint) : Sparse :=
  add (sub (mul (normPoly a d) (areaPoly b c d)) (mul (normPoly b d) (areaPoly a c d)))
    (mul (normPoly c d) (areaPoly a b d))

def numPoly (a b c : PolyPoint) : Sparse :=
  mul (mul (normPoly a b) (normPoly b c)) (normPoly a c)

def denPoly (a b c : PolyPoint) : Sparse :=
  sq (areaPoly a b c)

@[simp] theorem eval_normPoly (v : ℕ → ℝ) (a b : PolyPoint) :
    eval v (normPoly a b) = normSq (evalPoint v a) (evalPoint v b) := by
  simp [normPoly,normSq,evalPoint]

@[simp] theorem eval_areaPoly (v : ℕ → ℝ) (a b c : PolyPoint) :
    eval v (areaPoly a b c) = area (evalPoint v a) (evalPoint v b) (evalPoint v c) := by
  simp [areaPoly,area,evalPoint]

@[simp] theorem eval_circlePoly (v : ℕ → ℝ) (a b c d : PolyPoint) :
    eval v (circlePoly a b c d) =
      concyclicity (evalPoint v a) (evalPoint v b) (evalPoint v c) (evalPoint v d) := by
  simp [circlePoly,concyclicity]

@[simp] theorem eval_numPoly (v : ℕ → ℝ) (a b c : PolyPoint) :
    eval v (numPoly a b c) = radiusNum (evalPoint v a) (evalPoint v b) (evalPoint v c) := by
  simp [numPoly,radiusNum]

@[simp] theorem eval_denPoly (v : ℕ → ℝ) (a b c : PolyPoint) :
    eval v (denPoly a b c) = radiusDen (evalPoint v a) (evalPoint v b) (evalPoint v c) := by
  simp [denPoly,radiusDen]

def triangleNumPoly (second : Bool) (i : Fin 10) : Sparse :=
  numPoly (windowPoly second (triple i).1) (windowPoly second (triple i).2.1)
    (windowPoly second (triple i).2.2)

def triangleDenPoly (second : Bool) (i : Fin 10) : Sparse :=
  denPoly (windowPoly second (triple i).1) (windowPoly second (triple i).2.1)
    (windowPoly second (triple i).2.2)

def collisionPoly (second : Bool) (i j : Fin 10) : Sparse :=
  sub (mul (triangleNumPoly second i) (triangleDenPoly second j))
    (mul (triangleNumPoly second j) (triangleDenPoly second i))

theorem eval_collisionPoly (second : Bool) (x y : ℝ) (i j : Fin 10) :
    eval (coordinateAssignment x y) (collisionPoly second i j) =
      windowCollision (window second x y) i j := by
  simp [collisionPoly,triangleNumPoly,triangleDenPoly,windowCollision,windowNum,windowDen,
    evalPoint_windowPoly]

end E827.FiveAnchor
