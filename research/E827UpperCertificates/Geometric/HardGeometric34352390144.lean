import HardKernel34352390144
import HardRealInputs34352390144
import HardWindows34352390144

/-! Transfer the linear impossibility certificate to the actual seven points. -/

namespace E827Hard.M34352390144

theorem chamber_good : ChamberGood 34352390144 := by
  intro x hp ord matched
  by_contra ng
  exact no_inputs (realVars x) (all_inputs x hp ord matched (all_windows x hp ord matched ng))

end E827Hard.M34352390144
