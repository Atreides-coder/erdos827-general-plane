import HardSelected34293612544
import HardSelected34327166976
import HardSelected34327199744
import HardSelected34343976960
import HardSelected34352390144

namespace E827Hard

/-- The original real input inequalities in each of the five sign chambers are
inconsistent. The assumptions retain only the rows used in the proof of that chamber. -/
theorem no_representative (v : Vars)
    (h : (∀ i, M34293612544.Input v (M34293612544.used i)) ∨
         (∀ i, M34327166976.Input v (M34327166976.used i)) ∨
         (∀ i, M34327199744.Input v (M34327199744.used i)) ∨
         (∀ i, M34343976960.Input v (M34343976960.used i)) ∨
         (∀ i, M34352390144.Input v (M34352390144.used i))) : False := by
  rcases h with h | h | h | h | h
  · exact M34293612544.no_selected_inputs v h
  · exact M34327166976.no_selected_inputs v h
  · exact M34327199744.no_selected_inputs v h
  · exact M34343976960.no_selected_inputs v h
  · exact M34352390144.no_selected_inputs v h

#print axioms no_representative
end E827Hard
