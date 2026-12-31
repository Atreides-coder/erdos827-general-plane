module

public import E827FiveAnchorLean.DiagonalCircle11
public import E827FiveAnchorLean.DiagonalCircle12

/-! Three exact coincidences in the next two diagonal pairings. -/

@[expose] public section

namespace E827.FiveAnchor

open Certificate

theorem circle11_at_eleven_thirds :
    (supportChart 11 (11/3)).toPlane = anchor 1 := by
  rw [← diagonal11_eval (11/3) 0]
  apply PiLp.ext
  intro i
  fin_cases i <;> norm_num [diagonal11Chart,HPoly.eval,HPoint.toPlane,coordinateAssignment,
    Term.eval,Exponents.eval,anchor,anchorCoords]

theorem circle11_at_one_third :
    (supportChart 11 (1/3)).toPlane = (supportChart 17 (-9)).toPlane := by
  rw [← diagonal11_eval (1/3) 0]
  apply PiLp.ext
  intro i
  fin_cases i <;> norm_num [diagonal11Chart,HPoly.eval,HPoint.toPlane,coordinateAssignment,
    Term.eval,Exponents.eval,supportChart]

theorem circle12_at_one_third :
    (supportChart 12 (1/3)).toPlane = (supportChart 17 24).toPlane := by
  rw [← diagonal12_eval (1/3) 0]
  apply PiLp.ext
  intro i
  fin_cases i <;> norm_num [diagonal12Chart,HPoly.eval,HPoint.toPlane,coordinateAssignment,
    Term.eval,Exponents.eval,supportChart]

end E827.FiveAnchor
