import Erdos827FiniteThreshold
import Erdos827TwelvePlane

/-! Lower bound for the five-point threshold in the original planar problem. -/

namespace E827

/-- Twelve points in general position can fail to contain a rainbow five. -/
theorem thirteen_le_n_five : 13 ≤ Erdos827.n 5 := by
  exact thirteen_le_of_universal (Nat.sInf_mem threshold_nonempty)

end E827
