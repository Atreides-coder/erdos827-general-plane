import HardKernel34327199744
import HardRealInputs34327199744
import HardWindows34327199744

/-! Transfer the linear impossibility certificate to the actual seven points. -/

namespace E827Hard.M34327199744

theorem chamber_good : ChamberGood 34327199744 := by
  intro x hp ord matched
  by_contra ng
  exact no_inputs (realVars x) (all_inputs x hp ord matched (all_windows x hp ord matched ng))

end E827Hard.M34327199744
