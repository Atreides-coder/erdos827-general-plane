import HardUsed34352390144
import E827UpperPackedWindows

/-! Actual geometric interpretations for the constraints occurring in this chamber's certificate. -/
namespace E827Hard.M34352390144
set_option maxRecDepth 50000
set_option maxHeartbeats 5000000
private theorem four0123 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 3 < 0 :=
  signLow matched 0 1 2 3 (by decide) (by decide) (by decide) (by decide)
private theorem four0124 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 4 < 0 :=
  signLow matched 0 1 2 4 (by decide) (by decide) (by decide) (by decide)
private theorem four0125 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 5 < 0 :=
  signLow matched 0 1 2 5 (by decide) (by decide) (by decide) (by decide)
private theorem four0126 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 6 < 0 :=
  signLow matched 0 1 2 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0134 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 3 + L (realVars x) 4 < 0 :=
  signLow matched 0 1 3 4 (by decide) (by decide) (by decide) (by decide)
private theorem four0145 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 4 + L (realVars x) 5 < 0 :=
  signLow matched 0 1 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four0146 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 4 + L (realVars x) 6 < 0 :=
  signLow matched 0 1 4 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0156 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 5 + L (realVars x) 6 < 0 :=
  signLow matched 0 1 5 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0234 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 4 < 0 :=
  signLow matched 0 2 3 4 (by decide) (by decide) (by decide) (by decide)
private theorem four0235 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 5 < 0 :=
  signLow matched 0 2 3 5 (by decide) (by decide) (by decide) (by decide)
private theorem four0236 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 6 < 0 :=
  signLow matched 0 2 3 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0245 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    0 < L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 5 :=
  signHigh matched 0 2 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four1234 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 4 < 0 :=
  signLow matched 1 2 3 4 (by decide) (by decide) (by decide) (by decide)
private theorem four1235 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 5 < 0 :=
  signLow matched 1 2 3 5 (by decide) (by decide) (by decide) (by decide)
private theorem four1236 {x : Fin 7 → ℝ} (matched : Matches x 34352390144) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 6 < 0 :=
  signLow matched 1 2 3 6 (by decide) (by decide) (by decide) (by decide)
