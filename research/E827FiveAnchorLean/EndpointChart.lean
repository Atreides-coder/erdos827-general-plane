module

public import E827FiveAnchorLean.SupportPolynomials
public import E827FiveAnchorLean.SupportChart

/-! The variables in this chart polynomial are the chord parameter and the
positive square root in the equation of one support. -/

@[expose] public section

open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate

def chartCoefficient (a : QCoeff.Data) : Sparse := add (c a.1) (mul (c a.2) (var 1))

def endpointChart (i : SupportID) : HPoly := Id.run do
  if i = 17 then return ⟨var 0,var 0,c 1⟩
  let A := anchorCoords (chordIndices i).1
  let B := anchorCoords (chordIndices i).2
  let dx := B.1 - A.1
  let dy := B.2 - A.2
  let u := add (c (-dy)) (mul (var 0) (c dx))
  let v := add (c dx) (mul (var 0) (c dy))
  let m := supportModel i
  let xx := chartCoefficient m.xx
  let yy := chartCoefficient m.yy
  let cross := chartCoefficient m.xy
  let q := add (add (mul xx (sq u)) (mul cross (mul u v))) (mul yy (sq v))
  let U := add (add (mul (c (2*A.1)) xx) (mul (c A.2) cross)) (chartCoefficient m.lx)
  let V := add (add (mul (c A.1) cross) (mul (c (2*A.2)) yy)) (chartCoefficient m.ly)
  let l := add (mul U u) (mul V v)
  return ⟨sub (mul (c A.1) q) (mul u l),sub (mul (c A.2) q) (mul v l),q⟩

theorem endpointChart_eval (i : SupportID) (t : ℝ) :
    (endpointChart i).eval (coordinateAssignment t (supportModel i).sqrt) = supportChart i t := by
  by_cases h : i = 17
  · subst i
    simp [endpointChart,HPoly.eval,supportChart,coordinateAssignment]
  · simp [endpointChart,h,HPoly.eval,supportChart,Conic.quadratic,Conic.linearAt,
      direction,anchor,SupportModel.conic,chartCoefficient,QCoeff.atRoot,coordinateAssignment]
    constructor
    · ring
    · constructor <;> ring

end E827.FiveAnchor
