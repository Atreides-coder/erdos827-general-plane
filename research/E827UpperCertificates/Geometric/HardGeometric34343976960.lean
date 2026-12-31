import HardKernel34343976960
import HardRealInputs34343976960
import HardWindows34343976960

/-! Transfer the linear impossibility certificate to the actual seven points. -/

namespace E827Hard.M34343976960

theorem chamber_good : ChamberGood 34343976960 := by
  intro x hp ord matched
  by_contra ng
  exact no_inputs (realVars x) (all_inputs x hp ord matched (all_windows x hp ord matched ng))

end E827Hard.M34343976960