theorem real_selected_inputs (x : Fin 7 → ℝ) (hp : ∀ i, 0 < x i) (ord : StrictMono x)
    (matched : Matches x 34352390144) (ng : ¬Good x) :
    ∀ i : Fin 110, Input (realVars x) (used i)
  | ⟨0, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 0 0 (by decide)
    linarith only [four0123 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide), geoInc x hp ord (show (0 : Fin 7) < 2 by decide), geoInc x hp ord (show (1 : Fin 7) < 3 by decide)]
  | ⟨1, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 0 0 (by decide)
    linarith only [four0123 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide), geoInc x hp ord (show (1 : Fin 7) < 2 by decide), geoInc x hp ord (show (2 : Fin 7) < 3 by decide)]
  | ⟨2, _⟩ => by
    apply geoSwap_negative x hp ord 4 5 0 0 (by decide)
    linarith only [four0145 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide)]
  | ⟨3, _⟩ => by
    apply geoSwap_negative x hp ord 4 6 0 0 (by decide)
    linarith only [four0146 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide)]
  | ⟨4, _⟩ => by
    apply geoSwap_negative x hp ord 5 6 0 0 (by decide)
    linarith only [four0156 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide)]
  | ⟨5, _⟩ => by
    apply geoSwap_negative x hp ord 3 4 0 1 (by decide)
    linarith only [four0134 matched]
  | ⟨6, _⟩ => by
    apply geoSwap_negative x hp ord 4 5 0 1 (by decide)
    linarith only [four0145 matched]
  | ⟨7, _⟩ => by
    apply geoSwap_negative x hp ord 4 6 0 1 (by decide)
    linarith only [four0146 matched]
  | ⟨8, _⟩ => by
    apply geoSwap_negative x hp ord 5 6 0 1 (by decide)
    linarith only [four0156 matched]
  | ⟨9, _⟩ => by
    apply geoSwap_negative x hp ord 2 3 0 2 (by decide)
    linarith only [four0234 matched, geoInc x hp ord (show (2 : Fin 7) < 3 by decide), geoInc x hp ord (show (3 : Fin 7) < 4 by decide)]
  | ⟨10, _⟩ => by
    apply geoSwap_negative x hp ord 3 6 0 2 (by decide)
    linarith only [four0236 matched]
  | ⟨11, _⟩ => by
    apply (geoSwap x hp ord 4 5 0 2 (by decide)).1.mpr
    linarith only [four0245 matched]
  | ⟨12, _⟩ => by
    apply (geoSwap x hp ord 4 6 0 2 (by decide)).1.mpr
    linarith only [four0245 matched, geoInc x hp ord (show (5 : Fin 7) < 6 by decide)]
  | ⟨13, _⟩ => by
    apply (geoSwap x hp ord 5 6 0 2 (by decide)).1.mpr
    linarith only [four0245 matched, geoInc x hp ord (show (4 : Fin 7) < 5 by decide), geoInc x hp ord (show (5 : Fin 7) < 6 by decide)]
  | ⟨14, _⟩ => by
    apply (geoSwap x hp ord 4 5 0 3 (by decide)).1.mpr
    linarith only [four0245 matched, geoInc x hp ord (show (2 : Fin 7) < 3 by decide)]
  | ⟨15, _⟩ => by
    apply (geoSwap x hp ord 5 6 0 3 (by decide)).1.mpr
    linarith only [four0245 matched, geoInc x hp ord (show (2 : Fin 7) < 3 by decide), geoInc x hp ord (show (4 : Fin 7) < 5 by decide), geoInc x hp ord (show (5 : Fin 7) < 6 by decide)]
  | ⟨16, _⟩ => by
    apply geoSwap_negative x hp ord 1 5 0 4 (by decide)
    linarith only [four0145 matched]
  | ⟨17, _⟩ => by
    apply geoSwap_negative x hp ord 2 3 0 4 (by decide)
    linarith only [four0234 matched]
  | ⟨18, _⟩ => by
    apply (geoSwap x hp ord 2 5 0 4 (by decide)).1.mpr
    linarith only [four0245 matched]
  | ⟨19, _⟩ => by
    apply (geoSwap x hp ord 4 5 0 4 (by decide)).1.mpr
    linarith only [four0245 matched, geoInc x hp ord (show (2 : Fin 7) < 4 by decide)]
  | ⟨20, _⟩ => by
    apply (geoSwap x hp ord 5 6 0 4 (by decide)).1.mpr
    linarith only [four0245 matched, geoInc x hp ord (show (2 : Fin 7) < 4 by decide), geoInc x hp ord (show (4 : Fin 7) < 5 by decide), geoInc x hp ord (show (5 : Fin 7) < 6 by decide)]
  | ⟨21, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 0 5 (by decide)
    linarith only [four0125 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide), geoInc x hp ord (show (1 : Fin 7) < 2 by decide)]
  | ⟨22, _⟩ => by
    apply geoSwap_negative x hp ord 1 6 0 5 (by decide)
    linarith only [four0156 matched]
  | ⟨23, _⟩ => by
    apply geoSwap_negative x hp ord 2 3 0 5 (by decide)
    linarith only [four0235 matched]
  | ⟨24, _⟩ => by
    apply (geoSwap x hp ord 2 4 0 5 (by decide)).1.mpr
    linarith only [four0245 matched]
  | ⟨25, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 0 6 (by decide)
    linarith only [four0126 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide), geoInc x hp ord (show (1 : Fin 7) < 2 by decide)]
  | ⟨26, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 0 6 (by decide)
    linarith only [four0126 matched]
  | ⟨27, _⟩ => by
    apply geoSwap_negative x hp ord 1 5 0 6 (by decide)
    linarith only [four0156 matched]
  | ⟨28, _⟩ => by
    apply geoSwap_negative x hp ord 2 3 0 6 (by decide)
    linarith only [four0236 matched]
  | ⟨29, _⟩ => by
    apply geoSwap_negative x hp ord 2 3 1 2 (by decide)
    linarith only [four1234 matched, geoInc x hp ord (show (2 : Fin 7) < 3 by decide), geoInc x hp ord (show (3 : Fin 7) < 4 by decide)]
  | ⟨30, _⟩ => by
    apply geoSwap_negative x hp ord 3 5 1 2 (by decide)
    linarith only [four1235 matched]
  | ⟨31, _⟩ => by
    apply geoSwap_negative x hp ord 3 6 1 2 (by decide)
    linarith only [four1236 matched]
  | ⟨32, _⟩ => by
    apply (geoSwap x hp ord 4 5 1 2 (by decide)).1.mpr
    linarith only [four0245 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide)]
  | ⟨33, _⟩ => by
    apply (geoSwap x hp ord 5 6 1 3 (by decide)).1.mpr
    linarith only [four0245 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide), geoInc x hp ord (show (2 : Fin 7) < 3 by decide), geoInc x hp ord (show (4 : Fin 7) < 5 by decide), geoInc x hp ord (show (5 : Fin 7) < 6 by decide)]
  | ⟨34, _⟩ => by
    apply geoSwap_negative x hp ord 2 3 1 4 (by decide)
    linarith only [four1234 matched]
  | ⟨35, _⟩ => by
    apply geoSwap_negative x hp ord 2 3 1 5 (by decide)
    linarith only [four1235 matched]
  | ⟨36, _⟩ => by
    apply geoSwap_negative x hp ord 0 5 1 6 (by decide)
    linarith only [four0156 matched]
  | ⟨37, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 1 6 (by decide)
    linarith only [four1236 matched, geoInc x hp ord (show (1 : Fin 7) < 2 by decide), geoInc x hp ord (show (2 : Fin 7) < 3 by decide)]
  | ⟨38, _⟩ => by
    apply geoSwap_negative x hp ord 2 3 1 6 (by decide)
    linarith only [four1236 matched]
  | ⟨39, _⟩ => by
    apply geoSwap_negative x hp ord 0 2 2 2 (by decide)
    linarith only [four0234 matched, geoInc x hp ord (show (2 : Fin 7) < 3 by decide), geoInc x hp ord (show (2 : Fin 7) < 4 by decide)]
  | ⟨40, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 2 4 (by decide)
    linarith only [four0124 matched]
  | ⟨41, _⟩ => by
    apply (geoSwap x hp ord 0 5 2 4 (by decide)).1.mpr
    linarith only [four0245 matched]
  | ⟨42, _⟩ => by
    apply geoSwap_negative x hp ord 0 2 2 5 (by decide)
    linarith only [four0235 matched, geoInc x hp ord (show (2 : Fin 7) < 3 by decide)]
  | ⟨43, _⟩ => by
    apply (geoSwap x hp ord 0 4 2 5 (by decide)).1.mpr
    linarith only [four0245 matched]
  | ⟨44, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 2 6 (by decide)
    linarith only [four1236 matched, geoInc x hp ord (show (2 : Fin 7) < 3 by decide)]
  | ⟨45, _⟩ => by
    apply geoSwap_negative x hp ord 1 3 2 6 (by decide)
    linarith only [four1236 matched]
  | ⟨46, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 3 5 (by decide)
    linarith only [four1235 matched]
  | ⟨47, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 3 6 (by decide)
    linarith only [four1236 matched]
  | ⟨48, _⟩ => by
    apply (geoSwap x hp ord 0 2 4 5 (by decide)).1.mpr
    linarith only [four0245 matched]
  | ⟨49, _⟩ => by
    apply (geoSwap x hp ord 0 3 4 5 (by decide)).1.mpr
    linarith only [four0245 matched, geoInc x hp ord (show (2 : Fin 7) < 3 by decide)]
  | ⟨50, _⟩ => by
    apply (geoSwap x hp ord 2 3 4 5 (by decide)).1.mpr
    linarith only [four0245 matched, geoInc x hp ord (show (0 : Fin 7) < 2 by decide), geoInc x hp ord (show (2 : Fin 7) < 3 by decide)]
  | ⟨51, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 4 6 (by decide)
    linarith only [four0146 matched]
  | ⟨52, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 5 6 (by decide)
    linarith only [four0156 matched]
  | ⟨53, _⟩ => by
    exact geoMonge x hp ord 0 1 0 1 (by decide) (by decide)
  | ⟨54, _⟩ => by
    exact geoMonge x hp ord 0 1 1 2 (by decide) (by decide)
  | ⟨55, _⟩ => by
    exact geoMonge x hp ord 0 1 2 3 (by decide) (by decide)
  | ⟨56, _⟩ => by
    exact geoMonge x hp ord 0 1 3 4 (by decide) (by decide)
  | ⟨57, _⟩ => by
    exact geoMonge x hp ord 0 1 4 5 (by decide) (by decide)
  | ⟨58, _⟩ => by
    exact geoMonge x hp ord 0 1 5 6 (by decide) (by decide)
  | ⟨59, _⟩ => by
    exact geoMonge x hp ord 1 2 1 2 (by decide) (by decide)
  | ⟨60, _⟩ => by
    exact geoMonge x hp ord 1 2 2 3 (by decide) (by decide)
  | ⟨61, _⟩ => by
    exact geoMonge x hp ord 2 3 2 3 (by decide) (by decide)
  | ⟨62, _⟩ => by
    exact geoMonge x hp ord 2 3 3 4 (by decide) (by decide)
  | ⟨63, _⟩ => by
    exact geoMonge x hp ord 2 3 4 5 (by decide) (by decide)
  | ⟨64, _⟩ => by
    exact geoMonge x hp ord 2 3 5 6 (by decide) (by decide)
  | ⟨65, _⟩ => by
    exact geoMonge x hp ord 3 4 4 5 (by decide) (by decide)
  | ⟨66, _⟩ => by
    exact geoMonge x hp ord 3 4 5 6 (by decide) (by decide)
  | ⟨67, _⟩ => by
    exact geoMonge x hp ord 4 5 4 5 (by decide) (by decide)
  | ⟨68, _⟩ => by
    exact geoMonge x hp ord 4 5 5 6 (by decide) (by decide)
  | ⟨69, _⟩ => by
    exact geoMonge x hp ord 5 6 5 6 (by decide) (by decide)
  | ⟨70, _⟩ => by
    exact geoInc x hp ord (show (0 : Fin 7) < 1 by decide)
  | ⟨71, _⟩ => by
    exact geoInc x hp ord (show (2 : Fin 7) < 3 by decide)
  | ⟨72, _⟩ => by
    exact geoInc x hp ord (show (4 : Fin 7) < 5 by decide)
  | ⟨73, _⟩ => by
    exact geoInc x hp ord (show (5 : Fin 7) < 6 by decide)
  | ⟨74, _⟩ => by
    exact four0156 matched
  | ⟨75, _⟩ => by
    exact four0245 matched
  | ⟨76, _⟩ => by
    exact four1236 matched
  | ⟨77, _⟩ => by
    exact (geoSwap x hp ord 0 2 4 4 (by decide)).1
  | ⟨78, _⟩ => by
    exact (geoSwap x hp ord 1 2 4 4 (by decide)).1
  | ⟨79, _⟩ => by
    exact (geoSwap x hp ord 1 3 3 5 (by decide)).1
  | ⟨80, _⟩ => by
    exact (geoSwap x hp ord 1 4 1 5 (by decide)).1
  | ⟨81, _⟩ => by
    exact (geoSwap x hp ord 1 4 1 5 (by decide)).2
  | ⟨82, _⟩ => by
    exact (geoSwap x hp ord 1 4 1 6 (by decide)).1
  | ⟨83, _⟩ => by
    exact (geoSwap x hp ord 1 5 1 6 (by decide)).1
  | ⟨84, _⟩ => by
    exact (geoSwap x hp ord 2 3 4 4 (by decide)).1
  | ⟨85, _⟩ => by
    exact (geoSwap x hp ord 2 4 0 4 (by decide)).1
  | ⟨86, _⟩ => by
    exact (geoSwap x hp ord 2 4 1 4 (by decide)).1
  | ⟨87, _⟩ => by
    exact (geoSwap x hp ord 2 4 2 4 (by decide)).1
  | ⟨88, _⟩ => by
    exact (geoSwap x hp ord 3 5 1 3 (by decide)).1
  | ⟨89, _⟩ => by
    exact (geoSwap x hp ord 4 5 1 1 (by decide)).1
  | ⟨90, _⟩ => by
    exact (geoSwap x hp ord 4 5 1 1 (by decide)).2
  | ⟨91, _⟩ => by
    exact (geoSwap x hp ord 4 6 1 1 (by decide)).1
  | ⟨92, _⟩ => by
    exact (geoSwap x hp ord 5 6 1 1 (by decide)).1
  | ⟨93, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 3, 4] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨94, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 3, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨95, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 3, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨96, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 4, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨97, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 4, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨98, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨99, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 3, 4, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨100, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 3, 4, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨101, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨102, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 3, 4, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨103, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 3, 4, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨104, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 3, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨105, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨106, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 3, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨107, _⟩ => by
    exact packed_window x hp ord matched ng ![1, 2, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨108, _⟩ => by
    exact packed_window x hp ord matched ng ![1, 3, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨109, _⟩ => by
    exact packed_window x hp ord matched ng ![2, 3, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨_ + 110, h⟩ => by omega
end E827Hard.M34352390144
